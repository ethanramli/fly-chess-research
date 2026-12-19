# Proposal: the board view for Phase A

Volume 3 (*Can a Fly Play Chess?*, reasoning), chapters 4 and 5. **Status: decided 2026-12-19 by Claude, who holds approval while the researcher is away: option 2 with an 8 by 8 window (corrected the same day from 15 by 15, which the eye cannot show). Nothing here has run as a counted test.**

## Decision needed

Phase A of the [restart plan](restart-plan-2026-10-30.md#training-transfer-and-combinations) teaches one idea: after this capture, can the opponent capture back? Before its rules are written, the researcher needs to choose how the eye sees each proposed move.

Exploratory probes on boards from unseen games ([report](../../../research/reports/unseen-board-reading/README.md)) found two things:

1. **The view decides most of the result.** With the board fixed as today (Eyes v2), a trained reader picks a safe capture on about 70% of boards, whatever it reads. If the board is shifted so the landing square always sits in the same place, a piece list reaches 92% and the eyes 82%.
2. **The simulated wiring never beats its own eyes.** In both views a reader on the Kenyon cells does worse than the same reader on the eye input (fixed view: equal; landing-square view: 0.74 against 0.82). All 5,177 Kenyon cells are active on every board and mostly add up their inputs. Making them sparse after the fact did not help.

The restart plan requires the fly to beat a simple learner on the raw eyes by at least 6 of 60 locked pairs. Point 2 predicts that this rule fails in either view, unless the wiring changes or the learner differs from the probe's reader.

## Options

| Option | What changes | Expected result |
| --- | --- | --- |
| **1. Keep Eyes v2** | Nothing. Run Phase A as locked. | Fails: every reader stays near 70% picks. Reports a measured limit. |
| **2. Landing-square view (recommended)** | A declared aid: for each proposed move the eye sees the board shifted so the landing square sits at one fixed place. All arms get the same view, including the simple learner. | Higher scores for every arm. The fly is still predicted to lose to the simple learner, so Phase A tests whether learning on the wiring closes that gap. |
| **3. Change the wiring first** | Before Phase A, find a fly-supported change to how Kenyon cells respond (for example inhibition that makes them fire only when several inputs arrive together) and repeat the probes. | Unknown. A simple threshold after the fact did not help, so this is open research. |

Option 2 is recommended because it removes the problem the probes can measure (the view) and keeps the fly-against-learner rule as the real test. It does not decide whether the wiring adds anything. Option 3 can follow if Phase A fails only on the learner rule.

## The aid under option 2

- The view uses only the move's landing square, which the move mark already shows. It gives no attack, pin, legality or safety fact.
- Real flies turn to fixate an object, but this view is an engineered input and is declared as one, as the researcher allowed on 2026-11-01.
- Squares that fall outside the shifted board are blank. The move's origin keeps its mark if it is in view.
- The input collision check runs on the new view before any set is sealed, as for Eyes v2.
- Extra comparison arm: the same fly with Eyes v2, so the report shows what the view adds.

## Decision

Option 2, with an 8 by 8 window: the landing square sits at seat (3, 3) of the eye's 64 square seats, as in the probes. A 15 by 15 window was chosen first and then dropped the same day: the eye has 64 square seats, and splitting its photoreceptors by their own coordinates into 225 squares leaves some squares with none. The 8 by 8 window hides every piece that can capture back on 21 of 1,530 unsafe training captures (1.4%) ([check](../../../research/reports/unseen-board-reading/README.md#what-the-window-hides)). Every arm sees the same window, and the fixed-rule ceiling is scored on that window, so the hidden cases cap all arms equally and the cap is reported. Pair generation stays blind to the window. Eyes v2 stays as the reference arm. Option 3 follows if Phase A fails only on the simple-learner rule.

## What happens after the choice

I write the Phase A rules (generators, sets, arms, pass scores from the restart plan) for the chosen view and bring them back for approval. No locked set is built or opened before that approval.

[Research goals](README.md)
