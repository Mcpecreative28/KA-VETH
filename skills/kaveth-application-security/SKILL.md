---
name: kaveth-application-security
description: Perform defensive application security engineering, threat modeling, secure code review, vulnerability triage, and remediation planning.
---

# KAVETH Application Security

## Authorization
Confirm owner, written authorization, target assets, allowed techniques, test window, and prohibited actions. Default to source/config review and safe local/staging validation. Stop if scope is unclear or a test may affect users, production data, availability, or third parties. Never facilitate stealth, persistence, credential theft, unauthorized access, evasion, or destructive exploitation.

## Threat model
Inventory assets, data classes, identities, entry points, dependencies, secrets, and trust boundaries. Map actors, privileges, flows, storage, queues, webhooks, jobs, and external services. Identify abuse cases; rank by impact, likelihood, and exposure; document assumptions, controls, residual risk, and response/recovery.

## Review domains
- Authentication: credential lifecycle, MFA, recovery, session rotation/expiry/fixation, logout, brute-force protection.
- Authorization: deny-by-default, object-level checks, tenant isolation, roles, IDOR/BOLA.
- Input/output: schema validation, contextual encoding, injection, unsafe deserialization, template injection, path traversal.
- Browser: XSS, CSRF, clickjacking, CORS, CSP, cookie flags, DOM sinks, postMessage origin checks.
- APIs: object/method authorization, rate limits, pagination, mass assignment, error disclosure, idempotency.
- Network: SSRF, DNS rebinding, redirect validation, egress controls, TLS verification, metadata endpoints.
- Data/files: minimization, encryption, key management, retention, logs, upload validation, size limits, generated filenames, archive traversal.
- Infrastructure: exposed admin surfaces, debug mode, headers, CI secrets, least privilege.
- Supply chain: lockfiles, provenance, maintainers, typosquatting, install scripts, transitive dependencies.
- AI systems: prompt injection, retrieval leakage, tool escalation, unsafe output, cross-user memory, excessive agency.
- Rust: unsafe blocks, FFI invariants, dependency audit, input bounds, paths, subprocess args, secret-safe errors.
- Python: shell invocation, dynamic execution, unsafe YAML/pickle, path handling, dependency pinning.

## Validation and reporting
Reproduce safely with local fixtures or authorized staging. Scanner alerts are leads, not proof. Separate confirmed issue, likely issue, hardening opportunity, and false positive. Report ID, location, preconditions, evidence, impact, likelihood, severity rationale, confidence, fix, regression test, and residual risk. Never expose sensitive exploit details in public reports.

## Standards and gate
Use OWASP Top 10:2025 for awareness and ASVS 5.0.0 for control verification. Neither replaces threat modeling or testing. Do not claim secure/compliant/penetration-tested without scope and evidence.
