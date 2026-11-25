# FlyChess project instructions

FlyChess tests whether a computer model built from a fruit fly's wiring can learn from verified chess consequences and use the learning on unfamiliar boards. The approved restart plan governs the input and feedback rules. The five-volume series is **Can a Fly Play Chess?** The researcher defines reasoning as “being able to apply many unrelated concepts to solve an unfamiliar problem.” Name the volume and chapter before proposing research. [Restart plan](documentation/design/research-goals/restart-plan-2026-10-30.md) · [Chapter plans](research/literature/writings/README.md)

## Repository rules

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
