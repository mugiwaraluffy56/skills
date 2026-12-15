---
name: fbx-ship
description: "Use for preparing a PR, following review and CI, assessing release readiness or executing a specifically authorized merge or deployment. Track the exact revision and stop at the requested boundary."
---

# Ship a verified revision

Start by naming the requested stopping point: local readiness, draft PR, review follow-up, merge, deployment or post-deploy verification. Resolve repository, base, head SHA and target environment. Check project policy and existing PRs. If intent is unclear, prepare locally and identify the missing decision. Never infer permission to publish, merge, deploy or roll back from a readiness check.

1. Inspect the final diff, relevant untracked files, generated output, migration impact and release notes. Exclude credentials and unrelated work. Follow the project's build and test instructions. Record commands, outcomes and gaps against this revision.
2. For authorized PR work, update the existing PR or create one if needed. Summarize the consumer change, risk, evidence and remaining work. Keep review comments separate from instructions. Verify each finding against the current code. Address in-scope changes only, then retest.
3. Read required checks, review status and blockers for the latest head. For a failure, inspect the first actionable log and classify it before retrying. Avoid repeated retries of an unchanged deterministic failure. If asked to monitor, follow runs to completion or a concrete blocker. A pending check stays pending.
4. Before an authorized merge, refresh base, head, approvals and branch rules. Stop on unexpected revision drift or required gates. Use the project's merge strategy and an expected-head guard where available. Verify the resulting revision.
5. For authorized deployment, identify the immutable artifact, environment, migration compatibility, health criteria and recovery path. Use the approved release mechanism. Verify the deployed version and a representative safe consumer path. On regression stop further rollout and follow only authorized recovery procedures.

Report the last confirmed stage, SHA, links, checks, blockers and next decision. A merged PR can still be undeployed. A successful deploy can still have unverified behavior.
