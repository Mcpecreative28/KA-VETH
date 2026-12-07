# KAVETH DevTools

## CLI

From the repository root:

~~~bash
python -m pip install -e .
kaveth
kaveth termux
kaveth doctor
kaveth setup
kaveth --help
kaveth --version
kaveth route "review the authentication architecture"
kaveth audit --path .
kaveth audit --path ./src
kaveth audit --url https://example.com --json --out report.json
kaveth agent ask "Review this API design for failure modes" --file ./docs/architecture.md
kaveth agent run design "Review visual hierarchy and responsive behavior"
kaveth agent run security "Review auth and session boundaries" --file ./src/auth.ts
kaveth agent run navigation "Audit route structure"
kaveth agent run verify "Check this release claim against the evidence"
~~~

## Browser and model configuration

Browser rendering is optional:

```bash
python -m pip install -e ".[browser]"
python -m playwright install chromium
```

Model-backed review is local-first and requires no API key by default. KAVETH also includes native adapters for Anthropic Messages and Google Gemini, plus a generic OpenAI-compatible adapter for providers such as OpenAI, OpenRouter, Groq, Together, DeepSeek, Mistral and compatible gateways.

- Install Ollama, then run `ollama pull qwen2.5:7b`.
- `KAVETH_MODEL` (optional; defaults to `qwen2.5:7b`).
- `KAVETH_BASE_URL` (optional; defaults to `http://127.0.0.1:11434/v1`).
- `KAVETH_PROVIDER=ollama|openai-compatible|anthropic|gemini` selects the adapter (default `ollama`).
- `KAVETH_API_KEY` / provider-specific variables are only needed for remote providers. For example `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, or `GOOGLE_API_KEY`.
- OpenAI-compatible services use `KAVETH_API_KEY`, `KAVETH_MODEL`, and `KAVETH_BASE_URL`.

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
kaveth agent run review "Review this repository"
kaveth agent run security "Review authentication boundaries"
```

Local inference has no per-request API charge, but uses local hardware, RAM/VRAM, electricity, and storage. Model weights are downloaded separately.


## Provider configuration

| Provider mode | Environment | Protocol |
|---|---|---|
| Local Ollama | `KAVETH_PROVIDER=ollama` | Local OpenAI-compatible endpoint; no key |
| OpenAI / compatible gateways | `KAVETH_PROVIDER=openai-compatible`, `KAVETH_API_KEY`, `KAVETH_MODEL`, optional `KAVETH_BASE_URL` | Chat Completions |
| Anthropic | `KAVETH_PROVIDER=anthropic`, `ANTHROPIC_API_KEY`, `KAVETH_MODEL` | Messages API |
| Google Gemini | `KAVETH_PROVIDER=gemini`, `GEMINI_API_KEY` or `GOOGLE_API_KEY`, `KAVETH_MODEL` | generateContent |

OpenAI-compatible gateways cover many services, but not every provider's proprietary API. Provider credentials are read from environment variables; KAVETH does not save them. Model names and supported capabilities depend on the provider. The default local text model may not support image input; use a local vision model for screenshot analysis.


## Android / Termux

Use the dedicated [Termux edition](../docs/TERMUX.md). The first setup sequence installs the repository and invokes the dependency installer:

~~~bash
pkg update && pkg install -y git && git clone https://github.com/Mcpecreative28/KAVETH-Intelligence-X.git && cd KAVETH-Intelligence-X && bash scripts/install-termux.sh
~~~

Launch the interactive terminal with `kaveth`. It includes diagnostics, routing, source audit, agent prompts, workflow shortcuts, and session-only provider setup. Use `kaveth doctor` for environment checks and `kaveth setup` to rerun the installer. Termux does not guarantee Playwright/Chromium, on-device Ollama, APK packaging, or the proposed Studio workspace.
