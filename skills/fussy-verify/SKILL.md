---
name: fussy-verify
description: "Use to verify a delivered change against FBX requirements, a spec or acceptance checks. Run safe tests, reconcile coverage, and separate failures from missing evidence. Includes an optional offline report checker."
---

# Verify the promise

Start with the original request, accepted decisions, existing constraints and target revision. Keep the agreed scope fixed. If the request is ambiguous, isolate that uncertainty. Do not derive the expected result solely from the implementation. Do not edit product code during a verification-only request.

1. Preserve existing IDs. For each required outcome (F), behavior (B) and applicable experience (X), record the smallest observation that would refute it. Connect each to an evidence source at the right boundary. For a change without consumer impact, state why X is inapplicable.
2. Inspect the final diff and run the nearest discriminating checks. Exercise at least one realistic failure for risky changes. Observe durable effects independently of success messages. Confirm a regression check would detect the old behavior using a safe fixture or an earlier failure where feasible.
3. Verify the consumer's experience through the relevant interface. Distinguish visible feedback from completed work. Specify measurement endpoints, sample size, environment and baseline before claiming performance changes. Leave subjective judgments open when appropriate.
4. Use authorized isolated environments. Never cause live effects just to collect proof. Record the command or steps, expected and actual result, environment, revision and limitations. Sanitize sensitive output. A mock cannot establish live compatibility. Recheck affected evidence after edits.
5. Return failures first, then gaps, then verified scope. Mark each ID pass, fail or unverified. Any failure blocks acceptance. Missing, stale or mismatched evidence leaves a gap. Do not award partial credit as success. Identify self-review honestly.

## Optional automated coverage check

For handoffs with many checks, use [the report checker](scripts/check.py) with Python 3.10+ and local JSON files. Ordinary reviews need no files. Freeze the requirements before building, use the same revision identifier as the tested snapshot, and keep one observation per ID. Use distinct IDs if multiple environments are required.

Example requirements:

```json
{
  "F1": {"expect": "The job resumes", "via": "integration"},
  "B1": {"expect": "No duplicate writes", "via": "integration"},
  "X1": {"expect": "Caller sees retry status", "via": "client"}
}
```

Example report with a deliberate gap:

```json
{
  "revision": "abc123",
  "results": {
    "F1": {"status": "pass", "via": "integration", "evidence": "restart test resumed job 7"},
    "B1": {"status": "fail", "via": "integration", "evidence": "race test recorded two writes for job 7"}
  }
}
```

Run `python3 <installed-skill-dir>/scripts/check.py requirements.json report.json --revision abc123`. Set the revision from the actual target, independently of the report. Expect B1 to fail and X1 to be missing in this example. Exit 0 means complete reported coverage, 1 means gaps or failures, 2 means invalid input. The script checks bookkeeping only. Inspect the underlying evidence before declaring a pass.
