# Comparison with the complete Arancibia preprint

[Article](paper.md)  /  [Order 17](order-17.md)  /  [Source checker](check-arancibia.py)  /  [Output](arancibia-log.txt)

Tomas Arancibia, [Chemical graphs of minimum Wiener index are 4-regular for all orders 5 through 42](https://doi.org/10.26434/chemrxiv.15013683/v1), ChemRxiv, version 1. The copy checked has a cover and nine numbered pages. Its SHA-256 digest is 540fcf74ee7fcc882f76901277f5e1a69221cb2b67b2a13cad0f141073f36a1e. This is a preprint.

## Page concordance

* The cover and printed page 1 state the claimed range. The conjecture concerns all minimizers.
* Printed page 2 gives the layer caps and the greedy bound in Lemmas 2 and 3. The bound compares cumulative numbers of reachable vertices. It accounts for truncated final layers.
* Pages 3 and 4 give Lemma 4 and Theorem 5. The total degree deficit is even. For deficit two, the distinction between a single bivalent vertex and two trivalent vertices is essential. Adjacencies and common neighbors affect the second-layer caps. For larger deficit, the argument uses lower-degree vertices alone. The bound is rounded after summing transmissions and halving.
* Page 5 treats order 17 separately in Proposition 7, then proves Theorem 8. The ordinary penalty bound is 245, which is below the value 247 of the regular witness. The special lower bound 248 in that proposition uses additional arguments and a subdivision search. The proof for that order in the [accompanying note](order-17.md) instead uses minimality and counts distant pairs.
* Pages 5 and 6 give Corollary 9, the discussion of order 43 and the method of computation. The proved upper endpoint is 42. The radius-three argument in A076 proves regularity at 43, 44 and 45.
* Printed page 7 is Table 1. Pages 8 and 9 give the references and Appendix A. The graph6 entries can be decoded directly from the PDF, including the wrapped lines.

## Replication

Use Python 3.10 or later with Poppler available on the command line. Supply a local copy of the cited source to run the following check.

    python check-arancibia.py preprint.pdf

The checker reconstructs all 38 graphs, checks the graph6 lengths and padding, requires connectivity and degree four, and calculates the Wiener index, diameter and girth. It also calculates the layer bound, binding cases, rounded penalty and margins for all 38 rows. All compared values in Table 1 agreed. The sum of the witness indices was 28,512. The script explicitly uses the separately reported 248 in the margin column at 17. This check does not rerun the subdivision enumeration. The independent [order-17 checker](check-order-17.py) requires only the standard library.

## Relationship to A076

The preprint already compares distance-layer bounds with explicit regular graphs. Evaluating the general formula of its Theorem 5 at orders 73 through 88 gives lower excess 28 at orders 73 through 81 and 29, 29, 30, 30, 31, 31 and 32 thereafter. A076 uses a third nonbacktracking walk count and a correction for pairs at distance at least five. Its lower excess is 34 at orders 73 through 81 and increases to 41 by order 88. For the full range of A076 see the [27 distance histograms](local-tests.txt). There is no claim of priority for the general strategy.

The source PDF is not redistributed. The single graph6 word in the order-17 checker is attributed to Arancibia, Appendix A, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The graph encoding is unchanged. Both checking programs use independent implementations.
