"""Interactive OMNI terminal experience and environment diagnostics."""
from __future__ import annotations

import os
import platform
import shutil
import sys
from pathlib import Path


VERSION = "4.3.0"
RESET = "\033[0m"
ACCENT = "\033[38;5;44m"
MUTED = "\033[38;5;245m"
BRIGHT = "\033[1m"


def _color_enabled(stream) -> bool:
    return hasattr(stream, "isatty") and stream.isatty() and "NO_COLOR" not in os.environ


def _paint(value: str, color: str, enabled: bool) -> str:
    return f"{color}{value}{RESET}" if enabled else value


def render_banner(stream=sys.stdout) -> None:
    color = _color_enabled(stream)
    logo = (
        "  ██████╗ ███╗   ███╗███╗   ██╗██╗",
        "  ██╔═══██╗████╗ ████║████╗  ██║██║",
        "  ██║   ██║██╔████╔██║██╔██╗ ██║██║",
        "  ██║   ██║██║╚██╔╝██║██║╚██╗██║██║",
        "  ╚██████╔╝██║ ╚═╝ ██║██║ ╚████║██║",
        "   ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═══╝╚═╝",
    )
    for line in logo:
        print(_paint(line, ACCENT, color), file=stream)
    print(_paint(f"  INTELLIGENCE X  ·  v{VERSION}", BRIGHT, color), file=stream)
    print(_paint("  LOCAL-FIRST AI TOOLKIT  /  ANDROID TERMINAL", MUTED, color), file=stream)
    print(file=stream)


def is_termux() -> bool:
    prefix = os.environ.get("PREFIX", "")
    return "com.termux" in prefix or bool(os.environ.get("TERMUX_VERSION"))


def doctor_report() -> list[tuple[str, bool, str]]:
    python_ok = sys.version_info >= (3, 10)
    provider = os.environ.get("OMNI_PROVIDER", "ollama").lower()
    key_names = {
        "openai-compatible": ("OMNI_API_KEY", "OPENAI_API_KEY"),
        "anthropic": ("ANTHROPIC_API_KEY", "OMNI_API_KEY"),
        "gemini": ("GOOGLE_API_KEY", "GEMINI_API_KEY", "OMNI_API_KEY"),
    }
    has_key = any(os.environ.get(name) for name in key_names.get(provider, ()))
    model = os.environ.get("OMNI_MODEL") or ("qwen2.5:7b" if provider in ("ollama", "local") else "")
    rows = [
        ("Platform", True, f"{platform.system()} {platform.release()} · {platform.machine()}"),
        ("Termux", is_termux(), "Detected" if is_termux() else "Not detected (desktop mode)"),
        ("Python", python_ok, platform.python_version() + (" · supported" if python_ok else " · requires 3.10+")),
        ("Git", shutil.which("git") is not None, shutil.which("git") or "Not found"),
        ("Pip", shutil.which("pip") is not None or shutil.which("pip3") is not None, "Available" if shutil.which("pip") or shutil.which("pip3") else "Not found"),
        ("Project", Path.cwd().joinpath("pyproject.toml").is_file(), str(Path.cwd())),
        ("AI provider", True, provider),
        ("Model", bool(model), model or "Not configured"),
        ("Provider key", provider in ("ollama", "local") or has_key, "Not required for local" if provider in ("ollama", "local") else ("Configured · hidden" if has_key else "Not configured")),
    ]
    return rows


def print_doctor(stream=sys.stdout) -> bool:
    render_banner(stream)
    print("  ENVIRONMENT CHECK", file=stream)
    print("  " + "─" * 48, file=stream)
    rows = doctor_report()
    for label, ok, detail in rows:
        marker = "OK " if ok else "!! "
        print(f"  [{marker}] {label:<13} {detail}", file=stream)
    print(file=stream)
    failures = [label for label, ok, _ in rows if not ok]
    if failures:
        print("  Action needed: " + ", ".join(failures), file=stream)
        return False
    print("  Environment checks passed.", file=stream)
    return True


def _configure_provider() -> None:
    import getpass

    print("\nAI provider · credentials stay in this process only.")
    print("1  Local / Ollama (no API key)")
    print("2  OpenAI-compatible endpoint")
    print("3  Anthropic")
    print("4  Google Gemini")
    choice = input("Provider [1-4]: ").strip()
    os.environ.pop("OMNI_API_KEY", None)
    os.environ.pop("OPENAI_API_KEY", None)
    os.environ.pop("ANTHROPIC_API_KEY", None)
    os.environ.pop("GOOGLE_API_KEY", None)
    os.environ.pop("GEMINI_API_KEY", None)
    if choice == "1":
        os.environ["OMNI_PROVIDER"] = "ollama"
        os.environ["OMNI_BASE_URL"] = input("Endpoint [http://127.0.0.1:11434/v1]: ").strip() or "http://127.0.0.1:11434/v1"
        os.environ["OMNI_MODEL"] = input("Model [qwen2.5:7b]: ").strip() or "qwen2.5:7b"
    elif choice == "2":
        os.environ["OMNI_PROVIDER"] = "openai-compatible"
        os.environ["OMNI_BASE_URL"] = input("Base URL: ").strip()
        os.environ["OMNI_MODEL"] = input("Model ID: ").strip()
        key = getpass.getpass("API key (blank if local endpoint has no auth): ")
        if key:
            os.environ["OMNI_API_KEY"] = key
    elif choice == "3":
        os.environ["OMNI_PROVIDER"] = "anthropic"
        os.environ["OMNI_MODEL"] = input("Anthropic model ID: ").strip()
        os.environ["ANTHROPIC_API_KEY"] = getpass.getpass("Anthropic API key: ")
    elif choice == "4":
        os.environ["OMNI_PROVIDER"] = "gemini"
        os.environ["OMNI_MODEL"] = input("Gemini model ID: ").strip()
        os.environ["GOOGLE_API_KEY"] = getpass.getpass("Google API key: ")
    else:
        print("No provider changed.")
        return
    print("Provider set for this OMNI session. It is not written to disk.")


def _run_command(args: list[str]) -> None:
    import subprocess

    subprocess.run([sys.executable, "-m", "omni_cli", *args], check=False)


def launch() -> None:
    while True:
        render_banner()
        print("  WORKSPACE")
        print("  1  System check")
        print("  2  Route a task")
        print("  3  Audit current folder")
        print("  4  Ask the agent")
        print("  5  Run an agent workflow")
        print("  6  Configure AI for this session")
        print("  7  Setup / repair Termux dependencies")
        print("  0  Exit")
        print()
        choice = input("  omni › ").strip().lower()
        if choice in ("0", "q", "exit"):
            print("  OMNI session closed.")
            return
        if choice == "1":
            print_doctor()
        elif choice == "2":
            task = input("\n  Describe the task: ").strip()
            if task:
                _run_command(["route", task])
        elif choice == "3":
            target = input("\n  Folder or file [current folder]: ").strip() or "."
            _run_command(["audit", "--path", target])
        elif choice == "4":
            prompt = input("\n  What should the agent do? ").strip()
            if prompt:
                _run_command(["agent", "ask", prompt])
        elif choice == "5":
            workflow = input("\n  Workflow (plan/research/build/debug/review/security/design/test/verify): ").strip().lower()
            task = input("  Task: ").strip()
            if workflow and task:
                _run_command(["agent", "run", workflow, task])
        elif choice == "6":
            _configure_provider()
        elif choice == "7":
            _run_command(["setup"])
        else:
            print("\n  Choose one of the listed options.")
        input("\n  Press Enter to return to the workspace...")
