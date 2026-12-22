# Replay tools

Use these to record one run's chess choices and rebuild them with separate code. They serve the [first replay](../../../research/reports/first-replay/README.md) in Volume 3, chapter 4.

| Tool | Use |
| --- | --- |
| [Recorder](replay_record.py) | Re-run the first lessons of the pinned three-seed memory run and record every teaching draw, its scores, chances and generator state. |
| [Move explorer](replay_explore.py) | Compare two candidate moves at one saved snapshot and trace the score gap to output cells, shared and unshared Kenyon cells, and slow versus lesson memory. |
| [Stage trace](trace_stages.mjs) | For each twin pair, run the good, bad and optional irrelevant boards through Eyes v2 and the gaze view, then the Kenyon-cell pass, on the real wiring or a Phase A control wiring (`--control`); writes dense float32 rows to a fresh folder. |
| [Replay checker](replay_check.py) | Rebuild each recorded draw from the raw board cache, wiring matrices and certificates without importing the recorder or the run code, then try six corrupted copies. |
| [Twin-pair scorer](score_twin_pairs.py) | Score each twin pair's move on both boards with a frozen store saved by `stageB86.py`, `stage_b87_dense.py` or `stage_b88_fixes.py` (`SAVEW`), check the rebuilt codes against the saved ones, and compare two arms by a game bootstrap. Serves the [Phase A pilot](../../../research/reports/phase-a-pilot/README.md). |
| [Gaze eye dump](dump_gaze_eyes.mjs) | Write the eye input of every row of a board folder, without the simulation: the gaze view, or Eyes v2 with `--view v2`. |
| [Raw-input learner](raw_learner.py) | A Phase A comparator: online logistic regression on the gaze eye input, replaying the fly's own teaching events once each, then scoring twin pairs. With `--width 5177` it reads a Kenyon-cell cache instead, and `--columns` limits it to listed columns. |
| [Ridge cross-check](ridge_check.py) | A second learner for the same events: weighted ridge regression in closed form on each distinct taught move, read in chunks, scored on twin pairs. Serves the [rival checks](../../../research/reports/rival-checks/README.md). |
| [Cell discovery](discover_cells.py) | Choose the swap's Kenyon cells from discovery games only (a fixed hash splits the games) and list the confirmation pairs the swap may use. |
| [Kenyon-cell swap](intervene_kc.py) | Swap a frozen set of Kenyon cells in the move's row between the safe and unsafe twin, rebuild both codes and rescore with a frozen store; compare with a sham swap matched by activity decile, and check exact restoration. |
| [Stage readout](stage_readout.py) | Read the stage trace folders (train and test): visibility, relevance, logistic and class-mean readers, shuffled control, count reader, game bootstrap, and branch per view. |
| [Equal-count readout](equal_count_readout.py) | Fit the same stage readers, then score only twin pairs whose boards hold equal opponent piece counts, where the count reader gives no help. |
| [Code-width sweep](code_width_sweep.py) | Fit the stage readers on top-k Kenyon codes (k from 256 to 2048, graded and on/off), score all and equal-count pairs, and apply the fixed rule that picks the next memory version's code. |
| [Shrink grid](shrink_grid.mjs) | Run one twin pair per game through the gaze view and the Kenyon-cell pass under ten simulation settings (steps, input strength, normalisation). |
| [Threshold grid](threshold_grid.mjs) | The shrink grid's pairs at the pinned setting under changed constant drives: none, shared values set to a target share of active Kenyon cells, and per-cell thresholds. Serves the [threshold check](../../../research/reports/threshold-check/README.md). |
| [Shrink measures](shrink_measure.py) | From the shrink grid, measure the twin-to-unrelated ratio, the 256-cell tie share and the active share per setting, and name the fixed branch. |
| [Wiring readout comparison](compare_wiring_readout.py) | Fit the stage readers on a real and a control wiring's traces, score the same test pairs and report control minus real by paired game bootstrap. |
| [Control cache builder](build_control_cache.mjs) | Rebuild a board folder's Kenyon-cell cache under a Phase A control wiring (gaze view unless `--view v2`, graph seed 1 unless `--graph-seed`), in shards, then merge them. |
| [Dense memory, version B87](stage_b87_dense.py) | The Stage B memory with `CODE=dense`: each move read as graded activity over all Kenyon cells. `CODE=sparse` reproduces `stageB86.py` exactly. Needs the laptop's data and the shared memory helpers. |
| [Lesson swap checks 4 and 5](lesson_swap_code_screen.py) | Check 5 replays the fly's recorded lessons with other codes and masks and fits an exact reader. Companion scripts: [scaling check](lesson_swap_scaling_check.py), [raw look](lesson_swap_raw_look.py) and the exploratory [reader probe](lesson_swap_reader_probe.py). Serves the [lesson swap](../../../research/reports/lesson-swap/README.md). |
| [Fix stage, version B88](stage_b88_fixes.py) | `stage_b87_dense.py` with three optional code fixes: `PROJ=k` removes the k strongest directions shared by all moves, `WHITEN=eps` evens out all directions, and `CODE=both` reads the sparse and dense codes together. With every fix off it matches B87. Serves the [Phase A fixes](../../../research/reports/phase-a-fixes/README.md). |
| [Engineered memory](engineered_knn_memory.py) | A disclosed engineered memory, not part of the fly: it keeps every tried move with its outcome and scores a new move by its five most alike kept moves. `--mode lookup` and `--view eyes` are its required controls. Serves the [Phase A fixes](../../../research/reports/phase-a-fixes/README.md). |
| [Phase A fix runner](phase_a_fixes_run.py) | Copy of the run script for the Phase A fixes: the same-code check, every fix on the fly and both control wirings, scoring and the summary. |
| [Lesson swap](lesson_swap.py) | Relearn each lesson of a saved dense memory from its own slow store using another memory's recorded moves, measure how alike a board's moves look in Kenyon cells, and fit a simple reader on each lesson's tried moves. Serves the [lesson swap](../../../research/reports/lesson-swap/README.md). |

Both read laptop-only files under `runs/`. The checker's [tests](../../tests/reasoning/test_replay_check.py) build small synthetic records and run anywhere.

[Command-line tools](../README.md)
