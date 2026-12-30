# Cubical faces and minimal empty intersections in flag simple polytopes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A261

Every flag simple polytope $P$ of dimension $d\ge2$ has a combinatorial cube face of dimension strictly larger than $d/6$. For $0<\beta<1/6$ more than $(1-6\beta)/(1-\beta)$ of its vertices lie in cube faces of dimension larger than $\beta d$. Thus $d\ge6(k-1)$ suffices for a $k$-cube in this class when $k\ge2$. We include the whole polytope among the faces.

The general motivation is [Kalai's cube or simplex question and the theorem for simple polytopes of De Loera, Fang, Guo, Lu and Zheng](https://arxiv.org/pdf/2609.00397#page=2). For the flag condition see also [Volodin on truncated cubes](https://arxiv.org/abs/1210.0398). The [companion note PC-ESP-01-A260](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A260/paper.md) treats general simple polytopes excluding a simplex. Here we prove the local arguments in full.

A polytope is flag when every family of pairwise intersecting facets has nonempty intersection. Let $c(P)$ be the maximum cubical dimension. A minimal nonface is a family of facets with empty intersection whose proper subfamilies all intersect. Let $h(P)$ be the minimum number of facets to mark so that each minimal nonface contains at most two unmarked facets. Thus $h(P)=0$ exactly in the flag case. Without the flag assumption, excluding an $\ell$-simplex face for $\ell\ge2$ still gives
$$
 c(P)>\frac{3d}{8\ell+2}-h(P).
$$
We also give a bound in terms of counts of local obstructions of each size.

## Directions at a vertex

At a vertex $v$ of a simple $m$-polytope $Q$, number the neighbors $v_i$. Denote by $H_i$ the unique facet lost and by $G_i$ the unique facet gained on passing from $v$ to $v_i$. For a set of directions $S$, put $Q_S=\bigcap_{i\notin S}H_i$. This is the unique face of dimension $|S|$ with those directions at $v$. Indeed the incident facet normals form a basis. Any family of facets with nonempty intersection has codimension equal to its size by applying this fact at a vertex of the intersection. In particular each facet of $Q_S$ comes from a unique ambient facet cutting it, and the new facets at $v_i$ within $Q_S$ are the restrictions of $G_i$ for $i\in S$.

Group directions with equal $G_i$. Groups therefore restrict by intersection with $S$. A group $B$ of size $b$ gives a simplex $Q_B$. Any two corresponding neighbors share $m-2$ old facets and the new facet, so they are adjacent. The resulting clique of $b+1$ vertices uses all their edges within $Q_B$. Connectivity gives the entire graph. Conversely a triangle through $v$ forces the two new facets to agree by counting common facets of its other endpoints. Excluding simplex faces of dimension $\ell$ bounds every group size by $L=\ell-1$.

## A criterion at a fixed vertex

Form the graph $\Gamma_v$ on the $d$ directions of $P$ by joining $i,j$ when $P_{\{i,j\}}$ is not a quadrilateral. For an independent set $I$, the $G_i$ with $i\in I$ are distinct. The opposite corner of each quadrilateral is incident to $G_i,G_j$ and every $H_a$ with $a\notin\{i,j\}$. Moreover $G_i$ meets each $H_a$ with $a\ne i$ at $v_i$. For $J\subseteq I$ set
$$
 A_J=\{G_i:i\in J\}\cup\{H_a:a\notin J\}.
$$
Every such family consists of $d$ distinct pairwise intersecting facets. All $A_J$ have common points within their respective families if and only if $P_I$ is a cube. In one direction the intersections are distinct vertices by simplicity. Changing one index keeps $d-1$ facets, so gives an edge. These edges exhaust the $|I|$ available edges of $P_I$ at each listed vertex, and connectivity gives every vertex. The vertex-facet incidence is precisely that of a cube. Conversely the face lattice of a cube identifies the two opposite facets for each coordinate. At a neighbor the new one is the restriction of $G_i$, so every choice occurs. This uses combinatorial opposition alone.

The flag condition gives every required intersection. In the general case delete from $I$ each direction whose $G_i$ was marked in a minimizing family for $h(P)$. At most $h(P)$ directions are lost. If $A_J$ for a remaining subset contained a minimal nonface $B$, then at most two of its new facets could be in $B$. With $K$ the indices of these, $B\subseteq A_K$, since reducing the set of switched indices only restores old facets. For $|K|\le2$ the original vertex, a neighbor or a quadrilateral corner realizes this intersection. The contradiction gives
$$
 c(P)\ge\alpha(\Gamma_v)-h(P),
$$
where $\alpha$ denotes the independence number. A simpler upper bound on $h(P)$ is $\sum_B\max(0,|B|-2)$, by marking separately for each minimal nonface.

## Counting polygons

Orient the edges by a generic linear functional and write $s_v$ for indegree. Every $j$-face has a unique highest vertex. Any $j$ incoming edges span a face with maximum there because the edges generate its tangent cone. Reversing the functional gives
$$
 f_j=\sum_v\binom{s_v}j=\sum_v\binom{d-s_v}j
$$
for the numbers of faces of a simple $d$-polytope.

Write $V=f_0$, let $N_j$ count polygonal faces with $j$ vertices and set $I_2=V\binom d2=\sum jN_j$. The average indegree is $d/2$ and its variance is positive because a source and a sink exist. It follows that
$$
 2f_2=\sum_v s_v(s_v-1)>V(d/2)(d/2-1),\qquad I_2-4f_2<Vd/2.
$$
For $j\ge5$ we have $j\le5(j-4)$. Each triangle through a vertex corresponds to a pair from one group. Hence
$$
 \begin{aligned}
 \sum_v |E(\Gamma_v)|&=3N_3+\sum_{j\ge5} jN_j\le5(I_2-4f_2)+8N_3,\\
 3N_3&\le Vd(\ell-2)/2 .
 \end{aligned}
$$
Writing $z_v=1+2|E(\Gamma_v)|/d$ and $Z=(8\ell+2)/3$ gives $\mathbb E_v z_v<Z$. In a uniformly random permutation, the directions preceding all their neighbors form an independent set. This is the Caro-Wei argument. Its expected size is $\sum_i(1+\deg i)^{-1}\ge d/z_v$ by convexity. Choosing a vertex with $z_v<Z$ proves the stated general bound.

A flag simple polytope has no triangular face. Otherwise a repeated $G_i=G_j$ would meet every $H_a$, but the latter meet only at $v$, which the new facet misses. Taking $\ell=2$ gives $Z=6$. The fraction of vertices with $z_v\ge1/\beta$ is strictly less than $5\beta/(1-\beta)$ by averaging $z_v-1\ge0$. The other vertices have the required cubes. This argument includes polygons in dimension two.

## A bound using the sizes of local obstructions

Let $\mathcal M_v$ consist of independent direction sets $J$ minimal with the property $\bigcap A_J=\varnothing$. All have size at least three. Put $M_s=\mathbb E_v|\{J\in\mathcal M_v:|J|=s\}|$. The preceding criterion identifies the cubical direction sets exactly as the independent sets avoiding every such $J$. Consequently for $0<t\le1$,
$$
 c(P)>td/Z-\sum_{s=3}^d M_s t^s .
$$
To prove this, choose a uniform vertex and the random independent set above. Retain its members independently with probability $t$. Before deletions the expected size is at least $td\,\mathbb E_v(1/z_v)>td/Z$. Each particular obstruction of size $s$ survives with probability at most $t^s$. Delete one member of every surviving obstruction. The expected loss is bounded by the sum in the formula. A remaining set of at least the expected size occurs.

For example, if $\sum M_s\le Cd$ for some $C>0$, set $t=\min(1,(2CZ)^{-1/2})$. Then $c(P)>td/(2Z)$, even without a global set of marked facets. We have no general linear bound on this obstruction count.

## Why checking squares can fail

Truncating the corner of a three-cube opposite a chosen vertex preserves all three squares through that vertex. Even excluding triangles does not suffice. Glue two octahedra along triangular facets by a convex connected sum, and take the polar. For the realization, place the bases together on opposite sides and flatten each octahedron toward an interior point of the common triangle by a projective transformation fixing its plane. Explicitly, with that point as origin use $(x,z)\mapsto(x,z)/(1+\lambda |z|)$ separately on each half-space. For large $\lambda$ the other vertices project inside the base and approach its interior. Every segment between nonbase points on opposite sides crosses the plane in the relative interior of the triangle, by convexity of projections. The union is convex. No side facets merge, since a segment between nonbase vertices in a common supporting plane would then meet an interior point. The six off-base vertices have degree four and the three common vertices degree six. The dual has six quadrilaterals and three hexagons. A triangle opposite the gluing triangle gives a dual vertex with only squares through it, yet the whole solid is not a cube.

## Reproduction

Run the following with Node.js from the code directory.

```
node rooted-cubes.cjs
```

For 685 generated examples the program compares the direction criterion with a graph test using distances from a vertex and its neighbors. It checks 2,192,860 incidences on 342,887 faces. The output records 2,001 minimal obstructions and 3,604 incidences at which the square test alone would accept a noncube. The 180 examples designated flag pass the square criterion. Counts include repeated polytopes.
