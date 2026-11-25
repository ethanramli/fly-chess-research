# Bounded exact-cue memory replay

## Result

The bounded exact-cue store passed its prospective recall and revision check on all six preserved development traces at capacity 128: every item in every seed had a correct ranking after final acquisition, source delay and reversal, including seed 4102 item 3. Item 0 reversed while items 1-3 stayed correct; capacity 8 also passed this fixture without evictions, while smaller capacities lost older entries. A separate Python implementation reproduced every prediction, update and published state, checking 5,040 trial receipts, 3,150 accepted events, 1,008 item evaluations and all 252 saved snapshots. This is a Volume 3 engineering condition and shows bounded exact-cue storage and revision on already experienced inputs; it does not establish graph learning, transfer, biological memory or reasoning.

## What was tested

The researcher assigned the component name `long-term-memory v1` on 2026-11-01. This is a component version, not a numbered trained Fly release or a claim that biological long-term memory, live integration or reasoning has been established.

The experiment used `EpisodicConsequenceMemory`, an external dictionary addressed by the entire observed sparse candidate input pattern. It stored only the chosen candidate's independently checked consequence, retained two bounded versions per key, treated unknown as no write, made exact duplicate retries idempotent, and returned unknown for an unseen cue. It used no backpropagation, fitted head, pretrained weights, new graph edges or changes to old neural checkpoints. FENs were fixture bindings, not memory keys; the consequences taught no chess fact.

The store allowed at most 128 addresses, at most 64 features per address and two recent events per address. A new full store entry evicted the least recently updated address; reads did not change recency. Positive and negative consequences could replace one another, and no indefinite archive remained in resident state. Each accepted event carried a monotonic sequence, signed consequence and evidence hash. Snapshot checksums and structural validation preceded restoration, invalid restoration left live state untouched, and the snapshot plus pending receipt was published atomically before acknowledgement. This replay did not test unattended crash recovery into a new run.

The six already published development streams used seeds 4101-4106 and four arbitrary associations, each with two candidate sparse relay patterns. Replay preserved the original chosen actions, known and unknown events, and exposure order. Memory predictions were recorded before feedback but did not influence choices, so this was an off-policy replay, not six new closed-loop learning runs.

The registered comparison replayed informative, absent, within-block matched-shuffled and disabled-memory arms on the same exposure trace. It evaluated all four items and both candidate cues after each original block (`T0`-`T3`), source delay (`Delay`) and reversal (`Rev`). The primary pass required all four associations to rank correctly at `T3`, `Delay` and `Rev` in every seed, with item 0 changing and items 1-3 remaining correct. Matched-shuffled feedback did not pass the joint criterion in any seed; absent and disabled memories remained empty.

Capacity sensitivity repeated the same trace at 2, 4, 8 and 128 addresses for the informative arm. The replay preserved evictions and all results. Its software fixtures included deliberately identical cues with conflicting outcomes and an unseen-cue abstention case; identical cues were not given hidden task IDs or another unobserved distinction.

The registered replay completed in 39.47 seconds with 81.62 MiB peak sampled RSS and zero graph passes. Its limits were 180 seconds, 2048 MiB RSS, 256 MiB free memory, duty `.5` and node heap 256 MiB. These timings are not comparable with a graph experiment doing a different workload.

The independent arithmetic audit imported no JavaScript memory or producer code. It reconstructed raw synthetic feedback bindings, separately implemented the shuffle and exact-cue dictionary, verified inputs and publications before and after replay, and found the primary engineering pass. The same continuing agent wrote both implementations, so they are not independent reviewers or independent error processes; no neural responses were regenerated.

The source adaptation was Blundell et al. 2016, section 2 equations 1-2 and section 3, on bounded nonparametric memory and direct return. This version omitted nearest-neighbour extrapolation and replaced best-ever return with revisable observed binary consequences. It used no VAE, pretrained representation or backpropagation and did not reproduce the source's Atari or hippocampal results. The [source evidence and access receipt](source-evidence/access.json) and [source register](../../literature/source-solution-register.md) are preserved.

The result is a lookup-only controller. It does not claim transfer, concept composition, connectome advantage, biological consolidation or unattended crash recovery. The next test is a new pinned closed-loop experiment that declares how exact retrieval and neural scores arbitrate, then tests unfamiliar combinations and counterfactuals against the same lookup-only and no-memory controls. No-decay persistence across source noise frames is deterministic persistence, not biological retention; two historical versions per retained address are not an unlimited archive; future integration must freeze or version the encoder so key drift cannot reintroduce retrieval failure.

## What went wrong

- The earlier neural failure came from conflicting writes to shared KC-to-MBON state; the six-synapse restoration rescued an old association at a reversal cost. The fix tested here was a separate whole-pattern key, not a repair to that synaptic mechanism.
- Full `npm test` remained at 759/765 passing, with exactly the same six named historical failures as the earlier regression; no complete-suite pass is claimed.
- Matched-shuffled feedback failed the joint criterion, as required for the control, and smaller capacities lost older entries. These outcomes limit the result; they are not evidence of transfer or biological retention.

## Files

- Plan: [protocol](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/engineered-episodic-memory-2026-11-01/protocol-v1.md)
- Code: [episodic consequence memory](../../../.codebase/src/neural-learning/episodic-consequence-memory.mjs), [registered replay](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/.codebase/scripts/neural-learning/replay-episodic-consequence-memory.mjs), [focused tests](../../../.codebase/tests/neural-learning/episodic-consequence-memory.test.mjs)
- Raw results: on this laptop, `runs/memory-retention-2026-11-01/engineered-episodic-memory-v1/result.json` and `runs/memory-retention-2026-11-01/engineered-episodic-memory-v1/receipts.jsonl`. In this folder: [independent audit](replay-audit-v1.json), [software verification](software-verification-v1.json), [software test log](software-tests-v1.txt), [rendered comparison](results.html), and [source evidence](source-evidence/access.json).
