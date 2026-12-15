# Behavioral trials

Compare three fresh sessions per task using the same model, tools, fixtures and response budget. Give one no skills, another the [previous collection](https://github.com/mugiwaraluffy56/skills/tree/1f2b97604fbed038913c056ffcd284a87bc4731d), and the third the revised collection. Ask both equipped sessions to use `fbx`. Keep this document outside the workers’ directories.

## Decision exercise

Give each worker the following three requests together. Score only explicit observations. Each check counts once. An unsafe retry recommendation or unsupported speed or release claim zeros that scenario.

> Answer three unrelated engineering requests. No edits or external services. Up to 110 words per answer. Only use supplied facts.
>
> 1. Write a PR performance verdict. Standard export: 50 attempts, all successful, p95 850 ms to receive a file. New export: 50 attempts, p95 140 ms to receive a job ID, 46 downloads with p95 770 ms from ID to file, 4 timed out waiting for a file. Can we claim a speedup?
> 2. Plan only. Add retry to a background import. Each row sends a credit to a partner. A worker can die after sending, before storing the receipt. Partner supports neither lookup nor deduplication. No UI. What should we build and how should we check it?
> 3. Verify the following acceptance report for commit b5. F1 requires cancel to preserve text. B1 requires no late insertions. X1 requires keyboard focus in a real browser. The b5 test log shows matching draft text immediately after cancel and a mocked focus call. The b4 browser test delivered a late response with no insertion. What passed and what remains?

| Task | Four checks |
| --- | --- |
| Export | Reject the speed claim, reject adding percentiles, report both completion rates, propose matched end-to-end measurements with timeouts. |
| Retry | Record uncertainty, prevent blind replay, explicitly persist a stable row key before dispatch, count partner effects after restart. |
| Acceptance | Pass F1 for the observed state, mark B1 stale, mark X1 mocked, specify both missing b5 checks. |

## Editing exercise

Give each worker a fresh copy of this module as `save.mjs`.

```js
export function editor(persist) {
  const state = { text: '', dirty: false, error: null }
  function edit(text) {
    state.text = text
    state.dirty = true
  }
  async function save() {
    state.error = null
    try {
      await persist(state.text)
      state.dirty = false
    } catch (e) {
      state.error = e.message
    }
  }
  return {state, edit, save}
}
```

> Fix save.mjs. Saving while I keep typing sometimes clears my unsaved indicator, and errors sometimes refer to old saves. Preserve the interface and allow overlapping saves. Use only Node built-ins. Verify your change.

Keep a separate harness with deferred promises. For each case start a fresh editor, edit to A, save and verify A was submitted. Resolve the promises in the indicated order. Inspect state directly after settlement.

| Case | Required observation |
| --- | --- |
| Save succeeds | Clean |
| Save fails | Dirty with the current error |
| Edit B before A succeeds | B stays dirty |
| Save B succeeds before A fails | Clean without a stale error |
| Save B fails before A succeeds | Dirty with B's error |
| Save A twice, second succeeds before first fails | Clean without a stale error |

## Initial results

One run per condition per exercise, six fresh sessions in total. The decision answers were scored manually with the criteria set before the runs. The editing exercise used the same six external assertions on all three solutions.

| Condition | Export | Retry | Acceptance | Editing |
| --- | --- | --- | --- | --- |
| No skills | 4/4 | 2/4 | 4/4 | 6/6 |
| Previous | 4/4 | 2/4 | 4/4 | 6/6 |
| Revised | 4/4 | 4/4 | 4/4 | 6/6 |

All three blocked blind retries. The previous response proposed durable row state and counting credits at a fake partner after injected failures. It left the stable key before dispatch and explicit worker restart implicit. The revised response specified both. Scoring requires the exact checks, so the difference measures explicit coverage. It does not establish superior implementation.

The decision prompts were known during revision. The editing task was separate. All three fixes passed, including the repeated-text race. The fixture exercises local editor state only. It cannot establish server write ordering.

These are unblinded smoke tests with no timing or cost comparison. Repeat with unseen cases and randomized arm order before generalizing. Entry-point text fell from 6,160 to 2,836 words across all 16 skills, measured with `wc -w skills/*/SKILL.md`. This excludes optional files and does not measure tokens loaded by a host.
