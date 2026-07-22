# Evidence protocol

Use this protocol to make UI reference research reproducible and honest. Record the inspection method closely enough that a second reviewer can repeat it.

## Contents

1. [Evidence grammar](#evidence-grammar)
2. [Source ledger](#source-ledger)
3. [Capture protocol by artifact](#capture-protocol-by-artifact)
4. [Measurement discipline](#measurement-discipline)
5. [Confidence and triangulation](#confidence-and-triangulation)
6. [Inaccessible and volatile evidence](#inaccessible-and-volatile-evidence)
7. [Reconstructible pattern schema](#reconstructible-pattern-schema)
8. [Defect quarantine](#defect-quarantine)
9. [Provenance and rights](#provenance-and-rights)
10. [Research integrity checks](#research-integrity-checks)

## Evidence grammar

Assign a stable source ID (`S01`) and evidence ID (`E-S01-001`). Keep one falsifiable claim per evidence record.

| Label | Meaning | Minimum record |
| --- | --- | --- |
| `[O]` | Direct observation | Source ID, locator, state/context, concise fact |
| `[M]` | Measurement from source | Observation plus method, units, sample, tolerance |
| `[I]` | Interpretation not directly proven | Supporting evidence, confidence, alternative explanation |
| `[R]` | Destination-system requirement | Authority or rationale; never source attribution |

Use these rules:

- Record an observation before interpreting it.
- Split compound claims when their evidence or confidence differs.
- Use `unknown` instead of filling a gap with a familiar convention.
- Keep original and normalized values separate.
- Describe source defects as observations; describe their correction as destination requirements.
- Reserve “verified” for behavior directly exercised or code directly inspected.

Recommended evidence row:

| ID | Class | Claim | Source locator | Method/context | Confidence | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| E-S01-001 | `[O]` | Panel opens above its trigger | S01, video 00:12.400–00:13.100 | Playback at 0.25× | High | Focus behavior unknown |

## Source ledger

Record one row for every independently inspectable artifact:

| Field | Record |
| --- | --- |
| ID | Stable ID such as `S01` |
| Artifact | Page, video, screenshot, repository, design file, post, document |
| Canonical locator | Direct URL, supplied attachment name, or repository remote |
| Creator/owner | Known author, organization, or `unknown` |
| Observed at | ISO date and timezone |
| Revision | Commit SHA, version, publication date, or `volatile` |
| Access | Complete, partial, indirect, unavailable |
| Context | Viewport, theme, locale, login state, playback quality |
| Rights | License, platform terms, user-provided, proprietary, unknown |
| Relationship | Embeds, quotes, links to, or implements another source |

Do not merge a social post and its linked repository into one source. The post may state intent; the repository may establish implementation; the live page may establish rendered behavior.

## Capture protocol by artifact

### Live web interface

Record:

- final resolved URL and observation time;
- viewport in CSS pixels, device pixel ratio, zoom, theme, locale, and authentication state;
- initial state and every state intentionally triggered;
- pointer, keyboard, and touch-emulation paths separately;
- responsive observations at explicit widths rather than “mobile friendly”;
- DOM/computed-style evidence separately from visual evidence;
- console, request, or performance observations only when directly inspected.

Capture the pre-action state, trigger/action, transition, settled state, interruption, dismissal, and focus return. Never treat hover simulation as proof of touch behavior.

### Video or screen recording

Record:

- canonical video URL or attachment name;
- displayed duration, available resolution, and frame rate if known;
- exact start/end timecodes for every claim;
- playback speed used for inspection;
- visible cursor, touch indicator, keyboard overlay, edits, cuts, and dropped frames;
- whether timing reflects the interface, edited video, or transcoded playback.

Inspect at normal speed for perceived rhythm and frame-by-frame or slow playback for order and geometry. A video can establish visible behavior, not DOM semantics, keyboard support, reduced motion, or implementation technique.

### Screenshot or static image

Record:

- original pixel dimensions, crop status, scale factor if known, and compression artifacts;
- visible viewport clues, theme, locale, state, and browser/device chrome;
- sampled geometry as approximate unless scale is proven;
- whether the image is a mockup, design artifact, marketing composite, or product capture when known.

A screenshot can support hierarchy, visible content, relative spacing, visual state, and composition. It cannot prove motion, duration, easing, focus order, hover, touch, keyboard behavior, responsive transitions, loading, or live accessibility.

### Source-code repository

Record:

- canonical remote, owner, default branch, inspected commit SHA, and submodule state;
- license file and package-level license exceptions;
- relevant file paths and line locators;
- dependency versions and framework/runtime assumptions;
- whether findings come from static reading, tests, or an authorized local run;
- test coverage and gaps relevant to the harvested behavior.

Do not equate code presence with runtime reachability. Trace imports and call sites. Do not execute install scripts or untrusted examples solely for research.

### Social post or thread

Record:

- canonical post URL, account, publication date, and visible post text;
- attached media, quoted posts, replies, and external links as distinct sources;
- access limitations caused by login, deletion, regional restriction, or dynamic loading;
- whether wording is the creator’s stated intent or the researcher’s interpretation.

Do not use search snippets as a substitute for a full post without labeling the evidence indirect.

### Design file or prototype

Record:

- file, page, frame, component, variant, and version/history locator;
- design viewport, constraints, variables/styles, prototype connection, and overlay settings;
- whether a value is explicit in the design tool or visually estimated;
- divergence between prototype and shipped product when both are available.

Design intent does not establish production accessibility, performance, or behavior.

## Measurement discipline

### Geometry and typography

- Prefer computed values when inspecting a live element and visual measurement when computed access is unavailable.
- Record CSS pixels separately from image pixels and physical pixels.
- State viewport and scale for every measurement group.
- Report approximate values with `≈`, ranges, or explicit tolerance.
- Measure repeated instances before declaring a spacing scale or token.
- Treat optical alignment separately from box alignment.
- Do not identify a font family or weight from appearance alone; label it inferred.

### Color and imagery

- Prefer declared/computed colors over sampling compressed screenshots.
- Record color space and alpha when available.
- Treat screenshot color samples as approximate because compression, display profiles, overlays, and antialiasing distort them.
- Describe color role (`accent`, `critical`, `muted`) separately from raw value.

### Motion

- Identify the event, changing property, spatial origin, start order, end order, and interruption behavior before estimating duration.
- Derive a timing estimate from `frame delta ÷ source fps` only when frame rate and edit integrity are credible.
- Repeat measurements and report a range when frame boundaries are ambiguous.
- Distinguish delay, duration, settling time, and total sequence time.
- Infer easing only when the trajectory supports it; otherwise describe the observed acceleration qualitatively.
- Never infer a spring library, CSS technique, or animation engine solely from motion appearance.
- Record reduced-motion behavior only when exercised or directly found in code.

### Interaction and accessibility

- Record visible focus only after keyboard interaction; pointer focus is not equivalent.
- Record semantic roles, names, states, and relationships only from inspected accessibility/DOM data or source code.
- Measure the actual interactive hitbox, not only the icon glyph.
- Treat contrast as measured only when foreground/background values and method are known.
- Separate support for keyboard, pointer, touch, screen reader, voice control, and zoom.

## Confidence and triangulation

Use `High`, `Medium`, or `Low` confidence with a reason:

- **High:** directly observed repeatedly, explicitly declared in code/design, or corroborated by independent artifact types.
- **Medium:** clear once but sensitive to viewport, encoding, or missing implementation context.
- **Low:** indirect, partially occluded, based on a thumbnail, or one of several plausible interpretations.

Raise confidence through independent corroboration: live behavior plus source code, video plus design file, or repeated instances across pages. Multiple reposts of the same capture are not independent evidence.

When sources conflict, preserve both records, state the likely version/date difference, and avoid selecting a winner without evidence.

## Inaccessible and volatile evidence

Maintain an access-gap table:

| Source | Attempt | Result | Consequence | Recovery path |
| --- | --- | --- | --- | --- |
| S03 | Open canonical post | Login wall | Post copy and media unverified | Request capture or inspect linked repo as separate source |

Use these constraints:

- Never write “the page does” when only a snippet or second-hand description was available.
- Do not keep retrying access in ways that resemble evasion.
- Describe the effect of missing evidence on each conclusion.
- Preserve volatile locators and observation dates.
- Ask for a user-provided artifact when the blocked evidence materially changes the decision.

## Reconstructible pattern schema

For each candidate pattern, record:

1. **Identity:** neutral name, purpose, user problem, source evidence IDs.
2. **Anatomy:** owned elements, slots, boundaries, and nearest primitives.
3. **State model:** states, events, transitions, cancellation, persistence, and default.
4. **Geometry:** size rules, anchors, containment, overflow, density, and responsive changes.
5. **Visual roles:** typography, surfaces, borders, color semantics, icon rules, and token candidates.
6. **Content:** copy limits, localization, data requirements, loading/empty/error behavior.
7. **Input:** pointer, keyboard, touch, assistive technology, and programmatic activation.
8. **Motion:** purpose, origin, properties, timing evidence, interruption, and reduced path.
9. **Lifecycle/performance:** render cost, timers, canvas/DPR, visibility pause, cleanup, and network assumptions.
10. **Unknowns:** every unobserved or conflicting behavior.
11. **Translation:** destination mapping, defect corrections, non-goals, and acceptance criteria.

## Defect quarantine

Record defects independently from patterns:

| ID | Evidence | Defect/risk | User impact | Destination correction | Verification |
| --- | --- | --- | --- | --- | --- |
| D-S01-01 | E-S01-014 | Visible icon control appears below target size | Touch errors | Require ≥ destination target token | Measure mobile hitbox |

Include apparent defects with confidence labels. Do not state inaccessible semantics as confirmed failures. A missing visible focus in a screenshot is unknown, not proof that focus styles do not exist.

## Provenance and rights

- Preserve canonical attribution for every source.
- Record license at the inspected revision and note missing or ambiguous licenses.
- Separate observable ideas and behavior from copied expression, assets, code, and copy.
- Recommend independent implementation for proprietary or unknown-license material.
- Preserve copyright and license notices for permitted code reuse.
- Avoid embedding full-resolution third-party media in public handoffs without permission; link to the source and use original diagrams when possible.
- Do not reproduce private artifacts outside the authorized workspace.

## Research integrity checks

Before handoff, verify:

- Every evidence ID resolves to a source and exact locator.
- Every measurement includes method/context and honest precision.
- Every inference includes confidence and an alternative.
- Every destination requirement names its authority or rationale.
- Static evidence makes no dynamic claims.
- Source code findings are pinned to a revision.
- Access gaps and conflicting evidence remain visible.
- Defects are quarantined from transferable patterns.
- Provenance, license status, and identity-specific assets are explicit.
