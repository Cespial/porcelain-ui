---
name: porcelain-build-ui
description: "Build or refactor production web interfaces with the Porcelain quality system: coherent tokens, restrained hierarchy, trustworthy AI and data states, causal accessible motion, responsive composition, and visual verification. Use when asked to create a page, component, flow, or design system; raise UI/UX polish to the level of ui.cespial.co or higher; translate a visual reference into an existing product; select interaction infrastructure; or turn rough React, Next.js, Tailwind, CSS, or HTML UI into a release-ready experience. Do not use for a review-only audit or reference harvesting without implementation."
---

# Porcelain Build UI

Build UI whose quality is intentional, repeatable, and demonstrable. Treat visual craft, accessibility, product truth, and verification as one engineering problem.

## Set the operating stance

- Preserve the user's authorization boundary. Build only what was requested; do not publish, deploy, migrate, or rewrite adjacent systems without authorization.
- Read the repository's agent instructions, design contract, framework documentation, package manifest, and test commands before editing.
- Inspect the target in its rendered state when a runnable application exists. Do not infer the whole interface from one component file.
- Preserve unrelated work in a dirty tree. Prefer focused edits and reuse established primitives.
- Consider novelty a cost. Add a primitive only when composition, refinement, or an established engine cannot satisfy the product contract.
- Keep working until the changed UI has been rendered and examined. Compilation is evidence, not visual proof.

## Choose the design mode

Declare one mode in the working notes before implementation:

| Mode | Choose when | Preserve | Import |
| --- | --- | --- | --- |
| `Porcelain-native` | The user explicitly asks for Porcelain, ui.cespial.co, or a greenfield Porcelain surface | Product semantics and domain truth | The complete Porcelain visual profile, interaction model, and quality gate |
| `host-native` | The product already has a brand or the user asks to improve an existing system | Host typography, palette, radii, component APIs, and established conventions | Porcelain's decision discipline, semantic tokens, causal motion, trust patterns, and verification rigor |

Default to `host-native` when intent is ambiguous. Never smuggle Porcelain colors or typography into a branded product under the label of polish. Read [porcelain-profile.md](references/porcelain-profile.md) before choosing or translating tokens.

## Load references progressively

Read only the references required for the active work:

- Always read [porcelain-profile.md](references/porcelain-profile.md) and [quality-gate.md](references/quality-gate.md).
- Read [interaction-and-motion.md](references/interaction-and-motion.md) when the change includes state transitions, overlays, drag, morphing, canvas, hover, focus choreography, or continuous animation.
- Read [motion-refine-polish.md](references/motion-refine-polish.md) when running the `refine` command (align existing motion values to the token vocabulary) or the `polish` command (layer the open/close and hover rules onto interactive surfaces) over a surface that already exists.
- Read [composition-and-trust.md](references/composition-and-trust.md) for pages, dense application surfaces, AI output, legal or financial data, sources, destructive actions, responsive prioritization, or product copy.
- Read [registry-and-engines.md](references/registry-and-engines.md) before adding a component, dependency, interaction engine, registry item, or reusable public API.

Do not load every reference merely because it exists.

## Follow the build workflow

### 1. Write an implementation contract

Translate the request into a short contract before touching JSX or CSS:

1. Name the user and the job they are trying to complete.
2. State the one action or conclusion the screen must make obvious.
3. Identify the authoritative data and what the interface must not infer.
4. Estimate interaction frequency: constant, occasional, or rare/editorial.
5. List the required states, viewports, input methods, themes, and motion preference.
6. Define observable completion criteria.

Infer low-risk gaps from repository evidence and label the inference. Ask only when a missing answer would materially alter architecture, data meaning, or user safety.

### 2. Discover the host

Inspect before creating:

- Locate global styles, semantic tokens, fonts, theme providers, layout shells, component registries, icon systems, and motion utilities.
- Search for components by behavior and anatomy, not only by the requested name.
- Inspect current dependencies before recommending a new engine.
- Read nearby tests and visual fixtures to learn the repository's actual conventions.
- Record the baseline route and capture a before-state when practical.
- Confirm the framework version from the repository and read its local documentation when available.

Produce a small reuse map: `reuse`, `compose`, `refine`, `adopt`, or `discard`. Do not start implementation until this map makes clear why a new surface or primitive is necessary.

### 3. Establish design authority

For `Porcelain-native`, apply the closed profile in [porcelain-profile.md](references/porcelain-profile.md). For `host-native`, map the host's tokens to semantic roles and keep its recognizable authorship.

Resolve conflicts in this order:

1. Domain truth and user safety.
2. Accessibility and platform semantics.
3. Explicit repository contracts.
4. Existing public APIs and design tokens.
5. Porcelain recommendations.
6. Visual-reference details.

Translate references structurally. Preserve hierarchy, continuity, feedback, and interaction logic; reject borrowed colors, fonts, spacing, and effects that conflict with the selected mode.

### 4. Design states before styling

Write a state matrix for every data-bearing or interactive surface. Cover the states that apply:

- initial, loading, partial, populated, empty, error, stale, offline;
- default, hover-capable, focus-visible, active, open, selected, disabled;
- filtering, no results, interrupted, success, retry, cancellation;
- permission denied, destructive confirmation, irreversible completion;
- AI queued, working, citing, uncertain, blocked, failed, human-reviewed.

Define which state owns focus, which element announces change, what remains readable without color, and what happens at the narrowest supported viewport. Implement explicit states rather than treating missing data as empty success.

### 5. Build the semantic skeleton

- Use native elements and established accessible primitives before custom event systems.
- Keep reading order correct before introducing columns, sticky positioning, or visual reordering.
- Keep server-rendered content on the server when the framework supports it; isolate client code around actual interaction boundaries.
- Keep authoritative calculations, legal conclusions, eligibility, pricing, and permissions out of presentation code.
- Make labels, instructions, errors, and source relationships programmatically available.
- Preserve native scrolling. Never steal initial focus or scroll on mount.

Render the unstyled or minimally styled structure and verify that it remains understandable with CSS, motion, images, and decorative canvas disabled.

### 6. Compose with a closed vocabulary

- Create hierarchy with type, spacing, alignment, and surface before adding color or effects.
- Use semantic tokens instead of raw color values or one-off near-duplicates.
- Keep a small, explicit scale for typography, spacing, radii, controls, borders, shadows, icon sizes, durations, and easing.
- Give each screen one dominant idea and one obvious primary action.
- Keep secondary surfaces quiet. Reserve visual intensity for state, selection, or task-critical emphasis.
- Keep repeated components visually authored by the same system: identical density, icon grammar, focus treatment, and copy voice.
- Make mobile a prioritization decision, not a shrunken desktop composition.

If a local exception is genuinely necessary, document why it cannot be represented by an existing token. Do not promote a one-off optical adjustment into a global token.

### 7. Add interaction with causality

Read [interaction-and-motion.md](references/interaction-and-motion.md), then state the purpose and frequency of each non-trivial animation.

- Animate only when motion explains origin, destination, continuity, hierarchy, direct manipulation, or completion.
- Distinguish pointer, keyboard, touch, and programmatic activation. Do not replay pointer physics for keyboard input.
- Keep hover behavior behind actual hover capability and never make hover functional.
- Give overlays a visual origin near their trigger and return focus correctly on dismissal.
- Provide an immediate, stable reduced-motion route that preserves information and state.
- Prefer transform and opacity; measure before animating layout and avoid long main-thread work.
- Make interruption, rapid reversal, cancellation, and visibility changes first-class cases.

Use CSS for small deterministic transitions. Use an existing motion engine for exit coordination, shared layout, gestures, springs, or interruption only when it buys behavior the host does not already solve.

### 8. Encode trust in the interface

Apply [composition-and-trust.md](references/composition-and-trust.md) to AI, legal, financial, health, security, or other consequential data.

- Separate source facts, model output, system status, and human decisions.
- Show provenance, timestamp or freshness, scope, uncertainty, and review state when they affect interpretation.
- Communicate state through text and shape; use hue as reinforcement rather than the sole carrier.
- Keep destructive and irreversible actions explicit, reviewable, and recoverable when possible.
- Never let animation imply truth, approval, security, finality, or a domain conclusion that the system has not established.
- Use realistic, deterministic content in the product's locale. Do not hide weak states behind lorem ipsum.

### 9. Write the tests as part of the component

The author of the change owns its tests.

- Test semantics and state transitions, not implementation trivia.
- Exercise keyboard, pointer, touch-relevant logic, focus return, dismissal, cancellation, and error recovery where applicable.
- Cover deterministic loading, empty, error, long-content, and narrow-width cases.
- Verify reduced motion and theme behavior for motion- or token-sensitive work.
- Add a regression fixture for the exact defect or design risk that motivated the change.
- Verify reusable or registry artifacts in their installed/consumed form, not only inside the source repository.

### 10. Pass the visual gate

Follow [quality-gate.md](references/quality-gate.md). At minimum:

1. Run the relevant formatter, static analysis, typecheck, tests, and production build.
2. Start the production-like application and visit every changed route.
3. Capture deterministic screenshots for the required theme, viewport, state, and motion-preference matrix.
4. Capture browser console errors and page errors.
5. Inspect the images at normal scale and zoomed detail with an adversarial eye.
6. Fix root causes, rerun the affected checks, and inspect the new render.

Never describe a gate as passed if it was skipped, unavailable, or only partially run.

## Respect hard limits

- Do not copy a reference's skin or reproduce proprietary assets. Extract principles and rebuild in the selected design language.
- Do not introduce a second token system, icon family, overlay stack, form model, or motion library casually.
- Do not use color as decoration in dense product UI or as the only expression of status.
- Do not put meaningful instructions, metadata, disclaimers, or errors in low-contrast decorative text.
- Do not truncate useful content when layout space exists. Pair unavoidable truncation with an accessible full-value path.
- Do not add continuous animation without pause, visibility, reduced-motion, and cleanup behavior.
- Do not replace native scrolling with theatrical scroll behavior in task-oriented product surfaces.
- Do not trade keyboard, touch, responsive, or reduced-motion behavior for visual similarity.
- Do not claim production readiness from lint, types, tests, or a build alone.

## Return the delivery contract

End the task with a compact evidence report containing:

- `Mode`: `Porcelain-native` or `host-native`, plus the reason.
- `Outcome`: what became clearer, safer, faster, or more coherent for the user.
- `Reuse`: primitives kept, composed, refined, adopted, or deliberately rejected.
- `Implementation`: changed files and important state/API decisions.
- `Verification`: exact commands and visual matrices that passed.
- `Evidence`: routes and rendered states inspected.
- `Limits`: anything not run, blocked, inferred, or left as follow-up.

Lead with the outcome. Report gaps plainly; do not convert an unverified assumption into a success claim.

## Definition of done

Declare the work complete only when all applicable statements are true:

- The primary job and action are obvious without explanation.
- The result follows one design authority and looks authored by one system.
- Required data, interaction, error, and trust states exist and are truthful.
- Reading order, semantics, keyboard, focus, touch targets, contrast, and reduced motion are sound.
- The narrowest supported viewport has no accidental overflow, overlap, clipped action, or hidden essential content.
- Motion is causal, bounded, interruptible, and absent where frequency makes it noise.
- No unnecessary primitive, dependency, token, or public API was added.
- The author supplied relevant functional and regression coverage.
- Production build and rendered-route checks pass with no new console or page errors.
- The final screenshots were actually inspected after the last change.
- The evidence report names every skipped or unresolved gate.
