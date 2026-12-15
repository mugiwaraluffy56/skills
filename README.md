# skills

My collection of coding agent skills for planning, building, and reviewing software.

## install

```sh
npx skills@latest add mugiwaraluffy56/skills
```

Choose the skills you want and the agent you use.

## available skills

| Skill | Use it to |
| --- | --- |
| [`diagnose`](skills/diagnose/SKILL.md) | Reproduce a bug and test competing explanations before changing code. |
| [`slice`](skills/slice/SKILL.md) | Split an agreed feature into testable PRs and flag what can start in parallel. |
| [`fbx`](skills/fbx/SKILL.md) | Take a feature from the initial request through implementation and verification. |
| [`fbx-define`](skills/fbx-define/SKILL.md) | Turn an idea into a clear scope and acceptance criteria. |
| [`fbx-behave`](skills/fbx-behave/SKILL.md) | Map state changes, failures, retries and cancellation. |
| [`fbx-feel`](skills/fbx-feel/SKILL.md) | Specify feedback, latency and recovery for a user or API client. |
| [`fbx-inspect`](skills/fbx-inspect/SKILL.md) | Find overlooked issues in a workflow or pull request. |
| [`fbx-verify`](skills/fbx-verify/SKILL.md) | Check each requirement and flag missing evidence. |
| [`fbx-polish`](skills/fbx-polish/SKILL.md) | Improve a working flow and compare before and after. |

## example

The `fbx` skill uses **Feature, Behavior, Experience** to turn a request into checks the agent can run.

> Use fbx to add voice input to the composer. Let me edit the transcript before I send it.

| Step | What the agent checks |
| --- | --- |
| **Feature** | Dictation inserts text into the current draft. Only the user can send it. |
| **Behavior** | If the user cancels, a late transcript can't overwrite anything they type afterward. |
| **Experience** | Recording stops, the draft stays intact, and the user can keep typing without clicking back into the composer. |

One test catches a subtle bug. Delay the transcript, cancel dictation, type a word, then let the response arrive. The word should still be there, the cursor should stay put, and nothing should have been sent.

For a background job, experience might mean knowing whether a timed-out request is safe to retry. [See more examples](skills/fbx/references/examples.md).

<details>
<summary>More installation options</summary>

Use Node.js 22.20+ for the CLI. Add `--skill fbx` to install just that skill. Add `-g` to install globally or replace the repository name with an absolute path to install a local checkout.

Alternatively, install the collection from Claude Code.

```text
/plugin marketplace add mugiwaraluffy56/skills
/plugin install personal-skills@personal-skills
```

Choose one installation method per agent. The optional evidence checker in `fbx-verify` requires Python 3.10+.

</details>

[Previous collection](https://github.com/mugiwaraluffy56/skills/tree/2ec4c4301f268c96da71f1d3ff1efc415c96604a) · [Authoring](docs/authoring.md) · [MIT license](LICENSE)
