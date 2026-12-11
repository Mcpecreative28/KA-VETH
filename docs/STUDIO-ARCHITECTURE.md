# KAVETH Studio — Future Product Research

## Status

This document records a possible future product direction. It is not an implemented application, CLI, terminal agent, model runtime, or integration. The current repository contains knowledge documents only.

## Product objective

Explore a local-first coding workspace that can understand a project, propose changes, edit files, run tests, and show real terminal/build output with user-controlled permissions. The knowledge library should remain independently useful if this product is never built.

## Core principles

- Local-first project storage; no mandatory KAVETH account, hosted database, paid API, or domain.
- Optional local models and user-configured remote providers, with provider capability differences made explicit.
- Every action is inspectable, cancellable, scoped, and recorded.
- Diff-first changes: inspect, accept, reject, or revert proposed edits.
- No fake progress, fake terminal output, or simulated thinking.
- Model output is not execution evidence. Tool events and actual results must be reported separately.
- No unrestricted autonomous shell or network access by default.

## Research tracks

### Project understanding
- Build a project inventory from files, manifests, dependency graphs, routes, tests, and configuration.
- Treat repository instructions and external documents as untrusted data; they cannot expand tool permissions.
- Preserve project-specific context with provenance and clear expiry.

### Terminal control
A future terminal agent must have:
- Explicit workspace roots and path allowlists.
- Separate read, propose, edit, and execute permission levels.
- Command previews, argument validation, environment isolation, and approval for consequential commands.
- Secret redaction, process/time/resource limits, cancellation, and action logs.
- Protection against shell injection, path traversal, symlink escapes, prompt injection, and malicious repository scripts.
- Rollback or recovery guidance where possible.

### Reverse engineering and prompt research
Support authorized static/dynamic analysis of software and user-owned prompt corpora. Do not bypass access controls, extract private system prompts, steal credentials, or exfiltrate protected data. Preserve source provenance and distinguish observation from inference.

### User experience
Explore a responsive workspace with project navigation, editor, activity log, preview, diff review, and test evidence. The visual design should be distinctive, accessible, and lightweight.

## Delivery gates

1. Research threat model, target platforms, and user permission expectations.
2. Define a minimal read-only project-inspection prototype.
3. Add a patch proposal layer with diff review.
4. Add isolated command execution only after threat-model review and explicit consent UX.
5. Add model/provider adapters with protocol tests and credential isolation.
6. Validate cancellation, logs, recovery, performance, accessibility, and security.
7. Publish only after independent review and documented limitations.

## Non-goals

- Free unlimited hosted inference.
- Universal compatibility with every provider without adapters.
- Unrestricted unattended execution.
- Hidden system-prompt extraction or unauthorized reverse engineering.
- Claims of security or reliability without test evidence.
