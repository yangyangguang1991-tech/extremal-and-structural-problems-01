# Two small alphabets for order-three Armstrong codes and the loss of two particles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A197

The maximum lengths for three and four symbols are seven and ten. We give three finite searches for the two exclusions and derive the corresponding pure-state dimension bounds, including the case of genuine multipartite entanglement.

[Y. M. Chee, H. Zhang and X. Zhang, Proposition 6 and Theorem 3](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=4) give $f(3,3)=7$, the interval $10\le f(4,3)\le11$ and the value $3q-1$ for $q\ge5$ outside the possible exceptions $14,16,20$. These are the comparison results used here. We make no priority claim for the remaining cases.

## A reduction for pure states

Let $m\ge1$, $N\ge2m+4$ and suppose each local dimension is at most $q$. Both forms of resistance require full separability after any $m+1$ losses. Ordinary resistance requires entanglement after any $m$ losses. Strong resistance requires genuine multipartite entanglement initially and after any $m$ losses, excluding convex mixtures of pure states that factor across possibly different cuts. See [Zhang et al., Definition 2, p. 3](https://arxiv.org/pdf/2505.06567#page=3).

A row is a tensor product of local unit vectors. Call a site an agreement of two rows when their local inner product is nonzero. This convention permits arbitrary rays. In a fixed orthonormal alphabet it reduces to equality of symbols.

**Claim.** Ordinary resistance of a pure state is equivalent to a normalized sum of rows with nonzero coefficients in which each pair has at most $m$ agreements and every $m$-set occurs as an agreement set. When $N>3m$ these same conditions imply strong resistance.

### Recovering the rows

Put $s=m+1$ and write $P(C)=\operatorname{tr}(\rho_C^2)$. Every marginal of size at most $N-s$ is fully separable. In a finite product decomposition on $B$ with positive probabilities $p_j$ and local factors $u_{ij}$ we have, for $C\subseteq B$,
$$
P(C)=\sum_{j,k}p_jp_k\prod_{i\in C}|\langle u_{ij},u_{ik}\rangle|^2.
$$
Deleting sites cannot decrease this expression. Complementary purities agree by purity of the full state. Disjoint $s$-sets thus have equal purity, since each lies in the complement of the other. Two $s$-sets differing by one exchange admit a common disjoint $s$-set. Exchanges connect all $s$-sets. By inclusion, purity is constant on all sizes from $s$ to $N-s$.

Take $|B|=s+1$. Merge identical rays in a product decomposition of $\rho_B$. Distinct rows must be orthogonal at two or more sites. Indeed, deleting a unique orthogonal site would increase that pair's contribution strictly. If no site were orthogonal, deleting a site with overlap of modulus less than one would do the same. All terms are monotone. Consequently the listed product vectors $b_j$ are orthonormal. Their span contains no further product rays. In a superposition each one-site marginal is a mixture with weights equal to squared coefficient moduli, because deletion of that site leaves orthogonal rows. Two nonzero coefficients force some such marginal to be mixed.

Use the Schmidt expansion $\sum_j\sqrt{p_j}\,b_j\otimes a_j$. Contracting with the $b_j$ gives orthonormal partners even for repeated eigenvalues. For $i\notin B$, the marginal on $B\cup\{i\}$ is fully separable since $s+2\le N-s$. Every positive term of a product decomposition restricts on $B$ to a ray in the support of $\rho_B$, as follows by testing vectors in its kernel. Only the $b_j$ qualify. The enlarged marginal is therefore block diagonal with blocks $p_j\rho_{j,i}$, where $\rho_{j,i}$ is the one-site reduction of $a_j$. Constant purity gives
$$
\sum_j p_j^2\operatorname{tr}(\rho_{j,i}^2)=\sum_jp_j^2.
$$
Every $\rho_{j,i}$ is pure. Factoring off one site at a time makes each $a_j$ a product.

On the complementary side the same deletion test now gives two orthogonal sites for every pair. Exchange one site across the cut. At least one orthogonal site per pair remains on each side, so the new marginals are still the row mixtures. Both sides have size at least $s+1$. Equality on deletion again gives two orthogonal sites on each side. Iteration reaches every $(s+1)$-set. A pair with $s$ agreements would violate the conclusion on a set containing those sites.

### Detecting entanglement

Loss of $s$ sites kills every off-diagonal term. On losing an $m$-set $M$, a pair survives precisely when its agreement set equals $M$. If there is no such pair, the marginal is fully separable. Otherwise the surviving rows of this pair are orthogonal at every retained site and their matrix element is nonzero. All restricted rows remain pairwise orthogonal on at least $N-2m$ sites. As above, their span contains only the listed product rays, so a fully separable mixture cannot have that matrix element.

For $N>3m$, the larger side of every cut after loss has more than $m$ sites. All row restrictions on that side are orthonormal. A pure vector in the support that is product across the cut cannot have both witness coefficients nonzero. Projection on those two larger-side rows would produce collinear nonzero vectors on the smaller side, whereas the two restrictions there are orthogonal. Every positive term of a biseparable mixture lies in the support, so such a mixture would give zero in the witness position. For the full pure state choose an agreement set avoiding a specified smaller-side site and use the same projections. This proves the claim.

## Counting agreements

With $R$ rows, a pair can witness only one $m$-set. At a fixed site join two vertices when their vectors are orthogonal. No clique has more than $q$ vertices. By Turan's theorem the fewest nonedges occur in a balanced complete $q$-partite graph, with equality only for such a graph. The sum of squared part sizes is at least $R^2/q$, so the number of nonedges is at least $R(R-q)/(2q)$. Summing over sites yields
$$
\binom R2\ge\binom Nm,\qquad N(R-q)\le mq(R-1),\qquad
q\ge\frac{NR}{N-m+mR}.
$$
The last fraction increases with $R$. Also $R\le q^{m+1}$, since any $m+1$ columns already give orthogonal rows. These estimates apply directly to classical arrays by using basis vectors.

For $m=2$ we get $R\ge N$ and $q\ge N^2/(3N-2)>N/3$. For a classical array the two agreement requirements define a $(q,3,N)$-Armstrong code. Its maximum length is denoted by $f(q,3)$. Deleting columns while retaining at least three preserves distinct rows and all required witnesses.

## The boundary and a design on triples

At $N=3q-1$ the inequality $(N-2q)R\le q(N-2)$ gives $3q-1\le R\le3q$ for $q\ge2$. If $R=3q-1$, a balanced column has one pair and $q-1$ triples, giving $3q-2$ nonedges. If $R=3q$, there are $q$ triples and $3q$ nonedges. In either case the sum of the minima equals $2\binom R2$. Equality holds at every site, and every row pair agrees exactly twice. The $q$ parts span mutually orthogonal nonzero subspaces in dimension at most $q$. Each is a single ray, so a classical alphabet gives the very same agreements.

When $R=N$, each row has $2(R-1)$ partners counted with multiplicity over $R$ columns. Thus it occurs in a pair exactly twice. Add the same new row to the unique pair in each column. Every old row agrees with the new one twice, and all column witnesses remain.

Equivalently, on $v=3q$ points we need $v-1$ partitions into triples. Each point pair must occur together in exactly two partitions and every two partitions must have a common point pair. The converse follows by labeling the triples separately in each column. [Chee, Zhang and Zhang, p. 814, Proposition 2](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=3) call this an extorthogonal double cover (extODC) and derive the corresponding code. The classical count also applies below the pure-state threshold.

## Excluding the nine- and twelve-point designs

A partition $P$ consists of $v$ within-triple edges. Write $w(P,Q)$ for the number it shares with $Q$. Every edge needs just one more occurrence, so
$$
\sum_{Q\ne P}w(P,Q)=v,\qquad \sum_{Q\ne P}(w(P,Q)-1)=2.
$$
The maximum intersection $c$ is therefore two or three. Start with any pair attaining $c$. Relabel the points so that the first partition has consecutive triples. The following exhaustive search is implemented in **verify-99.cjs**.

Generate partitions by adjoining two partners to the least unused point. This produces $v!/(6^q q!)$ possibilities, namely 280 and 15,400. For the second partition form the matrix of intersection sizes between first and second triples. Row and column permutations classify the choices exactly. Any match between two matrices can be lifted to a point permutation by choosing bijections cell by cell. The program permutes columns and sorts rows, taking the minimum key. Base-four entries fit into one byte per row and the final key fits into 32 unsigned bits represented exactly as an integer in JavaScript. Edge sets use three 32-bit words, covering all 66 possible edges.

Maintain counts for the edges already used, the intersection excess of each chosen column and the candidates still compatible. Discard a candidate if it would use any edge three times, have an intersection outside $[1,c]$, or take its own excess or that of any chosen column above two. Stop if there are too few columns or if an edge cannot reach multiplicity two. Otherwise choose an edge used once with the fewest available completions and try every compatible column containing it. Every completion has exactly one such column. If no edge has count one, every edge of the chosen partitions is saturated, so a further intersecting partition is impossible. This proves completeness. Reaching $v-1$ columns would trigger an error with a witness. At that depth the total count forces every edge to have multiplicity two.

At nine points there are 18 recursive visits. At twelve points the four second-column representatives give the following counts. The last column lists visits at depths two through eight, including the root of each search. Consecutive triples of letters denote blocks.

$$
\begin{array}{c|r|r|l}
Q&c&\text{candidates}&\text{visits}\\ \hline
\mathrm{ABCDGJEHKFIL}&3&1188&1,132,11988,207738,476898,10343,0\\
\mathrm{ABDCEGFHJIKL}&2&3280&1,452,36292,606802,1023352,9840,8\\
\mathrm{ABDCEGFJKHIL}&3&928&1,88,5012,56984,86005,692,0\\
\mathrm{ABDCGJEHIFKL}&3&996&1,108,7564,95018,168498,1397,0
\end{array}
$$
The sum is 2,805,215 visits. No case reaches eleven columns. These exclusions depend on the finite computation. The orbit and branching arguments explain why the search need not assume cyclic symmetry.

## Two further implementations

The program **94-check-armstrong.js** runs two additional searches. Both use the excess formula above. Search A fixes the first partition and acts on the second by the group of order $6^q q!$ that permutes the triples and their members. It verifies the orbit sizes using stabilizers. A third column must avoid the already saturated edges and meet each of the first two in at most $4-c$ edges. When $c=2$, the first partition must meet a second partner in two edges, so place this partner third. Quotient these third choices by the common stabilizer. The numbers of third choices after reduction are $8,0$ at nine points and $7,195,120,24$ in the four cases above.

Search A can branch on an uncovered edge as well as a singly covered one. When it tries the next candidate containing the pivot, it excludes earlier candidates containing that pivot from the descendants. Every completion has a first new candidate containing this edge, so it survives on that branch. With recursion beginning at depth three, the four twelve-point counts are $36609,252178,212156,61546$. No search path reaches depth eight.

Search B generates restricted growth strings, using only previous symbols or the next new symbol and never exceeding three occurrences per symbol. It uses the matrix classification but keeps all third choices. An old column must have at least as many unsaturated edges as future columns, because each such edge can serve only one more column. At equality only single intersections are possible. Branching on a singly used edge gives 18 visits at nine points and 10,862,426 at twelve. The maximum depth in the latter case is eight. These runs share a mathematical reduction and give computational cross-checks.

## Short positive certificates

For $q=3$ take $x,t\in\mathbf F_7$ and entry $(x-t)^3$ in row $x$, column $t$. Only $0,1,6$ occur. Two rows $x\ne y$ agree exactly at $2y-x$ and $2x-y$, by the two nontrivial cube roots of unity. This transformation of ordered pairs is invertible modulo seven and commutes with exchange, so all unordered column pairs occur.

For $q=4$ take the ten translates modulo ten of the partition
$$
\{0,1,3,5\},\quad\{2,9\},\quad\{4,8\},\quad\{6,7\}.
$$
Among the nine edges each circular distance from one to four occurs twice and distance five occurs once. The antipodal edge has a stabilizer of size two, so every edge occurs twice after development. Comparing the base with each shift from one through five gives one common edge in each case. Negating a shift preserves the count. Together with the exclusions this proves $f(3,3)=7$ and $f(4,3)=10$.

## Consequence for dimension

For eight sites, a three-dimensional solution would give the excluded nine-point design. The ten-column code on four symbols supplies the upper bound after two columns are removed. At eleven sites the twelve-point exclusion rules out dimension four. The fourteen-column code on five symbols from the cited Theorem 3 supplies the upper bound by deleting three columns. Equal positive amplitudes on the retained basis rows suffice. Embedding lower-dimensional states preserves both separability and its failure, so the minima are respectively four and five.

Run **node 94-check-armstrong.js** and **node verify-99.cjs**. The saved outputs record all representative choices and search depths. Search B and the matrix search differ in their filters. Their visit counts need not coincide.

For the full parameter formula see the [classification in PC-ESP-01-A196](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A196/paper.md). The searches above are included locally so that the two small cases can be checked independently.
