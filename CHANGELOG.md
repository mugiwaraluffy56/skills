# Changelog

## 1.1.1

### Patch Changes

- [#11](https://github.com/mugiwaraluffy56/skills/pull/11) [`9a60434`](https://github.com/mugiwaraluffy56/skills/commit/9a60434b597b7204034432f033a7bc8e4c5cabb8) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Clarify how to choose skills and install them from GitHub, a release archive or the Claude Code marketplace. Align the plugin descriptions with the README.

- [#14](https://github.com/mugiwaraluffy56/skills/pull/14) [`5373c64`](https://github.com/mugiwaraluffy56/skills/commit/5373c645a026b6a5711b2c77cccd31d4582fba46) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Keep outstanding outcomes active across focused FBX steps. Verify that replacements retire old paths, settings work after reload and failures have one clear recovery action.

## 1.1.0

### Minor Changes

- [#9](https://github.com/mugiwaraluffy56/skills/pull/9) [`96edbc3`](https://github.com/mugiwaraluffy56/skills/commit/96edbc3352c59d6acd029c9df2aa14ce68c17ff9) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Add fbx-craft for designing and testing information-rich workspaces. Document direct installation and a ZIP fallback.

## 1.0.0

### Major Changes

- [#3](https://github.com/mugiwaraluffy56/skills/pull/3) [`e63db6e`](https://github.com/mugiwaraluffy56/skills/commit/e63db6e25d49d64e384c03c52244d1e7bda4879a) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Replace the four previous skills with seven independently installable skills for the FBX workflow. Update prompts that refer to the retired skills. The plugin name stays `personal-skills`.

  The new workflow carries the same acceptance checks from the original request to the final result. Use `fbx-define` for scope, `fbx` for delivery, and `fbx-inspect` or `fbx-verify` for review. The standalone open-source research workflow is retired. Pin the previous revision if you depend on it.

### Minor Changes

- [#5](https://github.com/mugiwaraluffy56/skills/pull/5) [`9615dbf`](https://github.com/mugiwaraluffy56/skills/commit/9615dbf0dfaefea7ed16a9647c9520b1bd39619e) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Add nine optional specialists and task-based routing to `fbx`. The collection now covers research, investigation, architecture, orchestration, refactoring, benchmarking, visual parity, shipping and evaluation.

  Users of the earlier `oss-reuse-atlas` can use `fbx-research` for a full atlas with the original validation format. Existing FBX skills still work independently.

- [#8](https://github.com/mugiwaraluffy56/skills/pull/8) [`771eef8`](https://github.com/mugiwaraluffy56/skills/commit/771eef8de11e676e776f231528b609e2aea4144c) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Add `fbx-optimize` for structural performance and cost improvements. Keep `fbx-benchmark` focused on measurement.

### Patch Changes

- [#6](https://github.com/mugiwaraluffy56/skills/pull/6) [`f68a374`](https://github.com/mugiwaraluffy56/skills/commit/f68a374ed43e9f9d0c98de01ec84132a81af32e3) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Shorten all 16 skill entry points. Load trace analysis, parallel coordination and evidence report formats only when needed. Preserve standalone skill names and validation commands.

- [#7](https://github.com/mugiwaraluffy56/skills/pull/7) [`67f03a2`](https://github.com/mugiwaraluffy56/skills/commit/67f03a2e513f69ba3ebf74f8ac4fa01f10b26c1e) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Strengthen nine existing FBX skills with focused checks for scope, failure cases, agent handoffs, design, review and delivery. Load scenario and handoff examples only when relevant.

## 0.2.0

### Minor Changes

- [#1](https://github.com/mugiwaraluffy56/skills/pull/1) [`a155a67`](https://github.com/mugiwaraluffy56/skills/commit/a155a6767129dc3a57076c9a6fb917335e176eb8) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Add four self-contained engineering skills: OSS reuse research, feature discovery, production vertical slices, and adversarial acceptance. Include structural atlas validation and regression coverage for file containment, pinned citations, license markers, malformed input, and resource bounds.

### Patch Changes

- [`267684a`](https://github.com/mugiwaraluffy56/skills/commit/267684add8b62dbccdde20d5f78338ae8645e66b) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Repair the dependency lockfile and pin CI to npm 10.9.4 so clean installs resolve the same dependency tree used for validation.

- [`27c4295`](https://github.com/mugiwaraluffy56/skills/commit/27c429530a5a765ddf5200cf5a9f72b3d9d21875) Thanks [@mugiwaraluffy56](https://github.com/mugiwaraluffy56)! - Add maintainer helpers, issue forms, Changesets-based release automation, and empty placeholders for the planning-to-shipping workflow. Placeholders are not installable skills.

## Unreleased

- Add four portable engineering skills: `oss-reuse-atlas`, `feature-discovery`, `production-vertical-slice`, and `adversarial-acceptance`.
- Include optional references, templates and a standard-library research artifact validator.
- Document global and per-agent installation and skill invocation.

## 0.1.0

- Initial repository scaffold, installation documentation, plugin metadata, validation, and CI.
- No skills included.
