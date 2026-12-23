# Diagnose component-driven interfaces

Treat the following as symptoms to investigate, not features to ban. A card, badge, icon or rounded control can be the correct choice when it has a clear job. Locate each issue in the actual render and explain its consequence before changing it.

| Symptom | Question and corrective decision |
| --- | --- |
| Cards inside cards; a border around every group | Does the inner boundary express a distinct scope or interaction? Try alignment and section spacing instead; retain boundaries that distinguish controls, selection or independent content. |
| Equal-width grids of unrelated fields | What must be read or edited together? Group by meaning and give each group a width appropriate to its content. |
| Every heading competes for attention | Can a scan distinguish the current decision from supporting detail? Reuse type roles and reserve high emphasis for the decisive information. |
| Disconnected full-width status and warning banners | Which object or action is affected? Put feedback near that object or action, unless it genuinely applies to the page or workspace. |
| Icons, pills and labels repeat identical information | Does removing one make an action, status or destination ambiguous? Remove duplication, not useful recognition or accessibility labels. |
| Identical emphasis on every button | Which action is the next safe step? Establish state-dependent primary, secondary and destructive action roles. |
| Arbitrary whitespace, corners, colors or sizes | Which product token or surface role should govern the choice? Align with neighboring flows and justify exceptions. |
| Everything is muted or uses accent colors | What needs contrast and what is genuinely secondary? Restore legibility, then reserve emphasis for meaning. |
| Generic placeholder copy, eyebrow labels or invented metrics | What does the person need to know to act? Replace with accurate product language or remove; never fabricate data to fill space. |
| A polished hero, decorative effects or cards crowd out the workspace | What must stay visible during the frequent task? Give the real content and controls priority; retain decorative treatment only where it serves this product and context. |

Do not swap one default template for another. A consistent standard form or native component may be the best solution. Avoid imposing novelty or stripping useful information to make a screen appear custom. For an interface with good behavior but weak composition, change the relationship among its elements before changing the entire design system.
