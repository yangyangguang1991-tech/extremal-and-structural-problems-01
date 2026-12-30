# Integer decomposition and quadratic Hilbert basis height for linear ordering polytopes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A101

The linear ordering polytope has the integer decomposition property exactly through seven labels. We give a height-four obstruction on eight labels and examples at every height $k\ge4$ from nine labels onward. For the saturated cone semigroup the largest height of a Hilbert basis element satisfies
$$
 8\lfloor(n-2)/24\rfloor^2\le h_n\le\binom n2\qquad(n\ge26).
$$
In the different problem of relations among vertices we construct an indispensable binomial of degree $66\cdot2^L-60$ on $120L+16$ labels for $L\ge1$.

## Scope and prior results

A polytope has the integer decomposition property if every integer point of its $k$th dilate is a sum of $k$ integer points of the original polytope for every positive integer $k$. [Kohl, Li, Rauh and Yoshida, Theorem 5.1](https://arxiv.org/pdf/1608.03297#page=9) report the computation through seven labels and ask about all sizes. We rely on their small-size result. See also [Kohl's dissertation](https://refubium.fu-berlin.de/handle/fub188/22445) and [Sturmfels and Welker, Theorem 6.1](https://arxiv.org/pdf/1101.1597#page=17) for the earlier range through six. We have not repeated the full seven-label computation.

The negative classification combines the known Boolean quadric face and the known four-bit obstruction cited below. The high-height construction, isolated extensions and explicit relations are separate arguments. Compare [Develin and Sullivant](https://arxiv.org/abs/math/0308280) on binary graph models. A stronger growth lower bound using a two-parameter construction is given in [companion note PC-ESP-01-A102](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A102/paper.md). No classification of all holes or minimal generators is claimed.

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

## The first obstruction and its extensions

At height four in $B_4$ take four times the uniform mean of the 16 vertices. Its coordinates are $x_i=2$ and $p_{ij}=1$. This is the familiar complete-graph obstruction in [Sullivant, Lemma 2.6](https://arxiv.org/pdf/0906.1784#page=5). Its image $Y$ has within-pair coordinates 2 and across each pair of pairs the entries $(1,3,0,1)$ in the order above. If $Y$ were the sum of four orders, the four bit strings from the face would form a matrix with column sums two and pair overlaps one. Replacing each binary column $u$ by $2u-\mathbf1$ gives four nonzero orthogonal vectors in the three-dimensional space $\mathbf1^\perp$. This is impossible. Every integer point of a zero-one polytope is a vertex, so this proves failure of integer decomposition from size eight onward.

For comparison, in $B_5$ set the fifth bit to zero in this height-four point, then add $k-4$ copies of the singleton in the fifth coordinate. The pair counts with that coordinate vanish, forcing all other bits to be zero in each of its $k-4$ rows. The remaining four rows are impossible. This gives examples at all heights $k\ge4$ with ten labels. The next construction saves one label.

## Nine labels at every height from four onward

Insert one new label $c$ into orders of the eight-label face. Use masks $\sum_{i=1}^4 x_i 2^{i-1}$. For the masks in the first row of the following display insert $c$ after the indicated number of labels of the explicit order above,
$$
 \begin{array}{c|rrrrrrrr}
 \text{mask}&0&3&5&6&9&10&12&15\\
 \text{prefix length}&0&0&0&5&0&5&6&8 .
 \end{array}
$$
Take half of each resulting order. The masks are the even-parity words, so every pair of bits is uniform and deletion of $c$ gives $Y$. The numbers preceding $c$, indexed by $a_1,b_1,\ldots,a_4,b_4$, are $(1,2,2,1,2,1,2,1)$. These counts follow by taking half the sum of the eight prefix indicators. Thus the new point is integral and has height four. Increase its height to any $k\ge4$ by adding $k-4$ copies of mask zero with $c$ first. All eight prefix counts stay unchanged.

In an integral decomposition, deletion of $c$ puts every row on the same Boolean face. The sets of row indices where bit $i$ is one would be four distinct two-element sets, meeting pairwise in one element. They must form a star. Indeed two of the sets can be written $\{u,v\},\{u,w\}$. A set omitting $u$ would have to be $\{v,w\}$, leaving no fourth distinct pair meeting all three. Thus the only possible masks are 15, the four singletons and zeros. For $k=4$ even the five necessary rows do not fit.

In the zero mask or any singleton, at least two of $b_2,b_3,b_4$ precede $b_1$ by the explicit order. In mask 15 all three do. Therefore in any such row where $b_1$ precedes $c$, at least two of those three labels also precede $c$. There are two required occurrences of $b_1$ before $c$, forcing at least four other occurrences. Their specified total is three. This contradiction proves the claim also for all $k\ge5$.

## What happens on eight labels

For the particular $Y$ above, adding any one eight-label vertex produces a sum of five vertices. This finite assertion is checked by the exhaustive program below. Consequently no addition of one or more vertices to this $Y$ yields another hole in eight labels. This calculation does not classify all possible holes of $P_8$.

The program groups all orders by the eighteen slacks in the face equations, using left side minus right side for the transitivity constraints. Each slack is zero or one and the target $Y$ has zero slacks. For an added order $v$ the required nonzero slack sets of the five rows must partition the nonzero slack set of $v$. The search tries subsets containing the first remaining bit. For the other ten coordinates it uses the four within-pair comparisons and the six $b_i,b_j$ comparisons, packed in base eight since summing at most five rows causes no carries. Tables of up to four zero-slack rows close the search. These search choices affect only the speed of finding witnesses. Each witness is checked directly by adding all 28 unpacked comparison coordinates and comparing to $Y+v$. The program also checks that the added orders are 40,320 distinct permutations.

## Quadratic growth of Hilbert basis height

For a lattice polytope $P$ let $S(P)$ consist of $(k,z)$ for integer $k\ge0$ and $z\in kP\cap\mathbb Z^D$, with $0P=\{0\}$. Its nonzero elements indecomposable under addition form the Hilbert basis. For $P_n$ the vertex group is the whole lattice since swapping two adjacent labels changes only their mutual comparison. This gives every height-zero unit vector and any vertex supplies height one. For $B_m$ use differences from the empty, singleton and pair strings.

In dimension $D=\binom n2$ every cone point is a nonnegative combination of at most $D+1$ homogenized vertices. Otherwise a dependence permits movement until one positive coefficient vanishes. In an indecomposable lattice point of height above one every coefficient must be less than one, since a vertex could otherwise be subtracted. Thus the maximum height $h_n$ is at most $D$ for $n\ge2$.

For the lower bound take the eight-cycle with opposite vertices also joined. Color the cycle edges alternately $A,B$ and the four diameters $C$. Each vertex is incident with one edge of each color. The graph is connected and has the odd cycle $0,1,2,3,4,0$. It has no triangle since the diameters are disjoint and opposite vertices have no common cycle neighbor.

For each edge introduce $t\ge1$ bits, respectively $X_{e,i},Y_{e,j},Z_{e,k}$ according to color, with indices from zero through $t-1$. Add a carry bit $s$, giving $12t+1$ bits. In the Boolean quadric polytope impose three sets of face equations by linearizing quadratic expressions via $x_i^2=x_i$ and $x_ix_j=p_{ij}$.

- Require one selected bit per color by setting $(\sum X-1)^2$ and the other two analogous squares to zero.
- Exclude disjoint selected edges by setting their cross-color products to zero. Three pairwise incident distinct edges must meet at a single vertex $v$, since there are no triangles.
- Put $I=\sum iX_{e,i}$, $J=\sum jY_{e,j}$, $K=\sum kZ_{e,k}$ and $u=I+J-K-ts$. Impose $u(u+1)=0$. This expression is nonnegative on every bit string because $u$ is integral.

All conditions thus arise from nonnegative affine functions on the polytope. The face vertices have labels $(v,i,j,\delta)$ with $\delta=0,1$ and
$$
 k=(i+j+\delta)\bmod t,\qquad s=\lfloor(i+j+\delta)/t\rfloor .
$$
The carry lies in $\{0,1\}$ and distinguishes the two choices even for $t=1$.

Take half the sum of these $16t^2$ homogenized vertices, obtaining $H$ of height $8t^2$. Every nonzero cross-color coordinate fixes the common vertex and two indices. Either choice of $\delta$ determines exactly one third index, so this coordinate occurs twice before halving. Same-color products vanish. Each single bit and its product with $s$ occur equally often over the two endpoints of the associated edge. The carry count repeats over eight vertices. Hence $H$ is integral.

Write any nonnegative real representation of $H$ on this face with coefficients $\lambda_{vij\delta}$. The three cross-color coordinates with $k=i+j\bmod t$ give
$$
 \lambda_{vij0}+\lambda_{vij1}=
 \lambda_{vij0}+\lambda_{vi,j-1,1}=
 \lambda_{vij0}+\lambda_{v,i-1,j,1}=1 .
$$
Indices are cyclic. Thus $\lambda_{vij1}=\alpha_v$ depends only on $v$. For an $A$ edge $e=vw$ use $X_{e,0}s$, which at each endpoint occurs only for $i=0,j=t-1,\delta=1$. Use $Y_{e,0}s$ similarly for color $B$. For color $C$ use $Z_{e,t-1}s$, requiring $i+j+\delta=2t-1$, attained only at both largest indices and $\delta=1$. These coordinates are one in $H$, yielding $\alpha_v+\alpha_w=1$ on every edge. The odd cycle and connectivity force all coefficients to be $1/2$.

If $H$ were a sum of two cone lattice points, combining representations places each coefficient of the first summand between zero and $1/2$ by uniqueness. Each nonzero cross-color coordinate involves two coefficients with integral sum, so both are zero or both are $1/2$. The three comparisons above link both choices of $\delta$ and then neighboring cyclic indices in both directions. The special carry coordinates link neighboring vertices. All coefficients of the first summand therefore agree, proving indecomposability. The integral face map gives $h_n\ge8t^2$ for $n\ge24t+2$.

## An indispensable move from a sequence of doubling maps

For a homogeneous integer configuration $A$ the fiber at $b$ consists of nonnegative integer vectors $q$ with $Aq=b$. A Markov basis is a set of integral kernel moves connecting every fiber without leaving it, with either direction of a move allowed. If a fiber consists of two vectors with disjoint supports, their difference is indispensable up to sign. Indeed the two points must be directly connected. Equivalently the corresponding binomial is required up to scalar in every binomial generating set of the toric ideal. In the grading by $A$ a generating binomial acting in this fiber has a monomial multiple whose two terms are precisely these two monomials. Coprimality makes the multiplier constant.

Take disjoint oriented triangular cycles $U^h$ for $0\le h\le L$ and oriented six-cycles $W^h$ for $0\le h<L$, with cyclic indices. Fill just the two end triangular cycles with faces $Q_0,Q_L$. At level $h$ abbreviate $u=U^h$, $w=W^h$, $z=U^{h+1}$. For each $i=0,1,2$ take the three ordered faces
$$
 [u_i,w_{2i},w_{2i+1}],\quad [u_i,w_{2i+1},w_{2i+2}],\quad
 [u_i,w_{2i+2},u_{i+1}].
$$
Their oriented sum over $i$ is $D_h$. For each $j=0,\ldots,5$ take
$$
 [w_j,w_{j+1},z_{j+1}],\qquad [w_j,z_{j+1},z_j].
$$
Their sum is $E_h$, with $z$ indices reduced modulo three. Cancellation gives $\partial D_h=W^h-U^h$ and $\partial E_h=W^h-2U^{h+1}$. The factor two comes from the six-cycle going around the terminal triangle twice. Hence the chain
$$
 R=Q_0+\sum_{h=0}^{L-1}2^h(D_h-E_h)-2^L Q_L
$$
is closed. Within each of $D_h$ and $E_h$, every cross-layer edge has exactly two opposite incidences, and the faces link cyclically across these edges. The coefficients of any closed chain are therefore constant on each piece relative to its indicated orientation. The edges of $W^h$ force opposite coefficients on the two pieces. The successive triangular cycles force doubling from the first cap and determine the last cap. Thus the rational kernel is one-dimensional, and the first coefficient one makes $R$ the primitive integral generator.

There are $9L+3$ vertices, $30L+3$ edges and $21L+2$ faces. The edge count includes $3(L+1)+6L$ cycle edges and $9L+12L$ cross-layer edges. In the barycentric subdivision the $m=60L+8$ vertices are the nonempty original simplices, colored by dimension. Two distinct vertices are adjacent exactly when comparable by inclusion. Each three-clique is therefore a flag, one of the six triangles subdividing an original face.

With induced orientations the internal edges force equal coefficients on all six pieces of each original face. The two halves of an original edge recover the same boundary equation. The integral kernel thus remains generated by the subdivision of $R$. Reorient the small triangles and their edges by increasing color. Negating the rows of color pair $(0,2)$ turns the signed boundary into unsigned incidence. On each original triangle three flags have each orientation, as the six permutations have opposite parities in equal numbers. Thus the new primitive vector $r$ has three positive and three negative entries of the original absolute size per face.

In $B_m$ impose $(\sum x_i-3)^2=0$ and $x_i x_j=0$ for every nonedge of the subdivision. Linearization gives a face by nonnegativity on all bit strings. Its vertices are precisely the flags. The quadratic rows are the unsigned incidence matrix together with zero rows. Each linear row is half the sum of incident edge rows, and the height row is one third the sum of all edge rows. These additions leave the kernel unchanged.

Every other vector in the fiber of $r^+$ has the form $r^++a r$ for integral $a$. Nonnegativity gives $-1\le a\le0$, so just $r^+$ and $r^-$ occur. Their supports are disjoint and the degree is
$$
 \|r^+\|_1=3\left(1+2^L+21\sum_{h=0}^{L-1}2^h\right)
 =66\cdot2^L-60.
$$
The face map transfers the indispensable binomial to $P_{120L+16}$. Recording the two comparison directions in a ranking model only adds rows equal to height minus an existing comparison, preserving fibers.

## Finite checks

Run from the code directory with Node.js.

```
node linear-orders.cjs
node order-extension.cjs
```

Among 40,320 orders the first program finds 16 face vertices, and 136 distinct two-order sums. No pair of sums gives the obstruction. It checks graph counts and parity for $t=1,2,3,5,11$ at heights 8, 32, 72, 200 and 968. For $L=1,2,3,6$ it verifies the cycle, face counts and degrees 72, 204, 468 and 4164. Ranks modulo two (22, 43, 64, 127) give rational lower bounds matching the cycle upper bounds. The second program checks all 40,320 five-row certificates and the nine-label inequalities.
