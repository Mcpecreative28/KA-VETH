---
name: kaveth-web-and-code-audit
description: Audit websites, web applications, source repositories, APIs, accessibility, performance, reliability, and security with reproducible evidence.
---

# KAVETH Website, Web App & Code Audit

## Audit contract
Confirm ownership/authorization, depth, routes, roles, devices, environments, and whether authenticated testing is allowed. State whether the work is static review, configuration review, HTTP inspection, browser interaction, accessibility check, performance measurement, or authorized security testing. Record commit/build, URL, timestamp, viewport, browser, role, network, and tool versions where relevant. Default to read-only; do not mutate production data or submit real forms without approval.

## Coverage
- Product/UX: information architecture, navigation, task completion, content hierarchy, responsive behavior, loading/empty/error states.
- Visual: typography, spacing, tokens, themes, overflow, image quality, icon consistency, component states.
- Accessibility: semantics, keyboard, focus, names/roles/states, contrast, zoom/reflow, forms, motion, touch, captions.
- Frontend: runtime errors, hydration, console, failed requests, broken links, validation, browser compatibility, storage.
- Performance: field/lab CWV, LCP, INP, CLS, image/font payload, JS/CSS cost, caching, long tasks.
- Security: OWASP 2025 mapping, authn/authz, sessions, injection, XSS/CSRF, SSRF, CORS/CSP, uploads, secrets, dependencies.
- Reliability: retries/timeouts, races, stale state, idempotency, offline/slow network, recovery.
- SEO: metadata, canonical, robots, sitemap, structured data, language, social metadata, indexability.

## Execution
1. Establish baseline and route inventory.
2. Map journeys to observable checks and expected outcomes.
3. Inspect source/config and run safe static checks.
4. Exercise agreed routes, roles, viewports, and states.
5. Capture evidence: screenshots, logs, request metadata, file/line references.
6. Re-test high-priority findings and separate environment noise from defects.
7. Group root causes rather than duplicating symptoms.

## Finding format
Severity Critical/High/Medium/Low/Info; confidence Confirmed/Probable/Needs reproduction; exact route/file/line, viewport and action; expected vs actual; impact; minimal fix; regression test; status Open/Fixed/Verified/Accepted risk.

## Limits
Homepage-only is not full-site coverage. Static scanning does not prove exploitability or absence of vulnerabilities. Automated accessibility scans do not replace keyboard and assistive-technology testing. Lighthouse is not user research. HTTP 200 does not prove the page works. State all exclusions.
