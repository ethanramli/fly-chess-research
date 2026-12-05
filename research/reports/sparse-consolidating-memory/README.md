# Sparse consolidating memory

## Result

**2026-12-05, final test running.** This page is the checkpoint the researcher reads on GitHub while away. It changes after each result.

**What was tested.** The memory learns 50 made-up "ideas", one lesson at a time. In each idea, a good board shows a fixed group of 6 input cells and a bad board shows another group of 6. The fly must pick the good board on boards it has never seen. Only the real FlyWire connections from Kenyon cells to output cells learn, with a local rule. During rest after each lesson, the memory replays old boards without being given the answers. A fast store holds the new lesson until the rest copies it into the slow store.

**The bar.** Every one of the 50 ideas must score at least 0.90 on new boards at the end. Test 1 and test 2 limit how much is forgotten. Test 2 counts only if a single-store memory forgets at least 0.20 over the same delay. Every limit must hold on every test seed on its own. The rules for the final test were written down before any test seed ran.

**Tuning seeds 1 and 4 pass the whole sequence, including the delay.**

| Seed | Lowest of 50 ideas at the end (bar 0.90) | Test 2 largest drop (bar 0.15) | Single store, test 2 average drop (must be at least 0.20) |
| --- | --- | --- | --- |
| 4 | 0.950 | 0.027 | 0.53 |
| 1 | 0.958 | 0.021 | 0.47 |

**Fresh test seeds 21 and 22, partway through:** test 1 largest drop 0.002 and 0.003; delay largest drop 0.003 and 0.004. Every idea scored at least 0.998 right after its rest.

**Limits, stated first:**
1. Ideas are drawn only from the 223 of 285 input cells that make at least 200 synapses onto Kenyon cells. With all 285 cells, one tuning seed fails (lowest idea 0.870). Cells with few Kenyon cell synapses barely reach the memory.
2. The ideas are made up, not chess. Chess (Stage B) has not been run.
3. Each idea gets 4,800 teaching boards, and each rest replays 10,000 boards per lesson learned so far.

**Next, in order:** finish seeds 21 to 25 and the four comparisons (learning off, swapped feedback, shuffled feedback, single store), run all 285 input cells, find how many ideas fit, run the pinned Stage A, then chess.

The [plan](../../../documentation/design/neural-learning/sparse-consolidating-memory.md) fixed the original test numbers on 2026-11-27. Probe tables stay on the laptop in `runs/sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/capacity-results-2026-11-29.md`.

[Experiment reports](../README.md)
