---
name: fbx
description: "Use for Feature, Behavior, Experience (FBX) requests or end-to-end software changes. Follow the requested scope from planning through verification."
---

# FBX

Read the request, project instructions, nearest caller and relevant tests. Start from observed behavior. Ask only about consequential choices the available evidence cannot settle. Keep a mechanical edit small. If it is one step in a larger request, return to the remaining work after checking it.

## Route by the task

Select the narrowest installed skill for the current decision. Load another only when the decision changes. Skip unavailable skills and use the steps below. Never install, delegate or publish implicitly.

| Task | Skill |
| --- | --- |
| Compare source implementations | `fbx-research` |
| Define scope / isolate a bug | `fbx-define` / `fbx-investigate` |
| Specify transitions / consumer feedback / ownership | `fbx-behave` / `fbx-feel` / `fbx-architect` |
| Split work or coordinate authorized reviewers | `fbx-orchestrate` |
| Preserve behavior while simplifying code | `fbx-refactor` |
| Improve performance or resource cost | `fbx-optimize` |
| Design or audit an information-rich workspace | `fbx-craft` |
| Measure performance / compare rendered states | `fbx-benchmark` / `fbx-parity` |
| Discover defects / check agreed requirements / improve a flow | `fbx-inspect` / `fbx-verify` / `fbx-polish` |
| Manage release stages / compare agent workflows | `fbx-ship` / `fbx-eval` |

The original request determines when work ends. For advice, planning or review alone, leave product code unchanged. During implementation, a focused skill returns its decision or findings to the parent task. Resume that task, fix in-scope failures and verify again. Honor explicit pauses and scope changes.

For several outcomes, track each requested behavior, removal and delivery step with its proof and next action. Keep this inline. After an interruption reconcile the list with the actual diff and running revision. A status question leaves unfinished work active unless the user changes direction.

## Follow each outcome

1. **Feature.** Name the consumer, intended result and scope boundary. Reuse accepted criteria. Distinguish assumptions from commitments.
2. **Behavior.** Trace success and the failure most likely to escape a test. Identify who owns the durable effect, what must never happen and how recovery ends. For asynchronous work distinguish acceptance, commit and acknowledgement. Reconcile uncertain effects before replay.
3. **Experience.** Describe what the person or caller knows, how long they wait and what they can do next. Separate feedback from completion. Use existing conventions and sourced targets. For internal work, state the preserved contract.

Keep checks inline unless a saved spec is requested. Consult [examples](references/examples.md) only for ambiguous recovery or measurement.

## Implement and review

Reproduce the problem at the consumer boundary. Keep each intermediate change safe. Repeat for every requested outcome.

- **Replacement.** Trace the existing owner and the proposed implementation. Migrate consumers and data, then retire obsolete writers, jobs and dependencies. Verify restart and replay. A new import with the old engine still active is a partial migration.
- **Interface.** Exercise the closest shipped interaction before choosing controls. Inspect the actual render under realistic data and a failure. Check for duplicate feedback across layers. Fix discrepancies and replay the flow.
- **Integration.** Review the combined diff against the request. Try a case that could fail despite passing unit tests. Fix findings and rerun affected checks on the final revision.

Before finishing, ask what you would do if the user said “keep going.” Do any remaining authorized work that advances the request. Diagnose failed attempts, try safe alternatives and finish independent steps. If blocked, identify the precise dependency and affected outcomes.

Report observed results and remaining gaps. Separate fixtures from live use, local work from published changes and build success from deployed behavior. Keep unmeasured claims unverified.
