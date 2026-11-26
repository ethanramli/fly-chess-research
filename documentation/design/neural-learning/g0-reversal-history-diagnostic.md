# Volume 2, The Classroom: Do earlier lessons block a changed answer?

Run record: [completed reversal-history diagnostic and audit](../../../archive/early-development/research/data/g0-reversal-history-audit-wait-v1/README.md).

After the taught answer changes, give two otherwise identical learners the same lessons. The retained branch keeps the memory from the earlier lessons. The reset branch starts from the original memory. If only the reset branch passes, investigate what the earlier lessons left behind.

## Question and intervention

The original informative condition chose 7/8 reversed answers and tied shuffled feedback. This probe asks whether the old memory blocked revision. Other possible causes include a connection reaching its strength limit, feedback reaching the wrong cells or the particular order used for shuffled feedback.

Use seed 20261011 and the original 32 first lessons and 16 intervening lessons. Save the complete state before teaching the changed answers. The retained branch starts from that state. The reset branch starts from the original strengths, Kenyon-cell input traces, dopamine response states and event count. Both branches then receive the same 32 checked lessons in the same order and timing. Record the shared earlier exposure once. Reset changes what the model remembers so the two branches can isolate that contribution.

| Branch outcome | What to investigate |
| --- | --- |
| Reset passes and retained fails | Earlier memory contributed to failure in this test. A full reset leaves the responsible component unknown. |
| Both fail | The comparison still leaves reversed choice and control separation unresolved. |
| Both pass | Recheck reproducibility and the original comparison with one shuffle. |

The eight contexts are neutral cues, one for each four-bit string from `0000` through `0111`. The model chooses A or B. It first learns A for even cues and B for odd cues. Reversal swaps those answers for the same cues, using one fixed input mapping. The intervening lessons use four different cues, `1000` through `1011`. [Cue and answer table in the schedule code](../../../.codebase/src/neural-learning/curriculum-g0.mjs)

Keep graph, annotations, mapping, local equations/constants, input projection, fixed readout and unconditioned reference unchanged. No parameter fitting, gain-limit change, added reward channel or increased reversal dose. Reset transient neural episodes consistently at the same boundaries in both branches.

## Conditions and outcomes

Compare the retained and reset branches first. Within each branch, compare correct feedback with no feedback, feedback with memory updates off, and three shuffled feedback orders. Freeze shuffle seeds 20261011, 20261014 and 20261015 before execution; apply each seed throughout its own acquisition/interference/reversal history. Never select a shuffle because its resulting neural choices are weaker. Every condition receives identical public inputs, order and frame timing; only the declared feedback/plasticity intervention differs. Independently certify each informative event and record unaided rankings before feedback.

Report all eight context choices and score of the correct choice minus the other choice's score before and after reversal, plus the reset-versus-retained paired differences for each condition. Apply the original descriptive branch thresholds: at least 6/8 correct, at least two additional correct contexts over every control, and positive mean margin exceeding every control by epsilon 1e-8. All three shuffled controls count individually; no averaging away a stronger control.

Complete all matched diagnostic exposures even if an intermediate threshold fails, because the registered question concerns the branch comparison. This is a new diagnostic stopping contract, not a change to the original study. Stop on a resource limit, an invalid outcome record or an integrity failure. A result here answers only whether the earlier lessons mattered for this schedule and mapping. Moving to the first curriculum lesson still requires an independently audited pass of the initial association test across all three effective replicas.

## Software and run limits

Before an approved rerun:

1. Freeze the exact source, graph, schedule, initial states and branch position. Reuse the original certificate and checkpoint helpers.
2. Confirm that the branches stay independent, see the same lessons and reset the complete state. Check that invalid outcomes supply no event, disabled learning changes no memory and resume applies each lesson once.
3. Replay the certificates, activity, connection updates, branches and rankings in the independent audit.
4. Run serially and stop at 16,000 presentations, heap 256 MiB, resident memory 768 MiB or free memory below 256 MiB. Keep CPU duty 0.5 and record CPU and wall time separately.

The approved scope for reproducing this diagnostic lives with the [archived protocol and audit](../../../archive/early-development/research/data/g0-reversal-history-audit-wait-v1/README.md). The [schedule builder](../../../.codebase/src/neural-learning/g0-reversal-history-diagnostic.mjs) supplies 24 stages and 672 teaching episodes. The runner applies the recorded reset at each branch entry. Use the [October 13 source record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/g0-reversal-history-diagnostic.md) for the first seven software checks.
