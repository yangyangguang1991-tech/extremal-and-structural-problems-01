# Prescribing the dimension of the deformation cone of a cubical polytope

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A256

Call a polytope cubical when its facets are combinatorial cubes. Their affine shapes may vary. For every $D\ge4$ and every positive integer $k$ we construct a rational cubical $D$-polytope whose deformation cone modulo translations has dimension $k$. In particular an indecomposable example exists in every such dimension. We also give smaller counts near $k=D-2$ by using one or two lifted bodies directly.

## The four-dimensional input

The [formulation of Smilansky's questions and the discussion after Corollary 1.4](https://arxiv.org/pdf/2612.14887#page=2) distinguish the existing four-dimensional result. We use [C. Folkerts, Theorem 1](https://github.com/caiusdfolkerts/research/blob/450e974/cubical_indecomposability/paper.pdf), a full-dimensional rational indecomposable cubical four-polytope $P_4$ with face vector $(144,404,390,130)$. See the [formalization and theorem correspondence](https://raw.githubusercontent.com/caiusdfolkerts/research/main/cubical_indecomposability/README.md). We use this theorem as an input and have not independently rebuilt the Lean project. Write $N=144$ for the initial vertex count. The lifting geometry is adapted from [Schwartz and Ziegler, Construction 2](https://arxiv.org/pdf/math/0310269#page=10). We give the facet and graph argument needed for the deformation count. A general face-dimension application of the attachment method is in [companion note PC-ESP-01-A255](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A255/paper.md).

## Deformations and support numbers

For a full-dimensional polytope $P$ in dimension $d$ let $L(P)$ consist of maps on the vertices satisfying $\phi(v)-\phi(w)\in\mathbb R(v-w)$ on every edge. The linear criterion of [Pineda-Villavicencio, Section 2.1](https://arxiv.org/pdf/2612.14887#page=6) gives indecomposability precisely when every such map is $v\mapsto b+\lambda v$. Write $\delta(P)=\dim L(P)-d$. The quotient removes translations and keeps the scaling direction. When restricting to a lower-dimensional face one may subtract one value, since edge paths place the remaining values in the parallel linear space.

Here is the support formulation. For facet equations $a_i\cdot x=b_i$ let $h_i$ be the constant value of $a_i\cdot\phi(v)$ on the facet, constant by edge connectivity. Conversely the equations $a_i\cdot\phi(v)=h_i$ on all facets incident to $v$ determine a unique value when consistent, since the normals there span. They preserve edge directions because the normals along an edge have common kernel the edge line. At a vertex on $s$ facets this imposes $s-d$ independent local constraints on $h$, although different vertices may give dependent constraints.

Indeed a summand gives such a map by assigning its exposed vertex in each vertex cone. Along a common edge the two summands can vary only parallel to that edge. Conversely perturb the supports by $\pm\varepsilon h$ for sufficiently small positive $\varepsilon$. The assigned points $v\pm\varepsilon\phi(v)$ keep incident equalities and all other inequalities strict. The old normal cones cover the space and on each of them these points still maximize the corresponding functional. The two resulting support functions sum to twice the original, giving the criterion. Homotheties and translations occupy $d+1$ dimensions. In particular a simple polytope with more than $d+1$ facets is decomposable.

A triangle forces one scalar on its three edges by closing the vector sum. A polygon of at least four sides is decomposable, since closure imposes only two equations on its edge scalars. In a polygon, if a common scalar has been forced except on a single edge or two adjacent edges, closure forces that same scalar on the remainder. These facts use signed real scalars throughout.

The nonnegative edge scalars define the deformation cone in the vertex-map description, modulo translations. The identity has all edge scalars strictly positive, so these inequalities do not reduce its linear span.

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

For the affine identifications used below only the final compression $T_\lambda$ is needed after affine alignment. In homogeneous coordinates its matrix sends $(x,t,r)$ to $(x,t,r+\lambda t)$. Thus the vertex-map rule preserves every value tangent to $t=0$ on that hyperplane. This holds in both directions. Subtracting a translation makes all values there tangent at once.

## Preparing a square in the initial polytope

Choose a facet $C$ of $P_4$ and a polygonal face $F$ of $C$. It is a convex quadrilateral. We can make it an affine square by a rational projective change. For homogeneous vertices $v_i$ in cyclic order the diagonal intersection gives positive rational weights with $a_1v_1+a_3v_3=a_2v_2+a_4v_4$. Map the scaled vectors $a_iv_i$ to the corresponding homogeneous unit-square vertices. Three determine an invertible map in the plane and the fourth follows from the relation. Denominators at the vertices are $1/a_i>0$. Extend this map to $C$, then to $P_4$, by the preceding facet extension.

Place $C$ at height $t=0$ with $P_4$ on the positive side. Choose the origin in the relative interior of $C$. Compress on this side so that each vertex outside $C$ projects strictly into its relative interior. The compression fixes $F$ and gives

$$
 P_4=\{(x,t):x\in C,\ 0\le t\le h(x)\}.
$$

The projection equals $C$ and all boundary fibers have height zero by the vertex condition. Every interior point is a strict positive fraction of some projected positive-height vertex plus the remaining fraction of a point in $C$. Thus $h$ is positive in the interior. Each other facet $G$ contains a positive-height vertex with a point directly below it strictly satisfying the inequality of $G$. Hence its inequality is $t\le\ell_G(x)$ for an affine $\ell_G$. Now $h=\min_{G\ne C}\ell_G$, and $K_G=\{x\in C:h(x)=\ell_G(x)\}$ is an affine copy of $G$ by projection. These combinatorial three-cubes cover $C$.

## A lifted body and its graph

Put $s=D-3\ge1$, $g=1+h$, and define

$$
 W=\{(x,z):x\in C,\ |z_j|\le g(x)\ (1\le j\le s)\}.
$$

This is a rational full-dimensional polytope since the additional inequalities are $\pm z_j\le1+\ell_G(x)$. For every polygon $F'$ on the boundary of $C$ the facet above it is $F'\times[-1,1]^s$. In particular $H=F\times[-1,1]^s$ is an affine cube. All remaining facets have the form

$$
 x\in K_G,\qquad z_j=\epsilon g(x),\qquad |z_i|\le g(x)\quad(i\ne j)
$$

for a choice of $G,j,\epsilon=\pm1$. Over $K_G$ the function $g$ is positive affine. Writing $z_i=g(x)y_i$ for the remaining coordinates identifies all active base and endpoint equations with those of $K_G\times[-1,1]^{s-1}$. A tie with a different $G$ is recorded by the corresponding base equality. The parametrization is used for the face structure only. These sets have dimension $D-1$ and exhaust the defining inequalities, proving cubicality.

As every vertex belongs to a facet, the product descriptions give exactly the vertices

$$
 p_\sigma(x)=(x,\sigma g(x)),\qquad (x,h(x))\in V(P_4),\quad
 \sigma\in\{-1,1\}^s.
$$

Every initial vertex lies in at least one $G\ne C$, and positivity distinguishes the signs. Thus $W$ has $N2^s$ vertices. Every edge either keeps $\sigma$ fixed and follows a base edge in one of these descriptions, or keeps $x$ fixed and changes one sign.

For a fixed $\sigma$, the image $P_\sigma$ of $P_4$ under $(x,t)\mapsto(x,\sigma(1+t))$ lies in $W$. Crucially every edge of this embedded copy is an actual edge of $W$. Each original edge belongs to some $G\ne C$, even if contained in $C$, and fixing all other signs in the corresponding product facet exhibits its image as an edge. The argument does not need $P_\sigma$ itself to be a face. Every direction-preserving map restricts to a homothety there, also after a further projective change of the body.

## Exactly which maps extend from the interface

On a standard affine cube a vertex map preserving edge directions is a translation plus independent scalings along its axes. The component on each axis is constant on each of its two opposite coordinate facets, by paths of edges with that coordinate fixed. Thus $\delta$ for a $D$-cube equals $D$.

Restriction to $H$ determines a map on $W$ uniquely. Each $P_\sigma$ meets $H$ in the square $F\times\{\sigma\}$, and a homothety vanishing on two vertices is zero. A necessary condition on $H$ is equality of the two scalars of $F$, say $\lambda$. Write $\beta_i$ for the other scalars. After subtracting a translation the desired values on $H$ are $(\lambda(x-x_*),(\beta_i\sigma_i)_i)$ for any chosen $x_*\in F$. Extend them by

$$
 \Phi(p_\sigma(x))=
 \lambda\big(x-x_*,\sigma g(x)\big)+
 \big(0,((\beta_i-\lambda)\sigma_i)_i\big).
$$

This is a homothety on each fixed-sign copy and preserves the axial direction of each remaining edge. This proves sufficiency. After affine alignment and compression of an attachment, transport the map as above, keeping the tangent values and restoring the translation. The same test and uniqueness therefore hold on the attached copy.

It follows already that $\delta(W)=D-2$. Moreover two copies can be attached directly to one another using $H$, with one pair of distinguished axes identified as axes one and two, and the other as axes one and three in the shared $(D-1)$-cube. This is possible for $D\ge4$. Both restrictions are uniquely extendible precisely when the three scalars agree. Hence $\delta=D-3$. These choices use respectively

$$
 N2^{D-3},\qquad 2N2^{D-3}-2^{D-1}
$$

vertices, smaller than the corresponding counts in the general construction below. For $D=4$ the original $P_4$ itself gives a smaller example at $k=1$.

## All prescribed dimensions

For $1\le k\le D$ start with $[0,1]^D$, put $r=D-k$ and let $\nu$ be the cycle $(2\ 3\ \cdots\ D)$. For $2\le j\le r+1$ attach a separate copy of $W$ using the facet $x_{\nu(j)}=0$. It contains both the first and the $j$th direction. Align these with the square axes of $H$. Successive attachments preserve the other facets even when those meet the facet in use. The resulting polytope is cubical by the facet description of the union.

Any global map restricts to the original cube with scalars satisfying $\alpha_j=\alpha_1$ for $2\le j\le r+1$. Conversely each such choice with any translation extends uniquely at every attachment by the interface test. There are no other edges to check. Thus $\delta=D-r=k$. Counting the shared vertices gives

$$
 f_0=2^D+(D-k)(N2^{D-3}-2^{D-1}).
$$

At $D=5$, $k=1$ this is $32+4(576-16)=2272$. At least $D+1$ original affine cube facets remain.

For $k>D$ attach $k-D$ ordinary $D$-cubes in succession. On the interface any tangent map extends with one additional free normal scalar. The transport rule in both directions shows that compression preserves precisely this one-dimensional freedom. At each step the opposite facet of the added cube remains an affine cube since the compression denominator is constant there. Thus the construction can continue and has

$$
 f_0=2^D+(k-D)2^{D-1}.
$$

This last procedure also gives every $k\ge3$ in dimension three. The matching lower restriction there is [Curtis, O'Brien, Padrol and Poullot, Theorem B](https://arxiv.org/pdf/2610.13441#page=2). All dimensions here include the scaling direction. The counts provide realizations and leave their vertex minimality open.
