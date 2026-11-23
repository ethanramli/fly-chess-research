# 2026-11-17: a memory that helps the fly remember without doing its thinking

Volume 3 (*Reasoning*), chapters 4 (*Process*) and 5 (*Evidence*); the no-memory arm serves Volume 2 chapter 3; one failure branch serves Volume 4. Design only: nothing built, nothing launched. [Design](../../../documentation/design/neural-learning/replay-diary-memory-design-2026-11-17.md); [reviews](../../reports/replay-diary-design-review-2026-11-17/README.md).

## 1. The researcher's goal (2026-11-17), as given

"Design a new memory system that the simulated fly can use to learn from experience and potentially support reasoning. Computational memory is allowed; biological realism is not mandatory. The memory may help the fly remember. It must not supply the intelligence we later attribute to the fly." Five requirements followed: define what enters and leaves; keep remembering separate from solving; support continued learning; make the claim defensible with memory-only and simpler-system controls; design before implementation, without assuming v8 is the answer. Later in the session the researcher asked for Problem Solving at deep-in-thought, with GPT-6.1 Sol reviewers on the school Codex account at xhigh effort.

## 2. Pivot: from a store that answers to a diary that only replays

**Before:** every engineered memory so far (long-term-memory v1, memory v2 to v8) answered at decision time. v8 returned the outcome-weighted average of the three nearest stored boards, which is a nearest-neighbour classifier: the store judged the moves. Evidence: raw input 383.2 and random features 362.6 beat the fly's key 349.3 with the same store (v8 `summary.json`, rechecked today: full 349.33, piece-value rule 294.67, all-legal 30.60 against 21.92). In the 2026-11-01 live pilot the store overrode the fly's own scores.

**After:** the replay diary stores only the lessons the fly received (board seen, move chosen, pulse delivered) and its only output is re-living a random old lesson through the fly's eyes and dopamine cells into the fly's own learning rule. It is removed before every test. Reason: a memory that is absent when the fly is judged cannot judge for it; what it can still do during practice is bounded by matched controls.

## 3. Mistakes found in my own check before review

1. **Biased control.** Revision 1's first draft used "recent-only replay" as the matched-practice control. During the B block it replays only B lessons, which adds B practice and speeds the loss of A, so the diary would beat it for the wrong reason. Replaced, before review, by filler replay (same number of steps, no chess content) and a yoked control (the same old-lesson replays, done before B starts).
2. **Overstated interference.** The draft said ideas A (legal recapture) and B (exchange value) "pull in opposite directions". Under the transfer protocol's rejection rules they are consistent under one combined rule; they conflict only for a learner whose connections mix the two features. Corrected: whether this fly is pushed back and forth is unknown and the no-diary arm measures it.
3. **Learner mismatch not stated.** Stage 1 copies the cubic-exit task, which used the learner that produced the forgetting failure, not the current revision-4 learner. Added as a stated limit: a stage 1 pass does not show the diary works with the current learner.
4. **Unverified reference.** The Robins 1995 DOI was written before it was confirmed; the first web search could not confirm it. Crossref then confirmed 10.1080/09540099550039318 (Connection Science 7:123-146). All 17 references were then checked against Crossref or the venue's record.

5. **First review round lost (process mistake).** The three Sol reviewers ran under the school Codex home, whose config lacks the `[windows] sandbox = "unelevated"` setting of the main home. Every local shell read was rejected (`CreateProcess ... Rejected` in the logs), so the reviewers fell back to GitHub, which ends at commit `c240b058` and does not hold today's uncommitted design. Peer and foundational returned REJECT because they could not see revision 1; the skeptic run was stopped. My smoke test had checked only that the model answered, not that it could read a file. Fix: pass `-c windows.sandbox=unelevated`; a one-line file read then succeeded. The blocked outputs and logs are kept in [the review folder](../../reports/replay-diary-design-review-2026-11-17/blocked-attempt-no-local-reads/). The researcher first said switching to the other account was "fine i guess"; I misread that as permission only and relaunched on the school account with the flag. The researcher then said: "the other account. like my other codex account. you can use that". The school reruns were stopped before finishing (their logs, with zero rejected reads, are kept in `stopped-school-rerun/`), and round 1 was run again on the researcher's main Codex account, same model and xhigh effort, after a one-line file-read check passed. A file-watch monitor also raised false error alarms because the logs echo the prompt, which contains the word "limits".

   The blocked foundational review still raised points from the older files that are not about the missing text: replay could move case recall into the fly's connections; remembering lessons does not establish combining them; removal at test is one comparison, not the definition of an acceptable memory; acquisition must come before retention. They are carried into the rerun's adjudication.

## 4. Review round 1 (revision 1, blob `62c72ba4`)

Three GPT-6.1 Sol sessions at xhigh on the researcher's main Codex account, each owning one assumption ([review folder](../../reports/replay-diary-design-review-2026-11-17/README.md)). All three: **approve with required changes**. 14 required changes, none declined, no reviewer contradicting another.

Mistakes in revision 1 that the reviewers found (recorded as mistakes, now fixed in revision 2):

1. **A real leak.** Revision 1 stored board text and superseded entries by exact board equality. The peer reviewer showed, with a graph-free check, that boards differing only in move counters give identical eye input, so invisible details decided which old lessons stayed replayable. Fix: store the delivered input, not the board.
2. **The teaching path did not match the contract.** The existing three-board path teaches certificate-selected moves and has no receipts; the learner delivers input and pulse in one pass, not one after the other. Fix: a four-step lesson boundary and one-pass replay.
3. **Stage 1 could not be copied "exactly".** The cubic task injects normalized Kenyon-cell codes, uses a prediction-scaled teaching level, and judges six-seed medians (retention passes at 0.7199 in aggregate while single seeds read 0.4203, 0.5941, 0.6832). Fix: an explicit adapter contract and per-seed rules.
4. **Controls that did not isolate their rivals.** The moved-timing arm dropped new-block replays; the shuffle changed reward and punishment balance per replay; arms learning from their own choices would see different lessons. Fix: keep every replay, shuffle per event, one fixed teacher-chosen tape for stage 2 (a disclosed clue).
5. **A retention rule that hid losses.** 32 acquired and 30 kept passed the net rule while only 14 of the original pairs needed to survive. Fix: a pair-by-pair kept-share rule and low-point snapshots.
6. **Overclaiming.** A failed mixed-order run was read as "no joint setting exists"; a pass was called "Property 2 with a disclosed aid"; beating one lookup was read as showing the fly, not stored cases, did the work. Fixes: feasibility witness only; renamed assisted retention; full-history case recall and a random-feature learner added; attribution limited to the listed controls.

## 5. Round 2 and the lead's recheck

Round 2 (each reviewer resuming its session to check its own findings and the changed text) stopped at the main account's usage limit before writing anything ("try again at 11:16 PM"). Logs: `round2-usage-limit/`. I ran the checks myself, disclosed as not independent ([lead recheck](../../reports/replay-diary-design-review-2026-11-17/lead-recheck-round2.md)), and found one more mistake of mine: revision 2's event-shuffled arm still permuted pulses across the whole run, which changes per-block counts despite its own description. Revision 3 (blob `72fcbec9`) fixes that and three small omissions. Revision 2 is preserved byte for byte (blob `5e22be79`, reconstructed and hash-checked). The reviewers' round 2 on revision 3 is queued for 11:20 PM.

**Revision 4 (2026-11-17, evening).** The researcher said: "well yeah keep going bro. i dont see a design yet". Recorded as a writing mistake of mine: revisions 1 to 3 specified the system inside rules and test protocols, so the system itself (what the module is, its interface, its data, where it sits in the practice loop) was hard to see. Revision 4 (blob `99df41e4`) adds "The design on one page" near the top: a picture, the module's three-operation interface and what it deliberately lacks, the data, the practice loop in pseudocode, a worked example of admission, eviction and replay, and the files to build. It restates sections 4.1 to 4.8 and adds no rule. Revision 3 is preserved (blob `72fcbec9`). The queued reviewers now receive revision 4 and are asked to check that the page adds no rule and opens no path from the diary to move scoring.

**Revision 5 (2026-11-17, before the reviewers' round 2).** The researcher asked: "and the 3 subagents approved this one?" Answer given: no; they approved revision 1 with required changes and have not checked revisions 2 to 4. The researcher then said "keep going until each peer reviewers approves" and set that as the goal. While waiting for the usage limit, my second hostile read found six gaps (section 12 of the design), the most important a mistake of mine: section 7.2 claimed identical online lessons while letting stage 1 arms choose for themselves. Fixed by yoking every added stage 1 arm to the diary arm's choices. Revision 4 preserved (blob `99df41e4`); revision 5 is blob `0c71bb4d`; the queued round 2 now reviews revision 5.

**Revision 6 (2026-11-17, before the reviewers' round 2).** The researcher said: "you can deep in thought solo in teh eantime". The solo pass rebuilt the decisive numbers from raw records and found two mistakes of mine. (1) The filler, no-pulse and event-shuffled controls also changed replays during the first block, so they would have learned idea A less well; the diary could then beat them on learning rather than keeping. (2) Stage 1 required the diary to stop delay losses that happen with no lessons, and so with no replays; raw per-seed delay ratios (0.5941, 0.6832, 0.4203 below 0.70) show this loss is real but outside the diary's mechanism, so a working diary would have failed stage 1. Both are fixed; see section 12 of the design and the [recheck file](../../reports/replay-diary-design-review-2026-11-17/lead-recheck-round2.md). Revision 5 is preserved (blob `0c71bb4d`); revision 6 is blob `0b57e460`, and the queued round 2 now reviews it.

**Round 2 on the school account.** The researcher said "no just continue man idk why ur waiting". The main account was still limited (rechecked: "try again at 11:16 PM"), so I asked which account to use; the researcher chose the school account now. The queued 23:20 job was stopped. Each reviewer runs as a new session on the school account, with its round 1 prompt and review pasted in, because sessions do not move between accounts. Process mistake recorded: I queued a 1.5-hour wait instead of offering the available fallback straight away.

**Round 2 result and revision 7.** On the school account, the scientific skeptic returned "approve with required changes": four of its five round 1 findings resolved; filler damage still open because filler was judged against the no-diary arm, which learns A without replays; a new finding that dropping unknown boards separately per arm can manufacture an all-legal advantage (90 of 183 against 90 of 192); and an optional finding that the learners' learning-rate sweep does nothing, because with weights starting at zero a rate only rescales scores. All three adopted in revision 7 (blob `8d1fc4f2`): a "no old replays" arm as the reference, a fixed denominator with worst-case scoring of unknown boards, and no learning rate. The peer and foundational reviews were cut off by the school account's weekly limit (until 2026-11-20 19:21) before writing anything. All three continue at 23:17 on the main account, resuming their round 1 sessions.

## 6. State and next step

- Design revision 3 is complete: seven designs compared, the recommended design specified (entry, exit, capacity, eviction, correction, forgetting, persistence), shortcuts audited, assumptions and rivals listed, tests and failure conditions fixed before any data.
- Nothing is built or run. Properties 1 and 2 remain unmet; the diary can at most give assisted retention for Volume 3.
- Needs the researcher: approve the design or pick another; approve replay as an amendment to the feedback rule; approve stage 2's teacher-chosen tape (design section 11).

## Review rounds 2 to 6, 2026-11-18

**Result:** all three reviewers approve revision 10 (blob `0f85af7b`). Details: [review folder](../../../reports/replay-diary-design-review-2026-11-17/README.md).

**Mistakes and pivots in this stretch:**
1. The round 2 reviews queued for 2026-11-17 23:17 on the main account were stopped when the session ended. They wrote no verdict, and their logs are kept as `*.rerun.log`. The rerun on the main account was then stopped too. The user asked for the school account at medium effort, and switched away from xhigh.
2. The first medium run on the school account needed fresh prompts, because sessions do not carry across accounts. Round 4 and later resumed each reviewer's school session.
3. Revision 8 was edited into revision 9 without saving it as its own file. The edit scripts are the only record of revision 8's changes.
4. The bash heredoc for an edit script failed on quoting. The scripts were then written with the file tool.
5. Reviewer findings changed with each revision: stage 3 control inputs, case-recall stores, pulse-free tape rows and the normal-draw check each took more than one round to close. The final approvals come from round 6, on revision 10.

**Why:** the approvals cover the design text only. Nothing has been built or launched, and the researcher must approve the design and its three decisions first.

## Stage 0 build, 2026-11-18

Built the diary module and its checks after the user said "build it". Scope was stage 0 only, which the design allows before any graph run. Checks pass 9 of 9. Gaps: the design's exact worked example (L1 to L6) is not reproduced by a test, because it depends on specific random draws; the reservoir check is reduced in size; the stage 1 adapter, the receipt audit and the known-answer normal draws are not built. Nothing has been run on the fly.

## 2026-11-23: goal set, and a mistake in reading the approval

**Mistake.** At session start I told the researcher the design still needed their approval (decisions 1 and 2), and wrote that into the checkpoint. The decision log already recorded their approval of revision 11 and all three decisions on 2026-11-18. Cause: I read the checkpoint and review folder, which were stale, and not the decision log. Fix: checkpoint corrected the same day; on orientation, the decision log is now read alongside the checkpoint.

**Goal.** The researcher said "run a long term goal for us to do thsi". Taken as the go for stage 1's graph runs. Goal prompt: [replay-diary-goal-prompt-2026-11-23.md](../../../documentation/design/research-goals/replay-diary-goal-prompt-2026-11-23.md).

**Found missing before any run:** the stage 1 protocol file (section 7.3 requires it), the receipt auditor `audit-replay-diary-v1.mjs`, and a `python actions` registration. The stage 1 runner `run-replay-diary-cubic-v1.mjs` exists, marked unverified.

## 2026-11-23: stage 1 build checked against the design, code review round 1

**Found on reading the unverified runner (before any run):**
1. Its wall guard was 3 hours; the design estimates 6–7 hours. It would have stopped every full run. Now 14 hours.
2. Two arms of design 7.3 were missing (the yoked no-diary arm and the feedback-cut arm), and six probe arms that 7.3 excludes from stage 1 were included. Fixed: 12 arms as the design lists.
3. The stage 1 pass rules were not computed anywhere; the summary computed only the original marks. Now a pure rules module with tests.
4. No stage 1 protocol file, no auditor and no registration existed. Written: [protocol](../../reports/replay-diary-stage1-2026-11-23/protocol.md).

**Codex round 1: DO NOT LAUNCH**, five required fix groups ([review](../../reports/replay-diary-stage1-2026-11-23/code-review-r1.md)). All five were accepted. Two were mistakes of mine in the new code:
- My auditor could pass a run with zero frames in the added arms.
- My damage rule counted an item the control never learned as forgotten.

The others: snapshots taken after replays (design 4.3 says before), diary state never saved, and a resume that could silently mix runs. All fixed before any data; the protocol lists the amendments.

**Process mistake.** I edited the pinned protocol while a smoke run was going, so that run would have failed its end-of-run pin check. I stopped it and restarted the smoke run on the final files. Rule kept: no edits to pinned files while a run is live.
