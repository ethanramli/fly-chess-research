# How many of the fly’s learning cells respond to an odor?

The available evidence does not set a cue-size limit for FlyChess. In Honegger and colleagues’ abstract, about 5% is the share of Kenyon cells imaged, not the share that responded. A Kenyon cell receives sensory signals in the fly’s learning circuit. Before using an experimental percentage to set the model’s input, check which cells were counted and what counted as a response.

## What the reviewed sources support

| Source | What the reviewer could establish | Why it matters here |
| --- | --- | --- |
| [Honegger, Campbell and Turner, 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3180869), J Neurosci 31(33):11772–11785, DOI 10.1523/jneurosci.1099-11.2011 | The verified abstract says the team imaged more than 100 mushroom-body neurons, about 5% of the population. Full-text rechecks failed. | This percentage describes the sample size. The earlier response figures below are unverified. |
| [Litwin-Kumar et al., 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5379477), Neuron 93(5), DOI 10.1016/j.neuron.2017.01.030 | The partly opened paper used a coding level of 0.1 and about 7 projection neurons feeding each Kenyon cell. | The coding level is a model setting motivated by other studies. |
| [Lin et al., 2014](https://pubmed.ncbi.nlm.nih.gov/24561998/), Nat Neurosci 17(4):559–568, DOI 10.1038/nn.3660 | The abstract links the APL feedback loop to sparse activity and discrimination of similar odors. APL is a neuron that reduces Kenyon-cell activity. | The abstract does not give a response fraction or validate a visual-model setting. |
| [Turner, Bazhenov and Laurent, 2008](https://www.bazhlab.ucsd.edu/wp-content/uploads/2014/04/JNeurophys2008.pdf), J Neurophysiol 99(2):734–746, DOI 10.1152/jn.01283.2007 | The abstract describes selective odor responses. The PDF and PMC2807219 were not readable in the check. The earlier estimate of about 10 projection cells per Kenyon cell was unverified here. | Supports sparse odor responses in general. |
| MacKenzie et al., 2025 bioRxiv preprint, DOI 10.1101/2025.10.29.684686 | The abstract reports stronger learned associations for odors activating more than 20% of Kenyon cells and poor learning below 10%. One input pathway was an exception. | The reviewer did not confirm the denominator or read the full preprint. These odor results cannot set a visual input target. |
| Ganguly et al., 2024, Nat Commun 15:5698, DOI 10.1038/s41467-024-49616-z | The abstract puts predominantly visual input at 8% of Kenyon cells. | Inspect this subset separately when checking which cells receive visual input. This number does not measure how many fire on a given board. |

## What the source check left open

The earlier Honegger summary listed a mean near 5% for a single odor (8 flies, 933 cells), mean below 0.1 per odor, individual flies up to 0.17 (17%), and about 6% in electrical recordings. It also listed about 9% for mixture components and 11% for the blend instead of a 15% sum. These figures and the old 5–10% rule of thumb remain unverified. The recheck met a browser challenge at PMC, a 403 at the journal and a 500 at Europe PMC. The available abstract does not verify these response counts.

Campbell et al. (PMID 23785169, PMC3685844) figures of more than 100 recorded cells and about 25 for discrimination came from press coverage. The Caron et al. tracing figures (200 cells, DOI 10.1038/nature12063) are also unverified here. The review did not establish cell-class response differences, newer response fractions from Prisco, Amin or Zavitz, or quantification from the [APL study in eLife](https://elifesciences.org/articles/74172). The old approximate count of 5,000 FlyWire Kenyon cells came from the task brief.

## What that means for the input

The model’s 128/5,177 = 2.5% and 192/5,177 = 3.7% count cells selected to receive input. The experiments count cells that respond to a stimulus. A larger visual cue remains a proposed comparison. Check the measured population, definition of a response and denominator before using a percentage to set a protocol. This is the evidence status for Volume 2, Chapter 6, Constraints, after the 2026-10-29 source check and 2026-11-18 clarification. [Earlier notes and access record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/research/literature/kc-sparse-coding-2026-10-29/README.md)
