# Both connection sign settings missed the memory cutoff

## Result

The team compared the original graph labels with an alternative that reversed signals from one output cell. After a delay, the taught answer needed to keep at least 70% (0.70) of its earlier lead over the wrong answer. The original version kept 69.0984107% (0.690984107) and the alternative kept 69.2944946% (0.692944946). Both missed the cutoff. This test of two assigned answers on one development seed gives Volume 2, *The Classroom*, no reason to choose either label.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Released labels | 2026-11-01 | Used the graph's existing signs. | Missed the retention cutoff. Took 791.42 seconds and peaked at 315.36 MiB RSS. |
| Curated label | 2026-11-01 | Flipped 112 outgoing signs from one MBON05 cell in memory. | Missed the same cutoff. Took 785.95 seconds and peaked at 315.38 MiB RSS. |

## What was tested

Both versions started with the same two assigned answers and the same inputs. The team compared true feedback, absent feedback, shuffled feedback and learning turned off. The model used one starting seed, an eye reader that relayed the 20 strongest cell signals, and an eight-step graph. The score for each version used its own pretraining activity as a reference. The two versions could make different choices and receive different feedback after training started. The [full score tables](comparison-results.md) give every score gap in each condition.

The adapter now saves a copy of each candidate's raw cell activity. A separate calculation reproduced 720 trial-score triples and 80 score gaps within 1e-10. It also reproduced the raw rates in the condition with learning turned off. The team checked all local updates and fresh restores, including 3,616 recorded update frames for the released version. The same session wrote both the pilot and the audit. The audit used saved responses for the learned trajectories.

The passive reader matched all 14 cell identities. It returned the same observations when the team switched the order of two legal moves and left the board, history and model state intact. All 14 cells responded differently between those inputs and none stayed at zero or reached the ceiling. The reader passed 13/13 focused software checks. The full suite passed 761/767, with the same six failures from old archive paths. The test attached no learning memory. It checked recording behavior on four presentations, without testing whether the responses reveal a safe capture.

## What went wrong

- The first audit used a saturation limit of 6. The trainer uses 10, which the replay used. The raw-score audit also switched from reading a whole log to reading its first line before launch.
- Generic action status failed to track a foreground run. The observer used the live process command and recorded launch handle. It also stopped repeating messages when only resource readings changed.
- The first draft guessed the number of local frames and overstated the effect of the sign change. The final audit supplied the count. Both versions missed the same cutoff.
- The complete 48-pair eye test remained blocked. The frozen protocol required a gain of 1.8, but the tested learning rule tops out at 1.0. It also needed a justified way to turn the five cell types' signals into a move score.
- One planned move family used en passant after a capture, which requires a preceding double pawn move. A replacement had examples but lacked proof that they came from 48 independent training games. [FIDE rule 3.7.3](https://handbook.fide.com/chapter/E012023)
- A source lookup hit a CAPTCHA. The publisher excerpt covered the sign assumption, while receptor behavior remained unresolved. The separate sign audit owns the source findings. [Sign audit](../mbon05-sign/README.md)
- A source on a different output cell reported inhibition in 4/17 tested neurons across 12 flies. Its result concerns that cell and its targets. It cannot settle which signs or move scores to use for MBON05. [Physiology study, Figure 4B](https://elifesciences.org/articles/85756)

## Files

- [Pilot code](pilot.mjs), [raw-score audit](audit-raw-scores.mjs) and [reader check](check-full-reader.mjs)
- [Results](comparison-results.json), [chart](retention-chart.html), [overlay check](overlay-check.json) and [software checks](software-verification.json)
- [Launch commands and receipts](execution-receipts.json), [process observations](process-observations.jsonl) and [source hashes](source-identities.json)
- Raw results and replay audits are on this laptop under `runs/overnight-eyes-reader-2026-11-01/`.
