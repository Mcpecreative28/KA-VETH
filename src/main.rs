use std::env;
use std::fs;
use std::path::{Path, PathBuf};
use std::process::{Command, ExitCode};

const VERSION: &str = env!("CARGO_PKG_VERSION");

fn usage() {
    println!(r#"KAVETH {VERSION} — Rust-first developer CLI

USAGE:
  kaveth <command> [arguments]

CORE COMMANDS:
  doctor                 Check the local KAVETH environment
  route <task>           Suggest a domain playbook
  skills [list]          List available specialist divisions
  playbooks [list]       List domain playbooks
  --version              Print version
  --help                 Show this help

COMPATIBILITY COMMANDS:
  audit ...               Run the existing source / website audit
  agent ...               Use the existing provider-backed agent workflow
  termux | start          Open the legacy interactive workspace
  setup                   Run the legacy Termux setup

The Rust CLI currently owns command dispatch and local discovery.
Provider adapters and advanced workflows remain in the Python compatibility
layer until their Rust replacements pass equivalent tests.

DOCS: https://github.com/Mcpecreative28/KA-VETH
"#);
}

fn project_root() -> Option<PathBuf> {
    if let Ok(value) = env::var("KAVETH_HOME") {
        let path = PathBuf::from(value);
        if path.join("MASTER/SKILL.md").is_file() {
            return Some(path);
        }
    }
    let cwd = env::current_dir().ok()?;
    for candidate in cwd.ancestors() {
        if candidate.join("MASTER/SKILL.md").is_file() {
            return Some(candidate.to_path_buf());
        }
    }
    None
}

fn list_markdown(dir: &Path, heading: &str) -> Result<(), String> {
    let entries = fs::read_dir(dir).map_err(|e| format!("Cannot read {}: {e}", dir.display()))?;
    let mut names = entries
        .filter_map(Result::ok)
        .map(|entry| entry.path())
        .filter(|path| path.is_file() && path.extension().is_some_and(|ext| ext == "md"))
        .filter_map(|path| path.file_name().map(|name| name.to_string_lossy().into_owned()))
        .collect::<Vec<_>>();
    names.sort();
    println!("{heading} ({}):", names.len());
    for name in names {
        println!("  {name}");
    }
    Ok(())
}

fn run_python(root: &Path, args: &[String]) -> Result<ExitCode, String> {
    let script = root.join("omni_cli.py");
    if !script.is_file() {
        return Err(format!("Python compatibility layer not found at {}", script.display()));
    }
    let python = if cfg!(windows) { "python" } else { "python3" };
    let status = Command::new(python).arg(&script).args(args).status()
        .or_else(|_| Command::new("python").arg(&script).args(args).status())
        .map_err(|e| format!("Could not start Python compatibility layer: {e}"))?;
    Ok(if status.success() { ExitCode::SUCCESS } else { ExitCode::from(status.code().unwrap_or(1) as u8) })
}

fn doctor(root: Option<&Path>) {
    println!("KAVETH {VERSION} · Rust CLI");
    println!("  Rust command layer: ready");
    match root {
        Some(path) => {
            println!("  Project checkout: {}", path.display());
            println!("  Instruction library: {}", if path.join("MASTER/SKILL.md").is_file() { "found" } else { "missing" });
            println!("  Python compatibility layer: {}", if path.join("omni_cli.py").is_file() { "available" } else { "not found" });
        }
        None => {
            println!("  Project checkout: not found (set KAVETH_HOME or run inside the repository)");
            println!("  Advanced legacy commands need the repository checkout and Python.");
        }
    }
    let python = Command::new("python3").arg("--version").output()
        .or_else(|_| Command::new("python").arg("--version").output());
    match python {
        Ok(output) if output.status.success() => {
            let text = String::from_utf8_lossy(&output.stdout);
            let text = if text.trim().is_empty() { String::from_utf8_lossy(&output.stderr) } else { text };
            println!("  Python bridge: {}", text.trim());
        }
        _ => println!("  Python bridge: unavailable (Rust core commands still work)"),
    }
}

fn main_result(args: &[String]) -> Result<ExitCode, String> {
    if args.is_empty() || args[0] == "--help" || args[0] == "-h" || args[0] == "help" {
        usage();
        return Ok(ExitCode::SUCCESS);
    }
    if args[0] == "--version" || args[0] == "-V" || args[0] == "version" {
        println!("kaveth {VERSION}");
        return Ok(ExitCode::SUCCESS);
    }
    let root = project_root();
    match args[0].as_str() {
        "doctor" => {
            doctor(root.as_deref());
            Ok(ExitCode::SUCCESS)
        }
        "skills" => {
            let root = root.ok_or_else(|| "Run inside the KAVETH checkout or set KAVETH_HOME.".to_string())?;
            list_markdown(&root.join("DIVISIONS"), "KAVETH specialist divisions")?;
            Ok(ExitCode::SUCCESS)
        }
        "playbooks" => {
            let root = root.ok_or_else(|| "Run inside the KAVETH checkout or set KAVETH_HOME.".to_string())?;
            list_markdown(&root.join("PLAYBOOKS"), "KAVETH playbooks")?;
            Ok(ExitCode::SUCCESS)
        }
        "route" => {
            let root = root.ok_or_else(|| "Run kaveth route inside the repository or set KAVETH_HOME.".to_string())?;
            let script = root.join("scripts/route_task.py");
            if !script.is_file() { return Err("Routing compatibility script is missing.".to_string()); }
            let python_args = std::iter::once(script.to_string_lossy().to_string())
                .chain(args[1..].iter().cloned()).collect::<Vec<_>>();
            let python = if cfg!(windows) { "python" } else { "python3" };
            let status = Command::new(python).args(&python_args).status()
                .or_else(|_| Command::new("python").args(&python_args).status())
                .map_err(|e| format!("Could not start route compatibility script: {e}"))?;
            Ok(if status.success() { ExitCode::SUCCESS } else { ExitCode::from(status.code().unwrap_or(1) as u8) })
        }
        "audit" | "agent" | "termux" | "start" | "setup" => {
            let root = root.ok_or_else(|| "This command needs the checkout and Python bridge. Set KAVETH_HOME or run inside the repository.".to_string())?;
            run_python(&root, args)
        }
        unknown => Err(format!("Unknown command: {unknown}\nRun kaveth --help to see available commands.")),
    }
}

fn main() -> ExitCode {
    let args = env::args().skip(1).collect::<Vec<_>>();
    match main_result(&args) {
        Ok(code) => code,
        Err(error) => {
            eprintln!("kaveth: {error}");
            ExitCode::from(2)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn version_is_semver_like() {
        let parts = VERSION.split('.').collect::<Vec<_>>();
        assert_eq!(parts.len(), 3);
        assert!(parts.iter().all(|part| part.parse::<u64>().is_ok()));
    }

    #[test]
    fn empty_args_show_help() {
        assert_eq!(main_result(&[]).unwrap(), ExitCode::SUCCESS);
    }

    #[test]
    fn unknown_command_is_rejected() {
        let args = vec!["definitely-not-a-command".to_string()];
        assert!(main_result(&args).unwrap_err().contains("Unknown command"));
    }
}
