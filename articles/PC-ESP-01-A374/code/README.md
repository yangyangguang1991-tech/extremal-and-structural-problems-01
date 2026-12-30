# Reconstructing one-sided facet catalogues

[Article](../README.md) · [Proof](../article.pdf) · [Inputs](inputs.sha256) · [Reference output](results.txt)

From the article folder, run the following commands with 64-bit Python 3.12 and assertions enabled. Only the Python standard library is used. For the exhaustive searches install Node.js 24 and a C++17 compiler such as GCC, Clang or MSVC. On Windows a Visual Studio x64 developer command prompt supplies the compiler environment. Run in a fresh copy when generating optional streams.

    python -B code/check.py --integrity
    python -B code/check.py
    python -B code/check.py --enumerate --binary-cpp

The first command checks hashes. The second checks the theorem and the appendix tables against the mixed census, reconstructs scores and ranks, tests the small catalogues and their physical orbits, reconstructs Alice copies, checks the mixed examples and extrema, searches every two-setting case and reconciles stored rigid histograms. It does not enumerate the large catalogues. The third command adds the searches for (2,v) through six labels, (3,3) and (3,4), and checks every stored seven-label and eight-label record. For independent regeneration of the larger threshold lists use the separate driver below. All run locally. The original inputs and the article are read only. Standard output is compared after LF normalization. Avoid converting line endings in the distributed input files.

## Seven and eight labels

Read the [file specification and examples](catalogue/README.md). The [profile table](catalogue/profiles.csv) lists the numbers of classes, classes with copies, classes with gaps, their intersection with classes with copies, deterministic words and tight words. The [generator guide](extended/README.md) explains how to regenerate both catalogues independently, including dependencies for separate stages. Use a fresh scratch directory for those searches.

    python -B code/catalogue/read.py --labels 7 --index 63704
    python -B code/catalogue/read.py --labels 8 --index 1
    python -B code/check.py --only records
    python -B code/check.py --only orbits
    python -B code/extended/generate.py --out scratch/generated --cxx g++

The last command requires a compiler supporting the listed extensions. On Windows, Clang with the Visual Studio development environment is one option. The generation driver checks the native streams. The independent [comparison procedure](catalogue/README.md#regenerate-and-compare) compares the actual orbits of regenerated and stored inequalities. These are longer computations than the default checks.

## Running the searches separately

The commands below are alternatives to a single long run. The same driver compiles and runs each program in a temporary copy. Run the dictionary check before the searches that use it. The supplied dictionary is deterministic. Counts are compared after generation.

| Argument to code/check.py | Calculation |
| --- | --- |
| --only binary | For two through six labels generate the threshold planes by signed minors and by bounded enumeration. Compare complete, lifted and independently enumerated keys, then regenerate the coefficient tensors. |
| --only ternary | Run the JavaScript and Python searches and compare all 114 representatives with the reference atlas. |
| --only grids | Regenerate the grid and anchor dictionaries. |
| --only three | Generate 70,239 three-setting representatives. Recover their coefficients and check all profiles. |
| --only rigid | Construct the seven-setting catalogue and all rigid profiles for three through six settings. The 24 rigid triples are also in the three-setting list. |
| --only plane | Count all cases with exactly one plane and otherwise rigid spaces for four to six settings. |
| --only four | Compute the profiles 1122, 1222 and 11122, including punctures. |
| --only higher | Compute 1113, 1114, 1123 and 11113, including punctures. |

For two through six labels the full run also reconstructs the 153 threshold planes and 34,292 label multisets by the independent Python scan. The number of label multisets is prior to the final quotient by residual symmetries. No historical archives are needed. For record streams and individual coefficient recovery, change to the code directory and follow these guides.

- [Rigid families](RECONSTRUCTION.md)
- [Projection, three settings and higher dimensions](PROJECTION.md)
- [One plane](ONE-PLANE.md)
- [Multiple planes](MULTIPLE-PLANES.md)

## From the census to the paper

The mixed-alphabet theorem groups classes by the number of active Bob settings. The first appendix table also reports the largest single arity, largest sum of arities and number of distinct sorted arity profiles at each setting count. The next two tables split the counts by local dimensions and by the number of missing Alice responses.

The verifier reads these tables directly from [the manuscript](../paper.tex). It groups the [joint census](data/arity-dimension-census.csv) by the same keys and checks every row, including the distinct-label column. A zero in Alice_distinct marks a class with a repeated Alice label. Only positive counts appear in the file.

To reproduce the counts from the underlying constructions, run the exhaustive command above. A successful table comparison checks transcription and aggregation. It cannot detect an omitted family that is missing from both the paper and the data. Section 5 gives the case partition and the mathematical argument for its completeness.

## Reading the data

For an Alice response (i,j), use the feature vector beginning with 1 followed by the indicators of nonzero i in order and then the indicators of nonzero j in order. Bob's feature vector begins with 1 and lists indicators of all nonzero outputs in setting order. For either party a zero response contributes no indicator. A deterministic slack is the sum of the entries of the coefficient matrix selected by the two feature vectors.

- [Binary threshold file](data/coefficients.json) uses Alice features as the outer index and Bob features as the inner index of coeff. The [profile table](data/profile_counts.json) reports the distribution by v.
- [Ternary file](data/facets.json) uses the opposite storage order for coefficients. The same Bob-major convention applies to [mixed copies](data/copies.json) and [extremal witnesses](data/attainment.json). The [ternary profile table](data/profile-counts.json) and [coefficient crosswalk](data/crosswalk.json) are derived by the search.
- [Mixed census](data/arity-dimension-census.csv) gives positive class counts only. Dimensions and arities are sorted separately. They do not specify a pairing of dimensions with arities.
- [Two-setting keys](data/pairs.txt) and [three-setting keys](data/triples.txt) use one-based line numbers. To read the first key from each catalogue, run the following commands from the article directory.

    python -B code/decode.py code/data/pairs.txt --record 1
    python -B code/decode.py code/data/triples.txt --record 1

All other large mixed-alphabet lists are provided as finite generators with decoders. Their optional streams may require several gigabytes of scratch space. Generating only the histograms avoids storing those streams. The separate reconstructions of repeated labels and attained bounds test overlapping classes and must not be added to the totals.

## Data attribution

The file [titov-atlas.json](ternary/titov-atlas.json) reproduces [Denis Titov’s integer atlas](https://github.com/DTitovAI/physics-commons-research/blob/bda27109042b4fd50c9e2fd9e7630362b4898d39/pc-863-two-ternary-facets/atlas.json) unchanged. Copyright 2026 Denis Titov. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) applies to this file. See the [original license statement](https://github.com/DTitovAI/physics-commons-research/blob/bda27109042b4fd50c9e2fd9e7630362b4898d39/README.md#credit-and-licenses).

## Additional exact calculation

The [direct rank calculation](../supplement/direct.py) reads the two-setting and three-setting streams independently of the generator. It constructs linear constraints in probability coordinates, solves them by integer elimination, orients each solution by its slack signs, and checks the missing responses and relabeling orbits. Counts of tight words use products of the numbers of minimizing answers. These tests verify the supplied records. The search argument is also needed for completeness.

Run from the article directory with the Python standard library and assertions enabled.

    python -B supplement/direct.py

## Comparisons with earlier catalogues

The default command includes two local checks. Run them separately from the article directory with the following commands.

    python -B code/scope.py
    python -B code/mixed_prior.py

The first reconciles the nine totals and the overlap with the binary separating circuits. The second computes the effective alphabets of the 450 lifts, checks the two-setting duplication orbits and reconstructs the aggregate counts for three and four binary settings with four outcomes on each Alice measurement. The latter check uses 36 four-setting masks printed in the script. It verifies their ranks and distinct orbits. Exhaustion of that list also uses the independent profile counts in the main search. Comparisons with published totals test the specified conventions. They do not establish coefficient equality for an entire external list.
