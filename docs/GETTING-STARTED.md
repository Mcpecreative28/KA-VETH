# KAVETH — Getting Started

## 1. Choose a starting point

| Goal | Start here |
|---|---|
| Read the instruction library | [Master Skill](../MASTER/SKILL.md) and [Skill Index](../SKILLS-INDEX.md) |
| Install the local CLI | This guide |
| Use Android / Termux | [Termux guide](TERMUX.md) |
| Connect a coding agent | [Platform matrix](../integrations/PLATFORM-MATRIX.md) |
| Configure model inference | [Provider setup](../README.md#configure-ai-providers) |

The Markdown library can be used without Python, an API key, an account, or a model. The CLI is optional.

## 2. Requirements

- Rust 1.74 or newer and Cargo for the native CLI.
- Python 3.10 or newer for compatibility commands (provider adapters and advanced workflows).
- Git for cloning and updating.
- A model endpoint only for model-backed agent responses.
- Optional Playwright and Chromium for browser screenshots.

## 3. Clone the repository

~~~bash
git clone https://github.com/Mcpecreative28/KA-VETH.git
cd KA-VETH
~~~

A ZIP download is sufficient for read-only use. Git is needed for updates.

## 4. Install the Rust CLI

### All platforms

~~~bash
cargo install --path .
~~~

Alternatively, build with cargo build --release. Ensure ~/.cargo/bin is on PATH.

### Python compatibility layer

Provider adapters and advanced workflows still use Python in this release. Install them in an isolated environment:

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
~~~

If script activation is restricted, call the environment's interpreter directly:

~~~powershell
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\kaveth.exe --help
~~~

### Verify

~~~bash
kaveth --version
kaveth --help
kaveth doctor
kaveth skills
kaveth playbooks
~~~

The legacy `omni` command remains available for compatibility.

## 5. Run a first task

~~~bash
kaveth
kaveth route "review the authentication architecture"
kaveth audit --path .
~~~

These commands do not require an AI provider. Model-backed prompts do:

~~~bash
kaveth agent ask "Explain the main reliability risks in this project"
kaveth agent run review "Review this change for regressions"
~~~

## 6. Use KAVETH with a coding agent

1. Open the repository root in the agent's workspace.
2. Confirm that the host discovers its supported project instruction file: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or `.cursor/rules/kaveth.mdc`.
3. Read [MASTER/SKILL.md](../MASTER/SKILL.md).
4. Select one primary domain in [SKILLS-INDEX.md](../SKILLS-INDEX.md).
5. Load the matching playbook from [PLAYBOOKS/](../PLAYBOOKS/).
6. Load only the specialist sections needed from [DIVISIONS/](../DIVISIONS/).
7. Check [PLATFORM-MATRIX.md](../integrations/PLATFORM-MATRIX.md) for host-specific setup.

Do not preload all 1,000 specialist specifications. File presence does not prove that an agent host discovered a skill or can execute a tool.

## 7. Configure inference (optional)

### Local Ollama

Install Ollama using its official instructions, start its service, then pull a model supported by your hardware:

~~~bash
ollama pull qwen2.5:7b
~~~

KAVETH defaults to the local Ollama-compatible endpoint `http://127.0.0.1:11434/v1`. Model downloads and inference consume storage, memory, compute, electricity, and time.

### Remote OpenAI-compatible endpoint

~~~bash
export OMNI_PROVIDER=openai-compatible
export OMNI_API_KEY="YOUR_API_KEY"
export OMNI_MODEL="YOUR_MODEL_ID"
export OMNI_BASE_URL="https://api.openai.com/v1"
kaveth agent ask "Review this design"
~~~

Use the endpoint and model ID documented by your provider. Anthropic and Gemini have separate adapters; see the [provider reference](../README.md#configure-ai-providers).

Credentials are read at runtime and are not saved in a KAVETH config file. Never commit keys or paste them into issue reports. Remote providers receive the prompts and context you submit.

## 8. Optional browser capture

~~~bash
python -m pip install -e ".[browser]"
python -m playwright install chromium
kaveth audit --url https://example.com --visual
~~~

Browser capture is optional and desktop-oriented. It is not full browser testing, authenticated crawling, or responsive certification.

## 9. Update

~~~bash
git status
git pull --ff-only
python -m pip install -e .
~~~

Review local changes before pulling. Do not discard local work to resolve a conflict.

## 10. Verify changes

~~~bash
cargo fmt --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test --locked
python -m unittest discover -s tests -v
python scripts/validate_repository.py
python -m py_compile omni_cli.py omni_runtime.py omni_terminal.py
bash -n scripts/install-termux.sh
~~~

Run checks from the repository root. Report failures as failures; do not change independent expected results just to obtain a green run.

## Scope and limitations

KAVETH is an instruction library and Rust-first local developer CLI. Provider-backed agent workflows and selected audits still use a Python compatibility layer; see the Rust migration guide. It is not a foundation model, graphical IDE, autonomous multi-agent runtime, APK builder, hosted AI service, or security certification. Agent workflows generate model responses and proposals; apply changes using the host's authorized development tools.
