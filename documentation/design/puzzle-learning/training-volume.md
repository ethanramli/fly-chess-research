# Volume 1, Experimental Process: Can repeating verified lessons repair the choice?

Ran on 2026-10-06. Result: [training volume report and audit](../../../archive/early-development/research/reports/training-volume-resumed2-2026-10-06/README.md).

Repeat the same four checked lessons and measure every legal move after 8/32/128 experiences. Keep lesson coverage, learning rule, starting seeds and controls fixed. The test asks whether more practice on the same lesson improves the model’s next choice.

## What to compare

- Compare the absolute and relational inputs under useful feedback, absent feedback, a count-matched shuffle and disabled learning. Keep stimulus counts, timing and bounds fixed. Unknown outcomes supply no feedback.
- Score every legal move at 8, 32 and 128 experiences. Require the selected move to meet the independently verified objective and the improvement to survive repeat, reset and restoration checks.
- Run all declared budgets. Keep every checkpoint and report any competing move that takes first place. A better margin between two reviewed moves cannot pass if a different wrong move remains first.
- Measure compute per invocation. Resume only from a verified checkpoint into a new directory. [Exact commands and recovery records](../../../archive/early-development/research/reports/training-volume-resumed2-2026-10-06/README.md)

## What a pass would tell us

If the taught choice improves and lasts across increased doses, insufficient practice becomes a supported explanation. If only its margin improves or gains plateau, preserve that failure at the tested doses. Test unfamiliar positions with frozen memory separately. Larger doses, wider coverage and different spacing are different tests.

[Jacob and Waddell, 2020](https://www.sciencedirect.com/science/article/pii/S0896627320302208), DOI 10.1016/j.neuron.2020.03.013, motivates testing repetition and spacing. The fly experiment studied complementary aversive and safety memories. Its trial counts do not set this model’s dose. A longer wait on the laptop does not add modeled neural time.
