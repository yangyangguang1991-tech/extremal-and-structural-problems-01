# Local dimensions under losses and order-three Armstrong codes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W180 · First edition

The two-loss classification combines a design argument with a length bound for the associated code. The one-loss theorem uses a different inverse formula.

## Scope of the combined argument

For one loss, the upper branch inverts $d(d+1)/2$ and gives three at six sites. For two losses, the exclusion of length eleven over four symbols is computational. A195 includes a separate check of two cyclic examples. A196 compares the results with the known small-alphabet bounds.

## Articles and computations

The notation and programs in the main text follow A180. Each article below links to its complete argument, sources and reproduction instructions.

- [A180 · Minimum local dimensions for the loss of one or two parties](../../articles/PC-ESP-01-A180/README.md) · [Full text](../../articles/PC-ESP-01-A180/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A180/code/README.md)
- [A195 · Minimum local dimension under two losses and Armstrong codes](../../articles/PC-ESP-01-A195/README.md) · [Full text](../../articles/PC-ESP-01-A195/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A195/code/README.md)
- [A196 · Rechecking the dimension under two losses and the associated order-three codes](../../articles/PC-ESP-01-A196/README.md) · [Full text](../../articles/PC-ESP-01-A196/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A196/code/README.md)

## Main text

Let $d_m(N)$ be the smallest common local dimension of a pure state satisfying resistance to $m$ losses. We obtain the same answer for ordinary and strong resistance. For one loss and $N\ge3$ it is two through five sites, and thereafter
$$
d_1(N)=\left\lceil(\sqrt{8N+1}-1)/2\right\rceil .
$$
For two losses and $N\ge4$ it is two through six sites, and thereafter
$$
d_2(N)=\lfloor N/3\rfloor+1+\mathbf1_{\{8,11\}}(N).
$$
This synthesis includes the pure-state reductions, the seven-site endpoint, all small witnesses and the finite certificate for the exceptional lengths. It uses the published general existence theorem for the other large alphabets.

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

## The exact dimension for one loss

For $m=1$ and $N\ge6$, let $r$ be the least integer with $\binom r2\ge N$. The minimum common local dimension in either version is
$$
r-1=\left\lceil\frac{\sqrt{8N+1}-1}{2}\right\rceil .
$$
Indeed $Nr/(N-1+r)>r-2$ is equivalent to $2N>(r-1)(r-2)$, true by minimality. This gives the lower bound. Choose $N$ distinct pairs of labels from $r$ labels, assigning one pair to each column. Merge its two labels to one symbol there and use distinct other symbols for all remaining labels. Every column is now an agreement set of exactly one pair, and no pair agrees twice. Use the $r$ resulting product basis rows with coefficients $1/\sqrt r$. The strong conclusion follows from the reduction.

## Two losses at and above eight sites

For $m=2$ we get $R\ge N$ and $q\ge N^2/(3N-2)>N/3$. For a classical array the two agreement requirements define a $(q,3,N)$-Armstrong code. Its maximum length is denoted by $f(q,3)$. Deleting columns while retaining at least three preserves distinct rows and all required witnesses.

## The boundary and a design on triples

At $N=3q-1$ the inequality $(N-2q)R\le q(N-2)$ gives $3q-1\le R\le3q$ for $q\ge2$. If $R=3q-1$, a balanced column has one pair and $q-1$ triples, giving $3q-2$ nonedges. If $R=3q$, there are $q$ triples and $3q$ nonedges. In either case the sum of the minima equals $2\binom R2$. Equality holds at every site, and every row pair agrees exactly twice. The $q$ parts span mutually orthogonal nonzero subspaces in dimension at most $q$. Each is a single ray, so a classical alphabet gives the very same agreements.

When $R=N$, each row has $2(R-1)$ partners counted with multiplicity over $R$ columns. Thus it occurs in a pair exactly twice. Add the same new row to the unique pair in each column. Every old row agrees with the new one twice, and all column witnesses remain.

Equivalently, on $v=3q$ points we need $v-1$ partitions into triples. Each point pair must occur together in exactly two partitions and every two partitions must have a common point pair. The converse follows by labeling the triples separately in each column. [Chee, Zhang and Zhang, p. 814, Proposition 2](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=3) call this an extorthogonal double cover (extODC) and derive the corresponding code. The classical count also applies below the pure-state threshold.

[Chee, Zhang and Zhang, Theorem 3 and Proposition 6, p. 815](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=4) give $f(3,3)=7$, $10\le f(4,3)\le11$ and $f(q,3)=3q-1$ for $q\ge5$ outside the possible exceptions $14,16,20$. We make no priority claim for the remaining cases.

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

## The exceptional cut at seven sites

The argument using a separable enlarged marginal no longer applies. We give the odd-size proof here, with $s=3$ as the needed instance.

## Product bases at the two middle sizes

Let $N=2s+1$, $s\ge3$, and let the full state be a pure qubit state. Assume every $(s+1)$-site marginal is fully separable. We prove it is a superposition of product rows, each pair locally orthogonal on at least $s+2$ sites. The converse follows by tracing out any $s$ sites, which removes every cross term.

For $|A|=s+1$ decompose the marginal into unit product vectors $a_j=\bigotimes_{h\in A}u_{hj}$ with positive weights $p_j$, merging equal rays. For $i\in A$ write $T=A\setminus\{i\}$ and let $a'_j$ be the restriction to $T$. The difference of purities on $T$ and $A$ is
$$
\sum_{j,k}p_jp_k(1-|\langle u_{ij},u_{ik}\rangle|^2)
                |\langle a'_j,a'_k\rangle|^2\ge0.
$$
Sum over all such inclusions. Every set on either side is counted $s+1$ times. Complementary purities are equal by purity of the full state, so all differences vanish. Distinct rows are orthogonal at least twice. If there were just one orthogonal site, deleting it would increase the purity strictly. With none, deleting any site where the rays differ does the same.

The restricted vectors are thus orthonormal. The two marginals have the same positive spectrum. Since successive one-site exchanges connect the subsets, all marginals of sizes $s,s+1$ have a common rank $R\le2^s$. The span of the $a_j$ contains only the listed product rays. Indeed any superposition with two nonzero coefficients has a mixed marginal at some site where the rays differ, since the remaining restrictions are orthogonal.

Write $B=A^c$ and expand
$$
\psi=\sum_{j=1}^R\sqrt{p_j}\,a_j\otimes b_j
$$
with orthonormal partners $b_j$, using contraction even when eigenvalues coincide. At this stage the partners need not be products. For $l\in B$ and $M^l_{jk}=\operatorname{tr}_{B\setminus\{l\}}|b_j\rangle\langle b_k|$, the matrix of $\rho_{T\cup\{l\}}$ on the old basis $a'_j$ has one-qubit blocks
$$
H^{i,l}_{jk}=\sqrt{p_jp_k}\,\langle u_{ik},u_{ij}\rangle M^l_{jk}.
$$
We will also use the product decomposition on $T\cup\{l\}$. Its restrictions to $T$ form another orthonormal basis of the same support, possibly different within repeated eigenspaces.

## Removing a product partner

If any partner $b_j$ is a product with factors $v_l$, the resulting global product term is a Schmidt term at every middle cut. Indeed projection on $a'_j$ on $T$ leaves just that term, so the conditional ray on each outside site $l$ is $v_l$. In the product decomposition of $\rho_{T\cup\{l\}}$ every restricted row overlapping $a'_j$ must have label $v_l$, since a positive mixture with rank one uses only that ray. Expanding $a'_j$ in the new restricted basis now puts $a'_j\otimes v_l$ in the enlarged support. It is a product, so it is one of the listed rows. Contraction with it keeps exactly the original term on the remaining sites. A sequence of exchanges proves the assertion for all cuts.

Remove this term and normalize the remainder if nonzero. At every cut the deletion removes one summand of the marginal, preserving separability and reducing the rank by one. If this process exhausts the state, the original expansion has $R$ global product terms. At each cut their restrictions give the $R$ listed rays, since the successive deletions take subsets of each original orthogonal decomposition. Each pair is orthogonal twice on every $(s+1)$-set and hence can have at most $s-1$ nonorthogonal sites overall. It remains to exclude a nonzero residual pure state with no product partner at any of the cuts. Use the same notation for that residual state.

## A cube lemma for restricted product bases

Let $w=\bigotimes_{h\in T}w_h$ be a unit product vector in the span of the $a'_j$. Among the rows with $\langle a'_j,w\rangle\ne0$ there is a set $F\subseteq T$ of varying sites. Off $F$ all rays equal those of $w$. On $F$ there is one fixed orthogonal pair of rays at each site, and the rows realize all $2^{|F|}$ combinations once each. When $F$ is nonempty the deleted label at $i$ takes two orthogonal values according to the parity of the combination. Each ray used on $F$ has overlap with the corresponding $w_h$ strictly between zero and one in modulus.

To prove this, call a pair of complementary qubit rays an axis. For each site and every axis used there, independently choose one ray $v$ with probability $|\langle v,w_h\rangle|^2$. This defines a finite probability space for the proof. Discard deterministic variables. The remaining Boolean cube assigns positive mass to each vertex.

The event that all choices match a given row fixes a set of variables and has probability $|\langle a'_j,w\rangle|^2$. Events of positive probability are disjoint by orthogonality. Their probabilities sum to one, so their subcubes partition the cube. Adjacent vertices assigned to different rows can differ in their ray choices on only one axis. Their rows must be orthogonal there, and nowhere else on $T$. The distance condition on $A$ forces their deleted labels to be orthogonal. Connectivity and uniqueness of the orthogonal complement for qubits put all deleted labels on one axis, unless there is just one row.

Color vertices by these two labels. The monochromatic connected components are exactly the row subcubes. No square face can have three corners of one color and a fourth of the other. Three such corners would be connected and the subcube containing them must contain the fourth. Thus the sum of the four colors modulo two vanishes on each face. The difference along any fixed direction is constant, since it is unchanged by translation in any other direction. The color is consequently a constant plus the sum of a fixed subset of the variables modulo two.

Its monochromatic components fix precisely these variables. Each row fixes at most one variable per site. The variables in the sum therefore lie at distinct sites, forming $F$. At every other site the row uses a deterministic choice, necessarily the ray of $w_h$. All assignments on $F$ occur, proving the assertion. A constant coloring corresponds to $F=\varnothing$.

## From a mixed partner to all even flips

Orthogonality after deletion implies $\operatorname{tr}_l(\rho_{T\cup\{l\}}^2)=\rho_T^2$, by squaring in the product basis before deleting $l$. Take the diagonal entry at $a'_j$ using the block formula. With $\sigma_{jl}=M^l_{jj}$ one obtains
$$
p_j^2(1-\operatorname{tr}\sigma_{jl}^2)
=\sum_{k\ne j}p_jp_k |\langle u_{ik},u_{ij}\rangle|^2
  \|M^l_{jk}\|_{\mathrm{HS}}^2 .
$$
For fixed $A,j$ choose $l$ making the left side positive. Such a site exists since $b_j$ is not a product. The left side is independent of the deleted site $i$.

Let $K$ consist of $k\ne j$ with $M^l_{jk}\ne0$ and at least one nonorthogonal site with $j$ on $A$. For any such site $i$, the block $H^{i,l}_{jk}$ is nonzero. Hence some product row in the new decomposition on $T\cup\{l\}$ restricts to a vector $w$ overlapping both $a'_j$ and $a'_k$. The cube lemma shows that at every site of $A$ the rays of $j,k$ either coincide or are orthogonal. In particular the deleted labels coincide since they are nonorthogonal. Let $D_k$ be the orthogonal sites. They are contained in the varying set $F$ furnished by the lemma. The parity rule supplies all rows obtained by flipping an even number of sites of $F\cup\{i\}$ from $j$, where a flip replaces a ray by its orthogonal complement. This argument can be repeated for every $i\notin D_k$, with $F$ allowed to change.

Put $c_k=p_jp_k\|M^l_{jk}\|_{\mathrm{HS}}^2$. The displayed identity says $\sum_{k\in K:\ i\notin D_k}c_k$ is the same positive number for all $i$. Hence the complementary sum over $i\in D_k$ is constant as well. It is positive since $K$ is nonempty and each $D_k$ contains at least two sites. Thus the $D_k$ cover $A$.

Given distinct $h,t\in A$, choose $k$ with $h\in D_k$. If $t\notin D_k$ delete $i=t$. If $t\in D_k$ delete any $i\notin D_k$, which exists by the definition of $K$. In either case the available even flips include $\{h,t\}$. The starting row was arbitrary, so all even flips are present. These give $2^s$ distinct rows in fixed local bases. This saturates the rank bound and forces a parity basis on every $A$. We obtain full rank on every $s$-set, without any assertion of equal probabilities.

## Excluding full parity supports

At each $(s+1)$-set $A$ take the tensor product of the differences of its two ray projectors at each site, with the identity elsewhere. Choose the sign so that this reflection $P_A$ fixes $\psi$, possible by parity. For distinct $A,C$ the unitary $(P_AP_C)^2$ is supported on $A\cap C$, a set of size at most $s$. It fixes the pure state and the marginal there is full rank, so it is the identity. Thus the reflections commute, and the square of each overlapping pair of local factors is scalar. For real unit vectors $u,v$, the Pauli identity
$$
(u\cdot\sigma)(v\cdot\sigma)=(u\cdot v)I+i(u\times v)\cdot\sigma
$$
shows their axes must be parallel or perpendicular. We can therefore choose a common local Pauli frame at each site.

Let $G_X$ consist of the elements supported in $X$ of the group generated by these signed Pauli strings. Every element fixes the state, the group excludes $-I$, and the orders are powers of two. A nonidentity element needs at least $s+1$ sites by full rank. If $|X|\ge s+1$, complementary rank gives $\operatorname{rank}\rho_X=2^{N-|X|}$. The group average is a projector whose range contains this support and whose trace is $2^{|X|}/|G_X|$. Hence
$$
|G_X|\le 2^{2|X|-N}.
$$
On an $(s+1)$-set there is exactly one nonidentity element. On an $(s+2)$-set we have at least $s+2$ such distinct generators plus the identity and at most eight elements, forcing $s\le5$.

Weight parity adds under multiplication of commuting Pauli strings, because overlap on unequal nonidentity axes occurs an even number of times. This excludes every remaining case.

- At $s=3$ all generators have even weight. On five sites the identity and the five weight-four elements exhaust the subgroup, contradicting its power-of-two order.
- At $s=4$ a six-set contains six weight-five elements. Weight parity is a surjective homomorphism on that subgroup, requiring at least twelve elements, above eight.
- At $s=5$ all weights are even. An eight-set has 28 elements of weight six and subgroup order at most 32, leaving at most three of weight eight. A nine-set therefore has exactly 84 of weight six and at most 27 of weight eight. Including the identity gives an order from 85 through 112, containing no power of two.

## The seven-site endpoint

Set $s=3$ in the argument above. In fact $R\le2$. Three rows would require at least fifteen local orthogonal pairs counted with multiplicity, since each pair is orthogonal at five or more sites. A qubit supports at most two of the three pairwise orthogonalities, giving only fourteen occurrences. Thus the four-site separability requirement permits at most two global rows. A single surviving coherence cannot serve all 21 possible losses of two sites.

For the upper bound use the rows indexed by $x\in\mathbf F_7$ with entry $(x-t)^3$ in column $t\in\mathbf F_7$. The three values $0,1,6$ label an orthonormal basis. Rows $x\ne y$ agree at $2x-y$ and $2y-x$ by the cube roots of unity modulo seven. This map has determinant three, is invertible and commutes with swapping the indices, so each unordered column pair occurs exactly once. Assign amplitude $1/\sqrt7$ to each row. The equality $f(3,3)=7$ also appears in [Chee, Zhang and Zhang, Proposition 6, p. 815](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=4).

Three losses kill the cross terms. Two losses preserve exactly one pair, whose restrictions are orthogonal at each of the five remaining sites. The larger side of any cut contains at least three sites, so the row restrictions there are orthonormal. In a product vector across that cut in the row span, nonzero coefficients on both witnesses would give two nonzero collinear vectors on projecting onto the two larger-side labels. Their actual smaller-side factors are orthogonal. Every positive term of a biseparable mixture lies in the support, hence would give zero at the witness matrix element. This excludes biseparability. The same projection argument for the full state uses a witness pair differing on any prescribed smaller-side site. Thus the ordinary and strong minima are both three.

## Entanglement on symmetric support

Every term of positive weight in a pure-state ensemble belongs to the support, as follows by taking the trace against the orthogonal projection onto its kernel. If a permutation-invariant pure vector is a product across a nontrivial cut, take one site on each side. The two-site marginal is $\sigma\otimes\sigma$ with $\sigma$ the common one-site marginal. The swap has expectation one by symmetry and also expectation $\operatorname{tr}(\sigma^2)$. Thus $\sigma$ is pure and the vector is a tensor power. Consequently any biseparable state supported on the symmetric subspace is a mixture of tensor powers. On this support, failure of full separability implies genuine multipartite entanglement.

## Two or three survivors

For prior results with two or three survivors see [Quinta et al., p. 8](https://arxiv.org/pdf/1908.10390#page=8) and [Zhang et al., p. 3, after Definition 2](https://arxiv.org/pdf/2505.06567#page=3). For three sites with one loss, or four sites with two losses, superpose the weight-one strings with equal positive amplitudes. With two survivors the unnormalized marginal is
$$
(N-2)[00]+[\,|01\rangle+|10\rangle\,],
$$
where brackets denote outer products. After one-site partial transpose its principal block on $00,11$ has determinant $-1$. This is impossible for separable states since transpose on a local positive factor preserves positivity. A single survivor is automatically fully separable.

For four sites with one loss, or five sites with two losses, assign amplitude one to every string of weight one and to the all-ones string before normalization. The two-site marginal has no coherence between distinct weights, with within-weight entries $N-2,1,1$ before normalization. Averaging the unnormalized outer products of $(|0\rangle+e^{2\pi i a/3}|1\rangle)^{\otimes2}$ over $a=0,1,2$ and adding $(N-3)[00]$ gives exactly this matrix. Let $u_j$ be the unnormalized diagonal entry per string of weight $j$ on three survivors. Then $u_1=1$ and $u_2=0$. A mixture of tensor powers would have $u_1^2\le u_0u_2$ by Cauchy-Schwarz, impossible here. Symmetry makes the entanglement of the retained systems genuine and also rules out a biseparable initial state.

## A symmetric witness at six sites

Use amplitudes $A_0=-\sqrt2$, $A_3=1$, $A_6=\sqrt2$ per string of the indicated weight and zero at other weights. Divide by $\sqrt{24}$ since $2+\binom63+2=24$. After retaining $k$ sites the scaled entry between strings of weights $i,j$ is
$$
Q_{ij}=24(\rho_k)_{xy}=\sum_{t=0}^{6-k}\binom{6-k}t A_{i+t}A_{j+t}.
$$
For $k=3$, the only possible cross-weight term and its transpose vanish by $-\sqrt2+\sqrt2=0$. All within-weight entries equal three before normalization. Hence the three-site marginal is the equal mixture of projections onto $((|0\rangle+i^a|1\rangle)/\sqrt2)^{\otimes3}$ for $a=0,1,2,3$, by averaging fourth roots of unity.

At four sites $(Q_{11},Q_{22},Q_{33})=(1,2,1)$. In a mixture of tensor powers the per-string diagonals at weight $j$ are sums of nonnegative terms proportional to $|\alpha|^{2(4-j)}|\beta|^{2j}$. Cauchy-Schwarz thus gives $Q_{22}^2\le Q_{11}Q_{33}$, violated here. Symmetric support implies genuine multipartite entanglement of the marginal, and the initial symmetric pure state cannot be a tensor power either.

## Stabilizers and cuts

Consider a pure stabilizer state of $n$ qubits. For retained sites $S$, $|S|=s$, let $V$ be the binary space of stabilizers supported in $S$, of dimension $r$. Multiplication corresponds to addition. Taking the partial trace of the group average gives
$$
\rho_S=2^{-s}\sum_{v\in V}g(v)|_S,\qquad \operatorname{rank}\rho_S=2^{s-r}.
$$
The signs are those in the original stabilizer group. Dividing the sum by $2^r$ instead gives the projector onto the simultaneous positive eigenspace, with only the identity contributing to its trace.

Let $a_i,b_i\in V^*$ be the local Pauli labels, so the factor at $i$ is $X^{a_i(v)}Z^{b_i(v)}$ up to phase. Define
$$
W_i=\operatorname{span}(a_i,b_i),\qquad
\beta_i(u,v)=a_i(u)b_i(v)+b_i(u)a_i(v).
$$
The value one records local anticommutation. Global commutation gives $\sum_{i\in S}\beta_i=0$.

For any nonempty proper $J\subset S$, the relation $\sum_{i\in J}\beta_i=0$ means that the restricted strings commute on each side. Choosing simultaneous eigenbases on the two sides makes the marginal diagonal in a product basis across this cut. Otherwise two restrictions anticommute on one side. A product vector across this cut in the support would require its factor there to be their common eigenvector, which is impossible. Every positive term of any pure ensemble belongs to the support. Thus the marginal is genuinely multipartite entangled exactly when the all-sites relation is the only nonzero binary relation. It is fully separable exactly when every local form vanishes, by the same argument on individual sites. For the cut-product obstruction see [Baccari et al., Supplementary Fact 1, p. 6](https://arxiv.org/pdf/2003.02285#page=6).

## The five-cycle witness

The cycle on five sites has stabilizer generators $K_i=Z_{i-1}X_iZ_{i+1}$ with cyclic indices. Each cut crosses an edge, so the generators of its endpoints anticommute on either side of the cut. After deletion of site five the surviving group is generated on sites one through four by
$$
ZXZI,\qquad IZXZ,\qquad XZZX.
$$
Indeed the original product must omit $K_5$ and use both or neither of $K_1,K_4$. The three pairwise anticommutation sets are $\{2,3\},\{1,2\},\{3,4\}$. Every cut splits an edge of this path, proving genuine multipartite entanglement. At each site the local labels have rank two, so deleting any further site leaves a group of dimension one. Diagonalizing the single remaining string locally gives full separability. Rotation covers every first loss. [Han, Zhang and Zhang, Theorem 1, p. 5](https://arxiv.org/pdf/2606.08561#page=5) prove ordinary resistance. See also the [public proof of strong resistance](https://www.trureturing.org/research/han-zhang-zhang-2026-cycle-five-strong-one-resistance/).

## Verification and relation to the other notes

In the [A180 code directory](../../articles/PC-ESP-01-A180/code/README.md), run `node verify-99.cjs` to exclude the nine- and twelve-point designs and test the cyclic starters. Run `python -B armstrong-designs.py` to reconstruct the positive examples, including the 59-point blocks and the 60-row array. An example bounds code length from below and the required local dimension from above. The exclusion at eleven sites relies on the exhaustive search.

This synthesis incorporates the [product expansion in PC-ESP-01-A174](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A174/paper.md), [code classification in PC-ESP-01-A196](../../articles/PC-ESP-01-A196/paper.md), [seven-site proof in PC-ESP-01-A179](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A179/paper.md) and [six-site computation in PC-ESP-01-A176](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A176/paper.md). These notes and this summary cover shared results. The explicit examples establish every missing small upper bound. Dimension one cannot support entanglement. The formula makes no claim at three or more losses.

## Additional arguments and certificates

### [A196](../../articles/PC-ESP-01-A196/paper.md)

The [small-alphabet study PC-ESP-01-A197](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A197/paper.md) supplies alternative search trees. The [dimension study PC-ESP-01-A195](../../articles/PC-ESP-01-A195/paper.md) gives the same dimension formula and includes the 60-point construction. These overlapping results should be cited as one argument.

## Attribution within the study

**A195 and A196.** The Armstrong length theorem gives upper bounds on the required local dimension. At $N=3q-1\ge8$, a two-loss resistant pure state in dimension $q$ also forces a classical design. The reverse implication from state existence to code existence can fail at shorter lengths. For example, $d_2(5)=2$ but $f(2,3)=4$.

**A180 and A195.** Both give the boundary reduction. The [additional verifier in A195](../../articles/PC-ESP-01-A195/code/verify-95.cjs) checks only the cyclic examples of lengths ten and seventeen. The construction on 59 points and the exclusion on twelve points concern different parameter values.

**A180 and A196.** The two-loss calculation in A180 uses the order-three code theorem stated in A196. The one-loss dimension formula in A180 has a separate proof and a different range of site counts.
