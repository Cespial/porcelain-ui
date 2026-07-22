#!/usr/bin/env python3
"""Validate the Porcelain UI repository without Codex-internal dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "porcelain-ui"
SKILLS = PLUGIN / "skills"
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_PATTERN = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$")
LINK_PATTERN = re.compile(r"\]\((?P<path>(?:references|assets)/[^)#]+)(?:#[^)]+)?\)")


def fail(message: str) -> None:
    raise ValueError(message)


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        payload = json.load(handle)
    if not isinstance(payload, dict):
        fail(f"{path.relative_to(ROOT)} must contain a JSON object")
    return payload


def validate_manifest() -> None:
    manifest_path = PLUGIN / ".codex-plugin" / "plugin.json"
    manifest = load_json(manifest_path)
    required = {
        "name",
        "version",
        "description",
        "author",
        "skills",
        "interface",
    }
    missing = sorted(required - manifest.keys())
    if missing:
        fail(f"plugin.json missing fields: {', '.join(missing)}")
    if manifest["name"] != "porcelain-ui":
        fail("plugin.json name must be porcelain-ui")
    if not SEMVER_PATTERN.fullmatch(str(manifest["version"])):
        fail("plugin.json version must be SemVer")
    if manifest["skills"] != "./skills/" or not SKILLS.is_dir():
        fail("plugin.json skills path must resolve to ./skills/")

    interface = manifest["interface"]
    for field in (
        "displayName",
        "shortDescription",
        "longDescription",
        "developerName",
        "category",
        "capabilities",
        "defaultPrompt",
    ):
        if not interface.get(field):
            fail(f"plugin.json interface.{field} is required")

    marketplace = load_json(ROOT / ".agents" / "plugins" / "marketplace.json")
    entries = marketplace.get("plugins")
    if not isinstance(entries, list) or len(entries) != 1:
        fail("marketplace.json must expose exactly one plugin")
    entry = entries[0]
    if entry.get("name") != manifest["name"]:
        fail("marketplace and plugin names differ")
    source = entry.get("source", {})
    if source.get("source") != "local":
        fail("marketplace source must be local")
    source_path = (ROOT / source.get("path", "")).resolve()
    if source_path != PLUGIN.resolve():
        fail("marketplace source path does not resolve to the plugin")
    policy = entry.get("policy", {})
    if not policy.get("installation") or not policy.get("authentication"):
        fail("marketplace policy must declare installation and authentication")


def parse_frontmatter(path: Path, text: str) -> dict:
    if not text.startswith("---\n"):
        fail(f"{path.relative_to(ROOT)} has no YAML frontmatter")
    try:
        raw, _body = text[4:].split("\n---\n", 1)
    except ValueError as error:
        raise ValueError(f"{path.relative_to(ROOT)} has unclosed frontmatter") from error
    payload = yaml.safe_load(raw)
    if not isinstance(payload, dict):
        fail(f"{path.relative_to(ROOT)} frontmatter must be an object")
    if set(payload) != {"name", "description"}:
        fail(f"{path.relative_to(ROOT)} frontmatter may only contain name and description")
    return payload


def validate_skill(skill_dir: Path) -> str:
    skill_path = skill_dir / "SKILL.md"
    text = skill_path.read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(skill_path, text)
    name = frontmatter["name"]
    if name != skill_dir.name:
        fail(f"{name}: directory and frontmatter names differ")
    if len(name) > 64 or not NAME_PATTERN.fullmatch(name):
        fail(f"{name}: invalid skill name")
    description = frontmatter["description"]
    if not isinstance(description, str) or len(description.strip()) < 80:
        fail(f"{name}: description is too short to be a reliable trigger")
    if len(text.splitlines()) >= 500:
        fail(f"{name}: SKILL.md must remain below 500 lines")
    if "TODO" in text or "TODO" in description:
        fail(f"{name}: unresolved TODO")

    for match in LINK_PATTERN.finditer(text):
        target = skill_dir / match.group("path")
        if not target.is_file():
            fail(f"{name}: broken local link {match.group('path')}")

    openai_path = skill_dir / "agents" / "openai.yaml"
    openai = yaml.safe_load(openai_path.read_text(encoding="utf-8"))
    interface = openai.get("interface", {}) if isinstance(openai, dict) else {}
    for field in ("display_name", "short_description", "default_prompt"):
        if not interface.get(field):
            fail(f"{name}: agents/openai.yaml missing interface.{field}")
    short = interface["short_description"]
    if not 25 <= len(short) <= 64:
        fail(f"{name}: short_description must be 25-64 characters")
    if not interface["default_prompt"].startswith(f"Use ${name}"):
        fail(f"{name}: default_prompt must start with 'Use ${name}'")
    return name


def validate_evals(skill_names: set[str]) -> None:
    cases = load_json(ROOT / "evals" / "trigger-cases.json").get("cases")
    if not isinstance(cases, list) or not cases:
        fail("trigger-cases.json must contain cases")
    seen_ids: set[str] = set()
    covered: set[str] = set()
    for case in cases:
        case_id = case.get("id")
        if not case_id or case_id in seen_ids:
            fail("trigger cases require unique, non-empty ids")
        seen_ids.add(case_id)
        expected = case.get("expected_skills")
        if not isinstance(expected, list):
            fail(f"{case_id}: expected_skills must be an array")
        unknown = set(expected) - skill_names
        if unknown:
            fail(f"{case_id}: unknown skills {sorted(unknown)}")
        covered.update(expected)
    if covered != skill_names:
        fail(f"trigger cases do not cover every skill: {sorted(skill_names - covered)}")


def main() -> int:
    try:
        validate_manifest()
        skill_dirs = sorted(path for path in SKILLS.iterdir() if path.is_dir())
        if len(skill_dirs) != 3:
            fail("Porcelain UI must expose exactly three focused skills")
        skill_names = {validate_skill(path) for path in skill_dirs}
        validate_evals(skill_names)
    except (OSError, ValueError, yaml.YAMLError, json.JSONDecodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Validated plugin porcelain-ui and {len(skill_names)} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
