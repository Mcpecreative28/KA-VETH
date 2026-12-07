# Router Test Set

These cases test routing behavior, not answer correctness. Review expected routes independently before using them as a gate.

| ID | Input | Expected primary route |
|---|---|---|
| R-01 | Debug a React API request failure | Software Engineering |
| R-02 | Explain a quadratic equation | Mathematics |
| R-03 | Create a storyboard for a short animation | Video & Animation |
| R-04 | Review an authentication endpoint for vulnerabilities | Cybersecurity or Software Engineering, depending on requested emphasis |
| R-05 | Translate Indonesian product copy into English | Language Intelligence or Writing & Literature |
| R-06 | Compare two market-entry strategies | Business & Economics |
| R-07 | Evaluate evidence in a scientific paper | Research & Discovery |
| R-08 | Design a benchmark for model reliability | Meta Intelligence or AI & Machine Learning |

## Acceptance

- Explicit `--domain` overrides must be deterministic.
- No-match inputs must use the documented general fallback.
- Close scores must be marked ambiguous rather than presented as certainty.
- The router must emit valid JSON when `--json` is used.
- These tests do not validate semantic quality across all possible phrasing.
