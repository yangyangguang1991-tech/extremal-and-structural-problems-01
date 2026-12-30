# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

Five coincident positive Schmidt amplitudes suffice at rank eight in arbitrary qubit registers. All physical optimizers form one local Clifford orbit.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 197-check.cjs
    node 200-check.cjs
    node 201-check.cjs
    node 202-check.cjs
    node 203-check.cjs
    node 204-check.cjs
    python -B outer.py
    node 205-check.cjs
    python -B 205-independent.py
    python -B 205-cross.py

- [197-check.cjs](197-check.cjs) must match [197-check.json](197-check.json) as parsed JSON.
- [200-check.cjs](200-check.cjs) must match [200-check.json](200-check.json) as parsed JSON.
- Inputs for 201-check.cjs include [186-frames.cjs](186-frames.cjs).
- [201-check.cjs](201-check.cjs) must match [201-check.json](201-check.json) as parsed JSON.
- [202-check.cjs](202-check.cjs) must match [202-check.json](202-check.json) as parsed JSON.
- Inputs for 203-check.cjs include [186-frames.cjs](186-frames.cjs).
- [203-check.cjs](203-check.cjs) must match [203-check.json](203-check.json) as parsed JSON.
- Inputs for 204-check.cjs include [186-frames.cjs](186-frames.cjs).
- [204-check.cjs](204-check.cjs) must match [204-check.json](204-check.json) as parsed JSON.
- [outer.py](outer.py) has a [captured transcript](outer.py.stdout.txt).
- [205-check.cjs](205-check.cjs) must match [205-check.json](205-check.json) as parsed JSON.
- [205-independent.py](205-independent.py) must match [205-independent.json](205-independent.json) as parsed JSON.
- Inputs for 205-cross.py include [205-check.cjs](205-check.cjs), [205-independent.py](205-independent.py).
- [205-cross.py](205-cross.py) must match [205-cross.json](205-cross.json) as parsed JSON.

The proof combines the analytic subcases with eighteen endpoint comparisons. The computational step uses two exact implementations. It leaves general embeddings open.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
