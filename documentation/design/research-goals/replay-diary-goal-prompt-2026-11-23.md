# /goal prompt for the replay diary (2026-11-23)

The researcher said "run a long term goal for us to do thsi" (2026-11-23), after the design and its three decisions were approved on 2026-11-18 ([decision log](../../../research/project/decision_log.md)). This prompt holds only the claim, the done test and the stop rule. The requirements are in the [replay diary design](../neural-learning/replay-diary-memory-design-2026-11-17.md), revision 11; the workflow is the `research-loop` skill.

To keep it running across sessions, paste the block below after `/goal`.

```text
Use the research-loop skill for the whole workflow (with deep-research, and ponytail for code). Carry out stage 1 of the replay diary design (documentation/design/neural-learning/replay-diary-memory-design-2026-11-17.md, revision 11, section 7.3) to an audited, reported result, then prepare stage 2. Volume 3, chapters 4 (Process) and 5 (Evidence); the no-diary arms serve Volume 2 chapter 3. This goal authorizes: writing the stage 1 protocol file, building the receipt auditor and any missing stage 1 code, Codex code review, registration, a detached dry run and its audit, the full stage 1 run (6 seeds, 12 arms, about 6-7 hours) and its audit, and building stage 2's launch gates G1 to G3.

START with research-loop step 1: read documentation/next-checkpoint.md and the newest run manifests.

DONE only when all of these hold:
1. A stage 1 protocol file freezes the adapter, the per-seed pass formulas of section 7.3 and seeds 4101-4106 before any run; its hash is pinned in the registration.
2. The full stage 1 run is complete in all 6 seeds (a stage with any incomplete run is inconclusive, section 7), with an independent receipt audit PASS, pinned.
3. The report gives, limits first: the prerequisite (did the no-old-replays arm show damage?), each per-seed rule 1-5 for the diary arm, the original median marks for every arm, and the research-loop claim check. A pass is "assisted retention on the older cubic-exit learner", not chess, not Property 1 or 2.
4. Stage 2 launch gates G1 (game manifest with eligible-board counts), G2 (twin-pair generators with unit tests) and G3 (worked scoring examples checked against the scorer) are built and checked, or the reason they cannot be is recorded.
5. Journal, decision log, current status and next checkpoint are updated, every mistake and pivot recorded.

STOP and ask the researcher before: any stage 2 graph run; any change to a frozen gate after data; a resource limit above 2048 MiB RSS or below 256 MiB free. Also stop and report if the prerequisite fails (stage 1 cannot test the diary) or the diary arm fails to acquire (uninterpretable). Never say EUREKA.
```
