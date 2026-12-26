# FlyChess project instructions

FlyChess tests whether a computer model built from a fruit fly's wiring can learn from verified chess consequences and use the learning on unfamiliar boards. The approved restart plan governs the input and feedback rules. The five-volume series is **Can a Fly Play Chess?** The researcher defines reasoning as “being able to apply many unrelated concepts to solve an unfamiliar problem.” Name the volume and chapter before proposing research. [Restart plan](documentation/design/research-goals/restart-plan-2026-10-30.md) · [Chapter plans](research/literature/writings/README.md)

## TEMPORARY: researcher away, 2026-12-05 to 2026-12-09 15:00

Remove this section when the researcher returns on Wednesday 2026-12-09.

The researcher said on 2026-12-05: “if you achieve it, fine. if you dont. dont stop, dont ask. find a way. research, find novel solutions, poke at random angles.”

- **Goal.** Solve memory (Volume 2, chapters 3 and 5) all the way through chess. The researcher approved the whole queue: the final test on fresh seeds, the all-285-PN limit run, how many ideas fit, the pinned Stage A test, then Stage B chess. When something fails, diagnose it and try new angles. Do not stop to wait.
- **Decide alone.** Do not ask the researcher anything. Write each experiment's rules before it runs, and judge in-scope work with the Science Review skill. If a result would change the research direction, record the decision and its reasons in [history](documentation/history.md) and keep going.
- **Skills, always on.** Use Science Review for judgement, Problem Solving deep in thought (Solo) for every diagnosis or design, Please No More Slop for every document, Ponytail for any code, and README Maestro for gardening. Haiku agents write the code, at most 4 at once.
- **Laptop.** It stays plugged in the whole time, and all 8 CPUs may be used. Hold the battery at 60% with `C:\Users\ethan\battery-watch\hold60.ps1` (restart it after a reboot). Watch battery health in `C:\Users\ethan\battery-watch\battery-log.csv`, which logs every 30 minutes, and in its daily battery reports. Lower the load if the laptop runs hot or charge behaves oddly. Launch long runs detached, with a manifest.
- **Push checkpoints to GitHub.** The researcher said: “routinely push to github btw, thats another rule. i wil lbe able to check ur latest checkpoints from there. thast teh only sort of communication you will get from me.” Commit and push to `main` after each result and at least every few hours. Keep the [checkpoint report](research/reports/sparse-consolidating-memory/README.md) current, since `runs/` is not tracked. Run the checks before each push.
- **Live state.** The memory results log is `runs/sparse-consolidating-memory-2026-11-28/reviews/problem-solving-v18/capacity-results-2026-11-29.md`. The final-test queue is `final-test-queue.ps1` in the same folder.

## Repository rules

Skip the global ARTEMIS mobile-testing workflow in FlyChess.

| Rule | Check |
| --- | --- |
| Link every page from its owner. Update legal local links, headings and folder maps in the same change. | `check-readme-navigation.py` |
| Use plain names, one Markdown page per experiment, a Versions table, a short dated status, and a Result section first in each report. Correct facts in place and put past decisions in history. Save long outputs beside their pages. | `check-pages.py` |
| Preserve result numbers when moving or merging reports. | `check-numbers-kept.py` |
| Keep bad and good fixtures for each check. | `test_checks.py` |
| Keep code tests runnable on GitHub. Skip tests that require laptop-only files when they are absent. | `npm test` |

Run the commands in the [check guide](.github/scripts/README.md) before committing. Stage new navigation paths so the checker can see them. Walk the links you changed to confirm their wording and meaning.

## Judgment

- Write labels in plain words such as “Property 1.” Preserve researcher quotes exactly. Keep raw data and active pinned source paths intact. Link to a tag for retired pages.
- Ask before actions Git cannot undo or decisions that change the research. Get the researcher's approval for each experiment. Read the [science rules](documentation/design/research-goals/science-rules.md) before designing one.
- Reread each page before editing. Other sessions may be working in the repository. Leave their changes and machine-local files alone.
- Register recurring commands with the shared Python runner. Use direct commands for one-off checks. Preserve run identity, resource guards and recovery behavior. Leave registrations paused during research pauses. [Python actions](python%20actions/README.md)

## Skills

Read the applicable repository skill before acting. Combine skills when the work overlaps. Follow the user's requested scope and applicable approval boundaries.

| Skill | When to use it |
| --- | --- |
| [Problem Solving](.agents/skills/problem-solving/SKILL.md) | Diagnose surprises, contradictions and blockers. |
| [Deep Research](.agents/skills/deep-research/SKILL.md) | Answer a research question or check a claim against evidence. |
| [Ponytail](.agents/skills/ponytail/SKILL.md) | Write, fix, review or refactor code, including dependency choices. |
| [Please No More Slop](.agents/skills/please-no-more-slop/SKILL.md) | Write or review technical and research prose and labels. |
| [Science Review](.agents/skills/science-review/SKILL.md) | Review decisive designs, controls or measures, substantive results or revisions, and readiness for main claims or submission. |
| [README Maestro](.agents/skills/readme-maestro/SKILL.md) | Maintain reader routes, README maps and indexes, and clean repository pages. |
| [Build Skills](.agents/skills/build-skills/SKILL.md) | Create, revise or reproduce a skill or change its routing. |
| [Delegate](.agents/skills/delegate/SKILL.md) | Scope, assign and integrate authorized parallel work. |

## Resume research

Establish what the last run did, report its result and wait for approval.

1. Read [current status](documentation/current-status.md). Compare it with the newest `runs/**/manifest.json` by modification time, live Node and Python processes, the selected registration's pause flags, and `git log -5`.
2. Prefer the run artifacts. A manifest that says running without its live process describes an interrupted run. If the status page is stale, reconstruct the outcome from the manifest, `summary.json` and `records.jsonl`. Rewrite status in place and record the event in [history](documentation/history.md).
3. Tell the researcher the volume and chapter, last result, next step and approval state. Wait for approval before launching.

For evidence-bearing runs, write `manifest.json` before starting and at the end. Keep status, process ID, command arguments, code and input pins, start and end times, volume and chapter. Save outcomes in `summary.json` and `records.jsonl`. Update the status page when a run ends or the direction changes.
