# Hermes Agent Adapter

## Install

Copy this directory to the Hermes user plugin directory:

```text
~/.hermes/plugins/omni-interop/
├── plugin.yaml
└── __init__.py
```

Then enable the plugin using the Hermes plugin manager for the installed release and restart the active Hermes session. Confirm discovery with the current `hermes plugins list` output.

## Commands

- `/omni route [task]`
- `/omni plan [task]`
- `/omni research [task]`
- `/omni build [task]`
- `/omni debug [task]`
- `/omni review [task]`
- `/omni reverse [task]`
- `/omni prompt-crawl [task]`
- `/omni memory [task]`
- `/omni verify [task]`

The plugin also registers the model-facing `omni_command` tool. It returns a structured workflow plan; it does not run terminal commands, read files, crawl URLs, write memory, or change repository state. The host agent must separately inspect available tools and permissions.

## Security

The plugin intentionally has no shell, network, filesystem-write, or memory-write capability. Reverse engineering and prompt crawling remain restricted to public, owned, or authorized material. Consequential actions require separate user approval and host tools.

## Compatibility

The plugin is included in the OMNI repository at `integrations/hermes/omni-interop/`. The adapter registers `/omni` and a structured `omni_command` tool using Hermes's public plugin interfaces.

The adapter uses the documented Hermes `register(ctx)`, `ctx.register_tool()`, and `ctx.register_command()` plugin interfaces. This repository's CI can syntax-check and unit-test the adapter contract, but runtime compatibility must still be checked against the exact installed Hermes release.
