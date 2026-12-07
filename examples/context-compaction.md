# Example: Compress long task context

**Task:** Continue a multi-step repository migration after a long tool-using session.

**Keep in the compact state:**
- Goal and explicit non-goals
- Repository, branch, and exact commit
- Files changed and current working state
- Decisions already made and why
- Tests run with actual results
- Open blockers and unresolved assumptions
- Approval status for external actions
- Next smallest verifiable action

**Remove or summarize:**
- Repeated logs already represented by a result
- Superseded plans
- Unrelated conversation
- Duplicate file excerpts
- Intermediate reasoning that does not affect the next action

**Verification:** A fresh agent should be able to continue correctly from the compact state without asking for already-known constraints or repeating completed work.

**Reject:** Dropping source references, failed test evidence, approval state, or constraints just to hit a token target.
