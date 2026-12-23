# Establish visual intent

A settings page can be fully functional yet feel like a collection of components: a status banner above a card containing unrelated fields, with equal emphasis on every label and action. Start by deciding what the person needs to understand and do, then design the page around that decision.

## Compose before decorating

- Inspect neighboring screens, tokens, component variants and product terminology. Identify the product's recurring visual decisions (type, density, surface roles, accent, navigation) before changing them. Use external references for a specific principle, not a recognizable copy.
- Establish the page's dominant reading path. Group information by what people need together, not by which components happen to exist. Give a section a boundary only when it clarifies scope, selection, scrolling or interaction.
- Choose column widths by the content: constrain readable prose, allow code and long identifiers room, align comparable fields, and give editing surfaces space. A balanced-looking grid is not a reason to separate related information.
- Separate the page title, decision-critical values, section headings, labels, help and metadata using a small set of existing type roles. Use weight, size and contrast to create hierarchy; avoid making ordinary text low contrast simply to elevate everything else.
- Establish shared alignment axes and use the product's spacing scale. Keep label-to-value and related controls closer than unrelated sections. Examine optical alignment of icon artwork, text baselines and button contents at actual size. Make exceptions deliberately rather than introducing arbitrary one-off values.
- Assign surfaces distinct jobs: workspace background, grouped content, interactive controls and overlays. Prefer the least visual treatment that communicates the distinction. Radius, borders, shadows and elevation should follow the same design language.
- Give emphasis to the primary action for the current state, not every action on a page. Keep secondary and destructive actions identifiable, and reserve state colors for meaning where the product uses them. Pair color with readable labels or other cues.

## Preserve character and clarity

Avoid imposing a monochrome, minimalist, maximalist or high-density treatment across every product. Identify which existing choices communicate its identity, and retain or strengthen them. Distinctiveness should come from the product's purpose, content and interaction, not an arbitrary decorative motif. Use existing illustrations or icon conventions only where they support recognition or the task.

Example: in an environment editor, put repository identity and readiness where they inform the next action. Keep repository verification beside the relevant fields unless its effect is global. Let a build script occupy a suitable editing surface. Distinguish saving configuration from rebuilding a snapshot and launching a session. Do not hide a blocking error or remove field-level instructions to achieve a cleaner screenshot.

When a component's default styling is inconsistent with these decisions, use existing variants or improve its composition first. Introduce a reusable variant only if the need recurs or represents a genuine design-system role. Preserve semantics, focus, accessible names and interaction states.
