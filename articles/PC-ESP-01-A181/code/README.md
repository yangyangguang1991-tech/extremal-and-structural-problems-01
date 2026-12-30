# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

If every five-site marginal of a pure nine-qubit state is fully separable, at most three of its 84 six-site marginals can be entangled. All three can be genuinely multipartite entangled at once.

From this directory, run the [independent checks](../local-tests.py) using the Python standard library.

    python -B ../local-tests.py

The script enumerates supported stabilizer labels for the two nine-site graphs. For the qubit theorem it checks the extremal splits, the counts for losses of one through four qubits, the minors on all six-qubit cuts and four choices of relative moduli. The [output](../local-tests.txt) lists the results. The eleven-site graph in the JavaScript program serves as a comparison.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node verify-109.cjs

- [verify-109.cjs](verify-109.cjs) has a [captured transcript](verify-109.cjs.stdout.txt).

The graph examples give an ordinary qutrit witness and a strong dimension-four witness. General strong resistance on nine qutrits is undecided here.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
