# Python actions

Use a Python action when you need to repeat a command or watch a long job. A JSON registration names the command, inputs, limits and output folder. The runner saves full logs under `runs/python-actions/` on this laptop and prints a short message when progress changes or the job stops.

[`fly.cmd`](../fly.cmd) calls the [shared runner](curriculum.py). The runner checks input hashes, records the process it starts and handles recovery. See the [pause controls](fly_controls.py) or the [monitor for a separately launched audit](audit_status.py).

## Inspect a run

Read [current status](../documentation/current-status.md) first. Choose the registration for the job you want to inspect. Run the commands below from the repository root in PowerShell. The launcher uses `%USERPROFILE%\.venv-class\Scripts\python.exe`.

```powershell
.\fly.cmd status
.\fly.cmd --config "python actions\curriculum-step.json" status
.\fly.cmd --config "python actions\curriculum-step.json" watch --seconds 60 --interval 30
.\fly.cmd --config "python actions\curriculum-step.json" logs --stream stderr --bytes 1200
.\fly.cmd --config "python actions\curriculum-step.json" plan audit
```

`status` with no configuration shows the default campaign. The example selects the tracked [single step registration](curriculum-step.json). `watch` stops showing updates when its time window ends. `plan audit` shows the command and anything that prevents it from starting. [Command and recovery guide](../documentation/design/puzzle-learning/python-curriculum-actions.md)

## Find a registration or tool

<!-- directory-map -->
| Folder | What it holds |
| --- | --- |
| Chess data (on this laptop at `python actions/chess-data`) | Prepare games and lessons. For example, [verify an extracted Lichess archive](chess-data/verify_lichess_archive.py). |
| [Curriculum](curriculum/README.md) | Find registrations and the scripts that write them. |
| Memory inputs (on this laptop at `python actions/memory`) | [Build a package of contact sites](memory/build_fly_connections_apl.py) for the memory model. |
<!-- /directory-map -->

The root keeps the shared runner, its tests and the default single-step registration used by the launcher.

## When an action earns its place

Register a repeated command with the existing runner first. Write an action when it can watch a process, find a published checkpoint or collect a bounded result across jobs. Use a terminal command for a single check or edit.

Use the [archive](../archive/README.md#retired-python-actions) for past run registrations, fixed-run monitors, experiment analyses and benchmark campaigns. For replay, use the revision and registration recorded by the run.
