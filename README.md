# KAVETH

**BUILD WITH INTENT.**

An open-source, host-neutral library of AI skills, domain playbooks, and engineering methods. KAVETH is designed to improve the *process* behind AI-assisted work: understand the task, choose a suitable method, build with context, test the result, and state what remains unknown.

[![Validation](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/validate.yml) [![CodeQL](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/Mcpecreative28/KA-VETH/actions/workflows/codeql.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-6b806f?style=flat-square)](LICENSE) [![Latest release](https://img.shields.io/github/v/release/Mcpecreative28/KA-VETH?display_name=tag&sort=semver)](https://github.com/Mcpecreative28/KA-VETH/releases) [![Last commit](https://img.shields.io/github/last-commit/Mcpecreative28/KA-VETH/main)](https://github.com/Mcpecreative28/KA-VETH/commits/main)

## What KAVETH is

KAVETH is a modular knowledge library: a master operating standard, domain playbooks, specialist specifications, practical engineering skills, evaluation cases, and quality criteria. It is not a foundation model, hosted inference service, agent runtime, or automatic integration.

Skills are instructions—not model-weight updates. They cannot force every AI to follow them, override higher-priority platform rules, create unavailable tools, or guarantee identical output across providers. Real influence must be measured with controlled baseline-versus-skill tests.

## Start here

1. Read [MASTER/SKILL.md](MASTER/SKILL.md) for routing, authority, safety, and verification.
2. Open [SKILLS-INDEX.md](SKILLS-INDEX.md) and select one primary domain.
3. Load one matching file from [PLAYBOOKS/](PLAYBOOKS/README.md).
4. Add only the relevant specialist skills from [skills/](skills/).
5. Provide the selected files through the AI product's supported project-instructions, knowledge, or chat-attachment mechanism.
6. Give the AI the real task, source files, constraints, expected deliverable, and acceptance criteria.
7. Verify the result independently. Do not treat a confident answer or generated preview as proof.

**Progressive disclosure matters.** Do not paste the entire library into every conversation. Start with the smallest useful set, then retrieve a narrow specialist only when a real dependency appears.

## Practical coverage

### Product design and interface engineering
KAVETH covers information architecture, design tokens, typography, layout composition, responsive behavior, interaction states, content design, accessibility, frontend implementation, performance, and product-specific visual direction.

Examples are deliberately contextual rather than universal templates:
- A data-heavy operations dashboard needs scan paths, filters, dense tables, saved views, and clear exception states—not a giant marketing hero.
- A small game-service storefront needs readable service choices, price clarity, order progress, trust evidence, and a compact mobile purchase path—not a generic SaaS feature grid.
- A community knowledge hub needs strong search, categories, persistent reading position, expandable references, and useful empty states.
- A creative portfolio can use editorial pacing and unusual composition, provided navigation, legibility, and project discovery remain clear.

See [Design Systems](skills/kaveth-design-systems/SKILL.md), [Frontend Engineering](skills/kaveth-frontend-engineering/SKILL.md), [Accessibility Engineering](skills/kaveth-accessibility-engineering/SKILL.md), and [Design Case Studies](docs/DESIGN-AND-PLATFORM-EXAMPLES.md).

### Web, mobile, desktop, and Android packages
The cross-platform app skill addresses responsive web apps, installable PWAs, Android native apps, hybrid wrappers, desktop shells, and APK delivery. It distinguishes a web page that happens to fit a phone from a well-engineered mobile product.

Topics include Android lifecycle and back behavior, safe areas and keyboard handling, offline/data states, permissions, signing, versioning, release artifacts, desktop window behavior, keyboard navigation, packaging, update strategy, and device testing. See [Cross-Platform App Engineering](skills/kaveth-cross-platform-app-engineering/SKILL.md).

### Engineering, security, and quality
Use the software engineering, security, and audit skills for repository inspection, architecture, data contracts, authentication/authorization, threat modeling, dependency review, regression tests, deployment checks, and evidence-based findings.

## Current scope

- Knowledge and instruction layer only.
- No CLI, terminal runtime, installer, provider adapter, autonomous file editor, or hosted model endpoint is shipped in this phase.
- No API key is required to read or reuse the Markdown knowledge files.
- Any future execution product must be a separate, explicitly permissioned layer with scoped access, approval gates, logs, cancellation, and rollback controls.

The specialist catalogue is broad, but catalogue size is not a quality metric. Individual skills still need domain-specific methods, current references, meaningful examples, and evaluation.

## How to use KAVETH with different AI products

There is no universal import switch. Each host handles project instructions, uploaded files, retrieval, context limits, and tools differently. Follow the host's own documentation, confirm the selected files were actually loaded, and keep the KAVETH source/version visible in your working context.

Read [Cross-Model Adoption](docs/CROSS-MODEL-ADOPTION.md) for a portable adoption method and controlled evaluation protocol.

## Quality and evaluation

A useful skill must have a clear activation boundary, distinct procedure, prerequisites, failure modes, safety boundaries, output contract, and observable acceptance criteria. Read [QUALITY-STANDARD.md](QUALITY-STANDARD.md) and the [evaluation suite](EVALUATION/README.md).

Measure skill impact using the same task, model, configuration, tools, and source context in baseline and skill-assisted runs. Score correctness, task completion, evidence, usability, robustness, and safety. Record model/version/date and retain failures; never publish unsupported claims such as “works with every AI.”

## Repository map

| Path | Purpose |
|---|---|
| `MASTER/` | Universal operating standard |
| `skills/` | Focused engineering and specialist methods |
| `PLAYBOOKS/` | Domain-level workflows |
| `DIVISIONS/` | Specialist knowledge packs |
| `docs/` | Adoption, architecture, examples, and operating protocols |
| `EVALUATION/` | Test cases, rubrics, and regression policy |

## GitHub project operations

The repository uses GitHub Actions for knowledge validation and CodeQL, Dependabot for supported dependency updates, structured issue and pull-request templates, CODEOWNERS, and a tag-triggered release workflow. Read [GitHub Repository Operations](docs/GITHUB-OPERATIONS.md) for versioning, tags, releases, branch protection recommendations, labels, milestones, and administrator-only settings.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Prefer improving an existing skill over adding a near-duplicate. Include examples that expose real trade-offs, not just attractive screenshots or idealized happy paths. Verify external standards and APIs against current primary documentation before changing a “current” claim.

## License

KAVETH is released under the [MIT License](LICENSE).
