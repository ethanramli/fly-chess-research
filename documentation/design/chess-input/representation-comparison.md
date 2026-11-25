# Volume 2, To Learn: Do matched input representations change puzzle choices?

Ran on 2026-10-06. Result: [chess input comparisons](../../../research/reports/chess-input-comparisons/README.md).

Use the [frozen protocol](../../../archive/early-development/research/data/representation-learning-v1/protocol.json). It compares persistent choices with the same dose, regardless of whether the cues look more distinct.

V2 is a separate module; V1 source and raw evidence remain untouched. It canonicalizes actor-relative castling-rights order after colour exchange. Two additional tests verify colour/rank equivalence with full and asymmetric castling rights, and exact physical matching on every legal training candidate. All 57 tests pass. Reflection still remains disabled when castling rights exist.

Absolute and relational-V2 encoders use the same frozen seed 14009 and **exactly 14 mapped KC cells at current 1.5 each**, total 21, for each of the 26 legal candidate inputs. This is checked before neural trials, with every cue/assignment recorded. The previous panel's differing cell count/current therefore does not confound this comparison. Spatial allocation is intentionally different; identical stimulation is not required. The same source model, eight numerical updates, unfitted local rule and fixed MBON balance remain.

Both encoders start each of informative/absent/shuffled/disabled conditions from naive efficacy and receive exactly the same four known experiences: Qg7#, Qf6, Qf1, Kh6. These are the previous verified round's first cycle, independently replayed at delivery. One safe/no-pulse and three adverse/pulse experiences provide a nonuniform shuffle; permutation seed is frozen. No external reward for success is newly mapped. Absent removes direct external pulses, shuffled reassigns the same count, disabled does not update efficacy. No unknown can become a teaching event. This is a fixed coverage comparison, not the prior adaptive curriculum.

All legal moves remain available. Record complete root scores after each event, final unaided outcome, exact repeat, memory reset and restoration. Full-root fixture repair and feedback specificity gates are frozen separately for each encoder. A favorable reviewed good-minus-bad mean cannot replace full-root success. Also report informative-minus-absent reviewed-margin change, and its difference between encoders, as a one-seed descriptive comparison. No statistical or transfer conclusion.

Atomic cursors distinguish teaching from post-update measurement. Resume after an update must not reapply it. The independent audit reconstructs every gain recurrence, permutation, exposure/proof binding, exact stimulation counts, full-root ranking, causal memory checks and summary. It streams checkpoint comparisons, excluding publication counters and elapsed timing fields only. The guard reports actual RSS/free memory if triggered; limits remain 768 MiB RSS/256 MiB free, heap 256/duty 0.5. One sparse graph process, no workers or new dependencies.

```powershell
node --max-old-space-size=256 .codebase/scripts/compare-representation-learning.mjs --out research/reports/representation-learning-v1-2026-10-06 --cpu-duty 0.5
node --max-old-space-size=256 .codebase/scripts/audit-representation-learning.mjs --run research/reports/representation-learning-v1-2026-10-06 --out research/reports/representation-learning-v1-2026-10-06/audit.json
```

The run has 32 experience attempts across eight conditions. One fixed four-experience schedule does not test complete feedback coverage, contingency reversal or adaptive curriculum. Direct KC/PPL103 stimulation is experimental; both encoders bypass the eyes. Same-position repair does not establish biology, rich multi-ply error feedback, long-delayed credit, broader adaptation, actual Monte Carlo reasoning or held-out transfer. Existing failed gates remain preserved. No test families enter this comparison.
