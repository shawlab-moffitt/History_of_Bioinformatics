#!/usr/bin/env python3
"""Citation tree of highly cited bioinformatics papers.

Reads bioinformatics_papers_over_300_citations.csv and
  1. builds the tree from the tree_parent_doi column (one parent per paper),
  2. writes it as a Newick file (.tre) with year-based branch lengths,
  3. draws it as a circular, time-scaled tree (PNG).

Usage
    python citation_tree.py                       # CSV next to this script
    python citation_tree.py path/to/papers.csv --out my_tree --top 12

Needs: Python 3.8+, pandas, numpy, matplotlib.

Columns used: doi_link, tree_parent_doi, publication_year_decimal, year,
major_category, cited_by_in_list, authors, n_authors, title.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D

sys.setrecursionlimit(20000)

T0 = 1965.0  # year of the virtual root (centre of the circle)
T1 = 2026.0  # year of the outer rim
COLOURS = ["#E69F00", "#56B4E9", "#009E73", "#0072B2",
           "#D55E00", "#CC79A7", "#5B5F66"]  # Okabe-Ito, colour-blind safe

# Short names for well-known tools, used in the figure's numbered key.
NICK = {
    "Gapped BLAST": "PSI-BLAST", "Sequence Alignment/Map": "SAMtools",
    "Sequence Alignment Map": "SAMtools", "Basic local alignment": "BLAST",
    "Burrows-Wheeler": "BWA", "Ultrafast and memory-efficient": "Bowtie",
    "Fast gapped-read alignment": "Bowtie 2",
    "Identification of common molecular": "Smith-Waterman",
    "general method applicable": "Needleman-Wunsch",
    # checked in order, so specific names come before "Bioconductor"
    "edgeR": "edgeR", "DESeq2": "DESeq2", "sequence count data": "DESeq",
    "Bioconductor": "Bioconductor", "CLUSTAL W": "ClustalW",
    "Velvet": "Velvet", "Versatile and open software": "MUMmer 3",
}


# ---------------------------------------------------------------- tree
def build_tree(df):
    """Return parent index per paper (-1 = lineage root) and children lists."""
    doi2i = {d: i for i, d in enumerate(df["doi_link"])}
    par = [doi2i.get(p, -1) if isinstance(p, str) and p else -1
           for p in df["tree_parent_doi"]]
    # safety: break self-links and cycles so the result is a tree
    for i in range(len(par)):
        seen, j = {i}, par[i]
        while j >= 0:
            if j in seen:
                par[i] = -1
                break
            seen.add(j)
            j = par[j]
    kids = [[] for _ in par]
    for i, p in enumerate(par):
        if p >= 0:
            kids[p].append(i)
    return par, kids


def subtree_sizes(kids):
    size = {}

    def sz(i):
        if i not in size:
            size[i] = 1 + sum(sz(c) for c in kids[i])
        return size[i]

    for i in range(len(kids)):
        sz(i)
    return size


def label(row):
    first = str(row["authors"]).split(";")[0].strip()
    who = first if int(row["n_authors"]) == 1 else f"{first} et al"
    title = str(row["title"]).strip().rstrip(".")
    text = f"{who} {int(row['year'])} {title}"[:70].strip()
    return "'" + text.replace("'", "''") + "'"


def write_newick(df, par, kids, size, majors, path):
    yr = df["publication_year_decimal"].to_numpy()
    labs = [label(r) for _, r in df.iterrows()]

    def nwk(i, parent_year):
        bl = max(0.0, round(yr[i] - parent_year, 3))
        ch = sorted(kids[i], key=lambda c: yr[c])
        if not ch:
            return f"{labs[i]}:{bl}"
        # the paper itself is kept as a zero-length tip beside its descendants
        inner = ",".join([f"{labs[i]}:0"] + [nwk(c, yr[i]) for c in ch])
        return f"({inner}){labs[i]}:{bl}"

    groups = []
    for m in majors:
        roots = [i for i, p in enumerate(par)
                 if p < 0 and df["major_category"][i] == m]
        roots.sort(key=lambda r: -size[r])
        if roots:
            body = ",".join(nwk(r, T0) for r in roots)
            groups.append(f"({body})'{m}':0")
    Path(path).write_text("(" + ",".join(groups) + ")'Bioinformatics literature';\n")


# ---------------------------------------------------------------- figure
def tool_name(title):
    for k, v in NICK.items():
        if k.lower() in title.lower():
            return v
    return title.split()[0]


def draw_circular(df, par, kids, size, majors, path, top=12, gap=25):
    yr = df["publication_year_decimal"].to_numpy()
    cin = df["cited_by_in_list"].fillna(0).to_numpy()
    col_of = {m: COLOURS[k % len(COLOURS)] for k, m in enumerate(majors)}

    # 1. angular slot for every paper: depth-first order, lineages grouped by
    #    the major category of their root, with a gap between categories
    slot, span, pos = {}, {}, 0

    def dfs(i):
        nonlocal pos
        slot[i] = pos
        pos += 1
        for c in sorted(kids[i], key=lambda c: (yr[c], -size[c])):
            dfs(c)

    for m in majors:
        start = pos
        roots = [i for i, p in enumerate(par)
                 if p < 0 and df["major_category"][i] == m]
        for r in sorted(roots, key=lambda r: -size[r]):
            dfs(r)
        span[m] = (start, pos)
        pos += gap
    total = pos
    theta = lambda k: 2 * np.pi * k / total
    radius = lambda y: (y - T0) / (T1 - T0)

    # 2. edges: arc at the parent's year, then radial line out to the child
    segs, cols = [], []
    for i, p in enumerate(par):
        if p < 0:
            continue
        a0, a1 = theta(slot[p]), theta(slot[i])
        rp, rc = radius(yr[p]), radius(yr[i])
        aa = np.linspace(a0, a1, max(2, int(abs(a1 - a0) / 0.01) + 2))
        segs.append(np.c_[rp * np.cos(aa), rp * np.sin(aa)])
        segs.append(np.array([[rp * np.cos(a1), rp * np.sin(a1)],
                              [rc * np.cos(a1), rc * np.sin(a1)]]))
        c = col_of[df["major_category"][i]]
        cols += [c, c]

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8})
    fig, ax = plt.subplots(figsize=(7.2, 8.6))
    for y in range(1970, int(T1), 10):
        ax.add_patch(plt.Circle((0, 0), radius(y), fill=False, ls=(0, (2, 3)),
                                lw=0.5, color="#B8BCC4", zorder=0))
        ax.text(0, radius(y) + 0.006, str(y), ha="center", va="bottom",
                fontsize=7, color="#6B717C", zorder=5,
                bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.85))
    ax.add_collection(LineCollection(segs, colors=cols, linewidths=0.45,
                                     alpha=0.75, zorder=1))

    # 3. one dot per paper, sized by citations from inside the list
    ang = np.array([theta(slot[i]) for i in range(len(df))])
    rad = radius(yr)
    ax.scatter(rad * np.cos(ang), rad * np.sin(ang), s=1.5 + cin * 0.35,
               c=[col_of[m] for m in df["major_category"]], linewidths=0, zorder=2)

    # 4. outer band per category
    for m in majors:
        a, b = span[m]
        if b > a:
            aa = np.linspace(theta(a), theta(b - 1), 200)
            ax.plot(1.04 * np.cos(aa), 1.04 * np.sin(aa), lw=5, color=col_of[m],
                    solid_capstyle="butt", zorder=3)

    # 5. number the most-cited-within-list papers, with a key underneath
    top_idx = sorted(df.nlargest(top, "cited_by_in_list").index, key=lambda i: yr[i])
    placed = []
    for n, i in enumerate(top_idx, 1):
        a, r, off = ang[i], rad[i], 0.07
        while any(np.hypot((r + off) * np.cos(a) - px, (r + off) * np.sin(a) - py) < 0.065
                  for px, py in placed):
            off += 0.05
        bx, by = (r + off) * np.cos(a), (r + off) * np.sin(a)
        placed.append((bx, by))
        ax.plot([r * np.cos(a), bx], [r * np.sin(a), by], lw=0.6, color="#14213D", zorder=4)
        ax.text(bx, by, str(n), ha="center", va="center", fontsize=7, fontweight="bold",
                color="white", zorder=6,
                bbox=dict(boxstyle="circle,pad=0.25", fc="#14213D", ec="white", lw=0.6))
    key = []
    for n, i in enumerate(top_idx, 1):
        first = str(df["authors"][i]).split(";")[0].strip()
        key.append(f"{n}  {tool_name(df['title'][i])} ({first} {int(df['year'][i])})"
                   f" · cited by {int(cin[i])}")
    half = (len(key) + 1) // 2
    for c in range(2):
        fig.text(0.04 + 0.49 * c, 0.215, "\n".join(key[c * half:(c + 1) * half]),
                 fontsize=7, va="top", ha="left", linespacing=1.5, color="#14213D")
    fig.text(0.04, 0.235, f"Numbered: the {top} papers most cited by other papers "
             "in the list (in order of year)", fontsize=8, color="#3A4257")

    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Lineages radiate outward in time from the papers they build on",
                 loc="left", fontsize=9)
    handles = [Line2D([], [], marker="o", ls="", color=col_of[m], markersize=5, label=m)
               for m in majors]
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=8,
               bbox_to_anchor=(0.5, 0.0),
               title="Colour: major category; outer band marks each category's lineage roots",
               title_fontsize=8)
    fig.subplots_adjust(bottom=0.25, top=0.96, left=0.01, right=0.99)
    fig.savefig(path, dpi=260, bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- main
def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv", nargs="?",
                    default=here / "bioinformatics_papers_over_300_citations.csv")
    ap.add_argument("--out", default="bioinformatics_citation_tree",
                    help="output prefix (writes PREFIX.tre and PREFIX_circular.png)")
    ap.add_argument("--top", type=int, default=12, help="papers to number in the figure")
    args = ap.parse_args()

    df = pd.read_csv(args.csv).reset_index(drop=True)
    majors = sorted(df["major_category"].dropna().unique())
    par, kids = build_tree(df)
    size = subtree_sizes(kids)

    write_newick(df, par, kids, size, majors, f"{args.out}.tre")
    draw_circular(df, par, kids, size, majors, f"{args.out}_circular.png", top=args.top)
    n_roots = sum(p < 0 for p in par)
    print(f"{len(df)} papers, {n_roots} lineage roots -> "
          f"{args.out}.tre, {args.out}_circular.png")


if __name__ == "__main__":
    main()
