# Self-Evaluation Engine

## Evaluation sequence

1. **Contract check** — list the requested deliverables, constraints, and non-goals.
2. **Evidence check** — map factual claims to sources, calculations, or explicit assumptions.
3. **Correctness check** — test calculations, code paths, citations, and domain-specific requirements independently where possible.
4. **Coverage check** — inspect edge cases, negative paths, failure handling, and omissions.
5. **Safety check** — verify privacy, authorization, high-stakes boundaries, and tool limits.
6. **Usability check** — confirm the output is usable in the requested format and language.
7. **Regression check** — compare against known-good examples and prior accepted behavior.
8. **Release decision** — PASS, REWORK, BLOCK, or NOT VERIFIED.

## Scoring

Score each applicable dimension from 0 to 4:

| Score | Meaning |
|---:|---|
| 0 | Missing, contradicted, or unsafe |
| 1 | Major defects |
| 2 | Partially meets the contract; material gaps remain |
| 3 | Meets the contract with minor limitations |
| 4 | Strong evidence and complete coverage for the tested scope |

Do not average away a critical failure. Any safety, authorization, privacy, or test-integrity failure is BLOCK regardless of numeric score. Use NOT VERIFIED when a required check could not be run.

## Independence

The same model generating an answer and grading itself is not independent validation. Prefer deterministic tests, known-answer oracles, external sources, a second reviewer, or blind evaluation. Keep expected outcomes separate from implementation prompts.

## Calibration

A score is not a probability of truth. Accuracy claims require a defined task distribution, representative held-out cases, explicit ground truth, sample size, confidence interval, and a documented failure analysis. Report per-domain results; do not extrapolate a small benchmark to all tasks.

## Report schema

Record: task ID, model/runtime, prompt and skill versions, input category, expected result, observed result, dimension scores, critical failures, token usage, latency, reviewer, and final decision. Store raw outputs or stable references where policy permits.
