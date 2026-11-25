# Neuron reader repair plan

First match the exact cells and graph used by the saved check. Then build the reader so it measures each legal move from the same state and returns the state unchanged. A passing software check shows that the observations are comparable. Use separate evidence before treating their scores as learned choices.

**Chapter/question:** Volume 2, *The Classroom*: can a passive, identity-pinned reader measure the same endpoint activity for every legal move without changing memory? **Status:** software checks completed; biological sign and memory compatibility remain open. The build report owns results.

## Plan

Export `readNeurons(endpoint, manifest)` and `scoreNeurons(observation, scoreContract)`. The reader copies final `model.h[model.steps]`, returns individual values and arithmetic means, and never propagates, learns, advances time or reads a fitted head. The recorder evaluates each candidate from zero transient activity and one unchanged persistent snapshot. It fingerprints board/history, graph, parameters, gains, traces, clocks and pending receipt before and after; any mismatch aborts the set.

Pin 14 cells in type order MBON05, MBON27, MBON09, MBON07, MBON06, with within-type graph-index order. Root IDs, graph index and soma side are fixed in the [review report](../../../research/reports/neuron-reader/README.md). Graph hash is `4d63295f5e0d9b9ca7b4cf7802f975c2fc9fad87f29ee451305ccab5de02abe2`; annotation hash is `30be6c73975a70c56d930e27911f36455d3886e15abf383b78edd2a5d679e0b6`.

Use `score(move)=c05*mean05+c27*mean27+c09*mean09+c07*mean07+c06*mean06`, with each coefficient `−1,0,+1`. Reject missing, all-zero, nonfinite or evidence-incomplete contracts. Do not fit coefficients to chess labels. Freeze chooser temperature, seed, UCI ordering, tie tolerance and invalid-score behavior before any choice; the score is not calibrated value.

## Commands

```powershell
node --max-old-space-size=256 --test --test-concurrency=1 .codebase/tests/neural-learning/neuron-reader.test.mjs .codebase/tests/puzzle-learning/record-neuron-candidates.test.mjs
node --max-old-space-size=256 .codebase/scripts/neural-learning/check-neuron-reader.mjs --out runs/neuron-reader-static-check-new
```

The static check must use a new directory. No graph run or training is authorized.

## Result

[Neuron-reader build, static audit and verification](../../../research/reports/neuron-reader/README.md)

## Open gate

A later approved causal assay must show that the selected memory can move the scored candidate margin in both directions. Anatomy and software fixtures cannot establish that claim.
