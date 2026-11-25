# Move search and feedback tests

Run `npm test` from the repository root. Tests compare bounded search and proof checks against small positions with known consequences.

- [Seeded search](monte-carlo-puzzle-search.test.mjs) checks move exploration under the declared limits.
- [Mate proof](mate-certificate.test.mjs) and [capture proof](capture-retention-certificate.test.mjs) check legal replies and reject invalid consequences.
- [All-legal action domain](capture-retention-action-domain.test.mjs) tests history, unknown results, en passant and promotion.
- [Feedback records](experience-feedback.test.mjs) check what the teacher can record after a choice. [Stockfish targets](stockfish-target.test.mjs) check score perspective and unavailable engine estimates.

[All software tests](../README.md) · [Search and feedback plans](../../../documentation/design/search-and-feedback/README.md)
