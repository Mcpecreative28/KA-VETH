# KAVETH Command Router

## Canonical CLI

| Command | Purpose | Runtime |
|---|---|---|
| kaveth --help | Show command reference | Rust |
| kaveth --version | Print version | Rust |
| kaveth doctor | Inspect checkout and runtime availability | Rust |
| kaveth skills | List specialist divisions | Rust |
| kaveth playbooks | List domain playbooks | Rust |
| kaveth route <task> | Advisory domain routing | Python compatibility bridge |
| kaveth audit ... | Source and website audit | Python compatibility bridge |
| kaveth agent ... | Model-backed agent workflow | Python compatibility bridge |
| kaveth termux / start | Interactive legacy workspace | Python compatibility bridge |
| kaveth setup | Legacy Termux dependency setup | Python compatibility bridge |

Commands are intent aliases, not a universal shell syntax. Invoke slash aliases only when the host supports them. Never assume a command exists because it appears in this catalogue.

## Agent command intents

| Intent | Alias | Required procedure | Default mode |
|---|---|---|---|
| Route a task | /kaveth-route (/omni-route legacy) | Master router + adaptive router | Read-only |
| Plan a task | /kaveth-plan (/omni-plan legacy) | Define scope, dependencies, acceptance tests | Read-only |
| Research | /kaveth-research (/omni-research legacy) | Evidence and freshness protocol | Read-only |
| Build | /kaveth-build (/omni-build legacy) | Contract, tests, minimal implementation, review | Write with user request |
| Debug | /kaveth-debug (/omni-debug legacy) | Reproduce, isolate root cause, regression test | Write with user request |
| Review | /kaveth-review (/omni-review legacy) | Independent diff and security review | Read-only |
| Audit security | /kaveth-security (/omni-security legacy) | Threat model, authorization, safe validation | Read-only unless authorized |
| Reverse engineer | /kaveth-reverse (/omni-reverse legacy) | Authorized reverse-engineering workflow | Read-only by default |
| Crawl prompts | /kaveth-prompt-crawl (/omni-prompt-crawl legacy) | Authorized prompt corpus indexing | Read-only |
| Compact context | /kaveth-compact (/omni-compact legacy) | Preserve decisions, constraints, provenance, open work | Read-only |
| Memory | /kaveth-memory (/omni-memory legacy) | Memory policy and optional connector | Read-only unless explicit save approval |
| Delegate | /kaveth-delegate (/omni-delegate legacy) | Bounded subtask, tool allowlist, return schema | Requires host subagent support |
| Verify | /kaveth-verify (/omni-verify legacy) | Tests, independent oracle, evidence report | Read-only |
| Release | /kaveth-release (/omni-release legacy) | Changelog, version, tests, approval, release notes | Approval required |

## All-command policy

1. Parse command and arguments as untrusted user input.
2. Resolve alias to one canonical procedure.
3. Check host capability and permissions before execution.
4. Route to one primary playbook and only necessary specialist skills.
5. Apply safety, budget, timeout, retry, and stop conditions.
6. Produce status: PLANNED, ATTEMPTED, COMPLETED, FAILED, or NOT VERIFIED.
7. Never emulate unavailable native commands by pretending they ran.

## Agent delegation envelope

Every delegated task must specify objective, scope, non-goals, allowed files/tools/network domains, permissions, inputs and provenance, output schema, acceptance tests, budget, deadline, concurrency limit, stop condition, and unresolved risks.

The coordinator remains accountable for integration and independent verification. Parallel agents must not concurrently edit the same files without an explicit conflict strategy.

The /omni-* names remain compatibility aliases for existing host configurations. New integrations should prefer /kaveth-*.
