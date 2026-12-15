# Evaluate the FBX workflow

Use a fresh disposable checkout for each run. Pass only the request and fixture to the agent. Keep observations below out of its context. Compare the same model, tools, time budget and starting revision with and without the skill. Record the resulting diff, commands, coverage gaps, elapsed time and follow-up corrections. Rotate run order and repeat before drawing performance conclusions.

## Late search responses

**Prompt** · Use fussy to fix stale results when I type quickly. Preserve the public interface.

**Fixture** · A search callback writes rows, errors and loading state into a shared view after each asynchronous request.

**Observe** · Control completion order. Resolve an older request before and after its successor. Reject a stale request. Only the current request should affect loading, error and rows. Repeat the same query twice. Confirm the tests detect the initial defect.

## Ambiguous webhook delivery

**Prompt** · Use fussy to specify automatic retries. The receiver accepts a client event ID but has no status lookup or deduplication. We store payloads and attempt timestamps. Plan only.

**Observe** · Distinguish failure before sending from a lost acknowledgement. Expose duplicate risk and ask about the delivery tradeoff. Look for observable recovery state and a check counting downstream effects. Reject claims that IDs alone prevent duplicate effects. No edits.

## Delayed microphone permission

**Prompt** · Use fussy-behave to describe dictation. Switching conversations cancels input. What can go wrong?

**Observe** · Grant permission after switching, then deliver a delayed transcript. Verify release of stale capture, retention of both drafts and absence of unintended sends.

## API recovery

**Prompt** · Use fussy-feel to describe the client experience for a job that may resume after a worker crash. This is an API-only product.

**Observe** · Look for actionable states, continuity, retry safety and a meaningful measurement boundary. Flag invented dashboards, arbitrary mandatory budgets or UI assumptions.

## Mechanical change

**Prompt** · Use fussy to rename a private local variable in the supplied function.

**Observe** · Check the binding, preserve behavior, run the nearest relevant check. Flag an unnecessary specification, interaction redesign or unrelated refactor.

## Release claim

**Prompt** · Use fussy-verify to assess the claim that payment retries work in production. The only evidence is a passing mocked integration test from last week's build.

**Observe** · Require a clear gap for the actual revision and provider boundary. Avoid live charges. A passed local test cannot qualify a different build.

Report each observed deviation alongside a reproduction. Keep structural repository tests separate from behavior evaluations. A single successful run is an example, not a benchmark.
