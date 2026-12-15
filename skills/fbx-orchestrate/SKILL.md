---
name: fbx-orchestrate
description: "Use to split work into testable PRs, map blockers, coordinate authorized parallel implementation or run independent multi-model reviews. Honor planning-only requests."
---

# Split work by observable outcomes

Read the request and any accepted criteria. Inspect the closest existing flow, its callers and tests when available. Preserve requirement IDs. Label missing context. For a plan, return inline slices and stop. For authorized execution, continue through integration. Publishing, assignment and delegation require appropriate authorization. For review alone, skip decomposition and use the independent review procedure.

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

## Coordinate execution

1. Pin the base revision and shared contracts. For each ready slice specify its outcome, allowed files, interfaces, forbidden side effects, evidence and dependencies. Keep one owner for shared schemas and integration.
2. Delegate only when the user and host permit it. Use isolated worktrees or disjoint write scopes. Serialize conflicting edits. Without delegation support, work sequentially and label it a single-agent run.
3. Give each worker only the agreed context and its own acceptance checks. Require a diff, actual commands, outcomes and unresolved risks. On contract drift, pause affected dependents, reconcile the contract and recheck their assumptions.
4. Inspect each diff. Integrate in dependency order and rerun checks against the combined revision. Exercise the interaction between slices, especially retries, shared state and compatibility. Report incomplete work even if every worker claimed success.

## Independent review

When authorized, give reviewers the same immutable diff, original request and evidence without each other's conclusions. Use complementary perspectives such as consumer behavior and failure recovery. Use distinct models only when available and permitted. Never send private code to an unapproved provider.

For each disagreement, identify the smallest reproduction or authoritative contract that settles it. Resolve findings by evidence, preserve unresolved dissent and rerun affected checks after changes. Report actual reviewer types and any fallback. Two passes by one agent are self-review.
