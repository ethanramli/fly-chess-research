# Source investigation log

Use this record to repeat the 2026-10-30 source search or check what the reviewer could read. The researcher confirmed the scope and declined a formal review. The [source findings and proposed comparison](README.md) are separate. This focused search can identify sources for the next design decision. The search did not measure or screen the complete literature.

## Exact search queries

The team used web search after `firecrawl --status` failed because the CLI was absent and the paper-index tools were unavailable. The scientific claims draw on original experimental and computational papers and authors’ preprints.

1. `Drosophila mushroom body memory interference Kenyon cell overlap active sparse memory APL primary study`
2. `Drosophila long-term memory synaptic tagging memory allocation compartment-specific retention interference primary experimental study`
3. `Huang 2024 fly mushroom body bidirectional synaptic plasticity dopamine memory model Nature neuroscience official`
4. `catastrophic forgetting continual learning synaptic intelligence elastic weight consolidation original paper`
5. `"Sleep facilitates pattern separation through SK channel-mediated sparse coding" PubMed`
6. `"Dopamine-mediated interactions between short- and long-term memory dynamics" PMC`
7. `Aso Rubin memory capacity α1 α3 compartment forgetting inhibition Drosophila eLife 2016`
8. `Felsenberg parallel opposing traces extinction Drosophila memory 2018 memory traces dopamine PMC`
9. `Benna Fusi 2016 computational principles synaptic memory consolidation multiple interacting variables Nature neuroscience`
10. `Drosophila Kenyon cell synaptic protection inappropriate learning dopamine Manoim 2022`
11. `Drosophila memory interferes synaptic depression overlapping odor memories interference Hige 2015`
12. `Drosophila sleep reactivation memory consolidation mushroom body replay 2025 2026 primary`
13. `"Computational principles of synaptic memory consolidation" PMC`
14. `"Sleep facilitates pattern separation" "2026" "limitations"`
15. `"Manoim" "2022" "plasticity" "mushroom"`
16. `"Sparse, Decorrelated Odor Coding" "10.1038"`
17. `"Localized inhibition in the Drosophila mushroom body" doi`
18. `"Sleep facilitates pattern separation" "Chen" "2026"`
19. `"Lateral axonal modulation is required" Manoim 2022 PubMed`
20. `"Dopaminergic neurons write and update memories" "alpha1" resistant`
21. `Handler 2019 "Distinct dopamine receptor pathways" timing synaptic plasticity`
22. `Ganguly 2024 "visual" "5698" Kenyon`

Searches deliberately included theory, interfering/generalizing representations, inhibitory regulation, reversible storage, and possible counterexamples. Results included unrelated, secondary and application papers; those were not used to support biological claims. No numerical screening flow or complete candidate-population claim is made.

## Read coverage and access artifacts

The main loaded sources and actual read limits are recorded in [the source register](../source-solution-register.md), [source coverage](README.md), and the [study plan](../../../documentation/design/neural-learning/memory-interference.md). Web-source retrieval included PMC/publisher text, PubMed metadata, original PMLR PDF methods and the authors' arXiv preprint construction. Read coverage means text/excerpts inspected; it does not mean every figure, supplement or result was reviewed.

- [Raw parent access captures](source-evidence/web-access.json): selected opens/finds/searches, including failure responses.
- [Focused capture and download record](source-evidence/access-and-downloads.json): additional methods access, downloads and limitations.
- [Huang full-text XML](source-evidence/PMC11525173.xml): official Europe PMC JATS. Source hash is in the download record. XML availability does not imply complete visual/supplement coverage.

Direct Nature/publisher fetches sometimes redirected or returned 403. PMC pages intermittently returned access challenges even after a successful initial text access. The university-hosted Benna/Fusi journal PDF timed out; the preprint body was available and the final paper's metadata/abstract were independently checked. These failures are access limitations, never evidence against the mechanism or proof that a paper omits an experiment.

The recommendation distinguishes primary fly findings, reduced/fitted model assumptions, and new FlyChess engineering hypotheses. No outside AI provider received a manuscript. A native research helper remained `pending_init`, was interrupted/cancelled and supplied no findings. All source notes were completed directly by the parent; no independent biological replication or independent peer review is claimed.
