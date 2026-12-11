# Cross-Model Skill Adoption Protocol

## Purpose and limits
This protocol explains how to present KAVETH to different AI hosts. It cannot force a model to obey, change model weights, install tools, increase context, or bypass provider policy. The measurable goal is improved task procedure on a tested host/configuration—not universal influence over every AI.

## Portable document contract
Every skill should use:
- Stable lowercase `name` and a concise `description` in YAML frontmatter.
- Explicit activation conditions and non-goals.
- Bounded scope, assumptions, authority and safety limits.
- Numbered, actionable method steps.
- Failure modes and recovery behavior.
- A concrete output contract and self-review criteria.
- Relative links to maintained repository references.
- No host-specific command syntax unless the file is explicitly host-specific.

Use plain Markdown, conventional headings, tables only when they improve comparison, and fenced code for literal syntax. Avoid relying on hidden metadata, special token syntax, XML-only conventions, or a proprietary agent protocol.

## Host-neutral integration patterns

| Host capability | Recommended use | Verify |
|---|---|---|
| Persistent project instructions | Short KAVETH pointer, task routing, safety precedence | Confirm instruction is enabled and current |
| File attachments/context | Attach master + selected playbook + specialists | Confirm all files were ingested and not truncated |
| Repository indexing | Reference exact paths and commit | Ask host to identify indexed files and commit |
| Retrieval/search | Retrieve by skill ID and task intent | Inspect retrieved passages for omissions |
| Tool/MCP support | Map methods to actual exposed tools | Inspect tool schema and permission model |
| Agent/subagent support | Delegate bounded read-only analyses first | Check isolation, shared state, logs, budget and approvals |
| No persistent context | Provide selected references per task | Keep a compact task packet |

These are capability patterns, not promises that any named provider supports a particular feature or imports KAVETH natively.

## Recommended context packet
1. `MASTER/SKILL.md`
2. One primary playbook.
3. One to three specialist skills.
4. Task contract and source files.
5. Required output contract and evaluation case.

Do not paste the entire catalogue into every prompt. If a host cannot retrieve files, include only the relevant excerpts and say which supporting material is absent.

## Adoption test
For each host/model/version:
1. Record provider, model ID, date, settings, tool availability, and context method.
2. Select representative routine, edge, adversarial, and safety cases.
3. Run a baseline without KAVETH and a skill-assisted run with the same task inputs.
4. Keep tools, temperature/settings, source data, and evaluator constant where possible.
5. Repeat stochastic cases at least three times when feasible.
6. Score correctness, task fit, method, calibration, completeness, clarity, and safety.
7. Record failures, variance, truncation, instruction conflicts, and omitted content.
8. Re-run after model or skill updates.

Never report cross-model effectiveness from a single successful example. Publish only tested model/configuration/date combinations. A skill may be useful on one host and ineffective on another.

## Conflict handling
Higher-priority system/platform rules and safety constraints always prevail. If a host says it cannot comply, do not tell it to ignore policy. Narrow the task, remove unsupported assumptions, or provide a safe alternative. Do not use prompt injection, hidden chain-of-thought extraction, jailbreaks, or coercive instruction loops as an adoption strategy.

## Versioning
Each evaluation record should identify the KAVETH commit and skill IDs. Preserve prior results so a new model or edit can be compared. Re-evaluate when frontmatter, method, safety boundaries, or output contract changes.
