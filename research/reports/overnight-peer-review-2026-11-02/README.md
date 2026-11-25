# Overnight peer review of the FlyChess test path

## Result

Four GPT Sol 6.1 reviewers inspected separate parts of FlyChess on 2026-11-02. They reported ten concerns, which combined into eight distinct problems. The review found test and implementation defects, but no scientific result: no fly simulation, training, brain-model run or sealed final-test read occurred. The fixes directed on 2026-11-03 passed software checks, but they do not show that the fly passes a scientific test. Later runs remain blocked by approval, data and one missing local fixture.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Initial peer review | 2026-11-02 | Four reviewers inspected input, fly components, feedback audits and research method. | Eight distinct problems accepted; no experiment ran. |
| Simple-English review | 2026-11-03 | Wording changed; findings and saved test results stayed unchanged. | Review route made clearer; no scientific claim added. |
| Fix package | 2026-11-03 | Researcher-directed code and plan fixes addressed all eight problems. | Software checks passed; scientific claims remain untested and later runs remain blocked. |

## What was tested

The review checked the code and saved records for four areas: chess input, simulated-fly components, feedback and result audits, and research method. The accepted findings are below. Each item states the evidence, limit and required next action.

1. **Same input for capture and non-capture.** Eyes v1 gave identical signals after White's rook moved from a1 to a4 whether a black pawn was captured or a4 was empty. The checked retina had 5,543 eye cells; each input had 308 values, and all 308 matched. The task answers differed. This example was made for the check, not taken from final data, so it does not prove every system fails. Eyes v2 now adds the captured piece at brightness 0.25 and has a collision check. Its test passes 7/7, including the real retina. Real twin pairs still need approval and checking. Evidence: [school input checks](school-input/checks.json), [Eyes v2 design](../../../documentation/design/chess-input/eyes.md).

2. **Empty answer lists could pass.** The old audit checked every supplied answer but did not require all four answers. An empty list therefore passed while checking zero answers. This did not show that the earlier run was empty; saved examples contained four answers per test. The audit now rejects empty, partial and one-candidate lists. A fixed audit of the 2026-11-01 pilot passed with 144 counted answer checks over 720 trials. The exact pre-fix audit is preserved in [audit-long-term-memory-v1-live-as-run-before-fix.mjs.txt](audit-long-term-memory-v1-live-as-run-before-fix.mjs.txt).

3. **A brain-model command skipped safety checks.** A command labelled `check` could run while research was paused, another simulation was active and no memory was free. The review did not start a simulation or show an earlier unauthorized run. The safety code now covers brain-model commands; the Python test suite passes 47/47 and the repeated guard scenario refuses the run.

4. **The pilot changed memory between move scores.** It scored one move, updated stored memory, then scored the next move. The first saved trial has seven memory-changing steps, and a separate calculation changed gain from 1 to 0.872955216483345 and a trace to 0.8646647167633873. This does not invalidate the separate read-only tests, and the review did not measure a changed choice after reversing move order. Future scoring uses `frozenScores`; its test passes 15/15. The pilot is labelled as scored while memory changed.

5. **The eye test used an unreachable strength and lacked a full score rule.** The plan set gain to 1.8 while the inspected learning rule allowed at most 1. This does not rule out another declared condition or engineered memory. Eye test v2 now uses reachable strengths 0.2 and 1.0, an exact measure M and a 10% gate. The score contract fixes MBON05 at -1 and the other four types at 0; the chooser scores every legal move with a fixed temperature and seed. Checks pass 4/4, 2/2, 6/6 and 4/4 on a fake model. The real eye test has not established a result.

6. **The promised en-passant group was impossible.** The old group required a first capture followed by an en-passant recapture, but en passant follows a two-square pawn move that is not a capture. This is a task-definition conflict, not a failed final example. The replacement group uses an en-passant capture followed by an ordinary recapture; its test passes 5/5, and the generator retains real history. Real-history examples still need approval.

7. **Exact recall did not explain new inputs.** The separate answer file returns an answer only when all 308 eye-input values match a stored input. A changed value misses, and a stored positive answer can replace a strongly negative neural score. Exact recall alone therefore cannot establish learning on a different board. It remains a comparison system; `exactRepeats` and `similarBoardRecall` are implemented and covered by the 15/15 transfer-evaluation tests. The memory equation still needs approval.

8. **The transfer and combination tests were incomplete.** The reasoning definition requires many unrelated ideas applied to an unfamiliar problem; the current four input-and-answer pairs do not implement that test. The protocol now states exact tasks, comparison systems, practice budgets, pass scores, stopping rules, necessary ideas and untaught combinations. The answer certificate passes 9/9; the twin-pair generator passes 9/9 and its search/command checks pass 4/4. Phase A must pass before Phases B and C, and the game source and split still need approval.

The review also found no confirmed answer clue in move-marker brightness or legal-move filtering, did not establish training/final overlap, and found no clear saved record for the deleted 15,000-checkpoint review or smoke run 15. A calculation rules out one shared-reference-score repair, not every memory setting. Some sources were read only as abstracts; one source could not be opened. Four AI reviewers are not four independent scientific experiments.

The final software check reported `npm test`: 837 tests, 835 pass, 0 fail and 2 skipped with printed reasons; all 61 new JavaScript tests passed. Python action tests passed 47/47, 12/12, 6/6 and the archive check. At the `early-development-final` tag, the two archived-data tests passed 14/14. The fixture replay remains unavailable because `runs/g0-history-fixture-v1-uninterrupted/checkpoint-000005.json.gz` is not on this laptop. Full output is [npm-test-output.txt](fix-checks/npm-test-output.txt); saved fix receipts are in [fix-checks](fix-checks/).

## What went wrong

- The first file searches used incorrect paths; correct paths were found before conclusions.
- One check lacked a required folder-location setting; it was added and rerun.
- A text scan assumed UTF-8, but two reports used a Windows text format.
- The first link scan included its own result file before it existed; a later scan passed.
- One attempted text replacement matched nothing and changed nothing.
- The first fix wording incorrectly required transfer to use only brain changes. A dated revision restored the researcher's permission for disclosed engineered memory while keeping the reasoning scope unchanged.
- A later run of Eye test v2 stopped because of a pipeline fault; it does not count as a scientific result.

## Additional saved measurements

### Exact-repeat detection

- Evidence: the same transfer-evaluation tests cover exact-repeat detection (a 0.000001 change is not a repeat) and similar-board recall. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-peer-review-2026-11-02/fixes-2026-11-03.md#L84)

### Chance of passing the earlier transfer test by guessing

- The chance of at least 44 correct answers in 60 independent fair guesses is about 0.019702 percent. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/overnight-peer-review-2026-11-02/primary-methodology/report.md#L101)

## Files

- Plan and decisions: [restart plan](../../../documentation/design/research-goals/restart-plan-2026-10-30.md), [approval proposals](../../../documentation/design/research-goals/approval-proposals-2026-11-03.md), [transfer and combination protocol](../../../documentation/design/research-goals/transfer-and-combination-protocol-2026-11-03.md)
- Code and checks: [fix-checks](fix-checks/), [primary feedback audit](primary-feedback-audit/), [primary methodology](primary-methodology/), [school input](school-input/), [school components](school-components/)
- Saved source notes: [input sources](school-input/sources.md), [component sources](school-components/sources.md), [feedback sources](primary-feedback-audit/sources.md), [methodology sources](primary-methodology/sources.md)
- Preserved text and data: [original review wording](original-text-before-simple-english-2026-11-03.zip), [verification](verification.json), [rewrite verification](simple-english-verification.json), [delegation manifest](delegation-manifest.json), [raw file hashes](rewrite-raw-file-hashes.json)
- Run-written evidence: [npm output](fix-checks/npm-test-output.txt), [pilot audit](fix-checks/pilot-audit-with-required-answers.json), [guard check](fix-checks/guard-check.json), [answer check](fix-checks/empty-answer-check.json)
