# Plan template

A motion plan is written for an executor with **zero project context and zero
taste**. If the plan requires either, it is not finished. Every value is exact;
every judgement was already made. One plan per finding, at `plans/NNN-slug.md`.

Also used by the `refine`/`polish` commands when they delegate implementation.

```markdown
# NNN — <short outcome-led title>

Stamped against: <commit sha>   <!-- if HEAD has moved past this, STOP and re-plan -->
Severity: HIGH | MEDIUM | LOW
Leverage: <impact ÷ effort, one line>

## Problem

For each location:
- `path:line` — current code, quoted verbatim.
- What is wrong, and which gate/standard it violates.

## Target

Exact end state. No adjectives.
- Curve: e.g. `cubic-bezier(0.23, 1, 0.32, 1)` (token name).
- Duration: e.g. `220ms`.
- Origin / spring / stagger: exact values.
- Reduced-motion route: the exact fallback.
Never write "use a nicer easing" or "make it smoother".

## Repo conventions

One exemplar to imitate: `path:line` — the component in this repo that already
does this correctly. The executor matches it.

## Steps

One concrete edit per step. Ordered. Each step is a single, verifiable change.

## Boundaries

- Do not touch anything outside the files named above.
- Change only motion-related properties.
- Preserve every accessibility branch, name, and reduced-motion path.
- If the code no longer matches the stamped commit, STOP and hand back — do not guess.

## Verification (both layers, in order)

1. **Mechanical:** typecheck, lint, and production build pass.
2. **Feel check — not optional:** run the UI and confirm by eye:
   - watch the transition at reduced speed (DevTools animation inspector ~10%);
   - toggle `prefers-reduced-motion` and confirm the fallback lands on the final state;
   - for gestures, test on a real device (interruption, reversal, velocity);
   - confirm nothing high-frequency now animates.

Motion that is mechanically correct can still feel wrong. The plan is not done
until the feel check passes.
```

## Why each part exists

- **Stamp + STOP:** a plan written against stale code silently corrupts. The
  stamp turns that into an explicit hand-back.
- **Exact targets:** the whole point of the advisor/executor split is that the
  executor supplies no taste. Vague targets leak the judgement back to a model
  that does not have it.
- **Repo exemplar:** cheaper than describing the house style is pointing at a
  file that already embodies it.
- **Feel check:** the one gate a fast, cheap pass will skip and the one that
  most often separates correct motion from good motion.
