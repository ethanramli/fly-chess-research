# Overnight inputs and documentation ledger

The work starts from main at 54a6b8d. The goal, handoff index and longer checkpoint came from the researcher's uncommitted drafts and were copied to this branch in e88c167. The main checkout retains those drafts.

## Measure the starting point and check the worker gate

Paths: the slop meter, Git snapshot reader, worker gate and disposable gate fixture under .github/scripts, plus the [worker rules and card format](fix-inputs-and-docs-2026-11-23/worker-rules.md).

Commands use the existing Python interpreter with -B and UTF-8. The JSON output of measure-slop.py --revision main --json, checked against its text mode, gave the following starting point.

| Measure | Tracked starting point | Why the goal's estimate differs |
| --- | ---: | --- |
| Markdown words outside archive | 1,022,636 | The goal rounded to roughly 1,020,000. |
| Raw report log and text words | 1,398,528 | Counts whitespace words in all tracked log and text blobs under reports. The goal's approximately 1,330,000 has no exact inventory. |
| Replay diary review raw files and words | 36 and 795,988 | Counts tracked log and text blobs in that one folder. The goal's 84 and roughly 900,000 have no file list. |
| Changed Markdown files since restart | 705 | Counts unique surviving Markdown paths outside archive from changes since October 30, midnight Jakarta time. The earlier 610 has no revision or path list. |
| Coded labels and approval stamps | 1,509 and 50 | Counts every lexical match in those paths, including historical text, figure and cell names, and examples. The 167 labels have no supplied expression. The stamp count matches. |
| Repeated property sentence | 13 | Matches. |
| Status length | 654 words | November 9 is still its opening decision and November 18 is the latest update. The November 18 note still says approval is pending. |
| Checkpoint length and headings | 4,578 words, 28 headings | Main predates the new opening. The supplied working copy adds the November 23 opening and directions. |
| Agent instructions | 3,649 words, 37 lines with rule words | The word count matches. The line count uses one hit per Markdown line, whereas the goal counts 49 statements. The sole current workflow check is README navigation. |
| Test files | 213 matched by the test command | There are 215 test files under the tests tree. Two fall outside the seven folder globs in package.json. |
| Input encoder modules | 17 | Matches after excluding the guide, picture data and license. |
| Version-named codebase files | 315 | Counts version numbers separated by hyphens, underscores or a file extension. The goal's 317 has no supplied expression. |
| Newest run on this machine | November 8 dry run, complete | Matches the artifact and the latest checkpoint. The older November 14 note describes a replay on another machine. |

The newest manifest is at runs/fly-connections-memory-2026-11-08/fly-connections-memory-v1-dryrun/manifest.json in the original checkout. This check read the manifest only.

Command: python -B .github/scripts/test-worker-gate.py. Exit zero. The separate Sol high reviewer's five results produced these rejection outputs in a disposable repository.

| Result | Gate output |
| --- | --- |
| Changed number | facts kept: missing 17 |
| File outside scope | allowed paths: scope/outside.txt |
| Recorded pin edit | protected paths: .codebase/scripts/runtime/lesson-pause-control.mjs |
| Invented quote | exact quotes: quote absent at scope/allowed.txt:1, Verified 71 boards. |
| Too many lines | line cap: 2 > 1 |

The pinned case uses line 24 of the real curriculum registration. The reviewer checked its SHA-256 against the original source. The fixture changes only its temporary copy.

Other fixture outputs: missing worker trailer, binary diff, changed filename and reference, moved-line change, additional coded label, command exit 7, bad job, missing measure output, untracked file and overlapping path all rejected. Exact quote and clean allowed edit passed. The audit found one worker commit with a matching receipt, then rejected it when the ledger was empty.

Independent Sol high closing review and response:

- Untracked files could affect checks. The gate now requires a clean result checkout, including ignored files, and external card inputs and ledger.
- The fact parser missed names, spaces, reference links, and decimals beginning with a dot. It now checks those forms, and a fixture shows each old fact in the rejection output.
- An incomplete receipt could pass audit. The audit now requires the ordered fixed rules, the card's applicable rules and its commands.
- Pin detection needed broader coverage. The gate checks tracked JSON manifests and registrations by name, resolves repository and document-relative paths and aliases, and compares the changed existing blobs' Git object IDs and SHA-256 values with recorded hashes. It conservatively treats other recorded paths in those hashed records as protected. Non-JSON evidence paths remain lead review.
- The meter omitted the review-folder subtotal and counted test files outside the real command. Both counts are now present. The table explains the older baseline and the status mismatch.
- Provenance and binary checks lacked planted failures. The added cases both rejected. The worker instructions specify resolved executables and npm.cmd on Windows.
- The map omitted the journal and decision-log obligations. The updated map assigns both to the lead. This ledger is the dated scoped handoff for implementation mistakes. The research direction has not changed.

November 23 implementation record. The requested scratch folder had no repository. The first separate checkout failed on a long archive filename. No experiment ran and the original checkout was untouched. The lead recovered in a shorter checkout using Git's long-path option. The first fixture attempt also raced the checkout, so the fixture now obtains the exact registration and source from Git objects. Both five-case runs passed after that correction and after the review fixes.

Researcher say-back: due in the morning. Cards sent, accepted and rejected in this phase: zero.


## Make one current page

Paths: the current status, checkpoint and two dated histories.

### Local revert evidence

Command: git show --format="%h %s" --stat 54a6b8d. Output starts with “54a6b8d Revert today's replay diary stage 1 work at the researcher's request.” The stat shows the stage-one runner changed back and the new audit, rule and focused-test files removed. The full local SHA is 54a6b8df56b0ab497797b7d107fcb5860c57c5cb. The November 18 approval is in the [unchanged notes](../next-checkpoint-history-through-2026-11-18.md#update-2026-11-18-design-review-outcome).

### Newest local manifest evidence

Command: list runs/**/manifest.json by LastWriteTime on the original machine checkout, then read the first JSON. First result: November 8, 2026, 23:41:22 local, runs/fly-connections-memory-2026-11-08/fly-connections-memory-v1-dryrun/manifest.json. Its schema is fly-connections-memory-v1-run and its status is complete. The replay cited on November 14 was recorded on another machine.

### Checks and review

The Git byte comparison against 735e678 returned “Both history bodies match the original bytes in Git.” The starting checkpoint in that revision is 4,890 whitespace words, compared with 4,578 on main and the draft's approximate 4,838. The check's first pass measured 171 status words and 354 checkpoint words before the link and evidence map polish below.

python .github/scripts/check-readme-navigation.py returned “Checked 1381 local links across 71 maintained README files.”

The write-once draft and the Volume 2 input choice are reserved for the [morning decisions](fix-inputs-and-docs-2026-11-23/morning-review.md). The corrected evidence row links to the [November 4 mistake review](../../research/reports/mistake-diagnosis-2026-11-04/README.md), which says the statistic compares distances across separate neural populations. It cannot establish a loss of information.

First wave: the linter passed three cards. The first isolated Luna dispatch on the primary account returned “Unable to resolve the parent checkout commit.” The session belongs to the T3 scratch project, whose workspace has no Git checkout. No worker started. The second find and measure launches were held, and the wave could not expand. Cards created and linted: three. Sent: zero. Accepted: zero. Rejected by gate: zero. The lead checked the two wording sources and local registration history directly.


Independent Sol high closing review. Replaced the remote-only revert URL and the unlinked manifest path with direct links to the local evidence above. Used the dated report anchors, restored the inbound history anchor on the live checkpoint, and replaced duplicated resource and example counts with links. The next decision links to the input work and gives cutoffs and exact-run approval explicitly. The morning packet keeps the November 9 choice ahead of run approval. The researcher has yet to say the page back or approve the write-once wording.

Write-once check. The two live pages refer the reader to the source reports for scores and limits. The moved historical prose intentionally retains identical bytes. The required instruction wording is a draft pending the researcher.


## Run the repository checks on every push

Paths: the workflow, docs check, encoder import check, empty retirement list, check exercise and checker guide under .github.

python -B .github/scripts/test-overnight-checks.py exited zero. In disposable repositories it reported each rejection: a new coded label and stamp, 401 status words, a status older than a registration and older than a deletion, a new report log, a newly added coded line in a history file and two forms of a retired import. It also passed unchanged old wording, a repaired status, an unchanged line moved to history, a commented-out import and the empty retirement list. The navigation check rejected README.md:6 with “untracked link target missing.md” in a disposable repository and passed on the branch.

npm test with the disposable failing assertion selected it by name and exited one. That first run also found tests that read existing local files, yielding 81 failures including the plant. The plant was removed. The full branch check uses byte-identical copies of 11 recorded chess data and cache fixtures in the separate checkout. The original run files are untouched. A GitHub-hosted checkout has no access to those local inputs. Provisioning them there needs a researcher decision before GitHub can be expected to report the full suite green.

Independent Sol high closing review. The workflow originally skipped later checks after an earlier failure. The independent steps now run when their own setup succeeds. Registration freshness now searches history, including deleted paths. The retired rule now covers literal import targets with comments or query and fragment suffixes. The fixtures exercise those changes. A computed module name is outside the import scanner's coverage and remains a code review check. The original work order contains deliberately banned examples, so its first publication is exempt only when the complete blob matches the original. Later edits stay subject to the check.

November 24 implementation record. The first disposable navigation setup used the wrong PowerShell conversion. The corrected plant produced the expected missing-target error. The first full test attempt revealed the excluded local files. Their absence exercises no scientific gate. The lead verified them from the original checkout and used copies for local tests.

Researcher say-back and exact instruction wording are due in the morning. No cards sent, accepted or rejected in this phase.


## Build the input check and leave the run paused

Paths: the input proposal and its index under documentation/design/chess-input, the reader and metrics under .codebase/scripts/chess-input, the synthetic test, the paused input-pattern-registration.json, result layout, and current status.

Read the earlier fly-connections, engineered-memory, seeing and Eyes test reports and the three-board protocol. The references document dense activity in the earlier default circuit, a brightness shortcut, one narrow piece comparison, and an inconclusive safe-capture test whose prerequisite failed. The three-board test changes the circuit and how it reads cell activity. The new check is a screen of the default circuit. It uses the existing Eyes v2 encoder and needs no scientific assumption from an outside paper.

Command: node --test .codebase/tests/chess-input/input-pattern-metrics.test.mjs. Output: three passed, zero failed. It covers a useful pattern, an input that fails all four checks, a mixed game family, a duplicate position and missing cutoff.

Command: node --check .codebase/scripts/chess-input/run-input-pattern-check.mjs. Exit zero.

Command: review the packet with the existing verifyPacketBoard function and no graph imports. Output: sixteen boards, sixteen positions and sixteen games, with eight fit and eight held-out. The independent reviewer also found 32 distinct stored Eyes v2 input hashes for the selected captures and no cross-split or opposite-label input collision. Neither check made a model observation.

Command: invoke the exact node command in the registration while paused. Output: “Registration is paused or missing exact run approval.” Exit one. The runner refused before importing the graph runtime and created no run output. The registration contains the exact detached invocation, the wait, graph process and fresh-output checks, and the expected time. The estimate uses a prior pathway pass time as a rough planning number.

Independent Sol high closing review. The original draft implied that a screen of the default circuit settles the pending three-board test. The proposal now names the same-circuit feedback comparison it would inform, explains the quiet-circuit difference and keeps that configuration decision open. The shortcut check now reports higher and lower fixed directions. The proposal says piece count is held equal by design. The runner checks model settings and refuses vacuous maximums or an activity threshold at saturation. The registration specifies the serial preflight and exact detached command, and the runner can create a missing parent while refusing any preexisting run directory.

Deferred by the overnight instructions. The researcher must agree to the circuit, set the blank cutoffs, and approve an exact run. There are no measurements or result card yet. The status page links the empty result layout. No cards sent, accepted or rejected in this phase.


## Propose a shared bench

Path: [shared bench proposal](fix-inputs-and-docs-2026-11-23/shared-experiment-bench.md), linked from the handoff index. The lead's word count is 345. It describes the settings, one learner function, runner, manifest, independent audit, standard controls, retirement check and current-result box. It serves Volume 1, chapter 4. No bench implementation was added.

Independent Sol high closing review. The first draft did not name a chapter and allowed matching only when convenient. The new text names Experimental Process, calls for independently verified informative feedback, matched exposure and timing for controls, and no event for unknown verification. The handoff index links the proposal. The researcher decides whether to proceed with a design pass.

Retirement inventory: compared the seventeen encoder module names against tracked references under the main source and script folders. Sixteen have at least one textual reference there. The third public attack-map draft has zero, with an existing focused test import and older draft documentation. This is the narrow candidate for the researcher to evaluate. The approved list remains empty and existing paths are preserved. No cards sent, accepted or rejected in this phase.


## Compare the phases

Command: python -B .github/scripts/measure-slop.py --revision REVISION --runs [original local runs directory] --json, from the overnight checkout. Selected values from the output:

| Revision | Markdown words | Raw report words | Coded text matches | Stamp matches | Status words | Checkpoint words | Test files | Encoders | Version-named files |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| e88c167, copied work order | 1,026,249 | 1,398,528 | 1,512 | 54 | 654 | 4,890 | 213 | 17 | 315 |
| f78ebce, gate ready | 1,028,103 | 1,398,528 | 1,512 | 54 | 654 | 4,890 | 213 | 17 | 315 |
| e036a8f, current pages | 1,028,407 | 1,398,528 | 1,512 | 54 | 188 | 313 | 213 | 17 | 315 |
| 3a39f01, push checks | 1,028,891 | 1,398,528 | 1,512 | 54 | 188 | 313 | 213 | 17 | 315 |
| 87da97b, paused input check | 1,030,098 | 1,398,528 | 1,512 | 54 | 188 | 313 | 214 | 17 | 315 |
| 9b1f9c2, bench proposal | 1,030,638 | 1,398,528 | 1,512 | 54 | 188 | 313 | 214 | 17 | 315 |

The word total includes the new handoff and linked evidence. The code and stamp counts are steady after importing the original work order. No one changes archived text to lower those counts.

### Frozen path check

The conservative worker path check flagged the living current-status page because three older manifests mention that path. The three recorded hashes are different from the page on main and all three match exact historical Git blobs at df86eeb, 4592fcb and a1a1ad7. Each is still available at its original path in its recorded revision. The lead followed the goal's explicit instruction to update today's current page. No recorded snapshot or manifest was modified. A worker card still cannot edit that path.

## Verify the branch and handoff

- The reviewed branch is fix-inputs-and-docs-2026-11-23. Main still resolves to 54a6b8d and its original three draft edits remain in the original checkout. There is no push.
- git diff main --stat reports 32 allowed paths. The protected-path comparison produced no changes to AGENTS.md, archive, raw report paths, existing Python actions or runs. The live status exception is documented above. git diff main --check exited zero.
- python .github/scripts/check-readme-navigation.py returned “Checked 1388 local links across 71 maintained README files.” Walking the six current reader pages verified another 52 tracked link and heading targets.
- python -B .github/scripts/check-docs.py --base main returned “Documentation check passed (188 status words).” The retired-import audit returned “Retired encoder check passed (0 retired, 2 new source files).”
- python -B .github/scripts/accept-worker.py --audit-ledger returned “Ledger audit passed: 0 worker commits have a matching passing receipt.” The independent negative audit fixture on a real test worker commit is recorded above.
- The morning packet starts with decisions, followed by blockers, five phase notes, then worker counts. Its wrapped text fits within four pages. It passed the plain label check.
- The input test registration has 22 matching pins, all cutoffs blank and no approval. The exact command refuses while paused and writes no run. A synthetic brightness reversal scores zero in the higher direction and one in the lower direction. The shortcut check correctly fails it.

The intervening npm test run with eleven fixture copies reached 1,253 passing and five skipped tests. Its sole failure was the existing later-audit pin check, which could not open the local November 6 game selection under runs. Static inspection showed that it also checks that game's move file, position file and two earlier result partitions. The lead added five byte-identical copies to the separate checkout and kept the original files and recorded paths intact. This is why the hosted check needs an approved source for all sixteen inputs.


Final npm test on the overnight branch, using the Windows npm launcher, exited zero. Output: 1,259 tests, 1,254 passed, zero failed, five skipped, zero cancelled. Duration: 1,170,127 ms. The local fixture inputs matched their originals after the test. The planted file was absent from the final run.
