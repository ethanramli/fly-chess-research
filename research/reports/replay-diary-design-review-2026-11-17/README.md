# Replay diary design review

## Result

Three reviewers examined the replay diary design before the build. All three approved revision 11 on 2026-11-18 after seven review rounds. Their decision concerns the proposal and contains no learner result. If the tests succeed, they can show that replay helps the model keep old answers. Showing reasoning still requires tests on unfamiliar combinations. [Current status](../../../documentation/current-status.md)

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| 1 | 2026-11-17 | Initial replay-diary proposal | Three reviewers: approve with required changes; 14 required changes |
| 2 | 2026-11-17 | Adopted round-1 findings | Superseded after lead found control-count and omission errors |
| 3 | 2026-11-17 | Fixed shuffled-pulse counts, unknown trials, checkpoints and stage naming | Ready for further review |
| 4 | 2026-11-17 | Added the one-page design view | No new rule; researcher said “i dont see a design yet” |
| 5 | 2026-11-17 | Fixed six gaps from the lead's second read | Ready for the next review |
| 6 | 2026-11-17 | Rebuilt key numbers and corrected replay-control and stage-1 scope | Ready for the next review |
| 7 | 2026-11-17 | Adopted the scientific skeptic's round-2 findings | Four of five round-1 findings resolved |
| 8 | 2026-11-17 | Adopted the three round-2 review findings | Further review required |
| 9 | 2026-11-18 | Adopted round-5 findings | Foundational reviewer approved; two reviewers required changes |
| 10 | 2026-11-18 | Adopted round-6 findings | All three reviewers approved |
| 11 | 2026-11-18 | Clarified control tape source and review status | All three reviewers approved |

## What was tested

This was a read-only design review for Volume 3, *Reasoning*, chapters 4 (*Process*) and 5 (*Evidence*). The no-diary arms also serve Volume 2 chapter 3 (*To Learn*); a mixed-order failure can inform Volume 4 only with a separate proof. The researcher's exact goal was: “The memory may help the fly remember. It must not supply the intelligence we later attribute to the fly.”

The proposed diary stores only a lesson's received `stimulus` and teaching pulse, replays one earlier lesson through the fly's own learning rule, and is absent during every test. It has no board query, similarity search, score, chess search or move recommendation. Stage 2 uses a seeded, teacher-chosen tape; stage 3 returns to the fly's own choices. Controls match extra practice, moved replay timing, shuffled events, filler, no pulse, full-history case recall and a random-feature learner. Tests require all-legal choices, offset-cancelled margins, disjoint development families and unseen combinations.

The review rebuilt these numbers from the preserved records: six-seed delay-ratio median `0.7199`; per-seed ratios `0.7566`, `0.5941`, `0.6832`, `0.8118`, `0.8714` and `0.4203`; the stage-1 margin changed from `0.140130` to `-0.020325`; the cubic-exit run took `6,157 s` at `299 MiB`; v8 scores were `349.33`, `294.67`, `30.60` and `21.92`; stage 2 needs about `72,000` forward passes per run, `216,000` for three runs, and about `22.5 hours` at `0.375 s` per pass; guessing `32/48` pairs has probability `1.47%`; and the design's `0.70` cutoff remains explicit. These are design-review inputs, not learner results.

Revision 1 cited an earlier retention ratio of 0.52, rounded from the memory continuation result. In that earlier experiment, three of six seeds lost an unrelated answer after reversal. Revision 2 proposed a delay cutoff of 0.7 and considered learning rates 0.01, 0.03, 0.1, 0.3 and 1 for simple learners. It also estimated time at 0.37 seconds per pass. These values describe earlier drafts. The current plan owns the final comparison and cutoffs.

## What went wrong

- The first school-account review could not read local files; the smoke test checked model response but not file access. The run was stopped, the account was changed, and blocked logs remain.
- Revision 2 shuffled pulses across the whole run and changed per-block counts. Revision 3 shuffles within each block.
- Unknown-verification trials could have entered the diary; the design now skips the lesson and replay.
- Checkpoints were not explicitly before replay or diary-free; the design now states both conditions.
- Replay controls changed the first learning block, confounding learning with retention. Revision 6 makes them start the second block in the same state.
- Stage 1 asked replay to prevent delay loss when no lesson and no replay existed. Revision 6 limits that test to “not worse” and counts benefits only after new learning.
- The original wording could call assisted retention Property 2 or reasoning. Revision 11 labels it assisted retention and leaves those claims open.
- The review cannot exclude every possible replay-trained case classifier. The claim is limited to the listed controls and requires stage-3 transfer evidence.

## Files

- [Earlier measurements](earlier-measurements.md) gives exact recorded values with links to the original context.

- Plan: [replay diary memory design](../../../documentation/design/neural-learning/replay-diary-memory-design-2026-11-17.md)
- Earlier designs: [initial proposal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/design-revision-1.md), [first response to review](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/design-revision-2.md) and [revision before final approval](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/replay-diary-design-review-2026-11-17/design-revision-10.md).
- Review run logs and blocked attempts: this folder's `.log` files and subfolders; they are preserved as written.
- Raw learner results: none from this review.
