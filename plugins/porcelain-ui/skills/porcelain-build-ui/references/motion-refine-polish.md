# Motion commands: refine and polish

Two token-alignment passes for motion. Run them over an existing surface, not
as a first draft. They do not invent transitions; they align what exists to the
closed motion vocabulary and layer the standard interaction rules. Read
[interaction-and-motion.md](interaction-and-motion.md) first for the vocabulary
these commands enforce.

Both passes are conservative: prefer the nearest existing token to a new value,
prefer removing an animation to inventing one, and preserve every reduced-motion
and accessibility branch. Report what changed and why; never silently rewrite
timing the author chose deliberately.

## refine — align motion values to tokens

Trigger phrases: "refine the motion", "align these transitions to tokens",
"why is this duration off".

Scan the surface for ad-hoc motion values and snap each to the closed system:

1. **Inventory.** Collect every duration, easing, delay, spring, transform
   origin, and radius/shadow used *inside a transition* across the changed
   files. Include values hidden in inline styles, CSS variables, and animation
   engine props.
2. **Classify each against the vocabulary.** Durations to the fast/base/
   deliberate set; easings to the out/in-out/drawer curves; springs to the
   named presets; press feedback to the pointer-only scale band. Flag anything
   outside the set, including near-duplicates a few milliseconds apart.
3. **Snap to the nearest coherent token**, not to a new one. A `240ms` becomes
   the base duration; a hand-tuned cubic-bezier becomes the matching named
   curve. Keep an out-of-band value only when it solves a measured problem, and
   document that exception beside the code.
4. **Correct disallowed shapes** surfaced on the way: `ease-in` on an element
   that must acknowledge the user, `scale(0)` starts, transform animated by CSS
   variable on a parent, layout-driving properties where transform/opacity would
   express the same result, stagger below the perceptible floor.
5. **Report drift**, not just fixes: list every value moved, the token it moved
   to, and any exception kept with its justification.

`refine` changes values, never structure. If a transition needs a different
mechanism (CSS vs the motion engine), that is a `polish` or build concern.

## polish — layer the open/close and hover rules

Trigger phrases: "polish the interactions", "make these overlays behave",
"apply the standard motion rules".

Layer the system's interaction rules onto every interactive surface, matching
tokens as you go. For each control, overlay, and disclosure, ensure:

- **Origin.** Spatial motion begins at its trigger; overlays carry a
  transform-origin tied to the active trigger; a surface morphs between modes
  rather than unmounting one popover to mount an unrelated replacement.
- **Open/close asymmetry.** Exit is faster than enter; enter and exit paths
  mirror; identity survives interruption and rapid reversal from current
  presentation values, never restarting from zero.
- **Hover and press.** Hover styling is gated to real hover and fine pointer and
  is never the only path to disclosure; press scale (`0.97–0.98`) fires for
  pointer activation only, not keyboard.
- **Height and filtering.** One surface persists while result or content height
  changes; the query field and focus position are preserved; the overlay is not
  remounted per keystroke.
- **Focus choreography.** Focus moves only after a user-initiated closed→open
  transition, without scroll jump, and returns to the invoking control on close;
  the trigger's accessible name stays stable across visual states.
- **Reduced motion.** Every rule above has a reduced-motion route that lands on
  the final semantic state, keeping color/opacity/visibility changes and
  dropping translation, scale, and choreography — verified separately.

`polish` adds behavior and aligns its timing to tokens; it does not add
decorative motion. If a surface has no accessible primitive underneath, that is
a build task before polish, not something polish papers over.

## Order and verification

Run `refine` before `polish`: align the vocabulary, then layer behavior on a
clean base. After either pass, verify motion adversarially per
[interaction-and-motion.md](interaction-and-motion.md) — at normal speed, and
frame by frame when an origin, crossfade, or morph is in doubt — and confirm the
reduced-motion route. A green token audit is not visual proof.
