# Reproduction

## Additional calculation

The output of [kernel-arb.py](kernel-arb.py) is also archived as [independent-output.txt](independent-output.txt). Use the command and dependencies below. The two copies contain identical bytes.

## Main calculation

[Paper](../paper.md)  /  [Article record](../README.md)

For every exponent above two the normalized constant is strictly below p/2 at every finite height and tends to p/2. The Hilbert case has equality at every height.

Run in a fresh Python 3.11 environment from this directory. Installation requires a package index or a local wheel. The proof calculations run offline.

    python -m pip install -r requirements.txt
    node 149A-projection.cjs
    node 149A-sinc.cjs
    python -B edge-scalars.py
    node 149B-verify.cjs
    python -B kernel-arb.py

- [149A-projection.cjs](149A-projection.cjs) has a [captured transcript](149A-projection.cjs.stdout.txt).
- [149A-sinc.cjs](149A-sinc.cjs) has a [captured transcript](149A-sinc.cjs.stdout.txt).
- [edge-scalars.py](edge-scalars.py) has a [captured transcript](edge-scalars.py.stdout.txt).
- Inputs for 149B-verify.cjs include [149B-kernels.json](149B-kernels.json).
- [149B-verify.cjs](149B-verify.cjs) has a [captured transcript](149B-verify.cjs.stdout.txt).
- The [ball calculation](kernel-arb.py) reads the [rational kernels](149B-kernels.json). Install the [pinned dependency](requirements.txt) in your isolated Python 3.11 environment.
- [kernel-arb.py](kernel-arb.py) has a [captured transcript](kernel-arb.py.stdout.txt).

This is the upper branch of Conjecture 9.3. The argument includes the neighboring estimates and shares their certificates.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
