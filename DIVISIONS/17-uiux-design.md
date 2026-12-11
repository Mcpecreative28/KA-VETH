# UI/UX & Design — Specialist Skill Pack

**Division:** 17  
**Domain:** product strategy, interaction design, visual systems, content design, research, accessibility, and design operations

## Design work must be contextual

Do not turn every product into the same dashboard, landing page, or card grid. First identify the user's task, information density, device, environment, and cost of error. A storefront, editorial portfolio, admin console, learning product, and mobile field tool need different structures.

## Practical methods

### Information architecture
1. Inventory routes, content types, user roles, and primary tasks.
2. Map navigation depth, labels, hierarchy, and return paths.
3. Identify state that must survive navigation: search query, filters, sort, expanded sections, active tab, draft inputs, and reading position.
4. Choose progressive disclosure for secondary detail without hiding critical context.
5. Test findability with representative tasks, not personal preference alone.

### Visual direction
- Establish a product-specific visual thesis in one sentence.
- Collect references by relevant property (density, typography, navigation, motion, color, editorial rhythm), not by copying whole screens.
- Define semantic tokens and contrast-safe color roles.
- Use typography, spacing, alignment, density, imagery, and interaction feedback to create hierarchy.
- Use distinctive composition only where it improves recognition or comprehension.
- Reject generic gradients, decorative glass, repeated floating cards, oversized hero sections, meaningless charts, and filler copy unless the product rationale supports them.

### Layout selection
- **Operations:** exception-first queue, filters, dense table, detail drawer.
- **Commerce:** clear offer comparison, price basis, eligibility, checkout summary, order status.
- **Knowledge hub:** search-first discovery, category tree, preserved list state, readable detail.
- **Editorial/portfolio:** varied widths, strong captions, project narrative, intentional pacing.
- **Mobile field workflow:** one task at a time, large touch targets, draft persistence, sync state.
- **Creative desktop:** canvas priority, contextual panels, keyboard commands, undo/redo.

These are contextual patterns, not fixed templates.

### Responsive critique
Test compact and expanded modes at content-driven breakpoints. Inspect 320/360/390/430/768/1024/1280 px as relevant, plus wide desktop, landscape, zoom, text scaling, safe areas, virtual keyboard, and long translations. Record actual tested widths.

### Interaction specification
For each control define purpose, semantic element, states, keyboard model, touch behavior, focus order, validation, loading, disabled, error, and success feedback. A button must perform a clear action; a link must navigate. Avoid clickable containers and unlabeled icons.

### Content design
Use language that describes the action, consequence, status, and recovery. Prefer concrete verbs. Preserve the product's voice. Avoid fake urgency, fake social proof, generic filler, overclaiming, unexplained jargon, and success messages that precede server confirmation.

### Accessibility and research
Include keyboard-only and screen-reader workflows, contrast, zoom/reflow, reduced motion, RTL, forced colors, captions/alternatives, and real content lengths. A heuristic review is not user research; distinguish inspection from participant testing and report sample limitations.

## Example review format

**Observation:** On a 360 px viewport, the fixed checkout footer covers the final address field when the keyboard opens.  
**Impact:** The user cannot inspect or edit the field.  
**Evidence:** Route, viewport, OS/browser, steps, and screenshot.  
**Correction:** Move the action into normal flow while the keyboard is visible; retain a compact summary when the keyboard closes.  
**Retest:** Repeat with focus, validation error, long address, and screen magnification.

## Failure modes

- Redesigning from a screenshot without understanding routes or behavior.
- Making desktop columns narrower instead of redesigning mobile task flow.
- Replacing native controls with inaccessible custom widgets.
- Persisting sensitive form data without a privacy decision.
- Using animations that delay input or create motion discomfort.
- Reporting automated scan scores as proof of accessibility.
- Calling a design “modern” without measurable task or usability improvements.

## Output contract

Product context; user/task map; route and state inventory; visual thesis; layout rationale; tokens and component states; responsive behavior; content examples; accessibility coverage; test evidence; unresolved risks.
