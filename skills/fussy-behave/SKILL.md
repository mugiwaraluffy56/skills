---
name: fussy-behave
description: "Use for the Behavior part of FBX when mapping states, failure modes, concurrency, retries, cancellation or regression scenarios. Turn a feature or bug into testable rules without implementing it."
---

# Walk the transitions

Start from an agreed outcome or state the assumed outcome. Preserve its ID. Inspect callers, storage, side effects, guards and tests. Distinguish existing rules from proposed corrections. Work in the language of the system.

1. Write the smallest successful trace. Name the initial state, actor, event, authority allowed to change state, durable effect and visible result. Separate receipt from completion.
2. State an invariant that could catch a plausible wrong implementation. Identify the observation that would disprove it. For example, count external charges rather than successful HTTP responses.
3. At each irreversible boundary, move failure one step earlier and one step later. What is durable? Who can resume? When is replay unsafe? For concurrent work vary event order, ownership, stale messages and cancellation. For synchronous work focus on invalid input, permission and boundary values. Skip irrelevant permutations.
4. Follow failure to a terminal state or explicit recovery path. A timeout may leave the outcome unknown. If replay could duplicate an effect and no reconciliation is possible, expose the tradeoff and seek a consequential decision.
5. Keep the smallest set of scenarios that distinguishes different outcomes or risks. Use controlled clocks, barriers or fixtures for races. Avoid sleep-based assertions.

Return short rows with the parent outcome, scenario ID, given/when/then, forbidden effect and test seam. Include a minimal failing trace for an observed bug. Mark unresolved precedence rules. Stop at scenarios unless the request explicitly asks for test code.

Example: B2 under F1. Given an upload was cancelled, when its old completion arrives after a new upload starts, the new upload retains its progress. Deliver the two callbacks out of order and assert the current upload ID, progress and absence of a stale completion event.
