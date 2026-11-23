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

