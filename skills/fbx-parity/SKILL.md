---
name: fbx-parity
description: "Use for visual parity, interaction fidelity or regression checks against a supplied design, screenshot, reference implementation or prior build. Compare matched states and verify corrections."
---

# Compare the same moment

Identify the reference, target, intended differences and states within scope. Use provided or authorized assets and test data. Ask for the missing reference if fidelity cannot otherwise be judged. Limit work to comparison unless edits are requested.

1. Capture both sides at matching viewport, device scale, zoom, theme, locale, fonts, data, scroll and motion settings. Wait for the same state, including font load. Freeze volatile timestamps or mask only named dynamic regions. Record unavoidable differences.
2. Compare overall geometry first, then component bounds, wrapping, typography, spacing, color and icons. Use an overlay or difference image when available. Report the affected state, exact region, expected versus observed dimensions and likely cause. Inspect layout rules before tuning individual pixels.
3. Exercise input and recovery separately. Check focus order, keyboard activation, narrow widths, pending, empty and failure states where supported. A static reference cannot establish timing or interactions. Mark those unknown unless another source defines them.
4. If authorized to fix, correct the shared cause with existing tokens and components. Recapture at the original settings and a second relevant viewport. Preserve accessibility and intentional product differences.

Return prioritized mismatches, paired capture references and outstanding unknowns. With only source access, offer code-level findings and label rendered parity unverified. Never claim a visual match from a build passing.
