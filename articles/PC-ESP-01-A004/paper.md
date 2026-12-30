# Simplicity in the realization of Ehrhart coefficient periods

Yang-Guang Yang  /  [PC-ESP-01-A004](README.md)  /  [ORCID](https://orcid.org/0000-0001-9236-7544)


## Statement

Keep the notation of [the base paper](base-paper.md). A full-dimensional polytope in $\mathbb R^n$ is **simple** if exactly $n$ facets meet at each vertex.

**Theorem.** Let $n\ge1$, let $G$ be any finite subgroup of $\mathrm{GL}_n(\mathbb Z)$, and let positive integers $p_i,m_i$ satisfy

$$
 p_n=m_n=1,\qquad m_{i+1}\mid m_i,\quad p_i\mid m_i\ (0\le i<n),
 \qquad m_{n-1}=p_{n-1}.
$$

There is a full-dimensional simple $G$-invariant convex rational polytope having these Ehrhart coefficient periods and these face indices.

The necessary conditions, the $n=1$ case and the convex assembly lemma are in [base paper](base-paper.md). [Luca Blanchi, Theorem 1 and Proposition 5](https://hexagonmath.org/2612.03939v1) also uses caps and descending correction for the convex classification. Here the modified caps have simple nonintegral vertices. We then resolve the remaining vertices by equivariant truncations that preserve the prescribed periods and indices.

## 1. Caps with simple top vertices

Fix $n\ge2$, a period parameter $p>1$, $D=p-1$, and $0\le i\le n-1$. Write $r=n-1-i$. Use coordinates $(x,y,z)$ with $i$ active coordinates $x_j$, $r$ further coordinates $y_j$, and a height $z$. Impose

$$
 z\ge0,\quad s=D-pz,\quad 0\le x_j\le 1+s,\quad
 y_j\ge0,\quad \sum_{j=1}^{r}d_j y_j\le s,
 \qquad d_j\in\{1,D\}. \tag{1}
$$

When $r=0$ the last inequality reads $0\le s$. If $r>0$, one of the $y$-axes may instead have cost $y_j/3$ with $y_j\ge0$, or cost $D|y_j|$ with its sign unrestricted. Only one modification is made in each cap.

Let $R$ be the set in the $y$-coordinates given by the cost budget one. Without the absolute-value modification it is a simplex with vertices zero and the positive intercepts $e_j/d_j$, with the possible replacement $3e_j$. With the absolute-value modification the vertices are $\pm e_j/D$ and the remaining positive intercepts. The origin lies between the two signed intercepts. In either case $DR$ is integral. For $r=0$ use a point. The section of the cap at a height with budget $s$ is

$$
 [0,1+s]^i\times sR.
$$

It is the Minkowski interpolation of the two end sections, so the cap is the convex hull of its lattice base and its top $[0,1]^i\times\{0\}^r\times\{D/p\}$. Every nonempty top face has index $p$. The strict direction condition in the assembly lemma follows by taking positive horizontal components and a sufficiently negative height component.

At a top vertex, each active coordinate contributes exactly one tight bound. The remaining $r+1$ independent inequalities are those defining the cone over the simplex $R$. In the absolute-value case these are the $r-1$ sign restrictions and the two linear inequalities from the absolute value. For $r=0$ there is just the height bound. Thus there are exactly $n$ independent tight inequalities, and the vertex is simple. The assembly lemma identifies a neighborhood of each top vertex with a neighborhood in its cap because the top height is strictly positive. All vertices outside the tops are integral.

## 2. Exact downward correction of the unwanted terms

The change in active coordinate bounds creates periodic terms in lower degrees. We show that those can be removed with positive integer numbers of additional caps at the same $p$.

Write $A_d(t)=(1-t^d)^{-1}$ and $A=A_1$. For a $y$-axis use the cost series $F_j=A_{d_j}$ in the ordinary case. The two modifications have series

$$
 B=3A-2,\qquad H_D=2A_D-1.
$$

Indeed when a third of an integer occurs all other costs are integral, so rounding that single cost up is exact for every integer budget. Define

$$
 R_0(t)=A(t)\prod_{j=1}^r F_j(t),\qquad E=t\frac{d}{dt}.
$$

The initial $A$ counts unused budget. In the $k$-th dilation, budget $q=Dk-pz$ leaves $k+q+1$ choices on each active axis. Hence

$$
 L_C(k)=[t^{Dk}]\frac{(k+1+E)^i R_0(t)}{1-t^p}. \tag{2}
$$

The operator acts only on $R_0$. All poles other than the nontrivial $p$-th roots are $D$-th roots. The numerator is proper as a rational function of $t$, since $R_0$ vanishes at infinity and $E$ preserves that property. As in [the base paper](base-paper.md), reduction modulo ordinary polynomials gives

$$
 L_C(k)\equiv \frac1p\sum_{\substack{\zeta^p=1\\\zeta\ne1}}
 \zeta^k\left[(k+1+E)^i R_0(t)\right]_{t=\zeta}. \tag{3}
$$

Perform every differentiation before substituting $t=\zeta$.

For $0\le h\le i$ the coefficient of $k^h$ inside the brackets is
$\binom ih (1+E)^{i-h}R_0$. Each $E A_d=d(A_d^2-A_d)$, so differentiation preserves integral polynomial expressions in $A,A_D$, raises total degree by at most one, and preserves divisibility by $A$. Initially $R_0$ has total degree at most $r+1=n-i$ and is divisible by $A$. At a nontrivial $p$-th root, $A_D=1-A$. Therefore each coefficient of $k^h$ in the brackets is the evaluation at $X=A(\zeta)$ of a polynomial in the lattice

$$
 \mathcal L_h=\{X V(X): V\in\mathbb Z[X],\ \deg V\le n-1-h\}. \tag{4}
$$

The same polynomial works simultaneously at all nontrivial $p$-th roots.

For caps with $h$ active axes, put $b=n-1-h$. Their unmodified highest coefficient in (3) can be chosen as any of

$$
 X^{a+1}(1-X)^{b-a},\qquad 0\le a\le b, \tag{5}
$$

by choosing $a$ costs of weight one and $b-a$ costs of weight $D$. These polynomials form an integral basis of $\mathcal L_h$ by a triangular change of basis with diagonal one. For $p=2$ the two cost choices coincide. The formal basis identities still apply after evaluation at $X=1/2$.

If $h\le n-2$ then $b\ge1$ and one may reverse the sign of any expression (5) at its highest degree. At a nontrivial $p$-th root the identities are

$$
 -X=B+2H_D,\qquad -(1-X)=B+H_D.
$$

Select one $y$-axis, replace just that factor according to its weight, and use the indicated positive numbers of modified caps. These identities are required only in the highest coefficient. All lower coefficients continue to belong to (4).

Start with a single ordinary cap having $i$ active axes and all $d_j=1$. Its degree-$i$ contribution in the brackets is $X^{n-i}$. In descending order $h=i-1,\ldots,0$, compute the current degree-$h$ polynomial, express its negative in the basis (5) and add the caps just described. No step changes a higher coefficient. Thus the final list contributes precisely

$$
 \frac{k^i}{p}\sum_{\substack{\zeta^p=1\\\zeta\ne1}}
  \frac{\zeta^k}{(1-\zeta)^{n-i}}
 \pmod{\mathbb Q[k]}. \tag{6}
$$

Every primitive $p$-th root occurs with nonzero coefficient. The resulting coefficient has least period $p$.

To supply an extra index $p$ in dimension $j\le n-2$, start with a $j$-active ordinary cap and add its sign-reversing list in degree $j$. Correct all lower degrees in descending order as before. This gives a list with ordinary polynomial total count and a top of dimension $j$ and index $p$. All added tops have dimension at most $j$ and index $p$.

Apply (6) for each $p_i>1$, and the index construction for $p=m_j>1$ in every $j\le n-2$. The top of dimension $n-1$ is provided by $p_{n-1}=m_{n-1}$ when needed. Use the convex assembly lemma from [the base paper](base-paper.md) with the prescribed $G$. Its face argument gives precisely the required indices, and the factor $|G|$ leaves the least periods unchanged. If there are no caps, take any full-dimensional $G$-invariant lattice polytope. We now have a polytope with every nonintegral vertex simple.

## 3. Integral cuts

Let $P$ be a $G$-invariant rational polytope for which every nonintegral vertex is simple. Suppose that $F$ is a nonempty face with a nonsimplicial normal cone. Here the normal cone consists of all linear forms maximized on all of $F$. Since the cone is a face of the normal cone of each vertex of $F$, no vertex of $F$ can be simple. Hence every vertex of $F$ is a lattice point.

Let $a$ be the sum of the primitive integral outer normals of the facets containing $F$. It is in the relative interior of the normal cone. The supporting value $b=\max_P a\cdot x$ is integral. For every edge leaving $F$ at a vertex $v$, write its initial ray as $v+t u$ with $u$ a primitive integral vector and $t\ge0$. Then $-a\cdot u$ is a positive integer. Choose a positive integer $\delta$ divisible by all these integers.

First dilate $P$ by a sufficiently large integer $L\equiv1\pmod{m_0}$. Keep the half-space

$$
 a\cdot x\le Lb-\delta. \tag{7}
$$

All vertices off $LF$ satisfy (7) strictly when $L$ is large enough. Every new vertex is the intersection with an edge leaving $LF$. Its coordinates are

$$
 Lv+\frac{\delta}{-a\cdot u}\,u\ \in\ \mathbb Z^n. \tag{8}
$$

Thus both the new section and the discarded closed piece are lattice polytopes. The latter has only the new integral vertices and the integral vertices of $LF$. Inclusion-exclusion gives $L_{\mathrm{kept}}(k)\equiv L_P(Lk)$.

This operation can be performed simultaneously on a $G$-stable collection of pairwise disjoint such faces. The normal $a$ transforms by the contragredient action, since lattice automorphisms preserve primitivity. The choice as a sum ensures invariance under the stabilizer. A common $\delta$ can be used throughout. On scaling back to $P$, the discarded closed pieces lie in arbitrarily small neighborhoods of their respective faces as $L\to\infty$, so they are pairwise disjoint for sufficiently large $L$. The result remains $G$-invariant.

**Preservation of the data.** All coefficient periods and all face indices divide $m_0$. Hence the dilation replaces $c_i(k)$ by $L^i c_i(k)$ and preserves all periods. For a face of index $d$, its dilated index is $d/\gcd(d,L)=d$. Adding ordinary polynomials to the count preserves the coefficient periods.

Every face of index greater than one has only nonintegral vertices. All those vertices survive strictly inside every retained half-space, so such faces of $LP$ survive unchanged. Conversely, a new face meeting a cut plane contains a vertex of the integral section, since their intersection is a face of that section. Any face avoiding all cut planes is an old face. To see the last point, take a relative interior point and the smallest old face containing it. Its intersection with the retained half-spaces is the new face, since no new constraint is tight at that point. If any part of the old face were lost, a segment from the point to that part would first hit a cut plane on the new face. This contradicts avoidance. Thus the indices are preserved exactly. Also every remaining nonintegral vertex still has its old simple normal cone.

## 4. Finishing the resolution equivariantly

For clarity, here is a finite cutting order that avoids simultaneous cuts at intersecting faces. Work in the original normal fan. Mark precisely its nonsimplicial cones. In descending order of their dimensions, perform the cuts for all marked cones of the current dimension. No new cone is marked.

A cut of the form (7) performs the stellar subdivision at the normal cone $\sigma$ of $F$, inserting the ray through $a$. Indeed the old vertices outside $F$ keep their normal cones. A new vertex on an edge leaving $F$ has normal cone spanned by $a$ and the old normal cone of that edge, since these are exactly its tight inequalities. These edge cones are the facets of vertex cones incident to $F$ that do not contain $\sigma$. Taking all faces gives the stated subdivision.

We justify the descending order. After the earlier steps every current cone has a description as the positive span of the following data.

- An unprocessed original cone $\tau$, possibly zero or simplicial.
- Rays inserted at a strict chain of processed original cones, each strictly containing $\tau$ and each contained in the next.

The span is a direct sum of the span of $\tau$ and the indicated independent ray directions, since each new ray lies in the relative interior of its original cone and the preceding cone is a proper face. Initially there are no inserted rays. Any original unprocessed cone contained in such a current cone lies in $\tau$. In fact it is a face of the largest original cone in the chain and must be a proper face since that cone was processed. A nonnegative combination using the interior ray of the largest cone with a positive coefficient cannot belong to a proper face. Removing those rays one by one proves the assertion.

Now take a marked original cone $\sigma$ of the next dimension to process. It is still a cone in the current fan because all earlier subdivisions were at strictly larger original cones. If a current cone contains $\sigma$, then $\sigma\subseteq\tau$. A simplicial $\tau$ is impossible because $\sigma$ would be a face of it. A larger nonsimplicial $\tau$ would already have been processed. Hence $\tau=\sigma$. In particular no current cone contains two distinct marked cones at this level. Their dual faces in the current polytope are pairwise disjoint, as any common vertex would give such a containing cone.

Perform the cuts simultaneously, using Section 3. On each affected cone the stellar subdivision replaces $\sigma$ by its interior ray and a proper face of $\sigma$, leaving the previous chain rays in place. This proves the description for the next stage, including all faces of the new cones. The marked set at each level is $G$-stable. After finitely many levels every residual $\tau$ is simplicial, hence so is every cone in the resulting fan. The final polytope is simple, is $G$-invariant and has all the prescribed periods and indices. $\square$

**Boundary of the conclusion.** Simplicity here is a statement about the number of incident facets. A requirement that the primitive facet normals at each vertex form an integer basis would be stronger. For example, when $m_{n-1}=1$, integral supporting constants and such a basis at every vertex force all vertices to be integral. Consequently that stronger condition would rule out some admissible index sequences.
