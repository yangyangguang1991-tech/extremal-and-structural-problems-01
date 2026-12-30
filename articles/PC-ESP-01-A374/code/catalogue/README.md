# Seven and eight retained labels

[Paper](../../article.pdf) · [Calculations](../README.md) · [Profiles](profiles.csv) · [Files in order](manifest.json) · [Generators](../extended/README.md)

The two lists are complete up to the relabelings and reductions in Section 1. They omit joint-event positivity. A repeated label on Alice's second setting stays in the record. Every Bob threshold denotes a different reduced output. All twelve data files are local. The reader needs only Python 3.12 and its standard library.

## Obtain an inequality

Run these commands from the article directory.

    python -B code/catalogue/read.py --labels 7 --index 1
    python -B code/catalogue/read.py --labels 8 --index 22270302
    python -B code/catalogue/read.py --summary

Indices start at one for each alphabet. The first command gives the first of 63,704 inequalities. For the worked examples in Section 6.3 try index 988 with seven labels and index 81 with eight. The second gives the last of 22,270,302. The third checks the distribution of the classes over Bob profiles. The reader checks a file's length and SHA-256 after decompression before extracting a record from it.

For Alice's binary answer 1, the marginal coefficient is minus the level. The array `binary_one_bob[i][h]` multiplies the joint probability of that answer and Bob's output h at setting i. The array `label_bob[j][i][h]` multiplies the joint probability of label j on Alice's second measurement and the same Bob event. Array indices start at zero. Other coefficients vanish. Sum these terms to obtain a slack bounded below by zero. The field `tight_rank` uses the proved facet formula.

For example, evaluate a deterministic word by taking the row for Alice's label, looking up one entry at each Bob setting and adding those entries. If her binary answer is 1, also add the selected thresholds and subtract the level. Each setting contributes a nonnegative positive part after applying the common row-sum identity.

## Verify the data

    python -B code/check.py --only records
    python -B code/check.py --only orbits
    python -B code/catalogue/examples.py
    python -B code/catalogue/partitions.py

The first command compiles [records.cpp](records.cpp), decodes every record, checks the level, primitive normalization, complete-row rank over the field with 257 elements, gaps and strict key order, then reconciles every column of the profile table. A class with both a gap and a repeated label contributes to both columns and to the intersection column. Word counts include label occurrences.

The second command additionally compiles [check-streams.cpp](check-streams.cpp). It independently minimizes each record over all permitted relabelings, including simultaneous reflection, and checks the absence of orbit duplicates. It needs several gigabytes of free space and a 64-bit C++17 toolchain. The last two commands test the reference-gauge coefficients on the first and last representatives of every profile and count the partition orbits by the fixed-point formula. They do not require a compiler.

## Regenerate and compare

The [search guide](../extended/README.md) explains the long calculation, stage selection and resource requirements. The commands below use GCC in a POSIX shell, starting from the article directory with a fresh scratch directory. Clang can be substituted. In Windows PowerShell use the executable names with the .exe extension. The generation directory must survive until the comparison ends.

    mkdir scratch
    python -B code/extended/generate.py --out scratch/generated --cxx g++
    g++ -O3 -std=c++17 code/catalogue/records.cpp -o scratch/records
    g++ -O3 -std=c++17 code/catalogue/check-streams.cpp -o scratch/compare
    python -B code/catalogue/read.py --verify scratch/records --expand scratch/reference
    for i in 1 2 3 4 5 6 7 8 9 10 11 12; do
        stem=$(printf '%02d' "$i")
        scratch/compare "$i" "scratch/reference/$stem.bin" scratch/generated || exit 1
    done

The comparison converts each generated stream to canonical keys and compares the two sorted sets exactly. It also works on individual files. For example, the index for profile (2,2,2,2,5) is 6. Omitting the generated directory checks the reference by itself. The generator compares native file digests separately. Validity and uniqueness of the stored representatives alone do not establish completeness.

## File specification

Concatenate files for one alphabet in [manifest order](manifest.json). Each file is XZ compressed and then Base64 encoded with line breaks. Its manifest length and digest refer to the decompressed bytes. Each block of the decompressed file contains the following fields.

1. Two unsigned bytes for the active setting count m and the common level k.
2. One unsigned byte for each arity b, then b minus one positive thresholds for each setting. Zero is implicit. Let s be the sum of the arities minus m.
3. An unsigned 32-bit little-endian record count.
4. The rows of each record, in lexicographic order with multiplicity. If s is less than the number v of labels, store the v by m coordinates as unsigned bytes in row-major order. If s equals v, all rows are complete. Store each row by its zero-based mixed-radix index in the product of the threshold lists, last coordinate fastest. The product has at most 256 elements.

Within a file, sort by the explicit key consisting of fields 1 and 2 followed by the full row-major coordinates, all as unsigned bytes. The expanded files store these keys consecutively without record counts. In the standard orientation the arities are nondecreasing and lists of equal length are sorted. Among equal lists and under simultaneous reflection retain the least full key. Each file occupies a disjoint set of profiles. A file boundary is part of the indexing convention.
