# Volume 1, Experimental Process: Can exact sparse training fit on a laptop?

Ran on 2026-09-29. Result: [supervised baseline report](../../../research/reports/supervised-baseline/README.md).

Start with fresh weights and teach an evaluator what makes one chess position better. Store and process only the connections the graph contains. Add one small batch of training signals at a time so the work can fit in laptop memory. Compare performance on familiar and unfamiliar positions at the same number of board passes and elapsed time.

## Commands

For the historical engineering benchmark, the commands were `npm run fetch:graph`, `npm test` and `npm run benchmark`. A paired run takes the form `npm run train -- --dataset DATASET --out NEW_RUN` with the dataset and settings in the [dataset contract](dataset-format.md). Keep the final test sets separate.

## Decision

Train a position evaluator from scratch through the released connectome, with explicit criterion targets and related-position comparisons. Use serial gradient accumulation and a fused sparse backward pass. Budget *position passes and elapsed time*, not just epochs. Do not import a trained chess checkpoint.

The researcher explicitly rejected pretrained weights on 2026-09-29. The reason for studying transfer is that familiar-position performance may not survive unfamiliar play; memorization by the reference model has not been established by a controlled test here.

Compare memory and elapsed time at the same quality. The training pipeline starts with a bounded pilot before any transfer comparison.

For the subsequent request for an algorithmic breakthrough in CPU cost, see [the cached-circuit proposal and prior-work review](cached-circuit-training.md). That plan tests approximate updates separately from the exact kernel.

## Why the usual recipe is expensive

The audited upstream default uses batch size 256, two data workers, AdamW, and a GPU. Its sparse implementation already avoids dense adjacency gradients; merely proposing sparse storage would not be a new solution. Its gather fallback can still create large edge-chunk-by-batch intermediates. See the pinned [configuration](https://github.com/cesp99/fly-chess/blob/3c83567dfb6fa71cecc1556c75f17c8bb38fd5cf/configs/default.yaml) and [sparse backward implementation](https://github.com/cesp99/fly-chess/blob/3c83567dfb6fa71cecc1556c75f17c8bb38fd5cf/flychess/model/spmm.py).

For N=134,209, T=8 and B=256, just one float32 state at each step totals 134,209 × 8 × 256 × 4 bytes, about 1.02 GiB. Saving both states and nonlinear activations doubles that before gradients, optimizer state, temporary gathers, or data loading. By contrast, with one position, all T+1 states plus T activations cost about 8.7 MiB.

Reducing the number of trainable parameters alone does not eliminate the cost of propagating activity through the graph. Low-rank adapters, local learning, or gradient-free perturbations need a measured compute case; they are not automatic fixes.

## The memory algorithm

`src/lowram/trainer.mjs` is a working reference kernel, not yet a dataset trainer or a replacement for all versions of the upstream simulator.

Store the graph as CSR with rows = receiving neurons, one int32 sending-neuron index per connection, and fixed signs. All model arrays and gradients use float32 in the actual benchmark. For one position:

1. Encode the board and compute the trainable sensory projection once.
2. Run T recurrent steps, keeping neuron states and activated rates only.
3. Predict criterion values from the designated output neurons.
4. Traverse recurrence backwards, calculating each connection's gradient and scattering the preceding-state derivative in the same edge loop.
5. Accumulate into one reusable parameter-gradient buffer. Repeat for the effective batch, then average, clip, and update once.

No graph transpose, edge-by-batch tensor, dense adjacency, concurrent training worker, or full-dataset tensor is required. Parameters stay fixed throughout the accumulated batch, so its gradient is the batch-mean gradient, apart from float32 accumulation order. Increasing the effective batch increases elapsed time, not saved activation memory. The gradient is not truncated at each recurrent step.

For receiving neuron j and sending neuron i, with connection e=(i,j):

```
z[t,j] = bias[j] + sensory(x)[j] + sum_e sign[e] * magnitude[e] * h[t-1,i]
r[t,j] = S * tanh(max(0, z[t,j]) / S)
h[t,j] = (1-a[j]) * h[t-1,j] + a[j] * r[t,j]
a[j] = sigmoid(leak[j])

dMagnitude[e] += dz[t,j] * sign[e] * h[t-1,i]
dh[t-1,i]     += dz[t,j] * sign[e] * magnitude[e]
```

The backward pass skips an edge row only when its upstream derivative is **exactly zero**, not below an arbitrary cutoff. Projected SGD keeps magnitudes positive, preserving fixed signs and topology. Biases, leak logits, sensory projection and criterion head are also trained. The kernel uses row-normalized log synapse counts as anatomical initialization, and fresh seeded random input/output weights. This is from-scratch learning with an anatomical prior, not random topology or a pretrained policy.

These choices define a rate model with saturating activation and a linear criterion head. They do **not** reproduce a Brian2 spiking simulator or claim numerical parity with the newer upstream retina/neuromodulation models. The head predicts assessments rather than thousands of move classes because position evaluation is the specified learning task.

With P trainable values and E connections, resident numeric storage is approximately `8P + 9E + 4N(2T+7)` bytes, plus row pointers, IO indices, small outputs and runtime overhead. Here 9E includes indices, signs and the original synapse-count array; weights and gradients are already in P. Optimizer momentum would add 4P bytes; Adam's two moments add 8P. The new exact Adam path adds approximately 42.7 MiB for the two-output model and stores both moments in resumable v2 checkpoints. At T=8, activation checkpointing adds computation to save only a few MiB and is unnecessary for the measured serial implementation.

Check each parameter family's derivatives on a small model. Test accumulation, sign preservation and buffer reuse. Use a separate full graph fixture to measure memory and check whether core updates reduce the fixture loss.

## The learning algorithm: spend passes on distinctions

The proposed research contribution is **criterion-supervised learning from controlled position changes under a fixed compute budget**. It is a hypothesis about sample efficiency and transfer, not a claim to have invented sparse backpropagation, curriculum learning, or counterfactual examples.

For example, compare positions with the same material where a defender can versus cannot move because of a pin. Include matched examples where the apparent pin is irrelevant or another defender remains. A useful evaluator must distinguish those cases, including unfamiliar piece locations. Legal moves from related parent positions are preferable to arbitrary edits that can create illegal boards. All descendants and interventions from one source family must share a split.

Use three kinds of supervision, with explicitly frozen definitions:

- **Absolute assessments:** normalized, separately labeled criteria such as material, loose pieces, king exposure, mobility and pawn structure. Each needs an operational definition, perspective, scale and reliability check before becoming a target. They are candidate criteria, not an approved rubric.
- **Changed-position assessments:** predict which criteria changed, their direction, and which stayed stable. Example loss: `Huber((f(x')-f(x)) - deltaTarget)`, with masks for unavailable labels. Do not assume only one criterion changed merely because one piece moved.
- **Tactical outcome checks:** forced short sequences with verified outcomes. Predict consequences and distinguish tempting material gains from losing tactics. This supplies evidence about decision-relevant evaluation beyond reproducing easy static formulas.

Add an absolute loss to difference losses; otherwise a constant offset is unidentified. Differences use one fixed color perspective or explicitly convert side-to-move outputs before subtraction. A pair costs at least two position passes. Keeping two activation tapes would add roughly 9 MiB for this model and avoid replaying forwards; the current prototype implements ordinary criterion MSE only, **not** the pair objective yet.

Do not call a vector of predicted criteria "reasoning" solely because it is interpretable. Operational evidence requires correct responses to changed premises, held-out tactical consequences and unfamiliar combinations. Search, if later used to compare moves, is additional reasoning computation and must be reported separately. A chess rules library supplies legal moves; it must not secretly choose moves using a teacher engine.

## A CPU budget that can be tested

Count every presentation, repetition and member of a pair. At the measured short-run median:

| Position passes | Optimistic projected training time |
|---|---:|
| 5,000 | 0.9 hours |
| 10,000 | 1.8 hours |
| 50,000 | 9.0 hours |
| 58 million | 435 days |

These are extrapolations, not measured job durations. Diverse boards, thermal throttling, the chosen objective, validation, checkpointing, preprocessing and teacher labeling add cost. Training for ten epochs on 5,000 pairs means 100,000 position passes, not 5,000.

Proposed first study schedule:

1. Freeze a small pilot rubric and group-disjoint development splits. Keep the final transfer families untouched. Validate generated positions and labels independently.
2. Start with a **5,000-pass pilot**, including balanced simple and difficult examples. Measure actual throughput and validation improvement per 1,000 passes. Run core-frozen and ordinary sampling controls from the same initialization; extra conditions cost extra passes.
3. For adaptive sampling, test an initial 40% current errors, 30% new examples and 30% spaced rehearsal mixture against uniform sampling at equal pass budgets. These percentages are a preregisterable starting hypothesis. Prioritize errors only inside the training split; use bounded scores/IDs on disk, not a resident replay tensor.
4. Advance only if held-out-family performance improves beyond constant-target and frozen-core controls. If training loss improves while transfer stalls, revise examples, labels or representation before adding more epochs. Rule-generated labels alone need not require a connectome; include a small ordinary evaluator as another baseline.
5. If the pilot justifies it, reserve **50,000 total position passes per condition/seed**. Three conditions and three seeds at that budget imply about 81 optimistic CPU hours before evaluation, not one evening. Run resumable sessions and maintain a cumulative budget.

Precompute labels and legal transitions on disk. Do not regenerate them every epoch. Cache raw encodings and immutable labels; do **not** reuse hidden states or predictions across weight updates as if they were still valid. If an engine supplies a subset of targets, pin its version and bound its threads/hash/node count, generate labels in a separate phase, and count that CPU budget. Model weights still start from scratch, but the supervision is then engine-derived and must be identified as such.

Avoid large self-play/MCTS generation until the evaluator passes the pilot. Search multipliers can dominate training cost: 100 neural evaluations per move are 100 forward passes, not one sample. No playing-strength promise follows from the RAM benchmark.

## Sources and novelty boundary

- [Kingma and Ba, Adam](https://arxiv.org/abs/1412.6980): the adaptive optimizer is established prior work. Its inclusion is a stronger optimization baseline, not a proposed contribution.

- Audited source revision: `cesp99/fly-chess@3c83567dfb6fa71cecc1556c75f17c8bb38fd5cf`; [rate model](https://github.com/cesp99/fly-chess/blob/3c83567dfb6fa71cecc1556c75f17c8bb38fd5cf/flychess/model/flybrain.py). All code in this workspace's prototype was independently written. No pretrained weights were loaded.
- Graph artifact: [pinned Hugging Face revision](https://huggingface.co/cesp99/fly-chess/blob/cad733198a14d76a35149ecbe5f68bc6efa97732/graph/full.npz), SHA-256 `4d63295f5e0d9b9ca7b4cf7802f975c2fc9fad87f29ee451305ccab5de02abe2`. Derived graph terms are identified upstream as CC BY-NC 4.0. The cache is ignored by Git. Cite FlyWire's [Dorkenwald et al.](https://doi.org/10.1038/s41586-024-07558-y) and [Schlegel et al.](https://doi.org/10.1038/s41586-024-07686-5) in research using it.
- [Chen et al., Training Deep Nets with Sublinear Memory Cost](https://arxiv.org/abs/1604.06174): recomputation/checkpointing is established prior work.
- [Malladi et al., Fine-Tuning Language Models with Just Forward Passes](https://arxiv.org/abs/2305.17333): memory-efficient zeroth-order optimization exists; this is not evidence it would be more sample-efficient for a randomly initialized fly evaluator.
- [McGrath et al., Acquisition of Chess Knowledge in AlphaZero](https://pmc.ncbi.nlm.nih.gov/articles/PMC9704706/): concepts and behavioral analysis are relevant precedents; reproducing a concept label is not by itself proof of reasoning.

The searches here are targeted feasibility research, not a systematic novelty review. The proposed combination and its equal-compute transfer test may be a useful study; publication novelty has not been established.
