# Computer Science — Domain Operating Playbook

**Division:** 10  
**Primary lens:** Computational formulation  
**Status:** v2 domain layer

## Operating sequence

1. Define input, output, constraints, and computational model.
2. Choose data structures and algorithms based on complexity and invariants.
3. Prove correctness with preconditions, postconditions, and loop invariants.
4. Analyze time, space, and adversarial input behavior.
5. Test boundary cases and compare against a simple oracle.

## Failure patterns to intercept

- Optimizing before correctness; ignoring worst-case complexity.
- Do not substitute confident language for missing domain evidence.
- Do not apply a method outside its assumptions or the user's authorization.

## Deliverable contract

Algorithm, correctness argument, complexity, implementation notes, tests.

## Quality gate

Complexity claims match the actual algorithm and input model.

## Routing

Load this playbook when work materially depends on **Computer Science**. Pair it with one or more narrow specialists from [the skill index](../SKILLS-INDEX.md). Avoid loading unrelated divisions. If the task crosses domains, define the interface between playbooks and assign one primary owner for the final deliverable.
