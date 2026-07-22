# Adoption matrix

Use this matrix after evidence capture to decide whether a reference should change the destination system. Deduplicate before designing APIs.

## Contents

1. [Inventory before novelty](#inventory-before-novelty)
2. [Atomic candidate rule](#atomic-candidate-rule)
3. [Decision order](#decision-order)
4. [Five dispositions](#five-dispositions)
5. [Decision gates](#decision-gates)
6. [Collision and dependency rules](#collision-and-dependency-rules)
7. [Traceability matrix](#traceability-matrix)
8. [Prioritization](#prioritization)
9. [Acceptance handoff](#acceptance-handoff)
10. [Completion checks](#completion-checks)

## Inventory before novelty

Inspect the destination before naming a new component. Build a compact inventory of:

- semantic tokens and raw-value prohibitions;
- primitives and their accessibility contracts;
- composed components, recipes, templates, and product-only surfaces;
- interaction state machines and motion utilities;
- dependencies already solving difficult behavior;
- public APIs, compatibility commitments, and deprecations;
- tests, demos, screenshots, and known gaps.

Search by user task, behavior, anatomy, and ARIA pattern—not only by the source’s label. A “dynamic island,” “status capsule,” and “agent activity indicator” may represent the same system capability.

Record the closest destination match for every candidate, even when the match is imperfect.

## Atomic candidate rule

Reduce references to the smallest unit that owns a coherent contract:

- A **primitive** owns reusable semantics or interaction.
- A **component** composes primitives around a reusable product-agnostic job.
- A **recipe** demonstrates an approved composition without adding a public API.
- A **product surface** belongs to one workflow and should not enter the design system by default.
- A **visual motif** may influence art direction without becoming a component.

Split a candidate when parts have different adoption decisions. Do not split when doing so would scatter one focus, state, or accessibility contract across unrelated APIs.

## Decision order

Evaluate candidates in this order:

1. **Reuse** an adequate existing capability.
2. **Compose** existing capabilities when the novelty is arrangement or content.
3. **Perfect** the nearest capability when it owns the right job but misses a generalizable contract.
4. **Adopt** only when a durable capability is genuinely absent.
5. **Discard** at any point when evidence, fit, safety, or leverage is insufficient.

This order is a bias, not a quota. State why a later option is necessary.

## Five dispositions

### Reuse

Choose **Reuse** when the destination already satisfies the user task and material edge cases.

Output:

- canonical existing component/recipe;
- usage mapping from reference anatomy to existing API;
- any documentation or demo gap;
- confirmation that no API or token change is required.

Do not create an alias solely to match the reference’s name.

### Compose

Choose **Compose** when the value comes from hierarchy, content, or arrangement of existing parts.

Output:

- composition diagram or ordered anatomy;
- ownership of state and data between parts;
- recipe/demo location;
- responsive and accessibility integration rules;
- explicit statement that no new primitive is introduced.

Prefer composition for landing sections, dashboards, pricing arrangements, onboarding nudges, account menus, and other context-heavy surfaces.

### Perfect

Choose **Perfect** when an existing capability owns the correct job but lacks reusable behavior revealed by evidence.

Output:

- canonical component to change;
- evidence-backed gap;
- smallest compatible contract extension;
- migration and backward-compatibility impact;
- regression fixtures for current behavior and the new edge case;
- rejection of any parallel component/API.

Examples include adding interruption-safe motion, a missing empty state, correct focus return, or responsive overflow handling to an existing component.

### Adopt

Choose **Adopt** only when all of these are true:

- no destination primitive, composition, or installed engine adequately owns the task;
- the user problem recurs beyond one source screen;
- evidence defines a coherent, testable contract;
- accessibility and failure states can be resolved;
- maintenance and performance cost are proportionate;
- the result can use destination tokens and naming without copying source identity.

Output:

- neutral capability name and non-goals;
- public anatomy/API boundary;
- state, input, accessibility, responsive, motion, and lifecycle contracts;
- dependency decision;
- rollout and regression plan.

### Discard

Choose **Discard** when the candidate is redundant, identity-specific, ornamental without leverage, inaccessible by design, unsupported by evidence, too costly, incompatible with the destination, or a defect disguised as polish.

Output:

- precise reason;
- evidence or destination constraint supporting rejection;
- any small transferable principle retained without adopting the pattern.

Discarding is a successful research outcome. Do not manufacture work to justify the harvest.

## Decision gates

Evaluate each candidate qualitatively. Avoid opaque weighted scores; record evidence and rationale for every gate.

| Gate | Question | Blocking condition |
| --- | --- | --- |
| Evidence | Is behavior supported by direct, locatable evidence? | Core contract depends on unmarked inference |
| User value | Does it solve a meaningful, recurring task? | Novelty is purely decorative or one-off |
| System fit | Does it align with destination principles and tokens? | Requires a parallel visual/semantic language |
| Distinctness | Is capability absent from primitives, recipes, and dependencies? | Existing solution already owns the job |
| Accessibility | Can keyboard, touch, AT, zoom, contrast, and reduced motion be first-class? | Essential behavior excludes a required input/access mode |
| Resilience | Are loading, error, empty, long content, localization, and interruption defined? | Happy path is the only reconstructible state |
| Performance | Is runtime/lifecycle cost bounded and testable? | Unbounded loops, layout churn, or resource leaks are inherent |
| Maintenance | Is API/dependency/test cost justified by leverage? | Ongoing cost exceeds likely reuse |
| Rights | Can it be independently implemented or legally reused? | Required asset/code lacks permission or clear license |

A blocked **Adopt** may become **Perfect**, **Compose**, or **Discard**. Never erase the gate failure.

## Collision and dependency rules

### Component collisions

- Preserve the canonical destination name unless its semantics are wrong.
- Extend the existing owner instead of creating source-named variants.
- Keep visual variants finite and semantic; reject props that expose arbitrary source styling.
- Put context-heavy examples in recipes/demos rather than the primitive API.
- Deprecate only with an explicit migration path; a reference harvest alone does not justify churn.

### Dependency decisions

- Inspect installed dependencies before recommending another engine.
- Describe the hard task and edge cases before naming a package.
- Prefer a maintained engine when it demonstrably buys accessibility, gestures, collision handling, virtualization, or lifecycle correctness.
- Preserve the destination API as a facade when engine replacement is an implementation detail.
- Record version, license, bundle/runtime impact, maintenance health, and exit cost.
- Do not migrate a sufficient incumbent because the source uses a fashionable alternative.

### Token translation

- Map source values to semantic roles first, destination tokens second.
- Add a token only when repeated destination use establishes a missing role.
- Do not import raw hex values, radii, shadows, font families, or duration scales as a souvenir.
- Preserve functional contrast and hierarchy even when exact source values are discarded.

## Traceability matrix

Require an unbroken chain:

`Source → Evidence → Insight → Candidate → Disposition → Requirement → Verification`

Recommended row:

| Candidate | Evidence IDs | Destination match | Decision | Rationale | Requirements | Verification |
| --- | --- | --- | --- | --- | --- | --- |
| Morphing model menu | E-S02-011, E-S02-014 | `model-picker` | Perfect | Same task; filtering lacks height continuity | R-07–R-10 | Keyboard test, reduced-motion test, visual states |

Reject any recommendation that cannot link backward to evidence or forward to a verification method.

## Prioritization

Rank the accepted decisions with four explicit judgments:

- **User value:** magnitude and frequency of the solved problem.
- **System leverage:** number of components/workflows improved.
- **Confidence:** strength and completeness of evidence.
- **Risk/cost:** accessibility, migration, runtime, and maintenance exposure.

Use priority bands rather than false numerical precision:

- **Now:** high-value correction with strong evidence and bounded risk.
- **Next:** valuable but dependent on a prior contract, test, or engine decision.
- **Explore:** promising but evidence or product fit remains incomplete.
- **Do not pursue:** discarded with recorded rationale.

Keep “visually impressive” out of the priority model unless it serves a stated product objective.

## Acceptance handoff

For each **Adopt** or **Perfect** decision, specify:

- intent and non-goals;
- owned anatomy and API boundary;
- deterministic default, loading, empty, error, disabled, and overflow states;
- pointer, keyboard, touch, assistive-technology, and programmatic behavior;
- focus entry, movement, dismissal, restoration, and announcement;
- responsive widths, long/localized content, zoom, light/dark, and high-contrast behavior;
- motion purpose, causal origin, interruption, and reduced-motion route;
- performance budgets and lifecycle cleanup;
- unit/integration/accessibility tests and visual-state fixtures;
- provenance constraints and prohibited source assets/copy;
- migration or rollout notes.

For **Reuse** or **Compose**, provide the exact existing parts and a deterministic demo. For **Discard**, preserve the reason so the same pattern is not repeatedly reconsidered without new evidence.

## Completion checks

Before finalizing the matrix, confirm:

- Every candidate is atomic enough to receive one primary disposition.
- Every candidate names its nearest existing destination match.
- Reuse, composition, and perfection were considered before adoption.
- No source name, asset, raw token, or dependency entered the system by default.
- Defects remain quarantined and have destination corrections where relevant.
- Adopted capabilities solve repeatable tasks beyond the source composition.
- API and dependency changes include compatibility and exit costs.
- Priority reflects value, leverage, confidence, and risk.
- Every accepted decision has reconstructible requirements and verification.
