# A history of bioinformatics, one step at a time

**An interactive history of bioinformatics in four tracks. Each landmark has its paper, a figure, highlighted pseudocode and a step-through bench that runs a small working version of the method in the browser.**

Authors: Alyssa Obermayer and Timothy Shaw

**Live site:** https://shawlab-moffitt.github.io/History_of_Bioinformatics/

**Related resources:**
- [Bioinformatics History Timeline](https://shawlab-moffitt.shinyapps.io/Bioinformatics_History_Timeline/), an interactive Shiny app by Alyssa Obermayer for exploring the papers over time
- [Shaw Lab at Moffitt](https://shawlab-moffitt.github.io/LabWebsite/), Timothy Shaw's lab website

---

## The four tracks

| Page | Track | Span | Landmarks |
|---|---|---|---|
| [`algorithms.html`](algorithms.html) | Bioinformatics algorithms | 1970–2024 | Needleman–Wunsch, Smith–Waterman, RNA folding, progressive multiple alignment, BLAST, hidden Markov models, Bayesian MCMC, the Burrows–Wheeler index, de Bruijn assembly, EM quantification, minimizers and pseudoalignment, a deep-learning primer, learned structure models |
| [`single_cell_spatial.html`](single_cell_spatial.html) | Single-cell and spatial transcriptomics | 2009–2024 | First single-cell mRNA-seq, Drop-seq barcodes and UMIs, inDrop loading, 10x cell calling, Monocle pseudotime, Seurat spatial mapping, MERFISH, Spatial Transcriptomics deconvolution, graph clustering and UMAP, anchor integration, Slide-seq/Stereo-seq binning, scGPT |
| [`genomic_sequencing.html`](genomic_sequencing.html) | Genomic sequencing | 1977–2022 | Sanger chain termination, PCR, whole-genome shotgun, Phred quality, the human genome and T2T, 454 pyrosequencing, ChIP-seq, Illumina phasing, RNA-seq RPKM/TPM, PacBio consensus, nanopore decoding, Hi-C compartments |
| [`protein_structure.html`](protein_structure.html) | Protein sequence and structure | 1951–2024 | Insulin sequence, the α-helix, myoglobin and Fourier synthesis, Anfinsen's folding principle, Chou–Fasman, the PDB and contact maps, BLOSUM, comparative modelling and CASP, mass-spectrometry proteomics, coevolution contacts, cryo-EM averaging, AlphaFold |

[`index.html`](index.html) is the landing page that links the tracks, the stories and the games.

Every landmark section has four parts:

1. **The problem and the idea**: what the method solved and what was new.
2. **A summary figure**: the problem or the end result.
3. **A step-through bench**: highlighted pseudocode on the left, the live state on the right (a matrix, gel, graph, map or table). The lines that run at each step light up and a sentence spells out the numbers. Inputs are editable.
4. **The landmark papers**, with DOI links checked against Crossref.

Move through the steps with the buttons or the arrow keys, scrub with the slider, or press Play.

## Stories and games

| Page | What it is |
|---|---|
| [`behind_the_algorithms.html`](behind_the_algorithms.html) | True stories, comics and puns from the people who built the methods |
| [`bug_hunt_game.html`](bug_hunt_game.html) | A first-person game: zap software bugs and unlock the stories |
| [`algorithm_match.html`](algorithm_match.html) | A memory game: pair each algorithm with its paper or its purpose |

## Who it is for

- **Students** in bioinformatics, genomics or structural biology courses who want to see what a method does, not only read about it.
- **Instructors**, who can use the benches live in lectures or as exercises ("raise the phasing rate and explain why Illumina reads are short").
- **Practitioners** who want a quick refresher on how familiar tools work inside.

No installation is needed: every page is a single HTML file that runs in a modern browser, on a desktop or a phone.

## The data behind it

| File | What it is |
|---|---|
| `data/bioinformatics_papers_over_300_citations.csv` | 2,715 bioinformatics papers with more than 300 Crossref citations: citation, categories, year, authors, journal, DOI, citation counts, citation-tree parent |
| `data/single_cell_spatial_papers.csv` | 995 single-cell and spatial transcriptomics papers with citation counts, lanes, eras and landmark flags |
| `data/genomic_sequencing_candidates.csv` | 1,118 candidate sequencing papers with more than 300 citations (new Crossref search plus matching categories from the main list; lightly filtered) |
| `data/protein_sequence_structure_candidates.csv` | 825 candidate protein sequence and structure papers, built the same way |
| `data/landmark_shortlist_new_tracks.csv` | The shortlisted landmark papers for the three new tracks, with verified DOIs |
| `data/bioinformatics_citation_tree.tre` | The citation tree of the 2,715 papers in Newick format (branch lengths in years) |
| `data/citation_tree_circular.png` | The circular, time-scaled view of that tree |
| `data/citation_tree.py`, `data/citation_tree.R` | Scripts that rebuild and draw the tree |
| `PROMPTS.md` | Every prompt used to build this project, in order |

![Citation tree of 2,715 highly cited bioinformatics papers](data/citation_tree_circular.png)

## Notes and limitations

- **Teaching models:** the benches use small inputs and simplified models, and each page says where. For example, the PacBio bench uses substitution errors only, the nanopore bench uses 2-mers instead of the 5–6-mers real pores read, the Chou–Fasman bench uses a simplified window rule, the PDB bench labels secondary structure from Cα spacing rather than DSSP's hydrogen bonds, and the scGPT bench uses a linear model in place of a transformer.
- **Summaries:** methods are summarized from standard accounts; papers marked † were not re-read in full. All DOIs were checked against Crossref.
- **Data:** citation counts come from Crossref and run lower than Google Scholar's. Categories come from keyword rules with manual corrections. The candidate tables for the sequencing and protein tracks still contain some off-topic papers.

## How this was made

The datasets, figures, code and pages were produced with Claude (Anthropic) from the prompts listed in [PROMPTS.md](PROMPTS.md), then reviewed by the authors.

## How to cite

Obermayer A, Shaw T (2026). *A history of bioinformatics, one step at a time: an interactive tutorial in four tracks.* GitHub repository. https://github.com/shawlab-moffitt/History_of_Bioinformatics
