# OMNI DevTools

## CLI

From the repository root:

~~~bash
python -m pip install -e .
omni --help
omni --version
omni route "review the authentication architecture"
omni audit --path .
omni audit --path ./src
omni audit --url https://example.com --json --out report.json
omni agent ask "Review this API design for failure modes" --file ./docs/architecture.md
omni agent run design "Review visual hierarchy and responsive behavior"
omni agent run security "Review auth and session boundaries" --file ./src/auth.ts
omni agent run navigation "Audit route structure"
omni agent run verify "Check this release claim against the evidence"
~~~

## Browser and model configuration

Browser rendering is optional:

```bash
python -m pip install -e ".[browser]"
python -m playwright install chromium
```

Model-backed review is local-first and requires no API key by default. OMNI also includes native adapters for Anthropic Messages and Google Gemini, plus a generic OpenAI-compatible adapter for providers such as OpenAI, OpenRouter, Groq, Together, DeepSeek, Mistral and compatible gateways.

- Install Ollama, then run `ollama pull qwen2.5:7b`.
- `OMNI_MODEL` (optional; defaults to `qwen2.5:7b`).
- `OMNI_BASE_URL` (optional; defaults to `http://127.0.0.1:11434/v1`).
- `OMNI_PROVIDER=ollama|openai-compatible|anthropic|gemini` selects the adapter (default `ollama`).
- `OMNI_API_KEY` / provider-specific variables are only needed for remote providers. For example `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, or `GOOGLE_API_KEY`.
- OpenAI-compatible services use `OMNI_API_KEY`, `OMNI_MODEL`, and `OMNI_BASE_URL`.

Local inference runs on the user machine. Model downloads need internet and disk space. Choose a vision-capable local model for screenshot review. Remote endpoints receive the submitted prompts and context; review their retention terms.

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


## Keyless local agent quickstart

```bash
ollama pull qwen2.5:7b
omni agent run review "Review this repository"
omni agent run security "Review authentication boundaries"
```

Local inference has no per-request API charge, but uses local hardware, RAM/VRAM, electricity, and storage. Model weights are downloaded separately.


## Provider configuration

| Provider mode | Environment | Protocol |
|---|---|---|
| Local Ollama | `OMNI_PROVIDER=ollama` | Local OpenAI-compatible endpoint; no key |
| OpenAI / compatible gateways | `OMNI_PROVIDER=openai-compatible`, `OMNI_API_KEY`, `OMNI_MODEL`, optional `OMNI_BASE_URL` | Chat Completions |
| Anthropic | `OMNI_PROVIDER=anthropic`, `ANTHROPIC_API_KEY`, `OMNI_MODEL` | Messages API |
| Google Gemini | `OMNI_PROVIDER=gemini`, `GEMINI_API_KEY` or `GOOGLE_API_KEY`, `OMNI_MODEL` | generateContent |

OpenAI-compatible gateways cover many services, but not every provider's proprietary API. Provider credentials are read from environment variables; OMNI does not save them. Model names and supported capabilities depend on the provider. The default local text model may not support image input; use a local vision model for screenshot analysis.


## Android / Termux (F-Droid)

The Python CLI is intended to run in Termux on Android with Python 3.10+. Follow the complete [Termux guide](../docs/TERMUX.md) for installation, shell commands, model-provider setup, limitations, and troubleshooting.

Minimal setup:

~~~bash
pkg update && pkg upgrade
pkg install git python
git clone https://github.com/Mcpecreative28/OMNI-Intelligence-X.git
cd OMNI-Intelligence-X
python -m pip install -e .
omni --help
~~~

Termux supports the regular Python CLI commands. Playwright/Chromium screenshot capture is not guaranteed on Android. The default Ollama endpoint is only usable if a compatible inference server is actually running and reachable; Termux does not automatically install Ollama. For remote providers, supply your own key in the shell environment. Do not store credentials in repository files.
