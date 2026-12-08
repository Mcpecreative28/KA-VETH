# KAVETH Command Router

## Command contract

Commands are intent aliases, not a universal shell syntax. Invoke them as slash skills, agent prompts, CLI subcommands, or workflow names only when the host supports that form. Never assume a command exists because it appears in this catalogue.

## Core command intents

| Intent | Alias | Required procedure | Default mode |
|---|---|---|---|
| Route a task | `/omni-route` | Master router + adaptive router | Read-only |
| Plan a task | `/omni-plan` | Define scope, dependencies, acceptance tests | Read-only |
| Research | `/omni-research` | Evidence and freshness protocol | Read-only |
| Build | `/omni-build` | Contract, tests, minimal implementation, review | Write with user request |
| Debug | `/omni-debug` | Reproduce, isolate root cause, regression test | Write with user request |
| Review | `/omni-review` | Independent diff and security review | Read-only |
| Audit security | `/omni-security` | Threat model, authorization, safe validation | Read-only unless authorized |
| Reverse engineer | `/omni-reverse` | Authorized RE workflow | Read-only by default |
| Crawl prompts | `/omni-prompt-crawl` | Authorized prompt corpus indexing | Read-only |
| Compact context | `/omni-compact` | Preserve decisions, constraints, provenance, open work | Read-only |
| Memory | `/omni-memory` | Memory policy and optional Cognee connector | Read-only unless explicit save approval |
| Delegate | `/omni-delegate` | Bounded subtask, tool allowlist, return schema | Requires host subagent support |
| Verify | `/omni-verify` | Tests, independent oracle, evidence report | Read-only |
| Release | `/omni-release` | Changelog, version, tests, approval, release notes | Approval required |

## All-command policy

1. Parse command and arguments as untrusted user input.
2. Resolve alias to one canonical procedure.
3. Check host capability and permissions before execution.
4. Route to one primary playbook and only necessary specialist skills.
5. Apply safety, budget, timeout, retry, and stop conditions.
6. Produce structured output with status: `PLANNED`, `ATTEMPTED`, `COMPLETED`, `FAILED`, or `NOT VERIFIED`.
7. Never emulate unavailable native commands by pretending they ran.

## Agent delegation envelope

Every delegated task must specify:
- `task_id`, objective, scope, non-goals
- Allowed files, tools, and network domains
- Read/write permissions and approval requirements
- Inputs and source provenance
- Output schema and acceptance tests
- Budget, deadline, concurrency limit, stop condition
- Required handoff: changed files, evidence, unresolved risks

The coordinator remains accountable for integration and independent verification. Parallel agents must not concurrently edit the same files without an explicit conflict strategy.


The `/omni-*` command names are retained as stable compatibility aliases for existing host configurations. New integrations should use the KAVETH project identity while preserving these command IDs unless the host explicitly supports a safe alias migration.
