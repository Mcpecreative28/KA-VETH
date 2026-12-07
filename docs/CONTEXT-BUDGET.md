# Context Budget Policy

## Context allocation

Treat context as a constrained working set. The percentages below are starting budgets, not hard platform limits.

| Component | Initial budget |
|---|---:|
| Stable system/master instructions | 10% |
| User request and constraints | 20% |
| Domain playbook and specialists | 25% |
| Evidence and tool results | 30% |
| Output and safety reserve | 15% |

Adjust from measured workload. Never truncate safety rules, user constraints, source excerpts needed for correctness, or required output fields to meet a token target.

## Retrieval rules

- Start with the master index and one playbook.
- Retrieve specialist details only after a concrete trigger.
- Search within large files and include only relevant sections.
- Prefer source references and concise structured state over repeated transcripts.
- Filter tool output to fields needed for the next decision.
- Keep stable prompt prefixes unchanged when the provider supports caching.
- Separate volatile user data from stable instructions.

## Compaction rules

A compact state must preserve: objective, constraints, decisions, approvals, evidence provenance, unresolved risks, current status, and next action. Remove duplicate prose and superseded output only after checking that no unique fact is lost.

## Measurement

Compare full-context and selective-context runs on the same held-out tasks. Capture provider-reported input, cached input, output tokens, latency, cost, and task-quality scores. Report median and tail latency, per-task quality, and regressions.

Local tokenizers provide estimates only. They do not establish provider billing, cache hits, or actual runtime token counts. Token savings are accepted only when measured alongside unchanged or improved task quality.
