# Authoring

Use one self-contained skill for each distinct task. The main workflow must operate with no sibling skills installed. Keep routing descriptions specific so a review request cannot accidentally trigger implementation.

## Decide what belongs in the skill

Start with a request the current collection mishandles. Identify the smallest decision that fixes it. Improve the existing owner before adding another trigger. Keep input, stopping condition and the observable result in the entry point. Put optional detail behind a relative link. A safety condition belongs before the action it governs.

Every skill starts as Markdown. A script needs a reproducible problem and a deterministic answer. For instance, a long report can omit a required ID. Set comparison reliably finds that omission. The same comparison cannot judge whether the attached evidence is convincing. Check existing validators first. Include the failing case and a nearby valid case with any tooling change.

For instruction changes, compare the same prompt with the previous version and without the skill. Use fresh sessions and a rubric the worker cannot see. Report ties and regressions. See [behavioral trials](behavioral-trials.md).

## Format

`SKILL.md` begins with YAML frontmatter containing:

- `name`: 1–64 lowercase letters, digits, and single hyphens; must match the directory name. No leading, trailing, or consecutive hyphens.
- `description`: a nonempty string of at most 1,024 characters describing what the skill does **and when to use it**.

After the closing frontmatter delimiter, write the actual instructions. Keep instructions focused. Link to supporting material rather than embedding everything in the entry point.

Optional directories inside a skill:

| Directory | Purpose |
| --- | --- |
| `references/` | Supporting documentation loaded only when needed |
| `scripts/` | Helpers the skill explicitly invokes |
| `assets/` | Templates and other resources |

Create those folders only when needed. Keep all dependencies inside the skill directory: installing one skill must not depend on sibling skills or repository-level tooling. Document required tools, network access, permissions, and potentially destructive operations. Never include credentials.

## Layout decision

Use a flat `skills/<name>/SKILL.md` layout. Both the skills CLI and Claude Code's default plugin discovery support it without maintaining a second list of skills. Do not add a root `SKILL.md`, which would turn the entire repository into a skill.

## Check

Run `npm ci` once, then `npm run check` with Python 3.10+ installed. Validation checks repository metadata, flat layout, frontmatter, unique names, README discovery and links. Tests cover Node tooling and both optional Python validators. Inside skills, symlinks are rejected for portable distribution. Edit the shared instructions in the root `AGENTS.md`. Keep `CLAUDE.md` as a relative symlink to `AGENTS.md`. Use [the evaluation scenarios](evals.md) to test behavior separately.

Before publishing a skill, test it in a disposable consumer project using the installation commands in the README. Verify discovery, invocation, linked resources, and any helpers on the agents you claim to support.

Specification: <https://agentskills.io/specification>
