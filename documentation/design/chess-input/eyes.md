# Volume 1, Choices: How should the model receive a chess move through its eyes?

Ran on 2026-10-31. Result: [static renderer checks](../../../research/reports/eyes-v1-2026-10-31/README.md). See also the [eye tests](../../../research/reports/eye-test/README.md).

Give the renderer a board and one legal move. It sends a current to each lit photoreceptor. The pictures and currents are software choices. They do not model how a living fly sees a board.

## Draw the board after the move

1. Map 5,543 photoreceptors to their squares using the pinned graph's `retina_idx`, `retina_square` and `retina_uv` arrays.
2. Show the board from the mover's seat. Mirror ranks for Black and keep files in the same order.
3. Apply the move, including castling, en passant and promotion.
4. Draw each piece with a 32 by 32 gray DejaVu Sans image. Average the ink over the viewing cell around each photoreceptor, rather than taking one point.
5. Multiply ink by 1.0 for the mover's pieces or 0.5 for the opponent's. Add 0.5 to mark the start and end squares. Keep the 1.5 current ceiling.

## Keep the captured piece visible

Version 1 draws only the pieces left after the move. That loses information about whether the destination was empty or held a captured piece. Version 2 adds a faded image of any captured piece at brightness 0.25. For en passant, draw it on the square where the pawn was removed. A move with no capture still produces exactly the version 1 input.

| Version | Date fixed | Code | Renderer identity |
| --- | --- | --- | --- |
| Board after the move | 2026-10-31 | [Version 1](../../../.codebase/src/chess-input/eyes-v1.mjs) | `5ec27466a30d29208afb431f48ebc7ab4bcbfe29cb31296a4b556abb75290cff` |
| Captured piece marker | 2026-11-03 | [Version 2](../../../.codebase/src/chess-input/eyes-v2.mjs) | `a35d70a8a13b3dc6030072435458f3c9d8b254fe77e311a9f196f988ec3e36d9` |

Both versions use `.cache/full.npz` with SHA-256 `4d63295f5e0d9b9ca7b4cf7802f975c2fc9fad87f29ee451305ccab5de02abe2`. Use the version named in the run registration.

## Check whether the renderer can tell the task cases apart

Use `inputCollisions` to group identical inputs. If two members of a group have different checked answers, the task set fails. Require zero such groups before using a task set. Check this again for any task that depends on castling or en passant rights, move history or other details the renderer omits. The check only shows whether the input could distinguish the cases. The [peer review](../../../research/reports/overnight-peer-review-2026-11-02/README.md) records the motivating collision and revision.

```powershell
node --test .codebase/tests/chess-input/eyes-v1.test.mjs .codebase/tests/chess-input/eyes-v2.test.mjs
```

## Source choices and limits

- The software supplies legal moves through chess.js 1.4.0. The move marks and brightness tell the model which move to compare and which side owns each piece. They do not state attack, pin or safety facts.
- The image is stretched to each square's irregular shape. Photoreceptor types all read the same gray picture. A color study would need a separate account of spectral stimulation and the type disagreements. [Retina identity report](../../../research/reports/eyes-retina-identity-2026-11-01/README.md)
- The placement and seat convention came from Carlo Esposito's fly-chess at `3c83567dfb6fa71cecc1556c75f17c8bb38fd5cf`, without its trained weights. [Pinned source and license](../../../research/literature/cesp99-retina-2026-10-28/README.md)
- [Picture data](../../../.codebase/src/chess-input/eyes-v1-pictures.json), [generator](../../../.codebase/scripts/chess-input/build-eyes-v1-pictures.py) and [DejaVu Sans license](../../../.codebase/src/chess-input/eyes-v1-pictures-LICENSE.txt)
