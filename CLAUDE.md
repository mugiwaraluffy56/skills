# Repository instructions

Maintain Fussy, a collection of engineering skills built around Feature, Behavior, Experience (FBX). Keep this file canonical. The root AGENTS.md is a relative symlink to CLAUDE.md.

- Read GLOSSARY.md and docs/authoring.md before changing a skill. Add or import skills only on request.
- Keep each skill independently installable under skills/<name>/SKILL.md. No sibling dependencies, remote requirements or mandatory project scaffolding. Keep optional resources inside the same skill.
- Preserve the user's scope. A request to inspect or specify a change does not authorize edits in a consumer project.
- Keep the README examples and skill links aligned. Use default plugin discovery. Read docs/publishing.md before changing installation, plugin metadata or releases.
- Run npm ci and npm run check with Node 22.20+ and Python 3.10+. Exercise discovery and installation in a disposable project. Report what ran and any limits. Add a changeset for user-visible changes.
- Publishing, pushing and altering installed agent configurations require a user request.
