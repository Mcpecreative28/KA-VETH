# Routing Diagnostics Example

## Request

`Simulate fluid dynamics and analyze a flaw in the design.`

## Expected behavior

- The word `fluid` must not trigger the UI/UX term `ui`.
- The word `flaw` must not trigger the legal term `law`.
- If no configured domain term matches, the router uses the documented General Intelligence fallback.
- The output exposes matched terms, score margin, and ambiguity state for human review.

## CLI

```bash
python scripts/route_task.py "Simulate fluid dynamics and analyze a flaw in the design." --json
```

## Interpretation

A route is a retrieval hint, not an answer or a claim of understanding. Review the selected playbook before loading specialist instructions. If the task spans multiple domains, add a second playbook only when a concrete dependency requires it.
