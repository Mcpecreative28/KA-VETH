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
    for pack in packs:
        content = pack.read_text(encoding="utf-8")
        ids = ID_IN_PACK.findall(content)
        if not ids:
            fail(f"no specialist identifiers found in {pack.relative_to(ROOT)}")
        pack_ids.extend(ids)

    duplicates = sorted({item for item in pack_ids if pack_ids.count(item) > 1})
    if duplicates:
        fail("duplicate specialist identifiers: " + ", ".join(duplicates[:10]))
    if len(pack_ids) != 1000:
        fail(f"expected 1,000 specialist identifiers, found {len(pack_ids)}")

    index_ids = ID_IN_INDEX.findall(INDEX.read_text(encoding="utf-8"))
    if len(index_ids) != 1000:
        fail(f"expected 1,000 identifiers in index, found {len(index_ids)}")
    if set(index_ids) != set(pack_ids):
        missing = sorted(set(pack_ids) - set(index_ids))
        stale = sorted(set(index_ids) - set(pack_ids))
        fail(f"index mismatch; missing={missing[:5]}, stale={stale[:5]}")

    for playbook in playbooks:
        body = playbook.read_text(encoding="utf-8")
        for required in ("## Operating sequence", "## Failure patterns to intercept", "## Deliverable contract", "## Quality gate", "## Routing"):
            if required not in body:
                fail(f"{playbook.relative_to(ROOT)} missing section: {required}")

    print("PASS: 30 division packs")
    print("PASS: 1,000 unique specialist identifiers")
    print("PASS: index exactly matches specialist identifiers")
    print("PASS: 30 domain playbooks contain required sections")


if __name__ == "__main__":
    main()
