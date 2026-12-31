---
name: fbx-feel
description: "Specify how a person, service or operator experiences an agreed behavior. Define feedback, waiting and recovery without editing."
---

# Specify the consumer experience

Inspect the actual consumer and nearest precedent. For each important state identify what changed, what the consumer knows and what they can do next. Preserve existing IDs.

- **UI** Check affected components, pending versus active feedback, keyboard focus, accessibility, reduced motion and draft continuity.
- **API, SDK or CLI** Trace a real caller. Check machine-readable results, compatibility, actionable errors and safe retry signals.
- **Agents** For interrupted work, steering or approvals, use [agent handoffs](references/handoffs.md).
- **Background work** Identify how operators distinguish progress, uncertain outcomes and terminal failure through existing surfaces. Keep payloads private.

Give each material expectation an observation method. Separate acknowledgement from completion and name the measurement endpoints. Source budgets or label proposals. Flag judgments requiring user testing. If no experience changes, state the preserved contract and stop.

## Trace a failure across surfaces

Follow one rejection from its source through every renderer and announcement. Give the user one recovery point per failure. In chat, retain unsent input at the composer. Attach an interrupted response to the affected turn. Keep provider diagnostics out of generated prose. Distinguish an independent service outage from the individual failure. Check retry, dismissal, late events and reconnect for duplicate notices or lost input.
