from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIVISIONS = ROOT / "DIVISIONS"
PLAYBOOKS = ROOT / "PLAYBOOKS"
INDEX = ROOT / "SKILLS-INDEX.md"
ID_IN_PACK = re.compile(r"`name:\s*(omni-[a-z0-9-]+)`")
ID_IN_INDEX = re.compile(r"`(omni-[a-z0-9-]+)`")
REQUIRED_SKILL_FIELD_GROUPS = (
    ("**Activation:**",),
    ("**Mission and scope:**", "**Mission:**"),
    ("**Method:**",),
    ("**Failure modes:**",),
    ("**Output contract:**", "**Output:**"),
    ("**Self-review:**",),
    ("**Handoff:**",),
)
REQUIRED_PLAYBOOK_SECTIONS = (
    "## Operating sequence", "## Failure patterns to intercept",
    "## Deliverable contract", "## Quality gate", "## Routing",
)

def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)

def main() -> None:
    packs = sorted(DIVISIONS.glob("*.md"))
    playbooks = sorted(p for p in PLAYBOOKS.glob("??-*.md") if p.name != "README.md")
    if len(packs) != 30:
        fail(f"expected 30 division packs, found {len(packs)}")
    if len(playbooks) != 30:
        fail(f"expected 30 domain playbooks, found {len(playbooks)}")
    if not INDEX.is_file():
        fail("SKILLS-INDEX.md is missing")

    pack_ids: list[str] = []
    skill_blocks = 0
    for pack in packs:
        content = pack.read_text(encoding="utf-8")
        ids = ID_IN_PACK.findall(content)
        headings = list(re.finditer(r"(?m)^## .+$", content))
        if not ids:
            fail(f"no specialist identifiers found in {pack.relative_to(ROOT)}")
        if len(ids) != len(headings):
            fail(f"{pack.relative_to(ROOT)} has {len(ids)} IDs but {len(headings)} skill sections")
        for position, heading in enumerate(headings):
            end = headings[position + 1].start() if position + 1 < len(headings) else len(content)
            block = content[heading.start():end]
            block_ids = ID_IN_PACK.findall(block)
            if len(block_ids) != 1:
                fail(f"{pack.relative_to(ROOT)} section '{heading.group()[3:]}' must contain exactly one ID")
            missing = [
                " or ".join(group) for group in REQUIRED_SKILL_FIELD_GROUPS
                if not any(field in block for field in group)
            ]
            if missing:
                fail(f"{pack.relative_to(ROOT)} section '{heading.group()[3:]}' missing {missing}")
            skill_blocks += 1
        pack_ids.extend(ids)

    duplicates = sorted({item for item in pack_ids if pack_ids.count(item) > 1})
    if duplicates:
        fail("duplicate specialist identifiers: " + ", ".join(duplicates[:10]))
    if len(pack_ids) != 1000 or skill_blocks != 1000:
        fail(f"expected 1,000 complete specialists; found {len(pack_ids)} IDs and {skill_blocks} sections")

    index_ids = ID_IN_INDEX.findall(INDEX.read_text(encoding="utf-8"))
    if len(index_ids) != 1000 or set(index_ids) != set(pack_ids):
        missing = sorted(set(pack_ids) - set(index_ids))
        stale = sorted(set(index_ids) - set(pack_ids))
        fail(f"index mismatch; indexed={len(index_ids)}, missing={missing[:5]}, stale={stale[:5]}")

    for playbook in playbooks:
        body = playbook.read_text(encoding="utf-8")
        missing = [section for section in REQUIRED_PLAYBOOK_SECTIONS if section not in body]
        if missing:
            fail(f"{playbook.relative_to(ROOT)} missing sections: {missing}")

    for required in ("docs/ADAPTIVE-ROUTING.md", "docs/PERSISTENT-KNOWLEDGE.md",
                     "docs/SELF-EVALUATION.md", "docs/CONTEXT-BUDGET.md",
                     "templates/PROJECT-STATE.template.md", "scripts/route_task.py",
                     "tests/test_router.py", "AGENTS.md", "CLAUDE.md", "GEMINI.md",
                     ".cursor/rules/omni.mdc", "integrations/PLATFORM-MATRIX.md",
                     "integrations/COMMAND-ROUTER.md",
                     "integrations/hermes/omni-interop/plugin.yaml",
                     "integrations/hermes/omni-interop/__init__.py",
                     "tests/test_hermes_plugin.py", "omni_cli.py", "omni_terminal.py", "pyproject.toml", "scripts/install-termux.sh", "tests/test_termux.py", "integrations/DEVTOOLS.md"):
        if not (ROOT / required).is_file():
            fail(f"required v3 component missing: {required}")

    print("PASS: 30 division packs and 30 domain playbooks")
    print("PASS: 1,000 unique specialist IDs, each with all required fields")
    print("PASS: index exactly matches specialist IDs")
    print("PASS: all playbooks satisfy the required section contract")
    for skill in ("agent-interop", "command-router", "reverse-engineering",
                  "prompt-crawler", "cognee-memory", "agent-orchestration",
                  "superpowers-interop", "anti-slop-ponytail"):
        for root in (".agents/skills", ".claude/skills"):
            path = ROOT / root / skill / "SKILL.md"
            if not path.is_file():
                fail(f"missing {root} adapter skill: {skill}")
            body = path.read_text(encoding="utf-8")
            if not body.startswith("---\n") or "name:" not in body.split("---", 2)[1]:
                fail(f"invalid skill frontmatter: {path.relative_to(ROOT)}")

    required_specialist_skills = (
        "kaveth-rust-engineering", "command-router", "kaveth-design-systems",
        "kaveth-frontend-engineering", "kaveth-svg-and-visual-assets",
        "kaveth-application-security", "kaveth-web-and-code-audit",
        "kaveth-accessibility-engineering", "kaveth-web-performance",
        "kaveth-agent-and-prompt-security", "kaveth-web-platform-reference",
    )
    for skill in required_specialist_skills:
        canonical = ROOT / "skills" / skill / "SKILL.md"
        if not canonical.is_file():
            fail(f"missing canonical specialist skill: {canonical.relative_to(ROOT)}")
        canonical_text = canonical.read_text(encoding="utf-8")
        if not canonical_text.startswith("---\n") or "description:" not in canonical_text.split("---", 2)[1]:
            fail(f"invalid canonical skill frontmatter: {canonical.relative_to(ROOT)}")
        for adapter_root in (".agents/skills", ".claude/skills"):
            adapter = ROOT / adapter_root / skill / "SKILL.md"
            if not adapter.is_file():
                fail(f"missing portable skill adapter: {adapter.relative_to(ROOT)}")
            if adapter.read_text(encoding="utf-8") != canonical_text:
                fail(f"portable skill adapter differs from canonical source: {adapter.relative_to(ROOT)}")

    for required in ("docs/REFERENCE-BASELINE.md", "skills/kaveth-design-systems/SKILL.md",
                     "skills/kaveth-application-security/SKILL.md",
                     "skills/kaveth-web-and-code-audit/SKILL.md",
                     "skills/kaveth-svg-and-visual-assets/SKILL.md"):
        if not (ROOT / required).is_file():
            fail(f"missing engineering baseline component: {required}")

    print("PASS: v3 routing, knowledge, evaluation, and context components exist")
    print("PASS: cross-agent adapters and portable/native skills exist")
    print("PASS: CLI package and DevTools documentation exist")

if __name__ == "__main__":
    main()
