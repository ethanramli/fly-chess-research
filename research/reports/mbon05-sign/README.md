# MBON05 sign studies

## Result

MBON05 is a type of output cell in the fly's mushroom body. The released model treats signals from the left MBON05 cell as raising activity and from the right cell as lowering it. The left cell had no transmitter label, so the builder inferred acetylcholine from its connection labels and made its outgoing signs positive. The right cell already had a glutamate label, so the model gave it negative outgoing signs. The audit traced a software decision and did not measure how the two cells act in a fly.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Sign conditioning | 2026-11-01 | Wrote a one-seed, two-association comparison with four conditions under each sign variant. | Not launched; the adapter and serial execution prerequisite were unresolved. |
| Sign provenance | 2026-11-01 | Traced the sign from the released labels through the program. | The model applied the expected sign to all 112 outgoing connections from the right cell. |

## What was tested

The audit checked the released labels and verified that the alternate setting changes only 112 outgoing connection signs. [Saved runtime evidence](runtime-result.json)

The proposed conditioning comparison would use the same graph and the same signals relayed from Kenyon cells. Its four conditions would use true feedback, no feedback, shuffled feedback or learning turned off. The proposal did not launch.

## What went wrong

The conditioning page initially read like an experiment report although it had not launched. It is now marked as a proposal with no result. The runner cannot be invoked twice without recomputing its KC relay and changing sign assumptions, so an isolated adapter is required.

## Files

- Raw results: files in this folder.
- Source findings: [conditioning at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/mbon05-sign-conditioning-2026-11-01/README.md) and [provenance at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/mbon05-sign-provenance-2026-11-01/README.md).
