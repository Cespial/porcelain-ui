---
name: porcelain-review-ui
description: Adversarial, evidence-backed UI/UX audits for websites, web apps, component libraries, design-system changes, and interaction or motion work. Use when Codex is asked to review, audit, QA, critique, approve, block, compare, or assess the release readiness of an interface, UI implementation, pull request, screenshot, recording, or prototype across visual quality, accessibility, responsive behavior, input paths, motion, performance, domain trust, and tests. Operate read-only by default.
---

# Porcelain Review UI

Audit an interface as a skeptical release reviewer. Protect task completion, accessibility, truthfulness, and system coherence before rewarding surface polish.

## Operating contract

- Remain read-only unless the user explicitly requests implementation. Do not edit files, install dependencies, submit forms, seed or delete data, publish artifacts, or mutate production state during an audit.
- Inspect repository instructions, product requirements, support matrices, design tokens, and local conventions before applying generic preferences.
- Treat visual inspection as mandatory for release approval whenever the surface can be rendered. Source review alone cannot verify composition, clipping, stacking, type rendering, or motion feel.
- Separate observation from inference. Report only what the available evidence supports.
- Prefer a small set of causal findings over a long list of symptoms. Merge duplicates that share one root cause.
- Tie every finding to a user consequence, stated requirement, established system rule, or measurable regression. Do not present personal taste as a defect.
- Protect credentials and private data. Use non-production fixtures and reversible navigation paths; stop before consequential actions.

## Load the right references

- Read [the review rubric](references/review-rubric.md) for every full audit and for any release verdict. Use its dimension-specific checks and evidence standards.
- Read [the visual state matrix](references/visual-state-matrix.md) whenever a rendered UI, screenshot, recording, interactive prototype, or browser is available. Use it to choose state, viewport, theme, input, and motion coverage without creating a wasteful Cartesian product.
- Read [the apple-motion lens](references/motion-apple-lens.md) whenever the change includes drag, direct manipulation, interruptible transitions, morphing surfaces, or gesture continuity. Apply its gesture-physics gates (response, spatial consistency, interruptibility, direct manipulation, velocity handoff, momentum projection) in addition to the rubric's Motion section, and do not approve gesture motion from source constants alone.

## Audit sequence

### 1. Frame the review

Record before inspecting details:

- Target and change boundary: routes, components, files, flows, reference assets, and changed behavior.
- Review intent: advisory critique, pull-request gate, regression check, reference comparison, or release readiness.
- Primary users, critical tasks, domain stakes, supported browsers, viewport range, themes, locales, and assistive technology commitments.
- Explicit acceptance criteria and applicable repository or design-system rules.
- Available evidence and unavailable environments, credentials, devices, or states.

If requirements are incomplete, infer the smallest reasonable contract from the product and label the inference. Do not invent a brand rule merely to justify a preference.

### 2. Map the implementation

- Locate entry points, component boundaries, styling and token sources, state machines, data contracts, animation engines, tests, and existing QA commands.
- Inspect the diff and its consumers, not only the edited lines. Trace shared components into at least one representative use site.
- Identify trust-sensitive content: permissions, money, legal status, health or safety claims, AI-generated output, citations, provenance, destructive actions, and irreversible transitions.
- Note existing failures before attributing regressions to the change.

### 3. Establish a reproducible baseline

- Run the narrowest relevant existing static checks, tests, and production build when safe and available.
- Record exact commands, exit status, relevant errors, and environment limitations.
- Do not add dependencies or alter configuration just to complete a review.
- Treat a green build as implementation evidence, never as visual evidence.

### 4. Render and exercise the surface

- Prefer a production build served locally. Use an existing safe preview when local rendering is unavailable.
- Capture page errors, severe console output, failed requests, hydration warnings, and unexpected navigation.
- Exercise each critical journey by the input paths it promises: pointer, keyboard, touch, screen reader, or an equivalent accessibility-tree inspection.
- Inspect changed states at representative widths, content extremes, supported themes, zoom, and reduced-motion preference using the visual state matrix.
- Capture screenshots for spatial claims and a recording or frame sequence for temporal claims. Compare references side by side at equivalent state and scale.
- Reproduce every blocking defect at least twice when the state is nondeterministic. If reproduction remains unstable, lower confidence rather than certainty.

When rendering is blocked, continue with source and test inspection, then name every visual or behavioral dimension that remains unverified. For a release-readiness audit, missing mandatory visual inspection blocks approval.

### 5. Review in risk order

Use the detailed rubric, prioritizing:

1. Product correctness, domain semantics, privacy, and trust.
2. Critical journeys, recovery, and every promised input path.
3. Accessibility semantics, focus, announcements, contrast, and target usability.
4. Responsive resilience, content extremes, overlays, scrolling, and visual hierarchy.
5. Motion origin, continuity, frequency, interruption, reduced motion, and performance.
6. Runtime performance, loading behavior, layout stability, and client cost.
7. Test quality, determinism, production-build health, and regression coverage.

Do not bury a task-blocking defect beneath cosmetic commentary.

### 6. Reconcile evidence and severity

Assign one severity and one confidence level independently:

- **P0 — Critical:** Causes or plausibly enables irreversible loss, privacy or security exposure, materially false high-stakes output, or near-total service failure. Always block.
- **P1 — Major:** Breaks a primary task or promised input path; creates a serious accessibility barrier; corrupts critical meaning; or makes a core state unusable. Block.
- **P2 — Material:** Produces a meaningful degradation, fragile secondary path, inconsistent system behavior, or measurable regression. Block when newly introduced, on a primary state, or contrary to an explicit gate; otherwise require tracked acceptance.
- **P3 — Polish:** Creates contained friction, inconsistency, or maintainability debt without preventing successful use. Do not block by default.

Use confidence labels:

- **High:** Directly reproduced or measured with stable evidence.
- **Medium:** Supported by code and a credible path, but not fully reproduced in the target environment.
- **Low:** Plausible inference or incomplete evidence that needs confirmation. Present it as a question or verification task, not an established defect.

Never inflate severity to compensate for low confidence. Never lower severity because a defect is difficult to fix.

## Evidence rules

Attach the strongest available evidence to each finding:

1. Rendered reproduction: route, viewport, state, input path, theme or preference, and screenshot or recording identifier.
2. Behavioral trace: steps, actual result, expected result, console or network evidence, and repeatability.
3. Source trace: precise file and line plus the execution path that produces the consequence.
4. Contract trace: acceptance criterion, design-system rule, standard, or product invariant.
5. Measurement: tool, environment, sample, unit, and comparison baseline.

Do not claim a contrast failure from visual estimation, a performance regression from code shape alone, or assistive-technology compatibility from semantic markup alone. Measure or mark it unverified.

## Output contract

Lead with the decision, then findings. Use this structure even when the result is approval:

```markdown
# UI audit

## Verdict
**Approve | Block** — one-sentence causal reason
Confidence: High | Medium | Low
Scope: reviewed surfaces and environments

## Findings

### [P1] Short consequence-led title
| Before | After | Why |
| --- | --- | --- |
| Observed current behavior | Precise acceptance state, not merely an implementation recipe | User consequence and violated contract |

Evidence: route/state/input/viewport and artifact, measurement, or `file:line`
Confidence: High | Medium | Low
Verification: smallest reproducible check that proves the correction

## Coverage
- Journeys and states exercised
- Commands and checks run
- Visual matrix covered

## Unverified dimensions
- Dimension — why it was unavailable — consequence for the verdict

## Definition of done
- Observable gates required to change Block to Approve or to close residual risks
```

For every finding, preserve the exact **Before | After | Why** contract:

- **Before:** State the observed behavior without diagnosis or blame.
- **After:** State the externally verifiable end condition. Avoid vague requests such as “improve spacing” or “make it accessible.”
- **Why:** Explain task, access, trust, system, or performance impact. Name the violated contract when one exists.

Order findings by severity, then user reach. Omit empty severity groups. If there are no findings, say so explicitly and still report coverage and unverified dimensions.

## Verdict rules

Return **Block** when any of these is true:

- A substantiated P0 or P1 remains.
- A P2 meets its blocking condition.
- An explicit acceptance criterion or mandatory repository gate fails.
- A release-critical surface could not receive required visual or behavioral inspection.
- Evidence is too incomplete to establish that a high-stakes primary journey is safe and truthful.

Return **Approve** only when all mandatory gates pass, no blocking finding remains, and residual P2/P3 risks are clearly disclosed. Approval means “supported by the reported coverage,” never “defect-free.”

## Definition of done

Finish the audit only after:

- Reviewing the full declared boundary and representative consumers.
- Exercising critical states and promised input paths, or declaring each unavailable dimension.
- Inspecting rendered output when available and visually rechecking any claimed correction supplied during the review.
- Running applicable static, test, build, and runtime checks without hiding pre-existing failures.
- Giving every finding severity, confidence, evidence, a **Before | After | Why** contract, and a verification step.
- Reconciling duplicate symptoms into causal findings.
- Issuing one explicit **Approve** or **Block** verdict with concrete release conditions.

Do not implement fixes under this skill's default mode. When the user explicitly asks to fix findings, preserve the audit as the acceptance contract and hand the implementation to the appropriate build workflow.
