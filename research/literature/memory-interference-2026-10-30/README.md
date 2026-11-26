# What the sources say about memory interference

A new lesson can disturb an old one when both change the same connections. The October 30 review proposed teaching the same pair of lessons with two update rules. One changes the usual set of connections. The other changes only the connections the lesson uses. A separate comparison would let part of a memory change slowly while keeping the answer changeable. Both comparisons still need a test with visual input.

Check whether the model learns the new answer, remembers the old one and can change one answer when the outcome changes. These checks distinguish benefits of shared patterns from unwanted changes to earlier lessons. A slow rule also needs a specified writing trigger, biological location and way to reverse a stored answer.

## What each source can support

| Source | Finding and limit for the model | What was read |
| --- | --- | --- |
| [Lin et al., 2014](https://doi.org/10.1038/nn.3660) | Inhibitory feedback through a neuron called APL helps flies distinguish similar odors. The strength of the perturbation matters. | Results, discussion and selected methods. |
| [Hige et al., 2015](https://doi.org/10.1016/j.neuron.2015.11.003) | Overlapping odor responses can support generalization as well as interfere with a lesson. Removing overlap entirely is a different goal. | Abstract and metadata. |
| [Aso and Rubin, 2016](https://elifesciences.org/articles/16135) | Dopamine pathways in different compartments differ in how they form, hold and update memories. This does not set the model’s recovery rates. | Abstract, introduction and initial assay. |
| [Handler et al., 2019](https://doi.org/10.1016/j.cell.2019.05.040) | Timing and receptor pathways can push learned associations in opposite directions. The effect was studied in specific compartments. | Indexed abstract, introduction and selected timing results. |
| [Amin et al., 2020](https://elifesciences.org/articles/56954) | APL inhibition can act locally within a neuron. One model value for the whole neuron cannot express that location. | Introduction and excerpts of results and discussion. |
| [Manoim et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9613607/) | Local mAChR-B signaling limits learning about an unreinforced odor. Exact receptor locations, timing and visual coverage are open. | Abstract, summary and introduction. |
| [Huang et al., 2024](https://doi.org/10.1038/s41586-024-07819-w) | Dopamine feedback connects shorter and longer memory in a tested preparation. The fitted model’s cell types and rates do not set this model’s rates. | Main results, model and discussion. The full article text was saved. |
| [Ganguly et al., 2024](https://doi.org/10.1038/s41467-024-49616-z) | Visually driven learning cells receive a distinct set of inputs. The odor studies cannot settle how the visual route works. | Abstract, introduction and selected results and discussion. |
| [Chen et al., 2026](https://doi.org/10.1016/j.cub.2026.02.028) | Sleep loss affected similar-odor discrimination. A change to the APL SK channel helped restore it. A timer in software would test a different mechanism. | Abstract, introduction and initial results. |
| [Yang et al., 2026](https://doi.org/10.1038/s41593-026-02381-2) | A reminder can bring back a memory, and can also alter its expression. A weak choice by itself cannot show whether the memory is gone. | Abstract and beginning of the main results. |
| [Benna and Fusi, 2016](https://doi.org/10.1038/nn.4401) | Fast and slow parts of a theoretical memory can limit overwriting. Its stimulus assumptions and readout differ from this project. | Final abstract plus [preprint model](https://arxiv.org/html/1507.07580). |
| [Zenke et al., 2017](https://proceedings.mlr.press/v70/zenke17a.html) and [Kirkpatrick et al., 2017](https://arxiv.org/abs/1612.00796) | Software can protect parameters important to earlier tasks. The task labels and optimizer rules are separate from a local change in a fly neuron. | Zenke’s abstract and methods equations, Kirkpatrick’s indexed abstract and summary. |

## Files

- [Experiment plan](../../../documentation/design/neural-learning/memory-interference.md) owns the candidate rules, controls and measures.
- [Search record](search-log.md) gives the exact queries and access limits. The researcher approved targeted coverage and declined a formal review. [Saved requests](source-evidence/web-access.json)
- [Source register](../source-solution-register.md) links the source identities and adaptations.
- [Later model diagnosis](../../reports/memory-interference-diagnosis-2026-11-01/README.md) records the experiments that followed.

## October review ratings

The reviewer rated feasibility 4/5 because the existing code and saved evidence supported a bounded comparison. The reviewer rated novelty 2/5 and left it open. These figures were judgments about the proposal. [Original review record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/memory-interference-2026-10-30/README.md#L21)
