# Earlier runtime measurements

Caching repeated work cut one 32-candidate fixture from 46.93 s to 22.90 s. Saving state faster helped some workloads, but the longer comparison missed its 45% target. These timings apply to the named jobs. Wall time includes waiting. CPU time counts active work. RSS is process memory in RAM. [Main report](README.md)

| Workload | Before and after | What the comparison shows |
| --- | --- | --- |
| [Same 24 lessons](#timing-the-same-24-lessons) | 913.8016641 s to 282.1271928 s before setup and warmup | The elapsed reduction applies to those lessons. |
| [One search fixture](#reusing-evaluations-in-search) | 129 to 65 graph presentations, 46.93 s to 22.90 s elapsed | Saving repeated evaluations reduced graph work. |
| [One lesson cycle](#timing-one-complete-lesson) | 60,253.05 ms to 45,661.48 ms elapsed | The same fixture finished in less time. |
| [Saving state during training](#saving-state-during-training) | Median save time in 240 roundtrips fell from 257.730 ms to 28.764 ms. The longer 1,050-presentation run measured a 42.2% pooled reduction. | Saving alone became much faster. The longer run missed the reduction target and had a known late search disturbance. |
| [Watching live jobs](#progress-and-memory-watches) | Checkpoint counts, elapsed watches and samples of available memory | These record progress during jobs. Use the complete comparisons above to judge speed. |

## Timing the same 24 lessons

These are full elapsed-time totals for the same 24 lessons. The first pair excludes setup and warmup; the second pair includes them. The percentages are reductions in elapsed seconds, not CPU-time reductions.

- For the same 24 lessons, the baseline took 913.8016641 s and the candidate took 282.1271928 s, a 69.12599% reduction. With setup and warmup the same benchmark took 987.2199233 s and 327.6996793 s, a 66.80581% reduction. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/current-status-history-through-2026-10-30.md#L1036)

## Reusing evaluations in search

One matched full-graph benchmark on one 32-candidate fixture. Presentations are counts; wall and CPU values are seconds. Both rows test the same fixture, so this establishes local reuse-time behavior, not playing strength.

- Matched full-graph benchmark on one 32-candidate fixture: the uncached run used 129 presentations, 46.93 s wall time, and 24.23 s CPU time. The cached run used 65 presentations, 22.90 s wall time, and 11.89 s CPU time. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-assessment-cache.md#L7)
- It saves 32 presentations and 10.10 s across the assessment and search sequence, while preserving the same policy, traces, and verified-failure choice. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-assessment-cache.md#L11)

## Timing one complete lesson

One complete lesson cycle on a matched fixture. Wall and CPU values are milliseconds; the percentages compare the two cycle totals. This is one fixture, not a full curriculum.

- The baseline cycle was 60,253.05 ms wall and 30,296 ms CPU. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-learning-iteration-latency.md#L5)
- The cycle measured 45,661.48 ms wall and 23,640 ms CPU, a 24.2% wall and 22.0% CPU reduction on this one fixture. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-07-learning-iteration-latency.md#L7)

## Timing the adopted WebAssembly code

- Independent review clarification: the 19.13-40.18% range applies only to the adopted WebAssembly path. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-10-checkpoint-sync-repair.md#L22)

## Checking memory before the reversal audit

- Initial sandboxed process inspection was denied. The same Python status action succeeded with elevation. `plan audit` then found no competing graph work, all four pins matching and about 8.9 GiB free memory. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-g0-audit-memory-guard.md#L5)
- Second, shuffle histories are not a stable nuisance baseline: retained shuffle results were 7/4/4 and reset 5/5/3 across the three pre-frozen seeds. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-g0-audit-memory-guard.md#L77)

## Saving state during training

Separate the cost of writing and reading state from the total time for a lesson. A faster save can still leave the full workload over its time limit.

<details>
<summary>Open the save and read comparisons, longer runs and diagnostic measurements</summary>

- Candidate peak RSS 119.19 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L26)
- Binary output with Brotli cut the time to publish the saved state by 74.38% in this component. Reading it back took 76.98 ms. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L30)
- Current JSON/default gzip publication 267.695 ms, binary/gzip 86.595 ms, binary/Brotli quality0 with checksum 68.586 ms. Peak 119.21 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L30)
- Native comparison completed 240 exact roundtrips: matched median publication 257.730 ms baseline versus 28.764 ms native typed-state/V8/zstd1, with decode 57.613 ms versus 35.176 ms and file size 1,197,926 versus 510,930 bytes. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L34)
- Peak 111.27 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L34)
- This is 88.84% less publication time, still only a component. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L34)
- The exact same check outside the sandbox passed 243/243 in 34.19 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L38)
- Scope correction: complete selected lessons omit 1,369 of 15,481 original full-audit presentations (8.84% by count), plus cold setup and recovery turnaround. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L85)
- Free disk 88.61 GiB was observed (point-in-time only). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L101)
- Read-only hash-encoding investigation: six pinned 134,209-neuron states contain 118,106 to 120,902 distinct numerical values (only 9.92% to 12.00% duplicates). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L107)
- Official release index offers portable Node 26.12.0/V8 14.6. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L109)
- Portable official Node 26.12.0 (binary SHA-256 1a14457b043fe82fd2fc027959595e91d138a8185c7ca6c02c15c16632b51aa4) is cached with license and checksum manifest. Startup RSS 26.55 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L113)
- Median paired reduction 49.687956%, with individual input reductions 20.56–62.91%. Peak 94.98 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L115)
- Authoritative audit at 04:45:37UTC: live 6,500/14,161, CPU 2117.4 s, WS 162.2 MiB, 1102.6 MiB free. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L121)
- Post-reboot v3 started once as PID 9856, logs20261019T065140-44216bac. Exact first measured informative pair 20.842 s versus 13.962 s, an interim ~33% elapsed reduction. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L138)
- Publication ~10.778 s versus 1.689 s confirms the component gain is diluted by neural work, pacing and other lesson costs. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L138)
- Registered gates are false for both per-condition and pooled>45%. Arm medians are informative 36.78%, absent 43.46%, disabled 39.36%, shuffled 40.66%/29.86%/42.13%. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L162)
- Profile 9856 completed 1,050 paced presentations and published pipeline-v3/report.json: raw pooled elapsed reduction 0.4221557129027972, peak 206.566 MiB, total invocation 799.999 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L162)
- Preserve these results, including the known late-round search disturbance. 42.2% is not a clean final win or evidence of the requested margin. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L162)
- Raw measured 24-lesson totals: JSON 476.4145377 s versus native 275.2934189 s. forward-only 76.1618414 s versus 73.9083844 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L169)
- Publication 227.0732850 s versus 31.4061524 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L169)
- One-stage reference storage is bounded to ~9.73 MiB. Guards remain 768/256 MiB and duty 0.5. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L201)
- Actual second baseline 245.7 s -> 668.1 s variation remains in timing-context.json, per-round totals and raw reports. do not attribute it solely to RAM or advertise the larger percentage as a stable device constant. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L205)
- Round 0 measured 245.6707197 s -> 118.9991483 s (51.56%). Round 1 measured 668.1309444 s -> 163.1280445 s (75.58%). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L210)
- Competitor 83.3% is an unverified reported comparator, not a matched local result. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L212)
- Software fixture peak 118.10 MiB. These reuse percentages do not describe the actual graph. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L214)
- Episode snapshots 10.728 s, outer session snapshots 5.621 s, publication 31.398 s (encoding 26.439 s), sleep 121.580 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L221)
- Candidate 24-lesson forward time 93.499 s contains 63.051 s CSR accumulation (including previous-state copies) and 3.215 s prepare copies. The remaining forward work includes activation/drive/readout. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L221)
- Candidate sessionStep 112.549 s contains forward/local work and cannot be added to it. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L221)
- Peak 149.527 MiB, 335.463 s analysis elapsed. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L228)
- Cross-frame 3 median changed 0.8521, late frame 18 median 0.15784: distribution is strongly time-dependent. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L228)
- Authoritative status confirms PID 13380 missing with report published and empty stderr. report.json SHA-256 0dc16af215573e6a0ed78ee3f005281833c539f7b00213895a7dde4eabb44e8a. 1,368 exact hash-bound states, 134,209 neurons, 24 stages, 72 lessons. 1,296 adjacent pairs: median changed fraction 0.5958803061, changed Float32-byte fraction 0.1655337943. 912 cross-lesson same-frame pairs: median changed fraction 0.1903188311, changed byte fraction 0.0511292089, 16 wholly identical frames. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L228)
- Six-neuron v2 report published with empty stderr and authoritative missing PID 13460:72 exact lessons, 1,512 paced presentations, 3,024 publications, 912 trajectory comparisons/1,824 numerical steps, peak 92.1875 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L246)
- Interim all-phase observer output (not final gates) showed roughly 54% row arguments unchanged but only 33% edge work in clean rows for the first four completed acquisition arms. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L251)
- Per-phase edge work 26.05% acquisition, 30.47% interference, 28.03% reversal. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L263)
- Mean reusable row fraction 0.4963895208. Mean reusable incoming-edge work fraction 0.2814482327. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L263)
- Final output equality (~81% median) was a weak predictor of causal work (~28% mean edges), which is why the dependency check was necessary. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L263)
- Frame 0 edge reuse 76.70%, frames 3–5 roughly 0.15–0.58%, frame 18 36.78%. do not infer a uniform benefit or skip those dense frames without checking dependencies. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L263)
- Peak 449.039 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L263)
- This replaces the preliminary first-four-arm estimate of roughly 33% with the completed 28.14% screen. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L263)
- Forward actually regressed 66.775 s -> 70.214 s despite CSR accumulation 47.026 s -> 25.781 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L295)
- First completed but unaudited pair: nativeOriginal 189.6722143 s measured / 221.398388 s cold versus nativeReuse 184.8982142 s / 217.1376965 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L295)
- Candidate reuseValidation 7.135 s, reuseMask 21.696 s, referenceCopy 0.855 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L295)
- Peak 255.86 -> 468.14 MiB. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L295)
- Checkpoint publication 25.846 s -> 19.255 s differed too, so the tiny total improvement cannot be credited to faster graph forward. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L295)
- Rough 2.5%/1.9% gains do not pass registered>5% gates. Final ABBA/audit pending, no candidate rejection/success declared. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L295)
- Round 0 +2.52%, round 1 -11.56%. no v1 speedup or adoption. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L302)
- Raw unaudited measured totals: original 328.0802835 s versus reuse 339.3067138 s, a 3.42% regression. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L302)
- Arm medians informative-8.47%, absent-17.97%, disabled+16.83%, shuffled+37.39%/-18.64%/-50.36%. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L311)
- Original 328.0802835 s measured / 375.2660413 s cold versus JS-classified reuse 339.3067138 s / 385.9904868 s: 3.42185% and 2.85782% regressions, respectively. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L311)
- Original/candidate round 0=206.2686374/196.0666647 s (~4.95% gain), round 1=214.4922477/283.5040679 s (~32.17% regression). [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L344)
- Original measured 420.7608851 s/cold 464.7661546 s versus compiled reuse 479.5707326 s/cold 527.2702356 s:13.977% slower measured and 13.449% slower cold. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L344)
- Every condition median regressed (3.94% to 29.90%). no samples dropped. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L344)
- The earlier 69.13% selected-lesson runtime/codec comparison remains historical, not a current whole-run claim. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L344)
- Peak original 250.82/258.15 MiB versus candidate 486.03/491.17 MiB. Original guards passed. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L346)
- V2 round0 forward 70.9374864 -> 71.1646102 s despite CSR accumulation 51.1386739 -> 24.9901145 s. Compiled validation 4.458857 s + mask 25.6061493 s + reference copy 0.6957701 s consume the work saved. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L346)
- Round1 forward 72.7923153 -> 108.6541537 s, mask 40.1420752 s. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L346)
- The staged derived prototype passed 9 targeted software/recovery groups (logs20261019T131733-377feae2), runner syntax (131751-a20619fe) and npm 255/255 (131752-cac4d27f) before withdrawal. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L355)
- Trial 1 remains 58.0687043% pooled /56.7548406% cold. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L391)
- Trial2 audit passed integrity and original timing gates: 429.129955 s -> 172.0956286 s, 59.8966172% pooled / 58.4672945% cold reduction. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L391)
- Trial 1: 447.5503006 s -> 187.6636401 s, 58.0687043%. Trial 2: 429.129955 s -> 172.0956286 s, 59.8966172%. Trial 3: 456.1587513 s -> 184.726894 s, 59.5038145%. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L396)
- Mean 59.1563787%, median 59.5038145%, range 58.0687043–59.8966172%, sample SD 0.9622111 percentage points. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L396)
- The predeclared historical 69.1259927% plus/minus 5-point band fails. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L396)
- Cold process reductions 56.75–58.47%. neural-forward-only reductions 9.96–16.93%. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-training-latency.md#L398)

</details>

## WebAssembly measurements

These rows compare runtime fixtures or report runtime metadata. They do not measure learning or playing strength.

- The first accumulate-by-row candidate used 112.67 MiB at peak. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L287)
- Warmed fixture medians fell 11.25–23.18%. Peak resident memory was 135.39 MiB for the candidate and 142.246 MiB for the loader-free HTTP application. The candidate and production regression passed 221/221 checks. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L291)
- The runtime comparison started from Node 22.23.2 and V8 12.4.254.21. The official portable Node 26.12.0 listed V8 14.6.202.34. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/source-solution-register.md#L369)

## Progress and memory watches

These observations helped the team tell whether an old process was still advancing. They are progress and resource watches, not matched runtime comparisons or learner outcomes. Receipt counts and checkpoint pairs are progress units; GiB and MiB values are point-in-time memory samples; CPU seconds are watch samples. The source links give each exact timestamp and process identity. Use terminal run and audit records for completion.


| Date and job | Context-only watch values | What this row establishes |
| --- | --- | --- |
| October 19, independent audit | Receipt counts of 1,000/14,161, 1,500/14,161, 2,000/14,161, 2,500/14,161, 3,000/14,161, 3,500/14,161, 5,000/14,161 and 5,500/14,161. One log writes 1500/14161. Free-memory samples included 7.7, 7.9, 8.0 and 5.8 GiB. | Progress and memory watch only; it does not compare runtime. [Audit watch](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-19-g0-audit-memory-guard.md#L29) |
| October 21–22, curriculum progress | The run advanced through checkpoints 014868/014871, 021006/10501 and 025902/12949. The first pair identifies two checkpoint directories. The other pairs give a checkpoint and its receipt count. | Checkpoint progress only; it does not compare workloads. [Handoff receipts](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L537) · [October 22 log](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-22-babysit-integration.md) |
| October 21–22, curriculum memory | Process working-set samples included 149.3, 161.4, 168.3, 170.4, 173.7, 175.5, 176.8, 177.8, 178.2, 178.6, 180.3, 182.7, 183.8, 186.1, 188.1, 190.2, 191.4 and 194.4 MiB. Free-memory samples included 4523.9, 4576.6, 4631.1, 4657.1, 4692.9, 4808.6, 4898.1, 4969.4, 5636.9, 5638.3, 6223.4, 6226.7, 6481.8, 6566.1, 7696.1 and 8711.5 MiB. | Point-in-time memory context only; it does not establish a memory limit or speed result. [Handoff watches](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L498) · [Run journal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md) |
| October 21, source curator | Working-set samples included 71.4, 80.3, 81.4, 82.6, 93.4, 98.3 and 101.8 MiB. One running sample gave 632.45 CPU seconds with no published manifest. | An incomplete watch sample; it does not establish completed runtime or output. [Handoff watches](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/handoffs/curriculum-reasoning-state-history-2026-10-23-before-state-cue-v2.md#L523) · [Run journal](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-21-curriculum-execution.md#L89) |

## Two lasting lessons from older timings

- A resumed Adam invocation used 104.05 CPU seconds across 223.44 seconds of wall time. It averaged approximately 47% of one core and reached 172.05 MiB resident memory. Count only the observed resumed segment. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/archive/2026-10-06-root-readme-before-cleanup.md#L156)
- A laptop sleep lasting 5,313.85 s stopped process CPU time at 3,519.7 s. The wall clock could count the 88.6 min sleep as part of a single forward pass. Record CPU and elapsed time separately when evaluating an interrupted run. [Source](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/journal/experiments/2026-10-30-audit-stall-after-laptop-sleep.md#L9)
