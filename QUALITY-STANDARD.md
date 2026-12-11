# Quality Standard

Each specialist needs a unique trigger, bounded domain, actionable method, failure modes, output contract, and verifiable self-review. Distinct names alone do not justify separate skills.

## Acceptance
- Unique lowercase identifier, clear description, narrow trigger, explicit scope and non-goals.
- Domain-specific method, assumptions, evidence requirements, edge cases, recovery paths, and output contract.
- Explicit safety, authority, privacy, and capability boundaries.
- No fabricated citations, tools, credentials, tests, benchmarks, guarantees, or compliance claims.
- Version external standards and APIs with source/date/status; distinguish stable standards from drafts and previews.

## Anti-duplication
Compare trigger, method, failure modes, and expected output. Merge overlaps or document a meaningful boundary. A new skill must add a distinct method or deliverable, not just a new label.

## Capability honesty
Instructions improve consistency and coverage; they do not add model parameters, context, tools, permissions, sensory access, or guaranteed accuracy.

## Safety
All skills inherit higher-priority policy. Security work requires authorization and scope; default to defensive, non-destructive validation. Never facilitate unauthorized access, stealth, persistence, credential theft, privacy violations, or destructive actions.

## Design and frontend quality gates
- Define information hierarchy, responsive behavior, design tokens, component anatomy/state matrix, keyboard behavior, and failure states.
- Test mobile, tablet, desktop, zoom/reflow, RTL, forced-colors, reduced-motion, and touch where applicable.
- Prefer semantic HTML and native controls; custom widgets must preserve keyboard and assistive-technology behavior.
- Check contrast, focus, accessible names, form errors, meaningful alternatives, and real content lengths.
- Avoid generic AI visual patterns, decorative clutter, fake metrics, fake testimonials, and purposeless animation.
- Treat SVG as active content; sanitize untrusted SVG and preserve accessibility during optimization.

## Security and audit quality gates
- Define authorization, assets, environment, test window, allowed methods, and exclusions.
- Distinguish static analysis, dynamic testing, browser inspection, dependency review, and penetration testing.
- Each finding needs reproducible evidence, severity rationale, confidence, impact, remediation, and regression test.
- A scanner result is a lead, not proof. No findings is not proof of security.
- Protect secrets, use least privilege, validate at server boundaries, isolate tenants, and review supply-chain risks.
- Never claim compliance, penetration testing, or full coverage without scope and evidence.

## Playbook standard
Every playbook needs a scoped domain lens, unique operating sequence, domain-specific failure patterns, deliverable contract, observable quality gate, and explicit safety/evidence boundaries.
