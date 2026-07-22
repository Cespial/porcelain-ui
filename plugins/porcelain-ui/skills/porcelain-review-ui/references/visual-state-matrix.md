# Visual state matrix

Use this matrix to make rendered inspection deliberate and reproducible. Build a risk-weighted set of observations; do not attempt every possible combination.

## Contents

1. [Create the inventory](#1-create-the-inventory)
2. [Choose coverage](#2-choose-coverage)
3. [Exercise viewports and resilience](#3-exercise-viewports-and-resilience)
4. [Exercise themes and preferences](#4-exercise-themes-and-preferences)
5. [Exercise input paths](#5-exercise-input-paths)
6. [Inspect motion](#6-inspect-motion)
7. [Capture evidence](#7-capture-evidence)
8. [Report omissions](#8-report-omissions)

## 1. Create the inventory

List only states that the surface can actually enter. Start from product and component state models rather than a generic screenshot list.

### Lifecycle states

- Initial, loading, progressive or partial result, success, refreshing, stale, empty, error, offline, permission denied, and signed-out.
- Optimistic, pending confirmation, cancelled, timed out, retried, and completed for consequential operations.

### Interaction states

- Rest, hover, focus-visible, pressed, selected, expanded or open, dragged, disabled, read-only, invalid, busy, and dismissed.
- First open, repeated open, rapid toggle, outside click, Escape, navigation away, and focus restoration for overlays.

### Content states

- Realistic default data, minimum data, maximum expected data, missing optional values, duplicate labels, long localized text, long unbroken value, large number, and large collection.
- Trust-sensitive variants: partial sources, conflicting sources, low confidence, expired data, restricted data, and irreversible action scope.

### Environment states

- Supported theme, color-scheme, contrast mode, reduced-motion preference, zoom, text spacing, locale, input modality, and network condition.

## 2. Choose coverage

Avoid a full Cartesian product. Select combinations by risk:

1. Cover every primary journey in its default viewport and theme.
2. Cover every blocking or destructive state at narrow and desktop widths.
3. Cover every overlay at the narrowest supported width, with long content and visible focus.
4. Cover changed motion in normal and reduced-motion modes.
5. Cover each supported theme for states whose contrast or tokens differ.
6. Cover each promised input path on at least one complete primary journey.
7. Add pairwise combinations around known risk boundaries: error + narrow, keyboard + dialog, dark + disabled, long text + selected, loading + layout transition.

Record why each combination was selected. Increase coverage when one state shares untested layout, state, or animation machinery.

## 3. Exercise viewports and resilience

Use the project's support matrix first. When none exists, start with these diagnostic widths and adjust to actual breakpoints:

| Mode | Diagnostic viewport | Purpose |
| --- | --- | --- |
| Narrow touch | 320 × 720 | Minimum-width pressure, target collisions, overflow |
| Common touch | 390 × 844 | Mobile composition, drawer and bottom-action behavior |
| Medium | 768 × 1024 | Breakpoint transitions, tablet and split layouts |
| Desktop | 1280 × 800 | Primary desktop hierarchy and reference capture |
| Wide | 1440 × 900 | Line length, max-width, floating surfaces, unused space |

Also inspect one pixel below and above each changed breakpoint. Do not treat device presets as a substitute for boundary testing.

For relevant states:

- Zoom to 200% or the project's declared target and verify reflow, focus visibility, and operation.
- Increase text spacing or use long localized content.
- Open the virtual keyboard or emulate its reduced viewport for fixed and sticky actions.
- Inspect safe-area edges, mobile browser chrome, landscape touch, and dynamic viewport height when applicable.
- Scroll every container to its beginning and end. Verify nested scrolling, sticky elements, scroll lock, and restored position.
- Resize while an overlay is open and while asynchronous content arrives.

Reject screenshots that hide horizontal overflow outside the captured viewport. Inspect the document's scroll dimensions and off-canvas focusable content.

## 4. Exercise themes and preferences

- Capture every supported theme for the primary state and all states with distinct semantic color.
- Inspect system-theme transitions if the product follows the OS.
- Verify text, control boundaries, focus rings, overlays, charts, selection, disabled state, and elevation in each theme.
- Enable forced-colors or the supported high-contrast mode when it is part of the target.
- Enable reduced motion before page load and again during interaction when the platform permits dynamic changes.
- Verify preference changes do not strand state, skip required feedback, or cause hydration mismatch.

## 5. Exercise input paths

### Pointer

- Hover into and out of trigger and floating content.
- Press, drag away, release, double-click, and rapidly repeat where relevant.
- Verify cursor and hit region match the visible affordance.

### Keyboard

- Begin from the browser chrome or document start; do not place focus with devtools and call the path complete.
- Traverse forward and backward, activate, cancel, navigate composite widgets, and restore focus.
- Capture at least one screenshot with visible focus for each changed control family.

### Touch or coarse pointer

- Exercise edge targets, scroll-versus-swipe conflicts, press feedback, long labels, and adjacent controls.
- Verify hover-only content has an alternate path.

### Assistive technology

- Inspect the accessibility tree and computed name, role, state, and relationships.
- Exercise the target screen reader when release commitments or risk require it.
- Record the platform, browser, assistive technology, and version. Do not generalize one pairing to all pairings.

## 6. Inspect motion

Record temporal evidence for each changed transition:

| Property | Question |
| --- | --- |
| Trigger | What user or system event starts it? |
| Origin | Does movement emerge from the causal control, object, or edge? |
| Destination | Does the final location and state remain clear? |
| Frequency | How many times does a normal task replay it? |
| Continuity | Does identity survive enter, exit, interruption, and reversal? |
| Latency | Does animation delay input, feedback, or access to urgent controls? |
| Semantics | Do focus, hit testing, and accessibility state match the visual frame? |
| Reduced motion | Is nonessential displacement removed while state change remains perceivable? |
| Runtime | Does it avoid dropped frames, layout churn, and expensive work on repeated events? |

Inspect at normal speed for feel. Use slow playback or frame stepping only to diagnose origin, discontinuity, occlusion, or timing. Do not evaluate motion solely from easing and duration constants.

Test rapid reversal: open then close before completion, switch targets during movement, and retrigger after interruption. Flag queued animations, flashes, teleportation, stale exit content, or input blocked longer than the visible transition.

## 7. Capture evidence

Name artifacts so another reviewer can reproduce the state:

`<surface>__<state>__<viewport>__<theme>__<input>.<ext>`

For each screenshot or recording, store or report:

- Commit or build identifier.
- Route and fixture or account role.
- Viewport, device scale factor, zoom, theme, locale, and motion preference.
- Input path and exact state setup.
- Expected and observed behavior.
- Console, page, request, or hydration errors relevant to the state.

Capture the whole context before cropping a detail. A crop can prove a local pixel issue but cannot prove absence of overlap or hierarchy defects elsewhere.

For reference comparisons, capture both surfaces at equivalent scale and state. Annotate differences with text outside the evidence image when possible; annotations must not cover the defect.

## 8. Report omissions

Declare every unverified matrix axis explicitly. Use this format:

```text
Unverified: screen-reader announcement in the async error state
Reason: target assistive technology unavailable in the review environment
Risk: users may receive no recovery feedback
Release effect: Block for the declared accessibility gate | non-blocking follow-up for advisory review
```

Do not replace missing coverage with “appears fine.” For release readiness, block when an unverified state is critical, high-stakes, newly changed, or mandated by the product contract.
