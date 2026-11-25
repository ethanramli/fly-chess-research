# Where the eye pathway sends signals

## Result

The old reader watched three cells. Each received less than 6% of the connections from its part of the eye pathway to output cells. This count guided the choice of which cells to watch in the restart eye test. It measured wiring only.

## What was tested

The script counted 5,177 Kenyon cells, 96 mushroom body output cells (MBONs) and 320 dopamine cells. KCg-d and KCab-p are two groups of Kenyon cells that carry signals from the eye pathway. Of the 5,495 synapses that KCg-d sends into output cells, MBON12 received about 0% and MBON01 received 4.7% (0.047). Most went to MBON05, MBON27 and MBON09. Of the 3,793 synapses that KCab-p sends into output cells, MBON14 received 5.7% (0.057). Most went to MBON07 and MBON06. PPL and PAM are labels for groups of dopamine cells.

The script also counted connections back from output cells to 27 of 28 dopamine cell types. The released labels tell the model which connections raise or lower the receiving cell's signal. They label 118 connections from MBON14 to dopamine cell type PPL106 and 102 from MBON12 to PPL103 as excitatory. They label 83 from MBON07 to PAM11 as inhibitory. The route from MBON05 to PAM08 mixes 81 excitatory and 141 inhibitory connections. The count alone cannot tell us how those two effects combine.

## Files

- [Restart plan](../../../documentation/design/research-goals/restart-plan-2026-10-30.md)
- [Counting script](wiring-count.py)
- [Saved counts](wiring-count-output.txt)
