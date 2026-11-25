# Bidirectional plasticity without freezing

This plan changes an edge's gain in both directions while keeping the same edge and graph. It matters because learning a new answer must not erase every old answer. A pass requires bounded strengthening, weakening, and recovery under the listed controls; otherwise this candidate stays a specification and no learner run follows.

**Chapter/question:** Volume 2, *The Classroom*: can a local rule strengthen and weaken existing connections while retaining earlier associations? **Status:** research specification only; no learner or graph run is authorized.

## Current blocker

The inspected rule changes 870 permitted edges (786 PPL103/MBON12 and 84 PAM02/MBON01):

`g_next = clamp((1-e) + (g-(1-e))*exp(-eta*d*dt), 0.2, 1.8)`

with `e∈[0,1]` and `d≥0`. Starting at `g=1`, it cannot reach above 1; later unrelated feedback can recover an inactive depressed edge. Delay can also change the equilibrium: at `g=0.7`, `e=0.6` drives toward 0.4, while `e=0.1` drives toward 0.9. These are analytical limits, not new graph results.

## Candidate mechanism

First establish a source-supported local target and signed DAN signal. A bounded engineering hypothesis is:

`dg_ij/dt = e_ij * [b_ij*(g_max-g_ij) - a_ij*(g_ij-g_min)]`

where `a,b≥0` are locally generated depression/potentiation drives and `e` is activity-derived eligibility. For constant drives, use the exact exponential update toward `(A*g_min+B*g_max)/(A+B)`, with `A=e*a`, `B=e*b`; leave `g` unchanged when `A+B=0`. This is not a published fly equation. Do not create signed dopamine by merely removing `max(0,...)`, import fitted weights, freeze selected edges, or restore snapshots as “retention.”

## Frozen prerequisite before training

1. Static anatomy audit: identify compartment, KC subtype, permitted edges, signs, raw DAN rate and baseline. Stop if no defensible local signal exists.
2. Kernel fixtures: test both directions from baseline, reversal, zero eligibility, delay, bounds and interleaved associations against the old rule.
3. Persistence audit: include gains, traces, slow state and pending receipt in atomic checkpoints; preserve sparse/resource guards.
4. Only after separate approval, compare informative, absent, contingency-balanced shuffled, anti-correlated and disabled-plasticity arms on matched A/B acquisition, coexistence, reversal, long alternation and delays. Require behavioral margins, preservation and finite-budget reversal; weight movement alone does not pass.

Keep heap `256 MiB`, RSS/free-memory guards and duty `0.5` for any future graph work. No command is run by this plan.

## Result

[Bidirectional assay infrastructure review](../../../archive/early-development/research/reports/bidirectional-assay-infrastructure-review-2026-10-08/README.md) · [Source and design review](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-bidirectional-assay-infrastructure.md)

## Limits

Huang, Handler, Manoim and Gkanias constrain possible mechanisms but do not supply this graph's complete equation, receptor map or chess credit rule. Reasoning and transfer remain open.
