# Changelog

## 4.8.0 — 2026-12-11

### Improved
- Rebuilt the master skill as a host-neutral operating standard.
- Added a cross-model adoption protocol for ChatGPT, Claude, Gemini, coding assistants, and other hosts without claiming automatic integration or guaranteed compliance.
- Expanded design systems, frontend engineering, application security, and website/code audit procedures.
- Strengthened skill quality gates around portability, evidence, reproducibility, negative paths, and evaluation.
- Added baseline-versus-skill testing guidance to measure real effects per model and configuration.

### Clarified
- Skills guide task procedures; they do not modify model weights, grant tools or permissions, bypass provider policies, or guarantee that every AI follows them.
- Host-specific adapters and executable runtimes remain outside the current knowledge-library phase.

# Changelog

## 4.7.0 — 2026-12-11

### Changed
- Refocused KAVETH as a host-neutral AI skill and engineering knowledge library.
- Rewrote README, getting-started guide, architecture, master skill and index to remove executable-runtime assumptions.
- Clarified future terminal-agent safety and permission requirements.

### Removed
- Rust and Python CLI/runtime, provider adapters, packaging metadata and terminal UI.
- Termux installer, Termux-specific guide and runtime tests.
- Claude, Cursor, Gemini and portable agent instruction adapters.
- Agent runtime/plugin integrations and platform-specific integration guides.

### Preserved
- All 30 domain divisions, 30 playbooks, 1,000 specialist specifications, evaluation materials, engineering skills, reverse-engineering and prompt-research knowledge workflows.

### Important
- The repository no longer provides executable terminal automation or agent inference. A future agent product must be designed and released as a separate, explicitly permissioned layer.
