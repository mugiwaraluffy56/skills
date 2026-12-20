# skills

My collection of coding agent skills for planning, building, and reviewing software.

## install

```sh
npx skills@latest add mugiwaraluffy56/skills
```

Choose the skills you want and the agent you use. This installs directly from GitHub, even if the collection doesn't appear in skills.sh search.

To install every skill for Codex across projects, run

```sh
npx skills@latest add mugiwaraluffy56/skills --skill '*' -a codex -g -y
```

If Git cloning fails, [download the ZIP](https://github.com/mugiwaraluffy56/skills/archive/refs/heads/main.zip), extract it, open the folder containing this README and run `npx skills@latest add .`.

## available skills

Start with `fbx` or install any skill on its own. Automatic routing depends on your agent’s ability to load other installed skills.

| Area | Skill | Use it to |
| --- | --- | --- |
| Full workflow | [`fbx`](skills/fbx/SKILL.md) | Plan, build and verify a change. Load relevant installed skills as needed. |
| Research | [`fbx-research`](skills/fbx-research/SKILL.md) | Compare upstream implementations, pinned code and licenses. |
|  | [`fbx-define`](skills/fbx-define/SKILL.md) | Set scope and acceptance criteria. |
|  | [`fbx-investigate`](skills/fbx-investigate/SKILL.md) | Reproduce a bug and trace the first incorrect result. |
| Design | [`fbx-behave`](skills/fbx-behave/SKILL.md) | Map state changes, failures and retries. |
|  | [`fbx-feel`](skills/fbx-feel/SKILL.md) | Define feedback, latency and recovery for each consumer. |
|  | [`fbx-architect`](skills/fbx-architect/SKILL.md) | Choose interfaces, state ownership and migration boundaries. |
| Engineering | [`fbx-orchestrate`](skills/fbx-orchestrate/SKILL.md) | Split work into PRs and coordinate implementation and independent reviews. |
|  | [`fbx-refactor`](skills/fbx-refactor/SKILL.md) | Simplify code while preserving observable behavior. |
|  | [`fbx-benchmark`](skills/fbx-benchmark/SKILL.md) | Measure performance against a comparable baseline. |
|  | [`fbx-optimize`](skills/fbx-optimize/SKILL.md) | Explore 100x improvements by default and verify actual gains against a baseline. |
|  | [`fbx-craft`](skills/fbx-craft/SKILL.md) | Design dense workspaces that stay readable and usable during live updates. |
|  | [`fbx-parity`](skills/fbx-parity/SKILL.md) | Compare rendered layouts and interactions against a reference. |
| Quality | [`fbx-inspect`](skills/fbx-inspect/SKILL.md) | Find regressions and overlooked callers. |
|  | [`fbx-verify`](skills/fbx-verify/SKILL.md) | Check each requirement against the evidence. |
|  | [`fbx-polish`](skills/fbx-polish/SKILL.md) | Improve a working flow and compare before and after. |
| Delivery | [`fbx-ship`](skills/fbx-ship/SKILL.md) | Follow a PR through checks, review and authorized release steps. |
|  | [`fbx-eval`](skills/fbx-eval/SKILL.md) | Compare a workflow against a baseline on matched tasks. |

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

> Use fbx-optimize to reduce sandbox startup latency. Keep session isolation intact and report cold and warm starts separately.

<details>
<summary>More installation options</summary>

Use Node.js 22.20+ for the CLI. Add `--skill fbx` to install just that skill. Add `-g` to install globally or replace the repository name with an absolute path to install a local checkout.

Alternatively, install the collection from Claude Code.

```text
/plugin marketplace add mugiwaraluffy56/skills
/plugin install personal-skills@personal-skills
```

Choose one installation method per agent. The optional validators in `fbx-verify` and `fbx-research` require Python 3.10+.

</details>

[Previous collection](https://github.com/mugiwaraluffy56/skills/tree/2ec4c4301f268c96da71f1d3ff1efc415c96604a) · [Behavioral trials](docs/behavioral-trials.md) · [Authoring](docs/authoring.md) · [MIT license](LICENSE)
