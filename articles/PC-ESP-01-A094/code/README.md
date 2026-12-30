# Reproduction

## Additional calculation

Run [verify-schur.py](verify-schur.py) in this directory with Python assertions enabled.

    python -B verify-schur.py

The verifier reads [the certificate](schur-tree.json). The final counts must include 24,972 records and 12,508 leaves.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

One polynomial hypergraph gives a proposed common threshold k^3 + 3k^2 + 2k - 2 under three restrictions, for every k at least three.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node schur-verify.cjs
    node schur-build.cjs

- [Certificate verifier](schur-verify.cjs) reads the [preorder tree](schur-tree.json) and checks every contradiction. [Regeneration](schur-build.cjs) constructs the same tree in coefficient order.
- [schur-verify.cjs](schur-verify.cjs) has a [captured transcript](schur-verify.cjs.stdout.txt).
- [schur-build.cjs](schur-build.cjs) has a [captured transcript](schur-build.cjs.stdout.txt).

The seven-block lower coloring is due to trureturing. Only addends within an edge have to remain distinct under specialization. Check the balanced-digit reconstruction and every contradiction in the search tree.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.

## Direct search

Run the [second obstruction search](distinct094.py) with Python 3.11 or later and assertions enabled. It reconstructs every edge by interpolation at five integers and uses no proof tree. The [captured output](distinct094.txt) reports 38,242 contradictions.

    python -B distinct094.py
