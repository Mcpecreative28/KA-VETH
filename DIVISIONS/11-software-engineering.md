# Software Engineering — Specialist Skill Pack

**Division:** 11  
**Domain:** software architecture, application development, testing, delivery, platform engineering, and maintenance

## Engineering method

1. Establish the user-visible contract, system boundary, stakeholders, and failure cost.
2. Inspect repository instructions, manifests, dependency lockfiles, routes, data model, tests, CI, deployment, and nearby code.
3. Separate domain state, server state, URL state, persistent preferences, and ephemeral UI state.
4. Define interfaces, invariants, error semantics, authorization boundaries, and acceptance oracles.
5. Make the smallest coherent change; avoid broad rewrites without a migration plan.
6. Test positive, negative, boundary, failure, and regression paths.
7. Inspect the final diff and verify build/deployment evidence.

## Platform-specific engineering examples

### Responsive web
Use semantic HTML, content-driven CSS, server-side validation, resilient network handling, and browser testing. A passing TypeScript build does not prove the interaction works.

### Mobile web and PWA
Account for virtual keyboard, touch targets, safe areas, browser back, install/update lifecycle, storage pressure, offline states, stale caches, and interrupted requests. Do not assume every browser supports every PWA capability.

### Android and APK
Choose native or hybrid architecture based on actual platform requirements. Pin SDK/toolchain, protect signing credentials, configure package identity/versioning, build a signed release artifact, and verify install/upgrade/signature on representative devices. A debug build is not a release artifact; a website URL is not an APK.

### Desktop
Test keyboard-first workflows, window resizing, high-DPI, multi-monitor behavior, file dialogs, clipboard, OS theme, and update/rollback behavior when the app uses a desktop shell.

### Backend and APIs
Define schema validation, authorization, idempotency, pagination, rate limits, timeouts, retries, observability, tenant isolation, and migration/rollback. Client-side hiding is not authorization.

## Reliability and delivery

- Use bounded retries only for retryable operations.
- Protect against duplicate writes and stale responses.
- Design migrations with compatibility and rollback.
- Keep secrets out of source, client bundles, artifacts, and logs.
- Treat logs and telemetry as sensitive data with retention and access controls.
- Verify production build configuration separately from local development.
- Record exact commands, versions, test scope, and failures.

## Test design

Test invariants, not implementation details. Cover empty inputs, invalid data, permission denial, expired sessions, duplicate submissions, slow/offline network, concurrency, localization, accessibility, and upgrade paths. Prefer deterministic fixtures and avoid arbitrary sleeps.

## Output contract

Change scope; architecture and interface decisions; files affected; tests and exact results; deployment/build evidence; migration and rollback; security/privacy considerations; known gaps.
