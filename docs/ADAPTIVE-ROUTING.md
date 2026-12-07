# Adaptive Routing Protocol

## Routing contract

The router is a **candidate selector**, not an authority or an autonomous model. It uses explicit domain selection when supplied; otherwise it scores a small, transparent keyword map. It cannot understand arbitrary intent, inspect hidden context, or guarantee the best route.

## Loading tiers

| Tier | Load | When |
|---|---|---|
| L0 | Master routing rules | Every task |
| L1 | One domain playbook | After domain selection |
| L2 | One to three specialist sections | When a concrete method is needed |
| L3 | Examples, references, source material | Only for unresolved details or verification |

## Selection procedure

1. Read the request and identify deliverable, constraints, stakes, and acceptance criteria.
2. If the user names a domain, use that explicit choice.
3. Otherwise run `python scripts/route_task.py "task description"` to obtain ranked candidates.
4. Treat a low-margin or tied result as ambiguous; ask one focused question or select a reversible primary route and disclose it.
5. Load one playbook, then retrieve only the relevant specialist sections.
6. Add a second domain only for a real dependency, not because a keyword appears.
7. Apply safety, evidence, and evaluation gates independently of the route.

## Confidence and ambiguity

The CLI reports a heuristic score and margin, not calibrated probability. A high score is not proof of correctness. Use the `--domain` override when a human has identified the domain. When the top candidates are close, do not pretend the route is certain.

## Routing output contract

Return the selected domain, playbook path, ranked alternatives, routing basis, and context-loading plan. Preserve the original user request; routing must not silently narrow or rewrite it.

## Matching semantics

The CLI tokenizes text into word sequences and matches complete terms or phrases. It does not use arbitrary substring matches, which avoids false positives such as matching `ui` inside `build` or `fluid`. Each configured term contributes a fixed two-point heuristic score. The output lists matched terms so a reviewer can inspect why a route ranked highly.

Scores are not probabilities. A tie or a margin below two points is marked ambiguous. The keyword list is intentionally small and should be expanded only when a test case demonstrates a useful coverage gap.
