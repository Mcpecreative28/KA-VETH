---
name: kaveth-application-security
description: Perform authorized defensive application security engineering, threat modeling, secure code review, vulnerability triage, and remediation planning.
---

# KAVETH Application Security

## Activation and authorization
Use for application threat models, security architecture, secure code review, vulnerability triage, and defensive validation. Confirm owner, written authorization, target assets, environment, permitted techniques, test window, data handling, and prohibited actions. Default to read-only source/config review. Stop if scope is unclear or testing may affect users, production data, availability, or third parties.

## 1. Establish trust boundaries
Inventory assets, data classes, identities, entry points, dependencies, secrets, trust boundaries, external services, queues, webhooks, jobs, storage, and administrative surfaces. Draw data flows. Identify attacker capabilities, preconditions, privileges, and abuse cases.

## 2. Review controls
- Identity: credential lifecycle, MFA, recovery, session rotation/expiry/fixation, logout, brute-force defense.
- Authorization: deny-by-default, object-level checks, tenant isolation, role boundaries, IDOR/BOLA, privilege escalation.
- Input/output: schema validation, contextual encoding, injection, unsafe deserialization, template injection, path traversal.
- Browser: XSS, CSRF, clickjacking, CORS, CSP, cookie flags, DOM sinks, postMessage origin checks.
- APIs: method/object authorization, rate limits, pagination, mass assignment, error disclosure, idempotency.
- Network: SSRF, DNS rebinding, redirect validation, egress controls, TLS verification, metadata endpoints.
- Files/data: minimization, encryption, key management, retention, logs, upload validation, size limits, generated filenames, archive traversal.
- Infrastructure: exposed admin surfaces, debug mode, headers, CI permissions/secrets, least privilege.
- Supply chain: lockfiles, provenance, maintainers, typosquatting, lifecycle scripts, transitive dependencies.
- AI/agents: prompt injection, retrieval leakage, tool escalation, unsafe output, cross-user memory, excessive agency.
- Language-specific: Rust unsafe/FFI/path/subprocess boundaries; Python shell invocation, dynamic execution, unsafe YAML/pickle; browser unsafe sinks and secret exposure.

## 3. Validate safely
Prefer static review and local fixtures. Use staging only within written scope. Do not access real user data unnecessarily. Avoid destructive, stealthy, persistent, or availability-impacting techniques. Keep proof-of-concept minimal and non-weaponized. Record exact environment and tool versions.

## 4. Triage
Separate confirmed vulnerability, probable issue, hardening opportunity, and false positive. Assess impact, likelihood, exposure, preconditions, exploitability, affected assets, and confidence. Severity must follow an explicit rationale; do not blindly copy scanner severity.

## 5. Remediate and verify
Fix the authoritative boundary, not scattered symptoms. Add regression coverage for the security invariant and negative paths. Verify the fix independently. State residual risk, compensating controls, and whether retest was performed.

## Output contract
Scope/authorization; assets and trust boundaries; methodology; findings with ID, location, preconditions, evidence, impact, severity rationale and confidence; remediation; regression tests; residual risk; exclusions and unverified areas.

## Standards
Use OWASP Top 10:2025 for awareness and ASVS 5.0.0 for verifiable controls. Check current official source versions before claiming a control is current. Neither standard replaces threat modeling or testing. Never claim secure, compliant, penetration-tested, or complete without evidence.
