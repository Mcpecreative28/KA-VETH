# Example: Research a changing fact

**Task:** Determine the current stable release of a software package and whether a reported vulnerability affects it.

**Route:** Master → Research playbook → Software engineering and cybersecurity specialists.

**Good execution pattern:**
1. Query the official release source and official security advisory database.
2. Record the version, publication/update date, and affected version range.
3. Check whether the advisory is disputed, withdrawn, or superseded.
4. Separate verified facts from interpretation.
5. Give a concise conclusion with source links and a checked date.
6. If sources conflict, show the conflict rather than silently choosing one.

**Output contract:** Current version, affected range, evidence links, applicability, uncertainty.

**Reject:** Using model memory for a latest-version claim; treating an unofficial forum post as authoritative proof.
