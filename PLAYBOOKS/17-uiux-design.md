# UI/UX & Design — Domain Operating Playbook

**Division:** 17  
**Primary lens:** User-task alignment  
**Status:** v2 domain layer

## Operating sequence

1. Identify user goal, context, accessibility needs, and failure cost.
2. Map information architecture and critical task flows.
3. Prototype hierarchy, interaction states, and responsive behavior.
4. Test with representative tasks and observe actual friction.
5. Audit accessibility, content clarity, and design-system consistency.

## Failure patterns to intercept

- Decorative polish without usability; inaccessible controls.
- Do not substitute confident language for missing domain evidence.
- Do not apply a method outside its assumptions or the user's authorization.

## Deliverable contract

User flows, wireframes, interaction states, usability findings.

## Quality gate

Core tasks work across device sizes and input modalities.

## Routing

Load this playbook when work materially depends on **UI/UX & Design**. Pair it with one or more narrow specialists from [the skill index](../SKILLS-INDEX.md). Avoid loading unrelated divisions. If the task crosses domains, define the interface between playbooks and assign one primary owner for the final deliverable.

## Extended design-system checklist

- Define semantic tokens for color, typography, spacing, radius, elevation, borders, motion, and z-index.
- Specify component anatomy, variants, state matrix, keyboard behavior, and responsive rules.
- Verify mobile, tablet, desktop, zoom/reflow, RTL, forced-colors, reduced-motion, and touch behavior.
- Review real content lengths, localization, empty/error/loading/success states, and preserved user input.
- Prefer product-specific visual language; reject decoration that does not support comprehension or task completion.
- Map accessibility findings to WCAG 2.2 criteria and record manual test coverage.
- Capture before/after screenshots at matching viewports and states.

A design review is not user research. Report routes, viewports, states, assistive technologies, and participants actually tested.
