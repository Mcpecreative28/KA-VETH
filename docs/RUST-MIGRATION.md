# KAVETH Rust Migration

## Goal

Make Rust the primary implementation language for the local CLI and core system utilities without breaking provider adapters, agent workflows, Termux setup, or public command contracts.

## Current release boundary (4.5.0)

The Rust binary is the primary command entry point for native help, version, diagnostics, and skill/playbook discovery. It dispatches route and advanced legacy commands to checked-in Python compatibility scripts. This is an intentional migration boundary, not a claim that the runtime has been fully ported.

## Install

### Build from source

Requirements: Rust 1.74 or newer and Git.

~~~bash
git clone https://github.com/Mcpecreative28/KA-VETH.git
cd KA-VETH
cargo build --release
~~~

The binary is at target/release/kaveth (Windows: target/release/kaveth.exe).

### Install into the Cargo bin directory

~~~bash
cargo install --path .
~~~

Make sure ~/.cargo/bin is on PATH. Run kaveth doctor to inspect the environment.

### Android / Termux

~~~bash
pkg update
pkg install -y git rust python
git clone https://github.com/Mcpecreative28/KA-VETH.git
cd KA-VETH
cargo build --release
install -Dm755 target/release/kaveth "$PREFIX/bin/kaveth"
python -m pip install -e .
~~~

The Python package remains necessary for compatibility commands in this release.

## Simple commands

~~~bash
kaveth --help
kaveth --version
kaveth doctor
kaveth skills
kaveth playbooks
kaveth route "review the authentication architecture"
~~~

Run skills and playbooks from the repository checkout, or set KAVETH_HOME to its absolute path.

## Compatibility commands

These commands still use the existing Python implementation:
- kaveth audit ...
- kaveth agent ...
- kaveth termux / kaveth start
- kaveth setup
- kaveth route ... currently calls the tested Python heuristic router

Install Python 3.10+ and run python -m pip install -e . for these workflows. Existing omni aliases and OMNI_* environment variables remain supported.

## Migration stages

1. Rust command shell — complete in this release: native help, version, diagnostics, and library discovery.
2. Routing and local utilities — port the router with parity tests against the Python oracle.
3. Provider transport — add typed provider adapters and protocol fixtures; preserve secret redaction and timeout behavior.
4. Agent workflows and terminal UI — port only after behavior parity and platform tests.
5. Python retirement review — remove compatibility modules only after a documented deprecation window and confirmed user migration.

## Engineering gates

Every port must:
- Have behavior-level parity tests against the existing implementation.
- Preserve public command, output, exit-code, JSON, and environment-variable contracts where applicable.
- Add negative-path tests and fixtures independent of the new implementation.
- Benchmark representative workloads before making performance claims.
- Test Linux, Windows, macOS, and Termux where supported.
- Keep dependencies minimal and review crate maintenance, license, security advisories, and MSRV.
- Keep a rollback path until the replacement is verified.

Do not describe KAVETH as fully migrated to Rust until all runtime-critical Python paths have Rust replacements and the compatibility suite passes.
