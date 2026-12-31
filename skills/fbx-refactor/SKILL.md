---
name: fbx-refactor
description: "Simplify internal structure or retire a legacy interface while preserving observable behavior."
---

# Preserve the contract

Pick one likely follow-up change. Trace which callers must understand the same rule. Include persisted data and external clients. Keep unrelated fixes separate.

1. Capture success and a discriminating failure at the public boundary. Include ordering, errors and durable effects. Record pre-existing failures.
2. Sketch a smaller interface or owner. Prefer removing a redundant path over adding an abstraction.
3. Make one reversible change and rerun the checks. Compare pure functions on identical inputs. For writes, replay the same inputs against isolated recording fakes. Compare ordered calls, arguments and errors. Never repeat live writes.
4. Migrate callers before deleting old paths. Check compatibility with queued jobs and older clients. If results diverge, isolate the last change.
5. Run integration checks and inspect the diff. Repeat the follow-up change on paper. Report which callers now avoid edits, what stayed compatible and what remains unverified. Fewer lines alone prove little.

## Prove retirement

For a replacement, inventory entry points, readers, writers, queued work, timers, flags and packaging before editing. Compare the new path with the actual reference implementation when one is specified. After cutover, search for remaining registrations and exercise a fresh start, existing data and a retry with the old owner absent. Preserve behavioral tests. Remove superseded internals and dependencies once safe.

If a live caller or pending migration requires overlap, name it, the exit condition and the check that permits deletion. Keep the replacement open until retirement is proven. A smaller diff or an installed dependency cannot establish ownership.
