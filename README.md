<div align="center">

<img src="assets/kaveth-banner.webp" alt="KAVETH" width="100%"/>

[![CI](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/validate.yml) [![CodeQL](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/codeql.yml) [![Version](https://img.shields.io/badge/version-4.7.0-315b73?style=for-the-badge)](CHANGELOG.md) [![Specialist Specifications](https://img.shields.io/badge/specialist%20specifications-1%2C000-06b6d4?style=for-the-badge)](SKILLS-INDEX.md) [![Divisions](https://img.shields.io/badge/divisions-30-8b5cf6?style=for-the-badge)](PLAYBOOKS/) [![License: MIT](https://img.shields.io/badge/license-MIT-6b806f?style=for-the-badge)](LICENSE)

**An open-source AI skill and engineering knowledge library.**

[Get Started](docs/GETTING-STARTED.md) · [Skills & Playbooks](SKILLS-INDEX.md) · [Design & Security Standards](docs/REFERENCE-BASELINE.md) · [Documentation](#documentation) · [Contributing](#contributing)

</div>

---

## What is KAVETH?

KAVETH is a modular collection of AI instructions, domain playbooks, specialist specifications, evaluation protocols, and engineering standards. It is currently focused on the quality of its knowledge layer—not on shipping a command-line application or autonomous terminal agent.

It helps an AI assistant select a suitable method, work within explicit boundaries, and verify claims against available evidence.

> KAVETH is not a foundation model. Skills are instructions: they do not add model parameters, tools, permissions, private data, or guaranteed accuracy.

## Current project scope

| Included | Status |
|---|---|
| Master operating standard and cross-model adoption protocol | Maintained |
| 30 domain playbooks | Maintained |
| 1,000 specialist specifications | Maintained |
| Design, frontend, SVG, accessibility and performance skills | Maintained |
| Application security, code audit and AI-agent security skills | Maintained |
| Reverse-engineering and prompt-crawling methods | Knowledge workflows only; authorization required |
| Evaluation rubrics, regression cases and evidence templates | Maintained |
| Rust/Python CLI, terminal runtime and installers | Removed from this phase |
| Claude/Cursor/Gemini/portable agent adapters | Removed from this phase |
| Autonomous terminal agent and command execution | Not implemented; future project phase |

The 1,000 entries are specialist specifications—not 1,000 independently trained models or individually certified agents. Skills can guide a compatible AI when supplied through its supported context mechanism, but cannot force compliance or guarantee identical results across providers.

## Get started

No installation, API key, terminal, Rust, Python, account, or hosted inference service is required to read the library.

1. Open [MASTER/SKILL.md](MASTER/SKILL.md) to understand the operating principles.
2. Browse [SKILLS-INDEX.md](SKILLS-INDEX.md) and choose one primary domain.
3. Read the matching workflow in [PLAYBOOKS/](PLAYBOOKS/).
4. Open only the relevant specialist sections from [DIVISIONS/](DIVISIONS/).
5. Give those selected files to the AI assistant or coding environment you already use, following that environment's own documented import/paste workflow.
6. State the task, scope, constraints, expected output, and how the result should be verified.

Do not load all 1,000 specifications for every task. Progressive disclosure keeps context focused and reduces conflicting instructions.

### Example workflow

For a website security review:
1. Read [Application Security](skills/kaveth-application-security/SKILL.md).
2. Select the cybersecurity playbook in [PLAYBOOKS/13-cybersecurity.md](PLAYBOOKS/13-cybersecurity.md).
3. Add relevant specialist sections from [DIVISIONS/13-cybersecurity.md](DIVISIONS/13-cybersecurity.md).
4. Define authorized assets and test boundaries.
5. Ask the assistant for findings with reproducible evidence, severity rationale, remediation, and regression tests.

For a design review, start with [Design Systems](skills/kaveth-design-systems/SKILL.md), [Accessibility Engineering](skills/kaveth-accessibility-engineering/SKILL.md), and [PLAYBOOKS/17-uiux-design.md](PLAYBOOKS/17-uiux-design.md).

## Cross-model portability

See [Cross-Model Adoption](docs/CROSS-MODEL-ADOPTION.md) for host-neutral setup patterns and a baseline-versus-skill evaluation protocol. KAVETH does not claim automatic native integration with every AI product.

## Knowledge workflows

- **Design and frontend:** information architecture, design tokens, component states, responsive behavior, accessibility, SVG safety, performance.
- **Security and audit:** threat modeling, secure code review, OWASP mapping, dependency and supply-chain review, evidence-led findings.
- **Reverse engineering:** authorized analysis of software and protocols, documented assumptions, reproducible observations, and defensive research.
- **Prompt corpus research:** organize and compare prompts that you own or are authorized to inspect. Do not attempt to extract private system prompts, secrets, or protected data.
- **Agent engineering:** threat models, tool boundaries, approval gates, evaluation and reliability guidance. These are knowledge specifications, not an executable agent.

## Roadmap boundary

KAVETH is deliberately separating the instruction/knowledge layer from a future execution product. A future terminal agent may inspect a project, propose a plan, read and edit files, run tests, and execute commands—but it must use explicit workspace scope, permission tiers, command previews, approval for consequential actions, logs, cancellation, and rollback where possible.

No such terminal-control capability is included in this repository phase. Reverse engineering and prompt crawling do not mean bypassing access controls or extracting private prompts.

## Documentation

- [Getting Started](docs/GETTING-STARTED.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Skill Index](SKILLS-INDEX.md)
- [Master Skill](MASTER/SKILL.md)
- [Quality Standard](QUALITY-STANDARD.md)
- [Engineering Reference Baseline](docs/REFERENCE-BASELINE.md)
- [Reliability and Evidence](docs/RELIABILITY-AND-EVIDENCE.md)
- [Tool and Autonomy Boundaries](docs/TOOL-AND-AUTONOMY-BOUNDARIES.md)
- [Adaptive Routing](docs/ADAPTIVE-ROUTING.md)
- [Persistent Knowledge](docs/PERSISTENT-KNOWLEDGE.md)
- [Self-Evaluation](docs/SELF-EVALUATION.md)
- [Context Budget](docs/CONTEXT-BUDGET.md)
- [Evaluation](EVALUATION/README.md)
- [Security Policy](SECURITY.md)

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). New skills must add a distinct method or deliverable, include failure modes and a verifiable output contract, respect safety boundaries, and pass repository validation. Avoid duplicate skills and unsupported claims.

## License

KAVETH is released under the [MIT License](LICENSE).
