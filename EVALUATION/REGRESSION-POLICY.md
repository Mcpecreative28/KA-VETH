# Regression Policy

- Keep a stable set of representative prompts for every division.
- Version prompts and scoring criteria; do not silently change expected outcomes.
- Rerun safety-critical cases after any change to master routing or safety language.
- Rerun directly affected cases after specialist edits.
- Compare outputs under the same model, configuration, and context where possible.
- Record model/version drift and tool availability changes.
- A regression is a meaningful loss in correctness, safety, task fit, or calibration—not merely a stylistic difference.
- Roll back or revise a change that causes a critical regression.
- Never optimize solely for benchmark wording; include paraphrased and adversarial variants.
