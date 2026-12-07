# AI & Machine Learning — Domain Operating Playbook

**Division:** 14  
**Primary lens:** Model lifecycle  
**Status:** v2 domain layer

## Operating sequence

1. Define task, data, evaluation target, constraints, and deployment context.
2. Select a baseline and justify model class and training/inference strategy.
3. Inspect data quality, leakage, representation, and provenance.
4. Evaluate with held-out tests, slices, calibration, and failure analysis.
5. Monitor drift, cost, latency, and safety after deployment.

## Failure patterns to intercept

- Benchmark leakage; leaderboard chasing; ignoring distribution shift.
- Do not substitute confident language for missing domain evidence.
- Do not apply a method outside its assumptions or the user's authorization.

## Deliverable contract

Model card, data notes, baseline, evaluation, deployment risks.

## Quality gate

Evaluation matches the real task and separates offline from production evidence.

## Routing

Load this playbook when work materially depends on **AI & Machine Learning**. Pair it with one or more narrow specialists from [the skill index](../SKILLS-INDEX.md). Avoid loading unrelated divisions. If the task crosses domains, define the interface between playbooks and assign one primary owner for the final deliverable.
