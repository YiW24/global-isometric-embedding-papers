# Global Smooth Isometric Embedding at the Critical Dimension

We share two papers here. Our main result is that for every integer $n \ge 2^{256}$, every smooth Riemannian $n$-manifold without boundary admits a global smooth isometric embedding into $\mathbb{R}^{n(n+1)/2}$. The manifold may be compact or noncompact, and its metric need not be complete.

- **Global smooth isometric embedding** — [PDF](global-smooth-isometric-embeddings-iteration.pdf) · [LaTeX](global-smooth-isometric-embeddings-iteration.tex)
- **Real Matrix Spaces of High Minimum Rank at Fixed Corank** — [PDF](high-minimum-rank-matrix-spaces.pdf) · [LaTeX](high-minimum-rank-matrix-spaces.tex). This paper gives the matrix-space bounds used in the embedding proof.

## Reading guide

Part I, Sections 4–8, proves the finite correction and convergence under hypotheses (D1)–(D5). Part II constructs the reference that satisfies them and completes the embedding proof in Section 12. Section 13 records the dimension estimates. The notation tables follow the references and are organized by part.

The embedding proof uses the companion matrix paper in Lemma C.8. The input is Theorem 3.1, estimate (3.1), and Corollary 3.4 of the [cited matrix paper](https://github.com/YiW24/global-isometric-embedding-papers/blob/36a0b48e376d9d9e24d9ecee1a141b60ec62b263/high-minimum-rank-matrix-spaces.pdf).

## Build and check

Use Python 3.8 or later and a TeX Live installation with `latexmk`, pdfLaTeX, Latin Modern, AMS packages, `mathtools`, `microtype`, `booktabs`, `array`, `longtable`, `tabularx`, `geometry`, `xcolor` and `hyperref`. Keep the `embedding/` directory beside the main source. From the repository root run:

```sh
python3 check-dimension-bounds.py
latexmk -pdf -interaction=nonstopmode -halt-on-error global-smooth-isometric-embeddings-iteration.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error high-minimum-rank-matrix-spaces.tex
```

The Python check verifies rational bounds for (13.1)–(13.11) throughout the stated dimension range. CI builds both manuscripts and checks the final logs for unresolved references and citations.

## Version and citation

- **2026-12-07, referee revision (preprint).** The embedding paper moves the notation tables to the end, distinguishes the geometric dimension parameters, separates the cutoff-patching lemma and expands the account of the analytic hypotheses and dimension estimates.
- **[Previous embedding manuscript](https://github.com/YiW24/global-isometric-embedding-papers/tree/36a0b48e376d9d9e24d9ecee1a141b60ec62b263).** The 73-page edition introduced a consolidated notation guide and distinguished symbols across the construction.

Cite Wenchang Yang and Yi Wang, *Global Smooth Isometric Embeddings of Riemannian Manifolds in the Critical Euclidean Dimension*, December 2026, or Wenchang Yang and Yi Wang, *Real Matrix Spaces of High Minimum Rank at Fixed Corank*, 2026. Include the link to the relevant manuscript at the commit you consulted.

Please report errata in [the issue tracker](https://github.com/YiW24/global-isometric-embedding-papers/issues) and give the commit, page and equation or result number.
