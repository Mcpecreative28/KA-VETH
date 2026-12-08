---
name: kaveth-rust-engineering
description: Safe Rust development practices for the KAVETH CLI and staged Python-to-Rust migration.
---

# KAVETH Rust Engineering

## Scope
Use Rust for the CLI, local utilities, and runtime components where ownership, predictable binaries, or measured performance justify it. This skill does not authorize a broad rewrite without parity evidence.

## Required workflow
1. Inspect Cargo.toml, Cargo.lock, MSRV, CI targets, and existing Python behavior.
2. Define public command, output, exit-code, environment, and filesystem contracts.
3. Write independent fixtures or golden tests before porting behavior.
4. Prefer the standard library for small CLI functions. Add crates only for a demonstrated need; review maintenance, license, security advisories, feature flags, and MSRV.
5. Use typed errors and explicit fallible operations. Do not unwrap untrusted input or I/O in production paths.
6. Avoid unsafe Rust unless there is a measured requirement, a documented safety invariant, and focused tests.
7. Keep secrets out of logs, diagnostics, panic messages, and test snapshots.
8. Bound network requests, retries, file sizes, subprocess execution, and resource use.
9. Run cargo fmt --check, cargo clippy --all-targets --all-features -- -D warnings, cargo test --locked, and target-specific smoke tests.
10. Compare behavior with the prior implementation before switching the default path.

## Migration rules
- Port one bounded capability at a time.
- Keep Python compatibility adapters until Rust parity is proven.
- Do not change stable command names or OMNI_* environment variables as part of an implementation-language port.
- Do not claim speed or memory improvements without reproducible benchmarks.
- Document platform support and unverified targets explicitly.
