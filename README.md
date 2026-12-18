# Twelve algorithms that built bioinformatics

**An interactive, step-by-step tutorial on the algorithmic ideas behind modern bioinformatics, from Needleman–Wunsch alignment (1970) to learned structure models (2020s).**

Authors: Alyssa Obermayer and Timothy Shaw

**Related resources:**
- [Bioinformatics History Timeline](https://shawlab-moffitt.shinyapps.io/Bioinformatics_History_Timeline/), an interactive Shiny app by Alyssa Obermayer for exploring the papers over time
- [Shaw Lab at Moffitt](https://shawlab-moffitt.github.io/LabWebsite/), Timothy Shaw's lab website

**Open the tutorial:** [index.html](index.html). Once GitHub Pages is turned on for this repository, the tutorial is served at `https://<username>.github.io/<repository>/`.

---

## What this resource is

Most bioinformatics tools that are used every day rest on a small number of algorithmic ideas. This tutorial teaches those ideas by letting learners **run each algorithm one step at a time** on a small input they can edit.

Each of the twelve sections has four parts:

1. **The problem and the idea**: a short explanation of what data problem the method solved and what was new about it.
2. **A summary figure**: the problem the method addresses, or the end result it produces.
3. **A step-through bench**: highlighted pseudocode on the left and the live state on the right (a matrix, graph, index or table). The lines that run at each step light up, and a sentence spells out the arithmetic, for example "diagonal 1 + 1 = 2; from above −1 − 1 = −2; keep 2".
4. **The landmark paper**, with a DOI link.

Learners move through the steps with buttons or the arrow keys, scrub with a slider, or press Play, and can change the sequences and parameters to see how the result changes.

## The twelve algorithms

| Period | Algorithm | What the bench steps through |
|---|---|---|
| 1970 | Needleman–Wunsch global alignment | Filling the score matrix cell by cell, then the traceback |
| 1981 | Smith–Waterman local alignment | The zero floor, the best cell, and a traceback that stops at zero |
| 1978–81 | Nussinov / Zuker RNA folding | Dynamic programming over stretches of the sequence, ending in an arc diagram and dot-bracket structure |
| 1988–2004 | Progressive multiple alignment (ClustalW, MUSCLE, MAFFT) | k-mer distances, UPGMA guide tree, profile merging, then iterative refinement |
| 1990 | BLAST | Word seeds, ungapped extension with the X-drop rule, high-scoring segment pairs |
| 1997–98 | Hidden Markov models (Viterbi) | Filling the trellis for a CpG-island model and tracing back the most probable path |
| 2001 | Bayesian MCMC (MrBayes) | Metropolis–Hastings proposals, accept/reject decisions, burn-in and the posterior sample |
| 2009 | Burrows–Wheeler index (BWA, Bowtie) | Sorted rotations, the C and Occ tables, then backward search |
| 2008 | De Bruijn graph assembly (Velvet) | Building the graph from reads, clipping an error tip, walking out contigs |
| 2011 | Expectation–maximization (RSEM) | E and M steps sharing ambiguous reads among transcripts |
| 2016–18 | Minimizers and pseudoalignment (minimap2, kallisto) | Choosing minimizers window by window; intersecting transcript sets k-mer by k-mer |
| 2022–24 | Learned models (ColabFold, Foldseek) | Pseudocode of the pipelines and how they reuse the earlier ideas |

Three threads run through the sequence and make a good structure for a course:

- **Search** got faster: exact dynamic programming, then seeds with E-values, compressed indexes, minimizers, and learned structural alphabets.
- **Models** got richer: scoring matrices, then hidden Markov models, Bayesian sampling, count models with shrinkage, and deep learning.
- **Trade-offs:** each step traded some exactness for speed at a scale the previous method could not reach.

## Who it is for

- **Students** in introductory bioinformatics or computational biology courses who want to see what an algorithm does, not only read its recurrence.
- **Instructors**, who can use the benches live in lectures or assign them as exercises (for example, "change the gap penalty and explain why the alignment changes").
- **Practitioners**, who use these tools daily and want a quick refresher on how they work inside.

No installation or programming is needed: the tutorial is a single HTML file that runs in any modern browser, on a desktop or a phone.

## The data behind it

The choice of algorithms comes from a bibliometric survey of **2,715 bioinformatics papers with more than 300 citations** (Crossref, December 2026). The survey covers Bioinformatics, Nucleic Acids Research, Genome Research, Genome Biology, PLOS Computational Biology, Nature Methods, Nature Biotechnology, the Journal of Molecular Biology and other journals. Each paper is tagged with a major category and a subcategory, and linked to the earlier paper in the list that it builds on.

![Citation tree of 2,715 highly cited bioinformatics papers](citation_tree_circular.png)

*Each paper sits under the earlier paper in the list that it builds on; distance from the centre is the publication year. Colours are major categories.*

## Repository contents

| File | What it is |
|---|---|
| `index.html` | The interactive tutorial (self-contained; fonts load from Google Fonts) |
| `bioinformatics_papers_over_300_citations.csv` | The dataset: citation, categories, year, authors, journal, DOI, citation counts, citation-tree parent |
| `bioinformatics_citation_tree.tre` | The citation tree in Newick format (2,715 tips; branch lengths in years). Opens in iTOL, FigTree or ggtree |
| `citation_tree_circular.png` | The circular, time-scaled view of the tree |
| `citation_tree.py` | Python script that rebuilds the `.tre` file and the figure from the CSV (`pandas`, `numpy`, `matplotlib`) |
| `citation_tree.R` | R script that draws the `.tre` file with `ape` and `ggtree` |
| `PROMPTS.md` | Every prompt used to build this project, in order |

To rebuild the tree and figure:

```bash
python citation_tree.py bioinformatics_papers_over_300_citations.csv --out bioinformatics_citation_tree
```

## Notes and limitations

- **Toy inputs:** the benches use small teaching inputs. Simplifications are stated on the page: the RNA section maximises base pairs (Nussinov) rather than minimising free energy (Zuker), the EM section treats transcripts as equal length, and the MCMC section estimates one distance rather than a whole tree.
- **Figures:** marked as illustrative on the page where their values are illustrative.
- **Algorithm summaries:** these follow standard accounts of each method. Papers marked † were not re-read in full. All DOIs were checked against Crossref.
- **Dataset:**
  - Citation counts are from Crossref and run lower than Google Scholar's.
  - Categories were assigned by keyword rules with manual corrections.
  - The citation-tree parent of each paper is chosen by a heuristic. Papers without an open reference list in Crossref start their own lineages.

## How this was made

The dataset, figures, code and tutorial were produced with Claude (Anthropic) from the prompts listed in [PROMPTS.md](PROMPTS.md), then reviewed by the authors.

## How to cite

Obermayer A, Shaw T (2026). *Twelve algorithms that built bioinformatics: an interactive, step-by-step tutorial.* GitHub repository.
