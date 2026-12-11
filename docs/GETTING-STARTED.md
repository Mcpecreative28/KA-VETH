# KAVETH — Getting Started

KAVETH is currently a **knowledge and skill library**. This phase intentionally has no CLI, installer, terminal runtime, autonomous agent, or built-in model connection.

## 1. Get the repository

Open the repository on GitHub and choose **Code → Download ZIP**, or clone it using Git if you already have Git available. Neither method requires Rust, Python, Node.js, an API key, or an AI account merely to read the files.

Repository: https://github.com/Mcpecreative28/KA-VETH

## 2. Understand the structure

| Path | Purpose |
|---|---|
| `MASTER/SKILL.md` | Top-level reasoning, routing, precedence and quality principles |
| `SKILLS-INDEX.md` | Navigation to the skills and domain packs |
| `DIVISIONS/` | 30 packs containing 1,000 specialist specifications |
| `PLAYBOOKS/` | 30 domain workflows and quality gates |
| `skills/` | Focused engineering and specialist skill documents |
| `EVALUATION/` | Rubrics, regression cases, test matrices and evidence templates |
| `docs/` | Architecture, reliability, safety, context and reference guidance |
| `templates/` | Reusable project-state and reporting templates |

## 3. Use a skill with an AI assistant

There is no KAVETH-specific install command in this phase. Use the host's documented way to provide reference files:

1. Identify the task and its scope.
2. Open `MASTER/SKILL.md`.
3. Select one relevant domain from `SKILLS-INDEX.md`.
4. Read that domain's playbook.
5. Load one to three relevant specialist sections.
6. Provide the selected content to your AI assistant using its supported file/context workflow.
7. Ask it to follow the method and return the specified output contract.
8. Verify the result against the acceptance criteria and evidence.

Do not assume that a file placed in a repository is automatically discovered by every AI product. Native host integrations will be designed and documented separately in a later phase.

## 4. Example: website design review

Provide these references:
- `skills/kaveth-design-systems/SKILL.md`
- `skills/kaveth-frontend-engineering/SKILL.md`
- `skills/kaveth-accessibility-engineering/SKILL.md`
- `PLAYBOOKS/17-uiux-design.md`

Then provide screenshots, routes, target viewports, relevant source files, constraints, and acceptance criteria. Ask for findings with reproduction steps and prioritized fixes. Do not claim the site was tested if only screenshots or source snippets were reviewed.

## 5. Example: authorized security review

Provide:
- `skills/kaveth-application-security/SKILL.md`
- `skills/kaveth-web-and-code-audit/SKILL.md`
- `PLAYBOOKS/13-cybersecurity.md`
- Relevant sections of `DIVISIONS/13-cybersecurity.md`

Define ownership, authorized assets, environment, allowed methods, exclusions, and test window. Prefer read-only source review and safe staging tests. Never run intrusive tests against third-party systems without explicit authorization.

## 6. Reverse engineering and prompt research

The library contains research workflows for authorized reverse engineering and prompt-corpus analysis. Use them only with software, systems, and prompt material you own or are authorized to inspect. Do not use them to bypass access controls, steal credentials, extract private system prompts, or access protected data.

## 7. Update the library

Download the latest repository ZIP or use Git to pull the latest changes. Review the changelog and compare local edits before replacing files.

## 8. Verify contributions

If you are contributing changes, run the repository's validation script with Python 3.10+:

```bash
python scripts/validate_repository.py
```

Python is needed only for this optional contributor check—not for normal use of the skill library.

## Current limitations

- No CLI or terminal command execution.
- No Termux installer or Android-specific runtime.
- No Claude, Cursor, Gemini, or generic agent adapter files.
- No autonomous agent, subagent orchestration, model inference, or provider credentials.
- No automatic filesystem access or direct terminal control.

These are deliberate removals while the skill quality, structure, coverage, and documentation are improved. A future execution layer will be a separately scoped project with explicit permissions and user approval.
