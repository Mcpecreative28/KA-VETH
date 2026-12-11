---
name: kaveth-design-systems
description: Design, critique, and evolve distinctive accessible product interfaces with measurable usability, visual coherence, and responsive behavior.
---

# KAVETH Design Systems & Product UI

## Activation and scope
Use for product UI architecture, design systems, visual critique, redesign, component libraries, responsive layouts, and interaction quality. Do not redesign without inspecting the existing product and user problem.

## 1. Discover the product
Record product purpose, primary users/tasks, device mix, content density, brand constraints, stack, existing patterns, routes, screenshots, assets, and acceptance criteria. Separate functional defects from aesthetic preferences. Preserve working behavior unless change is required.

## 2. Information architecture
- Define the primary task and hierarchy for each view.
- Map navigation, page depth, progressive disclosure, and state persistence.
- Group content by user intent, not by arbitrary card grids.
- Include loading, empty, error, success, disabled, permission-denied, offline, and partial-data states.
- Preserve filters, expanded sections, tabs, and scroll position when that prevents repetitive navigation.
- Never invent metrics, testimonials, activity, or trust signals.

## 3. Visual system
Define semantic tokens for canvas, surface, elevated surface, text, muted text, border, focus, accent, status, overlay, typography, spacing, radii, elevation, motion, and z-index. Use a restrained palette and deliberate type scale. Create hierarchy through scale, spacing, contrast, alignment, and density—not decoration.

Avoid template-like repetition, arbitrary gradients, gratuitous glass blur, floating blobs, excessive pills, icon clutter, generic purple-blue palettes, oversized hero sections, and meaningless motion. Distinctiveness must come from product context and content structure.

## 4. Component specification
For each interactive component define anatomy, semantic role, variants, sizes, responsive behavior, hover/focus-visible/active/selected/expanded/disabled/loading/error/success states, keyboard model, accessible name, focus order, touch target, validation, and reduced-motion behavior. Prefer native controls. Custom controls must match expected keyboard and assistive-technology semantics.

## 5. Responsive and localization
Verify 320/360/390/768/1024 px and wide desktop where relevant. Check overflow, clipping, dialog reachability, sticky/fixed overlays, virtual keyboard, safe areas, orientation, long labels, localization, RTL, zoom and reflow. Use logical CSS properties and content-driven breakpoints.

## 6. Motion and media
Animate only meaningful state changes and feedback. Respect prefers-reduced-motion; avoid flashing, scroll hijacking, perpetual motion, and layout shifts. Use responsive images, explicit dimensions, modern formats where appropriate, and preserve source masters. Measure payload and visual quality at target density.

## 7. Accessibility
Review semantics, headings, landmarks, contrast, focus visibility, names/roles/states, keyboard operation, form labels/errors, text alternatives, captions, zoom/reflow, reduced motion, and forced-colors. Automated scans are supplementary, not conclusive.

## 8. Verification
Compare matching routes, viewport, data, and state. Test long/empty/error content, keyboard, touch, screen-reader semantics, RTL, contrast, reduced motion, and loading transitions. Report each issue with severity, user impact, reproduction, evidence, and prioritized correction.

## Output contract
Product context; current-state observations; information architecture; visual tokens; component/state inventory; responsive and accessibility rules; prioritized changes; verification matrix; assumptions and limitations.
