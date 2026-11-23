# How overnight work is checked

The lead reads the raw records and writes the pages you will review. A worker may find quotes, repair named links, write a check against a given example, or run a named read-only command. The gate verifies the worker's result, and the lead reads every line of any proposed edit before accepting it.

| Rule | Who or what checks it |
| --- | --- |
| Only the requested branch receives accepted changes. Main has no new commits and nothing is pushed. | Lead checks the branch and the final comparison with main. |
| Frozen code, protocols, evidence and recorded paths stay in place. Existing source code is outside worker scope. | Accept-worker checks card and diff paths against protected folders and tracked manifest and registration references. Lead also checks the final changed-path list against frozen records, including records outside Git. |
| Re-read files and preserve work from other sessions. | Lead works in a separate checkout and compares existing drafts when using them. |
| Each worker receives an exact path list and an edit limit of at most 150 lines. Worker types and preservation rules must be valid. | Accept-worker lints the cards, rejects overlapping edit paths in a wave, and checks each committed change. |
| A move preserves lines and a wording change keeps its written facts. | Accept-worker compares moved lines and fact tokens. Lead checks the complete diff for meaning and scope. |
| Search quotes are real. Two workers search independently and every finding is checked. | Accept-worker checks each quote at its stated line. Lead pairs the cards and reads the union against the file. |
| Use a script for mechanical edits. Include a failing example for checks. | Lead reads each transformation and its full diff. Each named check must fail for its planted example and pass on the clean revision. |
| Every worker check passes and measured counts stay flat or fall. | Accept-worker runs the lead's listed checks and compares the tracked counts before and after. Lead checks measure output independently. |
| The first wave has at most three cards. A whole wave must pass before a larger wave. Stop a job type after two rejections until its card is fixed. | Lead checks card and receipt history before starting a wave. The linter caps a wave at twenty. |
| Every accepted worker commit has a gate receipt. Reject a failed result as a whole. | Lead integrates the exact checked commit. Accept-worker audits Git history against receipts. |
| Use plain words, maintain navigation, keep one short current status, and publish results in their home report. | Docs and navigation checks cover changed labels, status length and tracked README targets. Lead checks current claims against artifacts, meaning, history and links. Researcher approves the write-once wording. |
| Checks run on each push, with existing dependencies only. | Lead reads workflow and dependency diffs and runs the listed checks. |
| Retired encoders cannot gain new callers. | Import check enforces the researcher-approved list. The lead prepares the decision. |
| Keep the input check read-only, name the chapter and the blocked feedback test, and show each measured number beside its cutoff and brain-free comparison. | Lead reviews the proposal, synthetic tests and result layout. Researcher sets cutoffs, authorizes the exact run and reads back the result. |
| Preserve approved graph, model, learning, data-split, feedback, memory, and resource rules. No graph load tonight. | Lead checks entry points and paused registration. Researcher approves any later graph command. |
| Record mistakes and pivots, gather one independent review per phase, and answer every finding. | Lead writes a dated journal entry or scoped handoff record, records research pivots in the decision log, links the evidence in the ledger, and keeps the morning packet in the goal's order. Researcher reads back the phases and approves any new rules or future bench work. |

## Card file

Use a JSON file with an id, job, purpose, instruction, exact allowed paths, line cap, checks, and preserve rule. Checks are argument arrays run from a clean result checkout. Use the resolved Python or Node executable, or npm.cmd on Windows. Keep card inputs, outputs, and the ledger outside that checkout. Find and measure cards have no writable paths. The lead gives the gate a read-only result JSON file. Find results are a list of objects with path, line, and quote. Measure results are the saved command output as a JSON string.

For a change, the worker returns one commit with a Worker-card trailer and the card id. For read-only work, the base commit is the result revision. Run the gate from the result checkout and give it the lead ledger's absolute path. Commit passing receipts on the overnight branch. The lead reviews the full diff and integrates the exact commit so the audit can find it by hash.

Run the linter with one argument per card after the lint flag. Run the gate with the card, the reviewed base, and any result file. Run the audit on the overnight branch. The ledger records failed results as well as accepted ones.

