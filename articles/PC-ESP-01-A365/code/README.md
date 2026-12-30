# Reproduction

[Paper](../paper.md)  /  [Article record](../README.md)

At odd multiples of three from 4096 onwards, a suitable conjugate under the positive budget has at most three odd parts. Each occurs above one sixth of the modulus.

Run the commands from this directory. Use Python 3.11 or 3.12 for Python files and Node.js 24.12.0 for JavaScript files. Additional runtime and dependency requirements, where applicable, appear below.

    node 176-check.cjs
    node 176-interval.cjs '[["classes",43,16,1100,470,972,15],["classes",19,7,470,370,972,15],["classes",2,4,370,263,972,15],["classes",2,3,263,247,972,15],["hole",2,3,247,0,982,15]]'
    node 177-probe.cjs '[["classes",113,26,1200,670,972,3],["classes",43,13,670,560,972,3],["classes",19,8,560,478,972,3],["classes",13,6,478,430,977,3],["classes",7,5,430,374,977,3],["rank",5,5,374,343,977,3],[[7,13,17,19,22],5,5,374,0,977,3],[[11,13,14,17,19],5,5,374,0,977,3],[[7,11,13,17,77],5,5,374,0,977,3],[[7,11,17,19,49],5,5,374,0,977,3],["rank",2,4,343,287,977,3],[[5,7,11,25],2,4,343,0,977,3],[[5,11,13,14],2,4,343,0,977,3],[[7,10,11,13],2,4,343,0,977,3]]'
    node 177-joint.cjs
    node 177-max.cjs '[["four",2,3,287,0,985,3],["sink",2,3,287,0,985,3]]'
    node 177-check.cjs
    node 177-max-check.cjs
    python -B signed-prices.py

- Inputs for 176-check.cjs include [176-fifteen.json](176-fifteen.json).
- [176-check.cjs](176-check.cjs) must match [176-check.json](176-check.json) as parsed JSON.
- [Standard error](176-interval.cjs.stderr.txt) for 176-interval.cjs.
- [176-interval.cjs](176-interval.cjs) must match [176-fifteen.json](176-fifteen.json) as parsed JSON.
- [Standard error](177-probe.cjs.stderr.txt) for 177-probe.cjs.
- [177-probe.cjs](177-probe.cjs) must match [177-rank.json](177-rank.json) as parsed JSON.
- [Standard error](177-joint.cjs.stderr.txt) for 177-joint.cjs.
- [177-joint.cjs](177-joint.cjs) must match [177-joint.json](177-joint.json) as parsed JSON.
- [Standard error](177-max.cjs.stderr.txt) for 177-max.cjs.
- [177-max.cjs](177-max.cjs) must match [177-max.json](177-max.json) as parsed JSON.
- Inputs for 177-check.cjs include [177-joint.json](177-joint.json), [177-max.json](177-max.json), [177-rank.json](177-rank.json).
- [177-check.cjs](177-check.cjs) must match [177-check.json](177-check.json) as parsed JSON.
- Inputs for 177-max-check.cjs include [177-max.json](177-max.json).
- [177-max-check.cjs](177-max-check.cjs) must match [177-max-check.json](177-max-check.json) as parsed JSON.
- The signed-row price check reads [both parity subdivisions](177-joint.json).
- [signed-prices.py](signed-prices.py) has a [captured transcript](signed-prices.py.stdout.txt).

The choice of conjugate, including the possible negative sign, is essential.

A saved transcript is an observation from a run. A transcript match tests repeatability. The proof states which finite identities carry mathematical weight.
