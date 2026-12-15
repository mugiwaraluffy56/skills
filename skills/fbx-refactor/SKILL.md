---
name: fbx-refactor
description: "Use to simplify code, change module boundaries, consolidate duplicated logic or retire legacy interfaces while preserving observable behavior. Keep feature changes separate."
---

# Refactor without changing the contract

Identify the maintenance problem and name what should get simpler for the next caller. Trace direct callers, implicit consumers such as persisted jobs and compatibility constraints. Preserve the existing public behavior unless the user explicitly requests a change.

1. Capture a baseline through the public interface. Cover an ordinary case and a discriminating failure. Include observable side effects, ordering, errors and resource use where relevant. Record pre-existing failures. Separate suspected bugs from the refactor.
2. Sketch the smaller interface or owner. Prefer deletion of an unnecessary branch over adding another abstraction. Explain which responsibility moves and which consumers remain unchanged.
3. Make the smallest reversible move. Run the characterization checks before further edits. For deterministic pure operations compare old and new outputs on the same inputs. For external writes use isolated fixtures and compare recorded intents to avoid double execution.
4. Migrate consumers incrementally. Preserve old formats while live readers, queued work or external clients may require them. Remove obsolete paths only when evidence supports removal and the scope permits it. If a check diverges, isolate the last change before proceeding.
5. Re-run the original checks and relevant integration tests. Inspect the diff for accidental API changes and unrelated churn. Report evidence of preserved behavior, what became simpler and any remaining compatibility obligation.

Example: merging two retry helpers can silently change whether cancellation is retryable. Check the sequence of attempted calls and the returned error, even if the final success test is green.
