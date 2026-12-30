# Reproduction

## Additional calculation

Run the following commands from this directory in a Python environment with assertions enabled.

    python -m pip install -r independent-requirements.txt
    python -B independent-266.py

Compare standard output with [independent-output.txt](independent-output.txt) after normalizing line endings.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

The exact one-pole supremum is strictly above one in ambient dimensions above four. Integer enclosures through ambient dimension thirteen have width one billionth.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 152D-verify.cjs
    node pole-bracket.cjs

- [152D-verify.cjs](152D-verify.cjs) has a [captured transcript](152D-verify.cjs.stdout.txt).
- [pole-bracket.cjs](pole-bracket.cjs) has a [captured transcript](pole-bracket.cjs.stdout.txt).

Only one boundary inequality is imposed in the variational relaxation. Sharpness there does not imply geometric realizability.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
