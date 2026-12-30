# Universality of three-way transportation polytopes with binary line sums

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A103

Every nonempty rational polytope is rationally affinely isomorphic to an entire three-way transportation polytope of format $3\times c\times h$ with binary line sums. Each line has at most three allowed cells. Moreover the construction can ensure that every allowed cell is positive throughout the relative interior. The number of arithmetic and graph operations and the binary size of the output are polynomial in the input inequality description.

We give logarithmic constructions of prescribed fractions and finite homology torsion under the same incidence restrictions. The separate implementation and size optimization in [companion note PC-ESP-01-A104](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A104/paper.md) use the same basic encoding. They concern one universality argument.

A line of a three-way table is obtained by fixing two indices. A cell is allowed when all three lines through it have prescribed sum one. We use only nonnegativity and the three sets of line sums. No cells are deleted by an extra support constraint.

[De Loera and Onn, Theorem 1.1](https://www.math.ucdavis.edu/~deloera/RECENT_WORK/universality.pdf#page=2) represent arbitrary rational polytopes by slim tables with general line sums, preserving integer points. [Yu, Theorems 1.1 and 1.2](https://optimization-online.org/wp-content/uploads/2026/10/local_threshold_preprint.pdf#page=3) studies local line bounds, including a slim representation with sums up to two and a universality result for faces with unit line sums. [Section 7](https://optimization-online.org/wp-content/uploads/2026/10/local_threshold_preprint.pdf#page=22) asks whether the entire polytope suffices with binary sums and at most three allowed cells per line, and whether depth three can be retained. Our construction addresses the two questions together. The initial rational change of variables need not preserve integer points. The graph construction following it does preserve the lattice of the intermediate system.

## Normalization by three-term equations

A literal in a variable $x\in[0,1]$ means $x$ or $1-x$. Use equations $u+v+w=1$ on literals, allowing repetitions. We show that the normalization can leave every literal strictly between zero and one at every relative interior point.

Clear denominators of a rational inequality description row by row and let $C\ge1$ bound all absolute entries including the right sides. In ambient dimension $k\ge1$ each vertex is determined by $k$ independent tight rows, even in lower affine dimension. Cramer's rule bounds every coordinate by $R=k!C^k$. Substitute $z_i=4R(x_i-1/2)$, so every feasible $x_i$ lies in $[1/4,3/4]$. Replace each negative coefficient by the positive coefficient on the complementary literal and change the right side accordingly. Discard constant rows, valid by nonemptiness. The remaining rows have the form
$$
 \sum_i a_i u_i\le B,\qquad a_i\ge0,\quad B>0 ,
$$
with integral data and at least one positive coefficient. To distinguish equality rows, maximize each slack on the given polytope by rational linear programming. Those with maximum zero are equations on the whole polytope. Every other slack is positive throughout its relative interior, since an affine nonnegative function vanishing there would vanish identically.

For constants impose $e+e+e=1$. Use $h+h+(1-u)=1$ for halving and $u+v+(1-w)=1$ for addition. Compute $e/2=1/6$ and $e+e/2=1/2$. For each row choose $2^l>2(\sum a_i+B)$. By repeated halving of the individual literals, and of the constant $1/2$, then summing the terms selected by the binary digits, form
$$
 p_0=2^{-l}\sum a_i u_i,\qquad b=2^{-l}B .
$$
Skip empty bit positions. Both outputs and all actual partial sums are strictly between zero and one. If the inequality can be strict, impose $p_0+h+(1-b)=1$ with a new slack $h$. It is strictly positive in the relative interior and less than one. For an equality row compute $v=b+e$ and impose $p_0+e+(1-v)=1$. This enforces equality without an identically zero slack.

All new coordinates are uniquely determined rational affine functions of the original point. Conversely the computed row conditions recover exactly the input. For an ambient zero-dimensional point the system for $e$ alone suffices. Clearing denominators and the bounds for $R$ and $2^l$ have polynomial bit length. The number of equations, linear programs and arithmetic steps is polynomial in the input length.

## Realizing the equations by binary margins

Take a simple bipartite graph with classes $L,R$ and palettes $S_v\subseteq\{1,2,3\}$ of size equal to the degree, either two or three. Set
$$
 \sum_i T_{iab}=\mathbf1_{ab\in E},\qquad
 \sum_b T_{iab}=\mathbf1_{i\in S_a},\qquad
 \sum_a T_{iab}=\mathbf1_{i\in S_b}.
$$
Each edge carries a nonnegative vector summing to one. At a vertex the sums of incident vectors are one on the palette and zero elsewhere. Nonedges and excluded colors vanish by zero line sums. Every line has at most three allowed cells by the depth and degree bounds.

Use three types of edge vectors,
$$
 A(t)=(t,1-t,0),\quad B(t)=(0,t,1-t),\quad C(t)=(1-t,0,t).
$$
To connect two prescribed positions of one type, insert private degree-two vertices with exactly its two colors. Each such vertex complements the parameter. Insert one for endpoints on the same side, two for endpoints on opposite sides. The resulting paths are bipartite, impose complementary or equal endpoint parameters respectively, and have unique internal values. Private internal vertices remove parallel edges even when the abstract connections have the same endpoints.

At a trivalent vertex with incident types $A(u),B(v),C(w)$ the color equations are $u+1-w=1$, $1-u+v=1$ and $1-v+w=1$. These identify the three parameters and impose no further restriction. Call this a copy vertex.

To impose $u+v+w=1$, join two new trivalent vertices $P,Q$ on opposite sides by one unsubdivided edge. At $P$ use external positions $A(u),C(1-v)$ and at $Q$ use $A(1-w),B(v')$. The direct edge is forced at its ends to be respectively
$$
 (1-u-v,u,v),\qquad (w,1-w-v',v').
$$
These coincide exactly when $v'=v$ and $u+v+w=1$, and then the edge is $(w,u,v)$. Use a second copy of this configuration with the sides exchanged and the same literal at each corresponding position. The four external positions now come in opposite-side pairs. This applies separately to repeated occurrences, including complements.

## Connecting all occurrences of each variable

Start each variable with opposite copy vertices joined abstractly once in each of the three types. For a waiting pair of type $c$, choose an internal connection of a different type $t$. Let $f$ be the third type. Replace the connection from a left vertex $a$ to a right vertex $b$ by
$$
 a\xrightarrow{t}d\xrightarrow{f}e\xrightarrow{t}b
$$
with new right vertex $d$ and left vertex $e$. Each new vertex has one unused position of type $c$. Connect the two waiting positions to these two positions across sides for a positive literal, and on the same side for a complemented literal. The internal network stays connected and still has a connection of every type. After processing every pair expand all typed connections into their prescribed paths. The direct equation edges remain single edges.

All internal paths between copy vertices propagate an equal parameter, so each variable has exactly one value throughout its network. External paths give precisely the required literals. Given a solution, all coordinates on all paths and direct edges are uniquely prescribed. Conversely reading one parameter in the initial pair for each variable recovers the solution and forces every cell of the table. Even unused variables retain one free parameter each. Every cell is zero, a variable or a complement, and the inverse uses coordinate selections. This proves an integral affine correspondence at the literal stage. A solution with all variables strictly interior makes every allowed cell positive, since a typed path has two allowed colors and a direct edge has three.

For $v$ variables and $r$ equations the trivalent count is $2v+12r$, equally divided between the two sides. The $4r$ pairs require $8r$ new copy vertices. There are $3v+8r$ final internal connections and $8r$ external ones. Each adds at most one vertex per side. Thus
$$
 |L|,\ |R|\le4v+22r.
$$
The graph and even the full arrays of line sums have polynomial size. Padding by isolated vertices with zero sums can equalize the two lengths or make each at least three.

## Fractions in singleton polytopes

For integers $0<a<b$, form $bt$ and $at$ by binary doubling and addition starting with $t$. From a running prefix $u$ the next prefix is $2u$ or $2u+t$, each addition implemented by a three-literal equation. If $w=bt$, impose $w+(1-w)+(1-w)=1$ to set $w=1$. The only solution has $t=1/b$ and all intermediate values are multiples of $1/b$ in the unit interval. The entire table is uniquely determined. It contains $1/b$ and $a/b$ as entries, with least common denominator exactly $b$. The lengths $c,h$ are both $O(\log b)$. This version allows intermediate variables at the ends of the interval.

There is a converse bound for every vertex of every nonempty $3\times c\times h$ table polytope with binary line sums. Let $A$ be the number of active lines in the direction of length three and set $n=\min(c,h)$. Total weight is $A\le3n$. Keep only columns for positive cells at the vertex. These are independent, since a nonzero dependence permits both signs of a sufficiently small perturbation. On each active line eliminate one positive coordinate by the sum-one equation. Each remaining column has norm at most 2, having one positive and one negative entry at each of the two endpoints of that line.

Let $v$ be the number of incident vertices in the bipartite graph of active lines. The color equations at a vertex of degree $e$ have at most $e-1$ independent rows after elimination. Indeed exactly $e$ of its binary color totals are one and their sum is already fixed. Thus the remaining full-column-rank matrix has at most $2A-v$ columns. As $v\ge2A/3$, there are at most $4n$ columns. Taking an invertible row minor and applying Hadamard and Cramer gives the common denominator bound $2^{4n}$. Eliminating by unit pivots introduces no other denominator. This includes the empty support with denominator one. In particular the logarithmic length order is sharp for a specified reduced fraction.

## Integral elimination and homology

Make the tripartite graph on the colors, left vertices and right vertices whose edges correspond to lines of sum one. Its triangles are exactly the allowed cells. Orient each triangle by this order of the three classes. Negating the color-to-right rows of the active line matrix gives the boundary map $\partial_2$ of the clique complex $K$. There are no higher simplices. We use all allowed cells here, even if some are subsequently forced to have weight zero.

We claim that the nonunit nonzero Smith factors are those of the signed coefficient matrix of the literal system. For a unit pivot one may clear its row and column by integral operations, leaving a unit summand and the matrix obtained by substitution. Apply this observation in the following order, ignoring constants when computing the coefficient matrix.

- On each typed edge eliminate one of its two components by the edge sum. At every internal bivalent vertex the remaining complement equation has a unit pivot, and the other color equation is its negative. This leaves just the path relations.
- For a direct edge use the three colors at $P$ to eliminate its three entries. The edge sum is redundant. At $Q$ the first and third equations give $u+v+w=1$ and $v'=v$ up to signs. Their sum cancels the second equation.
- At a copy vertex two equations identify its three parameters and the third is redundant. Equivalently, keep separate endpoint parameters until each path relation is imposed. Introducing a second copy of an endpoint parameter along with its equality uses only a unit summand. Along a spanning tree of each copy network eliminate all but one parameter. The remaining internal relations give zero rows. External parameters are eliminated by their path equations. Now $v'=v$ is redundant and subtracting the mirrored equation leaves one copy of each original row.

These operations prove the assertion over the integers, including when literals repeat. They preserve the kernel up to the explicitly eliminated coordinates. In particular for a consistent system with a strictly interior solution the affine dimension equals the rational nullity of the allowed-cell matrix.

For $b\ge3$ form $(b-2)t$ by the same doubling procedure and impose $(b-2)t+t+t=1$, using the computed variable in the first position. Every variable and complement is strictly between zero and one. Eliminating the addition equations leaves just $bt=1$, so the only nonunit factor is $b$. At $b=2$ use a degree-two vertex with colors 1 and 2 and two positions $A(t)$, together with its mirror. Connect the two pairs as before. The two color equations at either vertex agree up to sign and the only remaining equation is $2t=1$. This small variant also gives strictly positive weights on all triangles.

The system thus has full column rank and a unique strictly positive fractional triangle decomposition. Since $\operatorname{im}\partial_1$ is free abelian, the exact sequence
$$
 0\longrightarrow H_1(K;\mathbb Z)\longrightarrow
 \operatorname{coker}\partial_2\longrightarrow\operatorname{im}\partial_1
 \longrightarrow0
$$
shows that the torsion of $H_1$ is cyclic of order $b$. Also $H_2(K;\mathbb Z)=0$. Take disjoint unions of the bipartite parts for the cyclic factors of any nontrivial finite abelian group $G$, sharing just the three color vertices. The triangle boundary matrices remain block diagonal since no edges or triangles are shared. The complex is flag with one class of size three, each edge in at most three triangles, and $O(\log |G|)$ vertices. The unique positive decomposition persists. Compare [Newman on small complexes with prescribed torsion](https://arxiv.org/abs/1707.09271) and [Yu, Section 6](https://optimization-online.org/wp-content/uploads/2026/10/local_threshold_preprint.pdf#page=20). The size assertion here includes the three-class, edge and decomposition constraints.

## Finite checks

From the code directory run the following commands with Node.js.

```
node binary-margins.cjs
node smith-margins.cjs
```

The first program tests four small literal systems and the singleton constructions for denominators 7, 113 and 1009 with numerator two less than the denominator. It checks graph simplicity, bipartition, margins and the size bound using integer numerators. Each line lists equations, variables, the two class sizes, graph edges, allowed cells and nullity modulo 10007. The respective nullities are 2, 0, 3, 2, 0, 0 and 0. They agree with the input systems over that field. A positive modular nullity alone does not determine rational rank.

The second program reconstructs the active matrix from the graph and palettes, checks strict positivity and all required line sums, and uses arbitrary-precision integer elimination. Unit pivots clear the sparse part. On the residual block Euclidean row and column operations decrease a pivot whenever a remainder is nonzero. Once its row and column are clear, if an entry of the trailing block is not divisible by the pivot, its row is added to the pivot row and the next division decreases the pivot. Thus each final pivot divides the trailing block. For each system the program asserts full column rank, unit factors except for the last, and last factor equal to the requested order. It checks 70 systems with 65,910 allowed cells in total, for orders 2 through 64 and 97, 127, 257, 997, 1009, 65537 and 1000003. The displayed sample rows give order, vertices including colors, allowed cells, unit factors and final factor. For 65537 these counts are 1551 vertices, 3592 cells and 3591 unit factors. The tests are finite checks of the construction.
