---
name: omni-agent-interop
description: Adapt KAVETH instructions and workflows to coding agents, IDE agents, CLI agents, MCP clients, and agent SDKs. Use when configuring Antigravity, Codex, Cursor, Claude Code, Hermes, OpenAI Agents, or another agent host.
---

# Agent Interoperability

1. Identify exact host, version, surface, OS, and runtime.
2. Inspect official documentation and the repository's current adapter files.
3. Separate instruction discovery from tool execution, plugins, hooks, MCP, and permissions.
4. Prefer the shared `.agents/skills/<name>/SKILL.md` format when the host supports it.
5. Add a native adapter only for documented discovery paths and syntax.
6. Do not copy all specialist content into always-loaded files; use progressive disclosure.
7. Probe capabilities with a harmless read-only test before assuming access.
8. Record compatibility level and exact verification evidence.
9. Never claim universal support or silently translate unavailable host commands.
10. Keep credentials outside the repository and use host-native secret stores.

Output: compatibility matrix row, adapter files, install/configuration steps grounded in official docs, smoke-test procedure, and known limitations.
