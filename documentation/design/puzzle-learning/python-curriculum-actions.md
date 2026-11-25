# Volume 2, Chapter 3 — To Learn: reusable curriculum commands

## Purpose and pass rule

This page tests whether an approved curriculum step can resume with the same inputs and resource guards. It changes command orchestration only. A pass means the manifest, pins, pause state, and recovery cursor match; that permits a reviewed run, not automatic launch.

Question: can an approved curriculum step be resumed with the same inputs and resource guards?

This page owns command recipes. Use direct commands for one-off checks; register recurring work in [python actions](../../../python%20actions/README.md). Keep run identity, source pins, pause flags, and recovery state in every manifest. Training is paused until approval.

## Historical command

    npm test

The historical Lichess stage matrix and registrations are retained in the [archived command page](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/python-curriculum-actions.md). Its exact settings, 0.5 duty pacing, and result numbers remain there. No command here launches a run.
