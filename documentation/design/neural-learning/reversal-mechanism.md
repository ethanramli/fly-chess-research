# Volume 2, The Classroom: Can a weakened connection recover when the taught answer changes?

Ran on 2026-10-05. Result: [recovery comparison and audit](../../../archive/early-development/research/reports/recovery-comparison-v1-2026-10-05/README.md).

Compare useful feedback with absent, shuffled and disabled feedback. Keep the graph and lesson exposure fixed. The candidate lets a weakened connection recover toward its starting strength during a dopamine signal. Check learning, retention and the changed answer under the [frozen comparison](recovery-comparison.md).

## What comes from the source

The model starts from the rule `w_next = w + eta * D * (k + w - w_rest)`. Here `w` is connection strength, `k` is input activity and `D` is a signed signal computed from dopamine-cell activity. A negative sign specifies a direction of change. With zero modulation, the strength stays fixed. [Pinned source model](https://github.com/InsectRobotics/IncentiveCircuit/blob/1610c80072fe8bb59bd397e7a61f716393a509b9/src/incentive/models_base.py) · [Source circuit](https://github.com/InsectRobotics/IncentiveCircuit/blob/1610c80072fe8bb59bd397e7a61f716393a509b9/src/incentive/circuit.py)

The [Gkanias paper](https://elifesciences.org/articles/75611.pdf) motivates testing how punishment for a different cue can affect an old association. [McCurdy et al.](https://www.nature.com/articles/s41467-021-21388-w) motivate inspecting an existing relay after punishment omission. The review used available indexed text and figure descriptions. The full PDF and source data had limited access. The two sources support different questions.

## What the comparison uses

| Setting | Fixed value or scope |
| --- | --- |
| Connection strength | Resting gain 1, range 0.2–1.8, step size 0.5. Only selected positive strengths persist. |
| Activity | Divide recorded excess activity by 1.5. Within each group, take the negative mean of the mapped dopamine rates. |
| Integration | Take one Euler step only when the recovery coefficient is at most 1. The numerical time scale has no measured biological calibration. |
| Wiring | 870 existing connections. MBON12 has 452 left and 334 right inputs. MBON01 has 76 left and 8 right beta-prime inputs. Each side has one PPL103 and six PAM02 cells. |

MBON means mushroom-body output neuron. The [mapping](../../../archive/early-development/research/reports/reversal-candidate-2026-10-05/mapping.json) gives exact cell identities and accepted Kenyon-cell labels. The [relay probe](../../../archive/early-development/research/reports/relay-probe-2026-10-05/README.md) gives saved propagation, and the [anatomy](../../../archive/early-development/research/reports/instinct-design-2026-10-05/anatomy-with-relay.json) gives the existing signed routes. Those files do not specify receptor locations inside a cell.

## Before a later use

Keep the wiring fixed. Pin the gain arrays, event count, mapping, configuration and starting state. Freeze learning, retention, reversal and control checks before linking the rule to puzzle feedback. Check natural receptor timing, whole-circuit output and the giant-fiber pathway separately. [Original design and access record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/reversal-mechanism.md)
