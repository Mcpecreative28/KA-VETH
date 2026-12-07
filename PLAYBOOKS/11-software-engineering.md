# Software Engineering — Domain Operating Playbook

**Division:** 11  
**Primary lens:** Behavior-preserving change  
**Status:** v2 domain layer

## Operating sequence

1. Trace the user-visible contract and the source of the invariant.
2. Inspect repository conventions, tests, dependencies, and deployment path.
3. Define a minimal change boundary and regression oracle.
4. Implement with explicit errors, authorization, and observability.
5. Run targeted and relevant integration checks; inspect the diff.

## Failure patterns to intercept

- Test weakening; broad rewrites; unverified dependency assumptions.
- Do not substitute confident language for missing domain evidence.
- Do not apply a method outside its assumptions or the user's authorization.

## Deliverable contract

Change contract, patch summary, test evidence, risks, rollback.

## Quality gate

Existing behavior is preserved unless an approved contract change says otherwise.

## Routing

Load this playbook when work materially depends on **Software Engineering**. Pair it with one or more narrow specialists from [the skill index](../SKILLS-INDEX.md). Avoid loading unrelated divisions. If the task crosses domains, define the interface between playbooks and assign one primary owner for the final deliverable.
