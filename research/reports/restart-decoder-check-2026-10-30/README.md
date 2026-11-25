# What the restart decoder could find in made-up data

## Result

The decoder found a signal that kept the same meaning across pairs. For example, at signal strength 0.2 with 50 features and 48 pairs, 17/20 datasets met the 36/48 cutoff (0.85). When the signal flipped with context, its average score stayed near chance through strength 1.6, with both 48 and 96 pairs. The random-label controls passed on 1/40 datasets with 48 pairs (2.5%) and 0/40 with 96 pairs (0%). The result shows why a missed signal in the restart eye test could reflect a limit of the decoder.

## What was tested

The code generated 20 datasets per setting and 40 random-label datasets for each pair count. It tested 48 and 96 pairs, with 50 or 500 features per example. For each setting it varied signal strength from 0.05 to 1.6. The decoder had to classify at least 75% of pairs correctly (36/48 or 72/96). Both examples from a pair stayed together when the code split training and test data. One self-test checked the solver's gradient against 1e-05. The other used an easy signal and the decoder got 48/48 pairs right on each of five datasets.

## What went wrong

- The original plan to hold out one pair at a time was estimated to take 8 hours. Before reading any grid results, the check switched to eight groups. This trained on 42 rather than 47 pairs in the 48-pair condition. The run took 2925.6 seconds.

## Files

- [Restart plan](../../../documentation/design/research-goals/restart-plan-2026-10-30.md)
- [Code](check.py)
- [Results for each setting](output.json) and [run log](run.log)
