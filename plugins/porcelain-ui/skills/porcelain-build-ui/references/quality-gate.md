# Quality gate

Use this gate to prove that a UI change is releasable. Adapt command names to the host; preserve the evidence categories.

## Build the gate from repository evidence

Discover the actual commands from package scripts, CI, test configuration, and repository instructions. Do not invent a generic command when the project already defines one.

Record each gate as `passed`, `failed`, `blocked`, or `not applicable`. Include the exact reason for blocked or not-applicable entries.

## Run mechanical checks

Run all applicable checks after the final edit:

1. formatter or format check;
2. lint and repository-specific design/taste lint;
3. typecheck;
4. unit and component tests;
5. interaction and accessibility tests;
6. registry, packaging, or clean-consumer tests;
7. production build.

Run targeted checks while iterating, then run the repository's required release set. Never describe an unrelated pre-existing failure as caused by the change; also never hide it when it blocks confidence.

## Test behavior, not markup trivia

Cover the applicable contracts:

- semantic roles, names, labels, descriptions, and error relationships;
- default, populated, empty, loading, partial, stale, and failure states;
- controlled state, callbacks, and authoritative confirmation;
- keyboard navigation, focus visibility, focus movement, and focus return;
- pointer activation, cancellation, lost capture, and rapid repeated input;
- Escape, outside interaction, route change, and unmount cleanup;
- long content, localization expansion, narrow layout, and overflow;
- reduced motion, theme changes, and hydration;
- deterministic output without random or current-time drift.

Test the defect that motivated the change, not merely the happy path.

## Verify the installed artifact

For reusable packages or registry components:

- install or copy the artifact into a clean representative consumer;
- verify internal import rewriting and declared dependencies;
- verify styles, tokens, fonts, assets, and providers;
- typecheck and render the consumer form;
- confirm no foundry-only path, environment variable, or implicit global state remains.

Treat source-demo success and consumer success as separate gates.

## Render a production-like build

- Build using the host's production command.
- Serve the resulting application using its intended local production path when practical.
- Visit every changed route directly and through the user navigation path.
- Capture browser console errors, warnings introduced by the change, uncaught exceptions, failed requests, and hydration errors.
- Exercise the important state transitions after a hard reload.

Development mode alone cannot prove production rendering or hydration behavior.

## Define the visual matrix

Capture deterministic images for the combinations that can change the result:

| Axis | Minimum cases |
| --- | --- |
| viewport | narrow supported mobile and representative desktop |
| theme | every supported appearance affected by tokens |
| motion | normal and reduced for motion-bearing work |
| data | strongest happy state plus empty/error/long-content states that change layout |
| interaction | rest plus relevant open, selected, filtering, dragging, confirmation, or failure state |
| input | keyboard focus state and pointer state when they intentionally differ |

Add intermediate breakpoints for layout boundaries rather than collecting redundant screenshots at arbitrary widths.

Freeze time, network fixtures, animation clocks, and generated content where the harness supports it. Wait for fonts and stable application state before capture.

## Inspect screenshots adversarially

Look at the full page first, then zoom into dense and interactive regions. Ask:

- What overlaps, clips, wraps awkwardly, or escapes its container?
- What appears interactive but is not, or is interactive but invisible?
- Which label, value, state, or disclaimer is too faint to trust?
- Does the hierarchy reveal the correct primary action in seconds?
- Does any component look authored by a different system?
- Is a card, divider, badge, or shadow compensating for weak grouping?
- Does mobile preserve essential information and reachable actions?
- Are sticky, fixed, and floating regions competing?
- Does the open state still fit with long localized content?
- Does dark mode preserve depth and contrast rather than merely invert colors?
- Does reduced motion show the complete final state?
- Do focus rings remain visible and unclipped?

Inspect the image produced after the last fix. A previously reviewed screenshot does not validate new code.

## Perform focused manual accessibility checks

Automated rules are necessary but incomplete. Manually verify:

- logical heading and landmark structure;
- reading order and label clarity;
- complete keyboard path with visible focus;
- no keyboard trap except a correctly managed modal context;
- expected focus placement and return;
- accessible names for icon-only controls;
- status and error announcements without duplicate chatter;
- touch target separation and zoom resilience;
- information remains available without color, animation, hover, or pointer precision;
- contrast for content and meaningful non-text UI;
- no initial focus or scroll theft.

Use a screen reader for novel widgets, complex relationships, dynamic status, or consequential workflows.

## Check motion and runtime behavior

For interactive or animated work:

- verify rapid reversal and interruption;
- verify pointer and keyboard paths separately;
- verify reduced-motion output rather than only checking the media query exists;
- inspect animation origin and crossfades in slow motion when uncertain;
- ensure loops pause offscreen and when the document is hidden;
- ensure observers, timers, animation frames, and pointer capture are released;
- watch for layout shift, long tasks, repeated layout reads, and costly filters;
- confirm animation does not delay a frequent action or authoritative state.

Measure bundle or runtime impact when adding a dependency, canvas, virtualization, large asset, or client boundary.

## Fix by cause and rerun

When a gate fails:

1. Classify the root cause: semantics, data truth, layout, token drift, interaction, motion, packaging, or test instability.
2. Fix the smallest responsible layer.
3. Add or strengthen a regression test or fixture.
4. Rerun the failed gate and any dependent gates.
5. Rebuild and inspect fresh rendered output.

Do not update a snapshot to accept a defect. Update it only after independently confirming the new render is correct.

## Report evidence honestly

Return:

- commands run and their result;
- routes and states visited;
- visual matrix captured and inspected;
- browser errors observed or absence thereof;
- accessibility and interaction paths checked;
- packaging/consumer verification when relevant;
- known limitations, skipped gates, and pre-existing failures.

Use “not run” or “blocked” explicitly. Never translate missing infrastructure, time, or access into a passing result.

## Release threshold

Block release when any applicable condition remains:

- the primary task or action is ambiguous;
- consequential state is inferred or visually overstated;
- keyboard, focus, touch, reduced motion, or responsive behavior is incomplete;
- essential content overlaps, clips, disappears, or becomes low contrast;
- new console errors, page errors, hydration failures, or accidental overflow appear;
- the installed artifact differs materially from the source demo;
- production build fails;
- the latest rendered output has not been visually inspected;
- a skipped gate prevents a credible production-readiness claim.

Passing tests with an unseen render is not a release-ready result.
