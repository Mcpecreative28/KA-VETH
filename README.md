<div align="center">

<img src="assets/kaveth-banner.webp" alt="KAVETH" width="100%"/>

[![CI](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/validate.yml) [![CodeQL](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/codeql.yml) [![Version](https://img.shields.io/badge/version-4.6.0-315b73?style=for-the-badge)](CHANGELOG.md) [![Specialist Specifications](https://img.shields.io/badge/specialist%20specifications-1%2C000-06b6d4?style=for-the-badge)](SKILLS-INDEX.md) [![Divisions](https://img.shields.io/badge/divisions-30-8b5cf6?style=for-the-badge)](PLAYBOOKS/) [![License: MIT](https://img.shields.io/badge/license-MIT-6b806f?style=for-the-badge)](LICENSE)

**A modular AI operating library with a local-first developer terminal.**

[Getting Started](docs/GETTING-STARTED.md) · [Android / Termux](#android--termux) · [CLI Guide](#cli-usage) · [AI Providers](#configure-ai-providers) · [Skills & Playbooks](#skills-and-playbooks) · [Design & Security Standards](docs/REFERENCE-BASELINE.md) · [Documentation](#documentation) · [Contributing](#contributing)

</div>

---

## What is KAVETH?

KAVETH is an open-source collection of structured AI instructions, domain workflows, specialist specifications, evaluation protocols, and a Rust-first command-line toolkit with Python compatibility adapters.

It helps an AI agent choose a suitable method, work within explicit boundaries, and verify claims against available evidence.

> KAVETH is not a new foundation model and does not train or upgrade the model you connect. Skills are instructions. They do not add model parameters, tools, permissions, private data, or guaranteed accuracy.

## What is included

| Component | Included capability |
|---|---|
| Master operating instructions | Task interpretation, routing, precedence, safety, and verification |
| 30 domain playbooks | Repeatable workflows, failure modes, and quality gates |
| 1,000 specialist specifications | Narrow task methods grouped into 30 domain packs |
| Rust-first CLI + Python compatibility layer | Guided workspace, diagnostics, task routing, source-pattern checks, website checks, agent prompts |
| Local-first model runtime | Ollama by default; remote providers are optional |
| Provider adapters | Ollama, Anthropic Messages, Google Gemini, and OpenAI-compatible Chat Completions |
| Agent integrations | Shared instructions and adapters for selected coding-agent environments |
| Evaluation resources | Rubrics, regression cases, evidence templates, and token-efficiency guidance |
| Design engineering | Product UI, design tokens, responsive systems, SVG safety, accessibility, and performance |
| Security engineering | Threat modeling, OWASP mapping, AI-agent security, code review, and audit evidence |

The 1,000 entries are specialist specifications—not 1,000 independently trained models or individually certified agents.

## Getting started

### Requirements

- Rust 1.74 or newer and Cargo for the native CLI.
- Python 3.10 or newer for compatibility commands such as provider-backed agents and advanced audits.
- Git, if you want to clone the repository.
- For local AI responses: [Ollama](https://ollama.com/) and enough RAM/VRAM and disk space for your chosen model.
- Internet access for installation, model downloads, and optional remote providers.

The instruction library can be read without installing Python or an AI model.

### 1. Get the repository

~~~bash
git clone https://github.com/Mcpecreative28/KA-VETH.git
cd KA-VETH
~~~

Alternatively, download the repository ZIP from GitHub and extract it.

### 2. Install the CLI

~~~bash
cargo install --path .
~~~

For advanced compatibility commands, also install the Python package:

~~~bash
python -m pip install -e .
~~~

Check the installation:

~~~bash
kaveth --help
kaveth --version
~~~

If the <code>kaveth</code> command is not found, ensure <code>~/.cargo/bin</code> is on PATH. See [Rust migration and installation](docs/RUST-MIGRATION.md).

### 3. Start with the instruction library

1. Read [MASTER/SKILL.md](MASTER/SKILL.md).
2. Find a relevant domain in [SKILLS-INDEX.md](SKILLS-INDEX.md).
3. Open its playbook in [PLAYBOOKS/](PLAYBOOKS/).
4. Load only the specialist sections needed.
5. Define acceptance criteria and verify the result.

Do not load all 1,000 specifications for every task. Progressive disclosure keeps context focused.

### 4. Enable local AI (optional)

The CLI defaults to local Ollama. This mode does not require an API key or a paid hosted inference account.

Install [Ollama](https://ollama.com/), make sure its local service is running, then download the default model:

~~~bash
ollama pull qwen2.5:7b
~~~

Try an agent workflow:

~~~bash
kaveth agent ask "Explain the main reliability risks in this project"
kaveth agent run review "Review the architecture and list the highest-risk issues"
~~~

The model is downloaded separately and uses your computer's resources. The default <code>qwen2.5:7b</code> model is text-focused; screenshot/image review requires a vision-capable model supported by your Ollama installation.

## Android / Termux

KAVETH has a dedicated Termux installer and an interactive terminal designed for Android. After installing Termux and waiting for its first-launch setup, run this **single setup sequence** from the empty shell:

~~~bash
pkg update && pkg install -y git && git clone https://github.com/Mcpecreative28/KA-VETH.git && cd KA-VETH && bash scripts/install-termux.sh
~~~

The installer installs Rust/Cargo and Python, builds the native Rust CLI, installs compatibility workflows, and verifies the command. No root access, API key, or extra Python runtime package is required for the base CLI.

Start with the native Rust commands:

~~~bash
kaveth --help
kaveth doctor
kaveth skills
kaveth playbooks
~~~

The interactive legacy workspace is available with `kaveth termux` and still uses the Python compatibility layer.

The terminal includes system diagnostics, task routing, project audits, agent prompts, workflow shortcuts, and session-only provider setup. Run `kaveth doctor` for environment checks, `kaveth --help` for command reference, or see the **[Termux guide](docs/TERMUX.md)** for first install, updates, troubleshooting, and Android-specific boundaries.

Termux builds the Rust CLI locally and uses Python only for compatibility workflows not yet ported. It does not imply that desktop Playwright/Chromium, on-device Ollama, Android APK packaging, or the proposed Studio workspace are installed or supported automatically. Agent inference needs a reachable local model endpoint or the user's own remote provider credentials. The terminal never saves API keys to disk.

## CLI usage

Run <code>kaveth --help</code> for the Rust CLI. Use <code>kaveth doctor</code>, <code>kaveth skills</code>, and <code>kaveth playbooks</code> for native commands. The interactive workspace is available with <code>kaveth termux</code> and remains a Python compatibility command. <code>kaveth doctor</code> checks the environment; <code>kaveth setup</code> installs or repairs Termux dependencies from a repository checkout.

### Task routing

~~~bash
kaveth route "review the authentication architecture"
kaveth route "design a responsive settings page"
kaveth route "investigate a Python memory leak"
~~~

The current router is a deterministic keyword heuristic. Treat its result as a starting point, not semantic classification or a confidence score.

### Inspect source code

Run built-in static pattern checks on a file or directory:

~~~bash
kaveth audit --path .
kaveth audit --path ./src
kaveth audit --path ./src/auth.ts
kaveth audit --path . --json
kaveth audit --path . --json --out audit-report.json
~~~

Checks include selected patterns such as credential-like literals, dynamic execution, <code>shell=True</code>, disabled TLS verification, wildcard CORS, and unsafe HTML injection.

### Inspect a website

~~~bash
kaveth audit --url https://example.com
kaveth audit --url https://example.com --json --out website-report.json
~~~

The basic website audit checks the initial HTML response and selected headers: document title, language, viewport metadata, landmarks, image alt attributes, anchor attributes, HTTPS, and selected security headers.

### Capture a browser screenshot

Install the optional browser dependency and Chromium:

~~~bash
python -m pip install -e ".[browser]"
python -m playwright install chromium
~~~

Capture a page:

~~~bash
kaveth audit --url https://example.com --visual
~~~

The screenshot is saved as <code>kaveth-audit.png</code> by default. Choose another path with <code>--output</code>:

~~~bash
kaveth audit --url https://example.com --visual --output ./artifacts/homepage.png
~~~

### Ask an AI agent to review work

With a model provider configured:

~~~bash
kaveth agent ask "Review this API design for failure modes"
~~~

Attach a text file as additional context:

~~~bash
kaveth agent ask "Review the authentication flow" --file ./docs/auth-design.md
~~~

Run a named workflow:

~~~bash
kaveth agent run plan "Plan a migration from REST to event-driven services"
kaveth agent run research "Compare database options for this workload"
kaveth agent run build "Propose a minimal implementation for this feature"
kaveth agent run debug "Find likely causes of the intermittent timeout"
kaveth agent run review "Review this change for regressions"
kaveth agent run security "Review the authorization boundaries"
kaveth agent run design "Review visual hierarchy and responsive behavior"
kaveth agent run navigation "Review routes and navigation labels"
kaveth agent run system "Review reliability and system architecture"
kaveth agent run test "Design regression tests for this module"
kaveth agent run release "Assess release readiness and rollback risks"
kaveth agent run verify "Check whether release claims match the evidence"
~~~

Available workflow names: <code>plan</code>, <code>research</code>, <code>build</code>, <code>debug</code>, <code>review</code>, <code>security</code>, <code>design</code>, <code>navigation</code>, <code>system</code>, <code>test</code>, <code>release</code>, <code>reverse</code>, <code>prompt-crawl</code>, <code>memory</code>, <code>delegate</code>, <code>verify</code>, <code>compact</code>, and <code>docs</code>.

These workflows shape the prompt sent to the configured model. They do not independently edit files, run shell commands, deploy applications, or create agents. Review and apply proposed changes using your normal development tools.

### Combine browser capture and AI review

~~~bash
kaveth audit --url https://example.com --visual --ai
~~~

This requires the optional browser installation and a configured vision-capable model. If the selected model cannot accept images, use a compatible vision model or run browser capture without <code>--ai</code>.

## Configure AI providers

### Provider overview

| Provider mode | Required configuration | API key |
|---|---|---|
| Ollama (default) | Optional <code>OMNI_MODEL</code>, <code>OMNI_BASE_URL</code> | Not required |
| OpenAI-compatible | <code>OMNI_PROVIDER</code>, <code>OMNI_MODEL</code>, optional <code>OMNI_BASE_URL</code> | Usually required |
| Anthropic | <code>OMNI_PROVIDER=anthropic</code>, <code>OMNI_MODEL</code> | Required |
| Google Gemini | <code>OMNI_PROVIDER=gemini</code>, <code>OMNI_MODEL</code> | Required |

Remote providers are opt-in. KAVETH reads credentials from environment variables and does not save them to a project configuration file.

### Ollama (keyless local mode)

Defaults:

- <code>OMNI_PROVIDER=ollama</code>
- <code>OMNI_BASE_URL=http://127.0.0.1:11434/v1</code>
- <code>OMNI_MODEL=qwen2.5:7b</code>

Override the model or endpoint with environment variables. The selected model must already be available in Ollama.

### OpenAI-compatible endpoint

Set the provider mode, API key, model identifier, and—when needed—the provider's documented API base URL.

Linux/macOS:

~~~bash
export OMNI_PROVIDER=openai-compatible
export OMNI_API_KEY="your-api-key"
export OMNI_MODEL="your-model-id"
export OMNI_BASE_URL="https://api.openai.com/v1"
kaveth agent ask "Summarize the main risks in this design"
~~~

Windows PowerShell:

~~~powershell
$env:OMNI_PROVIDER = "openai-compatible"
$env:OMNI_API_KEY = "your-api-key"
$env:OMNI_MODEL = "your-model-id"
$env:OMNI_BASE_URL = "https://api.openai.com/v1"
kaveth agent ask "Summarize the main risks in this design"
~~~

For another compatible gateway, use the base URL and model ID specified by that provider. Compatibility is limited to the Chat Completions request/response format; proprietary APIs may need a dedicated adapter and are not automatically supported.

### Anthropic

Linux/macOS:

~~~bash
export OMNI_PROVIDER=anthropic
export ANTHROPIC_API_KEY="your-anthropic-api-key"
export OMNI_MODEL="your-anthropic-model-id"
kaveth agent ask "Review this design"
~~~

Windows PowerShell:

~~~powershell
$env:OMNI_PROVIDER = "anthropic"
$env:ANTHROPIC_API_KEY = "your-anthropic-api-key"
$env:OMNI_MODEL = "your-anthropic-model-id"
kaveth agent ask "Review this design"
~~~

### Google Gemini

Linux/macOS:

~~~bash
export OMNI_PROVIDER=gemini
export GOOGLE_API_KEY="your-google-api-key"
export OMNI_MODEL="your-gemini-model-id"
kaveth agent ask "Review this design"
~~~

Windows PowerShell:

~~~powershell
$env:OMNI_PROVIDER = "gemini"
$env:GOOGLE_API_KEY = "your-google-api-key"
$env:OMNI_MODEL = "your-gemini-model-id"
kaveth agent ask "Review this design"
~~~

Use model identifiers currently supported by the provider. Availability, model names, quotas, pricing, and image capabilities can change; check the provider's own documentation.

**Credential safety:** never commit API keys, paste them into issue reports, or place them in source files. Terminal environment variables are generally scoped to that session. Remote providers receive the prompts and context you submit; review their data-handling terms before sending private code or documents.

## Skills and playbooks

KAVETH's instruction library is designed for selective use:

1. **Master instructions** — [MASTER/SKILL.md](MASTER/SKILL.md)
2. **Domain index** — [SKILLS-INDEX.md](SKILLS-INDEX.md)
3. **Domain playbooks** — [PLAYBOOKS/](PLAYBOOKS/)
4. **Specialist packs** — [DIVISIONS/](DIVISIONS/)
5. **Quality standard** — [QUALITY-STANDARD.md](QUALITY-STANDARD.md)

The 30 domains cover general and advanced reasoning, critical thinking, mathematics, natural sciences, health education, computer science, software and systems engineering, cybersecurity, AI/ML, agent systems, data, design, creative work, language, education, research, business, governance education, manufacturing, humanities, and meta-intelligence.

## Agent and tool integrations

Start with:

- [Platform compatibility matrix](integrations/PLATFORM-MATRIX.md)
- [Command router](integrations/COMMAND-ROUTER.md)
- [Portable agent skills](.agents/skills/)
- [Claude Code adapters](.claude/skills/)
- [Hermes adapter notes](integrations/hermes/README.md)
- [Cognee integration notes](integrations/cognee/README.md)

An instruction or adapter file being present does not mean the external application is installed or that the integration has been runtime-tested on every version. Some integrations require separate software, services, or credentials.

## Documentation

| Document | What it covers |
|---|---|
| [Engineering reference baseline](docs/REFERENCE-BASELINE.md) | Dated security, accessibility, SVG, Rust, and supply-chain references |
| [Rust migration guide](docs/RUST-MIGRATION.md) | Rust CLI install, command ownership, Python compatibility boundary, and staged porting plan |
| [Getting Started](docs/GETTING-STARTED.md) | Cross-platform setup, first commands, agent integration, provider configuration, and updates |
| [CLI & DevTools guide](integrations/DEVTOOLS.md) | Commands, optional browser setup, provider configuration, and audit boundaries |
| [Android / Termux guide](docs/TERMUX.md) | F-Droid installation, Android setup, commands, providers, updates, and troubleshooting |
| [System architecture](docs/ARCHITECTURE.md) | Operating layers, routing, context budget, and trust boundaries |
| [Studio architecture](docs/STUDIO-ARCHITECTURE.md) | Proposed direction for a future local-first development workspace |
| [Reliability & evidence](docs/RELIABILITY-AND-EVIDENCE.md) | Evidence classes, verification, freshness, and stop conditions |
| [Tool & autonomy boundaries](docs/TOOL-AND-AUTONOMY-BOUNDARIES.md) | Permission and action boundaries |
| [Adaptive routing](docs/ADAPTIVE-ROUTING.md) | Routing method and limitations |
| [Persistent knowledge](docs/PERSISTENT-KNOWLEDGE.md) | Project-state and memory conventions |
| [Self-evaluation](docs/SELF-EVALUATION.md) | Evaluation decisions and quality gates |
| [Context budget](docs/CONTEXT-BUDGET.md) | Progressive disclosure and context management |
| [Token efficiency](docs/TOKEN-EFFICIENCY.md) | Token-efficiency guidance |
| [Evaluation library](EVALUATION/README.md) | Rubrics, test cases, and benchmark definitions |
| [Examples](examples/README.md) | Example workflows and reports |
| [Changelog](CHANGELOG.md) | Version history |

## Current scope and limitations

KAVETH is a developer toolkit and instruction library—not yet a complete visual IDE or autonomous software factory.

- The interactive terminal is a text-based command menu, not a graphical project editor or live application preview workspace.
- Agent workflows currently generate model responses; they do not independently apply code changes or orchestrate a multi-agent team.
- Static code checks are heuristics, not full SAST, dependency vulnerability scanning, penetration testing, or security certification.
- Website checks inspect the initial HTTP response and HTML; they do not crawl every route, sign in, test authorization, or exercise all client-side interactions.
- Browser capture uses a fixed desktop viewport and does not prove responsive correctness across devices.
- Local inference has no per-request hosted API charge, but model downloads and inference consume storage, memory, compute, electricity, and time.
- Remote AI providers may charge for usage and require user-managed credentials.
- Android packaging, public project hosting, and one-click deployment are not implemented by the current CLI.

The [Studio architecture document](docs/STUDIO-ARCHITECTURE.md) describes a possible future application layer. It is a design specification, not a feature checklist claiming those capabilities already exist.

## Development and tests

Build and test the Rust CLI, then test the Python compatibility layer:

~~~bash
cargo fmt --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test --locked
python -m pip install -e .
python -m unittest discover -s tests -v
python -m py_compile omni_cli.py omni_runtime.py
~~~

Browser-related work may also require a working Chromium installation.

## Community and security

- [Contribution guide](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Security policy](SECURITY.md)
- [Report a bug](https://github.com/Mcpecreative28/KA-VETH/issues/new?template=bug-report.yml)
- [Request a feature](https://github.com/Mcpecreative28/KA-VETH/issues/new?template=feature-request.yml)

## Contributing

Contributions are welcome. Before opening a change:

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [QUALITY-STANDARD.md](QUALITY-STANDARD.md).
2. Keep changes scoped and preserve stable specialist identifiers.
3. Add regression tests for behavior changes.
4. Keep test oracles independent from the implementation where practical.
5. Document limitations and distinguish tested behavior from assumptions.
6. Never add real API keys, credentials, private user data, or unlicensed assets.

## License

KAVETH is distributed under the [MIT License](LICENSE). See the license file for the exact terms.

---

<div align="center">

**Think clearly. Work within boundaries. Verify what matters.**

<sub>KAVETH · Open-source instruction library and developer toolkit</sub>

</div>
