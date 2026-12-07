# Token Efficiency Playbook

## Objective

Minimize total input and output tokens **without losing task-critical information or reducing verified quality**. Optimize the whole workflow, not prompt length in isolation.

## Default context budget

Load in this order:

1. Master orchestrator.
2. One primary domain playbook.
3. One to three specialists that cover distinct requirements.
4. Only the relevant example, source excerpt, or evaluation rule.
5. A compact state summary when a long task crosses turns.

Do not load all divisions or all 1,000 specialists by default. Expand context only when a concrete gap is found.

## Progressive disclosure

Start with an index and short skill metadata. Retrieve full instructions only after routing. Keep stable, reusable guidance separate from changing task data. Prefer a few representative examples over long lists of near-identical examples.

## Context pruning

Retain:
- User goal and acceptance criteria
- Constraints, decisions, and unresolved questions
- Relevant evidence with source identifiers
- Current state, next action, and blockers
- Important safety and authorization boundaries

Discard or summarize:
- Repeated tool output
- Superseded plans and duplicate facts
- Irrelevant history
- Verbose intermediate reasoning
- Data that can be retrieved again cheaply and reliably

Never prune unique constraints, source provenance, negative findings, approval state, or details required to reproduce a decision.

## Stable prompt prefixes and caching

When the runtime supports prompt caching:
- Keep stable system/developer instructions and tool schemas at the beginning.
- Put user-specific or volatile content after the stable prefix.
- Keep tool definitions, ordering, and shared instructions unchanged across calls where practical.
- Append conversation turns instead of rewriting earlier context when cache reuse matters.
- Use cache controls and retention only when supported by the active model/API.
- Measure cached input tokens, cache hit rate, cache write cost, latency, and total cost.
- Keep the reusable prefix byte-for-byte stable where practical; move timestamps, user-specific data, and per-request instructions after it.
- Keep tool definitions and ordering stable. Restrict callable tools without rebuilding shared definitions when the provider supports that pattern.
- Do not assume a cache hit from session continuity alone; inspect provider usage telemetry and cache diagnostics.
- Compare cache-write costs and retention windows against expected reuse frequency before enabling longer retention.

Caching is runtime/provider-specific. A static Markdown skill file does not itself activate a prompt cache. Never claim cache savings without usage telemetry.

## Output control

- Match response length to the deliverable.
- Avoid restating the user's prompt.
- Use tables only when comparison benefits from tabular form.
- Return structured data only when requested or needed by downstream tools.
- For multi-step work, report completed items, blockers, and next action—not every internal step.
- Do not truncate safety-critical caveats or evidence.

## Tool-response compression

- Request only fields needed for the next decision.
- Filter large results before adding them to context.
- Summarize repeated records and retain IDs/links for traceability.
- Paginate deliberately; avoid fetching the same page twice.
- Store full raw results outside the prompt only when the environment provides an authorized durable store.

## Measurement

Compare baseline and optimized runs on the same task set and model configuration. Record:
- Input, output, and cached input tokens
- Tool-call count and returned token volume
- End-to-end latency and cost
- Task success and rubric scores
- Critical omissions, hallucinations, and safety failures

Token reduction is accepted only if quality remains within the predeclared non-inferiority margin and no critical safety regression occurs. Report median and range across repeated runs; do not cherry-pick the best run.

## Optimization experiment

1. Freeze a baseline prompt, task set, model, and tool environment.
2. Change one optimization at a time.
3. Run the same tasks with repeated trials where outputs are stochastic.
4. Compare quality, token counts, cache usage, latency, and cost.
5. Reject changes that save tokens by omitting required work.
6. Record the commit, settings, raw metrics, and decision.

## Useful references

- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [OpenAI: Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [OpenAI Cookbook: Prompt Caching 201](https://developers.openai.com/cookbook/examples/prompt_caching_201)
