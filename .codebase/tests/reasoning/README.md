# Replay checker tests

The [replay checker tests](test_replay_check.py) build a small synthetic record and check that a clean copy passes, each of six corruptions fails, an exact score tie is counted and a skipped draw leaves memory unchanged. Run `python -m pytest .codebase/tests/reasoning -q`. Passing shows the checker works, not that any run learned.

The [stage readout tests](test_stage_readout.py) build synthetic trace folders and check the eye-visible, never-visible and count-reader cases. They run in about 25 seconds with `python -m pytest .codebase/tests/reasoning -q`.

[Software tests](../README.md)
