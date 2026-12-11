# UI/UX & Design — Domain Operating Playbook

**Division:** 17  
**Primary lens:** User-task alignment  
**Status:** v3 domain layer

## Operating sequence

1. Identify user goal, context, accessibility needs, device mix, and failure cost.
2. Inventory routes, content, navigation, roles, and persistent UI state.
3. Map task flows and choose information architecture before visual decoration.
4. Define a product-specific visual thesis, semantic tokens, and component state contracts.
5. Prototype responsive behavior for compact, medium, and expanded layouts.
6. Test representative tasks with keyboard, touch, zoom, and assistive technology.
7. Record findings, prioritize by user impact, and retest the changed state.

## Layout decisions by product context

- Operations console: exception-first queue, filters, dense table, focused detail.
- Storefront: offer clarity, price/eligibility, selection summary, checkout recovery.
- Knowledge hub: search-first navigation, category hierarchy, preserved query and reading state.
- Editorial portfolio: varied composition, useful captions, project narrative.
- Mobile field app: one task at a time, touch-friendly controls, saved drafts, explicit sync state.
- Desktop creative tool: canvas priority, contextual panels, shortcuts, undo/redo.

These are examples, not templates. Select only patterns justified by the product and verify with real content.

## State preservation

Define which state belongs in the URL, session, persistent storage, or memory. Preserve filters, expanded sections, tabs, sort, draft inputs, and scroll position when returning to a previous view. Do not persist sensitive data without a privacy and retention decision.

## Failure patterns

- Visual polish without task improvement.
- Same layout on phone and desktop with only smaller widths.
- Controls with no keyboard or assistive-technology semantics.
- Resetting user context after navigation.
- Generic filler text, fake metrics, and purposeless animation.
- Treating a heuristic review as proof of usability or accessibility.

## Deliverable contract

Task map; route/state inventory; visual thesis; layout rationale; responsive behavior; component states; copy examples; accessibility checks; prioritized findings; verification evidence.

## Quality gate

A representative user can complete the critical task across supported devices and input methods without losing required state. Report untested platforms and states explicitly.

## Routing

Load this playbook for material UI/UX work. Pair it with [Design Systems](../skills/kaveth-design-systems/SKILL.md), [Frontend Engineering](../skills/kaveth-frontend-engineering/SKILL.md), [Accessibility Engineering](../skills/kaveth-accessibility-engineering/SKILL.md), or [Cross-Platform App Engineering](../skills/kaveth-cross-platform-app-engineering/SKILL.md) only as needed.
