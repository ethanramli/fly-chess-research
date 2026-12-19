# Replay checker tests

The [replay checker tests](test_replay_check.py) build a small synthetic record and check that a clean copy passes, each of six corruptions fails, an exact score tie is counted and a skipped draw leaves memory unchanged. Run `python -m pytest .codebase/tests/reasoning -q`. Passing shows the checker works, not that any run learned.

The [stage readout tests](test_stage_readout.py) build synthetic trace folders and check the eye-visible, never-visible and count-reader cases. They run in about 25 seconds with `python -m pytest .codebase/tests/reasoning -q`.

The [twin-pair scorer tests](test_score_twin_pairs.py) build tiny training and twin folders and check pair scoring by game, the count reader, the first and last stores, a code check that catches one changed cell, and the bootstrap lead.

The [raw-input learner test](test_raw_learner.py) teaches a synthetic feature through recorded events and checks that both twin pairs are then scored correctly.

The [swap test](test_intervene_kc.py) builds twins that differ only in three cells: swapping those cells makes the boards trade places, a sham swap changes nothing, and restoration is exact. It also checks that the discovery split of games is fixed.

[Software tests](../README.md)
