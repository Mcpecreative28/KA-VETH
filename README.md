# OMNI Intelligence X

A modular, instruction-only skill library for general-purpose AI work.

## Package target

- 1 master skill
- 1,000 specialist skills
- 30 knowledge and practice divisions
- Plain Markdown instructions; no required web, GitHub, Vercel, or external account access

## Design principles

1. Skills define procedures, boundaries, and quality checks; they do not grant new model capabilities, tools, permissions, or guaranteed factual knowledge.
2. Route a task to the smallest useful set of skills. Do not load the entire library for every request.
3. Prefer evidence, explicit assumptions, reversible decisions, and user intent over confident speculation.
4. Specialist skills defer to safety requirements, applicable law, user instructions, and higher-priority system constraints.
5. Never claim an action, test, source check, or external operation occurred unless it actually did.

## Structure

- `MASTER/SKILL.md` — routing, orchestration, conflict resolution, and final quality control.
- `DIVISIONS/` — specialist skills grouped by domain.
- `SKILLS-INDEX.md` — searchable catalogue and skill IDs.
- `QUALITY-STANDARD.md` — authoring and review contract.

## Use

Read the master skill first. Select only relevant specialists by trigger and task scope. Combine skills when a task genuinely crosses domains; resolve conflicts using the master skill's precedence rules.

## Status

The repository is being populated in verified batches. The index records the intended package structure and distinguishes completed files from planned work.
