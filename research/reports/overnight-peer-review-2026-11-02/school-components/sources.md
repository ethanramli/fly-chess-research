# Sources for the brain-component review

The papers identify the fly structures that inspired the model. The saved code checks identify which structures the program actually uses and where it uses a shortcut.

Sources were accessed on 2026-11-02. These notes were rewritten on 2026-11-03.
The code shows what the program does. [File-match codes](source-hashes.json) identify the exact files.

## Mushroom body anatomy

Yoshinori Aso and colleagues, 2014.
[The neuronal architecture of the mushroom body provides a logic for associative learning](https://elifesciences.org/articles/04577).
DOI (a permanent paper identifier): 10.7554/eLife.04577. The mushroom body is part of the fly's learning circuit.
Associative learning means learning a relation between experiences.
Authors: Aso, Hattori, Yu, Johnston, Iyer, Ngo, Dionne, Abbott, Axel, Tanimoto, and Rubin.

The reviewer read the paper summary, the MBON05 row in Table 1, and the explanations and text for Figures 9 and 17. A figure explanation describes what a figure shows. The saved notes record where these passages appeared on the web page.
The paper supports the name MBON05, the chemical it uses to send signals, and which brain areas it connects to.
A transmitter is a chemical a neuron uses to send signals. A projection is a connection from one brain area to another.
The paper does not establish every target's response, this project's exact cell IDs, or a chess-score sign.
It does not show that the four-value memory rule in our code matches a living fly or that computer time matches time in a fly.
Figure images and raw recordings were not independently checked. The publisher page opened.
Searches within it used MBON-gamma4 and glutamate.

## Study of a computer simulation of the fly that could not be read

Shiu and colleagues, 2024.
[A Drosophila computational brain model reveals sensorimotor processing](https://pmc.ncbi.nlm.nih.gov/articles/PMC11446845/).
The publisher page blocked access with an automated browser check. We did not count the paper as newly read.
A saved copy exists in an earlier report, but this reviewer did not independently read it.
No new finding depends on that failed access.

## Search limits

The code review covered the exact store, decision rule, local memory updates, live test caller, neuron reader, and sparse simulator.
Sparse means storing only connections that exist rather than a table of every possible pair.
We read saved review files; we did not run the full fly simulation again.
No complete literature search or first-in-the-field claim was made.
[Return to the report](../README.md).
