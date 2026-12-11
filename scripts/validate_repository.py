from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIVISIONS = ROOT / "DIVISIONS"
PLAYBOOKS = ROOT / "PLAYBOOKS"
INDEX = ROOT / "SKILLS-INDEX.md"
ID_IN_PACK = re.compile(r"`name:\s*(omni-[a-z0-9-]+)`")
ID_IN_INDEX = re.compile(r"`(omni-[a-z0-9-]+)`")
REQUIRED_SKILL_FIELD_GROUPS = (
    ("**Activation:**",), ("**Mission and scope:**", "**Mission:**"),
    ("**Method:**",), ("**Failure modes:**",),
    ("**Output contract:**", "**Output:**"), ("**Self-review:**",),
    ("**Handoff:**",),
)
REQUIRED_PLAYBOOK_SECTIONS = (
    "## Operating sequence", "## Failure patterns to intercept",
    "## Deliverable contract", "## Quality gate", "## Routing",
)
REQUIRED_ENGINEERING_SKILLS = (
    "kaveth-rust-engineering", "command-router", "kaveth-design-systems",
    "kaveth-frontend-engineering", "kaveth-svg-and-visual-assets",
    "kaveth-accessibility-engineering", "kaveth-web-performance",
    "kaveth-application-security", "kaveth-web-and-code-audit",
    "kaveth-agent-and-prompt-security", "kaveth-web-platform-reference",
)

def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")

def main() -> None:
    packs = sorted(DIVISIONS.glob("*.md"))
    playbooks = sorted(p for p in PLAYBOOKS.glob("??-*.md") if p.name != "README.md")
    if len(packs) != 30 or len(playbooks) != 30:
        fail(f"expected 30 divisions and 30 playbooks; found {len(packs)} and {len(playbooks)}")
    if not INDEX.is_file():
        fail("SKILLS-INDEX.md is missing")

    pack_ids: list[str] = []
    skill_blocks = 0
    for pack in packs:
        content = pack.read_text(encoding="utf-8")
        ids = ID_IN_PACK.findall(content)
        headings = list(re.finditer(r"(?m)^## .+$", content))
        if not ids or len(ids) != len(headings):
            fail(f"{pack.relative_to(ROOT)} has {len(ids)} IDs and {len(headings)} skill sections")
        for position, heading in enumerate(headings):
            end = headings[position + 1].start() if position + 1 < len(headings) else len(content)
            block = content[heading.start():end]
            if len(ID_IN_PACK.findall(block)) != 1:
                fail(f"{pack.relative_to(ROOT)} section '{heading.group()[3:]}' must contain exactly one ID")
            missing = [" or ".join(group) for group in REQUIRED_SKILL_FIELD_GROUPS
                       if not any(field in block for field in group)]
            if missing:
                fail(f"{pack.relative_to(ROOT)} section '{heading.group()[3:]}' missing {missing}")
            skill_blocks += 1
        pack_ids.extend(ids)

    if len(set(pack_ids)) != len(pack_ids):
        fail("duplicate specialist identifiers found")
    if len(pack_ids) != 1000 or skill_blocks != 1000:
        fail(f"expected 1,000 complete specialists; found {len(pack_ids)} IDs and {skill_blocks} sections")
    index_ids = ID_IN_INDEX.findall(INDEX.read_text(encoding="utf-8"))
    if len(index_ids) != 1000 or set(index_ids) != set(pack_ids):
        fail("SKILLS-INDEX.md does not exactly match the specialist catalogue")

    for playbook in playbooks:
        body = playbook.read_text(encoding="utf-8")
        missing = [section for section in REQUIRED_PLAYBOOK_SECTIONS if section not in body]
        if missing:
            fail(f"{playbook.relative_to(ROOT)} missing sections: {missing}")

    for skill in REQUIRED_ENGINEERING_SKILLS:
        path = ROOT / "skills" / skill / "SKILL.md"
        if not path.is_file():
            fail(f"missing canonical engineering skill: {path.relative_to(ROOT)}")
        body = path.read_text(encoding="utf-8")
        if not body.startswith("---\n") or "description:" not in body.split("---", 2)[1]:
            fail(f"invalid skill frontmatter: {path.relative_to(ROOT)}")

    required_docs = (
        "docs/REFERENCE-BASELINE.md", "docs/RELIABILITY-AND-EVIDENCE.md",
        "docs/TOOL-AND-AUTONOMY-BOUNDARIES.md", "MASTER/SKILL.md",
        "QUALITY-STANDARD.md", "SECURITY.md", "EVALUATION/README.md",
    )
    for relative in required_docs:
        if not (ROOT / relative).is_file():
            fail(f"missing required knowledge document: {relative}")

    retired = (
        "omni_cli.py", "omni_runtime.py", "omni_terminal.py", "Cargo.toml",
        "Cargo.lock", "pyproject.toml", "scripts/route_task.py",
        "scripts/install-termux.sh", "docs/TERMUX.md", "docs/RUST-MIGRATION.md",
        "AGENTS.md", "CLAUDE.md", "GEMINI.md", ".agents", ".claude", ".cursor",
        "integrations",
    )
    for relative in retired:
        if (ROOT / relative).exists():
            fail(f"retired runtime/adapter path still exists: {relative}")

    print("PASS: 30 domain divisions and 30 domain playbooks")
    print("PASS: 1,000 unique specialist specifications with required fields")
    print("PASS: index matches the complete specialist catalogue")
    print("PASS: engineering skills and knowledge documentation exist")
    print("PASS: retired CLI, runtime, installer and platform adapters are absent")

if __name__ == "__main__":
    main()
