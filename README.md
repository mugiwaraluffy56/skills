# skills

Coding agent skills for planning changes, debugging failures, designing interfaces and checking what shipped.

Start with **fbx** for a full task, or [pick one skill](#choose-a-skill) for a specific job. Each works on its own.

## install

```sh
npx skills@latest add mugiwaraluffy56/skills
```

Choose your skills and agent when prompted. This reads the default branch directly from GitHub. You can install a skill before it appears in skills.sh search or a tagged release.

[Install for Codex or Claude Code, use a ZIP, or troubleshoot](docs/install.md)

## try it

Ask your agent after installing `fbx`.

> Use fbx to add voice input to the composer. Let me edit the transcript before sending.

FBX turns the request into three questions.

| | Question | What to check |
| --- | --- | --- |
| **Feature** | What can I do? | Dictate into a draft and decide when to send. |
| **Behavior** | What if I cancel while transcription is still running? | A late result cannot change the draft or send a message. |
| **Experience** | Can I keep writing? | Recording stops and the cursor stays where I left it. |

Try canceling, typing a word and then letting the transcript arrive. Check the word, the cursor and the send history. A test that ends at cancellation misses the race.

For a background job, the caller might need to know whether a timeout is safe to retry. [More examples](skills/fbx/references/examples.md)

## choose a skill

`fbx` can route work to other installed skills when your agent supports it. You can also name a skill directly.

| Task | Skill | What it does |
| --- | --- | --- |
| Plan and build | [`fbx`](skills/fbx/SKILL.md) | Follow a change from scope through verification. |
| | [`fbx-define`](skills/fbx-define/SKILL.md) | Set scope and acceptance criteria. |
| | [`fbx-behave`](skills/fbx-behave/SKILL.md) | Map state changes, failures and retries. |
| | [`fbx-feel`](skills/fbx-feel/SKILL.md) | Specify feedback, waiting and recovery for people or systems. |
| Investigate | [`fbx-research`](skills/fbx-research/SKILL.md) | Compare upstream implementations, licenses and pinned sources. |
| | [`fbx-investigate`](skills/fbx-investigate/SKILL.md) | Reproduce a bug and trace the first incorrect result. |
| Engineer | [`fbx-architect`](skills/fbx-architect/SKILL.md) | Decide who owns state and where interfaces belong. |
| | [`fbx-orchestrate`](skills/fbx-orchestrate/SKILL.md) | Split work and coordinate independent reviews. |
| | [`fbx-refactor`](skills/fbx-refactor/SKILL.md) | Simplify code while preserving behavior. |
| | [`fbx-benchmark`](skills/fbx-benchmark/SKILL.md) | Compare performance under matched conditions. |
| | [`fbx-optimize`](skills/fbx-optimize/SKILL.md) | Explore a 100x improvement and measure actual gains. |
| Design interfaces | [`fbx-craft`](skills/fbx-craft/SKILL.md) | Design intentional, visually coherent workspaces for repeated tasks and live updates. |
| | [`fbx-parity`](skills/fbx-parity/SKILL.md) | Compare a rendered interface with a reference. |
| | [`fbx-polish`](skills/fbx-polish/SKILL.md) | Remove friction from a working interaction. |
| Review and deliver | [`fbx-inspect`](skills/fbx-inspect/SKILL.md) | Look for regressions and overlooked callers. |
| | [`fbx-verify`](skills/fbx-verify/SKILL.md) | Mark each requirement passed, failed or unverified against evidence. |
| | [`fbx-ship`](skills/fbx-ship/SKILL.md) | Track checks, reviews and authorized release steps. |
| | [`fbx-eval`](skills/fbx-eval/SKILL.md) | Compare agent workflows on matched tasks. |

> Use fbx-craft to audit the review queue. Can I triage with the keyboard while new reviews arrive? Report findings only.

> Use fbx-optimize to reduce sandbox startup latency. Preserve isolation and measure cold and warm starts separately.

[Releases](https://github.com/mugiwaraluffy56/skills/releases) · [Behavioral trials](docs/behavioral-trials.md) · [Authoring](docs/authoring.md) · [MIT license](LICENSE)
