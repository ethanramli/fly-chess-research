You are a strict code reviewer for a research experiment. Read-only: do not edit files. Repository root: the current directory.

Review the built stage 1 code against the frozen protocol and the design:

- Protocol: research/reports/replay-diary-stage1-2026-11-23/protocol.md (read in full first).
- Design: documentation/design/neural-learning/replay-diary-memory-design-2026-11-17.md, sections 4, 7.2 and 7.3.
- Runner: .codebase/scripts/neural-learning/run-replay-diary-cubic-v1.mjs. Compare it with the unchanged original task runner .codebase/scripts/neural-learning/run-eye-graph-memory-cubic.mjs (`git diff --no-index` the two).
- Diary and arm modules: .codebase/src/neural-learning/replay-diary-v1.mjs, .codebase/src/neural-learning/replay-arms-v1.mjs.
- Pass rules: .codebase/src/neural-learning/replay-stage1-rules-v1.mjs and its tests .codebase/tests/neural-learning/replay-stage1-rules-v1.test.mjs.
- Auditor: .codebase/scripts/neural-learning/audit-replay-diary-v1.mjs, which reuses replayFrame from .codebase/scripts/neural-learning/audit-eye-memory.mjs.

Check, with file:line evidence:

1. The task's four original arms run byte-identical logic to the original runner, so they can reproduce the original records exactly.
2. Every yoked arm gets the diary arm's exact trials (input, pulse, unknown flag), and the five replay controls change only old-lesson replays, as design 7.2 says. In particular: does each yoked arm make the same graph passes and observe calls as the diary arm through block B0, so the T0 snapshots can be equal bit for bit?
3. The diary arm's replay is one earlier entry after each lesson, with the teaching level recomputed from the stored valence and the present prediction.
4. The pass rules module implements protocol rules 1 to 5, the prerequisite and the verdict order exactly. Flag any reading that differs from design 7.3, and any way a rule can pass while the design's question fails.
5. The auditor would fail for the right reason on a corrupted run. Name any check that cannot fail, and any receipt the auditor does not verify.
6. Resume, failure status, pins, resource guards and the 14-hour wall limit are correct. Can a resume silently mix runs?
7. Anything that wastes hours of compute: crashes late in a seed, files that grow without bound, the run never ending.

Run the tests: `node --test .codebase/tests/neural-learning/replay-*.test.mjs`. Do not run the graph runner (it takes hours).

End with exactly one verdict line: LAUNCH OK, or DO NOT LAUNCH, followed by the numbered required fixes. Label each finding REQUIRED or OPTIONAL.
