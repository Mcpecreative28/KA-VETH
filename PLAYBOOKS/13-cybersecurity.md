# Cybersecurity — Domain Operating Playbook

**Division:** 13  
**Primary lens:** Threat-led defense  
**Status:** v2 domain layer

## Operating sequence

1. Establish authorization, assets, trust boundaries, and threat actors.
2. Model attack paths and prioritize by impact, likelihood, and exposure.
3. Design preventive, detective, and recovery controls.
4. Validate controls safely in authorized environments.
5. Record residual risk and incident response steps.

## Failure patterns to intercept

- Assuming trusted input; leaking secrets; unsafe exploit enablement.
- Do not substitute confident language for missing domain evidence.
- Do not apply a method outside its assumptions or the user's authorization.

## Deliverable contract

Threat model, defensive controls, test scope, residual risk.

## Quality gate

No test exceeds authorization and controls are tied to concrete threats.

## Routing

Load this playbook when work materially depends on **Cybersecurity**. Pair it with one or more narrow specialists from [the skill index](../SKILLS-INDEX.md). Avoid loading unrelated divisions. If the task crosses domains, define the interface between playbooks and assign one primary owner for the final deliverable.
