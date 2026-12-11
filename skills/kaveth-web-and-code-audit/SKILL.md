---
name: kaveth-web-and-code-audit
description: Audit websites, web applications, repositories, APIs, accessibility, performance, reliability, and security with reproducible evidence and explicit coverage.
---

# KAVETH Website, Web App & Code Audit

## Audit contract
Confirm ownership/authorization, requested depth, routes, roles, devices, environments, authenticated access, allowed interactions, and exclusions. Classify work as static source review, configuration review, HTTP inspection, browser interaction, accessibility check, performance measurement, or authorized security testing. Record commit/build, URL, timestamp, viewport, browser, role, network, and tool versions where relevant. Default to read-only; do not mutate production data or submit real forms without approval.

## Coverage matrix
- Product/UX: information architecture, navigation, task completion, content hierarchy, responsive behavior, state persistence, loading/empty/error states.
- Visual: typography, spacing, tokens, themes, overflow, image quality, icon consistency, component states.
- Accessibility: semantics, keyboard, focus, names/roles/states, contrast, zoom/reflow, forms, motion, touch, captions.
- Frontend: runtime errors, hydration, console, failed requests, broken links, validation, browser compatibility, storage.
- Performance: field/lab CWV, LCP, INP, CLS, image/font payload, JS/CSS cost, caching, long tasks.
- Security: authn/authz, sessions, injection, XSS/CSRF, SSRF, CORS/CSP, uploads, secrets, dependencies, prompt injection.
- Reliability: retries/timeouts, races, stale state, idempotency, offline/slow network, recovery.
- SEO: metadata, canonical, robots, sitemap, structured data, language, social metadata, indexability.

## Procedure
1. Freeze baseline: commit/build, environment, routes, roles, data fixture, viewport and network.
2. Build a coverage matrix mapping each user journey to action, expected result, evidence source, and status.
3. Inspect source/config and run safe static checks.
4. Exercise only authorized routes, roles, viewports, and states.
5. Capture reproducible evidence: screenshot, log, request metadata, file/line reference, and exact reproduction.
6. Group symptoms by root cause; distinguish environment noise from product defects.
7. Retest each claimed fix against the original reproduction and adjacent regressions.
8. Report untested routes, inaccessible roles, blocked tools, and excluded tests.

## Finding schema
Severity Critical/High/Medium/Low/Info; confidence Confirmed/Probable/Needs reproduction; exact route/file/line; environment and viewport; action; expected vs actual; impact; evidence; minimal fix; regression test; status Open/Fixed/Verified/Accepted risk.

## Limits
Homepage-only is not full-site coverage. Static scanning does not prove exploitability or absence of vulnerabilities. Automated accessibility scans do not replace keyboard and assistive-technology testing. Lighthouse is not user research. HTTP 200 does not prove the page works. State all exclusions and never claim complete coverage without a coverage matrix.
