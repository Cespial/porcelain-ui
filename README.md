# Porcelain UI

An open Codex plugin for building interfaces with the craft bar behind
[ui.cespial.co](https://ui.cespial.co) — or applying that same rigor without
overwriting the host product's visual language.

Porcelain UI encodes a complete quality loop rather than a single oversized
prompt:

```text
reference evidence → deliberate implementation → adversarial review
```

## Install

Install the immutable `v1.0.0` release from GitHub:

```bash
codex plugin marketplace add Cespial/porcelain-ui --ref v1.0.0
codex plugin add porcelain-ui@porcelain
```

Start a new Codex task after installation so the skills are discovered.

To follow the latest `main` branch instead, omit `--ref`. Pinned releases are
recommended for repeatable agent behavior.

## Cite a skill

### `$porcelain-build-ui`

Build or refine a production interface. It discovers the host system before
editing, selects the smallest suitable engine, preserves brand and API
contracts, and does not claim completion without functional and visual QA.

```text
Use $porcelain-build-ui to refine this settings flow without replacing our
design tokens. Verify light/dark, desktop/mobile, keyboard, touch, and reduced
motion.
```

### `$porcelain-harvest-ui`

Turn websites, videos, screenshots, social posts, and repositories into an
evidence ledger and a reconstructible adoption plan. It labels observation,
measurement, inference, and target-system requirements separately, including
defects that should not be copied.

```text
Use $porcelain-harvest-ui on these references, deduplicate the patterns against
our current system, and hand off only the decisions worth adopting.
```

### `$porcelain-review-ui`

Audit an interface, implementation, diff, or pull request without editing it
by default. Findings require evidence, severity, confidence, a concrete remedy,
and a clear `Approve` or `Block` verdict.

```text
Use $porcelain-review-ui to review this diff. Inspect the rendered states and
report only actionable findings with at least 80% confidence.
```

When a request includes a reference and asks to recreate it, run harvest before
build. When it asks to review and fix, review first and implement only within
the user's authorization.

## What the quality bar covers

- closed visual systems: tokens, type, spacing, radii, controls, and icon scale;
- task-first composition, real copy, clear hierarchy, and trustworthy domain
  semantics;
- semantic HTML, focus, keyboard, touch, programmatic activation, and assistive
  technology paths;
- motion by purpose and frequency, causal origin, interruption, performance,
  and `prefers-reduced-motion`;
- state completeness across themes, viewports, loading, empty, error, disabled,
  open, overflow, and long content;
- tests, typecheck, build, runtime diagnostics, deterministic screenshots, and
  actual image inspection.

The plugin has two build modes:

- **Porcelain-native** — use Porcelain's exact profile and its live component
  registry when the user explicitly wants that language.
- **Host-native** — retain the product's brand, primitives, and public APIs;
  import Porcelain's decision quality and verification discipline, not its skin.

## Repository layout

```text
.agents/plugins/marketplace.json
plugins/porcelain-ui/
  .codex-plugin/plugin.json
  skills/
    porcelain-build-ui/
    porcelain-harvest-ui/
    porcelain-review-ui/
evals/
scripts/validate.py
```

Each `SKILL.md` is intentionally concise. Detailed rubrics live one level down
in `references/`, and the harvest skill includes a copyable report template in
`assets/`. This keeps small tasks inexpensive while preserving depth for hard
ones.

## Evidence and provenance

The system was distilled from production work in Porcelain and from direct
study of high-craft references including [animations.dev](https://animations.dev/),
[Outglow](https://www.outglow.studio/), and
[Thinking Orbs](https://orbs.jakubantalik.com/). Their transferable decisions
are rewritten as general engineering principles. This project does not copy or
redistribute their branded assets, proprietary code, or visual identity, and
does not imply endorsement.

The live Porcelain component index is available at
[`ui.cespial.co/r/registry.json`](https://ui.cespial.co/r/registry.json).
Catalog counts are never embedded in the skills because they age immediately.

## Validate and contribute

```bash
python3 -m pip install PyYAML
python3 scripts/validate.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the quality gate and forward-test
protocol. Releases follow SemVer and are documented in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE) © 2026 Cristian Espinal.
