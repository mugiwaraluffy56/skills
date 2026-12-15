---
name: fbx-investigate
description: "Use for runtime traces, unexplained bugs, flaky tests or regressions when the cause is unclear. Reproduce the symptom, distinguish competing explanations and verify the cause. Apply a fix only when requested."
---

# Diagnose a failure

Respect the requested scope. For diagnosis alone, keep the worktree unchanged. Use isolated fixtures and sanitized inputs. Avoid live writes, real customer data and external side effects.

## Get a reliable signal

Start with the caller's actual complaint. Record the input, expected result, observation, environment and a way to repeat it. Run one nearby case that should succeed. Distinguish a broken setup from a product failure.

Save the original case. Remove one variable at a time until the smallest case still produces the same failure. For a race, control event order with deferred responses or a test clock. For an intermittent bug, record attempts and failures under comparable conditions. A lucky rerun settles nothing.

## Reconstruct runtime events

For distributed failures, correlate the request, logical operation and individual attempts. Follow one trace across queues, workers, persistence and the client. Record service, build, event, evidence location and any missing span. Distinguish producer timestamps from ingestion order. Prefer causal links over comparisons between unsynchronized clocks.

Find the last confirmed durable effect and the first inconsistent observation. Compare with a healthy trace. Sampling or a missing log cannot prove an operation never happened. Without access, identify the smallest sanitized trace or counter that could separate the competing causes.

## Find the first wrong result

Trace the failing and working cases together. At the first divergence, state a plausible cause and the strongest alternative. Pick the cheapest observation where they predict different outcomes. Run it and discard explanations the evidence rules out. Repeat only while uncertainty matters.

Example: a retry creates two invoices. Count requests arriving at the server and effects recorded by the provider for one operation ID. One request with two effects points inside the processing path. Two requests still leave a second question. Why could both commit?

If reproduction is blocked, give the exact missing condition and the next discriminating check. Label any likely cause as a hypothesis. Never invent a passing run.

## Close the loop

For diagnosis only, return the reproduction, evidence, confidence and smallest proposed correction. Stop there.

When asked to fix, capture the failure through the closest public interface that exposes it. Confirm the test fails for the intended reason. Correct the cause, then rerun the reduced case, original scenario and working control. Remove your temporary instrumentation. Report what changed and any behavior still untested.
