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

## 9. Polishing the tutorial

**9.1**
> For the htmo page try to embed the figures from the power point slides to highlight the end output of the algorithm or the problem it is trying to solve

→ a summary figure at the top of every algorithm section

**9.2**
> Include Alyssa Obermayer and Timothy Shaw as author in the html page

**9.3**
> generate a readme file to highlight a general description of the educational resource

→ `README.md`

## 10. Stories behind the algorithms

**10.1**
> for each of the author related to these major algorithm look for any interesting personal stories about the development of these algorithm?

**10.2**
> add some ai generated comic or pun associated with each story and include it into a slide deck

**10.3**
> avoid cursive and make the font easier to read

**10.4**
> add a story about while Timothy Shaw was a staff at St Jude, Jinghui Zhang the department head of computational biology at St Jude was hosting Heng Li for a seminar talk. The administrator decided to ask Timothy Shaw to pick up Heng Li from the hotel because it was on the way to work for him. Timothy Shaw totally forgot about the promise and was eating breakfast at the St Jude cafeteria and forgot about the initial promise. He had to sprint out in the middle of his breakfast realizing he ditched the departmental. He had to apologize profusely to Heng Li for forgetting about him.

**10.5**
> were there additional discussion that came about from 2010 or 2011 1000 genome project meeting?

**10.6**
> the 2010 and 2011 was the meeting on assemblathon

**10.7**
> any interesting story about BGI and SOAPdenovo?

**10.8**
> include the BGI young team story as a few slides

**10.9**
> any funny story about david lipman and gene myers and web miller

**10.10**
> was jinghui zhang part of any of the story?

**10.11**
> document these as accurately as possible in slides

→ slide deck "Behind the algorithms: stories and puns"

## 11. Story page and games

**11.1**
> generate an html page based on the slide deck. Is it possible to generate an interactive first person shooter game with these stories inside?

→ `behind_the_algorithms.html`, `bug_hunt_game.html`

**11.2**
> looks like the blocks is making us not able to proceed. make the walls wider so I can pass through. make it so that there are software bugs to zap

**11.3**
> attach these two url in the original index.html with associated icons

**11.4**
> what other html based game is suitable for reviewing slides or tying in stories

**11.5**
> matching or memory pairs seems like a good one about matching the purpose of the algorithm with either the related publication or it's designed purpose

→ `algorithm_match.html`

## 12. Review and deep learning

**12.1**
> is there anything that is incorrect that should get corrected? likes facts that is wrong or algorithmic mistakes? https://shawlab-moffitt.github.io/History_of_Bioinformatics/

→ several factual and algorithmic corrections

**12.2**
> Is there a way to create a stepwise tutorial on deep learning and generate within the HTML page?

→ the deep-learning primer: forward pass, backpropagation and training of a small motif-finding network

## 13. Documenting the search

**13.1**
> generate a short power point slide deck that describe how claude performed the search for representative manuscripts related to bioinformatics

**13.2**
> make it shorter with 3 slides

→ `Claude_search_methods_3_slides.pptx`

## 14. Links and the four-track site

**14.1**
> generate new downloadable file for me to update the github page https://github.com/shawlab-moffitt/History_of_Bioinformatics on the web page, add a link to Alyssa's shiny app https://shawlab-moffitt.shinyapps.io/Bioinformatics_History_Timeline/ and to my lab website https://shawlab-moffitt.github.io/LabWebsite/

**14.2**
> Can you import the history of single cell and spatial transcriptomics into this page. I would like to reorganize the history of bioinformatics to include different categories like history of bioinformatics algorithm, history of scRNAseq and spatial transcriptomics, history of genomic sequencing, and history of protein sequence and structure

The single-cell and spatial history came from a separate conversation (995 papers). New Crossref searches, sorted by citation count, gathered candidates for the sequencing and protein tracks, and a shortlist of landmarks was checked DOI by DOI. → `data/single_cell_spatial_papers.csv`, `data/genomic_sequencing_candidates.csv`, `data/protein_sequence_structure_candidates.csv`, `data/landmark_shortlist_new_tracks.csv`

**14.3**
> generate the complete website

→ `index.html` (landing page), `algorithms.html` (the original tutorial), `single_cell_spatial.html`, `genomic_sequencing.html`, `protein_structure.html`, each with 12 landmarks, figures, pseudocode and step-through benches

## 15. The full paper list

**15.1**
> did we not perform a literature on the protein sequence and structure?

**15.2**
> can you update the folder in "/Users/jeniferchang/Documents/GitHub/History_of_Bioinformatics"

**15.3**
> in the built from the literature, provide a website that provide the comprehensive list of papers

The sequencing and protein lists were filtered by title keywords to remove off-topic papers and grouped into categories. → `papers.html`, `data/genomic_sequencing_papers.csv`, `data/protein_sequence_structure_papers.csv`

**15.4**
> you can delete the two old files and continue the rest of the steps

**15.5**
> include the date of the search and update. add a description of the method of how the literature was searched and put together.

→ search dates and a method section on `papers.html#method`, dates on the landing page and page footers, and a method summary in `README.md`

## 16. Alternative splicing track

**16.1**
> perform a similar thorough literature search in the field of alternative splicing, isoform quantification, long read RNA seq, and junction-based analysis. It can be algorithm or landmark analysis. We can be more lenient in citation requirement to 100.

→ `data/alternative_splicing_isoform_papers.csv` (829 papers), `data/alternative_splicing_landmark_shortlist.csv` (32 landmarks)

**16.2**
> Yes generate a fifth track

→ `alternative_splicing.html` with 12 landmarks and benches; the landing page, navigation, papers page and method section updated for five tracks

**16.3**
> In the first image, I think we need to introduce the equation to calculate PSI here. The second image, I don't think the walk through is very clear might need to walk through what is a read and where it maps perhaps slowly through more steps

→ the PSI equation added to the 2008 section's text and figure; its bench now maps each read onto the inclusion and skipping transcripts, classifies it, tallies junction reads and computes Ψ step by step

## 17. Track 0: before bioinformatics

**17.1**
> ChatGPT recommended added a track 0 before the 12 algorithm … This would establish the intellectual relationship between mathematics, computer science, biology and bioinformatics.

→ `foundations.html`, 13 sections from Bayes (1763) to the coining of “bioinformatics” (1970), 12 with benches. Markov chains, Metropolis Monte Carlo and the double helix were added to the suggested list because later tracks rely on them; Sanger and Needleman–Wunsch link to their existing sections rather than being repeated. DOIs checked against Crossref; the landing page, navigation and README updated.

---

## Limitations to keep in mind

- **Citation counts:** these are Crossref counts and are lower than Google Scholar's.
- **Categories:** assigned by keyword rules plus manual fixes, not by expert curation.
- **Tree parents:** chosen by a heuristic. Papers without an open reference list in Crossref (about 330) start their own lineages.
- **PMIDs:** missing, because PubMed was not reachable from the sandbox.
- **Teaching models:** the benches on the three new track pages are simplified models; each page says where.
- **Algorithm summaries:** the slides and tutorial summarize the algorithms from standard accounts; the original papers were not re-read in full. DOIs were checked against Crossref.
