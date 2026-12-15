---
name: fbx-eval
description: "Use to evaluate a skill, prompt or coding workflow against a baseline on matched tasks. Design controlled comparisons, score evidence and report whether improvements justify their cost."
---

# Evaluate a workflow

Define the decision before seeing results. Choose one primary outcome (for example, tasks passing all essential behavior checks), unacceptable regressions and cost measures such as time, tool calls or human corrections. An evaluation plan alone does not authorize paid runs, live actions or delegation.

## Prepare matched trials

- Choose a representative task, a failure-prone task and a trivial control that exposes excessive process. Include an unseen case when tuning. Define observable pass conditions and critical failures in advance. Keep the rubric and reference answer outside the agent's context.
- Pin starting revision, model settings, allowed tools, fixture data, time and token budget. Change only the skill or workflow under test. Verify that the baseline cannot discover the candidate implicitly and that the candidate actually loads. If testing discovery, count missed triggers separately.
- Use fresh isolated copies and sessions. Alternate arm order across repeated pairs. Record the prompt, configuration, actual invocation, output, diffs, raw checks, costs and interruptions. Do not share one run's diagnosis with the next.

## Score independently

Run identical checks on both outputs. For subjective comparisons conceal arm names, randomize presentation and use a predefined rubric. Record disagreements. A critical failure overrides cosmetic gains. Separate an agent failure from an invalid harness run. Keep all attempts visible and label unavailable evidence unverified.

For each task show baseline and candidate outcomes, paired wins, ties and losses, excluded pairs with reasons, and cost differences. Do not count two unverified runs as a tie. Describe counterexamples and confounders. A single pair is a smoke test. Avoid broad claims from small samples.

Example: compare a stale-search fix using identical deferred responses. Score late success, late failure, loading state and repeated queries independently. Require all four for a task pass. If the candidate wins only by ignoring a failing assertion, reject it.

If execution is unavailable, deliver a runnable trial design and mark results unmeasured. Never turn a proposed comparison into a score.
