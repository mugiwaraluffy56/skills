---
name: fbx-craft
description: "Design, audit or implement product UI, including settings, forms, chat, editors and consoles. Use for control choice, hierarchy, interaction states and rendered quality."
---

# Design for repeated work

Start with a task someone repeats, such as triaging failed runs while other runs stream updates. For an audit, report findings without editing. For a plan, describe the proposed flow and checks. Implement only within the requested scope.

1. **Feature.** Walk the current path or its nearest precedent. Name the decision, the information needed together and the next action. Inventory capabilities and permission boundaries to preserve. Inspect shared components, tokens and layout conventions before choosing a pattern.
2. **Behavior.** Trace selection, navigation, pending actions and failure recovery. Decide what stays anchored when data changes. For example, keep the selected run by ID through a resort. If it disappears, make that explicit before allowing another action. For live data or keyboard workflows, use [interaction guidance](references/interaction-design.md).
3. **Experience.** Put the evidence for the frequent decision where people scan. Keep common actions reachable and group occasional ones contextually. Use [density guidance](references/information-density.md) for competing fields and [workspace layouts](references/workspace-layouts.md) when navigation or panels compete for space.

Reuse the product's visual language. Establish hierarchy with alignment, spacing and type first. Remove redundant labels, containers and decoration one at a time. Restore anything whose removal obscures state, scope or how to act. Preserve legibility, contrast and usable targets.

## Match the interaction

For a default setting, inspect the control where people already make that choice. Compare grouping, terminology, keyboard behavior, unavailable choices and how overrides work. Reuse the shipped interaction when it fits. Save, reload and start a fresh task. Check that the default took effect and explicit choices still win.

Trace a single failure through field, page, notification and live announcements. Choose the surface nearest the recovery action. Remove duplicate messages and announcements. Confirm retry clears stale feedback without losing input or repeating the effect.

## Prove the workflow

Use browser tooling and safe fixtures to [exercise the rendered interface](references/visual-verification.md). Repeat the task across several items with keyboard and pointer. Inspect captures and observe focus, scroll and feedback during updates. Compare with the shipped precedent at narrow and wide widths in supported themes. Inspect spacing, hierarchy, alignment, clipping and state changes. Fix in-scope issues, then replay the workload and a neighboring flow. Inspect any evidence you send for readability and enough context to judge the result.

Report the observed difference, evidence and remaining tradeoff. If rendering is blocked, identify the missing check and mark usability unverified. A screenshot alone cannot establish interaction quality.
