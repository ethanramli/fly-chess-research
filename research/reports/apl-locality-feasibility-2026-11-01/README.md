# APL locality feasibility

## Result

The APL data path is compatible at the retained-pair level, but exact local geometry is not established. The corrected scan processed 34,156,320 logical rows in 59.96 seconds and found zero mismatches across 10,343 retained pairs, covering 98,592 APL-to-KC and 116,827 KC-to-APL contacts. A fixed canonical sample matched 126/126 records to the lite midpoint, but no presynaptic or postsynaptic endpoint; the finite sample therefore supports a midpoint proxy only. The attachment analysis found a 402,964.69 nm cable displacement in one sample, so the midpoint cannot be used as exact anatomical local inhibition. No learner experiment, memory repair, or biological locality claim was established.

## Versions

| Version | Date | What changed | Result |
| --- | --- | --- | --- |
| Static preflight v1 | 2026-11-01 | Checked both released APL identities and retained graph pairs. | The self-check passed, but the run stopped before output because Windows path spelling disagreed. |
| Static preflight v2 | 2026-11-01 | Normalized manifest paths and added a path self-check. | The retained inventory matched the cached source: 10,343 pairs, 98,592 APL-to-KC contacts and 116,827 KC-to-APL contacts. |
| Contact subset v1 | 2026-11-01 | Scanned the generation-pinned 316,819,225-byte export. | 1,826 records matched 215,419 expected contacts; all 10,343 pairs mismatched. The parser had excluded repeated blank roots, so this rejection was withdrawn. |
| Contact subset v2 | 2026-11-01 | Added repeated-root carry and equivalence checks. | The 180-second guard stopped the run; its partial output is not a count result. |
| Contact subset v3 | 2026-11-01 | Used single-thread Arrow streaming with first-10,000-row checks. | All 34,156,320 logical rows completed in 59.96 seconds with zero pair mismatches. |
| Canonical point comparison | 2026-11-01 | Compared the fixed first 65,536 canonical records. | 126/126 retained-pair records matched the lite midpoint. The endpoints were 64.62–191.25 nm apart, with a 126.30 nm median. The midpoint was 32.31–95.62 nm from the APL end in this sample. |
| Attachment analysis | 2026-11-01 | Projected all 215,419 proxies and compared midpoint and APL-side endpoint paths. | Medians were 289.55 nm right and 300.21 nm left; the fixed sample had five cases above 1000 nm and three above 5000 nm. |

The retained specifications are historical versions of these rows. The v1 contact rejection was withdrawn after the repeated-root correction. The v2 elapsed-guard stop was partial and is not a count result. The canonical probe was bounded to 32 MiB total, 8 MiB per request, 24 requests and 90 seconds; it read 1,770,575 bytes across 12 ranges in 36.22 seconds. The fixed sample contained 65,536 records, including 196 APL-involving records, and 126 matched retained-pair records across 125 pairs. The source export was 316,819,225 bytes; its generation was 1733428450553759. The complete canonical Feather object is 9,492,998,242 bytes and was not downloaded.

## What was tested

The static check used the laptop's existing NumPy 2.5.2 installation.

The work used the two released APL skeletons, sparse retained KC/APL pairs, and public source receipts. The contact export was pinned by generation `1733428450553759`, MD5 `9ca493e2314cc03aaf8b03e80f1643e8`, and SHA-256 `dfcb423d9f685d56c81160e50ca158c9ab589871cb01922af2a5b8c4442216b1`. Processing stayed within the declared 180-second or 600-second bounds, 2048 MiB RSS, 256 MiB free memory, and CPU duty .5 where those bounds applied. The canonical probe read 1,770,575 bytes across 12 ranges in 36.22 seconds with observed RSS below 44 MiB; it did not download the 9,492,998,242-byte Feather object.

The attachment result used all 215,419 retained contact proxies. Its run took 590.06 seconds and 294.27 CPU seconds, with sampled RSS 124.9 MiB and sampled free memory 6030.9 MiB. The fixed 126-record sample had a 23.13 nm median and a 402,964.69 nm maximum cable displacement. Synapse `71867708` had 402.96 micrometres of cable displacement despite 63.69 nm Euclidean midpoint-to-endpoint separation; synapse `126363606` had 95.68 micrometres.

The independent audit used no network, graph propagation, learner update, outside AI call or parallel worker. It completed in 106.245 s with 160.082 MiB peak observed RSS and 6404.176 MiB minimum observed free memory. Its limits remained 180 s, 2048 MiB RSS and 256 MiB free memory. It independently checked the 10,343 retained pairs, 215,419 selected rows and the 126-record sample, but it did not establish full raw-row-to-subset correspondence. A corrected full-source attempt stopped at 180.654109 seconds with 184.371094 MiB RSS and 6151.183594 MiB free memory before completion; that failure is preserved in the raw audit JSON and script.

The attachment analysis also recorded residual medians of 289.55 nm right and 300.21 nm left, with maxima 2673.64 nm and 2349.03 nm. Synapse `71867708` had nearest-segment residuals of 464.37 nm and 443.71 nm; synapse `126363606` had a 65.39 nm Euclidean offset and 95.68 micrometres of cable displacement. The arithmetic audit checked all 252 canonical midpoint/endpoint projections and reconstructed all 126 tree paths; it did not independently recompute all 215,419 projections.

The computational bypass specification defines a two-pass tree kernel, `z(v) = sum_u input(u) * exp(-tree_distance(u,v) / L)`, as an explicitly approximate engineering condition. It requires geometric alternatives, matched absent/shuffled/disabled-plasticity controls, and a declared contact-to-current contract before any learner use. It was not connected to a learner here.

The researcher clarified the engineering scope on 2026-11-01:

> i dont care about cheating memory, as long as it can be a useful technique to find evidence for reasoning (though we have to cleraly state it in our lietarture ofc)

This permits an engineered episodic store as a separately labelled reasoning investigation. It does not establish reasoning, authorize pretrained chess substitution, or make APL geometry a completed biological result. A lookup-only controller with the same memory and compute budget remains a required comparator when retrieval can rank actions.

## What went wrong

- The first static check used Windows backslashes for a path stored with forward slashes; v2 normalized the path and added a self-check.
- The first contact scan treated blank repeated roots as missing identities; v3 carried roots across batches and withdrew the earlier incompatibility claim.
- A no-auth CAVE metadata probe used one incorrect view path and then a documented path; both returned 404 and establish neither authentication failure nor data absence.
- A PowerShell binary peek used an unavailable option; the existing Python footer check already supplied the needed evidence.
- A tuple-key diagnostic could not be JSON serialized; the corrected display used records without changing input data.
- The independent audit first assumed NumPy and PyArrow shared an environment; it was corrected to use bounded standard-library parsing without changing source artifacts.
- The independent audit then rejected an all-empty marker batch despite a carried root; the correction distinguishes empty marker batches from unresolved leading nulls.
- A concurrent action handle blocked one launch; process inspection confirmed no active action before the explicit rerun.
- One inline Python command failed Windows quoting before execution; the corrected form completed.
- An upstream public retrieval script contains a credential literal. It was not executed; the retained copy is redacted.

## Files

- Plans and specifications: [the primary data review](primary-data-access.md) and the byte-pinned [contact attachment specification](contact-attachment-spec.md). Superseded specifications and agent reviews are folded into this report; their intact pre-cleanup copies remain at the [baseline tag](https://github.com/ethanramli/fly-chess-research/tree/before-cleanup-2026-11-24/research/reports/apl-locality-feasibility-2026-11-01).
- Code: [tree-kernel-prototype.mjs](tree-kernel-prototype.mjs).
- Raw results: `runs/` paths on this laptop, including `runs/memory-retention-2026-11-01/apl-contact-subset-v3/result.json`, `runs/memory-retention-2026-11-01/apl-point-semantics-v1/result.json`, and `runs/memory-retention-2026-11-01/apl-contact-attachment-v1/result.json`.
- Source receipts: [source-evidence](source-evidence/), including the retained [Amin README](source-evidence/amin-readme.md) and access hashes.
