---
name: kaveth-web-platform-reference
description: Apply current HTML, DOM, CSS, JavaScript object, SVG, browser, and web-platform standards with progressive enhancement and security boundaries.
---

# KAVETH Web Platform: Elements, Objects, CSS & DOM

## HTML elements
- Choose elements by meaning: landmarks, headings, paragraphs, lists, buttons, links, forms, labels, fieldsets, outputs, tables, dialogs, and media.
- Use button for actions and anchor for navigation; never use a generic element as a control without full semantics and keyboard behavior.
- Respect content models, valid nesting, form ownership, label association, autocomplete, input types, and native validation behavior.
- Use custom elements only when encapsulation or reuse justifies lifecycle complexity; document attributes, properties, events, slots, and upgrade behavior.
- Avoid deprecated elements/attributes and verify current HTML Living Standard behavior.

## DOM and browser APIs
- Treat DOM nodes and event targets as untrusted runtime state. Validate assumptions and nullability.
- Prefer addEventListener with explicit cleanup, delegation only where appropriate, and AbortController for cancellable work.
- Avoid assigning untrusted strings to innerHTML/outerHTML, document.write, script URLs, or event-handler attributes.
- Use textContent and safe DOM construction for untrusted text. Apply contextual encoding at the final output boundary.
- Handle focus, selection, dialog lifecycle, history, visibility, resize/intersection observers, and storage failure explicitly.
- Do not assume browser APIs exist; feature-detect and provide a fallback for critical behavior.

## JavaScript Object model
- Distinguish own properties from inherited properties; use Object.hasOwn where appropriate.
- Treat parsed JSON, plugin payloads, API responses, and user objects as untrusted.
- Validate data against explicit schemas and reject unexpected keys for sensitive operations.
- Prevent prototype pollution: avoid unsafe deep merges, guard __proto__/constructor/prototype keys, and use safe dictionaries or Map for dynamic keys.
- Use Object.create(null) only when its semantics are appropriate; do not assume it is a normal plain object.
- Understand descriptors, getters/setters, enumerability, symbols, prototypes, and mutation side effects.
- Prefer immutable updates for shared state; use structuredClone only for supported data types and never as a security boundary.
- Serialize deliberately: JSON drops or transforms values such as undefined, functions, symbols, BigInt, dates, and cyclic references.

## CSS and rendering
- Use semantic custom properties, cascade layers, logical properties, modern layout primitives, and content-driven responsive rules.
- Verify support for container queries, nesting, :has(), color functions, popover/anchor positioning, view transitions, and other evolving APIs against target browsers.
- Keep fallback behavior for critical layout and controls. Avoid browser-specific assumptions and specificity wars.
- Use stacking contexts deliberately; transforms, opacity, filters, isolation, and positioned elements can create new contexts.
- Prevent layout shifts by reserving media space and avoiding late insertion that moves content.

## SVG and graphics
- Follow the SVG skill for viewBox, preserveAspectRatio, path geometry, gradients, masks, symbols, accessibility, sanitization, and optimization.
- Treat inline SVG as DOM content; do not inject untrusted markup.
- Test scaling, currentColor, CSS inheritance, focusability, and accessible names.

## Compatibility and verification
- Use official standards and current MDN browser-compatibility data; record browser/version when support is material.
- Test keyboard, touch, zoom, forced-colors, reduced-motion, RTL, high-density displays, and slow networks.
- Prefer stable platform APIs over polyfills; when a polyfill is necessary, assess maintenance and bundle cost.
- A standards citation does not prove implementation support. Test the actual target browser matrix.
