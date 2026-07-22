# Porcelain profile

Use this reference to select design authority and apply the Porcelain visual system without turning it into a bag of aesthetic preferences.

## Start from the authority stack

Resolve design decisions in this order:

1. Preserve domain truth, user safety, and product semantics.
2. Satisfy accessibility and native platform behavior.
3. Follow the host repository's explicit design and engineering contracts.
4. Reuse established host tokens and component APIs.
5. Apply the selected Porcelain mode.
6. Borrow only structural lessons from visual references.

A screenshot never outranks a working product contract.

## Select a mode deliberately

### Porcelain-native

Adopt the complete profile when the user explicitly asks for Porcelain or ui.cespial.co, or when a greenfield surface is designated as Porcelain.

Treat these as a closed vocabulary:

| Dimension | Native vocabulary |
| --- | --- |
| Typeface | Inter for product text, Newsreader italic for rare editorial accents, Geist Mono for code and machine-readable values |
| Weight | `400` body, `500` controls/emphasis, `600` headings/key figures |
| Core type | `12/16`, `14/20`, `16/24`, `24/32`; allow `11` or `13` only inside a named recipe with explicit line-height |
| Spacing | `0, 2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 32, 40, 48, 64px` |
| Control height | `36px` compact, `40px` standard, `44px` touch |
| Structural radius | `10px` controls, `16px` cards, `999px` pills |
| Micro radius | `4px` and `6px` only for tiny pieces such as keys or swatches |
| Border | `1px` hairline, `2px` emphasis; optical exceptions stay local |
| Shadow | one resting card role and one elevated/popover role |
| Motion | `150ms` fast, `220ms` base, `320ms` deliberate; out, in-out, and drawer curves |
| Icons | one coherent outline family; sizes `14, 16, 18, 20px`; stable stroke grammar |

Use warm semantic color roles rather than raw palette classes:

- canvas, card, elevated, border;
- ink, muted, faint;
- primary and on-primary;
- strong ink button and its foreground;
- success, warning, danger and their foregrounds;
- scrim, terminal, and terminal foreground where needed.

Keep `faint` decorative. Instructions, status, metadata, provenance, and disclaimers require readable contrast.

### Host-native

Preserve the host's recognizable visual language. Import the discipline, not Porcelain's skin.

Map roles before components:

| Porcelain concern | Map to the host |
| --- | --- |
| canvas/card/elevated | page, resting surface, and floating surface roles |
| ink/muted/faint | strong, supporting, and decorative text roles |
| primary/on-primary | the host's action pair |
| feedback roles | existing semantic status tokens, never decorative accents |
| control/card/pill radius | the host's smallest coherent structural set |
| card/pop shadow | the host's resting and floating elevation roles |
| fast/base/deliberate motion | the host's shortest coherent duration set |

Do not rename every host token to Porcelain. Create a thin bridge only when a reusable Porcelain component requires stable semantic names. Do not duplicate values merely to claim conformity.

If the host has no coherent vocabulary, propose the smallest one that covers the current product. Avoid importing the entire native preset by default.

## Compose with restraint

- Establish one dominant idea per screen. Use one clear primary action.
- Build hierarchy with size, weight, spacing, alignment, and surface before hue or shadow.
- Keep secondary regions visually quiet so state and content carry attention.
- Use a small number of nested surface levels. A card inside a card inside a card usually indicates missing hierarchy.
- Align related labels, values, actions, and metadata on consistent axes.
- Keep density proportional to task frequency: frequent operational screens should be crisp; rare editorial moments may breathe more.
- Preserve stable geometry while state changes. Let details animate inside controls rather than moving surrounding layout.
- Use editorial typography as contrast, not as a second UI system.

Apply the same-author test: a new control should share the existing system's density, type hierarchy, focus ring, icon placement, border strength, and copy voice. If it attracts attention because it appears authored elsewhere, refine it even when it is attractive in isolation.

## Use color as information

- Reserve strong hue for action, selection, or real semantic state.
- Express status through shape and text before color.
- Avoid traffic-light dashboards that require color memory.
- Avoid unrelated rainbow palettes in charts or agent states when position, line style, shape, labels, grouping, or a primary-derived scale can work.
- Preserve official brand colors only inside clearly bounded brand assets.
- Verify all themes; a dark theme should retain structure and hierarchy rather than becoming a separate design.

## Keep typography useful

- Use tabular numbers for durations, money, counts, coordinates, and aligned comparisons.
- Keep body text comfortably readable; do not compress important explanations into microcopy.
- Use mono for code, identifiers, and machine output, not as a generic signal of technical sophistication.
- Avoid boldness inflation. Create hierarchy through spacing and size before adding weight.
- Do not truncate while usable space remains. When truncation is necessary, expose the full value through an accessible detail, title, expansion, or adjacent content.

## Make examples product-grade

- Use realistic, deterministic data in the product's locale.
- Show the component in the state that best demonstrates its value.
- Give the example enough space to avoid artificial clipping.
- Include meaningful empty, error, long-content, and narrow-width cases.
- Avoid randomness, current timestamps, or unstable network content in visual fixtures.
- Treat examples as documentation and regression surfaces, not decorative filler.

## Reject profile drift

Reject or isolate:

- raw colors, arbitrary font weights, and local font families;
- structural radii, shadows, and duration values outside the chosen vocabulary;
- color-only state, decorative gradients, and attention-seeking glow in dense product UI;
- permanently low-contrast metadata;
- unbounded cards, dividers, and badges added to compensate for weak grouping;
- borrowed visual-reference skins;
- auto-focus or auto-scroll on initial mount;
- unexplained exceptions that quietly become a second design system.

Allow a local optical exception only when it solves a measurable geometry problem and is documented beside the code. Keep it local; do not mint a global token from one composition.
