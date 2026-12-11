# Security Policy

## Supported versions
Security fixes are prioritized for the latest released KAVETH knowledge-library version. Older releases are not guaranteed to receive fixes.

## Reporting
Do not disclose exploitable vulnerabilities in a public issue. Use GitHub's **Private vulnerability reporting** feature when enabled in repository Security settings. If it is unavailable, contact the maintainer privately without publishing exploit details. Include a concise impact statement, affected version/commit/component, safe reproduction steps, and suggested mitigation. Never include credentials, API keys, personal data, or production secrets.

## Scope
Relevant reports include authentication/authorization bypass, cross-tenant access, credential exposure, unsafe file or command execution, dependency/supply-chain vulnerabilities, prompt/tool boundary failures, data exposure, and unsafe SVG/upload handling. This policy does not promise a response time or security certification.

## Secure development baseline
Use OWASP Top 10:2025 for awareness and OWASP ASVS 5.0.0 for verifiable controls. This repository is a knowledge library and does not execute security scans or penetration tests. Keep CI permissions minimal; do not expose secrets to untrusted pull-request code. Review Rust, Python, and GitHub Actions dependency updates. Treat SVG and uploaded documents as untrusted. See [Engineering Reference Baseline](docs/REFERENCE-BASELINE.md), [Application Security skill](skills/kaveth-application-security/SKILL.md), and [Security playbook](PLAYBOOKS/13-cybersecurity.md).
