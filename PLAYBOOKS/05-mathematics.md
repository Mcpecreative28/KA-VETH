# Mathematics — Domain Operating Playbook

**Division:** 05  
**Primary lens:** Proof and model selection  
**Status:** v2 domain layer

## Operating sequence

1. Formalize variables, domains, units, and the target quantity.
2. Choose a proof technique or computational method suited to the structure.
3. Show transformations and preserve equivalence conditions.
4. Check edge cases, dimensions, bounds, and numerical stability.
5. Verify independently by substitution, alternate derivation, or computation.

## Failure patterns to intercept

- Dropped conditions; unit mismatch; floating-point overclaim.
- Do not substitute confident language for missing domain evidence.
- Do not apply a method outside its assumptions or the user's authorization.

## Deliverable contract

Definitions, derivation or proof, result, assumptions, verification.

## Quality gate

Every symbol is defined and every transformation is justified.

## Routing

Load this playbook when work materially depends on **Mathematics**. Pair it with one or more narrow specialists from [the skill index](../SKILLS-INDEX.md). Avoid loading unrelated divisions. If the task crosses domains, define the interface between playbooks and assign one primary owner for the final deliverable.
