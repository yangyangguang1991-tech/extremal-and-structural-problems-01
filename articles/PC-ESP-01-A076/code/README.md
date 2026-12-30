# Reproduction

[Primary-source check](../Arancibia.md)  /  [Regularity at order 17](../order-17.md)  /  [Witness check](../check-order-17.py)  /  [Output](../order-17-log.txt)

The [independent comparison](../check-arancibia.py) checks all 38 graph6 witnesses against the original v1 PDF. The comparison covers Theorem 5 and Table 1. It does not repeat the subdivision enumeration in Proposition 7. See the [output](../arancibia-log.txt).

## All 27 orders

Run the [full certificate](../local-tests.py) with Python 3.10 or later from this code directory.

    python -B ../local-tests.py

Compare the [complete output](../local-tests.txt) with the printed rows. Each row gives the order, the Wiener index, the excess over the corresponding walk bound, the exclusion threshold and the successive counts at positive distances. This calculation needs only the Python standard library and the adjacent 04.cjs file as data.

## Additional calculation

Run [verify-graphs.py](verify-graphs.py) in this directory with Python assertions enabled.

    python -B verify-graphs.py

The program reconstructs the graphs from [04.cjs](04.cjs), computes the distance distributions and prints a row for each order from 72 to 89. Compare the triples with [the graph data](04.cjs.stdout.txt).

## Incidence family

[Paper](../paper.md)  /  [Article record](../README.md)

At orders 43 through 45 and 69 through 92 every chemical graph minimizing the Wiener index is four-regular. At order 80 the minimum is 9760.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 04.cjs

- [04.cjs](04.cjs) has a [captured transcript](04.cjs.stdout.txt).

The incidence-family comparisons alone certify orders 73 to 88. At 72 and 89 these graphs have excesses 39 and 46, respectively. The separate edge lists in [the full certificate](../local-tests.py) attain 32 and 40 and pass the strict tests. At order 80 the lower bound itself is attained.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
