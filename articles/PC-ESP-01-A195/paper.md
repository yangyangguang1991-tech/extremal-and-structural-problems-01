# Minimum local dimension under two losses and Armstrong codes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A195

For $N=3q-1\ge8$, a two-loss resistant pure state of local dimension $q$ exists exactly when the corresponding design on $3q$ points exists. This criterion allows arbitrary local rays. We determine the common minimum dimension for ordinary and strong resistance for every $N\ge8$ and give all blocks for $N=59$.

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

[Chee, Zhang and Zhang, Theorem 3 and Proposition 6, p. 815](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=4) give $f(3,3)=7$, $10\le f(4,3)\le11$ and $f(q,3)=3q-1$ for $q\ge5$ outside the possible exceptions $14,16,20$. We make no priority claim for the remaining cases.

## An explicit construction for 20 symbols

A group-divisible design with block size four and type $2^{21}17^1$ exists by [Abel et al., Lemma 3.3, p. 4](https://arxiv.org/pdf/2109.11221#page=4), citing Forbes and Forbes, A. D. Forbes, and Wei and Ge. We give all its blocks below. [Proposition 5 of Chee, Zhang and Zhang, pp. 814–815](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=3) excludes $q=20$. We adapt its proof using this design.

### Four-element blocks

On points $14i+x$ with $i=0,1,2$ and $0\le x<14$ let $T$ increase $x$ by one modulo 14, preserving $i$. Reserve the 14 pairs $\{x,14+x\}$ and the seven pairs $\{28+x,35+x\}$ for $0\le x<7$ in the latter list. Use the following partition as a starter.
$$
\begin{array}{ccc}
(0,1,5)&(14,16,27)&(28,33,39)\\
(6,8,37)&(4,7,22)&(3,11,41)\\
(12,15,24)&(9,32,34)&(18,36,40)\\
(17,21,30)&(19,25,35)&(13,20,31)\\
(2,26,38)&(10,23,29)&
\end{array}
$$
Its fourteen translates are the first fourteen classes. Form a fifteenth class from all fourteen translates of $(1,23,28)$. For each $d=0,1$ form one more class by taking $T^{2j+d}$ of both $(10,38,21)$ and $(11,37,16)$ for $0\le j<7$. Keep separately the fourteen translates of $(10,16,30,31)$ and the first seven translates, starting at exponent zero, of $(0,7,16,23)$.

Here is a short finite check. Sort the points in each class of triples and obtain $0,\ldots,41$ once. In a table indexed by unordered pairs increment each pair in each reserved pair, triple or separate four-set. All 861 counts equal one. The totals from the three sources are $21,714,126$. The routine **prove_twenty** checks the individual counts before performing the extension.

Number the classes $0$ through $16$. Append $42+j$ to every triple of class $j$ and retain the 21 separate four-sets. The groups are the reserved pairs and $L=\{42,\ldots,58\}$. The appended point of a class meets each original point once. No two appended points meet. Thus the 259 blocks cover exactly the 1,554 cross-group pairs once, missing precisely the 157 within-group pairs.

### Completing the columns

Add point $\infty$. Index the columns by $x=0,\ldots,58$. In column $x$ remove $x$ from every block containing it. The remaining triples partition the points outside its group, apart from infinity. For a two-point group complete the partition by that pair with infinity. For $x\in L$, identify $L$ with $\mathbf Z_{17}$ by subtracting 42 and use the translate by $x-42$ of
$$
(\infty,0,1),\ (2,12,16),\ (3,5,11),\ (4,7,15),\ (6,13,8),\ (9,10,14).
$$
In this last starter each circular distance from one to eight and the class of edges to infinity occur twice. Orient each finite edge along its shorter arc and use the finite endpoint as the start for edges to infinity. The distances between the two starts of each class, starting with infinity, are $1,8,3,5,2,1,7,6,4$. These cover all nonzero shifts up to sign, proving pairwise intersection of the local columns.

A pair from distinct groups occurs in the columns indexed by the other two points of its unique block. Conversely, two column indices from distinct groups share that complementary pair. Inside a group, including edges to infinity, the local construction supplies both required occurrences and all column intersections. This gives 59 partitions into twenty triples. All 1,770 row pairs agree twice. The 1,711 column pairs have respectively one, two and three witnesses with frequencies $1673,17,21$.

## Cyclic partitions for 14 and 16 symbols

Take $p=41$ or $47$ and label the points by $\mathbf Z_p$ and $\infty$. For each residue translate the finite points in the indicated partition and fix $\infty$. The first partition is for $p=41$.
$$
\begin{array}{ccc}
(0,2,\infty)&(3,4,5)&(12,25,22)\\
(29,16,19)&(36,40,10)&(32,28,17)\\
(37,23,18)&(35,8,13)&(15,39,33)\\
(7,24,30)&(31,38,6)&(27,20,11)\\
(1,9,21)&(34,26,14)&
\end{array}
$$
For $p=47$ use
$$
\begin{array}{cccc}
(36,31,15)&(4,9,25)&(17,32,39)&(2,34,27)\\
(37,28,24)&(3,12,16)&(8,45,26)&(13,23,42)\\
(6,33,41)&(10,30,22)&(14,11,0)&(40,43,7)\\
(35,5,29)&(38,21,44)&(\infty,1,46)&(18,19,20)
\end{array}
$$
Classify an edge by its shorter circular distance $d$ and write it as $\{x,x+d\}$. Class zero consists of edges to infinity, with $x$ their finite endpoint. Each class occurs twice in the base, giving each point pair twice under translation. In each class take the circular distance between its two starts $x$. In order from class zero these gaps are
$$
\begin{array}{c|l}
41&2,1,3,6,8,10,9,11,16,14,7,18,5,4,12,19,20,9,15,17,13\\
47&2,1,19,18,12,20,9,5,11,22,15,4,16,21,7,17,6,14,13,3,23,11,10,8
\end{array}
$$
Each gap gives a common edge for every column pair at that distance. The lists cover all positive distances, repeating only nine and eleven respectively. The first construction gives 779 singly and 41 doubly witnessed column pairs. The second gives 1,034 singly and 47 doubly witnessed pairs.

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

## Short positive certificates

For $q=3$ take $x,t\in\mathbf F_7$ and entry $(x-t)^3$ in row $x$, column $t$. Only $0,1,6$ occur. Two rows $x\ne y$ agree exactly at $2y-x$ and $2x-y$, by the two nontrivial cube roots of unity. This transformation of ordered pairs is invertible modulo seven and commutes with exchange, so all unordered column pairs occur.

For $q=4$ take the ten translates modulo ten of the partition
$$
\{0,1,3,5\},\quad\{2,9\},\quad\{4,8\},\quad\{6,7\}.
$$
Among the nine edges each circular distance from one to four occurs twice and distance five occurs once. The antipodal edge has a stabilizer of size two, so every edge occurs twice after development. Comparing the base with each shift from one through five gives one common edge in each case. Negating a shift preserves the count. Together with the exclusions this proves $f(3,3)=7$ and $f(4,3)=10$.

## Putting the lengths together

In the binary case take all even-weight words of length four. Flipping the two complementary bits witnesses any selected pair. Length five would force every pair to have distance three by boundary equality. On three binary words the sum of the three distances is even, a contradiction. Combining this argument, the finite exclusions, the three exceptional constructions and the cited existence theorem gives
$$
f(q,3)=3q-1-\mathbf 1_{\{2,3,4\}}(q)\qquad(q\ge2).
$$
For pure states let $D(N)$ denote the minimum local dimension with two losses. For $N\ge8$, counting gives the lower bound $\lfloor N/3\rfloor+1$. At $N=8,11$ the excluded designs force one additional dimension, since a smaller-dimensional example could be embedded isometrically. For the upper bounds truncate the ten-column four-symbol code to eight columns and the fourteen-column five-symbol code to eleven. At every other length truncate the longest code for $q=\lfloor N/3\rfloor+1$. Take equal positive amplitudes on the basis rows. The reduction proves the same formula in both versions,
$$
D(N)=\lfloor N/3\rfloor+1+\mathbf 1_{\{8,11\}}(N).
$$
The exclusion at eleven sites is computational. The argument for arbitrary pure states uses separability of enlarged marginals and does not extend directly to seven sites.

## Verification and relation to the other notes

In the article's [code directory](code/README.md), run `node verify-99.cjs` to exclude the nine- and twelve-point designs and test the cyclic starters. Run `python -B armstrong-designs.py` to reconstruct the positive examples, including the 59-point blocks and the 60-row array. The extra check `node verify-95.cjs` tests only the positive cyclic examples of lengths ten and seventeen. An example bounds code length from below and the required local dimension from above. The exclusion at eleven sites relies on the exhaustive search.

This note shares the classification in the [code study PC-ESP-01-A196](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A196/paper.md). The [cyclic construction PC-ESP-01-A198](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A198/paper.md) records the 42-point difference certificate separately. The boundary equivalence and the block construction above are included in full for separate use.
