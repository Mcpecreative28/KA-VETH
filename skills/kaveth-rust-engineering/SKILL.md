---
name: kaveth-rust-engineering
description: Apply safe, idiomatic Rust engineering practices to future systems software, libraries, and tooling.
---

# KAVETH Rust Engineering

## Scope
Use Rust when ownership, predictable deployment, concurrency safety, or measured performance justify it. This is a general engineering skill; the current KAVETH repository does not ship a Rust application or CLI.

## Design
- Define API contracts, MSRV, supported targets, error semantics, and compatibility expectations before implementation.
- Prefer the standard library for small tasks. Add crates only for demonstrated needs; review maintenance, license, security advisories, feature flags, and MSRV.
- Use ownership and borrowing to express lifetimes. Prefer clear types over stringly typed state.
- Use typed errors and explicit fallible operations. Do not unwrap untrusted input or I/O in production paths.
- Avoid unsafe Rust unless required, with documented invariants, narrow encapsulation, and focused tests.
- Bound network requests, retries, file sizes, subprocess execution, and resource use.
- Keep secrets out of logs, diagnostics, panic messages, and test snapshots.

## Quality
- Run formatting, Clippy with warnings denied, unit/integration tests, and target-specific checks.
- Test malformed input, I/O failures, cancellation, concurrency, and resource limits.
- Benchmark representative workloads before making speed or memory claims.
- Document platform support and unverified targets.
- Review dependency trees and lockfile changes; automate updates only with meaningful test coverage.
