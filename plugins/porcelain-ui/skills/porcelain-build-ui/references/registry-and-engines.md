# Registry and engine decisions

Use this reference before adding a reusable component, public API, registry item, or interaction dependency.

## Inventory before invention

Search the host by behavior, anatomy, and dependency:

- component and registry indexes;
- primitives, hooks, providers, and style recipes;
- demos, tests, stories, visual fixtures, and documentation;
- package manifest and lockfile;
- nearby product compositions that already solve part of the task.

Classify the requested pattern:

| Decision | Use when |
| --- | --- |
| `reuse` | An existing component already satisfies the contract |
| `compose` | Existing primitives cover the behavior when combined |
| `refine` | The public concept is correct but states, accessibility, motion, or responsiveness are incomplete |
| `adopt` | A genuinely new reusable concept remains after deduplication |
| `discard` | The reference detail is decorative, duplicative, off-brand, inaccessible, or wrong for the product |

Record the classification before implementation. “The reference has a separate component” is not evidence that the host needs one.

## Decide from the task, not the package name

Describe the hard behavior first:

- semantic role and keyboard model;
- focus ownership and dismissal;
- touch, gesture, cancellation, and interruption;
- positioning and viewport collision;
- virtualization, measurement, or large-data constraints;
- server rendering and hydration;
- accessibility and reduced motion;
- public API and migration cost.

Then inspect what the host already uses. Prefer one clear recommendation. Keep an established sufficient engine unless replacement buys measurable correctness, accessibility, performance, maintenance, or reduced complexity.

## Use this engine map as a question set

Do not treat this table as an automatic install list. Verify current maintenance, compatibility, license, bundle impact, and the host's existing stack before adoption.

| Task | Engine family worth evaluating | Keep the simpler path when |
| --- | --- | --- |
| color, opacity, press, small transform | CSS transitions | no coordinated exit, gesture, or measurement is required |
| presence, layout identity, gestures, springs | the host's established motion engine | CSS fully expresses the state transition |
| accessible dialogs, popovers, menus, tabs | the host's established headless primitives | native HTML provides the complete expected behavior |
| production toast stacks, pause, swipe | a mature toast engine such as Sonner | the current notification system already covers real requirements |
| command palette composition | a mature combobox/command engine such as cmdk | a normal form search is sufficient |
| OTP paste, autofill, and mobile edge cases | a focused OTP engine | the input has no specialized behavior |
| multi-container drag, sensors, collision | a mature DnD engine such as dnd-kit | direct pointer reorder is small and already correct |
| variable-height virtualization | a maintained virtual-list engine such as Virtuoso | the list is small or fixed-height |
| localized animated numbers | a focused number-flow engine | a normal formatted value update is clearer |
| syntax highlighting | the host's established highlighter such as Shiki | plain code rendering satisfies the task |

Evaluate Base UI, Radix, or other primitive systems only in the context of the host. Do not migrate a complete primitive layer because a reference prefers a different one.

## Write a dependency decision record

Before installing or replacing an engine, record:

1. The product behavior and edge cases it must solve.
2. Existing dependencies and why they are insufficient.
3. The single preferred candidate and rejected alternatives.
4. Accessibility, performance, maintenance, license, and bundle tradeoffs.
5. Server/client and framework compatibility.
6. The facade that protects product code from engine-specific APIs.
7. Migration, rollback, and test strategy.

Do not add a dependency when this record cannot identify a concrete advantage.

## Protect the public API

- Keep product semantics in the component API and engine details behind an adapter.
- Use controlled and uncontrolled patterns consistently with the host.
- Avoid mirroring every engine option into the public API.
- Expose state and callbacks the product actually owns.
- Keep domain calculations and permissions with the caller.
- Preserve focus, announcement, and reduced-motion contracts if the engine changes.
- Document defaults and unsupported cases.
- Add an escape hatch only for a demonstrated need, not hypothetical flexibility.

An engine replacement should not force every consumer to learn a new mental model.

## Package registry components completely

When the host distributes components through a registry or copy-based installer:

- Declare every internal and package dependency explicitly.
- Verify rewritten import paths in the installed output.
- Include required tokens, styles, assets, and providers through documented dependencies.
- Keep generated artifacts reproducible and free of repository-only aliases.
- Test the consumer form in a clean fixture or installation check.
- Preserve the host application's global tokens and fonts; do not overwrite them silently.
- Use a token bridge when consumers need host-native theming.
- Keep reusable source independent of private application data and secrets.
- Document framework, CSS, and runtime prerequisites.

Do not declare a registry component complete because its source repository demo renders.

## Use a token bridge for host-native reuse

Map semantic roles once at the integration boundary:

```css
@theme {
  --color-canvas: var(--host-page);
  --color-card: var(--host-surface);
  --color-elevated: var(--host-floating);
  --color-border: var(--host-border);
  --color-ink: var(--host-text);
  --color-muted: var(--host-text-muted);
  --color-primary: var(--host-action);
  --color-primary-fg: var(--host-on-action);
}
```

Adapt the syntax to the host's styling system. Include radii, shadows, control sizes, and motion roles only when the component consumes them. Do not create circular aliases or redefine a host token to itself.

## Reject registry and engine anti-patterns

Reject:

- a new primitive that differs from an existing one only in styling;
- a library added for one fade, press, tooltip, or static chart;
- two overlay, form, icon, or motion systems in the same product without a migration boundary;
- a public API coupled to engine-specific event objects or layout internals;
- a “universal” component with dozens of speculative props;
- hidden global CSS, font, provider, or theme mutations;
- registry output that only works inside the foundry repository;
- a migration justified by popularity instead of product behavior;
- hand-built infrastructure whose difficult edge cases are already solved by an established host dependency.

The correct decision often produces less code and fewer APIs than the visual reference suggests.
