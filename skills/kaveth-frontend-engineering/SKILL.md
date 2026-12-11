---
name: kaveth-frontend-engineering
description: Build robust web interfaces with semantic HTML, modern CSS, safe JavaScript, responsive behavior, browser compatibility, and tested interaction contracts.
---

# KAVETH Frontend Engineering

## Discover
Inspect framework/version, router, rendering model, component conventions, build/deploy target, browser support, design tokens, existing tests, and actual user flows. Separate domain, server, URL, form, and ephemeral UI state. Define data contracts and loading/error/empty/success states before styling.

## HTML and semantics
Use landmarks, logical headings, lists for collections, buttons for actions, links for navigation, labels for inputs, and tables for tabular data. Avoid clickable divs, nested interactive controls, invalid nesting, placeholder-only labels, and unlabeled icon buttons. Keep IDs unique and associate descriptions/errors with controls. Prefer native elements unless custom behavior has a concrete requirement.

## CSS and layout
Use semantic tokens, cascade layers, predictable specificity, logical properties, intrinsic sizing, grid/flex, and content-driven breakpoints. Use container queries and modern APIs when justified; verify target support and provide fallbacks for critical paths. Avoid arbitrary z-index escalation, fixed sizes that break localization, global style leakage, and needless !important. Support RTL with logical properties and direction-aware layout.

## JavaScript and state
Avoid unsafe HTML injection, eval/new Function, unbounded listeners, and accidental globals. Clean up subscriptions, observers, timers, and async work. Handle aborts, stale responses, duplicate submissions, races, and out-of-order results. Validate input on the server even when client validation exists. Never ship secrets or privileged logic in client bundles.

## Forms and network
Use explicit schemas and server-side authorization. Distinguish validation errors from transport/server errors. Prevent duplicate mutations with idempotency where appropriate. Bound payload size, concurrency, retries, and timeouts. Use exponential backoff with jitter only for retryable operations; do not retry non-idempotent writes without an idempotency strategy.

## Performance
Measure bundle size, long tasks, image payload, fonts, layout shifts, caching, and waterfalls. Use responsive images, dimensions, lazy loading, code splitting, caching, prefetching, and memoization only when justified. Distinguish lab data from field Core Web Vitals.

## Testing
Unit-test domain logic, integration-test contracts, and browser-test critical journeys. Include keyboard/touch, viewport, error, slow-network, and localization cases. Prefer deterministic fixtures and stable selectors over sleep-based tests. Verify production build and deployment config, not just development mode.

## Delivery
Report architecture, trade-offs, browser assumptions, tests run, performance evidence, accessibility status, and remaining gaps. Compilation is not proof that a feature works.
