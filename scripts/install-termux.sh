#!/data/data/com.termux/files/usr/bin/bash
set -eu

if ! command -v pkg >/dev/null 2>&1 || [ -z "${PREFIX:-}" ]; then
  printf '\nThis installer is for Termux. Open it inside the Termux app.\n' >&2
  exit 1
fi

if [ ! -f "$PWD/pyproject.toml" ]; then
  printf '\nRun this installer from the KAVETH repository folder.\n' >&2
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
printf '  KAVETH INTELLIGENCE X · TERMUX INSTALLER\n\n'

echo "[1/4] Updating Termux package indexes..."
pkg update

echo "[2/4] Installing required system packages..."
pkg upgrade -y
pkg install -y git rust python python-pip nano curl termux-tools

echo "[3/5] Checking Rust and Python toolchains..."
rustc --version
cargo --version

python - <<'PY'
import sys
if sys.version_info < (3, 10):
    raise SystemExit("KAVETH requires Python 3.10 or newer. Update Termux and try again.")
print("Python", sys.version.split()[0], "OK")
PY

echo "[4/5] Building and installing the Rust CLI..."
cargo build --release
install -Dm755 target/release/kaveth "$PREFIX/bin/kaveth"

echo "[5/5] Installing Python compatibility workflows..."
python -m pip install -e .

echo "Verifying installation..."
if command -v kaveth >/dev/null 2>&1; then
  kaveth --version
elif command -v omni >/dev/null 2>&1; then
  omni --version
else
  python -m omni_cli --version
fi

printf '\nInstallation complete. Start the KAVETH terminal with:\n\n'
printf '  kaveth\n\n'
printf 'For diagnostics, run: kaveth doctor\n'
