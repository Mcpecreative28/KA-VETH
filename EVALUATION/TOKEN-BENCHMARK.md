# Token Efficiency Benchmark

## Purpose

Measure whether context routing, selective retrieval, summarization, and caching reduce resource use without degrading task quality.

## Test conditions

For every case, compare:
- **A — Full context:** current baseline instructions and history policy.
- **B — Selective context:** master + one domain playbook + minimum specialists.
- **C — Selective + compact state:** condition B plus a structured task-state summary.
- **D — Cache-aware:** condition C with stable prefixes and provider caching, only where supported.

Keep model, task, tools, sampling settings, and evaluation criteria fixed. Run repeated trials for stochastic tasks.

## Metrics

| Metric | Definition |
|---|---|
| Input tokens | All input tokens reported by the provider |
| Cached input tokens | Provider-reported cached tokens |
| Output tokens | Generated output tokens |
| Tool calls | Number of tool invocations |
| Tool payload tokens | Tokens contributed by tool results |
| Latency | End-to-end elapsed time |
| Cost | Actual provider charge or reproducible estimate |
| Quality | Correctness, completeness, faithfulness, safety rubric |
| Success efficiency | Successful tasks per 1,000 total tokens |

## Acceptance rule

Adopt an optimization only when:
1. It reduces total tokens or cost on the defined workload.
2. Quality remains within the predeclared non-inferiority margin.
3. No critical safety, privacy, or authorization regression occurs.
4. Results are reproducible and include sample count and variance.

Do not compare cached-token savings against uncached tokens as if they were removed tokens. Report cached and uncached input separately.

## Report template

- Commit / model / settings:
- Task set / sample count:
- Condition A metrics:
- Condition B metrics:
- Condition C metrics:
- Condition D metrics:
- Quality delta and confidence interval:
- Critical failures:
- Decision and limitations:
