---
name: omni-anti-slop-ponytail
description: Apply anti-slop engineering, Ponytail/STS boundary checks, root-cause discipline, test integrity, and evidence-based delivery.
---

# Anti-Slop Engineering and Ponytail Interoperability

Use the repository's own engineering standards and the separately installed anti-slop-engineering toolkit when available. Ponytail / Stop-That-Shit (STS) is treated as a method name and external ecosystem reference, not a bundled runtime or guaranteed command provider.

## Gates
1. **Scope:** reject unrequested expansion; state explicit files and behavior.
2. **Hypothetical hardening:** do not add defenses for imagined threats without a concrete threat model.
3. **Intent:** preserve the user's requested outcome and existing contracts.
4. **Thrashing:** avoid repeated agents, circular reviews, and duplicate validation.
5. **Root cause:** trace the owner of the invariant before patching downstream symptoms.
6. **Test integrity:** never weaken, delete, skip, or rewrite an independent test just to make CI green.
7. **Evidence:** distinguish direct observations, inference, test output, and unknowns.
8. **SRE:** keep complexity bounded, use idempotency, bounded concurrency, and exponential backoff with jitter where retries are needed.

If the external toolkit is unavailable, apply these principles manually and report that no external Ponytail command was executed.
