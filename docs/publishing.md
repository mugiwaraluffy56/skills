# Publishing

## Before publishing

Use the existing `mugiwaraluffy56/skills` remote. Keep the `personal-skills` plugin identifier stable and rely on automatic discovery. Run `npm ci` and `npm run check`, then try the local checkout in a disposable consumer project. The GitHub source in the README uses the default branch. Verify the branch under review locally before merging.

## Releases

For user-visible changes, run `npm run changeset` and commit the generated entry with the change. Select `personal-skills-tooling` even though the repository is not an npm-distributed package.

On `main`, the release workflow opens or updates a version PR. Its version command consumes changesets, updates the changelog and package version, syncs plugin metadata and the lockfile, then runs the checks. Review and merge that PR; the next run creates and pushes the version tag. No npm credentials are needed and nothing is published to npm.

### GitHub setup

In repository **Settings → Actions → General → Workflow permissions**, enable **Allow GitHub Actions to create and approve pull requests**. Organization policies may restrict this setting. The release job requests only repository contents and pull-request write permissions through `GITHUB_TOKEN`.

PRs created with the default `GITHUB_TOKEN` do not trigger other workflows. The release job runs checks itself, but repositories requiring a separate PR check may need an approved GitHub App token to trigger that check, or a maintainer-run validation workflow. Do not bypass required checks to merge a release PR.

### Manual fallback

With pending changesets committed, run `npm run version:skills`, review and commit the generated changes, then push. Run `npm run release` to create a local tag and `git push origin --tags` to publish tags you have reviewed. Changesets tags this single-package repository as `v<version>`. Avoid mixing manual and automated release operations at the same time.

For reproducible CLI installs, consumers can use a tag URL as the source:

```bash
npx skills@latest add https://github.com/mugiwaraluffy56/skills/tree/v0.1.1
```

## Smoke test after release

From a disposable project, run `npx skills@latest add mugiwaraluffy56/skills --list`, install a named skill for the desired agent, and verify its behavior. Separately test `/plugin marketplace add mugiwaraluffy56/skills` and `/plugin install personal-skills@personal-skills` inside Claude Code. CI checks structure, not live agent compatibility.

## Design references

- [Matt Pocock's skills](https://github.com/mattpocock/skills): standard skill distribution and plugin marketplace.
- [gstack](https://github.com/garrytan/gstack): end-to-end tooling; its browser/runtime setup is unnecessary for an empty Markdown-first collection.
- [skills CLI discovery rules](https://github.com/vercel-labs/skills/blob/main/docs/creating-skills.md).
