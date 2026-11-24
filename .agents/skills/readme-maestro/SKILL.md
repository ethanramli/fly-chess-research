---
name: readme-maestro
description: Keep this repository clean and easy to find your way around. Use when you write or fix a README or folder map, add, move or delete a page, report or code file, run a gardening pass, or see an agent make the same mistake twice. Skip a wording fix that moves no file and changes no link.
---

# README Maestro

Your job here is gardening: keeping the repository clean in small passes as you work. It matters because agents copy what they find. A clean page shows the next agent how to write a clean page. A messy page teaches it to add more mess.

Before you add, move or merge a file, read the [repository layout](references/repository-layout.md). It says where each kind of fact lives and what each page must look like.

## Five rules

1. **Each fact has one home.** Write each result, decision and rule once, on the page that owns it. Other pages link to that page.
2. **Keep one way to do each thing.** If two status pages, runners or encoders do the same job, keep the better one. Move everything that uses the other one over, then delete it in the same change.
3. **Rewrite facts where they live.** When a fact changes, change that sentence. Git keeps the old version, so a page holds only what is true now.
4. **Turn a repeated mistake into a check.** A check is a script that fails when the mistake shows up. A written rule is the last resort.
5. **Show the check output.** Before you say the work is done, run the checks and show what they printed.

## Turn a repeated mistake into a check

A mistake counts once it has happened twice. Fix it at the first level that works:

1. **Change the layout** so the mistake can't happen. For example, if agents keep updating two status pages, merge them into one.
2. **Write a script check** that fails on the mistake. Its error message names the fix, such as "Move this result into its report and link to it."
3. **Write a test** for code behavior that a script check can't see.
4. **Write a rule** only for a judgment call that no script can make. Keep it to one line in `AGENTS.md`.

For each new check:

- Show it failing on a real past example of the mistake. Then show it passing after the fix.
- Add it to the [check guide](../../../.github/scripts/README.md), so it runs on every push and with the same command on this laptop.
- Add a line to the rule table in `AGENTS.md`: the rule, and the check that enforces it. When a check makes a mistake impossible, delete the written rule for it.

Add the check before you clean up the old cases. That way the mess stops growing while you work.

## Run a gardening pass

Run one pass at the end of every task that changed files, and whenever a check fails.

1. Run every check in the [check guide](../../../.github/scripts/README.md). Fix each failure.
2. Look at the files you changed and the folder around them. Find one mess:
   - a fact written in two places, or two pages that disagree
   - a dated note piled at the bottom of a page
   - a copy named v2, final or old
   - a broken link, or a link whose words don't say where it goes
   - dead code, or a comment that explains a workaround instead of fixing it
   - a page a newcomer couldn't follow
3. Fix that mess everywhere it appears, not only where you found it. If the same edit is needed in many files, write a small script to make it, so every file changes the same way. Keep every result number and every researcher quote word for word.
4. If a script could have caught the mess, add a check.
5. Run the checks again. Commit with a message that names the mess you removed.

The pass is done when every check passes and that mess is gone from the whole repository.

## Write pages a newcomer can follow

Every page must score 1 on the [Please No More Slop](../please-no-more-slop/SKILL.md) rubric. These habits get it there:

- Start with the answer, or with what the page is for.
- Give each page one job: a guide for doing a task, a report of a result, a reference list of facts, or an explanation of why. Split a page that does two jobs, and link the parts.
- Write headings that say the point. "The input test failed" tells the reader more than "Results".
- Keep sentences short: under 20 words for instructions and under 25 for everything else.
- Call each thing by one name everywhere.
- Use real file names, commands and numbers. A count must be true on the day you commit it.

## Write READMEs and folder maps

A README helps a reader find the file that answers their question.

- The root README says what the project is, how to run it and where things live.
- A folder README opens with what the folder is for. Each item in it gets one entry: what it holds, a real example and a link.
- Show how the parts fit by following one real task through them: its design, its code, its run and its result.
- Before you move or rename a file, search the whole repository for its path, including code, configs and run settings. Update every one in the same change, then delete the old file. Leave no "moved to" note behind.
- Some outputs, such as `runs/`, live only on this laptop. Say so wherever you link to them.

## Ask before anything git can't undo

Do reversible work without asking, then show the result. Git can bring back any tracked file. Ask the researcher first only before something git can't undo, such as deleting an untracked file, or before a research decision, such as what counts as a pass or which experiment runs.

## Test the routes

Give a new reader, such as a fresh agent, only the root README and these tasks. Don't tell them where to look.

1. Say what the project is trying to find out.
2. Find the latest result and the report behind it.
3. Find a test that failed and say why it failed.
4. Run the software tests.

Wherever they get lost, fix that page or link, then test again.

This way of working comes from how Lauren Tan (poteto) keeps her codebase clean. Her skill set is [pstack](https://github.com/cursor/plugins/tree/main/pstack).
