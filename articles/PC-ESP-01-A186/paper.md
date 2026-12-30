# Minimum local dimensions for three losses among ten and eleven parties

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A186

For ten or eleven parties the least local dimension of a pure state resistant to three losses is four, under either definition below. The lower bound converts a dense orthogonality graph to a ternary code and applies [Bogdanova and Kapralov, Theorem 4.3](https://www.math.bas.bg/smb/2000_PK/tom_2000/pdf/149-154.pdf#page=5). We include a separate finite verification of their classical nonexistence result.

## A reduction for pure states

Let $1\le m$, $N\ge 2m+4$ and assume the local dimensions are at most $q$. Ordinary resistance requires entanglement after every loss of $m$ sites and full separability after every loss of $m+1$ sites. Strong resistance retains full separability after $m+1$ losses and requires genuine multipartite entanglement initially and after any $m$ losses. This excludes convex mixtures of pure states that are product across bipartitions, even when the cut varies among terms. We follow [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3).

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

## The four-symbol construction

Take all cyclic shifts of each of
$$
\mathtt{00010223121},\qquad\mathtt{00303110132},\qquad\mathtt{33302212321}.
$$
There are 33 distinct rows. The numbers of row pairs with zero, one, two and three agreements are respectively $11,44,143,330$, accounting for all 528 pairs. Among triples of columns the frequencies of multiplicities one through four are $77,33,33,22$. Thus all 165 triples occur. A direct check loops over the row pairs and increments the count indexed by the sorted agreement set. Delete any one column for the ten-site construction. With standard basis vectors and coefficients $1/\sqrt{33}$ the reduction applies, including $N>3m$.

## A dense orthogonality graph can be colored

In dimension three the reduction requires $\binom R2\ge\binom N3$, so $R\ge16$. Take any sixteen rows and ten columns. At each column join orthogonal rays. Each pair is joined in at least seven columns, contributing at least $7\binom{16}2=840$ edges altogether. Each graph is $K_4$-free, so Turan's bound gives at most $\lfloor 16^2/3\rfloor=85$ edges per graph and consequently at least $840-9\cdot85=75$ in each.

**Lemma.** An orthogonality graph of sixteen rays in complex dimension three, repetitions allowed, is three-colorable if it has at least 75 edges.

Suppose otherwise. In a smallest non-three-colorable induced subgraph $H$ of order $h$, each degree is at least three, and no two rays coincide. Otherwise one could extend a coloring after deleting a low-degree vertex or a duplicate. Two distinct rays have a one-dimensional common orthogonal complement. Hence every pair in $H$ has at most one common neighbor. Counting length-two paths and applying Cauchy-Schwarz gives
$$
\sum_{v\in H}\binom{\deg_H v}2\le\binom h2,\quad
h\ge7,\quad e(H)\le h(1+\sqrt{4h-3})/4.
$$
Inside the neighborhood of $v$ each vertex has at most one neighbor, since the rays there lie in a plane. Each neighbor therefore needs at least one vertex outside the closed neighborhood. These choices must be distinct, or two neighbors would share both $v$ and that vertex. Thus $\deg_H v\le(h-1)/2$.

An external vertex on a repeated ray has the same bound into $H$. For a new ray let $D$ be its neighbors in $H$. Each needs two neighbors in $H\setminus D$ since the induced graph on $D$ has maximum degree one. No two can share such a neighbor, because it and the external ray would be distinct common orthogonal rays. Thus $|D|\le h/3$. Bounding the graph outside $H$ by Turan's theorem gives at most
$$
\left\lfloor h(1+\sqrt{4h-3})/4\right\rfloor
+(16-h)\left\lfloor(h-1)/2\right\rfloor+\left\lfloor(16-h)^2/3\right\rfloor
$$
edges in all. For $h=7,\ldots,16$ the bounds are $64,57,59,53,53,48,47,41,39,35$. All contradict 75. This proves the lemma.

Choose a three-coloring independently at each column. Orthogonal pairs receive different symbols. Thus the sixteen words have length ten and minimum distance at least seven. This contradicts the theorem of Bogdanova and Kapralov. Only a distance bound is needed, so there is no requirement that nonorthogonal pairs retain the same color. Isometric embedding also rules out smaller dimensions.

## Reproducing the classical bound

Run **node verify-112.cjs** for the finite search, graph bounds and construction. A hypothetical first column has some symbol at least six times. Seven occurrences would force at least five agreements per remaining column on these seven rows, by balancing the three classes. This gives 45 agreements against an allowance of $2\binom72=42$. Consequently one class has six rows and the other two have sizes six and four or five and five.

On the six rows, encode each remaining column by the 15-bit mask of equal pairs. Generate all partitions into at most three classes by first appearance of their symbols. Each column has at least three equal pairs, and the nine columns together have at most thirty. Thus the total excess above three is at most three. Keep masks of weight at most six and sort by weight then mask. Generate nondecreasing sequences, allowing repetitions. Reject a third use of any pair or a prefix whose last excess, repeated in the remaining slots, would already exceed the budget.

For each prefix try all $6!$ row permutations, sorting the resulting columns again. Retain only a least prefix. If a prefix of a least complete representative could be decreased, applying the same permutation to the whole sequence and sorting would give a prefix no larger than that decreased one. This contradicts minimality. Thus prefix testing is complete.

There are fourteen representatives. Generate all nine-symbol suffixes having at most three matches with each of the six rows. The fourteen list sizes are
$$
88,279,179,24,30,261,92,267,175,48,36,255,255,243.
$$
Use the list for each remaining class. Select indices in increasing order within a class, keeping at most two matches within and three between classes. Recursing first on the class with less slack changes only the selection order. Reject a class with fewer available indices than required. Both size patterns together give 45,219 recursive calls and no full extension. A full extension would stop the check with an error.

In the terminology of [Chee, Zhang and Zhang](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf), the same counting and distance obstruction give $f(3,4)\le9$ and the displayed construction gives $f(4,4)\ge11$. No optimality for the four-symbol code is required.

The sharper ternary question is treated in the [separate enumeration PC-ESP-01-A205](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A205/paper.md). Its conclusion is unnecessary here.
