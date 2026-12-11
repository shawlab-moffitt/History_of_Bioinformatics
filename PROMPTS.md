# Prompt log

This project was built in one conversation with Claude (Anthropic), using its web search, Crossref look-ups and a cloud Python environment. Below are the prompts in the order they were typed, copied as written (typos included). Each one is followed by what it produced and any decision or limitation that came out of it.

Data source for every citation count: Crossref, December 2026.

---

## 1. Building the dataset

**1.1**
> I want to get all the manuscript related to bioinformatics with more than 500 citations

Searched Crossref journal by journal and sorted by citation count. → `bioinformatics_papers_over_500_citations.csv`

**1.2**
> separate them based on categories representing the bioinformatics field

Keyword rules assigned each paper a subcategory, with manual fixes where the rules got it wrong. → `subcategory` column

**1.3**
> add these major category category and publication year in decimal as separate columns to the csv file

→ `major_category`, `publication_year_decimal` and `date_precision` columns

**1.4**
> include PMID as the first column

*Not done.* The sandbox network refused the PubMed/NCBI and OpenAlex hosts, so PMIDs could not be looked up.

**1.5**
> list the first author and last author as columns

→ `first_author`, `last_author` columns

**1.6**
> remove all special characters

Text fields were cleaned to plain characters.

## 2. Co-authorship network

**2.1**
> How to visualize the author relationship of these paper as a network across time

Claude suggested several options; option 1 was snapshots by period.

**2.2**
> Can you generate option 1?

→ `coauthorship_network_snapshots.png` (4 periods)

**2.3**
> Was rna secondary structure prediction included?

Coverage check on one subfield.

**2.4**
> Generate an interactive HTML page

→ interactive co-authorship network page (`network_page/`)

## 3. NAR database and web server issues

**3.1**
> How many studies from nucleic acid research database and webserver issue have more than 100 citation

Identified these papers by page prefix (D, W) and issue. → `NAR_database_webserver_over_100_citations.csv`

**3.2**
> What are the major categories of NAR servers and databases

Summary by category.

## 4. Expanding the dataset

**4.1**
> expand the csv with Genome Research, Genome Biology, Plos Computational Biology, and Nature Methods focusing on bioinformatics software tools

**4.2**
> did this paper not get picked up? [CREST maps somatic structural variation in cancer genomes with base-pair resolution](https://www.nature.com/articles/nmeth.1628)

CREST had 451 citations, below the 500 cutoff.

**4.3**
> Let's try searching all the manuscript and lower to 300 citations

Cutoff lowered to 300 for all journals. → `bioinformatics_papers_over_300_citations.csv`

**4.4**
> looks like it missed a few benchmarking studies like Assemblathon 1: … (Google Scholar link)

Benchmarks added with `paper_type` = "Benchmark or method comparison".

**4.5**
> can you add additional landmark papers like Nucleic Acids Research, Journal of Molecular Biology and Nature Biotechnology and identify those that are associated with bioinformatics excluding database and webserver issues

Final dataset: 2,715 papers.

## 5. History and teaching

**5.1**
> based on Bioinformatics papers over 300 citations csv file. How we should describe the history of bioinformatics?

**5.2**
> Does it change the history of bioinformatics if separated based on decades

**5.3**
> How to summarize and teach the algorithmic innovation for each 5 year period

**5.4**
> generate a representative slide for each algorithm with the manuscript citation

→ slide deck "Algorithmic Innovation in Bioinformatics, 1970–2025"

**5.5**
> Give them their own slixr

Zuker RNA folding, MUSCLE/MAFFT and Velvet each got their own slide (16 slides in total).

## 6. Citation tree

**6.1**
> generate the Author et al. Manuscript title. year column and generate a citation-based tree from the literature

Added the `citation` column. Built a tree from Crossref reference lists: each paper's parent is the most recent paper it cites from the list in its own subcategory; if there is none, the cited paper most cited within the list. → `tree_parent_citation`, `tree_parent_doi` columns, `citation_links_within_list.csv`, interactive tree page

**6.2**
> visualize as a circular hierarchical tree and output a tre file

→ `bioinformatics_citation_tree.tre` (Newick format; 2,715 tips; branch lengths in years) and `citation_tree_circular.png`

**6.3**
> is it possible to generate a code that can generate this tree in python or R?

→ `citation_tree.py` (rebuilds the tree from the CSV and was tested to reproduce the same tree) and `citation_tree.R` (draws the .tre file with ggtree; not tested, since R was not available)

## 7. Interactive tutorial

**7.1**
> generate an html providing a tutorial of the algorithm with pseudocode and step-wise iteration of key points of the code to help the user understand each algorithmic innovation in bioinformatics

→ `index.html`: 12 algorithms, each with highlighted pseudocode and a step-through panel

## 8. Publishing

**8.1**
> how to upload this to my github page?

**8.2**
> how to document all the prompts that I used as part of this project and include on github

→ this file

---

## Limitations to keep in mind

- **Citation counts:** these are Crossref counts and are lower than Google Scholar's.
- **Categories:** assigned by keyword rules plus manual fixes, not by expert curation.
- **Tree parents:** chosen by a heuristic. Papers without an open reference list in Crossref (about 330) start their own lineages.
- **PMIDs:** missing, because PubMed was not reachable from the sandbox.
- **Algorithm summaries:** the slides and tutorial summarize the algorithms from standard accounts; the original papers were not re-read in full. DOIs were checked against Crossref.
