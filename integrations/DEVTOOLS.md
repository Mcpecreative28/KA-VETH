# OMNI DevTools

## CLI

```bash
python -m pip install -e .
omni --help
omni route "review the authentication architecture"
omni audit --path .
omni audit --url https://example.com --json --out report.json
omni audit --url https://example.com --visual --ai
omni agent ask "Review this API design for failure modes" --file ./docs/architecture.md\nomni agent run design "Audit the homepage screenshot" --file ./audit-notes.md\nomni agent run security "Review auth and session boundaries" --file ./src/auth.ts\nomni agent run navigation "Audit route structure"\nomni agent run verify "Check this release claim against the evidence"
```

## Browser and model configuration

Browser rendering is optional:

```bash
python -m pip install -e ".[browser]"
python -m playwright install chromium
```

Model-backed review uses an OpenAI-compatible Chat Completions endpoint:

- `OMNI_API_KEY` (or `OPENAI_API_KEY`)
- `OMNI_MODEL`
- `OMNI_BASE_URL` (optional; defaults to `https://api.openai.com/v1`)

Use a vision-capable model for screenshot review. Prompts, reports, context files, and screenshots are sent to the configured provider. Review provider retention terms and never commit credentials.

## Coverage and boundaries

| Surface | Checks | Evidence |
|---|---|---|
| Code | selected credential-like literals, dynamic execution, shell=True, disabled TLS verification, wildcard CORS, unsafe HTML injection | Static heuristics |
| Website | initial HTML title/lang/viewport/landmarks, image alt, links, selected security headers, HTTPS | HTTP response + HTML |
| Browser | Chromium screenshot, page exceptions, document width | Runtime capture |
| Visual | hierarchy, spacing, typography, contrast, visible defects | Model interpretation of screenshot |
| Agent | prompt and optional bounded text-file context | Provider response |

The CLI does not crawl every route, authenticate, test authorization, exploit vulnerabilities, scan dependency advisories, or certify a design. A clean report is not proof of safety. Use dedicated scanners and human review before release.

Exit codes: `0` no HIGH findings, `1` at least one HIGH/BLOCK finding, `2` agent/configuration/command error.
