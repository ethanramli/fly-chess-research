# Static check of the simulated eyes

## Result

The frozen Eyes v1 renderer passed its software checks: 7 of 7 unit tests passed, and its picture generator rerun produced byte-identical JSON. Across 960 square-and-piece-pair cases, the mean ink difference was smallest at 0.0527, with a 5th percentile of 0.1179 and a median of 0.1903; the three hand-written example boards drove 1,946, 1,917 and 1,880 of 5,543 photoreceptors, with largest current 1.5. Two moves on the start board had weighted input overlap of 0.761 and 0.7351. This supports Volume 1, Chapter 3: Choices as engineering evidence about the input interface, not evidence that the Fly can see, learn or choose: no graph simulation, learning or training ran, and no development or locked puzzle was read.

## What was tested

This static check ran on 2026-10-31 and was clarified on 2026-11-18. It used the frozen renderer with identity `5ec27466a30d29208afb431f48ebc7ab4bcbfe29cb31296a4b556abb75290cff` and graph file `.cache/full.npz` SHA-256 `4d63295f5e0d9b9ca7b4cf7802f975c2fc9fad87f29ee451305ccab5de02abe2`. It used 5,543 photoreceptors. Each square had 67 to 107 photoreceptors, with median 87, and 9 to 51 distinct columns, with median 21. The renderer used 32 x 32 DejaVu Sans grey pictures, mover level 1, opponent level 0.5, and a +0.5 mark on the from-square and to-square; 1.5 was the largest current.

The 960 piece-separation cases are 64 squares times the 15 pairs of six piece types. “Mean ink difference” is the average absolute difference between two pictures across a square's photoreceptors. The three fixtures were White e2e4, Black e7e5 from Black's seat, and White Nxe5. The unit checks covered synthetic retinas, the real retina arrays and a 4-neuron `SparseTrainer` plumbing case. “Input overlap” compares two move inputs as shared current divided by the larger current; one means identical inputs and zero means no shared current.

## What went wrong

- Point sampling gave identical inputs for 21 of 960 adopted-picture square-and-pair cases; viewing-cell sampling removed every identical case. The adopted viewing-cell comparison had minimum mean difference 0.0527, 5th percentile 0.1179 and median 0.1903.
- At the chosen half brightness, the smallest opponent-piece difference was about 0.026. Other 16 by 16 picture sets gave 35 to 74 indistinguishable cases under point sampling. The team chose DejaVu Sans because its license was clear and its worst case was strongest. The comparison used the glyphs bundled with matplotlib 3.11.1.
- The start-board overlap values were about 0.76 and 0.74. The older action-relative cue gave 0.18 using a different cell-overlap measure, so those values cannot compare the two encoders directly. An older square-brightness route had driven under 1% of cue cell activity overall and about 5% in the visual cells. That older measurement did not test this renderer.
- Eyes v1 did not run through the full graph because the memory session had a job running; the registered read-only eye test remains the place for that check, and its preconditions remain open.

## Files

- Plan: [Eye renderer design](../../../documentation/design/chess-input/eyes.md)
- Code: [eyes-v1 renderer](../../../.codebase/src/chess-input/eyes-v1.mjs), [comparison script](compare-sampling.py)
- Raw results: [check.json](check.json), [sampling comparison](compare-sampling-output.txt), [eye view](eye-view.png)

Reproduce from the repository root:

```powershell
node --max-old-space-size=256 .codebase/scripts/chess-input/check-eyes-v1.mjs --out research/reports/eyes-v1-2026-10-31
```
