# How the model sees the board

This topic documents how a board and candidate move become model input. Read [Eyes v2](eyes-v2.md) first for the current input used by new tests; the dated entries below preserve earlier encoders and their limits.

**Current input for new tests (2026-11-03): [Eyes v2](eyes-v2.md)**, Eyes v1 plus a dim picture of any captured piece. Reason: under Eyes v1 a capture and a quiet move could give identical input with opposite answers. Eyes v1 stays frozen for earlier runs.

**Current input (2026-10-31): [Eyes v1](eyes-v1.md)**, a fixed, engineered rendering of the board onto the modelled photoreceptors. It is not natural vision and has not run on the full graph. Correction 2026-10-31: the sentence below described all encoders until now, and it still describes every pre-restart encoder listed here.

All pre-restart encoders use symbolic input and mapped stimulation, bypassing modeled eyes. Engineered representation changes do not establish natural perception or reasoning.

- [Board/action cue association experiment](board-action-association.md)
- [Board and action cue encoder: engineered input interface](board-action-cues.md)
- [Compartment input comparison: four frozen association variants](compartment-association.md)
- [Compartment encoder: candidate conjunction and eligible-pool hypothesis](compartment-encoder.md)
- [Relational encoder: candidate-relative board features](relational-encoder.md)
- [Bound-ray cue: candidate-bound slider and intervening-piece geometry](bound-ray-relational-cue.md)
- [Matched representation comparison: puzzle-choice gates failed](representation-comparison.md)

[Current status](../../current-status.md) · [All design topics](../README.md)

- [Public lesson-frame endpoint encoder preflight](../../../archive/early-development/research/reports/public-frame-encoding-preflight-2026-10-08/README.md)

- [Public action-context conjunction for mate lesson frames](conjoined-public-mate-frame-cue.md): static matched-dose preflight passed; neural learning pending.

- 2026-10-24: [action-centred Stage 1 cue](../../../.codebase/src/chess-input/public-action-relative-cue.mjs) replaces the absolute frame cue for Stage 1 revision 6+ after the absolute cue gave two moves on one board 86% shared input. It re-implements the candidate-relative idea of the [relational encoder](relational-encoder.md) (an overlooked prior design) and adds a projection into both plastic compartments. Evidence: [learnability diagnostics](../../../archive/early-development/research/reports/stage1-learnability-diagnostics-2026-10-24/README.md).

- 2026-10-27: [attack-map cue v1](../../../.codebase/src/chess-input/public-attack-map-cue-v1.mjs) for Stage 1 revision 12+ (researcher option A). Step 1 found every allowed occupancy cue at chance on held-out training families for a perfect-memory learner ([report](../../../archive/early-development/research/reports/stage1-representation-ceiling-2026-10-27/README.md)). The new cue gives the Fly an engineered attack map of the landing square (restricted class), and claims must say so. Design choices and graph checks: [report](../../../archive/early-development/research/reports/stage1-attack-map-cue-2026-10-27/README.md).

- [Can the fly model tell moves apart?](input-pattern-check-2026-11-23.md) gives the paused Eyes v2 check and the decisions before a run.
