# Contributing

Porcelain UI treats agent instructions as production code. A change is ready
only when its trigger is precise, its behavior is testable, and it improves the
result without expanding authorization or context unnecessarily.

## Change workflow

1. State the behavior or failure mode being changed.
2. Keep each skill's responsibility distinct: harvest evidence, build within
   authorization, or review read-only.
3. Put mandatory routing and decisions in `SKILL.md`; put detailed rubrics in a
   directly linked `references/` file; put copyable artifacts in `assets/`.
4. Keep frontmatter to `name` and `description`. Treat the description as the
   trigger contract, not marketing copy.
5. Keep `SKILL.md` below 500 lines and avoid duplicating reference content.
6. Run the repository validator and the canonical Codex validators.
7. Forward-test the changed skill with a fresh agent and a realistic prompt.
   Do not tell the agent the expected answer.
8. Record the behavior change in `CHANGELOG.md` and use SemVer.

## Required validation

```bash
python3 scripts/validate.py
python3 /path/to/skill-creator/scripts/quick_validate.py \
  plugins/porcelain-ui/skills/<skill-name>
python3 /path/to/plugin-creator/scripts/validate_plugin.py \
  plugins/porcelain-ui
```

Forward tests must cover authorization, host-native preservation, evidence
honesty, input modalities, reduced motion, and the ability to declare a QA gap
instead of presenting an unverified result as finished. Add or update cases in
`evals/trigger-cases.json` and `evals/forward-tests.md`.

## Writing rules

- Write instructions in the imperative.
- Prefer observable acceptance criteria over adjectives such as “beautiful.”
- Separate facts observed in a reference from inference and target-system
  requirements.
- Never make a tool, package, framework, color, or animation mandatory without
  a task-based reason.
- Never broaden a user's request from review into implementation or from local
  work into publication.
- Link technical details that can change to authoritative live documentation
  instead of freezing them into the skill.

By contributing, you agree that your contribution is licensed under MIT.
