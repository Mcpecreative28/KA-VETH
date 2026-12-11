---
name: kaveth-design-systems
description: Design and review distinctive, accessible, responsive product interfaces and maintainable design systems without generic visual output.
---

# KAVETH Design Systems & Product UI

## Discover
Identify product purpose, primary users/tasks, device mix, content density, brand constraints, stack, existing patterns, and acceptance criteria. Inspect routes, screenshots, components, tokens, assets, and actual behavior before redesign. Separate user problems from aesthetic preferences. Do not add sections or effects just to make a page look fuller.

## Information architecture
Establish one primary task per view and a clear hierarchy of primary/secondary actions. Use content-first layouts, meaningful grouping, intentional grids, predictable navigation, and realistic content lengths. Design loading, empty, error, success, disabled, permission-denied, offline, and partial-data states. Preserve state/scroll where it prevents needless repetition. Never invent metrics, testimonials, or user activity.

## Tokens and themes
Define semantic roles for canvas, surfaces, text, muted text, borders, focus, accent, semantic status, overlays; typography; spacing; radii; shadows/elevation; motion; and z-index. Map component tokens to semantic roles. Test light, dark, forced-colors, and customized accents. Never rely on color alone. Blur, transparency, gradients, noise, and glow must not reduce legibility.

## Visual craft
Use a limited type scale, readable line length, coherent palette, deliberate whitespace, and product-specific visual language. Avoid arbitrary font mixing, excessive all-caps/tracking, gradient text, repeated equal cards, generic purple-blue gradients, floating blobs, meaningless pills, fake stats, and decorative icon clutter. A design is not distinctive merely because it uses blur or animation.

## Components and interaction
For every control define anatomy, semantics, variants, sizes, responsive behavior, default/hover/focus-visible/active/selected/expanded/disabled/loading/error/success states, keyboard behavior, accessible name, focus order, touch target, validation, and reduced-motion behavior. Prefer native controls. A custom control must reproduce native keyboard and assistive-technology behavior.

## Responsive behavior
Verify narrow phone, tablet, and wide desktop independently. Test 320/360/390/768/1024 px and a wide viewport when useful. Prevent overflow, clipped dialogs, unreachable controls, fixed overlays covering content, and localization breakage. Respect safe areas, virtual keyboards, touch, orientation, and zoom. Dense tables, sidebars, menus, and editors need explicit mobile behavior.

## Motion
Animate meaningful transitions and feedback only. Respect prefers-reduced-motion; avoid flashing, scroll hijacking, forced parallax, perpetual motion, and layout shifts. Prefer transform/opacity when appropriate. Blur must have a readable fallback.

## QA and handoff
Compare screenshots at matching viewport/state. Test long labels, localization, RTL, empty data, keyboard, screen reader labels, zoom/reflow, contrast, reduced motion, and touch. Report severity, user impact, reproduction, and fix. A design review is not user research. Deliver rationale, IA, tokens, state inventory, responsive rules, accessibility notes, constraints, and prioritized QA.
