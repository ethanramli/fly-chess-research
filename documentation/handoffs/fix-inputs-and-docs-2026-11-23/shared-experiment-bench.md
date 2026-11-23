# Proposal for a shared experiment bench

**Decision requested.** Approve a design pass for one shared way to run, record and check new experiments. This proposal serves Volume 1, Methodology, [chapter 4, Experimental Process](../../../research/literature/writings/01-methodology/04-experimental-process.md). Building the bench would need separate approval.

**One runner, one record, one auditor.** A new experiment would supply a settings file and one learner function. The shared runner would handle input identities, fresh memory, exposure order, resource limits and recovery. Each run would write a manifest before the first observation and update it at completion or interruption. The manifest would point to exact inputs, settings, code, raw records, and the question and chapter. A separate auditor would reconstruct outcomes from those records and refuse missing or inconsistent evidence.

**Standard comparisons.** Each mainline learner experiment would give independently verified consequence feedback in its informative condition. The declared controls would use matched exposure and timing with feedback shuffled, absent, or learning switched off. An unverified consequence would produce no teaching event. The settings would name what may change and what must stay fixed. The auditor would check that those conditions received what the settings declared. A future design should demonstrate the shared path using a small synthetic example and reproduce a published result from its saved records before asking for a graph run.

**Retired input encoders.** Inventory direct callers, recorded runs and evidence references. Ask the researcher to approve each proposed retirement after the input check. Keep each retired encoder at its recorded path. The import check would block a new source file from using one after approval.

**Current-result box.** For new reports, put the question, run state, outcome, strongest limit and links to the manifest and audit at the top. Link other pages to that box. For old reports, leave frozen files in place and use an approved linked note when one is needed.

**Next step after approval.** Draft the settings, learner and auditor contracts, together with a worked synthetic example and a migration plan for future experiments. If this proposal is deferred, continue to use each experiment's existing runner and record.
