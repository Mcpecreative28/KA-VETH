# Android Setup: Termux from F-Droid

This is the complete first-run guide for a new Android installation where Termux has not been configured yet. It installs the OMNI Python CLI and explains which features can and cannot run on a phone.

## Compatibility

- Termux with package support requires Android 7.0 or newer.
- OMNI requires Python 3.10 or newer.
- No root access is required.
- The OMNI instruction library, task router, source audit, and basic HTTP website audit do not require an AI API key.
- Agent requests need either a reachable model server or your own remote-provider credentials.
- This guide does not install an Android IDE, Ollama, Playwright/Chromium, Android SDK, or the proposed OMNI Studio.

## 1. Install Termux using F-Droid

1. Open the official [Termux F-Droid page](https://f-droid.org/packages/com.termux/).
2. You do **not** have to install the F-Droid client. You can download the Termux APK directly from the page, or use the F-Droid client if you already use it.
3. Install the APK. If Android asks, allow the browser or file manager to install unknown apps for this installation.
4. Open **Termux** from the app drawer.
5. Keep the screen on while the first bootstrap setup runs. The app extracts its minimal Linux-like environment on first launch. Wait until the shell prompt appears before entering commands.

F-Droid builds may receive updates later than GitHub releases. Termux and all its add-ons must come from the **same installation source** because APK signing keys differ. Do not mix F-Droid Termux with GitHub- or Play-signed Termux add-ons.

Official references: [Termux installation instructions](https://github.com/termux/termux-app#installation) · [Termux package management](https://github.com/termux/termux-packages/wiki/package-management).

### If the first launch does not finish

- Check that Android has an active internet connection.
- Check that the phone has free internal storage. The app, bootstrap, packages, and OMNI checkout need additional space.
- Close and reopen Termux once if the first bootstrap was interrupted.
- Update Termux from the same source you originally installed it from.
- Do not delete Termux app data as a troubleshooting shortcut; that can erase the Termux home directory and installed packages.

## 2. Understand the empty terminal

A new Termux session opens at a prompt similar to:

~~~text
$
~~~

The prompt means the shell is ready. Commands are entered after $; do not type the $ itself. Termux is a terminal environment, not a normal Android settings page.

Useful controls:

| Action | How |
|---|---|
| Show/hide keyboard | Tap the terminal area or Android back control |
| Open terminal extra keys | Use the keyboard row if available; otherwise configure it below |
| Ctrl key | Volume Down acts as Ctrl in the default Termux key mapping |
| Select/copy text | Long-press terminal text |
| Paste | Long-press the terminal area and choose Paste |
| Change text size | Pinch in/out on the terminal |
| New session | Open the navigation drawer and choose New session |

A Bluetooth or USB keyboard also works. Commands are case-sensitive.

### Basic shell commands

| Command | Purpose |
|---|---|
| `pwd` | Show the current directory |
| `ls` / `ls -la` | List files, including hidden files |
| `cd folder` | Enter a folder |
| `cd ~` | Return to the Termux home directory |
| `cd ..` | Move one directory up |
| `clear` | Clear the visible terminal |
| `history` | Show recent commands |
| `cat file.txt` | Print a text file |
| `nano file.txt` | Edit a text file |
| `mkdir folder` | Create a directory |
| `cp source destination` | Copy a file or directory |
| `mv source destination` | Move or rename |
| `exit` | Close the current shell session |

Stop a running command with **Ctrl + C** (usually Volume Down + C). Use `rm` carefully: it deletes files and does not move them to Android's recycle bin.

## 3. First package update

Copy and run one command at a time. The first update can take several minutes.

~~~bash
pkg update
~~~

If asked to continue, type y and press Enter. Then run:

~~~bash
pkg upgrade
~~~

Accept the package changes when prompted. Termux is a rolling-release environment; update packages together rather than performing partial upgrades.

Install the basic tools:

~~~bash
pkg install git python python-pip nano termux-tools
~~~

If a package confirmation appears, enter y.

Verify the environment:

~~~bash
whoami
pwd
uname -m
python --version
python -m pip --version
git --version
termux-info
df -h "$HOME"
~~~

Check that Python reports **3.10 or newer**. The architecture from uname -m is informational; do not download random architecture-specific binaries for OMNI.

### Fix package mirror errors

If pkg update reports that a repository is unavailable, has no Release file, or cannot be verified:

1. Try:

~~~bash
termux-change-repo
~~~

2. Select the **Main repository** and choose a reachable mirror.
3. If you use optional repositories such as X11, change those mirrors too.
4. Run:

~~~bash
pkg update
pkg upgrade
~~~

If termux-change-repo is not found but package access works, try:

~~~bash
pkg install termux-tools
termux-change-repo
~~~

If all mirrors fail, check the network and consult the [official package-management troubleshooting guide](https://github.com/termux/termux-packages/wiki/package-management). Do not add unknown repository URLs or disable package signature checks.

## 4. Optional Android shared-storage access

OMNI works from Termux's private home directory without this permission. Enable shared storage only if you want to access files in Downloads or Documents.

~~~bash
termux-setup-storage
~~~

Accept the Android permission prompt. Check the available shortcuts:

~~~bash
ls -la ~/storage
ls -la ~/storage/downloads
~~~

Typical locations include ~/storage/downloads, ~/storage/documents, and ~/storage/shared.

Keep the Git checkout and Python environment inside $HOME (Termux private storage). Shared Android storage can have different filesystem permissions and is not a good place for editable Python installs or executable project environments.

## 5. Optional terminal appearance

Termux can be used with its default terminal appearance. For an extra-key row, create the settings directory and file:

~~~bash
mkdir -p ~/.termux
nano ~/.termux/termux.properties
~~~

Paste:

~~~text
extra-keys = [['ESC','/','-','HOME','UP','END','PGUP'], ['TAB','CTRL','ALT','LEFT','DOWN','RIGHT','PGDN']]
~~~

In nano, save with **Ctrl + O**, press Enter, then exit with **Ctrl + X**. Reload the settings:

~~~bash
termux-reload-settings
~~~

If the command is unavailable, install/update termux-tools:

~~~bash
pkg install termux-tools
~~~

This configuration is optional. You can remove the extra-keys line later if the row does not fit your keyboard.

### Optional colors and fonts

For a visual theme and font picker, install [Termux:Styling](https://f-droid.org/packages/com.termux.styling/) from the same source as Termux. It is an optional add-on; OMNI does not depend on it. Do not mix add-ons signed by F-Droid with Termux installed from GitHub or another source.

## 6. Download OMNI

Move to the Termux home directory:

~~~bash
cd ~
~~~

Clone the public repository:

~~~bash
git clone https://github.com/Mcpecreative28/OMNI-Intelligence-X.git
~~~

Enter the project:

~~~bash
cd ~/OMNI-Intelligence-X
~~~

Check the downloaded files:

~~~bash
pwd
ls -la
~~~

The root should include README.md, pyproject.toml, omni_cli.py, and omni_runtime.py.

If Git says the folder already exists, do not clone it again. Update the existing checkout instead:

~~~bash
cd ~/OMNI-Intelligence-X
git status
git pull --ff-only
~~~

If git status shows local edits, inspect them before pulling. Do not use git reset --hard to force an update.

## 7. Install the OMNI command

Make sure you are in the repository root:

~~~bash
cd ~/OMNI-Intelligence-X
~~~

Install OMNI in editable mode:

~~~bash
python -m pip install -e .
~~~

This installs the Python package and registers the omni command. The project has no mandatory third-party runtime dependencies; the provider runtime uses Python's standard library.

Verify:

~~~bash
omni --version
omni --help
~~~

The version should match the repository release. You can also run the module directly:

~~~bash
python -m omni_cli --help
~~~

If python -m pip is missing:

~~~bash
pkg install python-pip
python -m pip --version
python -m pip install -e .
~~~

If installation reports a missing build backend or setuptools, first update Termux packages. Then retry the install. Do not install packages from random APKs or run an unverified shell installer.

If omni: command not found appears after a successful install, run:

~~~bash
python -m pip show omni-intelligence-x
python -m pip install -e .
echo "$PATH"
~~~

Open a new Termux session and retry. The fallback python -m omni_cli --help confirms whether the Python module itself is importable.

## 8. First OMNI commands (no AI key)

These commands do not contact an AI model:

~~~bash
# Show installed version and commands
omni --version
omni --help

# Route a task to a domain playbook
omni route "review the authentication architecture"

# Inspect the current repository
omni audit --path .

# Inspect a source folder
omni audit --path ./scripts

# Save a JSON report
omni audit --path . --json --out omni-report.json

# Inspect a public website's initial HTTP response
omni audit --url https://example.com

# Save the website report
omni audit --url https://example.com --json --out website-report.json
~~~

Example terminal session (illustrative; actual findings depend on repository content):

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
~~~

The router uses keyword matching, not semantic classification. The source audit checks selected text patterns; it is not full SAST, dependency scanning, malware detection, penetration testing, or a security certification. The website audit checks the initial HTML response and selected headers; it does not render JavaScript or crawl all routes.

## 9. Connect an AI model

The OMNI CLI does not include model weights or a hosted AI service. Choose one of the following routes only if you want model-backed agent responses.

### Option A: remote provider (requires your own key)

OpenAI-compatible endpoint:

~~~bash
export OMNI_PROVIDER=openai-compatible
export OMNI_BASE_URL="https://api.openai.com/v1"
export OMNI_MODEL="YOUR_MODEL_ID"
read -rsp "API key: " OMNI_API_KEY
echo
export OMNI_API_KEY
omni agent ask "Explain the main reliability risks in this project"
~~~

Replace YOUR_MODEL_ID with a model identifier enabled for your account. For another OpenAI-compatible gateway, use its documented base URL and model ID. The adapter uses the Chat Completions protocol; a provider with a proprietary protocol needs a dedicated adapter.

Anthropic:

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

The hidden-input prompt does not echo the key. Credentials stay in the current shell environment; closing the session normally means entering them again. Never place keys in repository files, screenshots, chat logs, or Git commits. Prompts and attached context are sent to the selected provider.

### Option B: local model server (no remote-provider key)

The default runtime expects an OpenAI-compatible local endpoint:

~~~text
http://127.0.0.1:11434/v1
~~~

This address is a default, not proof that an inference server is installed. Termux does not automatically install or start Ollama, and a 7B model is too large for many Android phones.

If you have a compatible model server running on another computer on the same Wi-Fi network, configure the server's reachable LAN address:

~~~bash
export OMNI_PROVIDER=openai-compatible
export OMNI_BASE_URL="http://192.168.1.20:11434/v1"
export OMNI_MODEL="YOUR_LOCAL_MODEL_ID"
unset OMNI_API_KEY
omni agent ask "Explain this project's architecture"
~~~

Replace the sample IP, port, and model ID with the actual server settings. The server must listen on a LAN interface and firewall rules must allow your phone to reach it. Do not expose an unauthenticated inference endpoint to the public internet. If the server requires authentication, configure its key as required by the server.

Local inference avoids a hosted model API charge, but still uses the server machine's hardware, electricity, RAM, and storage. Running a model directly on the Android phone is device- and runtime-dependent and is not covered by this guide.

## 10. Agent workflows

After a model endpoint is configured and reachable:

~~~bash
omni agent ask "Explain the architecture and list unknowns"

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

Additional workflow names are listed in omni --help. Workflows shape the prompt sent to the model. They do not independently edit files, run shell commands, deploy projects, or start autonomous agents.

Attach a text file as context:

~~~bash
omni agent ask "Review this configuration" --file ./config.toml
omni agent run security "Review this source file" --file ./src/auth.py
~~~

## 11. Use a project from Downloads

Grant shared-storage access first (see section 4), then:

~~~bash
cd ~/storage/downloads
ls
~~~

For an existing project folder:

~~~bash
cd ~/storage/downloads/YourProject
ls -la
~~~

You can run OMNI against that folder using its full path:

~~~bash
omni audit --path "$HOME/storage/downloads/YourProject"
~~~

If Android shared storage prevents package installation or file operations, copy the project into Termux home:

~~~bash
cp -r "$HOME/storage/downloads/YourProject" "$HOME/"
cd "$HOME/YourProject"
~~~

## 12. What does not work as a guaranteed Android feature

The optional browser audit uses Playwright and Chromium. Standard desktop Chromium installation is not guaranteed in Termux/Android. On a phone, use the HTTP-only audit:

~~~bash
omni audit --url https://example.com
~~~

The following are desktop-oriented and are **not** part of the supported Termux setup:

~~~bash
python -m pip install -e ".[browser]"
python -m playwright install chromium
omni audit --url https://example.com --visual
~~~

The proposed OMNI Studio, Android APK packaging, and public project hosting are not installed by the CLI setup. Do not interpret a successful CLI installation as support for those features.

## 13. Update OMNI

Open Termux and run:

~~~bash
cd ~/OMNI-Intelligence-X
git status
git pull --ff-only
python -m pip install -e .
omni --version
~~~

If git status shows modified files, inspect them before pulling. If Git reports a conflict or local changes, stop and resolve them deliberately rather than deleting edits.

Update Termux packages separately when needed:

~~~bash
pkg update
pkg upgrade
~~~

## 14. Uninstall OMNI

Remove the installed Python package:

~~~bash
python -m pip uninstall omni-intelligence-x
~~~

Remove the cloned repository only if you no longer need its files:

~~~bash
cd ~
rm -rf "$HOME/OMNI-Intelligence-X"
~~~

The second command permanently deletes that folder. Check the path before running it. This does not uninstall Termux or remove Android shared-storage files.

## 15. Troubleshooting

| Symptom | Action |
|---|---|
| Termux opens to a blank/failed bootstrap screen | Check internet and free internal storage; reopen the app and let bootstrap finish. Update from the same source if needed. |
| pkg update cannot find a Release file | Run termux-change-repo, select a working Main mirror, then run pkg update and pkg upgrade. |
| termux-change-repo not found | Try pkg install termux-tools if package repositories are reachable, then retry. |
| python or git not found | Run pkg update && pkg upgrade, then pkg install git python python-pip. |
| Python is below 3.10 | Update Termux packages; OMNI requires Python 3.10+. |
| No module named pip | Run pkg install python-pip. |
| omni: command not found | Return to the repository and rerun python -m pip install -e .; open a new shell session. |
| Build backend or setuptools error | Update packages and retry the editable install; check the complete pip error before installing extra build tools. |
| Agent connection refused | Confirm the model server is running and reachable at OMNI_BASE_URL; check IP, port, endpoint path, Wi-Fi, and firewall. |
| Missing API key | Set the provider-specific key or OMNI_API_KEY in the current shell session. |
| Unknown model | Use the exact model ID exposed by the configured provider/server. |
| Website audit cannot connect | Check the URL, DNS, TLS, network access, and whether the site blocks automated requests. |
| Playwright/Chromium installation fails | Browser capture is not guaranteed on Termux; run it on a supported desktop/Linux environment. |
| Android stops long-running Termux tasks | Keep Termux in the foreground and review Android battery/background restrictions. Android may still stop background processes. |

## 16. Quick install after Termux is ready

Use this only after the first-launch bootstrap and package update have completed:

~~~bash
pkg update && pkg upgrade
pkg install git python python-pip
cd ~
git clone https://github.com/Mcpecreative28/OMNI-Intelligence-X.git
cd OMNI-Intelligence-X
python -m pip install -e .
omni --version
omni --help
omni route "plan a small software project"
~~~
