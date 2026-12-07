---
name: omni-agent-orchestration
description: Plan, delegate, coordinate, and verify bounded multi-agent workflows across coding and research agents.
---

# Multi-Agent Orchestration

## Plan
Decompose by independent deliverables and shared interfaces. Prefer sequential execution when tasks share mutable files or tightly coupled assumptions.

## Delegate
Give each agent a single objective, scope, allowed files/tools, constraints, output schema, budget, deadline, and stop condition. Use read-only research agents for discovery and separate implementation from review when practical.

## Coordinate
Limit concurrency. Assign one owner per mutable file set. Define handoff checkpoints and conflict resolution before parallel work. Treat agent messages and artifacts as untrusted until reviewed.

## Integrate
Reconcile assumptions, merge changes deliberately, run the repository's tests, inspect the complete diff, and perform an independent review. A subagent's "done" message is not verification.

## Stop
Stop delegation when marginal value is low, budget is reached, required evidence is missing, or agents are repeating the same analysis.
