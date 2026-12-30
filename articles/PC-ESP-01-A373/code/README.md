# Reproducing the exact grid value

Use 64-bit CPython 3.12 in a fresh environment, with several GB of free memory. Keep the entire article directory together, including the two TeX files. Run the following commands from this code directory.

    python -m pip install -r requirements.txt
    python -B check.py --integrity
    python -B check.py

The first check compares the source and input digests after normalizing CRLF to LF. The full command runs each stage in a fresh process. It checks the digests before and after the calculations. Compare the summary with [results.txt](results.txt). Use `python -B check.py --verbose` for intermediate enclosures and residuals. Timings and numerical proposals can vary. Keep Python assertions enabled. No network connection, private file or commercial solver is required after installing the pinned dependencies.

## What the calculations establish

| Program | Role |
| --- | --- |
| [comparisons.py](comparisons.py) | Verifies the unrestricted nonsignalling table, the Pauli construction and the affine identity giving the constrained nonsignalling bound. |
| [couplings.py](couplings.py) | Reads the four printed couplings from the article, checks all cell bounds and reconstructs all ten endpoint deletions. |
| [independent_classical.py](anc/independent_classical.py) | Checks deterministic assignments and separately constructs couplings by integer maximum flow. |
| [anchor.py](anc/independent/anchor.py) | Compares the displayed root center, supporting rows, omitted indices, enclosure endpoints and threshold data with the programs. |
| [prices.py](anc/support/prices.py) | Checks the support plane, price thresholds and curvature tests. |
| [verify.py](anc/support/verify.py) | Certifies the isolated root, word expansion, exact correction estimates, equality conditions and stability tests. |
| [reconstruct.py](anc/independent/reconstruct.py) | Reconstructs the algebraic and geometric tests with a separate implementation using the same mathematical seed data. |

## Reading the certificate

| Question | Where to look | What must be established |
| --- | --- | --- |
| Which set is being optimized over? | Theorem 1 and Lemma 2 | There are five separate local models for a single final behavior. The four affine tests are necessary. Feasibility of the proposed mixture uses explicit couplings. |
| What specifies the value exactly? | Lemma 3 and Appendix A | The isolated stationary point in fourteen real variables determines the algebraic value. The printed decimal interval only locates the value. |
| Why is the bound global? | Sections 3 and 4, Appendices B and C | Recover the dependent coefficient equations and control the corrected Gram matrix on its support. The bound on the supporting functional holds before imposing deletion locality. |
| What is unique? | Section 5 | The maximizer is a behavior. The rank argument concerns the blocks of a realizing strategy and does not require a unique physical implementation. |
| What changes under perturbations? | Sections 6 to 8 | The stability and price results use further rank and curvature calculations. They are separate from the proof of the value. |

The two implementations share mathematical input. Agreement of decimals alone would not prove feasibility or positive semidefiniteness.

## Inputs and assumptions

The word polynomials and integer Gram seeds are in [core.json](anc/support/core.json). The zero-based indices in [omit.json](anc/support/omit.json) specify the 18 equations recovered by stationarity. The local face data are in [active.json](anc/faces/active.json). The source of the displayed constants is [paper.tex](../paper.tex).

The large contractions assume ordinary classical binary64 matrix products with the error analysis in Appendices B and C. The optional command `python -B check.py --int64` uses signed 64-bit dot products for the large reference contractions. The independent normal-matrix computation retains its floating-point error bounds in either mode. A proposed factor or minor must pass a certified test. The proof also uses the analytic arguments in the [paper](../article.pdf).

[Article](../README.md) · [Input digests](inputs.sha256) · [Dependencies](requirements.txt)

## Additional exact calculation

The [operator calculation](../supplement/unrestricted.py) expands the square completion in Appendix E over the rational field extended by the square root of two. Only projections of the same measurement and commuting pairs from opposite parties enter the reductions. This verifies the algebra in the unrestricted bound. The spectral comparison still uses the order argument in the paper.

Run from the article directory with the Python standard library and assertions enabled.

    python -B supplement/unrestricted.py
