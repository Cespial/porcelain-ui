# Porcelain adversarial review rubric

Use this rubric to inspect consequences, not to manufacture checklist volume. Apply repository-specific contracts first; use these criteria where the product does not define a stricter rule.

## Contents

1. [Product correctness and trust](#1-product-correctness-and-trust)
2. [Critical journeys and input paths](#2-critical-journeys-and-input-paths)
3. [Accessibility](#3-accessibility)
4. [Visual system and hierarchy](#4-visual-system-and-hierarchy)
5. [Responsive and content resilience](#5-responsive-and-content-resilience)
6. [Motion](#6-motion)
7. [Performance](#7-performance)
8. [Tests and implementation quality](#8-tests-and-implementation-quality)
9. [Reference comparison](#9-reference-comparison)
10. [Evidence calibration](#10-evidence-calibration)

## 1. Product correctness and trust

Verify the interface tells the truth before judging whether it looks refined.

| Inspect | Adversarial questions | Strong evidence |
| --- | --- | --- |
| Domain semantics | Do labels, units, dates, totals, legal or operational statuses, and state transitions mean what users believe they mean? | Product contract, domain fixture, state transition trace |
| Source and provenance | Can users distinguish source data, user input, inference, and AI-generated output? Are citations attached to the claims they support? | Rendered state plus data contract or source trace |
| Confidence and uncertainty | Does the UI expose uncertainty, staleness, partial results, or missing evidence without overstating certainty? | Success, partial, stale, and error states |
| Permissions and scope | Does the surface reveal or imply data beyond the current user's role, tenant, matter, or consent? | Role matrix, authorization response, safe test accounts |
| Consequential actions | Are target, scope, cost, reversibility, and finality clear before submission? Is confirmation proportional to consequence? | End-to-end non-production journey |
| Recovery | Can users understand failure, preserve valid work, retry safely, and obtain support or an alternate path? | Failed-request and offline simulations |
| State communication | Are pending, saved, synced, approved, signed, submitted, and completed states distinct in both wording and behavior? | State model compared with rendered labels |
| Data integrity | Do sorting, filtering, pagination, rounding, timezone, localization, and optimistic updates preserve meaning? | Known fixtures and boundary-value checks |

Treat the following as likely blockers when substantiated:

- A legal, financial, health, identity, permission, or AI-provenance state is materially false or ambiguous.
- An irreversible action lacks target or scope clarity, or a retry can duplicate the action.
- A success message appears before durable completion without disclosing the pending state.
- Color, iconography, or placement makes a warning resemble a confirmation.
- Important disclaimers, citations, limitations, or state metadata are visually demoted below readable contrast.

## 2. Critical journeys and input paths

Map each primary journey as `entry → action → feedback → completion → recovery`. Test the paths promised by the product rather than pointer-only happy paths.

### Pointer and touch

- Verify hit targets remain usable at supported touch widths and do not overlap adjacent targets.
- Verify hover is enhancement, not the only way to discover content or actions.
- Verify drag, swipe, long-press, and precision gestures have discoverable alternatives where required.
- Verify overlays tolerate outside click, nested interaction, scroll, virtual keyboard, and repeated open/close cycles.
- Verify pressed, selected, pending, and disabled states cannot be confused.

### Keyboard

- Traverse in reading and task order without inaccessible positive `tabindex` sequencing.
- Verify every action is operable with its expected key and does not require a pointer.
- Verify visible focus never disappears behind sticky regions, clipping, or an overlay.
- Verify Escape, arrow-key, Home/End, Enter, and Space behavior matches the widget pattern actually implemented.
- Verify focus enters modal surfaces intentionally, remains where required, and returns to the invoking control.
- Verify shortcuts do not fire while typing, conflict with assistive technology, or lack a discoverable alternative.

### Re-entry and concurrency

- Repeat actions quickly. Check duplicate submission, stale optimistic state, lost updates, and disabled controls that never recover.
- Navigate back, refresh, deep-link, and reopen when the product promises persistence.
- Exercise cancellation and interruption. Verify intermediate UI does not claim a completed result.

## 3. Accessibility

Use semantics, keyboard exercise, accessibility-tree inspection, automated checks, and target assistive technology where available. Automated tools are a floor.

| Dimension | Verify | Common release risk |
| --- | --- | --- |
| Structure | Landmarks, heading order, lists, tables, and reading sequence convey the same hierarchy as the visual layout. | Visual order conflicts with DOM order; interactive `div` replaces a native control |
| Names and descriptions | Every control has a stable, specific accessible name; help and error text are programmatically associated. | Icon-only action is unnamed; repeated “More” controls lack context |
| State and value | Expanded, selected, checked, current, busy, invalid, progress, and live changes are exposed when relevant. | Visual state changes while the accessibility tree remains stale |
| Forms | Labels persist; required state and format are clear before error; invalid focus and summary behavior are predictable. | Placeholder substitutes for label; error is color-only or detached |
| Focus | Focus is visible, ordered, unobscured, restored, and not stolen on initial load. | Trap, loss, scroll jump, or background focus under modal content |
| Contrast | Text, icons carrying meaning, focus indicators, and control boundaries meet the applicable standard in every supported theme and state. | Disabled or muted content still carries required information but becomes unreadable |
| Reflow and zoom | Content remains usable at supported zoom and text spacing without two-dimensional scrolling except for intrinsically tabular or spatial content. | Sticky UI covers controls; labels truncate without access to the full value |
| Time and motion | Time limits can be extended where required; auto-updating content and animation can be paused or reduced. | Countdown or motion blocks comprehension or triggers discomfort |
| Media | Captions, transcripts, text alternatives, and audio controls match the content's role. | Informative video or chart has no equivalent |
| Target usability | Targets have adequate size or spacing and remain operable under magnification and touch. | Small adjacent icon controls cause accidental activation |

Do not assert standards conformance without testing the declared conformance target. Cite the criterion or product contract only when it directly applies.

## 4. Visual system and hierarchy

Judge coherence against the host system, not against a generic aesthetic.

- Verify tokens, typography, radii, shadows, icon family, spacing, and motion vocabulary come from the established system or a documented exception.
- Verify hierarchy survives squinting: primary action, content, state, and supporting metadata should not compete equally.
- Verify color communicates a stable meaning and is not the sole carrier of state.
- Verify density matches the task. High-stakes or comparative data may be compact; decisions and recovery need breathing room.
- Verify content is realistic, deterministic, and domain-appropriate. Placeholder content can hide overflow and trust defects.
- Verify separators, shadows, gradients, glass, and decorative motion earn their visual cost.
- Verify interactive affordances do not depend on decorative ambiguity.
- Verify truncation is a last resort and full information remains accessible where the value matters.
- Verify the component looks authored by the same system at rest, focus, open, error, empty, loading, and disabled states.

Treat “different but attractive” as a system-coherence concern only when the difference has a clear consistency or usability cost.

## 5. Responsive and content resilience

Use the visual state matrix for concrete coverage. Inspect beyond clean breakpoint snapshots:

- Width just below and just above layout transitions.
- Short and long localized labels, long unbroken strings, high digit counts, missing values, and large lists.
- Browser zoom and text-spacing changes.
- Mobile browser chrome, safe-area insets, virtual keyboard, and dynamic viewport height where relevant.
- Sticky headers, bottom actions, anchored popovers, toasts, dialogs, drawers, and nested scroll containers.
- Loading-to-content size changes, late fonts, images, and asynchronous badges.
- Landscape touch layout and coarse pointer behavior when the product supports them.

Look for overlap, occlusion, accidental horizontal scroll, clipped focus rings, orphaned labels, misleading truncation, inaccessible off-canvas content, layout jumps, and controls that detach from their subject.

## 6. Motion

Review motion as behavior with an origin and recurrence, not as isolated durations.

### Origin

- Verify spatial motion begins from the control, object, edge, or state change that caused it.
- Verify popovers and menus transform from the anchor; drawers respect their edge; shared objects preserve continuity.
- Flag animation that appears from an unrelated center or direction and weakens cause-and-effect.

### Frequency

- Count how often the motion occurs in a realistic session, not only in a demo.
- Reserve expressive motion for rare, meaningful transitions. Keep repeated controls fast and quiet.
- Flag replay on every render, scroll oscillation, perpetual decoration near working content, and repeated stagger that taxes routine use.

### Control and continuity

- Verify animation can be interrupted, reversed, and rapidly retriggered without teleporting or queueing stale transitions.
- Verify enter and exit preserve object identity and do not delay access to urgent controls.
- Verify focus, hit testing, and semantic state match the visible state throughout the transition.
- Verify loading animation does not imply progress the system cannot measure.

### Reduced motion and performance

- Exercise the reduced-motion preference. Replace nonessential spatial movement; preserve necessary state communication.
- Verify motion does not depend on layout-thrashing properties when transform or opacity can express the same result.
- Inspect dropped frames and main-thread contention on representative hardware when motion is critical.
- Do not approve motion from source constants alone. Inspect it at normal speed and, when diagnosing, frame by frame.

## 7. Performance

Measure before declaring a regression. Record device, network, build mode, route, sample count, and baseline.

| Surface | Inspect | Evidence |
| --- | --- | --- |
| Loading | Request waterfalls, caching, streaming boundaries, skeleton fidelity, error and retry behavior | Network trace and rendered transition |
| Responsiveness | Long tasks, expensive handlers, rerender fan-out, event frequency, input latency | Profiler or performance trace |
| Stability | Layout shift from media, fonts, async content, sticky UI, and hydration | Visual trace and layout-shift entries |
| Client cost | Unnecessary client boundaries, duplicate libraries, unused code, and oversized payloads | Build or bundle report |
| Rendering | Large DOM, unbounded lists, layout reads/writes, expensive effects, and offscreen work | Runtime profile plus source trace |
| Media | Intrinsic sizing, responsive sources, decoding, priority, and meaningful alternatives | Network and layout inspection |

Use project budgets when they exist. Without a baseline, report an observed measurement and risk; do not call it a regression.

## 8. Tests and implementation quality

- Verify tests protect observable behavior and failure modes, not implementation trivia alone.
- Require coverage for each changed critical state, keyboard path, recovery path, and domain invariant.
- Prefer role and name selectors that match user perception; avoid brittle structure selectors as the only coverage.
- Verify async tests await user-visible completion and fail on unexpected console or page errors where practical.
- Verify fixtures are deterministic and represent realistic boundaries; reject reliance on current time, randomness, or network order without control.
- Verify visual tests capture meaningful open, error, selected, loading, and responsive states, not only an idle page.
- Verify reduced-motion and supported theme variants when behavior or legibility changes.
- Run the production build. Development rendering cannot expose every hydration, bundling, or server/client boundary defect.
- Distinguish a missing test from a product defect. Escalate severity when the missing test leaves a high-risk invariant unprotected or accompanies an observed regression.

## 9. Reference comparison

When a reference page, video, or screenshot is part of the contract:

1. Match viewport, scale, content density, state, theme, and playback speed.
2. Inventory behavior separately from visual skin.
3. Compare information hierarchy, interaction model, motion origin, timing, frequency, and recovery.
4. Translate the reference through the host system's tokens and domain semantics; do not demand pixel copying when it would violate the product.
5. Capture side-by-side evidence and describe consequential gaps, not arbitrary pixel deltas.

## 10. Evidence calibration

Use this hierarchy to choose wording:

| Evidence | Allowed claim | Avoid |
| --- | --- | --- |
| Stable rendered reproduction or measurement | “The control is obscured at 320 px after the keyboard opens.” | Generalizing beyond tested states |
| Source path plus contract | “This path can expose the pending state as complete.” | Saying users definitely encounter it without reproduction |
| Screenshot or recording only | “The supplied artifact shows…” | Inferring DOM semantics, keyboard behavior, or runtime cost |
| Static source only | “The implementation appears to…” | Declaring visual quality, assistive-tech support, or measured performance |
| Incomplete or conflicting evidence | “Verify whether…” | Shipping a confident defect claim |

Keep confidence independent from severity. A low-confidence P0-shaped risk is a high-priority verification task, not a proven P0.
