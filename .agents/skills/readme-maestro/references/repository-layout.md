# Repository layout

Read this page before you add, move or merge a file. It says where each kind of fact lives and what each page must look like. The [check guide](../../../../.github/scripts/README.md) lists the scripts that enforce it.

## Where each fact lives

Each kind of fact has one home. Every other page links to that home.

| Fact | Home |
| --- | --- |
| What FlyChess is, how to run it and where things are | `README.md` |
| Rules for agents, and the check that enforces each rule | `AGENTS.md` |
| What is happening now, the next step and the open decisions | `documentation/current-status.md` |
| Every past decision, mistake and change of direction | `documentation/history.md` |
| Rules every experiment must follow | `documentation/design/research-goals/science-rules.md` |
| The plan for an experiment, written before it runs | `documentation/design/<topic>/<experiment>.md` |
| The result of an experiment | `research/reports/<experiment>/README.md` |
| The plan for the five-volume book | `research/literature/writings/` |
| Each outside source and what it supports | `research/literature/source-solution-register.md` |
| Shared code, runners and tests | `.codebase/src/`, `.codebase/scripts/` and `.codebase/tests/` |
| Commands for long runs | `python actions/` |
| Raw run outputs | `runs/`, on this laptop only and not in git |
| Work from before the October 30 restart | `archive/`, kept as it is |

## Page shapes

### Report

Each experiment has one report. Write it in this shape:

```markdown
# <What was tested, in plain words>

## Result

<Two to five sentences: what was tested, the numbers, the cutoff,
pass or fail, and what it means for its chapter.>

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |

## What was tested

<The setup, the controls and the cutoffs, in plain words.>

## What went wrong

<Each mistake and its fix, one line each.>

## Files

- Plan: <link to the plan page>
- Code: <link>
- Raw results: <a path under runs/ on this laptop, or files in this folder>
```

Leave out **Versions** when the experiment ran once. Leave out **What went wrong** when nothing went wrong.

### Experiment plan

1. The first line names the volume, the chapter and the question.
2. The plan then says what changes, what is compared, the cutoffs and the command to run it. Fix the cutoffs before any data exists.
3. After the run, add one line under the title: "Ran on YYYY-MM-DD. Result: [report](<link>)." The result itself stays in the report.

### Status page

```markdown
# Current status

**YYYY-MM-DD.** <One sentence on what is happening now.>

## Last result

## Next step

<Say whether it needs the researcher's approval.>

## Open decisions
```

Keep it under 400 words. Rewrite it in place each time something changes.

### History page

One line per event, newest first:

```markdown
- 2026-11-23: <What was decided, found or changed, in one sentence.> [Report](<link>)
```

### Folder README

Open with what the folder is for. Then give each item one entry: what it holds, a real example and a link.

## Names

- Name a file for what it holds, such as `engineered-memory-test`.
- Give each line of experiments one report. Each new version is a row in its **Versions** table.
- Leave live code names as they are, even when they hold a version, such as `eyes-v2`. Runs and tests depend on those names.

## When pages disagree

Trust the newest record. A run's `manifest.json` and `summary.json` in `runs/` beat any page, and a later page beats an earlier one. Write the winning fact in its home. Add a history line that says which record was wrong.

## Links to deleted files

Git keeps every deleted file. To point at one, link to it at a tag or commit where it still existed:

`https://github.com/ethanramli/fly-chess-research/blob/<tag-or-commit>/<path>`
