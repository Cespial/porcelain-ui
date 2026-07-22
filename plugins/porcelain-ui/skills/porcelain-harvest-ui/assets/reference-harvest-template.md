# Reference harvest: <neutral subject>

- Status: Draft
- Observed: YYYY-MM-DD, timezone
- Decision owner: <owner or unknown>
- Prepared for: <destination product/system>

## 1. Research contract

**Decision this harvest informs:**

<one decision, not a broad aspiration>

**Destination constraints:**

- Product/audience:
- Framework/runtime:
- Design-system contract:
- Required themes, locales, inputs, and viewports:
- Accessibility/performance standards:

**In scope:**

-

**Out of scope:**

-

## 2. Coverage statement

<State what was directly inspected, what was only partially accessible, and what remains unavailable. Do not summarize inaccessible artifacts as observed.>

| Coverage | Count | Notes |
| --- | ---: | --- |
| Complete | 0 | |
| Partial | 0 | |
| Indirect | 0 | |
| Unavailable | 0 | |

## 3. Source and provenance ledger

| ID | Artifact | Canonical locator | Creator/owner | Observed at | Revision/context | Access | License/rights |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S01 | | | | | | | |

### Source relationships

- <Example: S01 links to S02; S03 is a recording of S01 at a different revision.>

## 4. Method and notation

- `[O]` Direct observation
- `[M]` Measurement with method, units, and tolerance
- `[I]` Inference with confidence and alternatives
- `[R]` Destination requirement, never attributed to the source

Measurement context: <viewports, DPR, zoom, playback speed/fps, tools, theme, locale>

Important limitations: <encoding, crop, login wall, missing source, uncertain scale>

## 5. Executive findings

1. <Transferable principle linked to evidence IDs.>
2. <System gap or existing strength linked to evidence IDs.>
3. <High-value defect or reason to reject linked to evidence IDs.>

## 6. Evidence ledger

| ID | Class | Atomic claim | Source locator | Method/context | Confidence | Notes/alternative |
| --- | --- | --- | --- | --- | --- | --- |
| E-S01-001 | `[O]` | | | | High/Medium/Low | |

## 7. Inaccessible evidence and unknowns

| Source | Attempt/result | What cannot be claimed | Decision impact | Recovery path |
| --- | --- | --- | --- | --- |
| | | | | |

## 8. Atomic pattern inventory

| Candidate ID | Neutral name | User task | Evidence IDs | Smallest reusable unit | Nearest destination match |
| --- | --- | --- | --- | --- | --- |
| C01 | | | | Primitive/component/recipe/product surface/motif | |

## 9. Reconstructible specifications

> Repeat this subsection for each candidate worth retaining.

### C01 — <neutral pattern name>

**Purpose:**

<user problem and frequency>

**Evidence:**

<evidence IDs and exact source locators>

**Intent / non-goals:**

- Intent:
- Non-goals:

**Anatomy and ownership:**

| Part | Role | Owns state? | Existing primitive |
| --- | --- | --- | --- |
| | | | |

**State and event model:**

| Current state | Event | Next state | Visible change | Focus/announcement | Interruption |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

**Geometry, hierarchy, and tokens:**

- Source observation/measurement:
- Destination requirement/token mapping:
- Responsive/overflow behavior:
- Long and localized content:

**Input and accessibility contract:**

- Pointer:
- Keyboard:
- Touch:
- Assistive technology:
- Focus entry/movement/dismissal/return:
- Zoom, contrast, and forced-colors:

**Motion contract:**

| Transition | Purpose/origin | Property | Timing evidence | Interruption | Reduced-motion path |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

**Loading, empty, error, disabled, and offline states:**

-

**Lifecycle/performance constraints:**

-

**Explicit unknowns:**

-

## 10. Defect quarantine

| ID | Evidence | Observed defect or risk | Confidence | User impact | Required correction | Verification |
| --- | --- | --- | --- | --- | --- | --- |
| D-S01-01 | | | | | | |

## 11. Destination inventory and collisions

| Candidate | Existing token/primitive/component/recipe/dependency | What already works | Evidence-backed gap | Compatibility constraint |
| --- | --- | --- | --- | --- |
| | | | | |

## 12. Adoption matrix

Use exactly one primary decision: **Adopt**, **Perfect**, **Reuse**, **Compose**, or **Discard**.

| Candidate | Evidence IDs | Destination match | Decision | Rationale | Rights/dependency note | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| C01 | | | | | | Now/Next/Explore/Do not pursue |

## 13. Traceable implementation handoff

| Requirement ID | Candidate | Destination requirement | Source evidence | Verification method | Owner/status |
| --- | --- | --- | --- | --- | --- |
| R-01 | | | | | |

### Recommended sequence

1. **Now:**
2. **Next:**
3. **Explore:**
4. **Do not pursue:**

### Migration and dependency decisions

- API compatibility:
- Dependency/version/license/runtime impact:
- Rollout or deprecation:
- Exit strategy:

## 14. Verification plan

- [ ] Default, loading, empty, error, disabled, and overflow states
- [ ] Pointer, keyboard, touch, assistive technology, and programmatic activation
- [ ] Focus entry, navigation, dismissal, restoration, and announcements
- [ ] Light/dark, reduced motion, forced colors, and relevant contrast checks
- [ ] Desktop/mobile, 320 px width, zoom, long text, and localization
- [ ] Motion origin, interruption, rapid reversal, and deterministic first frame
- [ ] Performance/lifecycle: pause, cleanup, DPR, timers, network, and layout stability
- [ ] Visual fixtures inspected after build; tests are not a substitute for inspection

## 15. Copyright, license, and attribution

- Canonical attribution:
- Repository revision/license:
- Code reuse status: none / independently implemented / licensed derivation
- Assets, names, logos, or copy explicitly excluded:
- Required notices:
- Unresolved rights questions:

## 16. Open questions

| Question | Why it matters | Evidence needed | Blocks |
| --- | --- | --- | --- |
| | | | |

## 17. Definition-of-done sign-off

- [ ] Every material claim is classified and locatable.
- [ ] Unavailable evidence and unknowns are explicit.
- [ ] No static artifact is used to claim unseen behavior.
- [ ] Defects are quarantined rather than copied.
- [ ] Destination inventory precedes new-component proposals.
- [ ] Every candidate has one deduplicated disposition.
- [ ] Adopted/perfected patterns are reconstructible from this document alone.
- [ ] Requirements trace backward to evidence and forward to verification.
- [ ] Provenance, license, and copyright constraints are explicit.
