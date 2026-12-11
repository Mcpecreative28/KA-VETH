# Changelog

## 4.6.0 — 2026-12-11

### Added
- Expanded design systems, frontend engineering, SVG safety, accessibility, web performance, application security, website/code audit, and AI-agent security skills.
- Added a dated reference baseline for OWASP Top 10:2025, ASVS 5.0.0, WCAG 2.2, SVG 2 status, Rust stable, and GitHub supply-chain practices.
- Added extended design and application-security quality gates to domain playbooks.

### Changed
- Strengthened evidence, responsive design, component state, SVG handling, threat modeling, and security reporting standards.
- Updated security policy for authorization boundaries, cross-tenant risks, supply chain, AI tool boundaries, and unsafe assets.

### Notes
- Reference versions are dated snapshots; verify upstream sources before each release.
- This adds guidance and evaluation standards; it does not claim penetration testing, WCAG conformance, or automatic vulnerability remediation.

## 4.5.0 — 2026-12-08

- Added Rust-first CLI for help, version, diagnostics, and skills/playbook discovery.
- Added staged Rust migration guide and Rust engineering skill.
- Kept provider adapters and advanced workflows in Python compatibility layer pending parity ports.
- Preserved omni command aliases and OMNI_* environment variables.


## 4.4.0 — 2026-12-08

### Changed
- Replaced the README banner with the supplied 1536 × 576 KAVETH artwork, encoded as high-quality WebP.
- Added a cross-platform Getting Started guide for isolated installation, first tasks, agent setup, optional model providers, browser extras, updates, and verification.
- Tightened canonical agent instructions and portable skill guidance around scoped work, independent verification, capability claims, and bounded delegation.
- Synchronized release metadata across the Python package and README badge.

### Preserved
- Existing 30 divisions, 30 playbooks, 1,000 specialist identifiers, CLI behavior, and the legacy `omni` compatibility command.

# Changelog

## 4.3.1 — 2026-12-07

### Rebrand
- Introduced KAVETH as the project identity, with a new wordmark, terminal banner, icon, social preview, and architecture artwork.
- Renamed the Python distribution and primary executable to `kaveth`.
- Kept `omni` as a compatibility command and retained `OMNI_*` environment variable names so existing configurations are not silently broken.
- Updated the README, Android/Termux guide, DevTools guide, and agent entry points.


## 4.3.0 — 2026-12-07

### Added
- Branded interactive KAVETH terminal, launched with `omni` or `omni termux`.
- `omni doctor` environment diagnostics and `omni setup` for Termux dependency installation/repair.
- Dedicated Termux installer for system dependencies, Python validation, package installation, and post-install verification.
- Session-only provider configuration from the interactive terminal; API keys are hidden and not persisted.
- Tests for terminal identity and credential-safe diagnostics.

### Changed
- Replaced the multi-stage Termux walkthrough with a single guided setup sequence and a dedicated Android edition.
- Updated README onboarding and CLI entry points.

### Boundaries
- The terminal is a text-based workspace, not a graphical IDE or autonomous code execution environment.
- Android browser automation, on-device Ollama, APK packaging, and Studio remain unsupported or unimplemented by this CLI.


## 4.2.0 — 2026-12-07

### Added
- Expanded Android Termux guide for a completely fresh F-Droid install, first-run bootstrap, terminal controls, package mirrors, storage permission, terminal appearance, Python/Git setup, CLI usage, provider configuration, updates, and troubleshooting.
- Repaired the repository validator syntax and frontmatter newline check after the Actions audit exposed a Python syntax error.
- README quick-start entry point and DevTools documentation for Termux support.
- Provider runtime adapters for Ollama, Anthropic Messages, Google Gemini generateContent, and generic OpenAI-compatible Chat Completions gateways.
- Environment-based provider selection and credential handling; remote credentials are not persisted by OMNI.
- Unit tests for provider routing and missing-key behavior.


## 4.1.0 — 2026-12-07

### Changed
- Agent inference defaults to local Ollama at `127.0.0.1:11434`; no API key is required for local inference.
- Remote OpenAI-compatible providers remain optional and require a key when configured.
- Default local model: `qwen2.5:7b`, downloaded separately by the user.


## 4.0.0 — 2026-12-07

### Added
- CLI commands for routing, local code audit, website audit, optional Chromium capture, and model-backed agent review.
- Static source checks for selected secret-like literals and risky code patterns.
- HTML, navigation, accessibility-signal, and security-header inspection for websites.
- Optional Playwright screenshot capture and multimodal review through an OpenAI-compatible provider.
- Editorial engineering banner and system architecture diagram.

### Boundaries
- Static checks are heuristics, not full SAST, CVE analysis, penetration testing, or certification.
- Visual review requires optional browser support and a vision-capable configured model.
- The agent is a model API client, not an autonomous runtime or external service installation.


## 3.2.0 — 2026-12-07

### Added
- Native Hermes Agent plugin adapter registering `/omni` and a bounded `omni_command` tool; it returns plans and does not execute shell/network/write actions.
- Cross-agent entry points for AGENTS.md, Claude Code, Gemini/Antigravity, and Cursor project rules.
- Portable Agent Skills and Claude Code native skill adapters for agent interoperability, command routing, orchestration, Cognee memory, Superpowers interoperability, authorized reverse engineering, prompt crawling, and anti-slop/Ponytail practices.
- Host compatibility matrix with explicit format-compatible vs runtime-tested distinctions.
- Host-neutral command intent catalogue with permission envelopes and execution status states.
- Router vocabulary and regression tests for agent platforms, reverse engineering, and prompt-crawling workflows.

### Security and compatibility
- Reverse engineering and prompt crawling are explicitly limited to owned, public, or authorized targets.
- External systems (Superpowers, Cognee, Anti-Slop Engineering/Ponytail) remain separately installed; no hidden prompt extraction or security bypass is supported.
- Platform adapters are not certified runtime integrations until tested against exact host versions.


## 3.1.0 — 2026-12-07

### Fixed
- Replaced substring-based route matching with complete token and phrase matching to reduce accidental domain hits.
- Added matched-term explanations to router output.

### Added
- Regression tests for substring false positives, ambiguous routes, explicit overrides, fallback behavior, and JSON output.
- Routing diagnostics example and matching-semantics documentation.
- Expanded cache-aware context guidance: stable prefixes, volatile suffixes, tool-definition stability, and telemetry-based verification.

### Limitations
- Router remains a deterministic keyword heuristic, not semantic classification or calibrated confidence.
- No universal accuracy or token-savings percentage is claimed; validate on the target model, task distribution, and runtime.


## 3.0.0 — 2026-12-07

### Added
- Transparent heuristic domain router and adaptive routing protocol.
- Persistent knowledge protocol and project-state template with evidence labels and privacy boundaries.
- Self-evaluation protocol with explicit release decisions and independent-oracle guidance.
- Context budget policy, router test cases, and evaluation report example.

### Changed
- Master orchestrator now defines routing, knowledge continuity, and evaluation as explicit operating layers.
- README navigation and release metadata updated to 3.0.0.

### Limitations
- Routing is keyword-based and advisory, not semantic AI or calibrated confidence.
- No benchmark has established a universal 99% accuracy rate; tests must be run on representative tasks and runtimes.
- Token reductions require provider telemetry and quality comparison; static instructions alone do not guarantee savings.


## 2.0.0 — 2026-12-07

### Added
- 30 domain operating playbooks with domain-specific workflows, failure patterns, deliverable contracts, and quality gates.
- Repository banner, social preview composition, and OMNI X visual mark in SVG format.
- Architecture, evidence reliability, and tool/autonomy boundary documents.
- Contribution guidance and a consolidated repository landing page.

### Changed
- Master routing now prioritizes a domain playbook plus a minimal set of specialist specifications.
- Repository navigation is organized around the layered architecture.

### Preserved
- Existing 1,000 specialist identifiers and 30 division packs.
- Existing evaluation framework and test-case definitions.

### Limitations
- The new playbooks are an operating layer, not evidence that all 1,000 specialists have been individually executed or passed evaluation.
- No model weights, training, external integrations, or runtime capabilities are added.
