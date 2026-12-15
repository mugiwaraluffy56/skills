---
name: fbx-benchmark
description: "Use to measure performance, compare implementations, investigate latency or cost, or optimize a hot path against an explicit baseline. Avoid unsupported speedup claims."
---

# Measure a change

Separate measurement from permission to optimize. Define the consumer-visible decision and primary metric first. Record the workload, success criterion, suspected constraint, cost or correctness guardrail and what improvement would justify the change. Use a project target or label any proposed threshold.

1. Identify start and end events. Specify inputs, data size, seed, concurrency, environment, runtime flags, source revisions and cache conditions. Measure first feedback and useful completion separately when relevant. Use local bounded workloads. Do not load remote systems without permission.
2. Establish a working baseline. Validate outputs, error counts and completed work. Run repeated unchanged trials to estimate noise. Separate warmups, warm runs and cold starts. Preserve raw samples and failures.
3. For authorized optimization, use a profile or counters to locate the bottleneck. Change one variable. Alternate order across matched baseline and candidate runs to limit drift. Repeat the identical correctness checks. If output or work differs, explain the mismatch before comparing speed.
4. Report sample counts, units, spread and median for each arm. For lower-is-better metrics use (baseline − candidate) / baseline for relative reduction, only for positive baselines. Never average percentiles or extrapolate tail behavior from a few samples. If variation obscures the result, call it inconclusive.
5. Check whether the gain survives the real caller and whether any resource cost moved elsewhere. Stop when the agreed target is met, available evidence runs out or further changes require a separate tradeoff.

Give the reproduction command and environment, observations, limitations and decision. A shorter response time caused by dropping requests fails the comparison.
