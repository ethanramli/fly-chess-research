# Replay tools

Use these to record one run's chess choices and rebuild them with separate code. They serve the [first replay](../../../research/reports/first-replay/README.md) in Volume 3, chapter 4.

| Tool | Use |
| --- | --- |
| [Recorder](replay_record.py) | Re-run the first lessons of the pinned three-seed memory run and record every teaching draw, its scores, chances and generator state. |
| [Move explorer](replay_explore.py) | Compare two candidate moves at one saved snapshot and trace the score gap to output cells, shared and unshared Kenyon cells, and slow versus lesson memory. |
| [Stage trace](trace_stages.mjs) | For each twin pair, run the good, bad and optional irrelevant boards through Eyes v2 and the gaze view, then the Kenyon-cell pass; writes dense float32 rows to a fresh folder. |
| [Replay checker](replay_check.py) | Rebuild each recorded draw from the raw board cache, wiring matrices and certificates without importing the recorder or the run code, then try six corrupted copies. |
| [Stage readout](stage_readout.py) | Read the stage trace folders (train and test): visibility, relevance, logistic and class-mean readers, shuffled control, count reader, game bootstrap, and branch per view. |

Both read laptop-only files under `runs/`. The checker's [tests](../../tests/reasoning/test_replay_check.py) build small synthetic records and run anywhere.

[Command-line tools](../README.md)
