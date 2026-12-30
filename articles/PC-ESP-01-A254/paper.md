# Minimum vertex counts for indecomposable polytopes with decomposable three-faces

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A254

## The question and the published record

A polytope $P$ is indecomposable if both summands in every Minkowski expression $P=U+V$ are translates of nonnegative multiples of $P$, including a point. Write $\mathcal D_d(P)$ for the set of integers $2\le k<d$ such that every $k$-face is decomposable. For indecomposable $P$ let $n_d(S)$ be the least number of vertices with $\mathcal D_d(P)=S$, as in [Pineda-Villavicencio, Problems 1.7 and 1.10](https://arxiv.org/pdf/2612.14887#page=3). In this article write $n_d=n_d(\{3\})$.

The starting paper leaves admissibility of $\{3\}$ in dimension five open in Corollary 1.9. [AE Studio, iis:2612.01589, introduction and Theorem 3](https://isitsolved.com/journal/2612.01589/smaller-indecomposable-polytopes-whose-decomposable-faces) credits [Y. Shmalo](https://doi.org/10.5281/zenodo.25158596) with the higher-dimensional existence theorem and the bound 69 in dimension five. We rely on the former account for that attribution. AE Studio gives explicit examples with 13 and 31 vertices in dimensions four and five. Its note is an unrefereed computational preprint. We independently check its numerical examples below. The four-dimensional upper bound and the existence classification are prior work.

Our bounds are

$$
 \boxed{n_4=13,\qquad 17\le n_5\le29,\qquad 22\le n_6\le60,}
$$

$$
 \binom d2+7\le n_d\le 18\cdot2^{d-4}+1\qquad(d\ge5).
$$

The proof of the four-dimensional minimum uses a finite incidence enumeration followed by geometric exclusions. The 29-vertex construction uses a height vanishing on an entire facet. We give explicit data, two implementations of the small incidence test and a separate rank check of the new five-dimensional example. We also give a one-inequality deformation of Pineda-Villavicencio's family with an exact count of the affected three-faces. The higher minima are left open.

## Deformations and support numbers

For a full-dimensional polytope $P$ in dimension $d$ let $L(P)$ consist of maps on the vertices satisfying $\phi(v)-\phi(w)\in\mathbb R(v-w)$ on every edge. The linear criterion of [Pineda-Villavicencio, Section 2.1](https://arxiv.org/pdf/2612.14887#page=6) gives indecomposability precisely when every such map is $v\mapsto b+\lambda v$. Write $\delta(P)=\dim L(P)-d$. The quotient removes translations and keeps the scaling direction. When restricting to a lower-dimensional face one may subtract one value, since edge paths place the remaining values in the parallel linear space.

Here is the support formulation. For facet equations $a_i\cdot x=b_i$ let $h_i$ be the constant value of $a_i\cdot\phi(v)$ on the facet, constant by edge connectivity. Conversely the equations $a_i\cdot\phi(v)=h_i$ on all facets incident to $v$ determine a unique value when consistent, since the normals there span. They preserve edge directions because the normals along an edge have common kernel the edge line. At a vertex on $s$ facets this imposes $s-d$ independent local constraints on $h$, although different vertices may give dependent constraints.

Indeed a summand gives such a map by assigning its exposed vertex in each vertex cone. Along a common edge the two summands can vary only parallel to that edge. Conversely perturb the supports by $\pm\varepsilon h$ for sufficiently small positive $\varepsilon$. The assigned points $v\pm\varepsilon\phi(v)$ keep incident equalities and all other inequalities strict. The old normal cones cover the space and on each of them these points still maximize the corresponding functional. The two resulting support functions sum to twice the original, giving the criterion. Homotheties and translations occupy $d+1$ dimensions. In particular a simple polytope with more than $d+1$ facets is decomposable.

A triangle forces one scalar on its three edges by closing the vector sum. A polygon of at least four sides is decomposable, since closure imposes only two equations on its edge scalars. In a polygon, if a common scalar has been forced except on a single edge or two adjacent edges, closure forces that same scalar on the remainder. These facts use signed real scalars throughout.

## Facts in dimension three

A decomposable three-polytope has at least six vertices, and at six is combinatorially a triangular prism. We use [Przeslawski and Yost, Theorem 9](https://matematicas.unex.es/~extracta/Vol-31-2/31J2Przeslawski%28color%29.pdf#page=14), who also credit Kallay's earlier theorem. No pyramid over a polygon is decomposable. Its side triangles share edges successively and force every edge scalar equal. A decomposable three-polytope thus has at least two vertices outside each polygonal facet. In any higher-dimensional polytope whose three-faces are decomposable, the same two-vertex omission holds for every facet of every face of dimension at least three. A one-vertex omission would give a pyramid, hence a three-dimensional pyramid by taking a two-face in the base.

Conversely at most three triangular faces suffice for decomposability in dimension three. With $v,e,f$ vertices, edges and facets, $2e\ge4f-3$, hence $2e\ge4f-2$. Euler gives $v\ge f+1$. The space of compatible supports has dimension at least $f-2e+3v=4+v-f\ge5$, proving the claim.

We also need a restriction in the other direction. A decomposable three-polytope must have at least three nontriangular facets. Otherwise delete their vertices in the dual graph. The remaining triangle adjacency graph is connected by Balinski's theorem in dimension three. The triangles force a common scalar on all edges except possibly the unique common edge of the deleted facets. Polygon closure handles that edge too.

## Incidences below thirteen vertices

Suppose an indecomposable four-polytope on $v\le12$ vertices has decomposable facets and some triangular face. Its smallest facet size $h$ satisfies $6\le h\le(v+3)/2$ because a triangle is the intersection of two facets. Hence $9\le v\le12$ and $h=6$ or 7. There are at least seven facets. Five give a simplex. For six, polarize after translating the origin inside. The six dual vertices have one affine dependence. A zero coefficient would leave the other five vertices in a hyperplane, making the dual and hence the original a pyramid. With no zero coefficient every proper subset is affinely independent, the dual is simplicial, and the original is simple, hence decomposable.

Distinguish a smallest facet $H$. At six vertices use the prism. At seven vertices let $p$ be its number of polygons, and let $t,q,f$ count triangles, quadrilaterals and pentagons. Larger polygons would make a pyramid. Euler and minimum degree three give $p\ge6$. Summing polygon sizes gives $t-f=2p-10$. Since $q+f\ge3$, we have $p\le7$. The following finite procedure, implemented in **four-minimum.cjs**, requires only necessary incidence conditions.

For each possible size list choose subsets of seven vertex labels, in increasing order of size. Any two polygons meet in at most an edge. Two common vertices specify that edge, which cannot occur in a third polygon. There must be $p+5$ edges, at least three per vertex, with two at each incident polygon corner. Permutations preserving all previously selected subsets may reorder labels in each block of equal membership. Choose an initial segment of each block and split the block by the choice. For a block mask $b$ and proposed subset $x$, if both parts are nonempty the lowest bit of the excluded part must exceed the entire included mask. This condition is equivalent to the initial segment rule. Every extension can be relabeled accordingly. Remove duplicates by trying the $7!$ label permutations. This leaves seven tables. In each table start at each triangle and propagate the polygon closure rule. If all edge scalars are forced equal from some starting triangle, the table is excluded. The three remaining polygon lists are encoded with bit zero first as

$$
 (7,25,43,85,102,120),\quad (7,11,112,53,89,110),\quad
 (7,11,13,112,54,90,108).
$$

For each polygon of $H$ choose the other facet through it by adjoining a subset of the $v-h$ outside labels. Again take initial segments within blocks, now of the outside labels. Each further facet meets $H$ in an edge, a vertex or the empty set. List all such traces with all outside subsets and select arbitrary subfamilies in increasing list order. The recursion includes the choice to stop at every stage. All facet sizes must lie between $h$ and $v-2$. Each pair omits at least two vertices from each member in its intersection. Any three facets share at most two vertices, since a ridge is in exactly two facets. At a six-vertex facet keep the prism restrictions, including two disjoint triangles and three quadrilaterals. For any potential neighbor the prism tests use only upper counts and disjointness until the list is complete.

For a full table on $m$ facets, every vertex is the intersection of its incident facets, at least four in number. Write $s_i$ for these numbers. We require

$$
 \sum_i (s_i-4)\ge m-5,
$$

since an indecomposable table needs support constraint rank $m-5$. Intersections of pairs of facets containing at least three vertices give precisely the polygons. In each facet reconstruct the edges by intersecting polygons. Test Euler's formula, the sum of polygon sizes, uniqueness of each edge as a polygon pair, degree two at each polygon corner, and the edge condition on every two-vertex trace of another facet. Apply the prism and triangle propagation tests again. All count and membership tests are integral. The explicit bit limit is guarded by an exception and is never reached.

The numbers reaching the end of these preliminary tests are zero for nine and ten vertices, 21 for eleven and 348 for twelve. The counts are for labeled extensions with the stated partial symmetry reduction. A table here need not be realizable.

## Three reasons for discarding tables

**Support dependence.** At a vertex on five facets sharing four of them with another vertex, those four normals span exactly three dimensions. They annihilate the line of the two vertices, and adding the fifth normal must give rank four. The single compatibility relation thus uses only the four common supports. Count at most one relation per distinct such group, using one group per eligible vertex. Other vertices contribute at most $s_i-4$. A facet missing altogether from the potential supports of those relations can have its support moved independently. This cannot be a homothety since two vertices off it are fixed and the change is nonzero. This argument eliminates all 21 tables at eleven and 165 at twelve. In three further twelve-vertex tables the rank bound after removing duplicate relations is less than $m-5$.

**Tetrahedral section.** Suppose all four triples on four vertices are polygonal faces. Their convex hull is a tetrahedron. In fact a fourth point coplanar with a triangular face would lie on its exposing hyperplane and hence in that triangle, which is impossible. In the affine three-space of the tetrahedron its four triangles support the section of the polytope, so the section equals the tetrahedron. If all other vertices lay on one side, it would be a facet. If there are vertices on both sides, no edge between the two sides is possible, because its intersection with the section is a convex combination of the four distinguished vertices, contradicting that the edge is a face. Thus the graph on the other vertices must be disconnected. In 144 more tables a tetrahedron with connected remainder violates this condition.

**A direction-preserving map.** The remaining 36 tables divide equally between two incidence types. The verifier finds a facet bijection and checks the counts of vertices with each membership pattern under it. This is equivalent to a vertex relabeling. With hexadecimal vertex labels, rows of the following array describe both representatives.

$$
 \begin{array}{cccc}
 0&1&2&9\\
 3&4&5&\mathrm a\\
 6&7&8&\mathrm b
 \end{array}
$$

For each pair of rows the only edges between them are the four matching column edges. Any two of these four edges together span a quadrilateral face, with the possible exception of the pair in the first and last columns. The first two columns are triangular faces. These are explicit incidence checks on the two tables. We show that these properties alone force decomposability, regardless of metric realization.

For rows $i,j$, the projective lines of the first three matching edges are pairwise intersecting. They cannot be coplanar, since the plane of a quadrilateral face intersects the polytope exactly in that face. Hence they concur at a projective point $q_{ij}$, possibly at infinity. The same proof for the last three edges gives the same point using the middle two. The three points $q_{12},q_{23},q_{31}$ belong both to the projective plane of the first column and to that of the second. These planes are distinct, again by faciality. Their intersection has projective dimension at most one. Choose nonzero homogeneous representatives $Q_{ij}$ in five coordinates. There is a nontrivial relation

$$
 c_{12}Q_{12}+c_{23}Q_{23}+c_{31}Q_{31}=0 .
$$

Choose vectors $M_i=(b_i,-a_i)$ with the three cyclic differences $M_i-M_j=c_{ij}Q_{ij}$. On row $i$ assign $\phi(x)=b_i+a_i x$. This preserves all edges in a row. For a cross edge $xy$ from $i$ to $j$, the difference $M_i-M_j$ lies in the span of $(x,1),(y,1)$. If its coefficients are $\mu,\nu$ then $\phi(x)-\phi(y)=(a_i+\mu)(x-y)$. The three maps cannot be restrictions of one homothety. A row contains two distinct points and the $M_i$ are not all equal. This finishes the twelve-vertex exclusion.

## A quadratic lower bound

In the entire face lattice of a polytope with decomposable three-faces, each facet of a $k$-face misses at least $k-1$ of its vertices for $k\ge3$. At three this is the omission of at least two vertices proved above. Given a facet $F$ of a $k$-face, any other facet $G$ of that $k$-face has at least $k-2$ vertices outside $F$. Indeed $G\cap F$ is a proper face of $G$ and the claim holds for $G$ by induction. If only $k-2$ vertices were outside $F$, all would belong to every other facet. This gives at least two distinct vertices with identical facet incidences, an impossibility. This proves the induction. For a polytope with no triangular faces one can begin in dimension two with two omissions and obtain $k$ omissions in every dimension $k\ge2$.

In particular a triangle-free four-polytope has at least thirteen vertices. A three-face without triangles has at least eight, since $2e\ge4f$ and $2e\ge3v$ imply $v\ge8$ by Euler. At eight all its polygons are quadrilaterals. A four-polytope with at most twelve vertices and no triangles would therefore have twelve vertices and eight in every facet. Two facets meet in at least four vertices, necessarily a quadrilateral. Their omitted four-sets are disjoint. The vertices in any one of those sets again have identical facet incidences.

By the four-dimensional result above and the explicit upper example verified below, the least size with $\mathcal D_4=\{3\}$ is thirteen. In any higher dimension with $\mathcal D_d=\{3\}$ there is an indecomposable four-face. It either contains a triangle and falls under that lower bound or is triangle-free. Extend it along any complete flag up to the whole polytope. Summing the omissions gives

$$
 n_d\ \ge\ 13+\sum_{k=5}^d(k-1)=\binom d2+7 .
$$

## Lifting over a face

Let $B$ be indecomposable of dimension at least four with all three-faces decomposable. Let $h$ be affine and nonnegative on it, vanishing exactly on a nonempty proper face $F$. Suppose that each triangle in $B$ is either disjoint from $F$ or contained in $F$. Form

$$
 D(B,h)=\{(x,t):x\in B,\ 0\le t\le h(x)\}.
$$

This uses the height construction underlying the vertex lifts attributed to Shmalo in [AE Studio, Section 2](https://isitsolved.com/journal/2612.01589/smaller-indecomposable-polytopes-whose-decomposable-faces). Here we allow higher-dimensional zero faces and analyze the three-faces directly.

The two endpoint copies of $B$ are facets. All vertices are endpoints over vertices of $B$, by expressing $x$ as a convex combination on the base and using affinity of $h$. Thus the count is $2f_0(B)-f_0(F)$. On each copy an edge map is homothetic. After subtracting its restriction on the bottom, the map is zero on the bottom. On the top it is a homothety vanishing at a point above $F$. The edges over vertices outside $F$ are vertical, so the horizontal components there must vanish too. A nonzero scaling would have a nonzero horizontal component at each such vertex. This proves indecomposability.

Maximizing a functional with nonzero coefficient of $t$ gives an endpoint face. A zero coefficient gives the full inverse image of a base face. A three-face outside the copies must therefore lie over a polygon $P$ on which $h$ is not identically zero. If $P$ is triangular it avoids $F$ and its lift has just two triangular facets. Otherwise neither endpoint polygon is triangular. A triangular side occurs precisely over an edge with just one endpoint in $F$. The zero face in $P$ is empty, a vertex or an edge, hence there are at most two such sides. All these three-faces are decomposable by the count above. The same description gives the graph and identifies every new triangle as the lift of an edge crossing the zero face. Any triangle already present persists on the bottom.

## Twenty-nine vertices in dimension five

Use coordinates $(x,y,z,w)$ and write $B$ by the following rows $(a,b)$ denoting $a\cdot(x,y,z,w)\le b$. The first four rows give the two unit intervals. These inequalities were found by varying the integer coefficients of the base inequalities in [AE Studio, Table 1](https://isitsolved.com/journal/2612.01589/smaller-indecomposable-polytopes-whose-decomposable-faces). The fifth row and the upper bounds are changed and there is an additional cut.

$$
 \begin{array}{rrrr|r}
 -1&0&0&0&0\\1&0&0&0&1\\0&-1&0&0&0\\0&1&0&0&1\\
 -1&1&2&-9&0\\-2&-1&2&-1&0\\-1&1&2&1&12\\
 4&-4&3&1&12\\0&0&-1&0&0\\0&-1&1&0&2
 \end{array}
$$

The exact check gives face vector $(18,41,33,10)$, nine triangles, only decomposable facets and $\delta(B)=1$. The fifth facet has seven vertices and splits no triangle. Use

$$
 h=x-y-2z+9w.
$$

The lift has $36-7=29$ vertices and $\mathcal D_5=\{3\}$. In an irredundant description drop the fifth row after adding $0\le t\le h$. Direct enumeration gives $(29,82,90,46,11)$, 24 triangles and two indecomposable facets. The numbers of three-faces with zero, one, two and three triangular facets are $12,0,30,4$ respectively.

## Two lifts of the sixteen-vertex base

Use the four-dimensional base $Q$ of [AE Studio, Table 1](https://isitsolved.com/journal/2612.01589/smaller-indecomposable-polytopes-whose-decomposable-faces). In the preceding array replace rows five, seven and eight by $(0,0,1,-1,0)$, $(2,1,2,1,12)$ and $(3,-1,1,1,10)$ respectively, and delete row ten. The check finds face vector $(16,36,29,9)$, eight triangles, decomposable facets and $\delta(Q)=1$. The vertices

$$
 v=(1,1,0,0),\qquad u=(1,0,0,7)
$$

are nonadjacent and occur in no triangle. First lift over $v$ as in the cited construction of the 31-vertex example, using $h_1=2-x-y+w$. For the second lift take $h_2$ to be the sum of the slacks of all inequalities of $Q$ tight at $u$, pulled back by projection. Its zero face is the entire vertical edge over $u$. No triangle of the first lift meets this edge, because the only new triangles lie over edges incident to $v$. Thus the second lift has $2\cdot31-2=60$ vertices. It contains an indecomposable face in each dimension four and five, has a triangle and is itself indecomposable. This proves the asserted bound in dimension six.

## An indefinitely iterable construction

Let $E$ use the rows of $B$ except for rows five through eight and ten, which become

$$
 \begin{array}{rrrr|r}
 0&0&0&-5&0\\-5&-1&2&-1&0\\2&1&2&1&12\\
 3&-3&3&1&12\\0&-2&1&0&1
 \end{array}
$$

Its face vector is $(19,43,34,10)$. The check gives nine triangles, all facets decomposable and $\delta(E)=1$. Label vertices by masks of tight rows, the first row being the low bit. The four vertices $329,646,278,282$ lie in no triangle, and only the last two are adjacent among these four.

Call a vertex free if no triangle contains it. A lift vanishing just at a free vertex can use the sum of the slacks of its incident facets. For any induced subgraph of free vertices, delete the chosen vertex and its neighbors. Each remaining vertex now has two free copies. The induced graph on them is the Cartesian product of the remaining graph with an edge. Indeed each new triangle lies above an edge incident with the chosen vertex. Edges in the lift either lie on an endpoint copy or are vertical by the functional description.

Lift first at 329, then at either copy of 646. The two ends of the original free edge now have four copies each, forming a three-cube. Lift at any of its vertices. Deleting the closed neighborhood leaves a three-leaf star, so after doubling we have the product of that star with an edge. It has eight vertices and minimum degree two. The next lift at a degree-two vertex gives ten tracked free vertices. These tracked graphs are induced subgraphs of cubes, since deletion and taking the product with an edge preserve that property.

An induced subgraph of a cube with minimum degree $s$ has at least $2^s$ vertices. Induct on $s$ by splitting on a varying coordinate, losing at most one neighbor on each side. At size $m\ge10$ choose a vertex of degree at most $\lfloor\log_2 m\rfloor$ within the tracked graph. At least

$$
 2(m-1-\lfloor\log_2 m\rfloor)\ge m
$$

vertices remain after deletion and doubling. The process continues in all dimensions. The bases in each lift preserve the nested indecomposable faces, and the three-face test continues to hold. Each step doubles the full vertex count and subtracts one. Starting with 19 gives the stated uniform upper bound.

## A separate construction by changing one inequality

We include a geometrically distinct realization of $\{3\}$, with precise control of the affected faces. Set $I=\{0,\ldots,d\}$, $J_0=\{2,\ldots,d\}$ and $\lambda_*=(d-2)/(d-3)$ for $d\ge5$. In the plane $\sum y_i=d-2$ take

$$
 y_i\le1,\qquad y_i+y_j\ge0\quad(\{i,j\}\ne\{0,1\},\ i<j),\qquad
 \lambda y_0+y_1\ge0,\qquad 1\le\lambda\le\lambda_* .
$$

Call the polytope $P(\lambda)$ and the upper and lower facets $U_i,L_{ij}$. At one this is $\mathsf R_d$ of [Pineda-Villavicencio, Theorem 3.2](https://arxiv.org/pdf/2612.14887#page=9). We use the theorem that $\mathsf R_k$ is indecomposable with quadrilateral two-faces for all $k\ge4$. The constant point is strict, the lower bounds give $y_i\ge-1$ and each listed inequality defines a facet. For $U_i$ distribute the remaining sum equally. For $L_{ij}$ take one small negative coordinate with the paired coordinate determined by equality and distribute the remainder equally among the others.

At most one coordinate is negative. Nonnegative vertices are the zero-one points with zero set $T$ of size three. Two fractional coordinates allow opposite perturbations and one contradicts integrality of the sum. At such a point the three lower equalities on $T$ are independent there, determining all coordinates along with the active upper bounds.

For a negative coordinate $y_i=-t$ the other intervals are $c_j t\le y_j\le1$, where $c_j=1$ except $c_1=\lambda$ if $i=0$ and $c_0=1/\lambda$ if $i=1$. When these intervals are nondegenerate a vertex uses an endpoint in every interval by the count of active constraints. If $J$ is the set using the lower endpoint and $r=|J|$, then

$$
 t\left(\sum_{j\in J}c_j-1\right)=r-2 .
$$

For $r=0$ this would give two. For $r=1$ a positive solution would exceed one. For $r=2$ it gives zero. Thus $r\ge3$. For $i\ne0$ each choice gives $0<t<1$. For $i=0$ the restriction $\lambda t\le1$ is

$$
 (r-3)\lambda\le r-2\quad(1\in J),\qquad
 (r-2)\lambda\le r-1\quad(1\notin J).
$$

All choices persist until the terminal value. Degeneracy at $t=1$ for $i\ne0$ would give sum at least $d-2+1/\lambda$. For $i=0$ at $\lambda t=1$ the sum is at least $1+(d-2)/\lambda$, possible only at $\lambda_*$ with all other coordinates at the lower endpoint. Exactly two vertices coalesce, both with $i=0$, for $J=I\setminus\{0\}$ and $J=J_0$. Their common $d-1$ labels $L_{0j}$ for $j\in J_0$ specify the collapsed edge $e$ between simple vertices. Its extra endpoint labels are $L_{01}$ and $U_1$. The new active labels are their union. The final number of vertices is

$$
 \binom{d+1}3+(d+1)\sum_{r=3}^d\binom dr-1 .
$$

## What the contraction does to faces

A positive-dimensional final face cannot have both extra labels because their intersection is just the merged vertex. Using all common active labels of the face in the original polytope therefore gives exactly its vertices under the identification, by the lists just proved. No extra facet can contain the original intersection, since incidence is preserved on passing to the final vertices. Dimensions agree. To see this, use any vertex other than the merged one. At a simple vertex the labels are independent. At a zero-one vertex the $d+1$ active labels have just one relation modulo the sum equation, with every coefficient nonzero. Indeed on a usual triple the sum of coordinates is half the sum of the three pair forms. On a special triple the analogous formula is

$$
 y_0+y_1+y_j=\frac{(\lambda y_0+y_1)+(y_0+y_j)+\lambda(y_1+y_j)}{1+\lambda}.
$$

Thus every proper subset of its labels is independent in both polytopes.

Each face through $e$ of dimension at least two survives with the same dimension and with its endpoints identified. Its labels belong to the common $d-1$ labels. Their intersection contains exactly the images of its vertices and has an unmerged vertex where the rank computation applies. Distinct such faces remain distinct since the identification on vertex sets containing both endpoints is injective. Inclusion of positive-dimensional final faces gives inclusion of their original intersections by reversal of label sets.

Consequently precisely the quadrilaterals through $e$ become triangles. There are $d-1$ by simplicity at an endpoint. A three-face containing a triangle must come from a three-face through $e$, and each such original three-face has two polygons through that edge. Thus precisely $\binom{d-1}2$ final three-faces have two triangles each, and all other three-faces have none. The count follows by choosing the two additional incident edge directions at a simple endpoint. All three-faces are decomposable. Setting $y_0=1$ and another $d-k-1$ coordinates to one gives $\mathsf R_k$ for $4\le k<d$. Indeed the remaining ordinary inequalities imply the redundant lower bounds by $-1$.

## Rigidity of the contracted polytope

Translate an edge map so its values sum to zero in coordinates. Write $a_i$ for the constant $i$th component on $U_i$. Subtract $\mu y+b$ with $\mu=\sum a_i/3$ and $b_i=a_i-\mu$ to make those components zero while retaining the sum constraint. Write $h_{ij}$ for the value of the corresponding lower form on the map, using the special coefficient at $01$. Each ordinary zero triple $i,j,k$ gives $h_{ij}+h_{ik}+h_{jk}=0$.

On a complete graph of order at least five these equations kill all edge values. Fix $k,l$ and compare triangles on a shared edge $ij$. The differences $h_{ik}-h_{il}$ and $h_{jk}-h_{jl}$ are opposite for any two of at least three remaining vertices, hence zero. All edge values agree and are zero. Apply this on $I\setminus\{0\}$ and $I\setminus\{1\}$. At a special zero triple $0,1,j$ the two ordinary forms give $\phi_0=\phi_1=-\phi_j$, and their sum is zero. Thus $h_{01}=0$ as well. Full rank at each vertex forces the normalized map to vanish, proving indecomposability. In dimension five the construction gives 115 vertices, with the predicted local face counts.

## Reproducing the finite arguments

Run these commands in the code directory with standard Python and Node.js. The lower-bound programs need no files from the upper-bound examples.

```
node four-minimum.cjs
node incidence-audit.cjs
python -B small-faces.py
node wedge29.cjs
node 151-verify.cjs
```

The first program performs the facet-extension argument. For twelve vertices it tests 38531 extensions with at least seven facets after incremental pruning, retains 348 and records the five elimination counts $165,3,144,18,18$. The second builds the seven-vertex possibilities by attaching ordered cycles along open edges, starting from a triangle. A new polygon may intersect older polygons only in a common edge or less. Label new vertices by order of first appearance. The dual graph is connected, so taking the first unfinished edge always permits continuation of a true boundary until complete. For a fixed smallest facet this program assigns the outside vertices sorted membership columns across all the polygon neighbors, then adds further facets. It reconstructs edges from polygon intersections and searches for the three-row arrangement directly. It gives the same counts, combining the last two as 36.

The rational program reads the numerical inequalities from its own arrays. In particular its first two examples reproduce [AE Studio, Tables 1 and 2](https://isitsolved.com/journal/2612.01589/smaller-indecomposable-polytopes-whose-decomposable-faces) from the inequalities without using the supplied vertex lists or verifier. It checks boundedness by full normal rank and by rejecting recession directions on every line cut out by $d-1$ independent normals. These suffice since a nonzero pointed polyhedral recession cone would have an extreme ray. It solves all full-rank $d$-subsystems, filters and deduplicates vertices, then closes the facet sets under intersection and computes affine dimensions. For each face, fix one map value at zero and assign one scalar per edge. Integrate along a spanning tree, impose the vector equations on all edges and compute the nullity over the rationals. This gives exactly $\delta$ because fixed translations remove the only freedom after the edge increments are known. The 13-vertex example has face vector $(13,29,24,8)$, ten triangles and no indecomposable facet. This supplies the upper half of the four-dimensional equality. The 31-vertex example has vector $(31,87,94,47,11)$.

The separate 29-vertex check enumerates all $\binom{11}5=462$ bases using integral elimination. Signed minors impose support compatibility at the nonsimple vertices. Rank five modulo 1009 gives rank at least five over the rationals, leaving only the six homothety and translation dimensions. The cofactor matrices have order at most six and entries bounded by nine, so the ordinary integer sums in their evaluation have absolute size at most $6!\,9^6<2^{53}$. Other coordinate elimination uses arbitrary precision. The final program checks the one-inequality deformation in dimension five on 20349 bases. Its face vector is $(115,329,330,135,21)$, with four triangles and six three-faces containing two each. The support rank is 15 modulo 1009.
