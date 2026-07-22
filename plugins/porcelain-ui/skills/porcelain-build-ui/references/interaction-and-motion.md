# Interaction and motion

Use motion as behavioral explanation. Do not add it as a finishing layer after the interface is already semantically complete.

## Write the motion contract first

For each non-trivial transition, answer:

1. What changed in the product state?
2. What relationship does motion explain: origin, destination, continuity, hierarchy, manipulation, or completion?
3. How often will the user see it?
4. What happens for keyboard, touch, programmatic activation, interruption, and reduced motion?

Remove the animation when it has no clear answer to the second question. Reduce or remove it when frequent repetition makes it slower than the user's understanding.

## Use the native Porcelain timing model

Apply these values in `Porcelain-native`; map to the nearest coherent host values in `host-native`:

| Change | Default treatment |
| --- | --- |
| color, border, or small hover feedback | `150ms`, simple ease, pointer-capability gated |
| enter or exit | ease-out; typically `150–220ms`; close faster than open |
| panel, disclosure, or bounded morph | `220ms`, ease-in-out when both states remain on screen |
| deliberate editorial scene | up to `320ms` |
| drag, interruption, or living shared geometry | existing spring/gesture engine when velocity continuity matters |
| keyboard action or extremely frequent operation | immediate final state |

Do not use ease-in for an element that must acknowledge the user immediately. Avoid product interactions longer than `320ms` unless a measured physical gesture requires it.

## Separate input modalities

Track interaction intent only when the behavior differs:

- **Pointer:** allow subtle press feedback around `0.97–0.98` and spatial continuity.
- **Keyboard:** update the state immediately; keep focus visible; do not replay pointer scale or sliding direction.
- **Touch:** use explicit activation, targets of at least the host's touch size, and cancellation-safe pointer handling.
- **Programmatic:** announce meaningful status without pretending a user gesture occurred.

Gate hover styling with real hover and fine-pointer capability. Never require hover for disclosure, explanation, or action.

## Choose the smallest capable mechanism

Use CSS transitions for:

- color, border, opacity, and small transforms;
- deterministic hover, press, disclosure, and focus feedback;
- transitions that do not need coordinated exit or measurement.

Use the host's existing motion engine for:

- presence and exit coordination;
- shared-layout identity or measured auto-height;
- direct manipulation, drag, inertia, or spring continuity;
- interruption and reversal across multiple elements.

Do not add a motion library for a fade. Do not hand-build a gesture system when the existing engine already owns capture, velocity, cancellation, and accessibility edge cases.

## Preserve spatial continuity

- Make a panel appear to originate near its trigger.
- Preserve the position of stable icons and hit targets while labels or details expand.
- Morph one surface between modes when identity is continuous; avoid unmounting one popover and mounting an unrelated replacement.
- Keep the semantic DOM in the authoritative order even when cards visually regroup.
- Animate a proxy outline rather than expensive live content when a responsive preview changes dimensions.
- Keep before/after information available while explaining the transition.

Shared geometry is not permission to animate every layout change. Use it only when the user's mental model benefits from preserved identity.

## Implement overlays and disclosures completely

For dialogs, popovers, menus, drawers, and disclosures:

- Use an accessible primitive already present in the host.
- Set a transform origin tied to the active trigger when visual scale is used.
- Move focus only after a closed-to-open transition initiated by the user; prevent scroll jumps.
- Support the expected dismissal model, including Escape and outside interaction where appropriate.
- Return focus to the invoking control when the overlay closes.
- Keep the trigger's accessible name stable across visual state changes.
- Exercise rapid open/close, nested surfaces, long content, viewport edges, and route changes.
- Use auto-height carefully; keep content present semantically before animating an inner wrapper.

Do not steal focus or scroll during initial page mount.

## Design stateful microinteractions

### Buttons and icon controls

- Keep the hit target stable while icon paths, labels, or internal emphasis change.
- Use press scale only for pointer activation.
- Name icon-only controls programmatically.
- Preserve disabled semantics; never communicate disabled state with opacity alone.

### Selection and tabs

- Use a shared indicator only when it clarifies selection continuity.
- Update keyboard selection without directional spectacle.
- Do not let an animated indicator lag behind the authoritative selected state.

### Filtering and search

- Keep one surface while result height changes.
- Preserve the query field and focus position.
- Announce result count or no-results changes when useful, without excessive live-region chatter.
- Avoid remounting the complete overlay for each query.

### Feedback and completion

- Connect feedback to the action that caused it.
- Let rare confirmations carry more personality than frequent saves.
- Do not animate a value as confirmed until the authoritative state confirms it.
- Ensure toasts, banners, and inline feedback do not compete or report contradictory status.

### Destructive or sensitive interactions

- Treat hold-to-confirm as intent evidence, not authorization or a substitute for confirmation of irreversible destruction.
- Cancel on pointer up, pointer cancel, lost capture, blur, keyup, and Escape as applicable.
- Restore concealed sensitive content immediately when continuous intent ends.
- Keep an auditable state transition separate from the visual effect.

## Handle reduced motion as a designed state

Under reduced motion:

- Remove translation, scale, parallax, path travel, and choreography.
- Preserve useful color, border, opacity, and instantaneous visibility changes.
- Put the interface directly into its final semantic state.
- Draw a single stable frame for decorative canvas.
- Keep announcements, focus, and completion feedback intact.

Do not replace all motion with a slow fade. Test the reduced route separately.

## Control continuous and canvas animation

- Make continuous motion ornamental or supplementary; never make it the sole carrier of status.
- Provide a static textual state beside animated agent or processing visuals.
- Start visual fixtures from a deterministic frame.
- Pause outside the viewport and while the document is hidden.
- Cap device-pixel ratio when high resolution does not improve comprehension.
- Batch resize and paint work, avoid layout reads inside frame loops, and release observers, timers, frames, and contexts on cleanup.
- Render one frame under reduced motion.
- Avoid costly blur/filter animation and unbounded particle counts.

Use a shared absolute clock only when several decorative instances need phase continuity. Do not let the clock become the authoritative product status.

## Verify motion adversarially

Test and inspect:

- initial, hover/focus, active, open, state change, close, and overflow;
- pointer, keyboard, touch-like input, and programmatic updates;
- rapid reversal, repeated activation, cancellation, and interruption;
- normal and reduced motion;
- narrow and wide viewports;
- light and dark themes;
- background tab, offscreen pause, remount, and cleanup for loops;
- slow-motion playback for suspicious origins, crossfades, and morphs.

Reject motion that causes layout shift, obscures content, loses focus, delays frequent work, animates keyboard navigation, starts from zero scale, or leaves ghost state after interruption.
