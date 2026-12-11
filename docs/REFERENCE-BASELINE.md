# Engineering Reference Baseline

**Reviewed:** 2026-12-11. This is a dated baseline, not a guarantee that every tool or browser is current forever. Re-check upstream release/status pages before releases and security-sensitive changes.

## Security
- **OWASP Top 10:2025** is an awareness taxonomy, not a complete security checklist or certification.
- **OWASP ASVS 5.0.0** is the stable verification standard (published 2025-05-30). Use requirement IDs from the official release for formal verification.
- ASVS bleeding-edge content is preview material; do not treat it as stable.
- Combine standards mapping with threat modeling, code review, dependency/supply-chain review, and runtime validation.

## Accessibility
- **WCAG 2.2** is the current recommended WCAG 2 baseline in W3C guidance. Default target: AA.
- Automated scans do not prove conformance. Include keyboard, focus, screen-reader, zoom/reflow, contrast, forms, and motion testing.
- Legal requirements vary by jurisdiction; WCAG alignment is not legal advice.

## SVG and visual assets
- **SVG 2** is a W3C Candidate Recommendation Snapshot dated 2026-10-06, not a W3C Recommendation. Check publication status before relying on newer features.
- SVG is active XML content. Sanitize untrusted SVG with a maintained allowlist-based sanitizer; never trust its extension or MIME type.
- Use vector for logos/icons/diagrams where editability and scale matter; use WebP/AVIF or suitable raster formats for photos and textures. Keep source masters.

## Rust
- Rust stable observed at review time: **1.100.1** (2026-11-27). Use stable for CI unless deliberately testing beta/nightly.
- Check official release notes and security advisories before pinning compiler or raising MSRV.
- Keep MSRV explicit and test it separately when promised.

## GitHub and supply chain
- Use least-privilege workflow permissions, explicit job permissions, concurrency controls, and persist-credentials=false when checkout credentials are unnecessary.
- Pin third-party GitHub Actions to reviewed full commit SHAs in hardened workflows; update pins through reviewed automation.
- Use Dependabot for Cargo, pip, and GitHub Actions. Review changelogs and lockfile diffs rather than blindly auto-merging.
- Never expose secrets to untrusted pull-request code or print tokens in CI logs.

## Frontend compatibility
- Treat modern CSS/HTML APIs as progressive enhancements. Verify target-browser support and provide fallbacks for critical behavior.
- Prefer semantic HTML and stable platform features; consult MDN compatibility data and browser test matrices for uneven support.
- Include reduced-motion, forced-colors, zoom/reflow, RTL, and touch input in the test matrix.

## Upstream references
- OWASP Top 10: https://top10.owasp.org/
- OWASP ASVS: https://asvs.owasp.org/
- ASVS releases: https://github.com/OWASP/ASVS/releases
- WCAG overview: https://www.w3.org/WAI/standards-guidelines/wcag/
- SVG 2: https://www.w3.org/TR/SVG/
- Rust releases: https://blog.rust-lang.org/releases/
- Rust release notes: https://doc.rust-lang.org/releases.html
- GitHub Actions security hardening: https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions

## Update procedure
1. Check official release/status pages.
2. Record exact version, date, and status (stable, draft, candidate, preview).
3. Update relevant playbooks and regression cases.
4. Run repository validation and CI.
5. Record changes in CHANGELOG; do not silently rewrite historical guidance.
