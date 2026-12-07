#!/data/data/com.termux/files/usr/bin/bash
set -eu

REPO_URL="https://github.com/Mcpecreative28/OMNI-Intelligence-X.git"
REPO_DIR="${OMNI_HOME:-$HOME/OMNI-Intelligence-X}"

if ! command -v pkg >/dev/null 2>&1 || [ -z "${PREFIX:-}" ]; then
  printf '\nThis installer is for Termux. Open it inside the Termux app.\n' >&2
  exit 1
fi

if [ ! -f "$PWD/pyproject.toml" ]; then
  printf '\nRun this installer from the OMNI repository folder.\n' >&2
  printf 'Expected: %s/pyproject.toml\n' "$PWD" >&2
  exit 1
fi

printf '\n'
printf '  ██████╗ ███╗   ███╗███╗   ██╗██╗\n'
printf '  ██╔═══██╗████╗ ████║████╗  ██║██║\n'
printf '  ██║   ██║██╔████╔██║██╔██╗ ██║██║\n'
printf '  ██║   ██║██║╚██╔╝██║██║╚██╗██║██║\n'
printf '  ╚██████╔╝██║ ╚═╝ ██║██║ ╚████║██║\n'
printf '   ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═══╝╚═╝\n'
printf '  OMNI INTELLIGENCE X · TERMUX INSTALLER\n\n'

echo "[1/4] Updating Termux package indexes..."
pkg update

echo "[2/4] Installing required system packages..."
pkg upgrade -y
pkg install -y git python python-pip nano curl termux-tools

echo "[3/4] Checking Python and installing OMNI..."
python - <<'PY'
import sys
if sys.version_info < (3, 10):
    raise SystemExit("OMNI requires Python 3.10 or newer. Update Termux and try again.")
print("Python", sys.version.split()[0], "OK")
PY

python -m pip install -e .

echo "[4/4] Verifying installation..."
if command -v omni >/dev/null 2>&1; then
  omni --version
else
  python -m omni_cli --version
fi

printf '\nInstallation complete. Start the OMNI terminal with:\n\n'
printf '  omni\n\n'
printf 'For diagnostics, run: omni doctor\n'
