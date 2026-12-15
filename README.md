# fussy

Coding agent skills for **Feature, Behavior, Experience** (FBX).

> Be fussy about voice input. I want to dictate a message, edit it, then send it myself.

A transcription endpoint can work perfectly while an old recording lands in the wrong conversation. Fussy asks the agent to follow the change all the way back to the person or system using it.

| Step | Question | Dictation example |
| --- | --- | --- |
| **F** · Feature | What should the consumer accomplish? | Dictate into the current draft. Only the user sends it. |
| **B** · Behavior | What happens when events arrive out of order? | After cancellation, even a late transcript cannot insert text or send a message. |
| **X** · Experience | What can the consumer tell and do next? | The draft and caret survive. The user can keep typing. |

**How to check it** · Hold a transcription response, cancel, type another word, then release the response. Check the text, caret and send count. Verify microphone release separately.

The same questions work without a UI. For a background job, check what a caller sees after an uncertain write and whether retrying can duplicate the effect. [See examples](skills/fussy/references/examples.md).

## Start with one skill

```bash
npx skills@latest add mugiwaraluffy56/skills --skill fussy
```

Choose your agent in the installer. Add `-g` for global availability. For a local checkout, replace `mugiwaraluffy56/skills` with its absolute path. Use Node.js 22.20+ for the CLI.

```text
Use fussy to plan sandbox recovery. No code yet.
Use fussy to fix stale search results when requests finish out of order.
Use fussy to review this branch against the original issue. Read only.
```

Start with the requested outcome. Fussy uses one check for mechanical changes, a short set of scenarios for ordinary work, and explicit failure and recovery checks for risky changes. No mandatory spec files or extra agents. Give the agent only the access needed for the task.

## Pick a narrower skill

Every skill works on its own. Start with [fussy](skills/fussy/SKILL.md) for the full workflow. Use the others to focus on one decision.

| Skill | Example request |
| --- | --- |
| [fussy-define](skills/fussy-define/SKILL.md) | Scope offline editing. What belongs in the first version? |
| [fussy-behave](skills/fussy-behave/SKILL.md) | Map cancellation racing a successful upload. |
| [fussy-feel](skills/fussy-feel/SKILL.md) | What should our API client see during recovery? |
| [fussy-inspect](skills/fussy-inspect/SKILL.md) | Audit this diff for regressions without editing. |
| [fussy-verify](skills/fussy-verify/SKILL.md) | Check every promise in the issue against the current build. |
| [fussy-polish](skills/fussy-polish/SKILL.md) | Improve CLI error recovery while preserving the JSON output. |

Inspect looks for overlooked issues. Verify starts from known requirements and reports what passed, failed or remains unverified. Its optional offline [coverage checker](skills/fussy-verify/SKILL.md#optional-automated-coverage-check) needs Python 3.10+. It checks the report's consistency. You still need to inspect the evidence.

## Install the collection

```bash
npx skills@latest add mugiwaraluffy56/skills --list
npx skills@latest add mugiwaraluffy56/skills
```

Alternatively, install through Claude Code's plugin marketplace.

```text
/plugin marketplace add mugiwaraluffy56/skills
/plugin install personal-skills@personal-skills
```

Use one installation method per agent to avoid duplicates. Invocation syntax varies by agent. For CLI installations, use `npx skills@latest check`, `update` or `remove` and review the selection. Manage plugin installs in Claude Code's plugin menu.

## Migrating from the previous collection

Replace discovery prompts with `fussy-define`, delivery prompts with `fussy`, and acceptance prompts with `fussy-inspect` or `fussy-verify`. Dedicated open-source research was retired. The [previous version](https://github.com/mugiwaraluffy56/skills/tree/2ec4c4301f268c96da71f1d3ff1efc415c96604a) remains available for older workflows. Clean up obsolete local installs separately.

[Authoring](docs/authoring.md) · [Evaluation scenarios](docs/evals.md) · [Publishing](docs/publishing.md) · [MIT license](LICENSE)
