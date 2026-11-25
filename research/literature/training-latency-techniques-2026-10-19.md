# Training latency: techniques mapped to the actual pipeline

Reuse a calculation only while its inputs stay identical. A faster training path must still write the same records and file hashes as the original. These options were reviewed on 2026-10-19. They are software proposals.

## What can be reused

The safe opportunity is to copy invariant data once, batch independent rows, and reuse computations whose inputs have not changed. Any cache must include the full input identity, code version and seed. A faster implementation must produce the same records and hashes as the uncached path before it is used for evidence.

## What cannot be assumed

Incremental computation is valid only when the changed state is isolated and the dependency boundary is explicit. Recovery, recurrent state, shuffled schedules and adaptive lesson selection can invalidate a partial result. A speedup that skips those dependencies changes the experiment rather than optimizing it.

## Practical order

1. Profile the current pipeline and identify the largest measured cost.
2. Add one deterministic, independently checkable reuse boundary.
3. Compare uncached and cached outputs byte-for-byte or by the project’s existing receipts.
4. Keep the optimization out of evidence-bearing runs until the comparison passes.

The source follow-up considered exact incremental computation and independent-row SIMD. Those techniques remain implementation candidates, not biological findings. Keep source details and pinned downloads with their package; keep the decision and any measured result in the owning code or report page.

## Additional source coverage

Kreutzer et al.'s sparse layout study was read through its abstract and metadata. Its results motivate testing hardware-specific layouts. No layout was adopted from it. Acar, Blume and Donham explain dependency-aware reuse. The review read the abstract and metadata and used it to frame a correctness check for cached results. [Kreutzer et al.](https://arxiv.org/abs/1307.6209) · [Acar, Blume and Donham](https://arxiv.org/abs/1106.0478)
