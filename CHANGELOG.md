# Changelog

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
