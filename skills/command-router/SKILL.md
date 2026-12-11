---
name: kaveth-command-router
description: Classify task intent and select safe, bounded KAVETH knowledge workflows without assuming an executable CLI or agent host.
---

# KAVETH Task Router

## Purpose
Map a natural-language task to a suitable knowledge workflow. This document does not define shell commands, slash commands, agent APIs, or an executable router.

## Resolution
1. Preserve the original request and arguments as data.
2. Identify the requested deliverable, domain, constraints, stakes, and acceptance criteria.
3. Select one primary playbook and the smallest sufficient set of specialist skills.
4. Add another domain only for a concrete dependency.
5. If the host lacks a capability, state the limitation instead of pretending to execute it.
6. Keep read, write, publish, deploy, and delete actions distinct; require approval for consequential operations.

## Task intents
- Frame and plan: requirements, dependencies, acceptance tests.
- Research: source quality, freshness, provenance, uncertainty.
- Build and debug: minimal changes, reproduction, tests, review.
- Design and frontend: hierarchy, tokens, responsive behavior, accessibility.
- Security and audit: authorization, threat model, safe validation, evidence.
- Reverse engineering: authorized analysis and reproducible observations.
- Prompt corpus research: analyze material owned by or authorized for the user.
- Verify: independent oracle, regression tests, evidence report.
- Release: changelog, version, tests, approval and release notes.

## Output contract
Return selected domain, playbook, specialist skills, assumptions, permissions required, verification method, and unresolved risks. Use statuses `PLANNED`, `ATTEMPTED`, `COMPLETED`, `FAILED`, or `NOT VERIFIED`; never confuse a plan with completed execution.
