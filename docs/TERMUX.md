# OMNI Intelligence X on Android (Termux)

This guide explains how to install and use the OMNI Python CLI on Android through Termux from F-Droid, starting with a clean installation.

> **Compatibility boundary:** Termux support covers the Python CLI, task routing, static source audits, HTTP website audits, and requests to a reachable AI inference endpoint. It does not mean the proposed OMNI Studio, desktop Playwright/Chromium capture, Android SDK builds, or one-click hosting are available on Android.

## 1. Requirements

- Android 7.0 or newer for the current F-Droid Termux build.
- Internet access for setup and cloning.
- Python 3.10 or newer.
- A few hundred MB of free space for Termux and Python packages. More is needed for projects and model files.

The instruction library and non-AI CLI commands do not need an API key. Agent commands need a reachable model endpoint. Remote providers generally require your own key; a local endpoint does not.

## 2. Install Termux from F-Droid

1. Open the official [Termux F-Droid listing](https://f-droid.org/packages/com.termux/).
2. Install the F-Droid client if needed, then install **Termux** from its listing. You may also download the APK directly from that listing.
3. Open Termux and wait for the initial bootstrap setup to finish.
4. Keep Termux and its add-ons from the same source. F-Droid, GitHub, and other builds use different signing keys; do not mix their APKs or plugins.

Official references: [Termux installation notes](https://github.com/termux/termux-app#installation) · [Package management](https://github.com/termux/termux-packages/wiki).

## 3. Prepare Termux

Run these commands:

~~~bash
pkg update
pkg upgrade
pkg install git python
~~~

Verify the tools:

~~~bash
python --version
python -m pip --version
git --version
uname -m
~~~

OMNI requires Python 3.10+. If your Python version is older, update Termux packages before continuing.

Optional editor:

~~~bash
pkg install nano
~~~

To access Android shared storage such as Downloads, run:

~~~bash
termux-setup-storage
~~~

Accept Android's permission prompt. Shared storage appears under ~/storage/, including ~/storage/downloads. This permission is optional. For reliability, keep OMNI inside Termux's private home directory.

## 4. Download the repository

Fresh installation:

~~~bash
cd ~
git clone https://github.com/Mcpecreative28/OMNI-Intelligence-X.git
cd OMNI-Intelligence-X
~~~

If you already cloned the repository:

~~~bash
cd ~/OMNI-Intelligence-X
git pull --ff-only
~~~

Confirm the files exist:

~~~bash
ls
~~~

You should see README.md, pyproject.toml, and omni_cli.py.

## 5. Install OMNI

From the repository directory:

~~~bash
python -m pip install -e .
~~~

If the build backend reports that setuptools is missing:

~~~bash
pkg install python-setuptools
python -m pip install -e .
~~~

Verify the installation:

~~~bash
omni --version
omni --help
~~~

If Termux says omni: command not found, reopen the shell, return to the repository, and reinstall. As a diagnostic fallback, try:

~~~bash
python -m omni_cli --help
~~~

Do not download unofficial installer scripts.

## 6. First commands — no API key required

These commands inspect local files or make ordinary HTTP requests. They do not call an AI model.

~~~bash
# Route a task to a domain playbook
omni route "review the authentication architecture"

# Audit the current repository
omni audit --path .

# Audit one directory or file
omni audit --path ./src
omni audit --path ./src/auth.py

# Print JSON or save a report
omni audit --path . --json
omni audit --path . --json --out audit-report.json

# Inspect a public website
omni audit --url https://example.com
omni audit --url https://example.com --json --out website-report.json
~~~

Illustrative terminal output (real findings depend on the project):

~~~text
$ omni --version
4.2.0

$ omni route "review the authentication architecture"
{
  "domain": "Software Engineering",
  "playbook": "PLAYBOOKS/11-software-engineering.md",
  "basis": "CLI keyword heuristic",
  "ambiguous": false
}

$ omni audit --path .
OMNI code-audit · . · REVIEW
[MEDIUM] code-risk: dynamic code execution
~~~

The router is a keyword heuristic, not semantic classification. Static audit checks selected patterns; they are not full SAST, dependency vulnerability analysis, penetration testing, or security certification. A clean report is not proof of security.

## 7. Configure an AI model

### Option A — remote provider

Use your own provider credentials. Keys are read from the current shell environment and are not written to an OMNI project configuration file.

OpenAI-compatible example:

~~~bash
export OMNI_PROVIDER=openai-compatible
export OMNI_BASE_URL="https://api.openai.com/v1"
export OMNI_MODEL="YOUR_MODEL_ID"
read -rsp "API key: " OMNI_API_KEY
echo
export OMNI_API_KEY
omni agent ask "Explain the main reliability risks in this project"
~~~

Replace YOUR_MODEL_ID with a model ID enabled for your provider/account. For another compatible gateway, use its documented base URL and model ID. The adapter uses the Chat Completions protocol; proprietary APIs may require a dedicated adapter.

Anthropic Messages:

~~~bash
export OMNI_PROVIDER=anthropic
export OMNI_MODEL="YOUR_ANTHROPIC_MODEL_ID"
read -rsp "Anthropic API key: " ANTHROPIC_API_KEY
echo
export ANTHROPIC_API_KEY
omni agent ask "Review this design"
~~~

Google Gemini:

~~~bash
export OMNI_PROVIDER=gemini
export OMNI_MODEL="YOUR_GEMINI_MODEL_ID"
read -rsp "Google API key: " GOOGLE_API_KEY
echo
export GOOGLE_API_KEY
omni agent ask "Review this design"
~~~

The read -s prompt does not echo the key on screen. The variable remains in the current shell session and must be entered again after closing Termux. Never put keys in source files, screenshots, public logs, or Git commits.

### Option B — local inference without a provider API key

OMNI's default runtime targets an OpenAI-compatible Ollama endpoint:

~~~text
http://127.0.0.1:11434/v1
~~~

This does **not** mean Ollama is automatically installed or natively supported on every Android/Termux device. The default model qwen2.5:7b may be too large for many phones and is text-focused. You must separately run a compatible inference server on the phone or on another machine you control.

If a compatible server is running on another computer on your Wi-Fi, configure its reachable LAN address (replace the example IP and model):

~~~bash
export OMNI_PROVIDER=openai-compatible
export OMNI_BASE_URL="http://192.168.1.20:11434/v1"
export OMNI_MODEL="YOUR_LOCAL_MODEL_ID"
unset OMNI_API_KEY
omni agent ask "Explain this project's architecture"
~~~

Use the actual host IP, port, endpoint path, and model name from your server. Both devices must be on a network that permits the connection. Do not expose an unauthenticated model server to the public internet. If the server requires a key, set OMNI_API_KEY as instructed by that server.

Local inference avoids a hosted API bill but still consumes hardware, RAM, battery, electricity, and storage.

## 8. Agent workflow commands

After configuring a working model endpoint:

~~~bash
omni agent ask "Explain the architecture and identify unknowns"

omni agent run plan "Plan a small feature with acceptance criteria"
omni agent run research "Compare two database approaches"
omni agent run build "Propose a minimal implementation"
omni agent run debug "Investigate an intermittent timeout"
omni agent run review "Review this repository for regressions"
omni agent run security "Review authentication and authorization"
omni agent run design "Review visual hierarchy and responsive behavior"
omni agent run navigation "Review routes and navigation labels"
omni agent run system "Review reliability and architecture"
omni agent run test "Design regression tests"
omni agent run release "Assess release readiness"
omni agent run verify "Check claims against supplied evidence"
~~~

Other supported workflow names include reverse, prompt-crawl, memory, delegate, compact, and docs. Run omni --help for the authoritative list.

Workflows shape the prompt sent to the model. They do not independently edit files, execute shell commands, or launch autonomous agents.

Attach a text file as context:

~~~bash
omni agent ask "Review this configuration" --file ./config.toml
omni agent run security "Review this source file" --file ./src/auth.py
~~~

## 9. Use files from Android shared storage

After granting storage access:

~~~bash
termux-setup-storage
cd ~/storage/downloads
ls
~~~

For best reliability, keep the OMNI clone under ~/OMNI-Intelligence-X. Android shared storage may have filesystem permission and execution limitations; avoid installing Python packages or running development environments directly from /sdcard.

## 10. Browser screenshot support

The desktop browser workflow depends on Playwright and a compatible Chromium installation. Standard Playwright Chromium installation is not guaranteed to work in Termux/Android.

Use the regular HTTP audit on Termux:

~~~bash
omni audit --url https://example.com
~~~

Do not assume these desktop commands work on Android:

~~~bash
python -m pip install -e ".[browser]"
python -m playwright install chromium
omni audit --url https://example.com --visual
~~~

Run browser capture on a supported desktop/Linux environment instead.

## 11. Update OMNI

From the repository directory:

~~~bash
cd ~/OMNI-Intelligence-X
git pull --ff-only
python -m pip install -e .
omni --version
~~~

If Git reports local changes, inspect them first:

~~~bash
git status
git diff
~~~

Do not discard local edits blindly with git reset --hard.

## 12. Uninstall OMNI

Remove the editable Python package:

~~~bash
python -m pip uninstall omni-intelligence-x
~~~

Remove the cloned repository only if you no longer need its files:

~~~bash
cd ~
rm -rf ~/OMNI-Intelligence-X
~~~

The second command permanently deletes that directory. Check the path before running it. Uninstalling the Python package does not uninstall Termux itself.

## 13. Troubleshooting

| Problem | What to do |
|---|---|
| pkg update repository error | Check internet. Run termux-change-repo if available, select a working mirror, then retry pkg update. |
| python or git not found | Run pkg update && pkg upgrade && pkg install python git. |
| Python below 3.10 | Update Termux packages; OMNI requires Python 3.10+. |
| omni: command not found | Run python -m pip install -e . inside the cloned repository, then reopen the shell. |
| setuptools/build backend error | Run pkg install python-setuptools, then retry the editable install. |
| Agent connection refused | Confirm a model server is running and reachable at OMNI_BASE_URL; check host, port, endpoint path, and Wi-Fi routing. |
| Missing API key | Set the provider-specific key or OMNI_API_KEY in the current shell session. |
| Unknown model | Use the exact model identifier exposed by the configured provider/server. |
| Website audit cannot connect | Check URL, DNS, network access, TLS certificate, and whether the site blocks requests. |
| Playwright/Chromium install fails | This desktop browser feature is not guaranteed on Termux; run it on desktop/Linux. |
| Android kills a long-running task | Keep Termux in the foreground and review battery optimization settings. Android does not guarantee unlimited background execution. |

For package mirror issues, consult the official [Termux package management guide](https://github.com/termux/termux-packages/wiki).

## 14. Security and support boundaries

- No root access is required for the documented CLI workflow.
- Do not run random shell scripts copied from the internet with elevated privileges.
- Do not expose a local inference server or development service to an untrusted network.
- OMNI does not bundle a shared API key or provide free hosted inference.
- Prompts and attached files are sent to the configured remote provider. Do not submit private material unless its data policy is acceptable.
- Code and website audits are limited checks, not a replacement for security review.
- Termux compatibility covers the Python CLI. Desktop browser automation, full visual Studio, Android APK packaging, and one-click public hosting are not promised by this guide.

## Quick installation

For users who have installed and opened Termux from F-Droid:

~~~bash
pkg update && pkg upgrade
pkg install git python
cd ~
git clone https://github.com/Mcpecreative28/OMNI-Intelligence-X.git
cd OMNI-Intelligence-X
python -m pip install -e .
omni --version
omni --help
omni route "plan a small software project"
~~~

For a first-time setup, follow the full guide and check the output after each step.
