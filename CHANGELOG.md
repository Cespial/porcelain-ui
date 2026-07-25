# Changelog

All notable changes are documented here. This project follows
[Semantic Versioning](https://semver.org/).

## Unreleased

- Add the `porcelain-find-ui` skill: a read-only motion-opportunity finder that
  filters every candidate through a frequency/purpose/speed/function gate, caps
  its suggestions, and is required to report the candidates it deliberately
  rejected (with the gate question that killed each). Finds where motion is
  missing and, just as importantly, where it must not be added.
- Add the `porcelain-audit-ui` skill: a whole-repository motion audit that
  separates judgement from execution — recon (with a frequency map that drives
  severity), parallel read-only sub-audits, leverage-ranked vetting that stops
  for user selection, then self-contained commit-stamped plans a cheaper model
  can execute, each with a mandatory feel check. Adds `references/plan-template.md`.
- Add the `refine` and `polish` motion commands to `porcelain-build-ui`
  (`references/motion-refine-polish.md`): `refine` aligns existing motion values
  to the token vocabulary; `polish` layers the open/close and hover rules onto
  interactive surfaces with token matching.
- Add the apple-motion lens to `porcelain-review-ui`
  (`references/motion-apple-lens.md`): gesture-physics gates — response, spatial
  consistency, interruptibility, direct manipulation, velocity handoff, and
  momentum projection — for reviewing drag, morphing, and interruptible motion,
  with the rule that gesture motion is never approved from source constants alone.

## 1.0.0 — 2026-07-21

- Add the `porcelain-build-ui`, `porcelain-harvest-ui`, and
  `porcelain-review-ui` skills.
- Add the public Codex marketplace and plugin manifests.
- Add evidence, adoption, motion, composition, trust, review, and visual-state
  protocols through progressive disclosure.
- Add trigger cases, forward-test scenarios, repository validation, and CI.
