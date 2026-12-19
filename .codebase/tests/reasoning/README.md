# Replay checker tests

The [replay checker tests](test_replay_check.py) build a small synthetic record and check that a clean copy passes, each of six corruptions fails, an exact score tie is counted and a skipped draw leaves memory unchanged. Run `python -m pytest .codebase/tests/reasoning -q`. Passing shows the checker works, not that any run learned.

[Software tests](../README.md)
