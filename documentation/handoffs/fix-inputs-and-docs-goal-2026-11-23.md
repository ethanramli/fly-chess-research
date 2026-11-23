# Goal: trustworthy inputs and documentation (2026-11-23)

The researcher no longer trusts the repository. The fly's input has never been shown to give its brain different patterns for different moves, and the documents contradict each other. This goal fixes both, in small steps the researcher understands and approves one at a time. It launches no learning experiment.

The researcher's words, 2026-11-23:

- "we do not even have good inputs. im very very concerned about the slop in the whole repo."
- "im not talking about just teh code btw, im also talking about teh documentation"
- "i dont trust a bunch of luna models to accomplish this goal"

Start here: read this file, then `AGENTS.md`, then [the checkpoint](../next-checkpoint.md). Begin with Phase 0.

## What done means

| Property | Done when |
| --- | --- |
| Property 1: one page tells the truth | `documentation/current-status.md` is at most 400 words and is overwritten, not added to. It agrees with the newest run manifest, `git log` and the checkpoint on every item in Phase 1's list. The researcher has read it and said it back in their own words. |
| Property 2: each result is written once | A researcher-approved rule in `AGENTS.md` says that a result lives in its report and other pages link to it. The pages this goal touches follow that rule. |
| Property 3: checkable rules are checked | Every rule a script can check runs on each push to GitHub, including `npm test`. Each check has been shown to fail on a planted bad example and to pass on the clean tree. The prose copy of each such rule in `AGENTS.md` is replaced by one line pointing at the check. |
| Property 4: the input is measured, not assumed | A result card gives each input check's measured number beside its cutoff and beside a brain-free baseline, for every input tested. A failing input counts as a result and is reported as one. |
| Property 5: every worker result came through the gate | Every merged commit made by a worker has a ledger entry, written by the gate script, showing that each gate rule passed. Running `accept-worker.py --audit-ledger` confirms that no worker commit is missing an entry. |

The goal can't pass while any property fails. Phase 4 below is a plan only. This goal doesn't authorize building it.

## How trust works here

**Trust checks, not reports.** That applies to every model, including the lead. A step is done when its check command and that command's output are in the [ledger](#ledger) and the researcher has said back what it means. A model saying "done" does not count.

- **The lead** is the strongest available model (Sol) at high or xhigh effort. It reads the raw evidence, decides what is true and current, writes every design and every page the researcher reads, writes every worker card, and reads every worker diff in full before merging it.
- **An independent review** closes each phase. A fresh high-effort session gets this goal, the phase's diff and the check outputs, and one question: "Which change breaks a rule in this goal or in `AGENTS.md`?" Every finding is fixed or answered in the ledger before the researcher sees the phase.
- **The researcher gate:** each phase starts with an explanation of at most one page in plain words. Work begins only after the researcher has said it back and approved that phase. An approval in an older document does not count, because on 2026-11-23 a whole build was reverted for exactly that reason. The overnight run below is the one exception, and it ends at a morning review.

## Overnight run, night of 2026-11-23

The researcher's instruction: "no its gonna work overnight, give it the full scope." So one session runs Phases 0 to 4 without stopping between them. The researcher gives their say-back for every phase at once, in the morning. To keep that safe:

1. **One reversible branch.** Work on a new local branch, `fix-inputs-and-docs-2026-11-23`, and commit each accepted step there. Leave `main` untouched and push nothing. Rolling back means deleting the branch.
2. **Decisions wait for the morning.** Some steps need the researcher. Prepare those fully as drafts and add each one to the morning decision list:
   - the wording of each `AGENTS.md` change, including the write-once rule and the prose replaced by checks (draft them, apply none)
   - the Phase 1 question of whether Volume 2 means smell input or eyes
   - the Phase 3 cutoffs, left blank in the proposal
   - approval of the Phase 3 graph runs
   - the list of retired encoders
3. **No graph process runs.** Phase 3 ends ready to run: script built, tests passing, independent review done, and its registration written and **paused**, with the exact commands and the expected run time.
4. **A blocker becomes a morning item, not a stop.** When a step hits a reason to stop and ask, record it in the morning packet with its evidence. Skip only the work that depends on it, and carry on with independent work. Only these count as blockers:
   - a researcher decision is needed
   - a protected path would change
   - a gate rule can't be made to reject its planted example
   - this file is wrong or unclear
5. **Resume from the ledger.** If the session stops (usage limit, crash, laptop sleep), the next session reads the ledger and the branch's commits, checks which steps are still valid, and continues. It redoes nothing that already passed.
6. **A morning packet.** At the end, write `documentation/handoffs/fix-inputs-and-docs-2026-11-23/morning-review.md`, at most 4 pages, in plain words and without codes like "P1". It holds, in this order:
   - the decision list, each with the question, the options, a recommendation and what happens after each answer
   - the blockers
   - one short section per phase: what now works, how you can see it, and the slop meter before and after
   - cards sent, accepted and rejected

## Workers: how up to 20 Luna results are kept honest

Every worker result is treated as wrong until a script proves it right. Nothing a worker returns enters the main tree until the gate script passes and the lead has read the whole diff. Phase 0 builds the gate and tests it against deliberately bad results before the first worker starts.

1. **Scripts before workers.** If a script can make an edit, a script makes it, and the lead reviews the script and its diff. Examples: swapping labels from a mapping table, moving sections unchanged, rewriting links. Workers get the jobs a script can't do but a check can verify.
2. **Allowed worker jobs.** This list is complete. Anything not on it is lead work.
   - **find:** a read-only search that returns, for every finding, `file:line` and the exact quoted text
   - **link fix:** fix the links and headings a card lists. The navigation check decides.
   - **test:** write a test or fixture to a spec. It must fail before the fix and pass after.
   - **measure:** run a listed read-only command and return its output file

   Lead work includes deciding what is true or current, every sentence of science or status text, `AGENTS.md`, designs and cutoffs.
3. **A card for every worker.** The lead writes each card as a JSON file under `documentation/handoffs/fix-inputs-and-docs-2026-11-23/cards/`. A card holds:
   - `id`, `job` (from the list above), `purpose` and the exact instruction
   - `allowed_paths`
   - `max_changed_lines`, at most 150, so the lead can read every diff
   - the checks to run
   - `preserve`: `unchanged-move`, `facts-kept` or `none`

   A card linter refuses a card when:
   - its job is not on the list
   - it allows a protected path: `archive/`, `research/reports/`, `runs/`, `python actions/`, any existing file in `.codebase/src/`, `AGENTS.md`, or any file pinned by hash in a tracked manifest or registration
   - it shares a path with another card in the same wave
4. **The gate: `.github/scripts/accept-worker.py --card CARD`.** It runs on the worker's branch and rejects the result when:
   - a changed path is outside `allowed_paths`, or is protected
   - more lines changed than the card allows
   - `unchanged-move`: the removed lines and the added lines are not the same lines
   - `facts-kept`: any number, hash, path, link target, code span or quoted text in a removed line is missing from the added lines
   - **find:** any quote is not found word for word at its `file:line`
   - any check the card lists fails, such as the docs check, the navigation check, `npm test` or focused tests
   - any slop meter count goes up

   The gate writes its own ledger entry: card id, commit, every check output and the verdict. Workers never write to the ledger.
5. **Isolation.** Each worker works in its own git worktree or branch. Only the lead merges, after the gate passes and the lead has read the diff. A rejected result is thrown away whole. The lead fixes the card and runs it again, and never hand-patches a rejected result into shape.
6. **Waves.** The first wave has at most 3 cards. If one kind of card fails the gate twice, stop sending that kind and fix its template. Grow toward 20 only after a whole wave passes.
7. **Two searchers per find.** Two workers search the same slice separately. The lead takes every finding from both and confirms each one against the file. A finding only one worker reports gets checked, not dropped.
8. **Checking the checks.** Each gate rule must first reject a planted bad example. Then the independent reviewer writes at least five bad worker results:
   - a changed number
   - an out-of-scope file
   - an edit to a pinned file
   - a made-up quote
   - a diff over the line cap

   The gate must reject all five. Their outputs go in the ledger. No worker starts before this passes.
9. **A rule map.** Every rule in `AGENTS.md` and this goal that a phase's work touches gets an enforcer: a named script, the lead's review, or the researcher's gate. "The worker will follow it" is never an enforcer. A rule with no enforcer makes that work lead-only.

Use the smallest team that fits. Each phase's ledger reports cards sent, accepted and rejected, with reasons. If most of the useful work turns out to be lead-only, send fewer workers.

## Baseline (measured by Claude on 2026-11-23; re-measure it in Phase 0, don't trust it)

| Measure | Value |
| --- | --- |
| Markdown words outside `archive/` | about 1,020,000 |
| Raw `.log` and `.txt` words inside `research/reports` | about 1,330,000 (the replay diary review folder alone: 84 files, about 900,000 words) |
| Banned labels in the 610 Markdown files changed since 2026-10-30 | 167 codes such as "P1", and 50 stamps such as "LAUNCH OK", "SOURCE NO-GO" or "BUILD ALLOWED" |
| "Properties 1–3 remain unmet" repeated | 13 times |
| `current-status.md` against the checkpoint | The status page opens by saying the work is paused for the 2026-11-09 decision. Its newest entry (2026-11-18) sits at the bottom and says the replay diary design is not yet approved. It never records the approval or the 2026-11-23 revert. |
| `next-checkpoint.md` | 4,838 words in 28 sections. Its 2026-11-17 section says something that its 2026-11-23 section calls out of date. |
| `AGENTS.md` | 3,649 words, 49 must/never/do not/preserve/require statements. One is checked by a machine: README links. |
| Tests | 215 test files run by `npm test`, which never runs on GitHub |
| Input encoders in `.codebase/src/chess-input` | 17 |
| Version-named files in `.codebase` | 317. The auditor is rewritten for each version, for example `audit-engineered-memory-test-v5`, `-v7` and `-v8`, about 1,000 lines each. |
| Newest experiment run | the 2026-11-08 dry run. No run since. |

**Input evidence already in the repo** (the lead re-reads each report before relying on it):

1. In the 2026-11-09 dry run, moves on one board shared about 97% of their Kenyon-cell (memory-cell) pattern. The gamma Kenyon cells were all tonically active, meaning always firing, and learning lifted all moves together. ([report](../../research/reports/fly-connections-memory-v1-2026-11-07/README.md))
2. A brain-free rule, "the board with more total eye input is the safe one", got 64 of 96 practice pairs. ([report](../../research/reports/engineered-memory-test-v2-2026-11-03/README.md))
3. Knight versus bishop on e4 was readable from Kenyon cells in 48 of 48 positions, with one square, one piece pair and an external decoder. ([report](../../research/reports/seeing-test-2026-11-03/README.md))
4. "Is this capture safe?" scored 26 of 48 from Kenyon cells, where chance is 24. The run's own pipeline check failed, so it counts as neither a pass nor a fail. ([report](../../research/reports/eye-test-v2-2026-11-03/README.md))
5. The waiting three-board test switches off background drive and reads cells about 107 times more strongly. That changes the readout, not the input. ([protocol](../design/neural-learning/three-board-feedback-test-2026-11-14.md))

Two papers suggest why. Both are hypotheses to test here, not findings about this model:

- In real flies, only a small set of Kenyon cells responds to vision ([Vogt et al., 2016](https://elifesciences.org/articles/14009)).
- When the inhibitory loop through the APL neuron is broken, Kenyon-cell patterns become denser and more alike, and flies lose the ability to learn to tell similar odours apart ([Lin et al., 2014](https://pubmed.ncbi.nlm.nih.gov/24561998/)).

Register either source in [the source register](../../research/literature/source-solution-register.md) before any design uses it.

## Rules this goal leans on

`AGENTS.md` still applies in full. These are the rules this goal is most likely to bump into:

1. Frozen code, protocols, raw results and recorded paths stay where they are, byte for byte. `archive/` is not edited. To take something out of use, retire it with a check. Never move or delete it.
2. No process touches the connectome graph without the researcher's OK for that exact run.
3. Several sessions may work at once. Re-read a file before editing it, and leave changes you did not make alone.
4. Record every mistake and pivot. Until Phase 1's write-once rule is approved, record them where `AGENTS.md` says. After that, record them once, in the journal.
5. No new dependencies.

## Phases

### Phase 0: measure

The lead does all of Phase 0. No worker runs in it. Use the existing interpreter (`%USERPROFILE%\.venv-class\Scripts\python.exe`) with the standard library only.

1. Write `.github/scripts/measure-slop.py`, a read-only script that reprints the baseline table above as text and JSON from the tracked files.
2. Write the rule map (item 9 under Workers).
3. Write the card format and its linter (item 3).
4. Write `.github/scripts/accept-worker.py`, the gate (item 4), including `--audit-ledger`.
5. Run the check-the-checks tests (item 8).

- **Done when:** all five outputs are in the ledger, every difference from the baseline table is explained, and the gate has rejected all five bad results.
- **Researcher gate:** one plain page covering what each slop number counts, what the gate refuses, and the rule map's list of rules that only the lead or the researcher can enforce.

### Phase 1: one true page, each result written once

1. Turn `documentation/current-status.md` into the true page: at most 400 words, overwritten each time. Keep the path, because many links point to it. Move its dated update sections, unchanged, into a new dated history file, as the existing `current-status-history-*.md` files do. Cut `next-checkpoint.md` to the current checkpoint and the evidence map, and move every older section, unchanged, into a dated history file. Update the links.
2. The true page must answer each of these from artifacts, with a link for each answer:
   - the replay diary's approval date, and the revert in commit `54a6b8d`
   - the three-board test's status
   - the 2026-11-09 decision
   - the newest run manifest
   - what the researcher must decide next
3. Draft the write-once rule for `AGENTS.md`. Keep it to one or two sentences. The researcher approves the exact wording before it is added.
4. Fix the evidence map row that still lists "48-fold signal loss" as evidence. The 2026-11-04 [mistake review](../../research/reports/mistake-diagnosis-2026-11-04/README.md) found that wording claims more than was measured. Fix the row that asks for "olfactory input" for Volume 2 while the approved plan uses eyes, or ask the researcher which one is meant.

- **Done when:** the Property 1 and Property 2 checks pass, `python .github/scripts/check-readme-navigation.py` passes, and the researcher has said the true page back.

### Phase 2: checks on every push

1. A docs check that fails when:
   - a banned label such as "P1" or "LAUNCH OK" appears in a **changed** line of Markdown (history is left alone)
   - the true page is over 400 words, or older than the newest commit that changes a run registration
   - a new `.log` file is added under `research/reports`
2. Add `npm test` to the GitHub workflow.
3. A check that fails when a new source file imports a retired input encoder. The researcher approves the retired list after Phase 3. Until then the list is empty.
4. For each rule now enforced by a check, replace its prose in `AGENTS.md` with one line naming the check. The researcher approves each replacement.

- **Done when:** each check's output is in the ledger twice, once failing on a planted bad example and once passing on the clean tree. Then remove the planted example.

### Phase 3: the input check (the research part)

1. **Proposal, one page.** It covers:
   - the input checks: different moves on one board give clearly different Kenyon-cell patterns; only a small share of Kenyon cells fire for each input; no brain-free shortcut such as total brightness or piece count predicts the answer; the chess fact is readable from Kenyon cells on new boards, better than from the raw input
   - which inputs get tested: Eyes v2, plus at most one other
   - what each outcome changes next

   Leave the cutoffs blank for the researcher. Write down the named question this read-only run answers ("does any input give the brain distinguishable move patterns?") and the feedback-enabled experiment it unblocks, as `AGENTS.md` requires for a diagnostic run.
2. The researcher says the proposal back and fills in the cutoffs.
3. Build the script on the existing runtime and encoders, with no new encoder. Give it focused tests on synthetic fixtures, then the independent review.
4. The researcher approves the specific read-only runs. Run them detached, with a `manifest.json` naming Volume 2 and the chapter.
5. Write the result card. Its first lines say what the result does not show. Then comes one row per check: the measured value, the cutoff, the brain-free baseline, and pass or fail.

- **Done when:** the Property 4 check passes and the result card is linked from the true page.

### Phase 4: plan only (needs its own approval)

A one-page proposal for:

- one shared experiment bench (runner, manifest, auditor and the standard control arms) so a new experiment is a settings file plus one learner function, not a rewritten `-vN` copy
- retiring the unused encoders through the Phase 2 import check
- a current-result box at the top of each report

Write the proposal. Build nothing.

## Stop and ask the researcher when

- a step would move, delete or rewrite a frozen or evidence file
- two documents disagree and the raw artifacts do not settle which is right
- a check can't be made to fail on a planted example
- any process would touch the graph
- this plan needs to change

## Ledger

Keep one record at `documentation/handoffs/fix-inputs-and-docs-ledger-2026-11-23.md`. Each phase gets:

- the paths changed
- each check command with its output
- the review's findings and what was done about each
- the researcher's say-back, quoted as said

Keep it short. Link to evidence rather than copying it.
