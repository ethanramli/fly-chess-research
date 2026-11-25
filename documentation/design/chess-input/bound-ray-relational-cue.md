# Volume 1, Choices: Can the input expose a piece between a slider and its target?

Ran on 2026-10-07. Result: [chess input comparisons](../../../research/reports/chess-input-comparisons/README.md).

2026-10-07. Experimental symbolic-input hypothesis motivated by the failed capture-retention transfer assay. The existing connectome, synaptic rule, readout, and teacher remain unchanged. No neural training or reasoning result is claimed.

## Proposed input

The [prototype encoder](../../../.codebase/src/chess-input/bound-ray-relational-cue.mjs) starts from the frozen relational v3 board/action features and adds two candidate-target geometry families:

- `slider-line` binds the candidate's moving-piece type and target square to a rook, bishop, or queen's relative vector and side.
- `slider-context` binds that same slider and vector to each piece geometrically between the slider and target, including its type, side, and relative vector.

The cue does not receive a proof, checked outcome, future reply, safety label, Stockfish score, or search result. It does not ask whether a move is legal for the slider or whether the blocker prevents a capture. It exposes board geometry so any predictive relation must still be acquired from feedback. The x-coordinate is reflected to a shared absolute distance and rank is actor-normalized; this intentionally treats horizontal mirrors as equivalent for this relation.

The fixed dose remains 14 mapped KC cells with total current 21. Up to four selected cells are reserved by a frozen hash rule for relation-family inputs; remaining cells carry the existing board/action features. This is an engineering allocation, not a biological compartment claim. Different relation tokens can still collide, recurrent activity can still interfere, and the same cue can activate arbitrary mapped downstream pathways.

## Next discriminating experiment

Do not tune the old v3 final positions; they are already inspected. Before graph training, freeze a new disjoint family set and protocol. Hold graph, memory initialization, fixed readout, learning equation, verified consequences, search policy and feedback schedule constant; vary only v3 versus this bound-ray input. Include absent, matched shuffled, and disabled-plasticity controls with identical exposures. Any varied projection-map seed is a declared factor, not a model seed or a winner to select from test results.

Measure the whole causal chain: public relation tokens, selected KC identities, actual KC/DAN activity, eligible KC-to-MBON edge changes, per-candidate MBON margins, unaided decisions, and decisions under one fixed search budget. Require the choice to follow counterfactual changes in the blocker relation and persist after repeat/reset/restoration checks. The exposure budget should be fixed and report improvement per verified informative experience and per CPU hour. If relation features are present but do not alter neural activity/readout, stop scaling repetitions. If the margin moves but does not cross the correct decision boundary, the cue-to-choice mechanism still fails.

Even a pass would establish only narrow learned transfer of a capture/recapture relationship. The project's full target still requires bounded Monte Carlo investigation, diagnosis of omissions/misvaluation/missed defenses/inadequate depth, feedback tied to verified consequences and responsible choices, useful all-legal decisions, and unfamiliar/counterfactual transfer on new tactical families. The current receiver replays a board/action with a valence pulse; it does not consume the teacher's written explanation as a neural signal. This prototype does not solve that gap or teach sacrifices, exchanges, forcing tactics, or general chess evaluation.
