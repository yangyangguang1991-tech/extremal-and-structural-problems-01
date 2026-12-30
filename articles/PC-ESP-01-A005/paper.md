# Simplicial realization of all Ehrhart coefficient periods

Yang-Guang Yang  /  [PC-ESP-01-A005](README.md)  /  [ORCID](https://orcid.org/0000-0001-9236-7544)


## Abstract

We give a simplicial version of the coefficient-period construction. The main local polytope is the convex hull of two simplices at different heights. Its highest nonconstant periodic coefficient is determined by a projection of the lower simplex. Varying this projection and the height yields enough functions to correct each lower coefficient. After assembling the local pieces, equivariant stellar subdivisions finish the simplicial realization.

## 1. Statement and scope

Write $L_P(k)=\#(kP\cap\mathbb Z^n)$, $p_i(P)$ for the least positive period of the coefficient of $k^i$, and $m_i(P)$ for the least positive dilation at which the affine spans of all $i$-faces meet the lattice. A polytope is simplicial if all its proper faces are simplices.

**Theorem.** Let $G\le\mathrm{GL}_n(\mathbb Z)$ be finite. Given positive integers $p_i,m_i$ with

$$
 p_n=m_n=1,\qquad m_{i+1}\mid m_i,\quad p_i\mid m_i\ (0\le i<n),\qquad
 p_{n-1}=m_{n-1},
 \tag{1}
$$

there exists a full-dimensional simplicial $G$-invariant convex rational polytope with these coefficient periods and face indices.

The [base paper](base-paper.md) provides necessity, the case $n=1$, the prior-work comparison, and the convex assembly lemma used below. Assume $n\ge2$. This assertion does not require simultaneous simplicity.

[McAllister's Theorem 1.2](https://arxiv.org/pdf/2002.03257) allows polytopal balls, whereas the present question imposes convexity and simpliciality. Simplices in [Beck, Sam and Woods, Theorem 2](https://arxiv.org/pdf/math/0702242) realize a class of maximal-period examples. For the convex period and index theorem, including central symmetry, see [Luca Blanchi, Theorem 1 and Proposition 5](https://hexagonmath.org/2612.03939v1). Here we also require simpliciality and a prescribed finite group action.

## 2. A cap whose sides are simplices

Fix $0\le i<n$ and put $r=n-1-i$. In the horizontal space $\mathbb R^i\times\mathbb R^r$, let $U$ be the standard unit simplex in $\mathbb R^i\times\{0\}$, with $U=\{0\}$ when $i=0$. Let $\pi$ project onto $\mathbb R^r$. Fix an $r$-dimensional rational simplex $S$ there, with a point when $r=0$.

Choose $p\ge2$ and an integer $D>0$ coprime to $p$ with $DS$ integral. We will use $D$ arbitrarily large in specified residue classes, subject to these conditions. We claim that for all sufficiently large such $D$ there is a full-dimensional horizontal simplex $R$ with

$$
 \pi R=S,\qquad DR\text{ integral},
$$

such that

$$
 C=\operatorname{conv}\big((DR)\times\{0\},\ U\times\{D/p\}\big)
 \tag{2}
$$

has every set of at most $n+1$ vertices affinely independent. Moreover a translate of $U$ lies strictly inside $DR$.

**Proof.** Use the $r+1$ vertices of $S$ as projections of base vertices and choose $i$ additional projected points in the relative interior so that every at most $r+1$ of the projected points are affinely independent. When $r=0$, every projection is the same point and this condition concerns singletons only. Choose the first $i$ coordinates of all $n$ base points generically.

Here is the rank check for these choices. For $a\ge1$ top vertices and $b\ge1$ base vertices with $a+b\le n+1$, the top differences span a space of dimension $a-1$ in the active coordinates. The $b-1$ base differences have projected rank $\min(b-1,r)$. Their projected kernel has dimension $\max(0,b-1-r)$, which is at most $i-(a-1)$ by $a+b\le n+1$. Generic active coordinates therefore make that kernel injective modulo the top difference space. Indeed, with one base point fixed, all other active differences in this subset are free variables. Adding the height direction between the two groups proves affine independence. With only base points we obtain independence by the same rank computation with the top difference space zero. The top points alone are independent. These finitely many nonvanishing minor conditions can be satisfied simultaneously. Scaling all base points by $D$ preserves the difference-space conditions.

Start with fixed real choices satisfying the strict conditions and approximate the free coordinates on the grid $D^{-1}\mathbb Z$. The specified projected vertices are already on that grid. For sufficiently large $D$ all independence conditions persist and the additional projected points remain in the relative interior. The resulting $R$ contains a ball of radius bounded away from zero. Thus $DR$ contains a translate of $U$ in its interior. $\square$

Every facet of $C$ is a simplex by the independence condition. Translate the entire cap horizontally by the negative of a lattice vertex of its base when applying the assembly lemma. The counts below use the original coordinates, since every integral dilate of the translation is integral. To verify the strict direction condition of the assembly lemma, let $U+w\subset\operatorname{int}(DR)$. Every facet except the base has a top vertex. The direction $(w,-D/p)$ sends that vertex into the relative interior of the base, strictly decreasing the facet's supporting functional. A top inequality, when present, has the same property. These are simultaneous strict inequalities. The top is an $i$-simplex with all nonempty faces of index $p$.

## 3. The leading periodic contribution of the cap

In an integer layer of $kC$ put $q=Dk-pz$ where $z\ge0$ is integral and $0\le q\le Dk$. The horizontal section is

$$
 (k-q/D)U+q R. \tag{3}
$$

Consider

$$
 H(a,b)=\#\big(((a/D)U+bR)\cap\mathbb Z^{n-1}\big),\qquad a,b\in\mathbb Z_{\ge0}.
$$

This is polynomial in $(a,b)$ on each residue class modulo $D$ in each variable, including the boundary cases. This follows from the multivariate Ehrhart theorem, for example [Theorem 1.5 in *Lattice points in vector-dilated polytopes*](https://arxiv.org/pdf/1204.6142#page=4). We give a direct verification.

Take the cone in $\mathbb R^{n-1}\times\mathbb R^2$ with rays generated by $(u,D,0)$ for vertices $u$ of $U$ and $(Dv,0,D)$ for vertices $v$ of $R$. Its integral fibers over $(a,b)$ count $H(a,b)$. Triangulate this pointed full-dimensional cone using its rays, for instance by pulling a triangulation of its section at last-coordinate sum $D$. Choose a generic interior vector $w$ off every facet hyperplane of the triangulation. Assign each point to the maximal cone containing the point plus $\epsilon w$ for all sufficiently small $\epsilon>0$. This gives disjoint half-open simplicial cones. In the ray basis of each maximal cone, negative coordinates of $w$ correspond to open bounds and positive ones to closed bounds.

Suppose a maximal cone uses $u_1$ rays of the first kind and $u_2$ of the second. Both are positive. Since both final coordinates of $w$ are positive, at least one ray of each kind has a closed bound. Use $[0,1)$ on closed rays and $(0,1]$ on open rays for the fundamental parallelepiped. Each lattice representative has last coordinates $a_0<D u_1$, $b_0<D u_2$. Its count at matching residues is

$$
 \binom{(a-a_0)/D+u_1-1}{u_1-1}
 \binom{(b-b_0)/D+u_2-1}{u_2-1}.
$$

If a parameter lies below its representative, the corresponding upper entry is still nonnegative and the polynomial binomial coefficient vanishes. Thus the formula holds down to zero. Summing proves the stated polynomiality.

Substitute $a=Dk-q$, $b=q$. There exist quasi-polynomials $h_j(q)$ of period dividing $D$ such that throughout the range in (3) the count equals

$$
 H(Dk-q,q)=\sum_{j=0}^i k^j h_j(q),\qquad
 h_i(q)=\frac1{i!}\#(qS\cap\mathbb Z^r). \tag{4}
$$

Indeed, fix any integer $q\ge0$ and count the fibers over $y\in qS\cap\mathbb Z^r$. Each fiber in the first $i$ coordinates is $(k-q/D)U$ plus a fixed nonempty bounded convex set. It contains a translate of that simplex and is contained in its thickening by a fixed ball. The lattice count is $k^i/i!+O_q(k^{i-1})$ for $i>0$ by comparison with unit cubes. For $i=0$ each fiber is a point in the zero-dimensional active space. Polynomiality in $k$ on this fixed $q$ now proves (4), including the vanishing of all higher powers. It holds for every $q$ because one can take arbitrarily large $k$ for each $q$.

Write $H_j(t)=\sum_{q\ge0}h_j(q)t^q$. These are proper rational functions whose poles lie at $D$-th roots of unity, by summing polynomials on residue classes. Summing (4) over heights gives

$$
 L_C(k)=[t^{Dk}]\frac{\sum_{j=0}^i k^j H_j(t)}{1-t^p}.
$$

As in [the base paper](base-paper.md), every $D$-th root contributes an ordinary polynomial. Thus modulo ordinary polynomials there are only terms through degree $i$, all with period dividing $p$. The coefficient in degree $i$ is, modulo a constant,

$$
 \frac1{p\,i!}\sum_{\substack{\zeta^p=1\\\zeta\ne1}}
    \zeta^{-Dk}\,E_S(\zeta),
 \qquad E_S(t)=\sum_{q\ge0}\#(qS\cap\mathbb Z^r)t^q .
 \tag{5}
$$

In (5) the rational function $E_S$ is evaluated by continuation. No nontrivial $p$-th root is a pole.

### A three-dimensional check

Take $p=3$, $D=2$, $i=2$, and top $U=\operatorname{conv}(0,e_1,e_2)$ at height $2/3$. Use the base $DR=\operatorname{conv}((0,0),(3,1),(1,4))$. The edge directions of these two triangles are pairwise nonparallel across the two groups. Direct horizontal lattice counts for $k=1,\ldots,12$ give
```text
8 34 92 184 338 558 831 1218 1705 2255 2980 3839
```
For reproduction, in layer $z$ take the convex hull of all sums $3z u+(2k-3z)v$ over top and base vertices in horizontal coordinates. Count points with both coordinates even, then sum over $0\le z\le\lfloor2k/3\rfloor$. The three residue polynomials have common cubic coefficient $17/9$ and quadratic coefficient $23/6-\tfrac12\{2k/3\}$, as predicted by (5) up to the constant. Here $\{x\}=x-\lfloor x\rfloor$.

## 4. Correcting lower periodic functions

We will use the following consequence of (5). For $0\le i\le n-2$ and a given $m\ge1$, any rational-valued periodic function of period dividing $m$ is obtainable modulo a constant as the degree-$i$ contribution of a finite positive rational combination of caps. Each cap has top dimension $i$ and index dividing $m$, and changes higher coefficients only by constants.

**Proof.** There is nothing to construct if $m=1$. Fix $p\mid m$, $p>1$, and use $r=n-1-i\ge1$. For the simplex $S$ choose

$$
 y_j\ge0,\qquad \sum_{j=1}^r d_j y_j\le1
$$

with each $d_j$ a positive integer coprime to $p$. Then

$$
 E_S(t)=A_1(t)\prod_{j=1}^r A_{d_j}(t),\qquad A_d(t)=\frac1{1-t^d}.
$$

A single axis can be changed from cost $d_j y_j$ to $y_j/3$ on the positive axis, or to $(p-1)|y_j|$ on the whole axis. In the latter case the new simplex has the positive intercepts on the other axes and the two signed intercepts on this axis. The modified factors are respectively $B=3A_1-2$ and $J=2A_{p-1}-1$. These counts follow by rounding a third up when all remaining costs are integral, or by counting the two signs at each positive multiple of $p-1$.

For each nontrivial $p$-th root $\zeta$ and $d'\equiv-d\bmod p$ we have

$$
 A_d+A_{d'}=1,\qquad 2B+3J=-1,\qquad -A_d=A_{d'}+2B+3J.
 \tag{6}
$$

The arguments on the right and left here are all $\zeta$. Hence the negative of (5) can be realized in degree $i$ by positive copies. The heights can be kept in the same residue class modulo $p$ by taking $D$ in that class sufficiently large and divisible by every $d_j,d',p-1$ needed. The Chinese remainder theorem applies because these divisors are each coprime to $p$. Only the degree-$i$ coefficient is being prescribed at this stage.

Let $\xi=\exp(2\pi\mathrm i/p)$. Given any units $a_0,\ldots,a_r$ modulo $p$, choose $d_j\equiv a_j a_0^{-1}\pmod p$ and $D\equiv-a_0^{-1}\pmod p$. Formula (5) has Fourier coefficient at frequency $\xi^k$ equal to

$$
 \frac1{p\,i!}\prod_{j=0}^r\frac{1}{1-\xi^{a_j}}. \tag{7}
$$

The factors in (7) independently range over the units. Products of any fixed length at least two span $\mathbb Q(\xi)$ over $\mathbb Q$. To see this, the case $p=2$ is immediate. For $p>2$ write $V_a=1/(1-\xi^a)$. Then $V_a+V_{-a}=1$ and $W_a=V_a-V_{-a}=\mathrm i\cot(\pi a/p)$. Choosing the units modulo sign, the $\varphi(p)/2$ resulting $W_a$ are independent over $\mathbb Q$ by Okada's theorem, as quoted in [Gun, Kandhil and Philippon, Theorem 19](https://arxiv.org/pdf/2212.00366#page=6), at $k=1$. Multiplication by any fixed nonzero $W_b$ interchanges the two eigenspaces of complex conjugation bijectively. Hence the $W_a$ span the negative eigenspace and the $W_aW_b$ span the positive one. Factors $1=V_a+V_{-a}$ pad all products to the chosen length.

For a rational-valued sequence of period dividing $m$, the Fourier coefficient at frequency $\xi^k$ belongs to $\mathbb Q(\xi)$, and those at other primitive frequencies of order $p$ are its Galois conjugates. The same holds in (5). In descending order of divisors $p>1$ of $m$, match the coefficient at one primitive frequency using (7) and rational linear combinations. This matches all primitive frequencies of that order. Only lower orders dividing $p$ may also be affected. After the last step, the discrepancy is constant. Use (6) to replace every negative rational weight in degree $i$ by positive ones. This proves the consequence. $\square$

## 5. The prescribed data before subdivision

Keep a list with positive rational weights, and interpret periodic coefficients modulo constants. If $p_{n-1}>1$, start with a cap with $i=n-1$, $p=p_{n-1}$ and $D\equiv-1\bmod p$. Here $S$ is zero-dimensional, so $E_S=A_1$ and every primitive frequency in (5) is nonzero. This realizes the prescribed least period in degree $n-1$.

Proceed in descending order $i=n-2,\ldots,0$. If $m_i>1$, first add one cap with top dimension $i$ and index $m_i$, choosing all $d_j=1$. The current degree-$i$ coefficient has period dividing $m_i$ by (1) and (5). Choose as target $\mathbf1_{p_i\mid k}$ modulo constants, with the constant target when $p_i=1$. Section 4 realizes the difference in this degree by additional positive rational weights without affecting any higher degree modulo constants. The process retains the initial cap providing the required index $m_i$.

Clear all rational denominators at once. Multiplying a nonconstant periodic function by a positive integer preserves its least period. Use the assembly lemma of [the base paper](base-paper.md) with $G$. The same argument as in Section 5 of [the base paper](base-paper.md) shows that each $m_h(P)$ is the least common multiple of the top indices over tops of dimension at least $h$, giving exactly $m_h$. For an empty list use an invariant full-dimensional lattice polytope.

Every facet containing a nonintegral vertex is a simplex. In fact, in cap coordinates that vertex has positive height. Its incident facets agree locally with cap facets by the assembly lemma. The supporting plane of such a facet strictly misses every other cap and all vertices of the central reference polytope except possibly the vertex assigned to this cap, which lies in its base. Thus the entire facet is just the corresponding cap facet. In particular every nonsimplicial proper face has only integral vertices, as does every facet containing such a face.

## 6. Equivariant stellar subdivision at integral faces

We include the details because the positions of the new vertices matter for the periodic coefficients. Suppose that $P$ currently has the property that every facet incident with a nonintegral vertex is a simplex. Mark a nonsimplicial proper face $F$. A new point beyond exactly the facets containing $F$ and strictly beneath all the other facets effects a stellar subdivision at $F$. Indeed each old facet visible from the point disappears from the boundary, and the new boundary facets are pyramids from the point over the ridges separating visible from invisible facets. This follows by intersecting with a two-dimensional transverse section at each ridge, or by taking the normal cone of the ridge. All visible facets have only integral vertices.

Here is a simultaneous construction for a $G$-stable collection of such faces, no two lying in a common proper face. Choose $x_F$ as the average of the vertices of $F$, and $o$ as the average of the vertices of $P$. Then $x_F\in\operatorname{relint} F$ and $o\in\operatorname{int} P$. Put

$$
 y_F=x_F+\epsilon(x_F-o).
$$

For sufficiently small $\epsilon>0$ the points have the required strict supports and are equivariant. The operations at this level do not interfere. For each horizon ridge of the operation at $F$, the plane through that ridge and $y_F$ tends as $\epsilon\downarrow0$ to the plane of its visible facet. Indeed $x_F$ is in that facet and lies off the ridge's affine span, since the other facet at the ridge does not contain $F$. Every $x_{F'}$ for another face at this level is strictly beneath the visible facet. Therefore every $y_{F'}$ is strictly beneath the new facet plane for sufficiently small $\epsilon$. Finiteness permits one choice for all the points. Inserting the points in any order now has the same effect. In particular the successive added regions meet the previous hull along exactly the intended visible facets.

All these conditions persist under sufficiently small perturbations. Dilate $P$ by a large integer $L\equiv1\bmod m_0$. For one $F$ per orbit, approximate $Ly_F$ by a lattice point in the fixed subspace of the stabilizer of $F$. Such approximations have bounded error, since the fixed subspace of finitely many integral matrices is rational and its integral points form a full lattice there. Propagate equivariantly to the orbit. On rescaling by $1/L$, the errors tend to zero. Thus the prescribed strict incidences hold with integral new vertices.

For one insertion, the enlarged hull is the union of the old polytope and pyramids over its visible facets. The bases, the pyramids, and all nonempty intersections used by inclusion-exclusion are lattice polytopes. For example the intersection of several pyramids is their common apex together with the cone segments from it to the common base face, if such a face exists. The reason is that a ray from the apex meets the visible boundary first at a unique point. Intersection with the old polytope restricts these pyramids to their bases. Consequently each insertion changes the count by an ordinary polynomial. Also all new facets are integral. The old facets containing any nonintegral vertex are unchanged. Every old face of index greater than one lies in one of those unchanged facets, and any new face lies in an integral facet with all its subfaces integral. Thus all face indices are preserved. The dilation preceding each level preserves every index $d$ because $d\mid m_0$ and $\gcd(d,L)=1$. On the count it sends $c_i(k)$ to $L^i c_i(Lk)=L^i c_i(k)$, preserving every coefficient period.

For the order of operations, mark the nonsimplicial proper faces of the original polytope and process those faces in descending order of dimension. Lower-dimensional original faces persist until processed, since subdividing a face leaves its boundary intact. To verify simultaneous placement at each level, keep the following description of current proper faces. Each is an iterated pyramid over an unprocessed original face, possibly empty, with apices belonging to a strictly increasing chain of processed original faces containing that base. The empty chain is allowed. This holds initially. A remaining original face lying in such a pyramid lies in its base, since the pyramid's only vertices outside its base are the new apices and the base is a face of the pyramid.

At the next dimension, any current proper face containing a marked original face $F$ must have residual base exactly $F$. A simplex base cannot contain a nonsimplicial face, and a larger nonsimplicial original base would already have been processed. Two different marked faces at this level therefore cannot lie in a common proper face. Stellar subdivision replaces the part based on $F$ by pyramids with the new apex over its boundary, retaining the older chain of apices. Equivalently, in each affected facet the ridges missing $F$ replace the base by one of its facets, whereas a ridge obtained by omitting a previous apex still contains $F$. This proves the stated description inductively. The collection at each level is $G$-stable.

At the end the residual bases are simplices or empty, so all proper faces are simplices. All steps preserve (1) and the individual prescribed values. This proves the theorem. $\square$

**Dependence on auxiliary results.** The ingredient beyond the [base paper](base-paper.md) used to span arbitrary lower-degree functions is Okada's cotangent independence theorem. The proof above supplies the bivariate lattice-count argument separately. The construction is an existence argument and gives no small bound on the number of required caps.
