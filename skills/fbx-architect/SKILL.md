---
name: fbx-architect
description: "Decide module boundaries, domain ownership, interface shape or migration strategy. Return a design before implementation."
---

# Choose the boundary

Trace a consumer action through current readers, writes and tests. Use local domain terms. Identify each disputed state's authoritative writer, durable representation, lifetime and transition guard.

1. State the invariant and sketch a public interface. Include caller-visible success, ambiguous outcomes and recovery.
2. Where a tradeoff exists, compare the smallest viable change and one alternative against the same failure, coupling, migration cost and operating constraints. Identify when the alternative wins.
3. Walk a partial failure and a mixed-version rollout. Specify who can reconcile, retry or roll back. Require evidence that old consumers are gone before destructive cleanup.

Return ownership, recommendation, affected paths and a test that could disprove the design. Record decisions or implement only when requested.
