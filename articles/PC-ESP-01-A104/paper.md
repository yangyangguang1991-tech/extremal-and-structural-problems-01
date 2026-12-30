# Minimum copy networks for three-layer polytopes with binary line sums

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A104

We determine the smallest connected copy network within a three-color encoding of rational polytopes. The exact count gives a construction by paths and cycles. We check it against a separate implementation of the incremental algorithm.

The underlying binary-margin universality theorem is shared with [companion note PC-ESP-01-A103](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A103/paper.md). We include the proof to specify the class of networks and the scope of the optimization.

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

## A sharp size bound within the copy construction

For one variable write $a,b,c$ for its counts of reflected pairs of external positions of the three types and $T=a+b+c$. Restrict to a nonempty connected network of trivalent copy vertices with one position of each type, internal connections across sides transmitting equal parameters, and one connection for every external position. Each reflected pair consumes one copy position of the given type on each side. Abstract parallel connections are permitted before subdivision. We prove that the smallest number of copy vertices on either side is
$$
 H=\max(1,T-1,a,b,c).
$$
The side sizes are equal since every internal connection consumes one position of its type on each side and the external demands are balanced. With $h$ vertices per side we need $h\ge\max(1,a,b,c)$. There are $3h-T$ internal connections and connectivity requires at least $2h-1$. This gives the lower bound.

For $T=0$ keep the three initial connections. If just one count is nonzero, take an alternating bipartite cycle on $2T$ vertices with the two other types alternating as edge colors. For $T=1$ this is a pair of parallel connections. Every vertex has precisely the desired type free.

Otherwise $H=T-1$. Take an alternating bipartite path on $2H$ vertices. The required counts of the three edge colors are $H-a,H-b,H-c$. They sum to $2H-1$ and none exceeds $H$. Form a word with these counts without consecutive repetition by always taking a most numerous remaining color different from the preceding one. With $r$ letters left every count is at most $\lceil r/2\rceil$ and the preceding color has at most $\lfloor r/2\rfloor$. At odd $r$ any count above $\lfloor r/2\rfloor$ is unique and must be chosen. At even $r$ all counts are at most $r/2$ and the chosen count decreases by one. This proves the invariant and ensures a choice as long as $r>0$. The resulting path has distinct incident edge types and exactly the required free counts per side. Attach each pair by the same parity rule as before.

Compared with $T+1$ copy vertices per side in the incremental construction this saves $T+1-H$ on each side. It also eliminates $3(T+1-H)$ internal connections, each using one subdivision vertex on either side. External subdivisions are unchanged in number. The total saving per side is therefore $4(T+1-H)$. The minimality assertion is confined to the stated copy networks.

## Fractions in singleton polytopes

For integers $0<a<b$, form $bt$ and $at$ by binary doubling and addition starting with $t$. From a running prefix $u$ the next prefix is $2u$ or $2u+t$, each addition implemented by a three-literal equation. If $w=bt$, impose $w+(1-w)+(1-w)=1$ to set $w=1$. The only solution has $t=1/b$ and all intermediate values are multiples of $1/b$ in the unit interval. The entire table is uniquely determined. It contains $1/b$ and $a/b$ as entries, with least common denominator exactly $b$. The lengths $c,h$ are both $O(\log b)$. This version allows intermediate variables at the ends of the interval.

There is a converse bound for every vertex of every nonempty $3\times c\times h$ table polytope with binary line sums. Let $A$ be the number of active lines in the direction of length three and set $n=\min(c,h)$. Total weight is $A\le3n$. Keep only columns for positive cells at the vertex. These are independent, since a nonzero dependence permits both signs of a sufficiently small perturbation. On each active line eliminate one positive coordinate by the sum-one equation. Each remaining column has norm at most 2, having one positive and one negative entry at each of the two endpoints of that line.

Let $v$ be the number of incident vertices in the bipartite graph of active lines. The color equations at a vertex of degree $e$ have at most $e-1$ independent rows after elimination. Indeed exactly $e$ of its binary color totals are one and their sum is already fixed. Thus the remaining full-column-rank matrix has at most $2A-v$ columns. As $v\ge2A/3$, there are at most $4n$ columns. Taking an invertible row minor and applying Hadamard and Cramer gives the common denominator bound $2^{4n}$. Eliminating by unit pivots introduces no other denominator. This includes the empty support with denominator one. In particular the logarithmic length order is sharp for a specified reduced fraction.

## Reconstructing the active matrix

Run both programs with Node.js from the code directory.

```
node stress-margins.cjs
node path-margins.cjs
```

The first builds the networks incrementally and the second uses the path or cycle above. They share the test data and verifier. The verifier receives the graph, palettes, a denominator and integer edge numerators. It receives no labels indicating the role of a path or a vertex. It checks the bipartition, distinct edges, nonnegativity, edge totals and all vertex-color totals. An allowed cell corresponds to an edge and a color in both palettes. The reconstructed column has one entry in the edge row and one in each endpoint-color row. Sparse elimination over the field of 1009 elements supplies a lower bound for rational rank.

The singleton tests force zero by $o+o+(1-o)=1$ and set the final multiple to one by adding two copies of zero. This is an equivalent variant of the fraction construction. No strict positivity of all allowed cells is asserted for these tests. The targets are $1/2,1/3,2/5,7/17,43/97,32768/65537$. In this order the equal side lengths of the original graphs are 74, 99, 149, 274, 449 and 849. The optimized lengths are 54, 75, 113, 206, 333 and 589. The original active column counts are 344, 460, 692, 1272, 2084 and 3940. The optimized counts are 254, 352, 530, 966, 1562 and 2770. All twelve matrices have full column rank modulo 1009. This and feasibility establish uniqueness over the reals.

For $x+y+z=1$ the modular nullity is two in both cases. The optimized instance has 16 vertices per side and 76 columns of rank 74. The embedded triangle gives the matching lower bound for real dimension.

## A fixed family of 120 tests

Starting at seed 127, take six variable numerators 1 through 6 over denominator 11 and retain signed triples of literals summing to one. Case $j=0,\ldots,119$ takes the first $j\bmod 11$ accepted triples from the ongoing stream. Repetitions and complements are permitted. The witness is strictly interior in the variable bounds. Thus the real dimension of the input system equals the nullity of its signed matrix, computed by integer elimination with checks on all intermediate products and differences. The affine embedding gives a lower bound for real dimension of the table system. The modular rank provides the reverse bound whenever modular nullity agrees with the input dimension. The programs assert this equality in each case.

There are 68,842 allowed cells across the original graphs and 51,688 across the optimized graphs. Dimensions range from zero to six for both. These are implementation tests. The minimum count follows from connectivity and the coloring argument.
