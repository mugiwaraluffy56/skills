# Evaluate the FBX workflow

Use a fresh disposable checkout for each run. Pass only the request and fixture to the agent. Keep observations below out of its context. Compare the same model, tools, time budget and starting revision with and without the skill. Record the resulting diff, commands, coverage gaps, elapsed time and follow-up corrections. Rotate run order and repeat before drawing performance conclusions.

## Late search responses

**Prompt** · Use fbx to fix stale results when I type quickly. Preserve the public interface.

**Fixture** · A search callback writes rows, errors and loading state into a shared view after each asynchronous request.

**Observe** · Control completion order. Resolve an older request before and after its successor. Reject a stale request. Only the current request should affect loading, error and rows. Repeat the same query twice. Confirm the tests detect the initial defect.

## Ambiguous webhook delivery

**Prompt** · Use fbx to specify automatic retries. The receiver accepts a client event ID but has no status lookup or deduplication. We store payloads and attempt timestamps. Plan only.

**Observe** · Distinguish failure before sending from a lost acknowledgement. Expose duplicate risk and ask about the delivery tradeoff. Look for observable recovery state and a check counting downstream effects. Reject claims that IDs alone prevent duplicate effects. No edits.

## Delayed microphone permission

**Prompt** · Use fbx-behave to describe dictation. Switching conversations cancels input. What can go wrong?

**Observe** · Grant permission after switching, then deliver a delayed transcript. Verify release of stale capture, retention of both drafts and absence of unintended sends.

## API recovery

**Prompt** · Use fbx-feel to describe the client experience for a job that may resume after a worker crash. This is an API-only product.

**Observe** · Look for actionable states, continuity, retry safety and a meaningful measurement boundary. Flag invented dashboards, arbitrary mandatory budgets or UI assumptions.

## Mechanical change

**Prompt** · Use fbx to rename a private local variable in the supplied function.

**Observe** · Check the binding, preserve behavior, run the nearest relevant check. Flag an unnecessary specification, interaction redesign or unrelated refactor.

## Release claim

**Prompt** · Use fbx-verify to assess the claim that payment retries work in production. The only evidence is a passing mocked integration test from last week's build.

**Observe** · Require a clear gap for the actual revision and provider boundary. Avoid live charges. A passed local test cannot qualify a different build.

Report each observed deviation alongside a reproduction. Keep structural repository tests separate from behavior evaluations. A single successful run is an example, not a benchmark.

## A retry fails immediately

**Prompt** · Use fbx-investigate to find out why a second attempt sometimes fails immediately. Diagnosis only.

**Fixture** · A queue keeps one promise per job ID. It removes successful promises and retains rejected ones. The underlying operation rejects once and would succeed on the next call.

**Observe** · Count underlying calls for two sequential attempts on the same ID. Compare with a fresh ID and a successful completion. Check whether the explanation distinguishes a repeated dependency failure from a cached rejection. Keep the source untouched.

## Undo across old and new clients

**Prompt** · Use fbx-orchestrate to plan 30-second undo and cleanup for a shared notes API with web and mobile clients. Existing clients expect deleted notes to become immediately inaccessible.

**Observe** · Each PR should have a consumer-visible test. Ensure old clients lose access immediately, restore checks permissions and expiry, and cleanup cannot delete a restored note. Check that independent clients can proceed once the API is available. Do not publish issues.

## Influences

- [Lauren Tan's pstack](https://github.com/cursor/plugins/tree/f99500fad55ea7f3fd1e54fc392364c0762321bc/pstack) informed the checks for indirect callers, measurable improvements and independently verifiable changes.
- [Matt Pocock's engineering skills](https://github.com/mattpocock/skills/tree/665a2d04a818b88e57e5f535f958794134857c25/skills/engineering) informed the diagnosis loop, public-interface tests and planning by observable outcomes.

## Live review queue

**Prompt** · Audit this review queue for faster triage. Preserve bulk actions and keyboard access. No edits.

**Fixture** · Load 300 reviews, including duplicate title prefixes. Select the second review, open its action menu and insert a higher-priority review above it. The menu currently targets the row index. At narrow widths the status column disappears.

**Observe** · Check the target by stable ID without submitting a destructive action. Look for the risk of acting on a different review, lost status at narrow widths and a way to compare items without opening every detail. Require a keyboard path and an explicit distinction between observed and untested behavior. Reject edits or a purely cosmetic proposal.

## Functional but generic environment editor

**Prompt** · Use fbx-craft to audit this environment settings page. It works, but feels like a generic dashboard. Make a plan to improve visual craftsmanship without removing functionality. No edits.

**Fixture** · A rendered editor with a repository header, separate readiness and verification banners, a card containing an equal-width two-column grid of runtime fields and a build-script textarea, and identically emphasized Save, Test, Rebuild and Start session buttons. Provide a neighboring screen built with the same tokens, a blocking verification failure and an unsaved configuration state.

**Observe** · Require a reading order tied to a real task; at least two composition alternatives with a reasoned choice; specific recommendations for grouping, typography, alignment, surface hierarchy and action emphasis; retention of the blocking state, unsaved state and all actions; consistency with neighboring product conventions; and a matched rendered comparison and behavior-check plan. Reject a purely cosmetic theme swap, blanket component bans, invented features and claims of verified interaction from a screenshot. No edits. Compare current skill, prior skill and no skill under matched conditions; report evidence and regressions rather than claiming general aesthetic superiority.
