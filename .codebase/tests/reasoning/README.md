# Replay checker tests

The [replay checker tests](test_replay_check.py) build a small synthetic record and check that a clean copy passes, each of six corruptions fails, an exact score tie is counted and a skipped draw leaves memory unchanged. Run `python -m pytest .codebase/tests/reasoning -q`. Passing shows the checker works, not that any run learned.

The [stage readout tests](test_stage_readout.py) build synthetic trace folders and check the eye-visible, never-visible and count-reader cases. They run in about 25 seconds with `python -m pytest .codebase/tests/reasoning -q`.

The [equal-count readout tests](test_equal_count_readout.py) reuse those folders, whose boards all hold equal piece counts, and check that a signal reads "beyond the count" and noise leaves the count open.

The [code-width sweep tests](test_code_width_sweep.py) check the graded and on/off top-k codes on a small matrix, then run the sweep on those folders.

The [shrink measure tests](test_shrink_measure.py) build synthetic grids: identical settings point to the wiring, and a wider twin gap at 32 steps is named.

The [wiring readout comparison test](test_compare_wiring_readout.py) gives one synthetic wiring no signal and the other a clear one, and checks that the second reads better.

The [split judge tests](test_judge_split.py) check the Go and Not-ahead branches on synthetic per-game scores and that the discovery hash splits the games.

The [twin-pair scorer tests](test_score_twin_pairs.py) build tiny training and twin folders and check pair scoring by game, the count reader, the first and last stores, a code check that catches one changed cell, and the bootstrap lead.

The [batch tests](test_stage_b88_batch.py) check that an arm waits until enough RAM is free. The [fast engine tests](test_stage_b88_fast.py) check the Rust loops against the plain loops of `stage_b88_fixes.py` on small made-up problems, and the fast scorer against the original scorer on cells that hardly vary. They skip themselves when Rust is missing.

The [centre boards tests](test_centre_boards.py), [reader ceiling tests](test_reader_ceiling.py) and [recount tests](test_recount_possible_twins.py) run on small made-up folders. The [phase trainer tests](test_phase_trainer.py) cover practice orders, the snapshot rule, ties and the comparison learners. The [phase check tests](test_phase_checks.py) cover the replay, the signal swap and the reader. The [phase grader tests](grade_phases.test.mjs) cover the pass scores. The [phase verdict tests](test_phase_verdict.py) cover each verdict, the replay condition and the signal rule. The [C1 score check tests](test_c1_score_check.py) cover its training orders, its update and its verdicts. The [visual route tests](test_read_visual_routes.py) cover the cell groups and each verdict. The [pass score power tests](test_pass_score_power.py) cover the simulated pass rules.

The [raw-input learner test](test_raw_learner.py) teaches a synthetic feature through recorded events and checks that both twin pairs are then scored correctly, that board centring subtracts each board's own mean, and that `--columns` reads only the listed features.

The [ridge cross-check tests](test_ridge_check.py) check that events pool per taught move, that the fit finds the signal feature, and that reading in chunks does not change the fit.

The [swap test](test_intervene_kc.py) builds twins that differ only in three cells: swapping those cells makes the boards trade places, a sham swap changes nothing, and restoration is exact. It also checks that the discovery split of games is fixed.

[Software tests](../README.md)
