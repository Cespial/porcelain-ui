# Apple-motion lens

A gesture-physics lens for motion review. Use it in addition to the Motion
section of [the review rubric](review-rubric.md) whenever the change includes
drag, direct manipulation, interruptible transitions, morphing surfaces, or a
gesture that a user may reverse mid-flight. It sharpens what "feels alive" into
gates you can pass or fail against a rendered surface — never against easing
constants alone.

The lens exists because a correct token audit and a green build can still ship
motion that feels dead: an overlay that appears from nowhere, an animation that
cannot be grabbed once it starts, a drag that stops instead of flowing into its
release. Inspect at normal speed for feel; step frame by frame only to diagnose
origin, discontinuity, or timing.

## Gates

Assign pass / fail / not-applicable to each, with rendered evidence.

- **Response.** Feedback begins on pointer-down, not on release. Press uses the
  pointer-only scale band. No perceptible latency at the moment the user acts.
- **Spatial consistency.** Enter and exit paths mirror; motion originates at the
  causal control, object, or edge via transform-origin. An overlay that grows
  from an unrelated center fails, even if attractive.
- **Interruptibility.** Every animation is grabbable mid-flight and animates
  from current presentation values, never restarting from zero. Opening then
  closing before completion neither teleports nor queues a stale transition.
- **Direct manipulation.** Pointer-driven surfaces track 1:1 with pointer
  capture, respecting the exact grab offset; motion continues when the pointer
  leaves the element's bounds.
- **Velocity handoff.** A gesture's release velocity carries into the animation
  that follows it, so dragging flows into settling instead of cutting to a fresh
  fixed-duration curve.
- **Momentum projection.** A flick's resting point is projected by exponential
  decay to decide the snap target, rather than a hard distance-or-velocity
  threshold.
- **Frame smoothness.** Only transform and opacity animate on hot paths; no
  layout-driving properties, no child transforms driven by a parent CSS
  variable; per-frame change stays below the perception threshold.
- **Reduced motion.** Displacement, overshoot, and parallax are removed while
  the state change stays perceivable; the surface lands on its final semantic
  state. Verified with the preference enabled before load and during interaction.
- **Frequency.** Repeated and keyboard-initiated actions carry no expressive
  motion; expressive transitions are reserved for rare, meaningful moments.

## Evidence and severity

- Do not approve gesture motion from source constants. A spring object in the
  code is not proof the release velocity reaches it; reproduce the drag, or mark
  velocity handoff and momentum projection **unverified** rather than passed.
- A failed Interruptibility, Velocity handoff, or Direct manipulation gate on a
  primary gesture is a blocking defect, not polish: it is the difference between
  a surface that feels alive and one that feels dead.
- Reduced-motion and Frequency failures that strand comprehension or animate
  high-frequency work block by the same standard as any accessibility barrier.
- Keep confidence independent from severity. A plausible-but-unreproduced
  gesture failure is a high-priority verification task, not a proven block.

## Reference translation

When comparing against a reference recording, inventory its motion behavior
separately from its skin, then translate through the host tokens and domain
semantics. Match origin, interruptibility, velocity continuity, timing, and
frequency — not arbitrary pixel or millisecond deltas. A reference is a decision
matrix for behavior, not a target to pixel-copy.
