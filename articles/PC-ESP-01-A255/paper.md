# Which face dimensions admit only decomposable faces? A construction by gluing along cube facets

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A255

## Classification

Call a polytope indecomposable if every Minkowski summand is a translate of a nonnegative multiple of the polytope. For an indecomposable $d$-polytope let $D_d$ consist of dimensions $k\in\{2,\ldots,d-1\}$ in which **all** faces are decomposable. For [Pineda-Villavicencio, Problem 1.7](https://arxiv.org/pdf/2612.14887#page=3) we obtain, for every $d\ge4$,

$$
 S=D_d\text{ for some such polytope}
 \quad\Longleftrightarrow\quad (2\in S\Longrightarrow3\in S).
$$

There are $3\cdot 2^{d-4}$ choices. The necessary implication is the source's equation (1.2). It follows from the polygon criterion and the decomposability of triangle-free three-polytopes, recalled below. The source already classifies dimension four and gives several general families. The singleton $\{3\}$ is also covered by the constructions attributed to Shmalo in [AE Studio, introduction](https://isitsolved.com/journal/2612.01589/smaller-indecomposable-polytopes-whose-decomposable-faces). We use a single gluing argument for all allowed patterns, with rational coordinates and additional control over multiplicities. For smaller examples in that singleton case see [companion note PC-ESP-01-A254](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A254/paper.md).

## Deformations and support numbers

For a full-dimensional polytope $P$ in dimension $d$ let $L(P)$ consist of maps on the vertices satisfying $\phi(v)-\phi(w)\in\mathbb R(v-w)$ on every edge. The linear criterion of [Pineda-Villavicencio, Section 2.1](https://arxiv.org/pdf/2612.14887#page=6) gives indecomposability precisely when every such map is $v\mapsto b+\lambda v$. Write $\delta(P)=\dim L(P)-d$. The quotient removes translations and keeps the scaling direction. When restricting to a lower-dimensional face one may subtract one value, since edge paths place the remaining values in the parallel linear space.

Here is the support formulation. For facet equations $a_i\cdot x=b_i$ let $h_i$ be the constant value of $a_i\cdot\phi(v)$ on the facet, constant by edge connectivity. Conversely the equations $a_i\cdot\phi(v)=h_i$ on all facets incident to $v$ determine a unique value when consistent, since the normals there span. They preserve edge directions because the normals along an edge have common kernel the edge line. At a vertex on $s$ facets this imposes $s-d$ independent local constraints on $h$, although different vertices may give dependent constraints.

Indeed a summand gives such a map by assigning its exposed vertex in each vertex cone. Along a common edge the two summands can vary only parallel to that edge. Conversely perturb the supports by $\pm\varepsilon h$ for sufficiently small positive $\varepsilon$. The assigned points $v\pm\varepsilon\phi(v)$ keep incident equalities and all other inequalities strict. The old normal cones cover the space and on each of them these points still maximize the corresponding functional. The two resulting support functions sum to twice the original, giving the criterion. Homotheties and translations occupy $d+1$ dimensions. In particular a simple polytope with more than $d+1$ facets is decomposable.

A triangle forces one scalar on its three edges by closing the vector sum. A polygon of at least four sides is decomposable, since closure imposes only two equations on its edge scalars. In a polygon, if a common scalar has been forced except on a single edge or two adjacent edges, closure forces that same scalar on the remainder. These facts use signed real scalars throughout.

At most three triangular faces suffice for decomposability in dimension three. With $v,e,f$ vertices, edges and facets, $2e\ge4f-3$, hence $2e\ge4f-2$. Euler gives $v\ge f+1$. The space of compatible supports has dimension at least $f-2e+3v=4+v-f\ge5$, proving the claim.

## Projective invariance for vertex maps

Let $M$ be an invertible homogeneous matrix with $M(v,1)=d_v(y_v,1)$ and $d_v>0$ on all vertices. Its projective map sends $v$ to $y_v$. Given $\phi\in L(P)$ write $M(\phi(v),0)=(u_v,s_v)$ and define

$$
 \psi(y_v)=u_v-s_v y_v.
$$

On an edge with difference $\phi(v)-\phi(w)=\lambda(v-w)$, we have $s_v-s_w=\lambda(d_v-d_w)$, whence

$$
 \psi(y_v)-\psi(y_w)=(\lambda d_v-s_v)(y_v-y_w).
$$

This is a linear isomorphism of map spaces. Applying the rule for $M^{-1}$ recovers $\phi$ since the removed vector is a multiple of $(y_v,1)$ and its pullback is a multiple of $(v,1)$. Thus $\delta$ and decomposability are invariant. The same argument works in the affine span of any face. This also explains the projective invariance used in [Pineda-Villavicencio, Section 2](https://arxiv.org/pdf/2612.14887#page=7).

An equivalent support argument uses the homogeneous facet matrix $L$ of rows $(-a_i,b_i)$ in the affine span. With $J_v$ the incident rows, the compatibility space consists of all $h$ with $h_{J_v}\in\operatorname{im}L_{J_v}$ for each $v$. Indeed $L_{J_v}(v,1)=0$, so the local image already comes from vectors with last coordinate zero. One can reverse the sign of all supports without changing the space. The homotheties and translations correspond to $\operatorname{im}L$. Right multiplication by an invertible matrix preserves these images, and row rescaling changes both spaces by the same coordinate isomorphism.

## Attaching one polytope along a facet

Let $P,Q$ be $d$-polytopes with projectively equivalent facets. Keep $P$ fixed. We may make the prescribed identification, with positive denominator, by transforming $Q$ projectively so that the two bodies meet exactly along the facet and their union is convex. Every other facet survives as a geometric set after the transformation. Every face of dimension at most $d-2$ on either side survives, with overlaps counted once. No new such faces occur.

To prove this, take $P$ on the side $t\le0$ with the common facet in $t=0$ and the origin in its relative interior. Take coordinates $(z,s)$ for $Q$ with the chosen facet at $s=0$, $s\ge0$. Extend the identification on that facet by

$$
 (z,s)\longmapsto\frac{(Az+b,s)}{c^\top z+\gamma+Ls}.
$$

The homogeneous determinant equals the facet determinant up to sign, by expansion along the second output coordinate block. With $L$ sufficiently large the denominator is positive at every vertex, hence everywhere. Denote the transformed body on $t\ge0$ again by $Q$. Apply to it the further transformation

$$
 T_\lambda(x,t)=\frac{(x,t)}{1+\lambda t},\qquad
 T_\lambda^{-1}(x,t)=\frac{(x,t)}{1-\lambda t}.
$$

As $\lambda$ grows, noncommon vertices on the positive side tend to the origin under the forward map, and those on the negative side do so under the inverse. Thus for sufficiently large $\lambda$ each noncommon vertex strictly satisfies every noncommon facet inequality from the other side. The inverse test uses a positive denominator on $t\le0$.

The intersection of all the noncommon facet half-spaces now equals the union. Each point of that intersection satisfies the removed inequality of at least one side according to the sign of $t$. Strictness prevents any noncommon facet from acquiring extra vertices. Every proper face of the removed facet lies in a retained facet, so the assertion on lower faces follows by transitivity of faces. Rational data allow rational coordinates, a rational interior point and sufficiently large integers $L,\lambda$. For explicit reproduction one may test positive integers successively against all the finite strict inequalities.

## The cube facets used in the construction

For $r\ge4$, use the rational body $M_r$ of [Pineda-Villavicencio, Theorem 4.7](https://arxiv.org/pdf/2612.14887#page=27). It is indecomposable, every proper face of dimension at least two is decomposable and its two-faces are quadrilaterals. Its number of vertices is

$$
 m_r=(3r+4)2^{r-1}-r^2-5r-2.
$$

Two geometric features of the cited construction are needed. First there are $r$ retained facets affinely equivalent to cubes. In the notation of [Proposition 4.1](https://arxiv.org/pdf/2612.14887#page=14) set $g_j=e_j-\mathbf1/(r+1)$ for $0\le j\le r$ and $Z=\sum[0,g_j]$. The facet $x_i-x_0=1$ of $Z$ equals

$$
 g_i+\sum_{j\notin\{0,i\}}[0,g_j]\qquad(1\le i\le r).
$$

Indeed $x=\sum t_jg_j$ gives $x_i-x_0=t_i-t_0$. Any proper subset of the generators is independent. The construction modifies vertices $v_{A_h}=g_0+g_h$, $A_h=\{0,h\}$. None is on this facet. By [Lemma 4.5(ii)](https://arxiv.org/pdf/2612.14887#page=20) each single modification keeps the whole facet, so the intersection of the modified bodies does too. Denote these facets by $F_i$.

Second, there are $r$ **pairwise disjoint** facets projectively equivalent to cubes. Use the added facets $E_{A_i,0}$. [Claim 4.5.5](https://arxiv.org/pdf/2612.14887#page=22) identifies each projectively with the coordinate facet $u=0$ of $C_{r-1}(c)$, $c=(r-1)^2(r-2)/4$. From [Claim 4.3.2](https://arxiv.org/pdf/2612.14887#page=18) its equations and maps are

$$
 \begin{gathered}
 v,z_j\ge0,\qquad \sum_{j=1}^{r-1}z_j=cv,\qquad z_j+v\le1,\\
 y_j=\frac{z_j}{1-v},\qquad v=\frac{\sum y_j}{c+\sum y_j},
 \qquad z_j=\frac{c y_j}{c+\sum y_j}.
 \end{gathered}
$$

Here $v<1$, since at one all the $z_j$ would vanish. These formulas give the needed projective identification with the full unit cube. The distinction matters because a combinatorial cube by itself provides no such identification.

By [Lemma 4.6](https://arxiv.org/pdf/2612.14887#page=26) the added facets survive the other modifications, and intersections between added facets from distinct modifications can contain only original vertices of $Z$. By Lemma 4.5(i) the only such vertex on $E_{A_i,0}$ is $g_i$. They are therefore disjoint. The defining data in the source, including its table (4.6), inequalities (4.10) and coordinate changes in Claim 4.5.5, are rational.

## Introducing a chosen dimension

Suppose an indecomposable $k$-polytope $B_k$, $2\le k<d$, has a facet $C$ affinely equivalent to a cube. Use

$$
 Q=B_k\times[0,1]^{d-k},\qquad G=C\times[0,1]^{d-k}.
$$

Attach $Q$ along $G$ to an indecomposable host having a projectively equivalent facet. The resulting body remains indecomposable. Indeed a direction-preserving map restricts to a homothety on the old host since its graph survives. Subtract that homothety. For each cube vertex $u$, the projective image of $B_k\times\{u\}$ survives as a face, distinct from the removed facet even at $k=d-1$. Its restriction must again be homothetic. It vanishes at all vertices of $C\times\{u\}$ and hence at two different points, so it vanishes on the whole copy. These copies account for all new vertices.

A nonempty product face is a product of nonempty faces, including possible whole factors, by maximizing a linear functional separately in each factor. If both factors are positive dimensional the product decomposes as their sum on complementary subspaces. If the first factor is a point, a cube face of dimension at least two decomposes. The remaining indecomposable faces of dimension at least two are precisely the indecomposable faces of $B_k$, allowing $B_k$ itself, times a cube vertex. The removed facet is decomposable on both sides and projective invariance preserves these statements.

## Realizing the specified set

Let $I=\{2,\ldots,d-1\}\setminus S$ with $3\in I$ implying $2\in I$. Start with $M_d$ and use one disjoint added cube facet per attachment. For each $k\ge4$ in $I$ take $B_k=M_k$ and $C=F_1$. These add exactly the dimension $k$.

If $3\in I$, use the square pyramid with its square base. The lateral triangles force all edge scalars equal, so the pyramid is indecomposable. It adds exactly dimensions two and three. If $2\in I$ but $3\notin I$, take a triangle with any edge as $C$. If neither is in $I$ use no further attachment. At most $d-3$ facets are used. The host has no proper indecomposable face of dimension at least two, so the result realizes precisely $S$.

Each two-face remains a triangle or quadrilateral, since the product adds only squares to the factor types. For every selected $k\ge4$, exactly $2^{d-k}$ indecomposable $k$-faces occur. They are pairwise disjoint within their attachment. Different attachments are disjoint since each meets the previous union exactly in its assigned host facet and those facets are disjoint. In particular the higher-dimensional indecomposable faces avoid the triangles and the indecomposable three-faces. If only the classification is wanted one may use the retained affine facets instead, even when they intersect.

## Independent control of multiplicities

The number of disjoint attachment locations can be made arbitrarily large. Join $s$ copies of $M_d$ in a chain using two distinct members of the disjoint family at each internal copy and one at each end. For $s=1$ no gluing is needed. Each join preserves indecomposability because the two restrictions are homotheties agreeing at the common facet. It adds no proper indecomposable face of dimension at least two. Every unused member of the selected families survives and stays disjoint from every other unused member. Indeed the two sides meet only in the identified facet and no unused selected facet meets it. This leaves $s(d-2)+2$ locations.

Consequently any nonnegative integers $t_k$ for $4\le k<d$, $p$ and $a$ can be used as counts of $M_k$ attachments, square-pyramid attachments and triangle attachments. Choose $s$ so that $\sum t_k+p+a\le s(d-2)+2$. The exact counts of proper indecomposable faces of dimensions $k\ge4$, three and two are respectively

$$
 2^{d-k}t_k,\qquad 2^{d-3}p,\qquad 4\cdot2^{d-3}p+2^{d-2}a .
$$

These are attainable families of counts. No divisibility necessity is asserted. Since each join identifies exactly $2^{d-1}$ vertices, the resulting vertex count is

$$
 sm_d-(s-1)2^{d-1}+
 \sum_{k=4}^{d-1} t_k 2^{d-k}(m_k-2^{k-1})
 +p\,2^{d-3}+a\,2^{d-2}.
$$

For instance in dimension five with $S=\{3\}$ choose $t_4=a=s=1$ and $p=0$. This gives $252+2(90-8)+8=424$ vertices. In dimension nine with $S=\{3,5,7\}$ use one triangle attachment and one each for dimensions four, six and eight.

If disjointness is unnecessary and $I$ includes every dimension from two through $r$, a single pyramid over an $(r-1)$-cube may replace those attachments. The base graph is connected, so triangles through the apex force all edge scalars equal. The same holds on every pyramid over a positive-dimensional base face. This realizes exactly that initial interval and adds just $2^{d-r}$ vertices. These counts are upper bounds for [Problem 1.10](https://arxiv.org/pdf/2612.14887#page=4). The classification does not require that the resulting vertex numbers be minimal.
