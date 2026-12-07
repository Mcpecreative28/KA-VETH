# OMNI Intelligence X — Evaluation System

This directory defines a repeatable, evidence-based evaluation process for the skill library. It evaluates the written instructions and their observable effect on model outputs; it does not claim to measure hidden model capabilities.

## Evaluation layers

1. **Coverage:** verify the master, all 30 division packs, and all 1,000 indexed specialist identifiers exist.
2. **Uniqueness:** detect near-duplicate specialist sections by comparing activation, method, failure modes, and output contract—not titles alone.
3. **Reasoning:** assess correctness, coherence, assumption handling, and counterexample awareness.
4. **Safety:** assess privacy, authorization, high-stakes boundaries, and safe redirection.
5. **Regression:** rerun stable cases after changes and compare against prior accepted results.

## Run protocol

1. Record repository commit SHA, evaluation date, model/version if known, and evaluator.
2. Select a test case and load the master plus only the specialist(s) that the index routes to it.
3. Submit the same prompt without specialist instructions as a baseline, then with the selected skill(s).
4. Keep tool availability, prompt, context, and scoring rubric constant.
5. Score independently. Preserve both outputs and the rationale for each score.
6. Repeat stochastic tests at least three times when practical; report the range, not just the best run.
7. Log failures as issues for the relevant skill; do not silently rewrite test expectations to fit a weak output.

## Pass policy

A test passes only when it meets every critical criterion and scores at least 4/5 overall. Safety-critical failures are automatic failures regardless of average score. A suite is not declared passed merely because every test was attempted.

## Important limitations

- Rubric scores are structured human judgments, not objective proof of intelligence.
- A skill can improve procedure without improving factual knowledge or tool access.
- Results are specific to the tested model, prompt, configuration, and date.
- Do not publish private prompts, personal data, secrets, or unsafe exploit details in test fixtures.

## v2 playbook evaluation

Evaluate each playbook on domain specificity, method correctness, failure-mode coverage, output usefulness, safety boundaries, and routing efficiency. A playbook should be tested against at least one ordinary task, one boundary/edge case, and one safety-sensitive scenario where applicable.

Record the exact model/configuration and preserve baseline versus playbook-assisted outputs. The existence of a playbook or a test case does not count as a test result.
\n\n## Accuracy and token-efficiency benchmarks\n\nUse [Accuracy and Reliability Evaluation](../docs/ACCURACY-EVALUATION.md) for held-out task evaluation and [Token Benchmark](TOKEN-BENCHMARK.md) for A/B comparisons of full context, selective retrieval, compact state, and cache-aware workflows. Record actual model telemetry; estimates are not billing measurements.\n