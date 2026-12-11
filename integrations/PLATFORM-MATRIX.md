# Agent and Tool Compatibility Matrix

Versioned compatibility guidance for KAVETH. A shared instruction format is portable; native discovery, commands, hooks, plugins, MCP configuration, and permissions are host-specific.

## Compatibility levels

- **Shared skill format:** Markdown `SKILL.md` with YAML frontmatter and supporting files.
- **Native adapter:** files are placed in a host's documented discovery locations.
- **MCP bridge:** external capabilities are exposed through an MCP server supported by the host.
- **Plugin/extension:** host-specific package and lifecycle; requires a separate install and approval.
- **Unverified:** no compatibility claim until tested against the exact host version.

## Host matrix

| Host | Project instructions | Skills / procedures | Native commands and extensions | KAVETH status |
|---|---|---|---|---|
| Google Antigravity App / CLI / IDE | `AGENTS.md`, `GEMINI.md`, `.agents/rules/*.md` | `.agents/skills/<name>/SKILL.md` | Skills may surface as slash commands; MCP, hooks and plugins are host-specific | Native file layout included; not runtime-tested here |
| OpenAI Codex CLI / App | `AGENTS.md` | `.agents/skills/<name>/SKILL.md` where supported by the selected Codex surface | Plugin, MCP and CLI capabilities vary by surface/version | Shared entry point and skills included; verify installed Codex version |
| Cursor | `AGENTS.md`, `.cursor/rules/*.mdc` | `.agents/skills/` and Cursor skill locations, depending on version | Plugin marketplace and MCP are separate capabilities | Cursor rule adapter included; not runtime-tested here |
| Claude Code | `CLAUDE.md` | `.claude/skills/<name>/SKILL.md` | Skills can be invoked as slash commands; hooks, agents and plugins have separate configuration | Claude entry point and skill adapters included; not runtime-tested here |
| Hermes Agent | Workspace instructions supported by current configuration | Skill/plugin support depends on Hermes release and plugin loader | Native Python plugin registers `/omni` and `omni_command` intent tool | Native adapter package included; CI contract tests, runtime still unverified |
| OpenAI API / Agents SDK | Application-defined instructions | Agent Skills directories / hosted skill support depend on API and sandbox configuration | Tools, MCP, Agents SDK and Responses API are distinct surfaces | Portable skills only; application wiring required |
| Other MCP-compatible agents | Host-specific | Agent Skills standard where implemented | MCP transport and tool schemas must be configured per host | Interoperability target, not blanket certification |

## Focused engineering skills

Canonical skill packs live in `skills/` and are mirrored into `.agents/skills/` and `.claude/skills/` for supported hosts. New focused packs cover design systems, frontend engineering, web-platform/DOM/JavaScript objects, SVG security and optimization, WCAG 2.2 accessibility, measured web performance, application security, website/code audits, and AI-agent prompt/tool security. Adapter presence is not proof of host runtime discovery; verify each environment as described below.

See [Engineering Reference Baseline](../docs/REFERENCE-BASELINE.md) for dated external standards and version status.

## Shared KAVETH locations

- `AGENTS.md`: canonical repository instructions.
- `MASTER/SKILL.md`: orchestrator.
- `.agents/skills/`: shared portable skill packages.
- `.claude/skills/`: Claude Code native wrappers for selected skills.
- `.cursor/rules/omni.mdc`: Cursor-specific project rule.
- `integrations/`: host adapter and command mapping.

## External ecosystems

| Ecosystem | Intended relationship | Boundary |
|---|---|---|
| Superpowers | Complementary software-development skills and workflow methodology | Install separately using its official host-specific instructions; avoid duplicate brainstorming/TDD/review loops |
| Cognee | Optional persistent graph memory and codebase retrieval via MCP/API | Configure datasets, access controls, retention, and credentials independently |
| Anti-slop Engineering / Ponytail / STS | Engineering quality gates, diff review, root-cause discipline, anti-slop practices | KAVETH borrows documented practices; this repository does not bundle or claim the external runtime |
| OpenAI tools and Agents SDK | Model/API integration and tool orchestration | API keys, model availability, SDK behavior and permissions are external runtime concerns |
| Other agent frameworks | Adapter targets through skills, files, MCP, or plugins | Build a dedicated adapter only after confirming actual discovery and execution contracts |

## Compatibility verification

For each host/version, record:
1. Exact product, version, operating system, and surface (CLI, IDE, app, API).
2. Which instruction files were discovered.
3. Which skills were listed and manually invocable.
4. Which commands, hooks, MCP servers, and plugins actually executed.
5. Whether read/write permissions behaved as expected.
6. A minimal regression test and evidence link.

Never use the word "supported" to mean "a Markdown file might be readable." Distinguish **format-compatible**, **adapter-present**, **runtime-tested**, and **certified**.

## Documentation references

- [Antigravity rules and workflows](https://antigravity.google/docs/rules-workflows/)
- [Antigravity Agent Skills](https://antigravity.google/docs/skills)
- [OpenAI Codex CLI / skill installation reference](https://developers.openai.com/api/reference/cli)
- [OpenAI Agent Skills guide](https://developers.openai.com/api/docs/guides/tools-skills)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Superpowers upstream repository and host installation notes](https://github.com/obra/superpowers)
- [Hermes Agent plugins](https://hermes-agent.nousresearch.com/docs/user-guide/features/plugins)
- [Hermes plugin development and command registration](https://hermes-agent.nousresearch.com/docs/guides/build-a-hermes-plugin)
- [Cognee MCP memory](https://www.cognee.ai/mcp)

Cursor's rule and skill discovery paths change with releases. Verify against the current Cursor documentation and the installed build before treating a path or command as certified.
