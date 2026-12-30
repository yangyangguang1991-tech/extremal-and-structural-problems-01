# Markov degree of cubic three-way tables and a lower bound for ranking models

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A102

Let $A_n$ map an $n\times n\times n$ table to its three two-dimensional margins. A column for a cell $(x,y,z)$ has a one in the three rows for $xy,xz,yz$ and zeros elsewhere. Let $M(n)$ be the least possible maximum degree $\|r^+\|_1=\|r^-\|_1$ of moves in a Markov basis. We show that
$$
 M(n)=2^{\Theta(n^2)} .
$$
For every integer $t\ge1$ there is a two-point fiber on side lengths at most $276t$, with a required move of degree $108\cdot2^{2t^2-1}-90$. The two possible values of a designated cell are zero and $2^{2t^2-1}$. In addition, the unconstrained inversion model of rankings on $n$ labels requires degree $2^{\Omega(n^2)}$. Our upper bound there is $2^{O(n^2\log n)}$.

[De Loera and Onn, Corollary 2.1](https://www.math.ucdavis.edu/~deloera/RECENT_WORK/markov3wayhard.pdf#page=8) showed that mandatory moves of three-way tables can contain arbitrary prescribed integer vectors when sizes may vary. Here we quantify growth in the side length. We place a chain of doubling relations on a grid, retaining two-dimensional margins. For the one-parameter construction and the separate problem of Hilbert basis height see [companion note PC-ESP-01-A101](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A101/paper.md). The ranking interpretation is from [Sturmfels and Welker, Section 6](https://arxiv.org/pdf/1101.1597#page=16).

## Fibers and an upper bound

For a homogeneous integer configuration $A$ the fiber at $b$ consists of nonnegative integer vectors $q$ with $Aq=b$. A Markov basis is a set of integral kernel moves connecting every fiber without leaving it, with either direction of a move allowed. If a fiber consists of two vectors with disjoint supports, their difference is indispensable up to sign. Indeed the two points must be directly connected. Equivalently the corresponding binomial is required up to scalar in every binomial generating set of the toric ideal. In the grading by $A$ a generating binomial acting in this fiber has a monomial multiple whose two terms are precisely these two monomials. Coprimality makes the multiplier constant.

For an integral matrix with $r$ rows, $N$ columns and column norms at most $B\ge1$, consider the integer kernel elements indecomposable into two nonzero kernel elements of the same closed orthant. These are the Graver basis elements. Every integral kernel element splits into such elements with matching signs by induction on its one-norm. Adding the pieces of the difference of two nonnegative solutions one by one stays coordinatewise between them. Thus these moves connect the fibers.

Absorb the signs into the columns. A support-minimal nonzero nonnegative real dependence spans a ray with one-dimensional kernel on that support. Otherwise one can move in another kernel direction until the first coordinate vanishes. Its support has size at most $r+1$. Maximal row minors give a generator by signed cofactors, so the primitive integral generator has entries at most $B^r$ by Hadamard. Repeatedly subtract the largest possible multiple of a ray within the current support. Each step deletes a coordinate, giving a decomposition into at most $N$ rays. If a coefficient in the representation of an integer atom is at least one, subtracting that primitive generator leaves a conformal integer remainder. It must vanish. Thus every such atom has one-norm at most $N(r+1)B^r$, which also proves finiteness. Take $r=3n^2,N=n^3,B=\sqrt3$ for the cubic bound. For rankings take $r=1+\binom n2,N=n!,B=\sqrt r$.

## A block with two boundary cycles

Use triangular input and output cycles $u,z$ with indices modulo three and two private six-cycles $w,v$ with indices modulo six. Orient the cycles by increasing index. The following lists specify oriented triangles. The first group has three triangles for each $i=0,1,2$,
$$
 [u_i,w_{2i},w_{2i+1}],\quad
 [u_i,w_{2i+1},w_{2i+2}],\quad
 [u_i,w_{2i+2},u_{i+1}].
$$
The second and third groups each have two per $j=0,\ldots,5$,
$$
 \begin{aligned}
 &[w_j,w_{j+1},v_{j+1}],\quad [w_j,v_{j+1},v_j],\\
 &[v_j,v_{j+1},z_{j+1}],\quad [v_j,z_{j+1},z_j].
 \end{aligned}
$$
The oriented sums $C_1,C_2,C_3$ have boundaries $w-u,w-v,v-2z$ by edge cancellation. Hence $C=C_1-C_2-C_3$ has boundary $-u+2z$. The block has 33 triangles, 12 inner vertices and 45 nonboundary edges, the latter from the two six-cycles and $9+12+12$ connecting edges. Each internal edge has two incident triangles. Adjacency across such edges is connected, going around each group and then through $w$ and $v$. Thus the internal boundary equations force a common multiple of $C$. Even when input and output use the same base labels, their internal edges remain distinct by the two private cycles.

A cap adds a private center $c$ to a boundary cycle $u$ and takes the three faces $[c,u_i,u_{i+1}]$. The sum has boundary $u$ and there are three new edges.

## Arranging a long path with four base blocks

It is useful to allow a rectangular grid $0\le a<R,\ 0\le b<S$ with positive integer side lengths, writing $g=(a,b)$. Use two base cycles $A,B$. The types below have separate internal labels. Each transition takes $(u,g)$ to $(z,g+d)$.

- Type P goes from $A$ to $A$ with $d=(1,0)$ when $a<R-1$.
- Type Q goes from $B$ to $B$ with $d=(-1,0)$ when $a>0$.
- Type R goes from $A$ to $B$ with $d=(0,0)$ when $a=R-1$.
- Type S goes from $B$ to $A$ with $d=(0,1)$ when $a=0$ and $b<S-1$.

The starting cap is at $(A,(0,0))$ and the ending cap at $(B,(0,S-1))$. In each row traverse $A$ to the right, change cycles, traverse $B$ to the left and advance a row unless already at the end. The path visits all $2RS$ states once and has $L=2RS-1$ transitions. With parameters temporarily suppressed, the two cycles, four blocks and two caps give $6+48+2=56$ vertices, $6+180+6=192$ edges and $132+6=138$ faces. Denote them by $x,y,z$ respectively from here on. A flag $x\subset y\subset z$ is a triangle of the barycentric subdivision, one of six per face.

## Encoding two parameters using three one-dimensional indices

Labels in the three classes are $(x,i),(y,j),(z,k)$ with $0\le i<R$, $0\le j<S$ and $0\le k\le R+S-2$. Restrict the vertex $w_0$ in type R to $i=R-1$ and that in type S to $i=0$. Restrict both cap centers to $i=0$. Restrict the edge from each center to boundary vertex zero to $j=0$ on the starting cap and $j=S-1$ on the ending cap. The class sizes are therefore
$$
 52R+4,\qquad 190S+2,\qquad 138(R+S-1).
$$
The total is $190R+328S-132$. At $R=S=t$ this gives $518t-132$ labels and at most $276t$ per class.

First impose zero margins on incomparable base pairs so that every allowed cell is a flag. For a flag in a block set $d_x=d$ if its vertex is on the output boundary in the third group of faces, and zero otherwise. Set $d_y=d$ if its edge is on that output boundary, and zero otherwise. These conventions distinguish the output from the input even if the base labels coincide. Use zero shifts on caps. Put
$$
 B_0=-d_{x,1}-d_{y,2},\qquad k=i+j+B_0 .
$$
The intended parameter is $g=(i-d_{x,1},j-d_{y,2})$ and $k=g_1+g_2$. We allow parameters outside the rectangle for now.

The last equation for $k$ cuts out a face using only the pair margins. To see this, $r_{xy}=d_y-d_x$ depends only on $x,y$. On a boundary edge both shifts are equal and on other edges the roles are fixed by the edge. Also $d_x$ depends on $x,z$ and $d_y$ on $y,z$. In the products $iB_0,jB_0,kB_0$, respectively, use
$$
 B_0=-d_{x,1}-d_{x,2}-r_{xy,2}
 =r_{xy,1}-d_{y,1}-d_{y,2}=-d_{x,1}-d_{y,2}.
$$
Each product is a sum of pair functions. As the displacement has at most one nonzero component, $B_0^2=d_{x,1}^2+d_{y,2}^2$ also has this property. Therefore the nonnegative weight $(i+j-k+B_0)^2$ summed against the table is determined by its pair margins on the flag face. Zero weighted sum enforces exactly the desired restriction. A fiber starting on this subface cannot leave it.

## Why incomplete blocks contribute no kernel vectors

Orient every small triangle by increasing class and negate the rows for vertex-face pairs. The unsigned margin matrix becomes a signed boundary matrix. The crucial point is that pairs on internal edges do not accidentally mix parameters.

- A vertex-edge pair with a nonboundary edge determines its block and both displacements, hence $g$. On a boundary edge the pair records the boundary state, namely $g$ at the input or $g+d$ at the output.
- A vertex-face pair determines the block from its face. It gives $g_1=i-d_{x,1}$ and then $g_2=k-g_1$.
- An edge-face pair likewise gives $g_2=j-d_{y,2}$ and $g_1=k-g_2$.

For each block and integral $g$, temporarily complete its abstract set of flags and give absent cells coefficient zero. An internal small edge with just one incident flag present forces its coefficient to zero by its row equation. If neither flag is present the equation is automatic. If both are present their coefficients cancel in the unsigned convention, or are related by the orientation signs. The pair observations exclude all other contributions. The six flags within each face form a cycle across interior edges and the base internal adjacencies connect the faces. A single missing flag therefore forces all coefficients of that block and parameter to vanish.

In a complete transition the input flags force $g$ to lie in the rectangle and the output flags force $g+d$ to lie there. The two special vertex restrictions give the exact turns. For the caps the restricted center and radial edge fix the two parameters. Conversely the listed transitions and cap positions admit all flags, since every coordinate is in range and the sum index lies between zero and $R+S-2$. This covers negative horizontal displacement and rectangles with one row or column.

In the complete blocks, orient the six flags of each original face by its induced orientation. Their coefficients must agree. Both halves of each original edge have the same original boundary equation after accounting for their orientations. Thus each transition carries a multiple of $C$ and each cap a multiple of its three-face chain. At the first state the coefficient of the first transition equals that of the initial cap. Each intermediate state doubles the coefficient and the last cap takes negative twice the final transition coefficient. The integral kernel on the restricted face is generated by a primitive vector $r$ with starting cap coefficient 1, transition coefficients $2^j$ for $0\le j<L$, and terminal cap coefficient $-2^L$.

When the class orientation is used again, three flags per face have each sign by the parity of the six permutations. Therefore
$$
 \|r^+\|_1=3\left(3+33\sum_{j=0}^{L-1}2^j+3\cdot2^L\right)
 =108\cdot2^L-90 .
$$
The full fiber of $r^+$ lies on the restricted face. Its members are $r^++a r$, where $a$ is integral because a coordinate of $r$ is one. Nonnegativity forces $-1\le a\le0$, giving exactly the disjoint pair $r^+,r^-$. Each terminal cap flag takes just the two values zero and $2^L$ there. Set $R=S=\lfloor n/276\rfloor$ for $n\ge276$ and pad the unused labels by zero margins. This proves the cubic lower bound.

## The Boolean quadric face and its lattice

Let $P_n$ be the convex hull of the comparison vectors of total orders on $n$ labels. For $i<j$ put $y_{ij}=1$ if $i$ precedes $j$ and zero otherwise. Write $B_m$ for the Boolean quadric polytope with vertices $(x_i,p_{ij})$, where $x\in\{0,1\}^m$ and $p_{ij}=x_ix_j$ for $i<j$. In each case homogenize the vertices by adjoining a leading one. We detail the lattice property of [Maksimenko's face construction, equations (9) to (14)](https://arxiv.org/pdf/1704.06170#page=5).

In $P_{2m}$ put $a_i=2i-1$ and $b_i=2i$. For every $i<j$ impose
$$
 y_{b_i a_j}=0,\qquad
 y_{a_i b_i}+y_{b_i b_j}=y_{a_i b_j},\qquad
 y_{a_i a_j}+y_{a_j b_j}=y_{a_i b_j}.
$$
These are equality cases of nonnegativity and the lower transitivity inequalities. Set $x_i=y_{a_i b_i}$. At a vertex, $x_i=1$ forces $y_{b_i b_j}=0$ by the second equation. If $x_j=0$, then $b_j$ precedes $a_j$, which precedes $b_i$, again giving zero. In the remaining case $x_i=0,x_j=1$ the last equation forces $y_{a_i b_j}=1$ and the second gives $y_{b_i b_j}=1$. Hence
$$
 (y_{a_i a_j},y_{a_i b_j},y_{b_i a_j},y_{b_i b_j})
 =(x_i-p_{ij},x_i+x_j-p_{ij},0,x_j-p_{ij}).
$$
Every bit string occurs. List the $a_i$ of the one bits in decreasing index order, then the consecutive pairs $b_i,a_i$ of the zero bits in decreasing index order, then the $b_i$ of the one bits in decreasing index order. The four bit cases give exactly these coordinates.

Both the displayed map and its inverse $p_{ij}=x_j-y_{b_i b_j}$ are integral linear maps on their respective coordinates. They preserve height, cone lattice points and integer relations. To place $P_j$ in a larger ordering polytope fix every later label at the end in increasing order. Fixed unit entries become height coordinates upon homogenization. If a sum of cone elements lies on an exposed face, every summand belongs to that face by the nonnegative supporting functional. Thus indecomposable points and fibers computed within these faces persist in the whole configuration.

## Transferring the fiber to rankings

Use one bit per label of each class and impose $(\sum x_i-1)^2=0$ separately within each class, linearizing by $x_i^2=x_i$ and $x_ix_j=p_{ij}$. Nonnegativity on every bit string makes this a Boolean quadric face. Its vertices choose exactly one label per class. Their cross-class quadratic coordinates are exactly the three margin vectors, and within-class quadratic coordinates vanish. The individual bit rows and the height row are sums of margin rows. Thus the full table fiber is unchanged.

The preceding face map gives a move of the same degree for $P_{2(190R+328S-132)}$. With equal sides this is $P_{1036t-264}$. For a larger label budget the rectangular form allows a slight improvement in the exponent. Take $R=\lfloor n/760\rfloor$ and $S=\lfloor n/1312\rfloor$ for large $n$. Then $2(190R+328S-132)\le n$ and $L=2RS-1=n^2/(8\cdot190\cdot328)+O(n)$. Adding fixed labels gives the asserted lower bound. Redundant rows recording complementary comparisons in the ranking model do not change the fibers. The logarithmic factor in the exponent of our general ranking upper bound remains unaccounted for by this construction.

## Reproducing the finite checks

In the code directory run

```
node packed-tables.cjs
node rectangle-tables.cjs
```

The first program enumerates the flags for square sides 1, 2, 3 and 4. It checks the displacement identities, signed row sums, support, degree and rank modulo two. Its columns give the grid side, allowed cells, support size, modular rank and degree. The degrees are 126, 13734, 14155686 and 231928233894. The second program accepts two different grid lengths in its construction and prints both lengths first. It repeats the four squares and checks both orientations of side pairs $(1,5)$, $(2,3)$ and $(3,5)$. The respective degrees are 55206, 221094 and 57982058406. The two implementations share the incidence formulas. Every tested rank is one below the column count. Modular rank bounds rational rank below, while the explicit nonzero integral relation supplies the reverse bound. The proof for arbitrary sizes uses the edge equations above.
