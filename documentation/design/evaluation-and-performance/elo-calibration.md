# Volume 5, Chess: can a measured pool place a frozen player?

Play 50 new games with one fixed Fly model against a ladder of Stockfish opponents. Use those games to estimate the model’s strength on this local scale. A cheaper test is useful if it predicts the same ordering on games set aside before fitting. The October 11 plan replaces the early 100-game budget and needs a separate reference study and a new runner. A launch requires approval. [Existing runner](flybench.md) · [Earlier results](../../../research/reports/performance-checks/README.md)

## Meaning and exclusions

Report a frozen Fly on a **FlyBench local Stockfish reference scale**. Anchor unmodified minimum-strength Stockfish at 1320 points as a coordinate choice, not a claim about Chess.com, Lichess, FIDE or CCRL Elo. Negative local ratings are allowed. Exclude old games and the continuation listed in the performance report from placement, fitting, priors, checkpoint selection and stopping decisions. Fifty Fly games are a pilot, not a finite-estimate or narrow-interval guarantee.

## Reference ladder and calibration

The native-only option keeps supported Stockfish unchanged; if the Fly loses at the floor, report scores and a model-dependent upper bound. The recommended wrapper uses only Stockfish. Each reference turn obtains the minimum-strength move with `UCI_LimitStrength=true`, `UCI_Elo=1320`, one thread, `32 MiB` hash, pondering off and `100 ms` search; with probability `p` play it, otherwise uniformly sample sorted legal UCI moves using a pinned PRNG. Log branch, RNG, engine suggestion, selected move and full history, and obtain the suggestion even on random branches. Candidate `p` values are `0, 0.1, 0.3, 0.6, 1`. They are engineering settings, not Elo values; do not interpolate them or force monotone ordering.

Run engine-only games before Fly placement, with one serial Stockfish process, complete history each turn and hash cleared each search. Keep wrapper RNG streams separate; Stockfish internal randomness is not recoverable.

| Phase | Schedule | Games |
|---|---|---:|
| Reference fitting | 20 colour-swapped opening pairs per adjacent p edge; four edges | 160 |
| Held-out checks | Five fresh pairs per adjacent edge | 40 |
| Cross-edge check | Ten fresh pairs, p=0.1 versus p=0.6 | 20 |
| Total pilot | Before Fly placement | 220 |

Freeze schedules first. Exclude validation games from fitting. Use simultaneous simulation envelopes for held-out W/D/L and pair scores plus a predeclared aggregate discrepancy test at `alpha=0.05`. Proceed only with a finite connected fit, usable uncertainty, no unresolved separation and no failed model check. If it fails, preserve it and propose a new ladder/budget; do not relabel candidate levels as calibrated.

## Fifty fresh Fly games

Freeze the target first: default continuity is the original untrained seed-47 player, recreated and parameter-hash checked without old outcomes. Pin graph, parameters/checkpoint, physiological memory, encoder, readout, policy and source hashes. A learned snapshot is separate. Use independent model/opening/allocation/opponent seeds; freeze learning and check persistent identity before/after each game.

| Phase | Games | Rule |
|---|---:|---|
| Placement | 10 | One colour-swapped pair against each calibrated rung |
| Scoring | 40 | Ten fresh pairs against each of two selected rungs |

Selection is frozen: all placement losses select the two weakest measured references; all wins select the two strongest; otherwise select the two references nearest 0.5, ties by lower measured rating then reference ID. Record inversions and inspect residuals. The 10 placement games are evidence but excluded from the primary fit; freeze the 40-game schedule after placement and never stop early.

## Openings, fit and uncertainty

Pin ordinary legal openings from a documented licensed book or curated source, with legality/provenance checks, disjoint fitting/validation/placement/scoring manifests and two colour-swapped games per opening. Do not reuse the old random six-ply set or final-test families.

Fit scored competitors jointly with a Davidson W/D/L model: `t=10^((Rw-Rb+c)/400)`, `Z=t+1+nu*sqrt(t)`, `P(White win)=t/Z`, `P(draw)=nu*sqrt(t)/Z`, `P(Black win)=1/Z`; fix the anchor, estimate ratings, colour `c` and `nu>=0`. Glicko is only a labelled progress display. Bootstrap at least `2,000` seeded resamples of complete opening pairs, clustering repeated opening families, and propagate reference uncertainty. Report nonconvergent/separated replicates and endpoint fits; never drop failures for a narrow interval. If a two-sided interval is not estimable, publish a one-sided profile bound or state that the data do not determine a rating. Do not substitute predicted games for observations or claim decimal accuracy.

Keep one sparse Fly and one game at a time; preserve `node --max-old-space-size=256`, duty `0.5`, combined RSS `768 MiB` and free memory `256 MiB`. A `400`-ply cap, guard, timeout or crash is an interruption, never a draw/loss. Preserve schedules, RNG, receipts and histories atomically, restart only unfinished games from their opening, and independently replay legality/outcomes before fitting.

Source boundaries: [Stockfish FAQ](https://official-stockfish.github.io/docs/stockfish-wiki/Stockfish-FAQ.html) and [UCI commands](https://official-stockfish.github.io/docs/stockfish-wiki/UCI-Protocol-and-Stockfish-Commands.html) support engine controls but not this mixture or target scale; [Davidson 1970](https://doi.org/10.1080/01621459.1970.10481082) supports the ties-model scope, not this formula, schedule or precision. Register and pin final implementations in the [source register](../../../research/literature/source-solution-register.md).

## Cheaper predictor

For multiple snapshots, record versioned benchmark features and game ratings, keeping unaided, searched and [pondering](pondering.md) conditions separate. Split by training lineage and position family before fitting; neighbouring checkpoints stay together and final research families supply no fitting, tuning, sampling or selection evidence. Compare a small predictor with an intercept-only baseline, account for target uncertainty, and validate held-out error, bias, interval coverage and supported strength range. Retain occasional complete-game checks after encoder/readout/search changes. A benchmark replaces games only when held-out accuracy and cost justify it.
