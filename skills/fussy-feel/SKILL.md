---
name: fussy-feel
description: "Use to specify the Experience part of FBX for a person, developer, service or operator. Covers UI feedback, latency, accessibility, API ergonomics and recovery without assuming a screen or requesting implementation."
---

# Describe what the consumer can tell and do

Find the real consumer and the closest working precedent. Inspect a call site, interaction or trace. Map each material behavior to what the consumer can observe while waiting, on completion and after failure. Preserve accepted IDs. If a state has no observable impact, justify that briefly and stop.

Select only the relevant surface.

- **UI** Identify affected components, pending versus active states, keyboard and focus behavior, assistive feedback, motion preferences and draft continuity. Explain how to exit or recover without losing work. Check narrow screens where relevant.
- **CLI, API or SDK** Follow an actual caller. Check stable output, exit status or error code, compatibility, whether retry is safe and how the caller acts without parsing prose. Keep diagnostics separate from machine output.
- **Jobs and infrastructure** Ask what callers can learn during partial progress, how an operator can correlate an attempt without confidential payloads, and whether recovery requires manual intervention. Use existing surfaces. Creating a dashboard is a separate scope decision.

Turn vague adjectives into observations. Split input-to-acknowledgement from input-to-useful-result. Define start, end, environment and workload, including cold/warm conditions and failed attempts where relevant. Use agreed targets or measure a baseline first. Label proposals. A single run cannot establish a tail percentile.

Return only the important experience checks, each linked to a behavior, its observation method and any unresolved judgment. Separate measurable facts from what requires user testing. Stop before editing.

Example: For a timed-out job, the caller can distinguish “still reconciling” from “safe to retry” using the existing status response. Exercise both states through the real client and verify the caller's next action. No visual component is necessary.
