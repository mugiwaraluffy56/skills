---
name: fbx
description: "Use for FBX (Feature, Behavior, Experience) software engineering requests or end-to-end changes where behavior and consumer experience need to be designed and verified together. Applies to UI, APIs, workers and infrastructure. Honor spec-only and review-only requests."
---

# FBX

Work in order. Settle the outcome, walk the behavior, then specify the experience **before** choosing an implementation. Carry the same checks through delivery. Use the project's tools and permissions. No framework setup required.

## Route by the task

Check the host's available skills. Automatically load only the installed specialist instructions that resolve a concrete need, using the host's skill mechanism. Start with the closest match and add another only when the work reaches that decision. Skip routing for trivial edits. The user's scope always governs. Never install dependencies, invoke yourself recursively or delegate just because a skill is available.

| Need | Specialist |
| --- | --- |
| Compare upstream implementations or licenses | `fbx-research` |
| Clarify scope or reproduce an unexplained failure | `fbx-define` or `fbx-investigate` |
| Design transitions, consumer feedback or ownership | `fbx-behave`, `fbx-feel` or `fbx-architect` |
| Split dependent work or coordinate reviews | `fbx-orchestrate` |
| Preserve behavior while simplifying code | `fbx-refactor` |
| Measure performance or compare rendered states | `fbx-benchmark` or `fbx-parity` |
| Find regressions, verify known requirements or improve a working flow | `fbx-inspect`, `fbx-verify` or `fbx-polish` |
| Manage a requested release stage or evaluate a workflow | `fbx-ship` or `fbx-eval` |

Carry forward the same outcome, constraints and observations. Avoid duplicate reports. For specialist-only requests, stop at the requested deliverable. If a skill is absent, use the relevant steps below directly and state any capability gap. Routing never grants permission for external actions.

## Start at the real entry point

Read the request, local instructions, closest analogous flow and relevant tests. Trace a caller to the authoritative result and back. Separate observed facts, explicit constraints and reversible assumptions. Resolve questions from the code first. Ask only about decisions that materially change the outcome or risk, with a recommended option. Continue independent work.

Respect the requested mode. For planning, return the proposed checks and stop. For review, reconstruct expectations from the request before inspecting the diff, report findings without edits. For authorized implementation, carry through verification. Never infer permission to deploy or touch live data.

Scale by consequence. A mechanical change needs one preserved invariant and its check. For ordinary work, keep a short list inline. For durable writes, money, cross-tenant effects or concurrent actors, trace ownership and failure boundaries explicitly. Reuse an existing issue or spec when present. Create no extra files by default.

## F · Feature

Classify the change. Name the actor, trigger, desired observable outcome and scope boundary. For a bug, capture expected versus reproduced behavior. For refactors, specify what must stay identical. For optimization, record a comparable baseline. Preserve accepted requirements and IDs. Separate suggestions from commitments.

## B · Behavior

Walk one successful path from the consumer's action through the state change to the returned result. For each consequential transition identify the owner, precondition, event, effect and observable result. Then choose the failure most likely to fool a passing happy-path test. Change the timing, actor, input or permission. Specify what must **never** happen, which state survives and how recovery ends.

For asynchronous work distinguish accepted, running, committed and acknowledged. Resolve late results, cancellation and conflicting retries where applicable. If an external effect is uncertain, reconcile it before replay. Do not promise exactly-once delivery without a mechanism and evidence.

## X · Experience

For each important behavior ask who notices, what they can tell, how long they wait, and what they can do next. Check the actual surface. Reuse product conventions.

- People using UI or CLI need truthful feedback, accessible controls, continuity and a way to recover.
- API, worker and infrastructure consumers need stable outcomes, actionable errors, bounded waiting and diagnosable recovery. Add no UI without a user need.
- For no observable impact, state the preserved invariant and why. Avoid invented requirements.

Separate acknowledgement from completion. Source any numerical budget from a requirement or baseline. Label proposed thresholds. Describe the measurement boundary, workload and environment. Leave subjective quality for human judgment when a proxy cannot decide it.

## Deliver and verify

For nontrivial work write one compact row per meaningful scenario. Use stable IDs only if useful. Example for cancelling dictation:

| Goal | Event and invariant | Experience | Check |
| --- | --- | --- | --- |
| F1 Keep the draft | B1 Cancel, then a final transcript arrives. No insertion or send. | X1 Draft and focus stay in the original composer. | Delay a fake response, cancel, deliver it, assert text, focus and zero sends. Check actual mic release separately. |

Use [worked examples](references/examples.md) only when recovery or measurement is unclear. Revisit F or B if X exposes an unresolved decision.

Build one observable outcome at a time. Start at the public interface where a consumer could notice the failure. Reproduce it or write one check and confirm it fails for the intended reason. Make the smallest complete change across the necessary layers, including safeguards. Rerun the check and nearby regressions before moving on. If the test stays green when the behavior is broken, change what it observes.

For unclear bugs, compare the failing case to a working control before editing. For multi-step work, ask whether stopping after the current change leaves existing callers in a safe state. Combine steps that must ship together.

Compare the final result to the original rows. Report failures first with reproduction, then concrete evidence and gaps. Mark each requirement **pass**, **fail** or **unverified**. State the revision and environment when relevant. A mock proves only the exercised boundary. Do not average away a failed requirement, silently loosen the target or claim independent review of your own work. Fix in-scope failures and recheck when authorized.
