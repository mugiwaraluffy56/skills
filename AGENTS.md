# skills

This repository is a collection of independently installable coding agent skills. FBX is one workflow in the collection. Edit shared instructions here. Keep `CLAUDE.md` as a relative symlink to `AGENTS.md`.

## Start with Markdown

Each skill should teach a decision or technique the agent might otherwise miss. Start with a concrete failure case.

Every skill starts as Markdown. Every additional script must solve a demonstrated problem.

Keep the trigger, scope and essential decisions in `SKILL.md`. Link detailed examples and optional procedures from the step that needs them. Before adding code, reproduce a failure that instructions cannot reliably prevent. Document the failure, explain why an existing check cannot catch it and add a regression test. Keep judgment calls with the agent.

## Choose the right file

- Start with the affected `skills/<name>/SKILL.md`. Read [authoring](docs/authoring.md) and the [glossary](GLOSSARY.md) before changing a skill.
- For changes to the FBX workflow, check that `fbx` and the affected focused skills agree. Keep each usable on its own.
- Keep examples, templates and helpers inside the skill that uses them. Installed skills cannot rely on sibling folders or repository tooling.
- Add or import a skill only when requested. Link each skill once in the README. Keep plugin discovery automatic.

## Write for the agent doing the work

Start with a realistic request. Identify the decision the agent might get wrong and give it a way to check the result. For the FBX workflow, cover three questions.

1. **Feature.** State the outcome and scope. Preserve the distinction between planning, reviewing and editing.
2. **Behavior.** Show what changes, what must stay true and which failure could slip past a happy-path test.
3. **Experience.** Name the person or system affected. For a worker or API, consider what the caller knows and whether it can safely retry.

Keep simple changes short. Prefer a concrete example over another checklist. Separate measured results from proposed targets.

## Verify the change

Use Node.js 22.20+ and Python 3.10+. Run `npm ci` after checkout or lockfile changes, then `npm run check`.

For skill changes, try a relevant [evaluation scenario](docs/evals.md) in a disposable project. Install the affected skill alone to catch hidden dependencies.

```sh
npx skills@latest add /absolute/path/to/skills --list
npx skills@latest add /absolute/path/to/skills --skill fbx
```

Replace `fbx` with the skill under test. Report what ran, what failed and what remains unverified. Distinguish installation checks from an actual agent run.

## Prepare a release

Read [publishing](docs/publishing.md) before changing installation, plugin metadata or release tooling. Include a changeset for user-visible changes. Push, publish or modify an existing agent installation only when the user requests it.
