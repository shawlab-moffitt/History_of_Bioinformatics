# Circular, time-scaled view of bioinformatics_citation_tree.tre in R.
#
# Needs: ape, ggplot2 (CRAN) and ggtree (Bioconductor):
#   install.packages(c("ape", "ggplot2", "BiocManager"))
#   BiocManager::install("ggtree")
#
# Run from the folder that holds the .tre file:
#   Rscript citation_tree.R

suppressPackageStartupMessages({
  library(ape)
  library(ggplot2)
  library(ggtree)
})

T0 <- 1965  # year of the root; branch lengths in the file are years

tr <- read.tree("bioinformatics_citation_tree.tre")
unquote <- function(x) gsub("''", "'", gsub("^'|'$", "", x))
tr$tip.label  <- unquote(tr$tip.label)
tr$node.label <- unquote(tr$node.label)

# The root's children are the seven major categories: colour each clade by it.
cats <- c("Computational methods and infrastructure",
          "Functional genomics and omics",
          "Genetics and genomic variation",
          "Sequence analysis and evolution",
          "Sequencing data processing",
          "Structural bioinformatics and proteomics",
          "Systems biology and functional interpretation")
cat_nodes <- Ntip(tr) + match(cats, tr$node.label)
tips_by_cat <- lapply(cat_nodes, function(n) extract.clade(tr, n)$tip.label)
names(tips_by_cat) <- cats
tr <- groupOTU(tr, tips_by_cat, group_name = "category")

okabe_ito <- c("#E69F00", "#56B4E9", "#009E73", "#0072B2",
               "#D55E00", "#CC79A7", "#5B5F66")
names(okabe_ito) <- cats

rings <- seq(1970, 2020, by = 10)
p <- ggtree(tr, layout = "circular", aes(colour = category), linewidth = 0.2) +
  geom_vline(xintercept = rings - T0, linetype = "dashed",
             colour = "grey75", linewidth = 0.3) +
  annotate("text", x = rings - T0, y = 0, label = rings,
           size = 2.5, colour = "grey40") +
  scale_colour_manual(values = okabe_ito, breaks = cats, name = "Major category") +
  theme(legend.position = "bottom", legend.direction = "vertical",
        legend.text = element_text(size = 8)) +
  guides(colour = guide_legend(ncol = 2, override.aes = list(linewidth = 1.5)))

# Optional: label a few tips by text match, e.g.
# p <- p + geom_tiplab2(aes(subset = grepl("^Altschul", label)), size = 2)

ggsave("bioinformatics_citation_tree_circular_R.png", p,
       width = 8, height = 9, dpi = 300, bg = "white")
cat("Wrote bioinformatics_citation_tree_circular_R.png:",
    Ntip(tr), "tips\n")
