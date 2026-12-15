---
name: fbx-refactor
description: "Simplify internal structure or retire a legacy interface while preserving observable behavior."
---

# Preserve the contract

Name the maintenance cost and identify direct callers, persisted data and external clients. Keep unrelated fixes separate.

1. Capture success and a discriminating failure at the public boundary. Include ordering, errors and durable effects. Record pre-existing failures.
2. Sketch a smaller interface or owner. Prefer removing a redundant path over adding an abstraction.
3. Make one reversible change and rerun the checks. Compare pure functions on identical inputs. For writes, compare recorded intentions in isolation rather than executing twice.
4. Migrate callers before deleting old paths. Check compatibility with queued jobs and older clients. If results diverge, isolate the last change.
5. Run integration checks and inspect the diff. Report what became simpler, evidence of preserved behavior and outstanding compatibility work.
