# Earlier curriculum measurements

The independent audit replayed all 1,653 reviewed lesson records. In separate tests, a lesson could change the model's choice and later lessons could displace it. These earlier checks support the [main report](README.md), which explains where the curriculum failed to separate safe moves from unsafe ones.

| Find | Measured result |
| --- | --- |
| [Reconstructing the first curriculum](#building-and-checking-the-first-curriculum) | The audit replayed every reviewed record against its saved game and lesson history. |
| [Checking whether choices lasted](#keeping-learned-choices-through-later-lessons) | Later lessons sometimes displaced an earlier choice. |
| [Preparing the next lesson set](#preparing-the-next-lesson-set) | Preparation checked whether the right moves and saved states were ready before training. |
| [Checking which moves could be taught](#checking-boards-and-certified-consequences) | Proof records distinguish verified outcomes from unknown or mismatched outcomes. |

Open a section for its comparison and exact run values. A paired lesson checks the same move when it has different outcomes on two boards.

## Building and checking the first curriculum

RSS is the process memory in RAM.

The audit replayed 1,653 records. Preparation checked which boards and moves the curriculum could use. Each row gives the workload that produced its time and memory figures.

| Retrieval job | Workload or comparator | Result | Scope and limit |
| --- | --- | --- | --- |
| Reproduce the lesson audit | Separately implemented reconstruction against the recorded source/history | 1,653 records replayed; 54.2s; 75.8 MiB peak RSS | Independent integrity check; it does not measure safe-move choice |
| Check training-row preparation | Independent source-history and immediate-consequence replay | 1,024 training rows passed; 300.4s; 95.3 MiB peak RSS | Validation/final were unopened in that receipt |
| Check candidate search coverage | Fixed starting boards and a bounded branch search | 44/44 roots, 1086 branches, two families, zero unknown branches; 316.1 seconds; 84.8 MiB peak RSS | The search finished the full list of training boards. |
| Check the lesson-set constraint | Existing boards and the two-piece absolute-pin probe | 43/44 roots already had six pieces. The probe found 34 open-defender captures, zero eligible board variations and zero pairs with the required pin. | This measures what boards were available for practice. |

A board variation changes the position to create the required comparison between a pinned defender and an unpinned one. The search log uses `training-roots-exhausted` when it checks the last starting board in the training list.

<details>
<summary>First lesson set and preparation settings</summary>

### Preparation and resource checks
- Five new groups of software fixtures passed without starting a graph. The first attempt could not start a child process (`spawn-EPERM`). The approved full npm suite passed 229/229 after that attempt. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L838)
- Progress receipt: 500/14,161,451 frames,23 lessons. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L943)
- Resource record: 766.6 seconds, 96.2 MiB peak resident memory. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1310)
- A separately implemented audit independently reconstructed and replayed all 1,653. 54.2s, 75.8 MiB peak RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1344)
- 2026-10-23 - Pin-theme v2 candidate sampling completed in 1,286.6s at 183.7 MiB RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1347)
- First lesson-preparation attempt used the older v1 history binder, which misreads Lichess `Site` URLs `/game/<id>` and rejected chunk 0 (0/32 prepared). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1349)
- 2026-10-23 - Pin-theme lesson audit v3 passed independent source-history and immediate-consequence replay for all 1,024 training rows (300.4s, 95.3 MiB peak RSS), with validation/final unopened. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1352)
- The current roots lack an actor-side non-focal sliding pinner. 43/44 roots already use the six-piece ceiling. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1353)
- 2026-10-23 - Targeted two-piece absolute-pin probe v3 ran on the existing 43 training roots: 34 open-defender captures, zero candidate mutations/configurations and zero pinned pairs (0.61s, 48.3 MiB peak). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1353)

### Principles curriculum
- Stage 12 also requires 32 colour-balanced opening pairs/64 completed games per mode/replica/control in a pinned mini-position/reference-policy pool: at least 20/32 pairs favor informative over each control and game-point rate advantage is at least 0.15. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/principles-curriculum.md#L70)
- Eta controls how much one lesson can change a connection. The reference uses eta 0.5. It also sets eight neural steps per frame, step duration 0.075, decay settings tauKC 0.4, tauShort 0.6 and tauLong 1, connection-strength bounds 0.2-1.8 and activityScale 1.5. Pin or separately version these settings before use. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/principles-curriculum.md#L242)
- Pin Stockfish binary/hash/version, one thread, 16 MiB hash and node budgets 2000/10000. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/principles-curriculum.md#L258)
- Existing dispatch supports 1/3/5/7 plies. Nine needs a new reviewed task version. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/principles-curriculum.md#L275)

### October 23 · Train-only preparation and source audit
- passed 45/45, exit 0, in 241003.6521 ms. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L68)
- The default sandbox's first attempt failed with WinError 10061 and is preserved. The same pinned action then succeeded with network access approved, publishing 1,024/1,024 train histories in four batches (861,751 response bytes), final unopened. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L146)
- Together they checked 8,642 mutations and 5,665 same-capture comparisons (92.6s, 75.7 MiB). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L152)
- The curator searched 128 fixed training rows, found 20 Stage 1-eligible lessons, examined 2,261 branches, and emitted zero families at `training-roots-exhausted` (596.2 seconds, peak RSS 87.5 MiB). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L178)
- Stage 1 data search v3 completed under its Python action: 44/44 training roots, 1086 branches, two families, zero unknown branches, stopped at `training-roots-exhausted`, peak RSS 84.8 MiB, 316.1 seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L260)
- Independent replay passed source/history/legal checks in 1.22 s, peak RSS 48.4 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L610)
- Bounded Python-action search of the pinned v7 validation split: 128 rows inspected, 20 Stage 1 eligible, 251 branches checked, one candidate family, zero unknown branches. 52.2 s, peak RSS 79.4 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L610)
- Independent source audit `research/reports/lichess-foundations-pilot-2026-10-21/validation-candidate-source-audit-v1.json` passed source membership/split verification (76.5 s, 101.4 MiB peak). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L616)
- Independent v2 replay passed 1,653/1,653. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L690)

### Curriculum readiness and competing teaching signals
- Focused v2 checks: 8/8, 6478.7503 ms. fixture [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state.md#L38)
- v6 passed 13/13 (53324.4846 ms), archived before correcting status mapping. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state.md#L75)
- One lesson changes the choice at an update size of eta >= 0.1, then the punished scratch favourite returns within 1-3 other lessons (not later at smaller eta). Below 0.1 one lesson no longer changes the choice. 21-27 of A's ~29 cue cells are also driven by the other boards' lessons (generic capture/mover/vector tokens 40/41 cells, relative-piece tokens 53/75). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state.md#L152)
- The ninth curriculum check required ten more correct choices out of 64 (+10/64) than both outcome-only and shuffled feedback. On decisive synthetic positions the fixed Stockfish targets assigned the same value to different moves on half the boards, leaving that check unlikely to pass. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state.md#L158)
- Smoke r14 validation-only audit: informative 15/16, controls 0/2/0 (ledger L061). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state.md#L208)

</details>

<details>
<summary>Training comparisons and lesson counts</summary>

### October 24 · Lesson overlap and memory tests
- Babysit (`runs/stage1-smoke-r6-babysit-1.log`, last line) recorded checkpoint gate-failed, failedGates [audit.stageAccepted], then exited (python PIDs 14944/2760 gone at 13:15). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L32)
- Run on the 12 completed v1 probes (eta 0.5/0.2/0.1): 21-27 of A's ~29 action-cue cells are also driven by moves taught on the 10 interfering boards. by token kind, A cells hit: act:captures 16/16, act:mover 10/10, act:vector 14/15, act:at 53/75 (eta-0.5 set). Pearson(signed overlap, A rank change) = 0.269 over 120 lessons. Mean signed overlap +1.08 when A's rank worsened, -1.89 when it improved. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L48)
- Open issues: v1 running (13/20 at 14:40). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L51)
- Finished 15:33 (elapsed 8250.3 s, CPU 4153.7 s, peak RSS 380.5 MiB. Within 2048 MiB / duty 0.5). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L69)
- Process check (Win32_Process): other node.exe were Codex CLI (10636) and an unrelated Vite dev server (8068/16728, `C:\Users\ethan\Documents\leoclub-idn\leo-site`). no experiment process. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L78)
- Run `runs/stage1-retention-probe-v2-no-stockfish`. `result.json` SHA-256 `6dd4efc762d61bd60cad0032e6510292588e54b6f1e6b611119a35c731e5e25f`. Protocol SHA-256 `133bffa387f9b7c07bfa235784d63239019d7ad57d4a923828f2d52c058d62e2`. Finished 17:12. Elapsed 5864.7 s. Peak RSS 386 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L87)
- Run `runs/stage1-retention-probe-v3-mover-value`. `result.json` SHA-256 `4691b533f56d51f00bcc74e5ad89237a4cb85628455b908cd8642263ce7cac21`. Protocol SHA-256 `b252ea8fb1bd194987e0d2b035def67bce2ad19e6db6e2d9cbd5d5fd3531b60e`. Registration r7 `db14a957cd47bc6d5169a54328cb365a87767dbc6437bd20678998346c68fea2`. Finished 18:47. Elapsed 5688.5 s. Peak RSS 386.4 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L94)
- Replacement: `subprocess.Popen` with CREATE_BREAKAWAY_FROM_JOB &#124; DETACHED_PROCESS &#124; CREATE_NEW_PROCESS_GROUP: 6 of 6 instrumented launches outside any job and finished. Windows raises OSError (nothing started) if a job forbids breakaway. (An intermediate breakaway check of mine failed 0/5 only because a list-form argv re-quoted the inner quotes. The raw command line works.) [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L129)
- Key numbers: inactive-synapse deviation kept after 10 lessons, from logged factors (`runs/stage1-retention-probe-v1`): eta 0.5 2e-4 / 0.1 0.25 / 0.02 0.77 (MBON12). Stockfish channel vs outcome independent (v1 failure->PAM02 31, success->PAM02 26). r6 median top1-top2 score gap 2.41e-3, spread 1.29e-2. For output neuron MBON01, 76 left and 8 right Kenyon cells have connections that can change. 229 ms wall per presentation (v3 probe). 108/491 versioned .mjs files. 0/107 tests load the graph. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L199)
- Run `runs/stage1-retention-probe-v4-tag-cue` (PID 15976, exited. Fly status "missing" with result present, progress event probe-finished). `result.json` 9eb52a69781c4997105f49a3da93b210d5f1caa4868d3093c0ce29e5117f3a61. Status no-eta-passes. chosenEta null. Elapsed 8,705.7 s, CPU 4,094.9 s, peak RSS 379 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L217)
- Why: probe v5 eta 0.5 lineage finished with retained 0/4 (files `runs/stage1-retention-probe-v5-alpha-one/probe-eta0.5-*.json`. A final ranks f0-pin-p0b 5/21, f3-blocked-p0a 2/7, f5-absent-p0a 4/7, f0-pin-p0a 4/21. Acquired after own lesson 3/4. v5 A boards equal v1-v4, scratch correct 3). v6 is the predeclared fallback (journal 2026-10-25) and runs only if v5 chooses no eta. Prepared now so it is fixed before the full v5 result. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L232)
- Run `runs/stage1-retention-probe-v5-alpha-one` (PID 13484, exited. Stderr empty). `result.json` 583cd938b8062179fc651cb5a642696ec148629f19c6cd1c6fbb4d0f8a7450fe. Status no-eta-passes. chosenEta null. Elapsed 5,685.2 s, CPU 3,071.9 s, peak RSS 386 MiB. Scratch correct 3. A boards = v1-v4. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L240)
- With update size 0.5 in probe v5, the three numbers give rank before teaching, immediately after that board's lesson, and after lessons on other boards. The board identifiers are from the saved record. On f0-pin-p0b the ranks were 11/1/5 of 21 legal moves. On f3-blocked-p0a they were 2/1/2 of 7, on f5-absent-p0a 7/3/4 of 7, and on f0-pin-p0a 10/1/4 of 21. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L241)
- Run `runs/stage1-retention-probe-v6-spaced` (PID 8156, exited. Stderr empty). `result.json` f3c87ed434044031fd5e9087fea98aebd82fd5dba7665303600d317907d05b3c. Status no-eta-passes. chosenEta null. Elapsed 12,168.1 s, CPU 6,533.4 s, peak RSS 389.5 MiB. Scratch correct 3. A boards = v1-v5. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L252)
- Probe v6 spaced the same boards' lessons. After later lessons, at update size 0.5 the verified move ranked 2/21 on f0-pin-p0b, 1/7 on f3-blocked-p0a, 4/7 on f5-absent-p0a and 3/21 on f0-pin-p0a. Only the second board still ranked its verified move first. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L253)
- Alpha3 mapping `research/reports/alpha-three-mapping-2026-10-26/mapping.json` 3420061eafebc6e4b0c1864537d94db6442830bf7a593d7b76dc430664c5e30f: left 984 edges / 639 Kenyon cells / 1 PPL106, right 1,175 / 701 / 1. 4 MBON14 readouts. 0 Kenyon cells shared with the MBON01/MBON12 pools. 582/804 (left) and 643/773 (right) of the alpha1 Kenyon-cell pool are alpha3 inputs. Peak RSS 127 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L269)
- Task reward: PAM11 16 cells, alpha1 factors -0.987/-0.986, 188 alpha1 edges, min 0.506. PPL106 left leak -0.0071. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L270)
- Task punishment: PPL106 2 cells at 1.5, alpha3 factors -1.004/-0.991, 61 alpha3 edges changed, min alpha3 gain 0.504. alpha1 leak factors about -1e-4. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L270)
- Before launch: no node experiment process live (only the unrelated next server, PIDs 5420/7904). `fly plan probe` (v7 step): ready, 16/16 pins match. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L279)
- Surrogate scratch choice agreement with the full graph 20/24. v7 taught-board correctness 91/92 lessons. no-own-lesson control 0/4. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L299)
- Restricted: relation classes at most 14.2/24 (4.2 pairs). Attack map 18.6/24 (6.6 pairs). Attack map + attacker-on-own-king-line 20.2/24 linear and 21.0/24 pairs (8.2 and 9.0 pairs). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L306)
- With k = 3 it was 17.0 and 6.8, spread 10-21. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L322)
- All 24 boards trained: graph 22/24, 10/12 pairs. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L326)
- Factors for the dopamine-cell groups: PAM02 -1.08, PPL103 -1.05, PAM11 -0.985, PPL106 -1.01 (surrogate assumes -1.01 and -0.99). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L327)
- Kenyon-cell activity in the graph is 0.993 times the surrogate assumption. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L327)
- Certified moves: relative agrees with the verified outcome on 21/24, absolute on 9/24 (13 opposed). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L352)
- Unsafe captures: relative agrees on 9/28 (19 rewarded), absolute on 15/28. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L353)
- Non-captures: 194/338 and 217/338. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L354)
- Probe v8 is still running (3/20 lineages done at 19:31. Eta 0.5 so far: f0-pin-p0b not retained, f3-blocked-p0a and f5-absent-p0a retained). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L367)
- Interfering boards correct right after their own lesson: 11-14/20 at 0.5 and 17-18/20 at 0.2. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L389)
- Finished 22:48 (UTC+7). Elapsed 14,711.8 s, CPU 7,977.2 s, peak RSS 382.7 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L396)
- Scratch 0/24. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L397)
- At eta 0.5 that board ends at 17/21. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L399)
- `plan train`: ready, no blockers, 39/39 pins match. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L434)
- First babysit state: training live, lineage r1:informative started (0/4), free memory about 6.8 GiB, guard limits 2048/256 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L442)
- Block starts 0-5: correct 0/7/20/19/7/20. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L457)
- Claude Code reaped my background waiter under a system low-memory event (Chrome about 2.4 GiB). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L496)
- `research/reports/connectome-provenance-check-2026-10-28/` (check.py, check-results.json, README). full.npz matches FlyWire Codex 783 exactly: 2,700,513/2,700,513 edges, synapse counts and signs. 134,209 neurons, all in FlyWire, super classes 100% matching. Retina types and columns consistent. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L529)
- Protocol `stage1-full-r14-protocol.json`. Builder `--mode full --revision 14`. `plan train` ready, 41/41 pins. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L541)
- Free: 81 GB disk, 5.2 GB RAM. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L543)
- State at the stop: 7/12 lineages complete (r1 all four arms. r2 informative, absent and disabled). r2:shuffled had started but was not complete. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L560)
- An event simulation with the yoking dependency and per-core speed L^(-1/3) gives: 1x0.5 = 17.9 h (matches the observed run), 3x0.75 = 5.3 h, 4x0.75 = 4.9 h, 3x1.0 = 4.35 h, 4x1.0 = 4.0 h. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L582)
- The mean activity of Kenyon cells is 2e-6 to 1e-4, against 0.038 under cue-style direct input. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L612)
- Brightness x1 to x1000 saturates at 0.7% of the cue level. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L613)
- Results: test_curriculum 33/33, test_fly_controls OK, test_detached OK. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L619)
- Tests: test_power_pacing_follows_charger_and_is_validated was added. test_curriculum 34/34, fly_controls OK, detached OK. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L655)
- D4 probe signs >=104/128. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L690)
- D5 counterfactual pairs >=26/32, all with probe ordering reversed. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L691)
- Visual Kenyon cells (KCg-d + KCab-p, 423) carry 93.7% of the eye-driven activity in Kenyon cells, at about 5.2% of cue level. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L727)
- Results: LOFO mean is 22.2 / 21.8 / 22.6 / 23.0 / 21.8 for 5/10/20/40/80 cells per token. 80 destabilises (two wirings drop to 17). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L733)
- Pair Jaccard rises from 0.49 to 0.57. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L733)
- Relative to naive, unsafe captures fall 16/16, while safe captures rise only 11/0/5 of 16, although feedback was balanced (128/128). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L751)
- Readout decomposition (trained minus naive): MBON12 falls about 0.04 and MBON01 rises 0.02-0.03, equally for safe and unsafe captures. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L757)
- Limit: it does not detect a missing zero (the score passes but gets 16-19/32 signs right), and its order criterion fails the alpha-lobe channel (0.67). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L759)
- First pre-lesson look at each training board (within-training transfer, training receipts only): sign(MBON14 - MBON07) is correct on 32-35/36 same-family probe actions and 9/10, 8/10, 7/10 cross-family. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L763)
- Top-1 choice on first-visit boards: alpha-only 21/22/21 of 23 against full 21/21/20. Late 16/16 for both. Restrained only 20/15/17 of 23 and 11/9/6 of 16 (alpha-choice-train.cjs). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L764)
- Choices correct: naive 8/24, trained 24/24, restrained reset to naive 24/24, alpha reset 13/24. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L778)
- Full score > 0 on 390/390 legal rows in every variant. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L779)
- The alpha sign is right on 46/48/47 trained, against 24/15/13 naive. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L784)
- Relaunched 18:43 UTC: launchers 14008/11880/14412, node 10796/2968/11608, duty 0.75 on AC. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L797)
- Tests: test_curriculum 42/42, test_detached 6/6, test_fly_controls 12/12. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L801)
- Tests: test_curriculum 46/46 (two-thread race: exactly one enters), test_detached 6/6, test_fly_controls 12/12. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/fix-goal-ledger-2026-10-24.md#L806)

### October 27 · Teaching with outcomes alone
- [x] Property 3 Stockfish-free path with tests (L044. 285/285 suite. The graph mechanics check is still pending) [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/stage1-outcome-only-plan-2026-10-27.md#L74)

</details>

<details>
<summary>First learning gate and October 19–22 preparation</summary>

### October 11 · First learning gate
- All four frozen acquisition gates pass in the runner, with positive mean signed preference0.0004217424 versus absent-3.4109689e-8, shuffled-0.0001022367 and disabled0. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L67)
- 2026-10-12 informative interference endpoint: after all 16 actual intervening teaching experiences, the original eight contexts remain 8/8 correct. Mean signed margin decreases from 0.0004217424 to 0.0003331930. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L73)
- It has 8/4/8 panels and was already consumed by the historical assay, so it cannot meet the current 24/16/64-board, six/four/eight-family quotas and is not reused. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L95)
- Its resumed5 invocation took 4,776.95 seconds (79.6 minutes) for2,957 presentations. This is a partial/recovery invocation, not a whole-study runtime. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L126)
- Informative was7/8 correct (mean margin0.0001719065506300127). Absent was5/8 (0.00000015922705642864612). phase/action-matched shuffled was7/8 (0.00025046077313220776). Disabled plasticity was0/8. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L126)
- The static shuffle analysis was extended to include cumulative acquisition-plus-reversal target labels:36/64 align to final reversal truth versus a31.98828125/64 mean over exploratory seeds0-511. 117/512 schedules are at least this aligned. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L138)
- Cue0000 contributes0.0007018065739 of the0.0006284337800 net eight-cue margin difference (112%). Other cue differences offset part of it. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L141)
- Informative reversal gains ranged 0.816587707779048 to 1.04074653842754. Shuffled reversal ranged 0.798927866587531 to 1.06013466731741. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L147)
- Peak RSS175.015625 MiB. CPU 2309.829 seconds. wall 7389.54118 seconds (123.159 minutes), including sleep and the inflated timer. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L169)
- It builds24 stages,672 episodes, fixed shuffle seeds20261011/20261014/20261015, and explicit continuous/pre-reversal/initial entry-state declarations. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L177)
- At 19:16, authoritative CIM inspection found no matching runner/auditor and free memory was 650.1 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L228)
- Free RAM was 1008.3 MiB at observation. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-11-curriculum-g0-receiver.md#L232)

### 2026-10-20 registered run babysitter
- Final Python action suite:19/19 passed, no graph or real recovery launched (`runs/python-actions/20261020T064341-1f6317fe/`). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-20-registered-run-babysitter.md#L29)

### October 21 · Curriculum run
- Verified 35 original source/dependency/graph/annotation pins. Hashing peak RSS 71.99 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L11)
- Peak RSS56.33 MiB preparation/55.32 MiB audit. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L45)
- The registered180-second download ended with curl28 after29,671,071/307,234,795 bytes (about0.16 MB/s). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L57)
- ## 2026-10-21T12:00:59.328310+00:00 - block check registration corrections [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L93)
- ## 2026-10-21T12:01:45.146108+00:00 - first block recovery checks [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L98)
- ## 2026-10-21T12:05:45.310564+00:00 - pending-receipt publication implementation [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L105)
- ## 2026-10-21T12:11:59.401589+00:00 - recovery checks and budget review [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L115)
- Re-observed checkpoint 009380/4689 receipts with192.7 MiB RSS,9305.9 MiB free and zero stderr. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L117)
- ## 2026-10-21T12:15:14.118785+00:00 - schedule budget verified. Replay evidence gap [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L122)
- ## 2026-10-21T12:19:26.713265+00:00 - separate replay and documentation milestone [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L127)
- ## 2026-10-21T12:26:25.539947+00:00 - source provenance audit next step [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L138)
- ## 2026-10-21T12:30:51.490300+00:00 - candidate-source audit implementation checks [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L147)
- ## 2026-10-21T12:33:12.378872+00:00 - first candidate audit checks and pacing review [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L154)

### October 22 · Connecting lesson preparation to training
- Inspection of the actual curator manifest and all train/validation solver FENs proves maxPieces=6 was already enforced: train24 four-piece/28 five-piece/76 six-piece. validation20/27/81. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-22-babysit-integration.md#L67)
- New fixed-rule construction completed cleanly in20261022T061942-7491a36c:19/44 training roots reached,512 branches,1 family,zero unknown,branch-bound,278.01s/81.19 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-22-babysit-integration.md#L183)
- The new, separately pinned validation-only sampler scanned the verified 6,157,341-row source in 376.3 seconds, peak RSS 168.6 MiB, 0.5 CPU duty. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-22-babysit-integration.md#L368)
- The v2 preparation completed 192/192 rows, 192 Stage 1 task-domain eligible, zero unknown actions, 25,184 source plies, 78.1 seconds, 81.5 MiB peak RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-22-babysit-integration.md#L375)
- The corrected v5 producer ran to completion over 128 training rows and 1,536 branches, emitting three provisional families in 386.5 seconds at 86.9 MiB peak RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-22-babysit-integration.md#L400)
- Run `runs/python-actions/20261023T023955-1728c8f8` exited 0: 7,362 static mutations, 7,007 capture comparisons, 1,653 flips, spanning 43 source games (1,215 failure-to-success. 438 success-to-failure), 256.1s, 76.4 MiB peak RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-22-babysit-integration.md#L490)
- V1 moved non-king pieces only and found zero pairs after 5,775 mutations/2,843 comparisons in 54.9s/70.9 MiB (`runs/python-actions/20261023T025817-688d4dcf`). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-22-babysit-integration.md#L501)
- 2026-10-23 pin-theme query v1 result: the registered prepare action completed (363.0s, 78.8 MiB peak RSS) and the separate source audit passed (58.3s, 99.5 MiB). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-22-babysit-integration.md#L512)
- The candidate family key retained too much exact geometry: the observed 1,650/1,653 unique signatures means it is too specific to populate the frozen family quotas. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-22-babysit-integration.md#L562)

</details>

<details>
<summary>October 23 lesson methods, results and restart checks</summary>

### October 23 · Coupled feedback
- 79/79 checks, 123284.3376 ms. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-coupled-feedback.md#L116)

### October 23 · Checks before moving to the next stage
- completed with 71/71 passing, exit 0, 643024.3448 ms. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-post-interference-promotion.md#L48)
- reports `not_registered`, 0/12 accepted. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-post-interference-promotion.md#L52)

### October 23 · Stage 1 run and replay
- Train: 24 boards, 6 families, 12 pairs, 6 per stratum (`research/data/lichess-stage1-synthetic-v1`, 16.7 s, 80 MiB). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L31)
- A seeded puzzle-ID hash pre-selection (1/256, outcome-blind) finished the full 6,157,341-row scan in about 4 minutes: 967 eligible, 96 sampled. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L41)
- Independent audit passed all splits: train 24/6/12, validation 16/4/8 (4 per stratum), final 64/8/32 (16 per stratum). Families and source games disjoint. All certificates replayed. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L43)
- Underneath, the review was not ready: node-limited Stockfish searches usually end mid-iteration with only a bound, and the pinned exact-score rule (correctly) refuses bounds, so all-legal reviews almost never complete (an earlier probe measured 42/124 unavailable). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L48)
- Event-start receipts show why (observation, not yet a tested diagnosis): after 32 events the readout differs from baseline mainly on actions that received failure feedback (their MBON01 rises from about 0.0249 to about 0.028), while unpunished quiet moves keep the highest scores. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L74)
- Tests updated for the extra assessments: 37/37 pass. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L76)
- Different boards share 32.8%, mostly the six board-independent tokens. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L102)
- Measured on the 24 Stage 1 training boards with the r1 replica seed (script `cue-overlap.mjs` in the session scratchpad): 12.9 stimulated cells per cue. Two moves on the same board share on average 85.6% of their cells (Jaccard. 3,953 pairs), identical for success-vs-failure pairs. Typically 12 of 13 cells are shared. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L102)
- Offline, training rows only (`encoder-check.mjs`): same-board overlap 0.856 -> 0.183. a logistic token scorer (a representation diagnostic, not the Fly) fits 10/20 -> 20/20 training boards and scores 3/24 -> 11/24 on held-out training families. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L110)
- Tests 45/45 (+ 57/57 broader). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L112)
- Within-event learning now works and is move-specific. Examples (event-start rankings before and after one pulse on the same board): success taught on `g7f7` raised it from rank 7/21 to 1/21 (`f0-pin-p0b`). Success on `c6b5` 3/26 -> 1/26. Failure on `h4h5` lifted the correct `h4g5` from 19/21 to 7/21. a punished move dropped out of the top three. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L118)
- Cross-block retention is weak. `f2-pin-p1a`'s correct move was rank 15/22 in block 1 and 11/22 in block 4. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage1-end-to-end.md#L120)

### October 23 · Process status
- The v4 producer completed (receipt `runs/python-actions/20261023T061157-e89378d5`) in 589.0 seconds at 162.3 MiB peak RSS. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-status-routing.md#L63)

### October 23 · Lesson and train updates
- Registered v5 checks passed 27/27, exit 0, 86521.865 ms. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-training-phases.md#L44)

### Receiver schedule and independent lesson replay
- The preflight used a 32/16/32 schedule of synthetic conditions. Static checks and inert-array software checks passed. The plan still required a separately authorized graph run. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L325)
- The lesson audit independently checked 192/192 source and history rows and found no unknown actions. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L425)

</details>

## Keeping learned choices through later lessons

These checks ask whether a taught move stays first after lessons on other boards. An immediate rise in rank measures the effect of one lesson. The later rank measures what remained. Each lineage is one run with its own update setting and saved memory. A scratch choice is the model's choice before teaching. The tests reused four target boards and tried five update sizes, 0.5, 0.2, 0.1, 0.05 and 0.02. The rule chose the largest setting that kept the verified move first on at least three of the four boards.

| Retrieval job | Comparator | Result | Scope and limit |
| --- | --- | --- | --- |
| Check immediate learning | Certified move before and after one pulse; informative condition against controls | The certified move often rose to rank 1, but lesson-start choices were 8/32 versus 7-9/32 for every control | Smoke r6; immediate repair and curriculum-level retention are different claims |
| Check whether later lessons use the same cells | Input cells for a target board against cells active in later lessons | 21-27 of the target board's ~29 input cells were also used by other lessons. Overlap and rank change correlated at r = 0.27. | A calculation on saved data measured overlap. |
| Check what remained after later lessons | Ranks of verified moves before teaching, after their own lesson and after later lessons | Final ranks at update size 0.5 were 2/21, 1/7, 4/7 and 3/21. | Four boards in probe v6 with spaced lessons. |
| Check the score | Which of two output groups, MBON14 and MBON07, had higher activity, compared with the verified outcome | Matched the outcome on 95/96 training moves versus 34/96 before practice. | The comparison covers training moves. |

<details>
<summary>Open retention, memory and final-audit receipts</summary>

### Memory v8 proposal 2026-11 07
- This changes several things at once: capture coverage (about 8 times more), no quiet neighbours in the store, the safe/unsafe balance (39% safe), and every full store holding the same 2,509 examples. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/memory-v8-proposal-2026-11-07.md#L15)

### 2026-10-23 babysit stage memory handoff
- suite passes 18/18 in [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage-memory-handoff.md#L93)

### 2026-10-24 stage1 memory retention fix
- Smoke r6 (action-relative cue): one success pulse lifts the certified move, often to rank 1, but informative lesson-start choices were 8/32 against 7-9/32 for every control. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L7)
- A no-graph analysis (`research/reports/stage1-retention-probe-2026-10-24/cue-crosstalk.mjs`) shows 21-27 of A's ~29 action-cue cells are also driven by the interfering lessons' moves (capture-type cells 16/16, mover 10/10, vector 14/15, relative pieces 53/75). The signed overlap correlates with A's rank change (r = 0.27). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L31)
- The cross-talk diagnostic on v2 (200 lessons) gives the same picture as v1 (signed-overlap vs rank-change r = 0.22. Mean +0.92 when A worsened, -2.55 when it improved). `f3-blocked-p0a` is never acquired: its certified move stays last (7/7) even right after its own success lesson. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L43)
- Real-graph mechanics check (`research/reports/alpha-one-mapping-2026-10-25/mechanics-check.mjs`): task reward drives PAM11 factors -0.99 and changes 188 alpha1 edges (min gain 0.51). a non-task reward pulse reaches PAM11 only by network leak (factor -4e-5), so alpha1 changes by about 1e-5 there, not exactly zero. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L70)
- No-graph diagnostic (scratchpad script, not a repository artifact. Cue v4 cell assignments from the pinned mappings, eta 0.5 probes): the alpha1 cells of A's certified move are hit by the interfering success lessons about as often as those of its alternatives (alternatives with more hits: 0/20, 2/20, 1/6, 0/6), so alpha1 cross-talk does not obviously explain the loss. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L103)
- Findings (diagnostic, partly hypothesis): v7 retention needs A's own lessons in the surrogate (no-own-lesson control 0/4). The r11 learner plateaus near 12/24 training boards under rotation and shows no held-out-family transfer (2/24 = scratch). a supervised perceptron on the same tokens reaches 10/24 held out, so D2 looks representation-limited. Removing restrained recovery raises fit (18/24) but lowers probe retention (1/4), unresolved. 74/182 v7 Stockfish pulses oppose the verified outcome. MBON01 input is 13% plastic. MBON07 -> PAM11 is negative in the pinned graph (sign convention unverified). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L131)
- Diagnosis (partly hypothesis): exact-offset facts rarely repeat across families (79% of deciding v4 facts are unseen in training), and an offset alone does not say whether a piece can reach the landing square. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-24-stage1-memory-retention-fix.md#L147)

### October 27 · Earlier retention probes
- Probe v3 used registration r7. The Stockfish signal used the same input features as the move, from the mover's side. The counts kept at the five update sizes above were 1/0/0/0/0. Lessons still shared input cells. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-27-stage1-memory-probes-v1-v8-summary.md#L11)
- Probe v7 used registration r11 and spaced punishment lessons in the alpha3 compartment. The run at update size 0.5 kept 3/4 choices. The probe stopped after 4/20 runs and gave no overall result. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-27-stage1-memory-probes-v1-v8-summary.md#L15)

### 2026-10-30 stage1 full r14 d4 measurement mistake
- The restrained compartments (MBON12 and MBON01) shift every capture by about the same amount, while the long-term alpha stores carry the move-specific valence: sign(MBON14 - MBON07) is correct on 95/96 training probe actions, against 34/96 naive. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-30-stage1-full-r14-d4-measurement-mistake.md#L18)

</details>

## Preparing the next lesson set

Use these records to answer: “Was the next lesson set selected and checked before training?” They cover avoided-mate domain selection, checkpoint selection, source membership, split assignment and fail-closed preparation. They do not turn a prepared set into a successful learning result.

| Retrieval job | Comparator or gate | Result | Scope |
| --- | --- | --- | --- |
| Find the avoided-mate block | Earliest qualifying block among 8/16/24/32; controls inherit it | The earliest qualifying block is frozen and shared by controls | Domain-selection rule, not a learning outcome |
| Check checkpoint selection | Focused selector checks | 3/3 passed in 43441.698 ms; the same focused suite later passed 43/43 | Selector and preflight checks only |
| Check source and split preparation | Independent audit across disjoint train/validation/final families | Train 24/6/12, validation 16/4/8, final 64/8/32; all certificates replayed | Split integrity and proof replay, not model transfer |

<details>
<summary>Open the avoided-mate and checkpoint preparation receipts</summary>

### Choosing boards where a move avoids mate
- It freezes the earliest qualifying block8/16/24/32. Controls inherit that block. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/stage2-avoid-mate-domain.md#L107)

### October 29 · Preparing Stage 2
- Learner/evaluator gap map &#124; learner-evaluator-gap-map.md &#124; Citations spot-checked and correct (runtime factory:98, brain factory:13/70-71, retention observations:62-63, Stage 1 builder:68). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/puzzle-learning/stage2-prep-2026-10-29/README.md#L9)

### 2026-10-23 babysit stage2 checkpoint selection
- Focused selector checks passed 3/3 (43441.698 ms). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-stage2-checkpoint-selection.md#L48)

### 2026-10-23 stage2 avoid mate domain
- Rerunning the same focused suite passed 43/43, covering encoder, Stockfish value/choice binding, resumable blocks, matrix audit and fail-closed preflight. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-stage2-avoid-mate-domain.md#L35)

</details>

## Checking boards and certified consequences

A FEN is the saved description of a chess position. A certificate checks which outcome follows from a move.

These receipts answer: “Which boards and move outcomes could be certified before training?” A certified consequence is a legal, independently checked result at the pinned task resolution. An unavailable bound, incomplete branch or mismatched proof remains outside the teachable set.

| Retrieval job | Comparator or scope | Result | What it establishes |
| --- | --- | --- | --- |
| Check source-game construction | Legal supplied-FEN lines, deterministic sampling, source-game grouping and duplicate removal | The corpus records legality, deterministic 80/10/10 assignment and source/tool/output hashes | Provenance and split construction |
| Check root complexity | Train and validation piece-count buckets | Train 2/8/10 and validation 4/3/13 at four/five/six pieces | Root-shape coverage, not proof quality |
| Check synthetic proof tooling | Syntax and classifier/probe evaluations | 123 evaluations, 86.4 MiB peak RSS, 1.1 seconds; the broader run used 350 evaluations, 86.9 MiB, 2.9 seconds | Tooling ran under bounded workloads |
| Check consequence availability | Exact-score proof against node-limited search bounds | 42/124 were unavailable in an earlier probe | A search bound is not treated as a certificate |

<details>
<summary>Open source-game and proof receipts</summary>

### 2026-10-08 lichess puzzle candidate corpus
- It verifies each listed line is legal from the supplied FEN, samples deterministically with a bounded reservoir, groups by source game for stable 80/10/10 train/validation/final assignment, drops duplicate sampled puzzle IDs/positions, and records source/tool/output hashes. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-08-lichess-puzzle-candidate-corpus.md#L5)

### October 23 · Stockfish on saved board positions
- Train piece counts are 2/8/10 at four/five/six pieces. Validation counts are 4/3/13. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-fen-root-stockfish.md#L17)

### 2026-10-23 babysit synthetic microfamilies v2
- Syntax check passed. Probe used 123 evaluations, 86.4 MiB peak RSS, and 1.1 seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-synthetic-microfamilies-v2.md#L9)

### 2026-10-23 babysit synthetic microfamilies
- It used 350 classifier evaluations, 86.9 MiB peak RSS, and 2.9 seconds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-23-babysit-synthetic-microfamilies.md#L9)

</details>

## Input density and score calibration

The input with 20 active cells per token and 128 total (20/128) lay in the plateau of the development surrogate’s density sweep. The separate training probe found 141/144 correct score signs at the selected checkpoint versus 52/144 before learning. These results used different comparisons and neither establishes final transfer. [Density sweep context](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/reasoning-research-goal-2026-10-28.md#L37) · [Score calibration](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/reasoning-research-goal-2026-10-28.md#L42)
