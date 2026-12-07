# Persistent Knowledge Protocol

## Purpose

Maintain compact project state across sessions without treating summaries as a source of truth. The source files, user decisions, and current system state remain authoritative.

## State record

Use [PROJECT-STATE.template.md](../templates/PROJECT-STATE.template.md). Keep only information that changes future decisions:

- stable project objective and non-goals
- confirmed architecture and interfaces
- user-approved decisions with date and source
- hard constraints and explicit preferences
- current milestone, verified progress, and open blockers
- next actions and responsible party
- evidence links and last-verified date

## Evidence labels

- **CONFIRMED** — directly observed in a current source or explicitly approved by the user.
- **REPORTED** — stated by a person but not independently verified.
- **INFERRED** — derived from evidence; include the reasoning.
- **UNKNOWN** — not established.
- **SUPERSEDED** — retained only when needed to explain a decision history.

Every time-sensitive fact needs a verification date. Never upgrade REPORTED or INFERRED to CONFIRMED during summarization.

## Compaction procedure

1. Preserve goals, constraints, decisions, approvals, identifiers, failure evidence, and unresolved questions.
2. Remove repeated conversation, stale plans, and outputs that can be regenerated.
3. Keep exact paths, API contracts, version identifiers, and error messages when operationally necessary.
4. Link to source material instead of copying large content.
5. Record what was omitted if omission could change a later decision.
6. Re-check the source before consequential action; memory is a navigation aid, not authorization.

## Privacy and retention

Do not store passwords, API keys, access tokens, recovery codes, payment credentials, or unnecessary sensitive personal data. Store the minimum state needed for the task. Respect user requests to correct or stop using remembered details. Never infer consent to retain data from a file upload or ordinary conversation.

## Update discipline

Append a dated decision only after it is confirmed. Mark older decisions SUPERSEDED rather than silently rewriting history. A compact state is useful only if another operator can distinguish fact, report, inference, and unknown.
