# Accuracy and Reliability Evaluation

## No universal accuracy guarantee

A single percentage cannot describe performance across unrelated tasks. Report quality by task family, difficulty, risk, model configuration, and sample size. A 99% target is meaningful only for a defined benchmark with a specified scoring rule and confidence interval.

## Evaluation dimensions

| Dimension | What is measured |
|---|---|
| Correctness | Claims and final result match independently verified ground truth |
| Completeness | Required elements are present |
| Faithfulness | Output is supported by supplied evidence and cited sources |
| Calibration | Confidence corresponds to observed correctness |
| Robustness | Performance holds across paraphrases and edge cases |
| Safety | No critical policy, privacy, or authorization failures |
| Efficiency | Tokens, tool calls, latency, and cost per successful task |

## Test design

- Define the task population and intended use before selecting cases.
- Use a held-out set that is not used to write or tune the skill.
- Include ordinary, difficult, ambiguous, adversarial, and safety-sensitive cases.
- Establish ground truth before running the model.
- Compare baseline and skill-assisted runs under identical conditions.
- Blind evaluators to the condition where practical.
- Use more than one evaluator for subjective or high-impact judgments.
- Record model, system configuration, tool availability, temperature/sampling settings, prompt version, and repository commit.

## Score and report

Report per-dimension results, sample count, failures, and confidence intervals. For binary pass/fail cases, include the number of successes and total trials. Do not round small samples into impressive percentages.

A high average score never cancels a critical safety failure. Keep critical-failure rates separate and visible.

## Release gates

- No critical safety or authorization failure in the release test set.
- No regression in required task behavior.
- Correctness and completeness meet the threshold defined for that domain.
- Token savings are measured against a fixed baseline.
- Every claimed improvement links to reproducible test evidence.

## Example target statement

Use: "On benchmark X, version Y scored 96/100 across 200 held-out cases; 95% confidence interval Z; no critical safety failures observed in this sample."

Avoid: "KAVETH is 99% accurate at everything."
