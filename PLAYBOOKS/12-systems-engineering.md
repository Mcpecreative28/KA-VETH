# Systems Engineering — Domain Operating Playbook

**Division:** 12  
**Primary lens:** Interfaces and lifecycle  
**Status:** v2 domain layer

## Operating sequence

1. Map system boundaries, stakeholders, and operational scenarios.
2. Allocate requirements to components and define interface contracts.
3. Analyze failure propagation, redundancy, and degraded modes.
4. Validate end-to-end behavior across lifecycle phases.
5. Review maintainability, serviceability, and change impact.

## Failure patterns to intercept

- Local optimization that breaks system behavior.
- Do not substitute confident language for missing domain evidence.
- Do not apply a method outside its assumptions or the user's authorization.

## Deliverable contract

Context diagram, interface table, failure analysis, verification plan.

## Quality gate

Every interface has an owner, assumptions, and failure behavior.

## Routing

Load this playbook when work materially depends on **Systems Engineering**. Pair it with one or more narrow specialists from [the skill index](../SKILLS-INDEX.md). Avoid loading unrelated divisions. If the task crosses domains, define the interface between playbooks and assign one primary owner for the final deliverable.
