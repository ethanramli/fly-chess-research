# Move search and consequence checking

Search suggests moves from a separate board. The teacher checks the committed move's consequence before making a feedback record. See the [search and feedback plans](../../../documentation/design/search-and-feedback/README.md).

- [Bounded search](puzzle-search.mjs) and [seeded search](monte-carlo-puzzle-search.mjs) keep hypothetical moves separate from the played move.
- [Mate proof](mate-certificate.mjs) and [separate proof checker](mate-certificate-check.mjs) check whether a forced mate follows under the declared bounds.
- [Capture proof](capture-retention-certificate.mjs) and [receiver checker](capture-retention-certificate-check.mjs) check which legal reply can take the moved piece.
- [Lesson record](consequence-lesson.mjs) gives the teacher a checked comparison between choices. [Stockfish target](stockfish-target.mjs) supplies an engine estimate for its separate teaching condition.
- [board-geometry.mjs](board-geometry.mjs): find attackers, pins and impossible piece counts from the piece positions alone, without the chess library.

[Source guide](../README.md) · [Checks](../../tests/search-and-feedback/README.md)
