@AGENTS.md

## Claude Code
Use native project skills in `.claude/skills/<name>/SKILL.md` for focused procedures. Keep project invariants in `AGENTS.md`; do not duplicate the specialist catalogue into always-loaded instructions. Verify tool permissions before writes or external actions.

## Focused quality skills
For design/frontend tasks, load the relevant `skills/kaveth-*` procedures through `.claude/skills/`: design systems, frontend engineering, web platform, SVG assets, accessibility, and performance. For security/audit tasks, use application security, web/code audit, and agent/prompt security. Check `docs/REFERENCE-BASELINE.md` for dated standards and re-verify upstream versions before release claims.
