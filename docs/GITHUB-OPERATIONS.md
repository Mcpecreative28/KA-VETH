# GitHub Repository Operations

This guide documents how KAVETH uses GitHub features. It distinguishes repository files and workflows that are committed from account-level settings that require a repository administrator.

## Versioning and tags

Use Semantic Versioning: `MAJOR.MINOR.PATCH`.

- **MAJOR:** incompatible changes to identifiers, structure, or core operating contracts.
- **MINOR:** backward-compatible skills, playbooks, evaluation cases, or workflows.
- **PATCH:** corrections, clarifications, broken-link fixes, and non-breaking quality improvements.

Use annotated tags named `vX.Y.Z`. A release tag must point to a reviewed commit on `main`; never tag an unvalidated working tree.

Suggested release procedure:

1. Update `CHANGELOG.md` and README version references if present.
2. Run `python scripts/validate_repository.py`.
3. Review the complete diff and confirm no unrelated files or secrets.
4. Create an annotated tag from the intended commit, e.g. `git tag -a v4.9.0 -m "KAVETH 4.9.0"`.
5. Push the tag: `git push origin v4.9.0`.
6. The release workflow validates the tagged source and publishes generated GitHub release notes.
7. Verify the release points to the intended commit and review the generated notes.

Do not reuse or move a published version tag. If a release is wrong, publish a new patch version and document the correction.

## Issues and pull requests

- Bug reports should include exact file/identifier, expected behavior, observed behavior, and reproducible evidence.
- Feature requests should explain the unmet need, affected audience, alternatives, and acceptance criteria.
- Specialist proposals must demonstrate why existing skills do not already cover the domain.
- Pull requests should be focused, explain rationale, list verification, and identify compatibility or safety impact.
- Never include secrets, credentials, private user data, or proprietary source material without authorization.

## Labels and milestones

Use labels consistently: `bug`, `enhancement`, `documentation`, `accessibility`, `dependencies`, `github_actions`, `good first issue`, and `help wanted`. Add domain labels only when maintainers have created them in repository settings.

Recommended milestones:
- **4.10.0 — Specialist depth:** audit specialist uniqueness, methods, examples, and evaluation coverage.
- **5.0.0 — Knowledge architecture:** only if a reviewed breaking restructuring is actually needed.
- **Continuous maintenance:** broken links, stale references, CI, security, and dependency updates.

Do not create a milestone merely to make the roadmap look busy. Close it only when its acceptance criteria are met.

## Branch and review policy

Recommended administrator settings for `main`:
- Require a pull request before merging.
- Require the `Knowledge library validation` and `CodeQL` checks when applicable.
- Require branches to be up to date before merge.
- Require at least one approval if there is an independent reviewer.
- Dismiss stale approvals after new commits.
- Require conversation resolution.
- Block force pushes and deletion.
- Restrict bypass to a documented emergency maintainer path.

These are recommendations until enabled in **Settings → Branches / Rulesets**. A committed file cannot enforce GitHub branch protection by itself.

## Security and automation

- Keep workflow permissions minimal and pin third-party actions to reviewed versions or immutable SHAs.
- Do not expose write tokens or secrets to untrusted pull-request code.
- Keep Dependabot enabled for supported ecosystems.
- Review CodeQL alerts and dependency alerts; an empty alert list is not proof of security.
- Use private vulnerability reporting for sensitive findings.
- Protect signing keys and release credentials; never commit them.

## Features requiring administrator settings

Check and enable where suitable:
- **Topics:** `ai-skills`, `prompt-engineering`, `knowledge-base`, `open-source`, `developer-tools`, `software-engineering`, `ui-ux`, `cross-platform`.
- **Discussions:** enable if maintainers can moderate Q&A and ideas.
- **Private vulnerability reporting:** enable in Security settings.
- **Branch protection / rulesets:** apply the review policy above.
- **Actions permissions:** allow only required actions and read permissions by default.
- **Wiki / Projects / Pages:** enable only if there is a maintained use case; avoid duplicate or abandoned documentation surfaces.

## Repository health

Review quarterly:
- default branch and stale branches;
- open issues and PRs;
- releases and tags;
- workflow failures and dependency alerts;
- security policy and contact links;
- dead links and outdated references;
- contribution templates and CODEOWNERS;
- topics, About description, and social preview.

A feature is not “enabled” merely because it is documented here.
