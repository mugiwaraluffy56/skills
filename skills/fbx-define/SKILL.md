---
name: fbx-define
description: "Use to scope a feature, bug, refactor or optimization before coding, especially a vague idea or disputed requirement. Produce the Feature part of FBX with observable acceptance criteria. Stop before implementation."
---

# Define the outcome

1. Identify the entry point and the consumer who needs something to change. Inspect the nearest supported flow, its caller, tests and relevant docs. Distinguish observed behavior from intent. If the repo is unavailable, label the missing facts.
2. Classify the work. For a bug, give a minimal reproduction and expected result. For a refactor, name the public behavior to preserve. For performance, define the workload, baseline and metric. For a feature, start with the consumer's current workaround and desired result.
3. Trace the narrowest complete journey. Which component owns the result? Which roles, clients or providers would change the answer? Check capabilities before claiming support. Verify external limits against authoritative sources when needed and accessible.
4. Split essential, deferred and excluded work using the original request. Challenge scope with one counterexample. Could a team deliver everything listed and still leave the user's problem unsolved? Could an existing capability already solve it?
5. Give each distinct outcome a stable ID when several must travel together. Preserve prior IDs. Pair each with an observable proof and the boundary where it can be checked. Reject file creation or a green build as the sole criterion for a user outcome.

If two plausible interpretations lead to different products, ask the question that separates them first. Explain the effect of each answer and recommend one. If the uncertainty is technical, prefer a small, reversible experiment with a stated decision rule when authorized. Keep speculative choices out of acceptance criteria.

Return the smallest usable brief, inline unless asked to save it. Include outcome, boundaries, acceptance checks and any unresolved product decision with a recommended choice. Resolve routine implementation choices from the repository. Never invent a mandatory limit. Stop before code changes.

Example: “Add voice” could mean dictation or a live conversation. Determine which from context or ask. For dictation, F1 might require editable text in the intended draft, with sending left under user control. A working transcription endpoint alone cannot establish F1.
