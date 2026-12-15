import assert from 'node:assert/strict';
import { lstat, readFile, readdir, readlink } from 'node:fs/promises';
import { dirname, join, relative, resolve, sep } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../', import.meta.url));
const read = path => readFile(path, 'utf8');
const skills = join(root, 'skills');

test('CLAUDE.md links directly to the shared instructions in AGENTS.md', async () => {
  const entry = join(root, 'CLAUDE.md');
  // Git can materialize the target text on Windows without symlink support.
  const target = (await lstat(entry)).isSymbolicLink()
    ? await readlink(entry) : process.platform === 'win32' && await read(entry);
  assert.equal(target, 'AGENTS.md');
  assert.ok((await lstat(join(root, target))).isFile());
  assert.doesNotMatch(await read(join(root, target)), /^@(?:\.\/)?(?:AGENTS|CLAUDE)\.md/m);
});

test('README lists each installed skill once and links to real files', async () => {
  const readme = await read(join(root, 'README.md'));
  const names = [...readme.matchAll(/\]\(skills\/([a-z0-9-]+)\/SKILL\.md\)/g)].map(m => m[1]);
  assert.ok(names.includes('fbx'));
  assert.deepEqual(names.sort(), (await readdir(skills)).sort());
  for (const [, path] of readme.matchAll(/\]\((?!https?:)([^)#]+)(?:#[^)]*)?\)/g)) {
    assert.ok((await lstat(join(root, path))).isFile(), path);
  }
});

test('all Markdown resource links resolve inside the independently installed skill', async () => {
  for (const name of await readdir(skills)) {
    const folder = join(skills, name);
    for (const file of await readdir(folder, { recursive: true })) {
      if (!file.endsWith('.md')) continue;
      const source = join(folder, file);
      for (const [, path] of (await read(source)).matchAll(/\]\((?!https?:)([^)#]+)(?:#[^)]*)?\)/g)) {
        const target = resolve(dirname(source), path);
        assert.ok(!relative(folder, target).split(sep).includes('..'), path);
        assert.ok((await lstat(target)).isFile(), path);
      }
    }
  }
});

test('FBX routing lists each available specialist exactly once', async () => {
  const entry = await read(join(skills, 'fbx', 'SKILL.md'));
  const section = entry.split('## Route by the task')[1]?.split('\n## ')[0];
  assert.ok(section, 'missing routing guidance');
  const routes = [...section.matchAll(/`(fbx-[a-z0-9-]+)`/g)].map(match => match[1]);
  const installed = (await readdir(skills)).filter(name => name.startsWith('fbx-'));
  assert.deepEqual(routes.sort(), installed.sort());
});
