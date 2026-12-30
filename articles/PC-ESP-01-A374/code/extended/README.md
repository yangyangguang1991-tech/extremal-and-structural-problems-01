# Rebuilding the two binary-first catalogues

This directory generates the reduced nontrivial facet classes for a distinguished party with output counts (2,7) or (2,8). All labels of its second measurement are retained, including repeated scores. Inactive Bob settings and equivalent Bob outputs are removed. The calculation concerns the local polytope. No quantum or no-signalling optimum is inferred.

The searches start from the two output counts. They read no published list of representatives. The file `reference.json` supplies expected SHA-256 digests and sizes for comparison after generation. Counts in that file refer to individual records in each stream. The plane and weight streams are intermediate results.

## Running the searches

Use a 64-bit system, Python 3.10 or newer with assertions enabled, Node.js 18 or newer, and a recent GCC or Clang C++17 compiler with 128-bit integer and bit-count builtins. The scripts use the standard libraries alone. On Windows, use the x64 developer command prompt with the Visual C++ libraries and Clang installed, then add `--cxx clang++` to the commands. The default compiler is `g++`. The compiler and Node.js commands may also be full paths.

From this directory, run the following commands. Use a dedicated output path. A fresh run replaces files for the selected searches. The first command is a short check requiring only Python.

```sh
python generate.py --out work --stage 22225
python generate.py --out work --resume
python generate.py --out work --verify
```

Omit `--resume` for a fresh regeneration. Use `--stage` repeatedly to select several cases. Dependencies are included automatically. Allow several hours for a full run, at least 2 GB of free disk space and several GB of available RAM. The running time depends strongly on processor speed. Compile diagnostics, timing information and generated intermediate files remain in the working directory. Any nonzero process exit or disagreement with a reference digest stops the driver.

## Exhaustive case split

Write $m$ for the number of active Bob settings and $s=\sum_i(q_i-1)$ for the excess, where $q_i$ is the reduced arity. Digit strings in the stage column list the arities, in increasing order.

| Alice | Stage | Scope | Output | Classes |
| --- | --- | --- | --- | ---: |
| (2,7) | `seven-low` | All settings, excess at most 6 | `lower.retained.keys` | 8,599 |
| (2,7) | `seven-full` | Excess 7 with at least one nonbinary setting | `mixed.keys` | 39,180 |
| (2,7) | `seven-full` | Seven binary settings | `binary.keys` | 15,925 |
| (2,8) | `eight-low` | At most four settings, all excesses | `low-retained-v8.txt` | 41,744 |
| (2,8) | `extend-five` | Five settings, excess at most 7 | `extend-five.keys` | 275,392 |
| (2,8) | `extend-six` | Six settings, excess at most 7 | `extend-six.keys` | 980,324 |
| (2,8) | `extend-seven` | Seven binary settings | `extend-seven.keys` | 794,112 |
| (2,8) | `22225` | Four binary and one five-output setting | `four-five.keys` | 1,427 |
| (2,8) | `22234` | Three binary, one ternary and one four-output setting | `ternary-four.keys` | 184,236 |
| (2,8) | `22333` | Two binary and three ternary settings | `three-ternary.bin` | 618,428 |
| (2,8) | `222224` | Five binary and one four-output setting | `five-four.keys` | 325,106 |
| (2,8) | `222233` | Four binary and two ternary settings | `two-ternary.bin` | 4,930,017 |
| (2,8) | `2222223` | Six binary and one ternary setting | `six-binary.bin` | 9,565,789 |
| (2,8) | `22222222` | Eight binary settings | `eight-basis.keys` | 4,553,727 |

The disjoint totals are 63,704 and 22,270,302. Only the final streams in this table contribute to those totals.

## Why the searches terminate

The threshold criterion in the article gives $2\le s\le v$ for $v$ retained labels. Each plane has $s$ independent complete rows. Every other label is either a complete row or a row with a single internal gap. The missing score is forced by the common sum $k$. Equivalence permits permutations of rows and settings and simultaneous reflection in all thresholds. After a plane is fixed, only its stabilizer acts on its legal rows.

* **Small products.** For the first and fourth rows of the table the product grid has at most 64 and 81 points respectively. On a positive plane distinct complete rows form an antichain in coordinatewise order. The C++ routines enumerate all antichains of size $s$, recover the primitive positive normal by signed cofactors and remove equivalent planes. Support enumeration and positive multiplicities recover all retained labels of full complete rank.
* **Excess seven with seven labels.** Replace each setting by the successive threshold increments. Level indicators become nested binary columns through a triangular change of basis. Conversely every partition of the columns into inclusion chains gives one candidate grouping. Full rank precludes ties within a chain. The binary search tries each primitive sorted positive weight vector and each relevant level, selects independent seven-subsets up to equal-weight exchanges and possible global reflection, and enumerates the chain partitions.
* **Extending the seven-label catalogue.** For $s\le 7$, a basis in an eight-label record omits at least one row. Deleting such a row leaves a retained seven-label record with the same plane. The extension adds every legal row, including a copy of an existing row, and takes orbits under the plane stabilizer. This proves coverage even if there are several possible deletions.
* **Binary levels.** For $s=v$, the increment matrix $B$ is square and nonsingular because $Ba=k\mathbf{1}$ with $k>0$. The binary determinant bound $H_r=\lfloor(r+1)^{(r+1)/2}/2^r\rfloor$ follows by bordering and applying Hadamard's inequality. Replacing a column by ones and then subtracting a reference row bounds each primitive weight by $H_{v-1}$. The determinants of the matrix and its complement bound $k$ and $\sum_i a_i-k$ by $H_v$. These bounds are 14 and 32 at seven labels, 32 and 76 at eight. The eight-binary search discards a prefix of selected rows only if it is dependent or a group element produces a smaller sorted prefix. That element also improves any completion, since the smallest rows of the transformed completion cannot exceed the transformed prefix.
* **One nonbinary setting.** For $d=4,5,6$ binary settings, select the binary subset-sum levels occupied by the remaining setting. Every level must occur. Subtracting a reference row within each level leaves binary differences of rank $d-1$. Signed cofactors of independent differences determine the primitive binary weights. The determinant bound for entries in $[-1,1]$ follows by separate affinity and Hadamard's inequality at sign matrices. Their determinants are multiples of $2^{d-2}$, giving cutoffs 4, 16 and 48. The remaining thresholds follow from the selected levels.
* **Ternary and four-output settings.** For profile 22234 place each complete row on the edge joining its two nonbinary levels. The graph must be connected, since disconnected components give extra relations. Subtract tree paths from the remaining edges. The resulting cycle differences have rank two and entries between $-3$ and $3$. Their two-by-two minors bound the primitive binary weights by 18. Two ternary levels joined through a common four-output level differ by a difference of binary subset sums. Connectivity therefore generates the entire ternary list from zero in at most two edges of this projected graph. The zero level on the other side then fixes a candidate sum. Enumerate all compatible four-output level lists and test every eight-row basis.
* **Two or three ternary settings with all other settings binary.** Represent each setting by an unordered partition of the eight row indices. Remove the reference row by using its block as the zero indicator. This leaves seven rows and eight columns. The matrix must have rank seven, with a unique relation whose coefficients within each setting are distinct and nonzero. Conversely, translating each block's values to minimum zero recovers the threshold normal, up to reversal. Repeated partitions are impossible because they force a relation supported on only two blocks of settings. The searches quotient the ternary partitions first and then the binary partitions by the residual stabilizer. All relevant seven-by-seven binary minors have absolute value at most 32. Computation modulo 257 allows exact zero and equality tests and recovery of signed minors by centering after determinant scaling.

## Native stream formats

For text keys, one line contains the integers

```text
m k   r1 t11 ... t1r1   ...   rm tm1 ... tmrm   v   row1 ... rowv
```

Here $r_i=q_i-1$. The zero threshold in each list is implicit. Every row consists of its $m$ scores. Row multiplicities are significant. The text key format uses a trailing space before LF. Text stream digests normalize CRLF to LF. No line-ending conversion applies to binary data.

* `three-ternary.bin` stores the same integers as unsigned bytes, 56 bytes per record.
* `two-ternary.bin` stores six-byte unsigned integers in little-endian order. The low 28 bits contain four seven-bit binary partition indices, most significant index first. The remaining bits give the zero-based orbit index of the unordered ternary pair. Partitions are ordered by lexicographic restricted-growth strings on eight positions, starting at zero. Pairs use their lexicographically least representative, sorted lexicographically. To decode a stream, feed the file as binary standard input to the compiled `two-ternary` executable with the argument `decode`. It writes one text key per line, recovering the relation by exact integer minors.
* `six-binary.bin` starts with the nine ASCII bytes `CUBEMASK1`. Each plane block holds six unsigned one-byte weights, then $k,t_1,t_2$ as unsigned two-byte integers and a count as an unsigned eight-byte integer. That many unsigned eight-byte masks follow. All multibyte fields are little-endian. A bit set at position $j$ selects the six-bit word encoding $j$, most significant bit first. Multiply componentwise by the weights and append the deficit from $k$ as the ternary score. Read blocks to end of file.
* `eight-basis.keys` is text. Each `P` line gives a plane index, $k$, eight weights and the complete layer size. Each following 16-digit hexadecimal line encodes eight rows, one byte per row from left to right. Read a row most significant bit first and multiply componentwise by the weights. A `C` line ends the block with the index and the number of emitted bases.

The native formats encode the same mathematical objects using different search orders. A comparison against another serialization must identify the same setting permutations, row order and simultaneous reflection before comparing representatives.
