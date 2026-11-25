# eLife scope and readiness

## Result

The review recommended asking whether the fly's wiring helps the model choose better moves on boards it has never seen. It proposed comparing the same experience store with and without signals from the fly model, while keeping access to stored experiences equal. A team would need to agree on the measure and the cutoff before running the comparison. The review produced a proposal and ran no experiment.

## What was tested

The review compared the five volumes' evidence needs with the reports and a limited set of sources. The existing [memory pilot](../long-term-memory/README.md) used arbitrary assigned answers. It did not show an advantage from the fly signals or test transfer to chess. The complete 48-pair eye test had not run, and the input route was still open.

The review compared four possible studies. It put transfer first because it directly asks whether the wiring adds something to a model that already has an experience store. The six-connection interference result could support a separate study of why the model forgets. A benchmark paper would need evidence that researchers can make better comparisons with the tools. A chess strength study would need a calibrated rating. The project's 2000 Elo target is a later goal.

The review read the journal's scope and editorial process on 2026-11-02. Those pages included computational models that can explain a biological finding. Selection comes before review. This project would still need a result that identifies the contribution of the fly wiring, or a narrower model finding with credible evidence. [Journal scope](https://elifesciences.org/about/aims-scope) · [Review process](https://elifesciences.org/about/submit-your-research)

The reviewer inspected exact lookup and choice code. A store miss cannot change the model's score through exact recall. A lookup comparison that uses the same graph-derived features tests the role of the live score. To test the value of the wiring itself, give the same retrieval rule to raw, random and rewired feature comparisons. These distinctions came from software inspection. The older tests and sealed data were outside the review. [Source coverage and review questions](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/elife-prospective-scope-2026-11-02/sources-and-critical-review.md)

## What went wrong

The first combined reads exceeded the output limit. The reviewer reread the relevant plan, code, evidence and authorization sections in smaller pieces. One reviewer wrote the proposal and checked its objections. The source log gives the sections read, access gaps and open questions.

## Files

- Plan: [eLife prospective protocol](../../../documentation/design/research-goals/elife-prospective-protocol-2026-11-02.md)
- [Saved source extracts](source-evidence/) and [document check](verification.json)
- Source findings: [scope proposal at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/elife-prospective-scope-2026-11-02/README.md) and [readiness audit at the baseline tag](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/reports/research-scope-elife-readiness-2026-11-02.md).
