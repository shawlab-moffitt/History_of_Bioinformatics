# A history of bioinformatics, one step at a time

**An interactive history of bioinformatics: a foundations track (Track 0) and five tracks. Each landmark has its paper, a figure, highlighted pseudocode and a step-through bench that runs a small working version of the method in the browser.**

Authors: Alyssa Obermayer and Timothy Shaw

**Live site:** https://shawlab-moffitt.github.io/History_of_Bioinformatics/

**Related resources:**
- [Bioinformatics History Timeline](https://shawlab-moffitt.shinyapps.io/Bioinformatics_History_Timeline/), an interactive Shiny app by Alyssa Obermayer for exploring the papers over time
- [Shaw Lab at Moffitt](https://shawlab-moffitt.github.io/LabWebsite/), Timothy Shaw's lab website

---

## The tracks

| Page | Track | Span | Landmarks |
|---|---|---|---|
| [`foundations.html`](foundations.html) | Track 0: before bioinformatics | 1763–1970 | Bayes' theorem, Mendel's ratios, Pearson's chi-square and Student's t, Markov chains, Fisher, Haldane and Wright's population genetics, Turing machines, Shannon's information, the double helix (Watson, Crick, Franklin, Chargaff), Metropolis Monte Carlo, Bellman's dynamic programming, the molecular clock (Zuckerkandl, Pauling, Jukes–Cantor), Dayhoff's atlas and PAM matrices, and the coining of “bioinformatics” by Hogeweg and Hesper |
| [`algorithms.html`](algorithms.html) | Bioinformatics algorithms | 1970–2024 | Needleman–Wunsch, Smith–Waterman, RNA folding, progressive multiple alignment, BLAST, hidden Markov models, Bayesian MCMC, the Burrows–Wheeler index, de Bruijn assembly, EM quantification, minimizers and pseudoalignment, a deep-learning primer, learned structure models |
| [`single_cell_spatial.html`](single_cell_spatial.html) | Single-cell and spatial transcriptomics | 2009–2024 | First single-cell mRNA-seq, Drop-seq barcodes and UMIs, inDrop loading, 10x cell calling, Monocle pseudotime, Seurat spatial mapping, MERFISH, Spatial Transcriptomics deconvolution, graph clustering and UMAP, anchor integration, Slide-seq/Stereo-seq binning, scGPT |
| [`genomic_sequencing.html`](genomic_sequencing.html) | Genomic sequencing | 1977–2022 | Sanger chain termination, PCR, whole-genome shotgun, Phred quality, the human genome and T2T, 454 pyrosequencing, ChIP-seq, Illumina phasing, RNA-seq RPKM/TPM, PacBio consensus, nanopore decoding, Hi-C compartments |
| [`protein_structure.html`](protein_structure.html) | Protein sequence and structure | 1951–2024 | Insulin sequence, the α-helix, myoglobin and Fourier synthesis, Anfinsen's folding principle, Chou–Fasman, the PDB and contact maps, BLOSUM, comparative modelling and CASP, mass-spectrometry proteomics, coevolution contacts, cryo-EM averaging, AlphaFold |
| [`alternative_splicing.html`](alternative_splicing.html) | Alternative splicing, isoforms and long reads | 1977–2024 | Split genes, splicing across tissues (PSI), TopHat junction discovery, MISO Bayesian PSI, Cufflinks assembly, the splicing code and SpliceAI, circular RNA, DEXSeq and rMATS, LeafCutter, full-length long-read isoforms, SQANTI classification, the LRGASP benchmark |

[`index.html`](index.html) is the landing page that links the tracks, the stories and the games. [`papers.html`](papers.html) lists every paper behind the five literature-based tracks (4,862 unique papers), searchable and filterable by track, category, year and citations, with the landmark papers starred and linked to their sections.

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
| `data/genomic_sequencing_papers.csv` | 1,034 genomic sequencing papers with more than 300 citations: a new Crossref search plus the matching categories of the main list, filtered by title keywords and grouped into categories |
| `data/protein_sequence_structure_papers.csv` | 736 protein sequence and structure papers, built the same way |
| `data/alternative_splicing_isoform_papers.csv` | 829 splicing, isoform, junction and long-read RNA-seq papers with 100 or more citations, from three Crossref search passes, filtered and grouped into nine categories |
| `data/alternative_splicing_landmark_shortlist.csv` | 32 landmark splicing and long-read papers, each DOI checked against Crossref |
| `data/landmark_shortlist_new_tracks.csv` | The shortlisted landmark papers for the three new tracks, with verified DOIs |
| `data/bioinformatics_citation_tree.tre` | The citation tree of the 2,715 papers in Newick format (branch lengths in years) |
| `data/citation_tree_circular.png` | The circular, time-scaled view of that tree |
| `data/citation_tree.py`, `data/citation_tree.R` | Scripts that rebuild and draw the tree |
| `PROMPTS.md` | Every prompt used to build this project, in order |

![Citation tree of 2,715 highly cited bioinformatics papers](data/citation_tree_circular.png)

## How the literature was searched

**Search dates.** The bioinformatics algorithms list came from Crossref searches run on 7–8 December 2026 and was finalized on 10 December 2026. The single-cell and spatial list was compiled in a separate session and finalized on 13 December 2026. The genomic sequencing and protein sequence and structure lists came from Crossref searches run on 24 December 2026, and the alternative splicing list from searches run on 25 December 2026. Citation counts are as of those dates. The site was last updated on 25 December 2026.

1. **Bioinformatics algorithms (2,715 papers).**
   - Thirteen bioinformatics and methods journals were searched in Crossref by ISSN, one year at a time, sorted by citation count.
   - The cut-off started at more than 500 citations and was lowered to more than 300 when CREST (451 citations) was found missing.
   - Broad journals were limited to software tools or bioinformatics papers, and NAR Database and Web Server issue papers were excluded.
   - Benchmarks were added after Assemblathon was found missing.
   - Papers were classified by keyword rules with manual corrections.
   - Crossref reference lists gave 10,977 within-list citation links.
2. **Single-cell and spatial (995 papers).**
   - Crossref and PubMed searches collected highly cited papers: more than 200 citations for general methods, and 50 or more for spatial algorithms and tumour treatment-response studies.
   - The list was extended with reference lists, benchmarks and atlases, screened by title, with DOIs checked against Crossref.
3. **Genomic sequencing (1,034) and protein sequence and structure (736).**
   - Each track had 24 topic searches in Crossref, sorted by citation count, keeping the top 150 records per search and papers with more than 300 citations.
   - The results were merged with the matching categories of the bioinformatics list.
   - Off-topic papers were removed by title-keyword filters (84 and 89 removed), and the rest were grouped into categories by keyword.
4. **Alternative splicing, isoforms and long reads (829).**
   - The cut-off was 100 or more citations, so that recent long-read methods could enter.
   - Three Crossref passes: 34 topic searches and 43 title searches sorted by citation count, plus 28 method searches sorted by relevance.
   - The results were merged with the matching papers in the main list and the 32-paper landmark shortlist.
   - Papers were filtered by title and journal; single-gene splicing papers needed 500 or more citations.
5. **Landmarks.**
   - About 12 per track were chosen.
   - Every DOI cited on the track pages was checked against Crossref on 24 December 2026, including retraction status (none retracted).
   - Track 0 cites classic works chosen by hand, not from a citation search. Its 19 DOIs were checked against Crossref on 27 December 2026; Mendel 1866, Dayhoff and Ledley 1962 and Dayhoff, Schwartz and Orcutt 1978 have no DOI and are cited as text.

The full method, including every search phrase, is on the [papers page](papers.html#method).

## Notes and limitations

- **Teaching models:** the benches use small inputs and simplified models, and each page says where. For example, the PacBio bench uses substitution errors only, the nanopore bench uses 2-mers instead of the 5–6-mers real pores read, the Chou–Fasman bench uses a simplified window rule, the PDB bench labels secondary structure from Cα spacing rather than DSSP's hydrogen bonds, and the scGPT bench uses a linear model in place of a transformer.
- **Summaries:** methods are summarized from standard accounts; papers marked † were not re-read in full. All DOIs were checked against Crossref.
- **Data:** citation counts come from Crossref and run lower than Google Scholar's. Categories come from keyword rules with manual corrections. The sequencing and protein lists were filtered by title keywords, so a few off-topic papers may remain and a few relevant ones may have been dropped.

## How this was made

The datasets, figures, code and pages were produced with Claude (Anthropic) from the prompts listed in [PROMPTS.md](PROMPTS.md), then reviewed by the authors.

## How to cite

Obermayer A, Shaw T (2026). *A history of bioinformatics, one step at a time: an interactive tutorial in six tracks.* GitHub repository. https://github.com/shawlab-moffitt/History_of_Bioinformatics
