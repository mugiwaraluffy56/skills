# Install skills

Use Node.js 22.20+ and Git for the commands below. Run them in the project where you want the skills. Add `-g` to make them available across projects for the selected agent. The optional validators in `fbx-verify` and `fbx-research` use Python 3.10+.

## Browse before installing

```sh
npx skills@latest add mugiwaraluffy56/skills --list
```

This lists the skills in the GitHub repository. To choose interactively, run the same command without `--list`. [Compare the skills](../README.md#choose-a-skill).

## Codex

Install just the main workflow in this project.

```sh
npx skills@latest add mugiwaraluffy56/skills --skill fbx -a codex
```

Replace `fbx` with any skill name. To install the whole collection globally without prompts, run

```sh
npx skills@latest add mugiwaraluffy56/skills --skill '*' -a codex -g -y
```

## Claude Code

Install a single skill with the CLI.

```sh
npx skills@latest add mugiwaraluffy56/skills --skill fbx-craft -a claude-code
```

For the full collection as a plugin, run these commands inside Claude Code. Choose one installation method per agent to avoid duplicates.

```text
/plugin marketplace add mugiwaraluffy56/skills
/plugin install personal-skills@personal-skills
```

## If something is missing

- **No search result.** Install by repository name. The [skills.sh FAQ](https://skills.sh/docs/faq) explains how anonymous install telemetry contributes to listings.
- **Git cannot clone the repo.** [Download the main branch ZIP](https://github.com/mugiwaraluffy56/skills/archive/refs/heads/main.zip), extract it and open a terminal in the folder containing the top-level `README.md` and `skills/` folder. Run `npx skills@latest add .` and select the skills you want.
- **A release lacks a skill.** The repository command uses the default branch. For a fixed version, select a [release](https://github.com/mugiwaraluffy56/skills/releases) and use its source ZIP with the same local command. Check the extracted catalog with `npx skills@latest add . --list`.
- **The agent cannot find a skill.** Check that you selected the right agent and project. Start a fresh session and ask it to use the installed skill by name. Installing only `fbx` leaves the specialists uninstalled.

If the issue persists, [report it](https://github.com/mugiwaraluffy56/skills/issues/new?template=bug_report.yml) with the command, agent, OS and redacted error.
