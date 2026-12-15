---
name: slice
description: "Use when asked to split a feature, spec or issue into independently testable PRs or tickets, identify real dependencies, or find the smallest safe first change. Plan only."
---

# Split work by observable outcomes

Read the request and any accepted criteria. Inspect the closest existing flow, its callers and tests when available. Preserve requirement IDs. Label missing context. Return an inline plan by default. Do not implement, publish tickets or assign people without an explicit request.

## Find the first useful change

Start with one actor completing one useful action. Follow it through the components that must change together. Include the failure that would make this first change unsafe to ship. If one PR can safely deliver the whole request and verify it, recommend one.

For larger changes, choose a first step that resolves the most consequential unknown while remaining independently checkable. Separate a research question only when its answer changes later work. Give it a decision and a stopping condition.

## Prove the boundaries

- Give each slice an outcome, a demonstrable check and a meaningful failure case. Keep access controls and safeguards with the capability they protect.
- Add a dependency only when removing the predecessor would make delivery or verification impossible. Name the missing contract or state. Flag overlapping files separately from blockers.
- Check each intermediate state. Can old and new clients coexist? What happens if rollout stops here? Keep destructive cleanup behind evidence that old readers and writers are gone.
- Walk the plan from a clean start. Resolve cycles by combining coupled work or extracting a smaller shared contract. Map each accepted criterion to an owner slice and flag omissions. Keep optional scope separate.

Return a short ordered list. For each item show ID, outcome, proof, and blocking IDs with reasons. Mark what can start now and call out genuine parallel work. Skip empty fields.

Example: for resumable exports, first let an authorized caller resume one interrupted export and reject a mismatched owner. A progress view and a CLI resume command can then use the same stable operation ID. Neither client requires the other.
