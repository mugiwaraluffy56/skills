---
name: fbx-orchestrate
description: "Split features into independently testable PRs, coordinate authorized parallel work or arrange independent reviews. Default to an inline plan."
---

# Split by observable outcomes

Read the accepted criteria and current interfaces. Preserve IDs. For a review alone skip planning.

1. Start with one useful consumer action. Keep safeguards and relevant failure handling with it. Prefer a single PR when that safely covers the request.
2. For each additional slice state its outcome, proof, failure case and blocking IDs. Explain which missing state or contract makes a blocker necessary. Shared files alone indicate a coordination risk.
3. Check every intermediate rollout for old clients and pending work. Delay destructive cleanup until compatibility is proven. Resolve cycles by combining coupled work or extracting a stable contract.
4. Map each criterion to an owner slice. Identify what can start now and which tasks are independent.

For planning requests stop here. Only for requested execution or independent review, read [coordination](references/coordination.md). Follow host permissions. Never publish, assign, delegate or share code with another provider implicitly.

For implementation, carry each requested outcome through integration. Keep a removal or migration attached to the slice that takes ownership, or name the dependent cleanup slice explicitly. Reconcile the combined result against the full request after each handoff. Continue with ready work when another slice is blocked. Report a partial stack as partial.
