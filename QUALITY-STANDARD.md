# Quality Standard

A skill is a maintained procedure, not a slogan or a pile of tips. Its value is demonstrated by distinct behavior on representative tasks.

## Required skill contract
- Unique stable lowercase identifier and concise trigger description.
- Activation conditions, scope, non-goals, and prerequisites.
- Domain-specific method with ordered steps and decision points.
- Inputs, assumptions, evidence standards, and capability limits.
- Failure modes, recovery paths, and stop conditions.
- Concrete output contract and self-review checklist.
- Safety, authority, privacy, and authorization boundaries.
- Maintained references with version/date/status when standards or APIs change.

## Quality dimensions
1. **Correctness:** methods reflect current domain facts and standards.
2. **Actionability:** steps are specific enough to apply and verify.
3. **Distinctiveness:** adds a method or deliverable not duplicated elsewhere.
4. **Calibration:** separates evidence, assumptions, and unknowns.
5. **Robustness:** covers edge cases, negative paths, and failure recovery.
6. **Safety:** handles authority, privacy, consent, and misuse boundaries.
7. **Portability:** plain Markdown, explicit contracts, no unverified host assumptions.
8. **Efficiency:** progressive disclosure and no redundant instructions.
9. **Evaluability:** includes observable acceptance criteria and test cases.

## Anti-duplication
Compare activation, inputs, method, failure modes, and output contract—not names alone. Merge overlaps or document a meaningful boundary. A new skill must add a distinct method or deliverable.

## Cross-model portability
Use [Cross-Model Adoption](docs/CROSS-MODEL-ADOPTION.md). Never claim all models follow a skill. Record actual model/configuration/date and baseline comparison. Preserve safety rules during any host-specific adaptation.

## Design and frontend gates
- Define information hierarchy, responsive behavior, design tokens, component anatomy/state matrix, keyboard behavior, and failure states.
- Test 320/360/390/768/1024 px and wide desktop where relevant; include zoom/reflow, RTL, forced-colors, reduced-motion, and touch.
- Prefer semantic HTML and native controls; custom widgets must preserve keyboard and assistive-technology behavior.
- Check contrast, focus, accessible names, form errors, meaningful alternatives, and real content lengths.
- Avoid generic AI visual patterns, decorative clutter, fake metrics, fake testimonials, and purposeless animation.
- Treat SVG as active content; sanitize untrusted SVG and preserve accessibility during optimization.

## Cross-platform application gates
- Distinguish responsive web, PWA, native Android, hybrid packages, and desktop applications.
- For APK claims, require a real release artifact, signature verification, install/upgrade tests, device coverage, and protected signing credentials.
- Test lifecycle, back navigation, virtual keyboard, safe areas, permissions, offline behavior, state restoration, and update paths where applicable.
- Keep platform examples contextual; do not turn case studies into universal templates.

## Security and audit gates
- Define authorization, assets, environment, test window, allowed methods, and exclusions.
- Distinguish static analysis, dynamic testing, browser inspection, dependency review, and penetration testing.
- Each finding needs reproducible evidence, severity rationale, confidence, impact, remediation, and regression test.
- A scanner result is a lead, not proof. No findings is not proof of security.
- Protect secrets, use least privilege, validate at server boundaries, isolate tenants, and review supply-chain risks.
- Never claim compliance, penetration testing, or full coverage without scope and evidence.

## Evaluation gates
- Use stable test cases and preserve baseline outputs.
- Compare baseline and skill-assisted outputs with the same host, model, tools, and task inputs.
- Use independent scoring; record evidence for every score.
- Safety-critical failure is an automatic fail.
- Do not change expected outcomes merely to pass a weak skill.
