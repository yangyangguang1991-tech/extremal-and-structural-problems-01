# Prescribing all coefficient periods of a convex rational polytope

Yang-Guang Yang  /  [PC-ESP-01-A003](README.md)  /  [ORCID](https://orcid.org/0000-0001-9236-7544)


## Abstract

Let $p_0,\ldots,p_{n-1}$ be arbitrary positive integers. We construct a full-dimensional convex rational polytope in $\mathbb R^n$ whose Ehrhart coefficient of degree $i$ has least positive period $p_i$ for every $i<n$. We can prescribe the face indices at the same time, subject exactly to their divisibility relations, McMullen's coefficient bounds, and the equality for the second leading coefficient due to Beck, Sam and Woods. We can also impose invariance under any given finite subgroup of $\mathrm{GL}_n(\mathbb Z)$. The construction uses a finite difference of local counting functions. Three actual polytopes realize each required negative summand modulo an ordinary polynomial. A unimodular placement argument then assembles all summands into one convex body.

## 1. Question, comparisons and statement

For a full-dimensional convex rational polytope $P\subseteq\mathbb R^n$, write

$$
 L_P(k)=\#(kP\cap\mathbb Z^n)=\sum_{i=0}^n c_i(k)k^i,\qquad k=1,2,\ldots.
$$

By Ehrhart's theorem, the $c_i$ are rational-valued periodic functions. Their uniqueness follows by comparing polynomials on each common residue class. Write $p_i(P)$ for the least positive period of $c_i$, taking $1$ for a constant.

McAllister and Rochais ask in Section 1 of [*Periods of Ehrhart coefficients of rational polytopes*](https://arxiv.org/pdf/2601.22992) what period sequences can occur. Their paper [appeared in 2018](https://doi.org/10.37236/6059). We address the following precise convex version.

> For fixed $n\ge 1$, which tuples $(p_0,\ldots,p_n)$ occur for a full-dimensional convex rational polytope in $\mathbb R^n$?

Here are distinctions relevant to that question.

| Work | Scope |
|---|---|
| [McAllister and Woods, Theorem 2.2](https://arxiv.org/pdf/math/0310255) | Prescribes the overall minimum period and denominator in dimension at least two. The overall period is the least common multiple of the coefficient periods. Their Example 3.3 already disproves monotonicity of coefficient periods. |
| [Beck, Sam and Woods, Theorems 1–3](https://arxiv.org/pdf/math/0702242) | Gives the index bounds, constructions with maximal coefficient periods, and the equality for the second leading coefficient. |
| [McAllister and Rochais, Theorems 1.3–1.4](https://arxiv.org/pdf/2601.22992) | Gives convex examples with sequence $(1,p,1,\ldots,1)$ and additional examples allowing nonconvexity. |
| [McAllister, Theorems 1.1–1.2](https://arxiv.org/pdf/2002.03257) | Gives convex examples with sequence $(p_0,p_1,1,\ldots,1)$ in all dimensions $n\ge2$ and arbitrary sequences for rational polytopal balls allowing nonconvexity. This already covers the entire convex question in dimension two. |

Related work concerns [alternating inequalities](https://arxiv.org/abs/2611.15122), [algorithms for the overall period](https://arxiv.org/abs/2612.08810) and [equivariant series for involutions](https://arxiv.org/abs/2610.17988). [Luca Blanchi, Theorem 1 and Proposition 5](https://hexagonmath.org/2612.03939v1) gives the convex period and index classification, including central symmetry. Here the prescribed finite group acts on the entire polytope.

For a nonempty face $F$ let $d(F)$ be the least positive integer $a$ with
$\operatorname{aff}(aF)\cap\mathbb Z^n\ne\varnothing$. Define

$$
 m_i(P)=\operatorname{lcm}_{\dim F=i} d(F).
$$

**Theorem.** Given $n\ge1$ and a finite subgroup $G\le\mathrm{GL}_n(\mathbb Z)$, the possible pairs of sequences $(p_i(P))_{i=0}^n$ and $(m_i(P))_{i=0}^n$ for full-dimensional $G$-invariant convex rational polytopes are exactly the positive integer sequences satisfying

$$
 p_n=m_n=1,\qquad
 m_{i+1}\mid m_i,\quad p_i\mid m_i\quad(0\le i<n),\qquad
 p_{n-1}=m_{n-1}. \tag{1}
$$

In particular, given arbitrary $p_0,\ldots,p_{n-1}$, set $p_n=1$ and $m_i=\operatorname{lcm}(p_i,\ldots,p_n)$. This yields the requested periods, with the smallest possible denominator $m_0$. Taking the full group of signed coordinate permutations gives an origin-symmetric example invariant under all permutations of coordinates.

**Necessity.** For $\operatorname{aff}(F)=x+V$, the integers $a$ for which $ax+V$ meets the lattice form a nonzero subgroup of $\mathbb Z$. Thus $d(F)$ divides every positive such $a$. Face inclusion gives $m_{i+1}\mid m_i$. Full dimension gives $m_n=p_n=1$. The remaining assertions are McMullen's divisibility theorem and the equality of Beck, Sam and Woods, stated as Theorems 1 and 3 in the paper linked above.

For $n=1$ the interval $[-1/p_0,1/p_0]$ works. Henceforth $n\ge2$. We write $f\equiv g$ if $f-g$ is an ordinary polynomial on the positive integers.

## 2. Convex assembly

A cap $C$ will mean a full-dimensional convex rational polytope with coordinates $(x,z)\in\mathbb R^{n-1}\times\mathbb R$, described by $z\ge0$ and finitely many other inequalities $a\cdot(x,z)\le b$. We require that

1. its base $B=C\cap\{z=0\}$ is an $(n-1)$-dimensional lattice polytope containing the origin,
2. the open cone of vectors $v$ satisfying $v_z<0$ and $a\cdot v<0$ for every other inequality is nonempty.

**Lemma 1.** For any finite list of caps $C_s$, one can place $|G|$ copies of each by integer translations and unimodular linear maps so that the copies are disjoint and their union with a full-dimensional lattice polytope $K$ is a $G$-invariant convex polytope $P$. Each copy meets $K$ in precisely its base. In particular

$$
 L_P\equiv |G|\sum_s L_{C_s}. \tag{2}
$$

**Proof.** Every nonempty open cone defined by strict homogeneous linear inequalities contains a basis of $\mathbb Z^n$. Choose a primitive integer vector inside, extend it to a lattice basis, and add large positive integer multiples of the first vector to the others.

We first choose a full-dimensional $G$-invariant lattice polytope $S$ with at least one free vertex orbit for each cap. Average a Euclidean inner product over $G$, then choose sufficiently many points on its unit sphere in distinct free orbits, including $n+1$ affinely independent points. This is possible since the fixed subspace of every nonidentity element is proper and the sphere has positive dimension. Every selected point and its images are strictly exposed among the finite set by strict convexity. Perturb the representatives to rational points, propagating each perturbation by the group action. Strict exposure, affine independence of the chosen $n+1$ points, and freeness persist for sufficiently small perturbations. Clear denominators and take the convex hull.

Assign each cap to a different orbit representative $v_s$. For this vertex the integral covectors strictly positive on every $w-v_s$, $w$ another vertex of $S$, can be chosen as a lattice basis by the open-cone observation in the dual space. In its dual vector basis $b_1,\ldots,b_n$, all these differences have strictly positive coordinates. Let $U_s$ take a lattice basis in the open cone of $C_s$ to $b_1,\ldots,b_n$. Then $U_s^{-1}(w-v_s)$ satisfies every strict direction inequality for the cap. Use the placements

$$
 T_{s,g}(y)=M g v_s+g U_s y,\qquad g\in G,
$$

where $M$ is a sufficiently large positive integer. Freeness ensures that distinct placements use distinct vertices. At any one placement, each other cap vertex in local coordinates has the form
$M U_s^{-1}(w-v_s)+O(1)$ after applying $g^{-1}$, for some other vertex $w$. Hence all other caps lie strictly in $z<0$ and strictly satisfy all the other local inequalities. The same holds for the other vertices of $MS$. One $M$ suffices because only finitely many strict inequalities and vertices occur. The vertex at this placement belongs to the base.

Take the convex hull $P$ of $MS$ and all placed caps. In the coordinates of each placement, the inequalities other than $z\ge0$ hold on all of $P$. Consequently

$$
 P\cap\{z\ge0\}=C,\qquad P\cap\{z=0\}=B \tag{3}
$$

in those coordinates. The caps are disjoint. Let $K$ be the intersection of $P$ with the half-spaces $z\le0$ from all placements. It contains $MS$. A vertex of $K$ off every cutting plane is a vertex of $P$ and comes from $MS$. A vertex on a cutting plane is a vertex of the corresponding lattice base by (3), since all other cutting planes strictly miss that base. Thus $K$ is a lattice polytope. Inclusion-exclusion for positive dilations subtracts just the base counts. Those and $L_K$ are ordinary polynomials, proving (2). $\square$

## 3. Caps that realize both signs

Fix $p\ge2$, set $D=p-1$, and choose $u_j\in\{0,1\}$ for $1\le j<n$. Put $y_+=\max(y,0)$ and define

$$
 C(u)=\{x_j\ge0,\ z\ge0,\quad pz+\sum_{j=1}^{n-1}(x_j-u_j)_+\le D\}.
$$

If $u_j=0$ we may modify this one axis in either of two ways.

- In $C^{(3)}$ replace its cost $x_j$ by $x_j/3$.
- In $C^{(\pm)}$ remove the condition $x_j\ge0$ and replace its cost by $D|x_j|$.

All costs are maxima of finitely many affine functions. Taking the horizontal direction components equal to one and the last component sufficiently negative meets the strict direction requirements of Lemma 1.

Put $U=\prod_j[0,u_j]$. Each of the three polytopes is the convex hull of

$$
 (U+D R)\times\{0\}
 \quad\text{and}\quad U\times\{D/p\}. \tag{4}
$$

Here $R$ is the convex hull of zero and the ordinary axis endpoints $e_j$, replacing the modified endpoint by $3e_j$ or the pair $\pm e_j/D$. Indeed the horizontal section at height $z$ is $U+(D-pz)R$, by separating the part inside the box from each coordinate's excess. The base is integral. The top is a box of dimension $\sum_j u_j$ in a plane of reduced height denominator $p$, and dilation by $p$ makes its vertices integral. Thus each nonempty face of the top has index exactly $p$.

For an integer height $z$ of $kC$, the available cost is $Dk-pz$. Let $A(t)=(1-t)^{-1}$. The ordinary coordinate has $u_j k+1$ zero-cost choices and one choice for each positive integer cost. In the first modification all other costs are integral, so we can round $x_j/3$ up, giving three choices per positive integer cost. The second modification gives two choices at each positive multiple of $D$. The respective cost series are

$$
 F_j(t;k)=u_jk+A(t),\qquad B(t)=1+\frac{3t}{1-t},\qquad
 H_D(t)=\frac{1+t^D}{1-t^D}.
$$

Summing unused cost and height gives the exact formula

$$
 L_C(k)=[t^{Dk}]\frac{A(t)\prod_j F_j(t;k)}{1-t^p}. \tag{5}
$$

Treat $k$ temporarily as a parameter. The rational function is proper. Poles at $D$-th roots of unity contribute an ordinary polynomial in $k$ upon taking the coefficient of $t^{Dk}$, since the exponential factor is one. The other poles are the simple poles at nontrivial $p$-th roots $\zeta$. Partial fractions give

$$
 L_C(k)\equiv \frac1p\sum_{\zeta^p=1,\ \zeta\ne1}
  \zeta^k A(\zeta)\prod_j F_j(\zeta;k). \tag{6}
$$

We used $\zeta^{-Dk}=\zeta^k$. At every such root, writing $A=A(\zeta)$, we have $B=3A-2$ and $H_D=1-2A$. Thus

$$
 L_{C^{(3)}}+2L_{C^{(\pm)}}\equiv -L_{C(u)} \tag{7}
$$

whenever a zero-width coordinate is available. This identity also holds for $p=2$.

## 4. Isolating one coefficient

Fix $0\le i<n$ and $p\ge2$. Use the signed sum over $S\subseteq\{1,\ldots,i\}$ of the caps with $u=\mathbf1_S$, with signs $(-1)^{i-|S|}$. Each negative summand has a zero-width coordinate, so replace it by the three positive copies in (7). The finite difference in (6) replaces each of the first $i$ factors by $(k+A)-A=k$. The remaining factors are $A$. The actual list of caps therefore contributes, modulo a polynomial,

$$
 k^i\,g_{n-i,p}(k),\qquad
 g_{\ell,p}(k)=\frac1p\sum_{\zeta^p=1,\ \zeta\ne1}
                 \frac{\zeta^k}{(1-\zeta)^\ell}. \tag{8}
$$

Every primitive $p$-th root has nonzero coefficient. Translating the argument by any period must fix each Fourier term by uniqueness of the finite Fourier expansion. Therefore the least period is $p$. The case $i=0$ needs just one ordinary cap. For $i=n-1$ the fully active term has positive sign, so it needs no replacement.

Apply this construction separately to each $p_i>1$ with $i<n$. Equation (2) multiplies all contributions by the same positive integer. The terms in (8) occur at distinct powers of $k$, hence none can cancel another coefficient's frequency. This proves the assertion about arbitrary period vectors.

## 5. Keeping track of every face index

For each $0\le j\le n-2$ with $m_j>1$, add an ordinary cap with $p=m_j$ and $j$ active axes, together with its three counterparts from (7). This group contributes an ordinary polynomial. Its top faces have dimension $j$ and index $m_j$. If $m_{n-1}>1$, the construction for $p_{n-1}=m_{n-1}$ already includes a top of dimension $n-1$ with that index. Perform the assembly once with the enlarged list. With an empty list one can simply use $S$.

Each top is exposed in the entire convex hull by its local height. A face meeting $K$ meets it in a nonempty face of a lattice polytope, so it contains a lattice point. A face disjoint from $K$ belongs to just one cap by connectedness. It is a face of that cap, disjoint from the base, so (4) puts it entirely in the top. Consequently $m_h(P)$ equals the least common multiple of the top indices for tops of dimension at least $h$, with empty least common multiple one. Every cap for the term of degree $i$ has top dimension at most $i$ and index $p_i\mid m_i$. Together with the extra groups, condition (1) implies the required equality at every $h$. This proves the theorem. $\square$

**Scope.** The construction controls the least periods and the indices. It leaves freedom in the ordinary polynomial part of $L_P$.
