<div align="center">

<img src="assets/omni-banner.svg" alt="OMNI Intelligence X" width="100%"/>

[![Version](https://img.shields.io/badge/version-4.2.0-315b73?style=for-the-badge)](CHANGELOG.md) [![Specialist Skills](https://img.shields.io/badge/specialist%20skills-1%2C000-06b6d4?style=for-the-badge)](SKILLS-INDEX.md) [![Divisions](https://img.shields.io/badge/divisions-30-8b5cf6?style=for-the-badge)](PLAYBOOKS/) [![Instruction Only](https://img.shields.io/badge/design-instruction--only-0f172a?style=for-the-badge)](MASTER/SKILL.md)

**A modular AI operating library with a practical developer CLI, evidence-led audits, and interoperable agent workflows.**

[Quick Start](#quick-start) · [Studio Architecture](docs/STUDIO-ARCHITECTURE.md) · [CLI & DevTools](integrations/DEVTOOLS.md) · [Agent Integrations](integrations/PLATFORM-MATRIX.md) · [Command Router](integrations/COMMAND-ROUTER.md) · [Adaptive Routing](docs/ADAPTIVE-ROUTING.md) · [Knowledge](docs/PERSISTENT-KNOWLEDGE.md) · [Evaluation](docs/SELF-EVALUATION.md) · [Token Efficiency](docs/CONTEXT-BUDGET.md) · [Examples](examples/)

</div>

---

## What is OMNI?

OMNI Intelligence X organizes specialist instructions into a master routing layer, 30 domain operating playbooks, and a catalogue of 1,000 specialist specifications. It helps an AI system select an appropriate method, respect boundaries, and verify its work.

> Skills are instructions, not model upgrades. They do not add training, parameters, tools, permissions, private data, or guaranteed accuracy.

## System at a glance

| Layer | Contents | Purpose |
|---|---|---|
| Master | 1 orchestrator | Intent analysis, routing, precedence, safety, verification |
| Domain playbooks | 30 playbooks | Concrete workflows and quality gates |
| Specialist library | 1,000 specifications | Narrow activation triggers and task methods |
| Evaluation | Test protocol and rubric | Quality assessment and regression tracking |
| Governance | Standards and contribution rules | Consistency, safety, maintainability |

## Quick start

1. Read [MASTER/SKILL.md](MASTER/SKILL.md).
2. Identify the primary domain in [SKILLS-INDEX.md](SKILLS-INDEX.md).
3. Load the matching [domain playbook](PLAYBOOKS/README.md).
4. Select only the narrow specialist sections needed.
5. Apply the relevant quality gate and report evidence, uncertainty, and limitations.

**Do not load all 1,000 specialists for every request.** Use the smallest sufficient set.

## Domain coverage

<details>
<summary><strong>30 operating domains</strong></summary>

| # | Domain | Playbook |
|---:|---|---|
| 01 | General Intelligence | [Open](PLAYBOOKS/01-general-intelligence.md) |
| 02 | Advanced Reasoning | [Open](PLAYBOOKS/02-advanced-reasoning.md) |
| 03 | Critical Thinking | [Open](PLAYBOOKS/03-critical-thinking.md) |
| 04 | Human Psychology | [Open](PLAYBOOKS/04-human-psychology.md) |
| 05 | Mathematics | [Open](PLAYBOOKS/05-mathematics.md) |
| 06 | Physics & Astronomy | [Open](PLAYBOOKS/06-physics-astronomy.md) |
| 07 | Chemistry | [Open](PLAYBOOKS/07-chemistry.md) |
| 08 | Biology & Life Science | [Open](PLAYBOOKS/08-biology-life-science.md) |
| 09 | Medicine & Health Education | [Open](PLAYBOOKS/09-medicine-health-education.md) |
| 10 | Computer Science | [Open](PLAYBOOKS/10-computer-science.md) |
| 11 | Software Engineering | [Open](PLAYBOOKS/11-software-engineering.md) |
| 12 | Systems Engineering | [Open](PLAYBOOKS/12-systems-engineering.md) |
| 13 | Cybersecurity | [Open](PLAYBOOKS/13-cybersecurity.md) |
| 14 | AI & Machine Learning | [Open](PLAYBOOKS/14-ai-machine-learning.md) |
| 15 | Agent Intelligence | [Open](PLAYBOOKS/15-agent-intelligence.md) |
| 16 | Data Intelligence | [Open](PLAYBOOKS/16-data-intelligence.md) |
| 17 | UI/UX & Design | [Open](PLAYBOOKS/17-uiux-design.md) |
| 18 | Creative Intelligence | [Open](PLAYBOOKS/18-creative-intelligence.md) |
| 19 | Image & Visual Arts | [Open](PLAYBOOKS/19-image-visual-arts.md) |
| 20 | Video & Animation | [Open](PLAYBOOKS/20-video-animation.md) |
| 21 | Audio & Music | [Open](PLAYBOOKS/21-audio-music.md) |
| 22 | Language Intelligence | [Open](PLAYBOOKS/22-language-intelligence.md) |
| 23 | Writing & Literature | [Open](PLAYBOOKS/23-writing-literature.md) |
| 24 | Education & Teaching | [Open](PLAYBOOKS/24-education-teaching.md) |
| 25 | Research & Discovery | [Open](PLAYBOOKS/25-research-discovery.md) |
| 26 | Business & Economics | [Open](PLAYBOOKS/26-business-economics.md) |
| 27 | Law & Governance Education | [Open](PLAYBOOKS/27-law-governance-education.md) |
| 28 | Engineering & Manufacturing | [Open](PLAYBOOKS/28-engineering-manufacturing.md) |
| 29 | Social Science & Humanities | [Open](PLAYBOOKS/29-social-science-humanities.md) |
| 30 | Meta Intelligence | [Open](PLAYBOOKS/30-meta-intelligence.md) |

</details>

## Visual architecture

![OMNI architecture](assets/omni-architecture.svg)

[Detailed diagrams](docs/ARCHITECTURE-DIAGRAM.md) · [Practical examples](examples/README.md)

## v4.2 Multi-provider runtime + v4.1 Keyless local AI

OMNI now defaults to local Ollama inference and includes provider adapters for Anthropic, Google Gemini, and OpenAI-compatible gateways. Remote provider keys are optional; the default local mode does not need one. OMNI also includes a Python CLI for task routing, local code-risk inspection, website structure/security-header checks, optional Playwright screenshot capture, and model-backed agent review through an OpenAI-compatible endpoint. See [CLI & DevTools](integrations/DEVTOOLS.md).

```bash
python -m pip install -e .
ollama pull qwen2.5:7b
omni --help
omni route "review the authentication architecture"
omni audit --path .
omni audit --url https://example.com --visual --ai
omni agent ask "Review this API design for failure modes"
```

Static checks are heuristics, not a complete SAST, penetration test, or certification.

## OMNI Studio direction\n\nThe next application layer is specified in [Studio Architecture](docs/STUDIO-ARCHITECTURE.md): local-first project workspace, specialist agents, live web preview, Android build workflows, and optional local/LAN/ephemeral sharing. These are product targets, not claims that the Studio UI or APK builder is already implemented.\n\n## v3.2 agent interoperability

- Shared `AGENTS.md`, Antigravity/Gemini, Claude Code, and Cursor project adapters.
- Portable skills for routing, orchestration, Cognee memory, Superpowers interoperability, authorized reverse engineering, and prompt crawling.
- Agent/platform compatibility matrix and a host-neutral command intent catalogue.
- Router vocabulary extended for agent platforms, MCP, reverse engineering, and prompt corpus workflows.

See [Platform Matrix](integrations/PLATFORM-MATRIX.md), [Command Router](integrations/COMMAND-ROUTER.md), [Hermes plugin](integrations/hermes/README.md), [Cognee memory](integrations/cognee/README.md), and [portable skills](.agents/skills/). These adapters are format-level integrations; runtime behavior must be verified on each host/version.

## v3.1 reliability update

- Router now matches complete words and phrases instead of unsafe substrings.
- Route output includes matched terms for explainability.
- Expanded regression tests cover false positives, ambiguous candidates, explicit overrides, and fallback behavior.

## v3 operating systems

- [Adaptive routing](docs/ADAPTIVE-ROUTING.md) with a transparent heuristic CLI.
- [Persistent knowledge protocol](docs/PERSISTENT-KNOWLEDGE.md) and a reusable [project-state template](templates/PROJECT-STATE.template.md).
- [Self-evaluation engine](docs/SELF-EVALUATION.md) with explicit BLOCK / REWORK / PASS / NOT VERIFIED decisions.
- [Context budget policy](docs/CONTEXT-BUDGET.md) for selective retrieval and measured token optimization.
- [Router tests](EVALUATION/ROUTER-TESTS.md) and [evaluation report example](examples/evaluation-report.md).

## Token efficiency

OMNI uses progressive disclosure: load the master, one relevant playbook, and only the specialists and evidence needed. Stable prompt prefixes, compact task state, and selective tool output can reduce repeated context. Actual savings depend on the model and runtime; see [Token Efficiency](docs/TOKEN-EFFICIENCY.md) and the [token benchmark](EVALUATION/TOKEN-BENCHMARK.md).

## Repository map

- MASTER/ — master routing and governance instructions
- DIVISIONS/ — 1,000 specialist specifications in 30 packs
- PLAYBOOKS/ — 30 domain-specific operating workflows
- EVALUATION/ — rubrics, test cases, regression and token benchmarks
- examples/ — canonical examples for common task families
- docs/ — architecture and operating model
- integrations/ — host compatibility and command routing
- .agents/skills/ — portable agent skills
- .claude/skills/ — Claude Code native skill adapters
- omni_cli.py / pyproject.toml — CLI and package entry point
- integrations/ — host compatibility, command routing, and DevTools
- assets/ — editorial engineering banner and architecture map

## Visual identity

- [Main repository banner](assets/omni-banner.svg)
- [OMNI X mark](assets/omni-mark.svg)
- [Social preview composition](assets/omni-social-preview.svg)

## Design principles

- **Selective activation:** load only the methods relevant to the task.
- **Evidence before confidence:** distinguish observations, sources, inference, and unknowns.
- **Domain specificity:** use a domain playbook before generic reasoning patterns.
- **Bounded autonomy:** tools and consequential actions require real authorization.
- **Verifiable output:** define acceptance criteria before execution.
- **Capability honesty:** never claim access, execution, testing, or certainty without evidence.
- **Safety by precedence:** specialist instructions never override higher-priority rules.

## Evaluation status

The repository contains an evaluation framework and an initial cross-domain test set. These are test definitions, not proof that all 1,000 specialists have passed. See [Evaluation](EVALUATION/README.md).

## Versioning

See [CHANGELOG.md](CHANGELOG.md). Version 4.0 adds a CLI, website/code audit primitives, optional browser capture, and provider-configurable agent review. Version 3.2 adds cross-agent adapters and authorized reverse-engineering/prompt-crawling skills. Version 3.0 added adaptive candidate routing, persistent project-state conventions, a self-evaluation protocol, context budgeting, and routing tests. The router is heuristic and the benchmark definitions are not evidence of universal accuracy.

---

<div align="center">

**Think clearly. Work within boundaries. Verify what matters.**

<sub>OMNI Intelligence X · Open instruction library</sub>

</div>
