# Board and move encoding

The encoder turns a chessboard and proposed move into inputs for the model's light receptors. New tests use [Eyes version 2](eyes-v2.mjs). The [gaze view](eyes-gaze-v1.mjs) for Phase A is an 8 by 8 window with the landing square at seat 27. It shows a dim picture where a captured piece was removed. A software check rejects two boards that produce the same input image when their correct moves differ. [Eye design](../../../documentation/design/chess-input/eyes.md)

[The first renderer](eyes-v1.mjs) remains available for earlier experiments. It uses Carlo Esposito's placement with the project's [piece pictures](eyes-v1-pictures.json) and their [license](eyes-v1-pictures-LICENSE.txt).

Other retained inputs serve earlier registrations. The [board and history input](public-lesson-frame-cue.mjs) uses absolute positions. The [move-relative input](public-action-relative-cue.mjs) positions pieces relative to the destination. [Its second version](public-action-relative-cue-v2.mjs) uses the last player's perspective for positions with a move history. [Chess input plans](../../../documentation/design/chess-input/README.md) · [Source guide](../README.md)
