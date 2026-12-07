"""Hermes Agent adapter for OMNI Intelligence X.

Registers a bounded command-intent tool and /omni slash command.
It does not execute shell commands or mutate files.
"""
from __future__ import annotations

import json

COMMANDS = {
    "route": {
        "description": "Select the relevant OMNI domain and minimal context.",
        "procedure": "Read MASTER/SKILL.md, then integrations/COMMAND-ROUTER.md and the selected playbook.",
        "mode": "read-only",
    },
    "plan": {
        "description": "Create a bounded task plan with acceptance criteria.",
        "procedure": "Define objective, scope, non-goals, dependencies, tests, budget, and stop condition.",
        "mode": "read-only",
    },
    "research": {
        "description": "Research a topic with source provenance and freshness checks.",
        "procedure": "Use authoritative sources, retain URLs and dates, distinguish evidence from inference.",
        "mode": "read-only",
    },
    "build": {
        "description": "Plan an implementation using tests and minimal changes.",
        "procedure": "Inspect repository instructions and tests, define a change contract, implement, test, and review the diff.",
        "mode": "write only when the user requested implementation",
    },
    "debug": {
        "description": "Reproduce and isolate a software defect.",
        "procedure": "Capture reproduction, trace the owning invariant, add a regression test, fix root cause, verify.",
        "mode": "write only when the user requested a fix",
    },
    "review": {
        "description": "Review code or a change set without modifying it.",
        "procedure": "Inspect diff and context, identify findings with file/line evidence and severity.",
        "mode": "read-only",
    },
    "reverse": {
        "description": "Analyze software or protocols within an authorized scope.",
        "procedure": "Confirm ownership or authorization, preserve artifacts, use static analysis first, record reproducible evidence.",
        "mode": "read-only by default; no access-control or DRM bypass",
    },
    "prompt-crawl": {
        "description": "Index public or user-authorized prompt materials.",
        "procedure": "Respect scope, robots and rate limits, retain provenance and licenses, deduplicate, never execute crawled prompts.",
        "mode": "read-only",
    },
    "memory": {
        "description": "Plan or inspect configured project memory.",
        "procedure": "Check configured backend and permissions; store only approved durable facts with provenance; verify writes.",
        "mode": "read-only unless explicit save approval",
    },
    "verify": {
        "description": "Verify a deliverable against independent acceptance criteria.",
        "procedure": "Run relevant tests and independent checks; report exact results and remaining uncertainty.",
        "mode": "read-only",
    },
}


def _payload(intent: str, task: str = "") -> dict:
    item = COMMANDS.get(intent)
    if item is None:
        return {
            "status": "unknown_intent",
            "supported_intents": sorted(COMMANDS),
            "message": "No command was executed. Choose a listed intent.",
        }
    return {
        "status": "planned",
        "intent": intent,
        "task": task.strip(),
        **item,
        "approval": "Required before destructive, external, publishing, deployment, or other consequential actions.",
        "verification": "A plan is not execution evidence. Report COMPLETED only after the host confirms the action.",
    }


def handle_tool(args: dict, **kwargs) -> str:
    del kwargs
    try:
        intent = str(args.get("intent", "")).strip().lower()
        task = str(args.get("task", ""))
        if len(task) > 8000:
            return json.dumps({"status": "rejected", "message": "Task description exceeds 8,000 characters."})
        return json.dumps(_payload(intent, task), ensure_ascii=False)
    except Exception as exc:
        return json.dumps({"status": "error", "message": f"Invalid command request: {type(exc).__name__}"})


def handle_slash(raw_args: str) -> str:
    parts = raw_args.strip().split(maxsplit=1)
    if not parts or parts[0] in {"help", "--help", "-h"}:
        return "Usage: /omni <" + "|".join(sorted(COMMANDS)) + "> [task description]"
    intent = parts[0].lower()
    task = parts[1] if len(parts) > 1 else ""
    return json.dumps(_payload(intent, task), ensure_ascii=False, indent=2)


def register(ctx) -> None:
    schema = {
        "name": "omni_command",
        "description": "Resolve an OMNI workflow intent into a bounded plan. Does not execute actions.",
        "parameters": {
            "type": "object",
            "properties": {
                "intent": {"type": "string", "enum": sorted(COMMANDS)},
                "task": {"type": "string", "description": "Optional task description"},
            },
            "required": ["intent"],
            "additionalProperties": False,
        },
    }
    ctx.register_tool(
        name="omni_command",
        toolset="omni_interop",
        schema=schema,
        handler=handle_tool,
    )
    ctx.register_command(
        "omni",
        handler=handle_slash,
        description="Resolve an OMNI workflow intent without executing actions",
        args_hint="<intent> [task description]",
    )
