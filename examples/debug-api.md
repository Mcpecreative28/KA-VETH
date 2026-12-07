# Example: Debug a failing API

**Task:** A PATCH endpoint returns HTTP 200 but does not persist the updated display name.

**Route:** Master → Software Engineering playbook → API debugging / persistence specialist.

**Good execution pattern:**
1. Reproduce the failure with a minimal request and record the database state before and after.
2. Trace the request from validation through authorization, domain logic, persistence, and response serialization.
3. Identify the first boundary where the expected value is lost.
4. Write a regression test that fails before the fix.
5. Correct the owning layer; avoid patching the response serializer to disguise missing persistence.
6. Run targeted tests and relevant integration checks.
7. Verify the persisted value with an independent read.

**Output contract:** Root cause, changed files, regression test, test results, remaining risks.

**Reject:** Claiming a fix from HTTP 200 alone; changing the test to accept the wrong state; inventing database evidence.
