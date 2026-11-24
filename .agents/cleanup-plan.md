# Cleanup plan

Carry out this plan exactly. The design is finished. Your job is to carry it out, not to change it. If the plan doesn't cover a case, choose the option that keeps more facts, and list the case in your final reply.

This plan overrides AGENTS.md where it says to keep frozen copies, add dated addenda, keep versioned files, record each mistake in several places, or keep next-checkpoint.md.

## Read first

1. `.agents/skills/readme-maestro/SKILL.md`: how this repository stays clean
2. `.agents/skills/readme-maestro/references/repository-layout.md`: where each fact lives, and the shape of each page
3. `.github/scripts/README.md`: the checks you will build
4. `.agents/skills/please-no-more-slop/SKILL.md`: the writing rubric

## Team

You are the only Sol (high). Never start another Sol. Your workers are Luna (medium), up to 20 at once, run through the Delegate skill. Give each Luna one slice, the four files above and that slice's row from the table in Step 3. No two slices share a file.

A slice is done when the checks pass on its files and a second Luna, one that didn't write the slice, scores every changed page 1 on the Please No More Slop rubric. A slice that fails goes to a new Luna. After two failures, do that slice yourself.

## Step 1: set up

1. Confirm this session runs in `C:\Users\ethan\Documents\fly-chess-research`. Workers start from this checkout.
2. Throw away the cancelled plan:
   - `git restore --staged --worktree documentation/handoffs/README.md documentation/next-checkpoint.md`
   - `git rm -f documentation/handoffs/fix-inputs-and-docs-goal-2026-11-23.md`
   - `git worktree prune`
   - Ignore the branch `fix-inputs-and-docs-2026-11-23`.
3. Commit the waiting changes as they are:
   - `git add .agents/cleanup-plan.md .agents/skills/readme-maestro .github/scripts/README.md`
   - `git commit -m "Rewrite README Maestro as the gardening guide and set the cleanup plan"`
4. `git tag before-cleanup-2026-11-24`

## Step 2: build the checks

Build `check-pages.py`, `check-numbers-kept.py` and `test_checks.py`, and extend `check-readme-navigation.py`, exactly as `.github/scripts/README.md` describes. Use Python's standard library only, and give each script to one Luna. Replace `.github/workflows/readme-navigation.yml` with `.github/workflows/checks.yml`, which runs the guide's commands on every push and pull request. Make tests that need laptop-only files skip when those files are missing.

`test_checks.py` must pass before Step 3. Then run every check once, and give each slice the failures in its files.

## Step 3: clean, slice by slice

Rules for every slice:

- Keep every result number and every researcher quote word for word.
- Keep every data file (`.json`, `.jsonl`, `.csv`) exactly as it is.
- Leave untracked files alone, because git can't bring them back.
- Write history lines into `documentation/history-parts/<slice-name>.txt`, not into `history.md`.
- When pages disagree, follow "When pages disagree" in the layout page.
- To link to a deleted file, use `https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/<path>`.

| Slice | What to do |
| --- | --- |
| Memory test reports | Merge `memory-test-2026-11-03` (version 1) and `engineered-memory-test-v2` through `v8` into `research/reports/engineered-memory-test/README.md`, in the report shape, one Versions row each. |
| Eye test reports | Merge `seeing-test-2026-11-03` (version 1) and `eye-test-v2-2026-11-03` into `research/reports/eye-test/README.md`, in the report shape. |
| Other report families | In the report shape, merge: both `memory-retention-continuation` folders into `memory-retention-continuation/`; `neuron-reader-design-review`, `neuron-reader-build` and `neuron-reader-graph-audit` into `neuron-reader/`; both `mbon05-sign-*` folders into `mbon05-sign/`; `long-term-memory-proposal` and `long-term-memory-v1-live-comparison` into `long-term-memory/`; `elife-prospective-scope` and `research-scope-elife-readiness-2026-11-02.md` into `elife-scope/`. |
| Each other report folder, one slice per folder | Rewrite `README.md` in the report shape. Move each finding from files that record an agent's prompt or reply, such as review rounds and transcripts, into the README, then delete those files. Keep every file a run wrote. Give `restart-decoder-check` and `restart-wiring` a README. |
| `research/journal`, after all report slices | For each entry, move any fact its report lacks into that report. Write one history line for each decision, mistake or change of direction. Then delete `research/journal`. |
| `research/project` | Turn `decision_log.md` into history lines, then delete it. Keep `researcher_vision_2026-10-01.md` word for word. Leave `project_overview.md` for the lead. Clean the other pages in place. |
| `research/literature` | Clean every page. Merge notes that cover the same source. Keep the source register and the five-volume writings. |
| `research/outreach` | Clean the Markdown pages. Leave data files as they are. |
| `documentation/design`, one slice per topic folder | Keep one plan page per experiment, in the plan shape. Fold older versions into it. Replace any result with a link to its report. |
| Old status pages | Turn `documentation/handoffs`, both `current-status-history` files, `relocation-map.md` and `next-checkpoint.md` into history lines. Pass any fact that is still current to the lead. Then delete them. |
| `documentation/writing` and `documentation/ideas` | Clean in place. |
| Code, one slice per topic, covering that topic's folder in `.codebase/src`, `.codebase/scripts` and `.codebase/tests` | Delete a file when no code, config or registration in `python actions/` names it, apart from its own tests. Delete those tests with it. Keep the code that the plan pages for the three-board feedback test and replay diary stage 1 name, because both are built and waiting for approval. Leave live code names as they are. Update every link to a deleted file. Clean each README. `npm test` must still pass. |
| `python actions/` | Clean the README. Leave the code. |

## Step 4: the lead's pages

Write these yourself, in the shapes the layout page gives:

1. `documentation/history.md`: merge every history-parts file into it, newest first. Then delete `documentation/history-parts/`.
2. `documentation/design/research-goals/science-rules.md`: move the sections of `AGENTS.md` from "Objective and boundaries" through "Reusable resources" here. Clean the wording. Keep every rule and every researcher quote.
3. `AGENTS.md`, under 800 words. Include: what the repository is; the rule table, with each rule beside the check that enforces it; the judgment rules (plain words, ask before anything git can't undo or any research decision, run no experiment without the researcher's approval, read `science-rules.md` before designing an experiment); the skill table; and how to continue the research from `current-status.md` and the newest `runs/**/manifest.json`.
4. `documentation/current-status.md`, under 400 words.
5. `README.md`: what FlyChess is, taken from `project_overview.md`, how to run it and where things live. Add one line saying `archive/` holds the work from before the restart. Then delete `project_overview.md`.
6. Rewrite each parent index (`research/README.md`, `research/reports/README.md`, `documentation/README.md` and `documentation/design/README.md`) so it lists what is left.

## Step 5: test the gardening system

On a throwaway branch, plant five messes: a page copied to a `-v2` name, a broken link, a code label, a dated addendum, and one fact written on two pages. Give a new Luna only "Run a gardening pass on this repository" and README Maestro. Record which messes it fixed, then delete the branch. Leave README Maestro as it is.

## Done when

Check each item with a command or a Luna score.

1. Every check in the check guide passes on main, with `--base before-cleanup-2026-11-24` for the numbers check, and `npm test` passes.
2. Tracked Markdown outside `archive/` and `.agents/` is under 250,000 words. It is about 1,000,000 now.
3. Every page outside `archive/` and `.agents/` scores 1 on the Please No More Slop rubric, scored by a Luna that didn't write it.
4. `research/journal`, `documentation/handoffs`, `documentation/next-checkpoint.md` and `documentation/history-parts` no longer exist.
5. The garden test has run.

## Final reply

Delete this plan file and commit. Then reply with:

1. A before-and-after table: Markdown words, files, versioned page names and code files.
2. The garden test result.
3. The number of lines in `allowed-exceptions.txt` and `dropped-numbers.txt`.
4. Each case the plan didn't cover, and what you chose.
