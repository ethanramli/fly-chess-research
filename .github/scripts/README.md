# Checks

These scripts keep the repository clean. Each one fails when it finds a known mistake and prints the file, the line and the fix. Run them all from the repository root before you commit:

```sh
python .github/scripts/check-readme-navigation.py
python .github/scripts/check-pages.py
python .github/scripts/check-numbers-kept.py --base HEAD~1
python .github/scripts/test_checks.py
npm test
```

On this laptop, use `%USERPROFILE%\.venv-class\Scripts\python.exe` in place of `python`. The workflow `.github/workflows/checks.yml` runs the same commands on every push and pull request.

All three scripts use Python's standard library only. They read the files that Git tracks, so files that exist only on this laptop can't make a check pass. They skip `archive/` and `.agents/`, and they skip text inside code blocks and code spans.

## check-readme-navigation.py: links and folder maps

It fails when:

- a local link points to a file or heading that doesn't exist
- a folder map leaves out a tracked folder
- a tracked Markdown file can't be reached by following links from `README.md`

A folder map sits between `<!-- directory-map -->` and `<!-- /directory-map -->`. It gives each tracked folder one entry with a plain description. The checker reads single-line links, reference links, encoded spaces, heading links and HTML anchors. It skips web links.

For an unreachable page, the error says: "PATH is not linked from any page. Link it from its folder README, or merge it into the page that owns its facts."

## check-pages.py: page rules

It reads every tracked Markdown file and fails on each row below.

| What it finds | What the error says |
| --- | --- |
| A code label that matches `\b[PGQ][0-9]{1,2}\b`, such as `P1` or `G0` | "Write a plain name, such as 'Property 1', instead of the code." |
| The stamp `LAUNCH OK` | "Say what was checked and what it showed, instead of a stamp." |
| A heading that holds "Addendum", "Update" or "Correction" and a date | "Rewrite the facts in place, and add one line to documentation/history.md." |
| A file name that ends in a version, such as `-v2`, `-r1`, `-final` or `-old` | "Merge this page into the page it is a version of. Each version is a row in that page's Versions table." |
| A code block longer than 30 lines | "Save this output as a .log file beside the page, and link to it." |
| `documentation/current-status.md` over 400 words, or with no YYYY-MM-DD date in its first 3 lines | "Cut the status page to 400 words and date it. Older facts belong in documentation/history.md." |
| A `research/reports/*/README.md` whose first `##` heading isn't `## Result` | "Start the report with '## Result': what was tested, the numbers, pass or fail, and what it means." |

The version-name rule applies to Markdown files only. Live code keeps its names.

To allow one exception, add a line to `.github/scripts/allowed-exceptions.txt`: the path, then `#` and the reason.

## check-numbers-kept.py: result numbers survive edits

It compares the repository with a base commit, given as `--base`. For each Markdown file under `research/` or `documentation/` that changed or was deleted since the base, it collects every number in the old version that has a decimal point, a percent sign or a slash, such as `0.71`, `26%` or `26/48`. Each of those numbers must still appear in some tracked Markdown file under `research/` or `documentation/`.

The error says: "NUMBER from PATH is gone. Put it back in the report that owns this result."

When a number is not a result, such as a process ID, add a line to `.github/scripts/dropped-numbers.txt`: the number, the old path, then `#` and the reason.

## test_checks.py: the checks catch what they should

For each row in the tables above, it writes a small bad example and a small good example into a temporary folder. It passes when every check fails on the bad example and passes on the good one.

## npm test: the code works

It runs the code tests in `.codebase/tests/`. A test that needs a file that exists only on this laptop skips when the file is missing, so GitHub can run the rest.

## Add a check

When an agent makes the same mistake twice, follow [Turn a repeated mistake into a check](../../.agents/skills/readme-maestro/SKILL.md#turn-a-repeated-mistake-into-a-check) in README Maestro. Then add the check to this page and to the rule table in `AGENTS.md`.
