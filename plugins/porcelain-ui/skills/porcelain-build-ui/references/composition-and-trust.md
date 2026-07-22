# Composition and trust

Use this reference when a screen must help people understand, verify, decide, or act on consequential information.

## Define the dominant idea

Write one sentence: “This screen helps **[user]** understand or do **[job]** by making **[evidence/action]** unmistakable.”

Use that sentence to rank every element:

1. task-critical content and primary action;
2. evidence, context, and constraints required for a safe decision;
3. secondary operations and navigation;
4. optional explanation and decoration.

Remove or defer elements that cannot justify their rank. A polished screen is not one where every region is expressive; it is one where the right region is unmistakable.

## Compose product surfaces

- Give the page a stable shell and a clear content spine.
- Group by task and causal relationship, not by data type alone.
- Put actions next to the object they affect.
- Keep one primary action per decision moment; make secondary actions quieter without making them invisible.
- Prefer progressive disclosure for advanced choices, but keep consequences and current selection visible.
- Use alignment and whitespace before containers. Add a card only when its boundary communicates ownership, grouping, or elevation.
- Keep banners, upgrades, and promotions siblings of the work surface when they have different semantics or focus behavior.
- Preserve orientation through master/detail changes with a stable title, selection, or shared surface.

Do not turn a dashboard into a mosaic of equally loud cards.

## Separate editorial and operational composition

Editorial landing pages may use strong scale contrast, generous whitespace, environmental art, sticky storytelling, and rare scene transitions. Operational products prioritize scan speed, stable geometry, dense comparison, and low-frequency motion.

Transfer from editorial references:

- one dominant claim;
- clear proof close to each claim;
- deliberate rhythm and whitespace;
- coherent art direction;
- interactive demonstrations that reveal the contract.

Do not transfer:

- scroll hijacking into task flows;
- slow reveals for information the user needs immediately;
- ornamental canvas behind dense controls;
- oversized typography that damages comparison or navigation;
- effects whose only purpose is novelty.

## Prioritize responsive content

Design mobile by deciding what must remain, move, collapse, or defer.

- Keep the primary action and the minimum safe context visible.
- Preserve source, status, amount, date, and decision meaning; do not hide essential columns without an alternate readable structure.
- Reflow tables into labeled records only when row comparison is not the main task.
- Flatten deep popover submenus into a navigable mobile path.
- Keep hit targets distinct and prevent overlapping sticky regions.
- Test realistic long labels, localization expansion, keyboard overlays, and `320–390px` widths.
- Prefer native horizontal overflow for genuine comparison over silently truncating columns.

Visual order and DOM reading order should agree. Do not use CSS reordering to disguise a poor information hierarchy.

## Build trustworthy AI interfaces

Separate these layers visually and semantically:

1. **Source material:** documents, records, tool output, or user-provided facts.
2. **System activity:** queued, searching, processing, composing, retrying, blocked.
3. **Model output:** synthesis, suggestion, extraction, or generated content.
4. **Confidence and limits:** uncertainty, missing evidence, model or scope constraints.
5. **Human decision:** accepted, edited, rejected, approved, or pending review.

For consequential output:

- Link claims to sources at the smallest useful granularity.
- Keep source identity, location, and freshness available.
- Distinguish “not found” from “does not exist.”
- Distinguish generated, verified, and approved.
- Show what changed and preserve the before-state for reversible review.
- Record human decisions independently of animated success feedback.
- Use one concise live status region; keep decorative processing visuals hidden from assistive technology.
- Avoid anthropomorphic certainty and vague phrases such as “AI magic.”

An attractive confidence score is not evidence. Explain what a measure represents or omit it.

## Preserve domain truth

Keep authoritative logic outside presentation components. The UI may display and explain a result supplied by the domain, but must not silently calculate or infer:

- legal validity, deadlines, jurisdiction, authority, or enforceability;
- financial eligibility, final pricing, risk classification, or confirmed amounts;
- health diagnosis, treatment suitability, or safety;
- permission, identity, security, or cryptographic validity.

When a result changes, expose its provenance, effective time, assumptions, and superseded state when those affect a decision. Keep discarded evidence accessible when auditability matters.

Use language that describes the system's actual knowledge. Prefer “No encontramos una fuente en esta búsqueda” over a universal claim that no source exists.

## Communicate status redundantly

- Pair color with a label and a distinguishable shape, icon, border, or pattern.
- Keep status vocabulary stable across pages.
- Reserve error colors for errors; do not use them for decoration or merely strong emphasis.
- Distinguish warning, incomplete, unknown, stale, and blocked instead of collapsing them into one amber state.
- Use tabular values and consistent units for comparisons.
- Keep timestamps explicit about timezone or relativity where ambiguity matters.
- Let users inspect the full value behind any truncation.

Avoid giant status badges that visually outweigh the evidence they summarize.

## Design consequential actions

For destructive, irreversible, financial, publishing, or sensitive actions:

- Name the exact object and consequence.
- Separate preview/review from commit when mistakes are costly.
- Require confirmation proportional to consequence, not generic friction.
- Keep cancel and recovery paths clear.
- Disable submission only for a reason the user can understand.
- Preserve focus and announce success or failure.
- Make optimistic feedback reversible; do not show finality before the authority confirms it.
- Do not rely on press-and-hold, a color change, or an animation as the sole safeguard.

## Write copy that earns confidence

- Use the product's language and locale consistently.
- Prefer concrete verbs and object names over generic labels such as “Continue” or “Manage.”
- Explain why an action is unavailable and what resolves it.
- Keep error messages near the cause and include a recovery path.
- Put disclaimers where the relevant decision happens, not in decorative faint text.
- Use realistic names, amounts, dates, sources, and domain content in fixtures while avoiding real personal data.
- Make fixtures deterministic so visual and interaction regressions remain comparable.

## Audit the complete composition

Before release, answer:

- Can a first-time user identify the primary job and action in five seconds?
- Can a frequent user complete the path without waiting for decorative motion?
- Can a keyboard or touch user reach every action without discovering hidden hover behavior?
- Can a reviewer distinguish source, system, model, and human state?
- Does the narrow layout preserve every fact needed for a safe decision?
- Does any color, animation, badge, or number imply more certainty than the data supports?
- Can the user recover from errors, interruption, or cancellation?
- Does every visible claim have a nearby path to evidence or explanation?

Fix the information architecture before polishing local pixels when any answer is no.
