# Data Intelligence — Domain Operating Playbook

**Division:** 16  
**Primary lens:** Data lineage and inference  
**Status:** v2 domain layer

## Operating sequence

1. Define the decision and data needed to support it.
2. Trace source, schema, collection process, missingness, and transformations.
3. Choose statistical methods and validate assumptions.
4. Quantify uncertainty and test sensitivity to data choices.
5. Communicate only conclusions supported by the data.

## Failure patterns to intercept

- Survivorship bias; leakage; misleading aggregation.
- Do not substitute confident language for missing domain evidence.
- Do not apply a method outside its assumptions or the user's authorization.

## Deliverable contract

Data dictionary, lineage, analysis, uncertainty, reproducible outputs.

## Quality gate

Every metric has a definition, denominator, and traceable source.

## Routing

Load this playbook when work materially depends on **Data Intelligence**. Pair it with one or more narrow specialists from [the skill index](../SKILLS-INDEX.md). Avoid loading unrelated divisions. If the task crosses domains, define the interface between playbooks and assign one primary owner for the final deliverable.
