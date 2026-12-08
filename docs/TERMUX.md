# KAVETH on Android · Termux Edition

KAVETH provides a dedicated installer and interactive terminal for Android. The base CLI works without root access, an AI account, or an API key.

## Requirements

- Android 7.0 or newer with a supported Termux build.
- Internet access for the initial package and repository downloads.
- Enough free internal storage for Python, Git, the KAVETH checkout, and any optional model server.
- Rust/Cargo and Python 3.10+ (installed by the KAVETH setup script).

Install Termux from [F-Droid](https://f-droid.org/packages/com.termux/) or the official [Termux GitHub releases](https://github.com/termux/termux-app/releases). Keep Termux and its add-ons on the same distribution source; their APK signatures are not interchangeable. Wait for the first-launch bootstrap to finish before running commands. [Official installation details](https://github.com/termux/termux-app#installation).

## Fresh install · one setup sequence

Paste this entire command into a new Termux session:

~~~bash
pkg update && pkg install -y git && git clone https://github.com/Mcpecreative28/KA-VETH.git && cd KA-VETH && bash scripts/install-termux.sh
~~~

The installer performs the remaining setup:

1. Updates Termux package indexes and installed packages.
2. Installs Git, Python, pip, nano, curl, and Termux tools.
3. Installs Rust/Cargo and Python 3.10+.
4. Builds and installs the native Rust CLI.
5. Installs Python compatibility workflows and verifies the command.

The installer is safe to re-run from the repository root. It does not erase projects, reset Git changes, request root, install a model, or store provider credentials.

If the command stops during package setup, resolve the package-manager issue first. The official [Termux package-management guide](https://github.com/termux/termux-packages/wiki/Package-Management) documents mirror recovery with `termux-change-repo`. Do not add unofficial repositories or disable package signature verification.

### Existing checkout

If `~/OMNI-Intelligence-X` already exists, do not clone it again:

~~~bash
cd ~/OMNI-Intelligence-X
git status
git pull --ff-only
bash scripts/install-termux.sh
~~~

Review local changes before pulling. If Git reports modified files or a conflict, stop and resolve them rather than using `git reset --hard`.

## Open the KAVETH terminal

~~~bash
kaveth --help
kaveth doctor
~~~

The legacy Python interactive workspace (run with kaveth termux) has the following actions:

| Menu | Function |
|---|---|
| System check | Python, Git, pip, project, Termux, and provider configuration |
| Route a task | Select a domain playbook using the existing keyword router |
| Audit current folder | Run KAVETH's static source-pattern audit |
| Ask the agent | Send a prompt to the configured model |
| Agent workflow | Use a named planning, research, build, debug, review, security, design, test, or verification prompt |
| Configure AI | Select a provider for the current KAVETH session |
| Setup / repair | Re-run the dependency installer |

Direct commands remain available:

~~~bash
kaveth --help
kaveth --version
kaveth doctor
kaveth route "review the authentication architecture"
kaveth audit --path .
kaveth agent ask "Explain the architecture and list unknowns"
kaveth agent run review "Review this repository for regressions"
~~~

The menu is a terminal interface, not a graphical IDE. Agent workflows currently generate model responses and proposals; they do not autonomously edit files, run arbitrary shell commands, deploy projects, or create a multi-agent team.

## AI providers

The base terminal, task router, and static audits do not need an AI provider. Agent responses do.

Select **Configure AI** from the menu. Provider settings and keys are held in the current KAVETH process only; they are not written to files. When the terminal closes, configure the provider again in the next session.

| Provider | Required values |
|---|---|
| Local / Ollama-compatible | Reachable endpoint and model ID; no key if the server has no authentication |
| OpenAI-compatible | Base URL, model ID, and key when required by the endpoint |
| Anthropic | Model ID and Anthropic API key |
| Google Gemini | Model ID and Google API key |

The default local endpoint is `http://127.0.0.1:11434/v1`. This is only a default address; Termux does not install or start Ollama. A compatible model server may run on another computer on the same Wi-Fi network. Use that server's reachable LAN address and keep it protected by authentication/firewall rules. Do not expose an unauthenticated model endpoint to the public internet.

The adapters support specific protocols: OpenAI-compatible Chat Completions, Anthropic Messages, and Gemini generateContent. A provider with a proprietary API needs a dedicated adapter. A key does not guarantee access to every model or provider.

## Projects and Android storage

KAVETH works from Termux's private home directory. To access Downloads or Documents, grant Android storage access once:

~~~bash
termux-setup-storage
~~~

Accept the Android permission request, then access files:

~~~bash
cd ~/storage/downloads
ls
~~~

For development, keep Git checkouts and executable project environments inside Termux home. If a project in shared storage has permission problems, copy it into home:

~~~bash
cp -r ~/storage/downloads/YourProject ~/YourProject
cd ~/YourProject
kaveth audit --path .
~~~

## Update KAVETH

~~~bash
cd ~/OMNI-Intelligence-X
git status
git pull --ff-only
bash scripts/install-termux.sh
~~~

Update Termux packages independently when needed:

~~~bash
pkg update
pkg upgrade
~~~

## Terminal controls

| Action | Control |
|---|---|
| Stop a running command | Ctrl + C (usually Volume Down + C) |
| Paste | Long-press the terminal and choose Paste |
| Copy | Long-press terminal text |
| Change text size | Pinch the terminal |
| New shell session | Open the Termux navigation drawer |
| Edit a text file | `nano filename` |
| Return to home | `cd ~` |

Optional extra keys can be enabled in `~/.termux/termux.properties`. Optional colors/fonts are available through [Termux:Styling](https://f-droid.org/packages/com.termux.styling/); install the add-on from the same source as the Termux app.

## Diagnostics and recovery

Run:

~~~bash
kaveth doctor
termux-info
df -h "$HOME"
python --version
git --version
~~~

| Problem | Recovery |
|---|---|
| `pkg update` reports missing Release file or unreachable repository | Run `termux-change-repo`, select a reachable Main mirror, then retry `pkg update`. |
| Git or Python is missing | Run `pkg update && pkg install -y git python python-pip`. |
| Python is below 3.10 | Update Termux from its original source, then run `pkg upgrade`. |
| `kaveth: command not found` | From the repository root, run `bash scripts/install-termux.sh`; then open a new Termux session. |
| Agent says connection refused | Check the selected endpoint, port, model server, Wi-Fi, and firewall. |
| Provider key is missing | Reopen the KAVETH terminal and configure the provider again. Keys are session-only. |
| Playwright or Chromium fails | Use the HTTP-only website audit on Android or run browser capture on a supported desktop environment. |

## Android support boundaries

| Capability | Termux status |
|---|---|
| KAVETH Rust CLI (help, version, doctor, skills, playbooks) | Supported by this repository's Python requirements |
| Task routing and static source audit | Supported |
| Basic HTTP website audit | Supported when the site is reachable |
| Model-backed agent responses | Requires a reachable compatible model endpoint or user-provided remote credentials |
| Ollama running directly on the phone | Not installed or guaranteed by KAVETH |
| Playwright + desktop Chromium | Not guaranteed on Android |
| Visual Studio workspace, Android APK packaging, public hosting | Not implemented by the current CLI |

The Rust CLI has no third-party crate dependencies. Python remains installed for compatibility commands. Optional browser capture is desktop-oriented and is not part of the Termux installer.

## Remove KAVETH

Uninstall the Python package:

~~~bash
cargo uninstall kaveth
python -m pip uninstall kaveth
~~~

Remove the repository only if you no longer need its files:

~~~bash
cd ~
rm -rf "$HOME/OMNI-Intelligence-X"
~~~

The final command permanently deletes the repository folder. It does not uninstall Termux itself.
