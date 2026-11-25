# Which earlier chess inputs changed the model's choices?

## Result

One early input changed saved activity without changing which move the model preferred. Four later inputs each met the assigned-answer test: put the rewarded answer first, then switch to the other answer when its reward changed. In a matched comparison on a real puzzle, both inputs still put a move that missed mate first. This Volume 1 comparison distinguishes learning an assigned answer from choosing among all legal moves.

## Versions

| Comparison | Date | Result |
| --- | --- | --- |
| Board action input | 2026-10-05 | Measured distinct responses in a read-only panel. |
| Board cue learning | 2026-10-05 | Failed the two-choice learning criterion with its original output. |
| Relative and matched input checks | 2026-10-06 | Four inputs passed the arbitrary association checks. Both tested puzzle representations failed the full legal ranking. |
| Slider and public context cues | 2026-10-07 to 2026-10-08 | The software distinguished selected inputs. The untrained activity did not consistently rank the tested relation. |

## What was tested

### Board action input panel

Completed engineering evidence: [raw panel, audits and tail resume](../../../archive/early-development/research/reports/chess-cue-panel-v1-2026-10-05/README.md). All 92 board/action inputs have distinct GF responses within their own position, with one cross-position alias (91 response pairs globally). The new frozen calibration retains 23/23/18/17 distinct scores across the four positions. All four repeats and one-candidate tail resume reproduce exactly; hashes remain unchanged. Forty-six tests pass. Signals are small and some calibrated scores tie; unseen learned-state range and useful choice polarity remain untested. No puzzle feedback reaches memory through this input probe.

### Learning with overlapping board cues

Completed result: [raw report, independent audit and diagnostics](../../../archive/early-development/research/reports/chess-cue-association-v1-2026-10-05/README.md). Overall acceptance fails: acquired and reversed GF choices are correct in only 3/6, and no informative seed changes its choice from baseline in either phase. All 384 updates audit correctly; persistence/reset/restoration, controls and fixed state pass. Five reversal effects exceed controls but do not achieve the required choices. Removing clipping diagnostically still yields 3/6 in each phase, while MBON diagnostics yield 6/6 acquisition and 5/6 reversal; neither can replace the frozen decoder/gates. Common-cell interference and readout preference need causal investigation. This result prevents treating the new cue/calibration interface as a working learner.

Later diagnostic: [60 memory-subset interventions](../puzzle-memory-diagnostics/README.md) retain only unique, shared or other cells' efficacy changes, alongside intact and naive controls. None changes a decoded choice; all remain 3/6 in each phase. Resetting shared state after training does not rescue behavior, but does not rule out interference while learning or nonlinear interactions. Every mask audits correctly and intact/naive numerical responses reproduce exactly. No new learning rule or acceptance was substituted.

### Candidate-relative cue panel

[Raw results and exact commands](../../../archive/early-development/research/reports/relational-cue-panel-v1-2026-10-06/README.md): 214 read-only presentations, 52 exact transformed candidate pairs, four independently checked outcome contrasts, eight exact repeats and a one-candidate resumed prefix audit. All candidates have distinct cues/scores within each board. Original-board mean cell Jaccard is 0.51614 absolute versus 0.28335 relational. However relational stimulates 14–15 cells at total current 21–22.5, versus absolute 16–17 at 24, so this is not a matched-dose learning result. Fifty-five tests pass. Main: 115.44 MiB RSS, 119.482 elapsed seconds, 57.452 CPU seconds, heap 256/duty 0.5.

### Four matched association inputs

2026-10-06 execution update: original-input variant is live in research/reports/compartment-input-original-2026-10-06 after authoritative process inspection found no other graph run. Completed first-seed informative and punishment-only jobs; published checkpoint00105 confirms pinned variant identity and 48 acknowledged trials. Frozen source/protocol archives match checkpoint hashes. Full gates and independent recovery audit remain pending. Run remaining variants only after this invocation is terminal; do not modify shared sources during the comparison.

2026-10-06 independent input audit: all 48 declared cues pass independent public-geometry/projection/dose reconstruction (no encoder/model imports). Two-cue shared-cell ranges across six seeds: original 5-6, conjoined 0-1, balanced 4-7, conjoined-balanced 1-3. This verifies reduced direct overlap from conjunction in this panel, not propagated specificity, learning, transfer or a selected winner. Raw evidence: archive/early-development/research/reports/compartment-input-preflight-2026-10-06/README.md. Original full-graph variant remains live; shared sources/gates unchanged.

#### Original relational-input association complete
Original variant passes all seven frozen gates on six fresh seeds; acquisition/reversal/ranking switches 6/6 and all absent/shuffled phase comparisons p = 0.015625. Record/prefix audits pass 480 transitions/384 enabled updates and exact recovery with zero new evaluations. Report SHA-256 9647b9c1cd0311a237c7ddd38691a88b07754de19331c4a5240388f3d2e5fdd8. Complete invocation: 102.96484375 MiB RSS/632.5162998 s elapsed/337.078 s CPU/840 evals. This constrains diagnosis: original input at puzzle dose can learn two-cue associations, but useful all-legal puzzle learning/transfer remain unproved. Raw evidence archive/early-development/research/reports/compartment-input-original-2026-10-06/README.md. Conjunction-only variant started serially after original and prefix invocations were terminal; remaining variants and comparison results pending. Shared sources/gates unchanged.

#### candidate-conjoined input association
Candidate-conjoined variant passes all seven gates on six fresh seeds, acquisition/reversal/rank switches 6/6, and all four effect tests p = 0.015625. Independent record/prefix audits pass 480 transitions/384 updates and exact receipt recovery, with zero new evaluations. Report SHA-256 ae32b40ae6388c31fcee5f845d49f2344aed321a13967f499f3807f2a47852a9. Resources: 107.54296875 MiB RSS/665.8821585 s/363.047 s CPU/840 evals. This exploratory result does not establish superiority over baseline or puzzle transfer; variant gates separate are not a between-input statistical test. Raw evidence archive/early-development/research/reports/compartment-input-conjoined-2026-10-06/README.md. Next balanced-eligibility variant started serially after main and recovery runs terminal; two remaining variants pending.

#### balanced-eligibility input association
The balanced-only variant passes all seven frozen computational gates on six fresh seeds: acquisition/reversal/ranking switch 6/6, and all four absent/shuffled effect comparisons p = 0.015625. Independent record and pending-receipt audits pass 480 transitions/384 local updates; replay is exact with zero new evaluations. Report SHA-256 599af4ca2cb3087fac4a2a0608e10aa2dafe4ed3d5202bdaa909ced969fb01da; 107.6484375 MiB peak RSS, 497.6856848 s elapsed, 283.938 s CPU, 840 evaluations. Raw evidence: archive/early-development/research/reports/compartment-input-balanced-2026-10-06/README.md. This is an engineered two-cue association result only, not biological validation, chess reasoning or transfer. It is not a statistical comparison against the other variants. The final conjoined-balanced condition is now running serially; preserve its frozen inputs and finish its audits before comparing conditions.

#### four-condition input association comparison
The final conjoined-balanced variant passes all seven frozen computational gates: acquisition/reversal/ranking switches 6/6, and all absent/shuffled phase comparisons p = 0.015625. Independent record and recovery audits pass 480 transitions/384 enabled local updates, exact pending-receipt replay, and zero new evaluations. Report SHA-256 f50104a5d41598989c6bc387a8cd78d6d8a3e434dd15d90e541fb96615f68a5e. Complete invocation: 107.359375 MiB peak RSS, 790.9814909 s elapsed, 421.329 s CPU, 840 evaluations. Frozen sources are archived with checkpoint hash verification in archive/early-development/research/reports/compartment-input-conjoined-balanced-2026-10-06/source/.

All four preregistered input variants now pass their separate association prerequisites and independent recovery audits. This establishes computational two-cue acquisition/reversal at the fixed puzzle dose for each condition. It does not establish superiority between variants, natural sensory/reward pathways, useful all-legal puzzle choice, biological consolidation or unfamiliar reasoning. Preserve the failed positive-puzzle results. The next comparison must use verified chess feedback and full legal-candidate rankings under unchanged neural dynamics and matched exposure controls; association success alone cannot select a chess repair.

### Matched puzzle representations

Absolute informative finishes at non-mating Kf5; relational informative remains at non-mating Qf5. Both reviewed safe-minus-bad means improve and cross zero, but neither corrects the complete legal ranking. Informative-minus-absent margin-change effects are 0.00263023 absolute and 0.00354534 relational; their descriptive difference is +0.00091510. This favorable subset metric cannot override full-root failure or establish a general representation advantage.

Although safe/adverse flags are mixed, the frozen four-event permutation happens to leave their order unchanged. Shuffled controls are therefore identical and uninformative; specificity gates remain failed. Do not retry seeds until a favorable shuffle appears or infer specificity from absence alone. A separate frozen longer-volume permutation can test a different schedule without changing this record.

All 32 local transitions and 84 certificate uses independently audit, as do matched doses, full roots, reset/restoration and exact after-update one-event resumed prefix. Main 1,696 presentations: 111.19 MiB peak RSS, 669.727 elapsed seconds, 335.625 CPU seconds; heap 256/duty 0.5. Prefix 26 presentations: 111.59 MiB, 13.978 elapsed seconds, 7.828 CPU seconds. Fifty-seven tests pass. [Raw evidence](../../../archive/early-development/research/reports/representation-learning-v1-2026-10-06/README.md).

### Slider geometry cue

The [train/validation audit](../../../archive/early-development/research/reports/capture-retention-assay-v3-2026-10-07/bound-ray-input-audit.json) reads only the frozen training and validation files and leaves the final split unopened. At the same dose, all 24 cues changed their selected KC sets relative to v3; all 12 panels had distinct bound-ray token inventories between their candidates; at least one relation-family cell was selected for every cue. Mean within-panel selected-cell overlap increased from 3.25 to 4.25 on training and from 3.0 to 4.0 on validation. Higher overlap is not an improvement claim: this input deliberately preserves shared geometric features. These are input-level facts, not measured KC responses or a learned representation.

Software checks cover blocker-present versus open-line geometry, deterministic mapping, the fixed dose, unchanged board history, and rejection of outcome-like task fields. The full project suite passes 138/138. The [implementation audit](../../../archive/early-development/research/reports/capture-retention-assay-v3-2026-10-07/README.md#bound-ray-input-prototype) records the source/report identity and limitations.

#### Read-only graph activity screen

The frozen [activity probe](../../../archive/early-development/research/reports/bound-ray-activity-probe-v1-2026-10-07/README.md) compared v3 and bound-ray inputs on training/validation only, from one common scratch state. It confirms positive endpoint activity for all 246 selected relation-token entries and exact readout replay under the unchanged graph. Yet bound-ray ranked only 4/8 training pairs and 2/4 validation pairs correctly, compared with v3's 4/8 and 3/4. Bound-ray chose `a1a4` on every training panel; its apparent training accuracy came from four matching labels and did not track the relation consistently. Validation mean success-minus-failure margin was slightly negative. Thus the engineered relation reaches active KC cells, but the untrained readout does not consistently rank consequences correctly. This is the next link to test with verified feedback and matched controls, not a reason to add more features or repetitions. No plastic updates, learned representation, transfer, or final-family files were involved.

### Compartment input software checks

All 86 project tests pass: exact original baseline stimulus, fixed physical dose across every legal training-fixture candidate, eligible pool membership, symmetry preservation, counterfactual context visibility, task/history preservation, rejection of labels and illegal candidates, and configuration bounds. An initial illegal-action test mistakenly used a legal queen move; it was corrected before any neural experiment. Software invariance is not unfamiliar reasoning or validated biology.

The [audited positive puzzle pilot](../../../archive/early-development/research/reports/positive-puzzle-pipeline-v1-2026-10-06/README.md) fails useful full-root acquisition. The [audited saved-memory probe](../../../archive/early-development/research/reports/positive-puzzle-memory-probe-2026-10-06/README.md) shows that the first event's sole PAM02 gain change raises almost all candidates by a common offset, improving the successful candidate's margin over the leading failure by only about 1.07e-8. Incomplete review coverage also remains unresolved. No result establishes universal incapacity or that volume cannot help.

### Public move context encoder

Static preflight: all 26 legal actions and their independently certified one-ply endpoints, both encoders, 104 frame encodings. Matched max 8 cells/current 12, current 1.5 each; repeated encoding exact and extra teacher labels rejected. Qe6/Qh7 action cue overlap baseline 7/8 versus conjoined 0/8. [Raw preflight](../../../archive/early-development/research/reports/mate-conjoined-input-preflight-2026-10-08/result.json). Dose is lower than the old run, so include contemporaneous baseline with identical new settings; never attribute a historical comparison solely to conjunction.

## What went wrong

- Input overlap alone did not explain the failed choices. Resetting shared memory after training left the choices unchanged. [Memory replay](../puzzle-memory-diagnostics/README.md)
- One early panel used different numbers of cells and different total currents. The matched comparison gave all inputs the same dose before comparing choices.
- The static input checks could count features that reached the model, but needed a separate measured effect on scores and learning.

## Files

- [Chess input plans](../../../documentation/design/chess-input/README.md)
- [Renderer reports](../eye-test/README.md)
- The archived protocols and raw results are linked alongside each comparison.
