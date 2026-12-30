# Lines on quartic moment varieties and the six-term Vinogradov integral

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A012

Write $J_{s,4}(H)$ for the number of ordered solutions in positive integers at most $H$ of

$$
                   \sum_{i=1}^s x_i^j=\sum_{i=1}^s y_i^j,\qquad 1\le j\le4 .
$$

**Theorem.** For every $\epsilon>0$,

$$
 J_{6,4}(H)=6!\lfloor H\rfloor^6+
               O_\epsilon(H^{4+4\cdot24^{-1/4}+\epsilon}).
$$

The exponent before the loss is less than $5.80721$. The main geometric step is to exclude all lines through each selected point after four linear cuts. A net of three quadrics, followed by a cubic condition on their common zero set, controls the line directions. The [companion note PC-ESP-01-A011](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A011/paper.md) allows arbitrary four powers, with a weaker exponent and a different argument for lines. The two proofs share the point estimates and the exclusion of surfaces of small degree.

## Coincident variables

Let $f(\alpha)=\sum_{1\le n\le H}\exp(2\pi i\sum_{j=1}^4\alpha_j n^j)$ on the probability torus of dimension four. By orthogonality and [Bourgain, Demeter and Guth](https://arxiv.org/pdf/1512.01565#page=1), $\int |f|^{12}=J_{6,4}(H)\ll_\epsilon H^{6+\epsilon}$. With a prescribed same-side pair equal, orthogonality and Holder's inequality bound the number by

$$
 \int |f(2\alpha)||f(\alpha)|^{10}\,d\alpha
 \le \|f(2\,\cdot)\|_{12}\|f\|_{12}^{10}
 =J_{6,4}(H)^{11/12}.
$$

Here the remaining Holder factor is the constant one, and doubling preserves Haar measure. A common entry across sides can be canceled at cost $O(H)$. For the remaining off-diagonal solutions use the Vaughan-Wooley estimate $O(H^{\sqrt{21}})$ for five terms, recorded in [Wooley, equation (1.4)](https://arxiv.org/pdf/2107.12238#page=1). The diagonal contributes $6!\lfloor H\rfloor^6+O(H^5)$ including repetitions. All errors here are below the stated bound. It remains to count solutions with twelve distinct coordinates.

[Wooley](https://arxiv.org/pdf/2107.12238#page=1) discusses the distinction between sharp moment bounds and paucity of off-diagonal solutions. [Davidson and Wooley, Theorem 1.2](https://hexagonmath.org/pdf/2612.01303v1#page=2) derive moment bounds for general systems under weak Bombieri-Lang. An estimate with an unrestricted factor $H^\epsilon$ on the diagonal scale does not by itself yield the asymptotic here. [Salberger and Wooley, Corollary 1.4](https://www.math.purdue.edu/~twooley/publ/hyperqdb.pdf#page=3) already give power savings for a single sufficiently high power. For example, with six terms the bound $O_e(H^{11/2})$ applies for $e>12^{24}$, and one can discard the other equations in that case.

## A net of quadrics at a selected point

Write $z=(x_1,\ldots,x_6,y_1,\ldots,y_6)$ and let $\varepsilon_i$ have sign positive on the first half and negative on the second, with absolute value one. Write $M_j=\sum_i\varepsilon_i z_i^j$, so $M_0=\cdots=M_4=0$. A complex line $z+tv$ on the moment variety must satisfy

$$
\begin{aligned}
 v&\in U=\{v:\ \sum_i\varepsilon_i z_i^j v_i=0,\quad 0\le j\le3\},\\
 Q_g(v)&=\sum_i\varepsilon_i g(z_i)v_i^2=0\quad(\deg g\le2),
 \qquad C(v)=\sum_i\varepsilon_i v_i^3=0 .
\end{aligned}
$$

The Vandermonde matrix gives $\dim U=8$. The subspace $W=\langle{\bf1},z\rangle$ lies in $U$ and in the radical of every $Q_g|_U$. Translation by $w\in W$ preserves $C$ on the intersection of the quadrics. Indeed the term quadratic in $v$ vanishes by $Q_g=0$, the linear term by membership in $U$, and the constant by the moments.

Put $F(T)=\prod_i(T-x_i)$, $G(T)=\prod_i(T-y_i)$ with six factors each. By Newton's identities $D_0=G-F$ is nonzero of degree at most one. Consider

$$
 S(t)=\sum_i\frac{\varepsilon_i}{z_i-t}
 =\frac{G'(t)}{G(t)}-\frac{F'(t)}{F(t)}
 =\frac{D_0'F-D_0F'}{FG}.
$$

The numerator has no zero at a pole. If $D_0$ is constant, it has five simple roots by Rolle's theorem and $M_5=0$, $M_6\ne0$ by expansion at infinity. Otherwise it has degree six and at most one repeated root, of multiplicity two. To prove this write $D_0(t)=a(t-c)$. The numerator has derivative $-D_0 F''$ and does not vanish at $c$ since $F$ and $G$ are coprime. The roots of $F''$ are simple and interlace the five simple real roots of $F'$. A repeated root $r$ therefore satisfies

$$
                   c=r-F(r)/F'(r).
$$

In the open interval of consecutive zeros of $F'$ containing $r$ there is a unique root $x$ of $F$. The derivative has constant sign there and $|F'|$ attains its maximum at $r$. Integration from $x$ to $r$ shows that $c$ lies between $x$ and $r$. These intervals are disjoint, proving uniqueness.

For every distinct finite root $r$ take $u_r=((z_i-r)^{-1})_i$. At a double root also take $w_r=((z_i-r)^{-2})_i$. In the constant case add $u_\infty=(z_i^2)_i$. These six vectors belong to $U$ by division of the monomials, the moments and the required vanishing of $S(r)$ and, at a double root, $S'(r)$. They give a basis modulo $W$. Indeed a dependence would be a rational function with the designated poles and polynomial part of degree at most two, vanishing at twelve distinct points. Clearing denominators gives degree at most eight, forcing all coefficients to vanish.

Use this basis as a section of $U/W$. Partial fractions give mutually orthogonal blocks for each of the three quadrics. For finite distinct poles all terms in the cross products are killed by the moments or the vanishing at those poles. The same division handles the infinity cross terms since their polynomial parts have degree at most three. The finite simple block equals $S'(r)g(r)$, the infinity block equals $M_6[t^2]g$ and the double block equals

$$
 \begin{pmatrix}0&\alpha g(r)\\
 \alpha g(r)&\beta g(r)+\alpha g'(r)\end{pmatrix},
 \qquad \alpha=S''(r)/2\ne0,\quad \beta=S'''(r)/6.
$$

## The cubic condition

At a common zero in $\mathbb P(U/W)=\mathbb P^5$ with dependent gradients, the representative belongs to the radical of a nonzero $Q_g$. View $g$ as a binary quadratic, with at most two distinct roots including infinity. If only simple blocks are used, at most two coordinates can occur. Their evaluation functionals on quadratics are independent, so the common-zero equations force both coordinates to vanish. If a double block occurs, $g$ must vanish there. For a simple zero of $g$ the radical in that block is just $u_r$ and the equations kill any other coordinate. For a double zero of $g$, there is no other block and $Q_{t-r}=0$ kills the $w_r$ coordinate.

Thus the rank-drop locus of the intersection has at most one point. Every component has dimension at least two by the height theorem, so the intersection is a pure complete intersection surface. It is generically reduced and Cohen-Macaulay, regular in codimension one and hence normal by Serre's criterion. Projective complete intersections of positive dimension are connected, so the surface is integral. Its homogeneous complete intersection ideal is saturated by positive depth at the vertex.

If a double root occurs, $C(u_r)=\alpha\ne0$ at a common zero. Otherwise all blocks are simple and at least five are finite. If $C$ vanished on the surface, its restriction to the chosen section would satisfy $C=\sum_{j=0}^2\ell_j Q_{t^j}$ for linear forms $\ell_j$. Fix a finite root $s$. For each other finite root $r$ compare the coefficient with coordinate $r$ squared and coordinate $s$ to the first power. Partial fractions give

$$
           \frac{3S'(r)}{r-s}=S'(r)\sum_{j=0}^2\ell_j(u_s)r^j .
$$

A polynomial of degree two or less cannot agree with $3/(r-s)$ at four distinct $r$, as multiplication by $r-s$ shows. Therefore the cubic cuts the surface properly in either case. The allowed projective directions in $\mathbb P(U)$ have dimension at most three after restoring the two-dimensional $W$, including the vertex $\mathbb P(W)$.

## Smooth slices avoiding lines

Homogenize in $\mathbb P^{12}$ with one extra coordinate. Rank can drop for the four equations only when the original coordinates take at most three distinct values, by the Vandermonde criterion. The projective dimension of this locus is at most three, and for the first three equations it is at most two. Thus the original intersections have expected dimension by the height theorem and the Jacobian criterion. Four general hyperplanes through $z$ avoid the singular loci and cut the tangent spaces independently. Bertini gives smoothness away from $z$. The four independent linear conditions on directions also avoid the entire closed set of possible directions found above. This yields a smooth fourfold $Y$ of type $(1,2,3,4)$ in $\mathbb P^8$, whose first three equations give a smooth fivefold. No line in $Y$ passes through the selected point.

All conditions are open of bounded complexity. In the notation $Az'=Az$ the grid argument below gives a fixed finite list of integral matrices $A$. There are $O(H^4)$ possible right hand sides. Assign each selected point to one good slice and count only assigned points on it.

## Point estimates with varying degrees

Work in fixed $\mathbb P^N$ and count points $[1:x]$ with integral coordinates of absolute value at most $H\ge2$. Use projective degrees, take reduced components over $\mathbb Q$ at each cut and call a component isolated if it is a maximal irreducible subset of the zero locus. Intersections with other components are allowed. The following estimates are uniform in the coefficients. The small positive $\eta$ can be chosen after all dimensions are fixed.

**Bounded degree.** If an integral variety $V$ has bounded degree $d$ and dimension $s\ge1$, all its points under consideration lie on one rational form of degree

$$
                     O_{N,d,\eta}(H^{d^{-1/s}+\eta})
$$

which does not vanish identically on $V$. Ignore components at infinity. Project linearly onto $\mathbb P^{s+1}$ retaining the first coordinate. A general projection misses $V$ at its center and is finite, since the hyperplane bundle pulls back to an ample bundle. It is generically one-to-one. Indeed for distinct affine points, equality of projected coordinates imposes $s+1$ linear conditions on the matrix. Thus the double locus for a general matrix has dimension at most $s-1$, also after extension of scalars. In characteristic zero this preserves the degree. For bounded degree choose the matrix from a fixed integer grid. Here and below we use that conditions of fixed algebraic complexity on bounded-degree varieties are constructible in a finite type family, using Chow parameters or equations and elimination. A dense good locus contains an open set whose complement is contained in a hypersurface of bounded degree, uniformly in the parameters. One can see uniformity by writing the good condition as a fixed finite union of locally closed conditions before specialization. A dense piece after specialization has no nontrivial equalities, and multiplying its inequations suffices. A nonzero polynomial cannot vanish on a product grid longer in each coordinate than its degree.

Apply [Castryck, Cluckers, Dittmann and Nguyen, Proposition 4.2.1](https://arxiv.org/pdf/1904.13109#page=17) to the primitive irreducible affine equation of the projected hypersurface at height $O_{N,d}(H)$. In their estimate the leading coefficient norm $u\ge1$ occurs in a term bounded for fixed $d,s$ by a constant times $(\log u+1+\log H)/u^{1/(s d^{1+1/s})}$. Homogenize and pull back. For a curve this gives $O_{N,d,\eta}(H^{1/d+\eta})$ points by Bezout. A bounded-degree variety can itself be defined set-theoretically by equations of bounded degree. For each outside point take a linear projection to a hypersurface separating that point, then take a basis of the equations so obtained, degree by degree.

**Hilbert function.** We use the isolated component estimate of [Chardin and Philippon, Section 4](https://webusers.imj-prg.fr/~marc.chardin/publications/textes/11.RI.pdf#page=6). If $V$ is isolated among equations of degrees at most $M$ then its degree-$L$ coordinate space has dimension

$$
                   h_V(L)\gg_N d L^s\qquad (L\ge2NM+2).
$$

Here is an interpolation argument for this version. Extend scalars to the algebraic closure and take a general section of codimension $s$. The $d$ distinct points avoid all other components and remain isolated in the system. In a common affine chart of dimension $r=N-s$, take $r$ generic linear combinations $F$ of the equations. These points remain isolated by successively cutting the finitely many positive-dimensional components through them. Write

$$
 F(X)-F(Y)=\Delta(X,Y)(X-Y),\qquad B=\det\Delta,
 \qquad \deg B\le r(M-1)
$$

by changing one coordinate at a time. At a selected point $p$, let $R$ be the local polynomial ring in $Y$ and $A=R/(F)$. Then $B(p,Y)$ is nonzero in $A$. Indeed the map $A\to k(p)$ induces an injection $\operatorname{Ext}^r_R(k(p),R)\to\operatorname{Ext}^r_R(A,R)$ since the kernel of the original map has finite length and vanishing $\operatorname{Ext}^{r-1}$ in this regular local ring. The Koszul resolutions for $F$ and $Y-p$ give the determinant as the image of a generator. For any other selected point $p'$, one coordinate of $p'-Y$ is a unit, so the adjugate identity gives $B(p',Y)=0$ in $A$. A linear functional on $A$ separates $p$ using the coefficients of $B(X,Y)$. This interpolates in degree $NM$. At each general hyperplane the first difference of the Hilbert function dominates that of the section in the sense that it is at least the Hilbert function of its saturated coordinate ring. Summing $s$ times gives the claim.

## A local determinant estimate

For $V/\mathbb Q$ integral of dimension $s\ge1$, take the flat projective closure over $\mathbb Z$. At a reduction $P$ modulo $p$ of a point being counted, let $\mu$ be the Hilbert-Samuel multiplicity of the special fiber. For an evaluation determinant of $R$ integral polynomials at $R$ points reducing to $P$, we claim

$$
                v_p(\det)\ge c_sR(R/\mu)^{1/s}-C_sR .
$$

The role of the next argument is to give constants independent of degrees and heights in any codimension. It uses the integral closures of powers of the maximal ideal.

Let $(A,\mathfrak m)$ be the local ring of the total space at $P$. This is an excellent local domain of dimension $s+1$. Comparing lengths under multiplication by $p$ gives

$$
 \ell(A/(\mathfrak m^k,p))\ge\ell(A/\mathfrak m^k)-\ell(A/\mathfrak m^{k-1}),
 \qquad e(A)\le\mu.
$$

On the normalized blowup $W$ of $\mathfrak m$ write

$$
 \mathfrak m\mathcal O_W=L=\mathcal O_W(-E),\quad
 E=\sum b_i E_i,\quad \delta_i=\deg_{L|E_i}E_i,\qquad
 \sum b_i\delta_i=e(A).
$$

Indeed normalization is finite. The exceptional divisor of the ordinary blowup is the Proj of the associated graded ring, polarized by the tautological sheaf. Pulling back this Cartier divisor and using the projection formula gives the last identity. Its prime components upstairs have dimension $s$ and the sections from $\mathfrak m$ induce a finite map on each.

For real $t\ge0$ set $I_t=\{f\in A:v_{E_i}(f)\ge tb_i\ \forall i\}$, with strict inequalities for $I_{t+}$. The quotient is killed by $\mathfrak m$ and injects into the direct sum of the leading coefficient spaces for those $i$ with $tb_i$ integral. Use a uniformizer at the generic point of $E_i$ to take the coefficient at order $tb_i$, allowing zero. Write $U\subset k(E_i)$ for this finite-dimensional image over $\mathbb F_p$. We show

$$
                       \dim U\ll_s\delta_i(1+t)^s.
$$

Suppose $U\ne0$. A product of $b_i$ representatives belongs to $H^0(W,L^{tb_i})$. Its order at every $E_j$ is at least $b_i t b_j$, and normality allows the divisorial test. Restriction at the generic point of $E_i$ gives the product of the leading coefficients up to a common nonzero factor. Trivialize the generating space $B$ of $L|_{E_i}$ from the blowup coordinates there as well. Let $U'=UB$ denote the span of products. Since this includes a nonzero multiple of $B$, the rational map defined by $U'$ has image of dimension $s$. Moreover

$$
               \dim (U')^{k b_i}\le h^0(E_i,L^{k(t+1)b_i})
               \qquad(k\ge1).
$$

The left side is the Hilbert function of the image closure at $kb_i$. Thus its degree is at most $\delta_i(1+t)^s$. On each geometric component the vector dimension of the span is at most its degree plus $s$, by the minimum degree bound for a nondegenerate integral variety. Over a finite field geometric components are reduced after base extension of an integral variety, and their number is at most the degree. Sum their span dimensions and use $\dim U\le\dim U'$.

In $0\le t<k$ there are $kb_i$ possible contributions for each $i$ if $k$ is a positive integer. Summation gives

$$
                   \ell(A/I_k)\ll_s e(A)k^{s+1}\le C'_s\mu k^{s+1}.
$$

By the Rees valuation criterion $I_k$ is the integral closure of $\mathfrak m^k$. Each evaluation $A\to\mathbb Z_p$ sends it into $(p^k)$ by integral dependence. The image under simultaneous evaluation modulo $p^k$ therefore has at most $p^{C'_s\mu k^{s+1}}$ elements. The columns span a subgroup in this image since integer coefficients realize all scalar classes. Smith normal form gives $v_p(\det)\ge kR-C'_s\mu k^{s+1}$. Take $k=\lfloor(R/(2C'_s\mu))^{1/s}\rfloor$, using the trivial bound when this is zero.

## Cutting large components

Let $V$ be an isolated integral component of dimension $s\ge1$ among equations of degrees at most $M\le H^C$, for fixed $C$. If $d=\deg V>d_0(N,C,\eta)$, we cover its points by $O_{N,C,\eta}(H^\eta)$ rational forms of degree at most $2NM+2$, each cutting $V$ properly. Compare the hypersurface method of [Binyamini, Cluckers and Kato](https://arxiv.org/pdf/2401.03982#page=5) and the covers in [Dehennin, Propositions 2.2 and 2.5](https://arxiv.org/pdf/2602.23942#page=6). Here we need the maximum degree of the defining equations in the cut bound, as opposed to the potentially much larger component degree.

Fix $\gamma=\eta/(2N+4)$ and take primes $H^\gamma<p<2H^\gamma$. Work first for sufficiently large $H$. Assign a point to one such prime and its residue class if the multiplicity for $V$ there satisfies $\mu\le d/A_0$, for a large constant $A_0$. Even counting ambient residue classes gives $O_N(H^\eta)$ choices. Put $L=2NM+2$. $V$ has Hilbert function at least $c_Nd L^s$ there. Set $R=\lfloor c_NdL^s/2\rfloor$ and increase $d_0$ as needed. In each class, every order-$R$ minor of the evaluation matrix of degree-$L$ monomials has absolute value at most $R!H^{LR}$ and valuation at least

$$
                     R(c'_N A_0^{1/s} L-C_N).
$$

Since $\log R=O_{N,C}(\log H)$ by Bezout, a sufficiently large $A_0$ forces vanishing. The rank is below $h_V(L)$, giving the required form.

All other points have multiplicity greater than $d/A_0$ for every prime in the interval. Use a matrix $U$ of independent indeterminates to project to $\mathbb P^{s+1}$. For each $p$, over $\mathbb F_p(U)$ take the fundamental cycle of the special fiber. Flatness, the dimension formula and the principal ideal theorem give total degree $d$ and pure dimension $s$ on the support. The associativity formula computes local multiplicities on this cycle even in the presence of embedded primes. The generic projection is finite there, and its pushforward is a degree-$d$ hypersurface cycle. The image point has multiplicity at least the original one. Indeed intersect with $s$ general hyperplanes through the image point. By the projection formula the local contributions upstairs sum to the image multiplicity. The corresponding parameter ideals are contained in the local maximal ideals, giving the lower bound by monotonicity of multiplicity.

Apply [Binyamini, Cluckers and Kato, Propositions 1 and 2](https://arxiv.org/pdf/2401.03982#page=5), including the plane case, to the projected equation. All projected high multiplicity points are on a nonzero form of bounded degree $L_0=O_{N,A_0}(1)$, padding by a monomial if necessary. In characteristic zero evaluate every degree-$L_0$ monomial on the symbolic projections of the remaining points. Each full column minor is a polynomial in $\mathbb Z[U]$ with coefficients of size $H^{O_{N,A_0}(1)}$. Every prime in the interval divides every coefficient by the preceding rank bound. The product of these primes exceeds any fixed power of $H$ for large $H$, so the rank drops over $\mathbb Q(U)$ as well.

Take $d_0>L_0$. The generic projection of $V$ in characteristic zero is an integral hypersurface of its original degree. The distinct-point argument for projection applies also without a fixed first coordinate, and a purely transcendental extension preserves integrality. No degree-$L_0$ form other than zero can contain this hypersurface. Pull back a nonzero element of the kernel, then specialize at a rational matrix avoiding the finitely many bad conditions. If necessary increase the threshold for bounded $H$ using $M\le H^C$ and Bezout.

**Recursion.** Start from a bounded-degree integral $X$ of dimension $r$ and degree $d$. Let $K\asymp H^{d^{-1/r}+\eta}$ bound the degrees of its defining equations and the first proper cut. We cover the selected points on that cut by bounded-degree subvarieties of $X$ of dimensions $w<r$ with total degree $O(K^{r-w}H^{O_N(\eta)})$ in dimension $w$. We use the argument of [PC-ESP-01-A167](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A167/paper.md).

An intermediate integral component $V$ of dimension $s\ge1$ need not be isolated in the accumulated equations. Let $B(M)$ be the common zeros of all forms of degrees at most $M$ vanishing on $V$. For $M\ge K$ this lies in the first intersection. As $M$ runs through $(4N+4)^iK$ for $0\le i\le N+1$, the maximum dimension of a component containing $V$ decreases weakly between $r-1$ and $s$. It repeats at adjacent $M,M^\prime=(4N+4)M$. Choose such a component $W$ of maximum dimension $w$ at $M^\prime$. It is also maximal at $M$ by equality of dimensions. Its geometric components remain isolated. Since $V\subseteq W\subseteq B(M^\prime)$, their vanishing spaces agree through degree $M^\prime$. The isolated lower bound and Chardin's upper bound ([Galateau and Martinez, Theorem 2.6](https://arxiv.org/pdf/1710.04577#page=6)) give

$$
(\deg W)K^w\ll_N h_W(M^\prime)=h_V(M^\prime)\le(\deg V)\binom{M^\prime+s}{s}\ll_N(\deg V)K^s.
$$

If $\deg W>d_0$, the covering forms for $W$ have degree at most $2NM+2\le M^\prime$ and thus cut $V$ properly. Intersect them with $V$. Otherwise assign its points to $W$ even if $w>s$. Zero-dimensional components exit directly. By Bezout each drop costs $O(KH^\eta)$ in total degree, so we process degree $O(K^{r-s}H^{O_N(\eta)})$ at dimension $s$. The comparison supplies the factor $K^{s-w}$ on exit. Restart at each exit in strictly smaller dimension than $r$. At bounded depth a fixed $C$ suffices and total exponent losses can be arbitrarily small.

## Low-degree exceptional sets on the fourfold

Suppose $Y$ is the resulting smooth fourfold in $\mathbb P^8$ of multidegree $E$. Put $D=\prod_{e\in E}e$. By adjunction $K_Y=\mathcal O_Y(\kappa)$ for $\kappa=\sum_{e\in E}e-9\ge1$. Every integral threefold on $Y$ has degree at least $D$, by the Lefschetz theorem on the Picard group. These assertions are geometric.

Consider a covering family of integral curves on $Y$ with general normalized member $f:C\to Y$. Then

$$
                    2g(C)-2\ge\deg f^*K_Y=\kappa\deg f_*C.
$$

Indeed normalize the generic member, allowing a finite extension of the parameter field, and spread out over a smooth open subset to obtain a smooth proper family. By generic smoothness of its dominant evaluation map, three tangent vectors of the parameter space together with the tangent to the fiber give independent directions at a general point. Lift the three vectors locally along the fiber and wedge with its tangent. Changes of lift are vertical, giving a global nonzero map $T_C\to f^*\det T_Y$. Taking degrees proves the inequality.

For curves of degree $d$ the geometric genus is at most $(d-1)(d-2)/2$ by a general plane projection. In degree four a curve spanning at least a three-space has genus at most one by the Castelnuovo bound. Thus all integral curves of degrees at most three, all nonplanar quartics and, if $\kappa>1$, all plane quartics lie in a proper closed set $Z$ of bounded degree and dimension at most three. To see uniformity, for each degree use the finite type Chow family of integral curves in the ambient projective space, restricted to $Y$ and to the stated span conditions. Membership and the incidence of a point are constructible in these bounded families. No irreducible family can dominate by the inequality. The closures of the images have bounded degree by elimination with $Y$ as a parameter. Their union is defined over $\mathbb Q$ by invariance, and remains proper by finiteness of the stratification.

In fact **every integral surface of degree at most four lies in $Z$**. Take general hyperplane sections, which are integral and cover a dense subset. Their span is a hyperplane of the surface span, as follows by restricting linear forms using $H^0(\mathcal O_S)=\mathbb C$ for the integral projective surface $S$. The only remaining possibility is a quartic surface in a three-space for $\kappa=1$. Then $E=\{1,2,3,4\}$ and we have arranged that the partial intersection $T$ of the first three equations in $\mathbb P^8$ is a smooth fivefold. Its equations have degrees less than four, so they vanish on the entire three-space. But integral weak Lefschetz gives $H^4(T,\mathbb Z)=\mathbb Z h^2$ for the hyperplane class $h$. Every threefold in $T$ has degree a multiple of $\int_T h^5=6$, excluding the three-space. This last exclusion is what permits a surface threshold of five while retaining a curve threshold of four.

## Exponent calculation on the fourfold

Write $a=D^{-1/4}$ and $b=D^{-1/3}$. On a bounded-degree surface of degree $d$ where the points lie on no integral curve of degree less than $e$, recursion gives the exponent

$$
                     \max(2/\sqrt d,1/\sqrt d+1/e).
$$

The first term counts the zero-dimensional exits and the second counts restarts at bounded-degree curves. A bounded-degree component that splits geometrically can always be reduced in dimension at bounded cost. Rational points lie in the intersections of distinct conjugates, to which we apply the lower-dimensional bounds.

Outside $Z$ we can use $e=4$ and surface degree at least five. Thus the surface exponent is at most $u=2/\sqrt5$. For a threefold of bounded degree in $Y$ the exponent is at most

$$
             T=\max(3b,2b+1/4,b+u)=b+u,
$$

since $b\le24^{-1/3}$. Starting from $Y$ gives

$$
             R=\max(4a,3a+1/4,2a+u,a+T).
$$

Here $E=\{1,2,3,4\}$ and $D=24$. We have $R=4a$ since $a>1/4$, $2a>u$ and $a>b$. Inside $Z$ all assigned points still avoid lines. Planes and geometrically integral quadrics are covered by lines over $\mathbb C$, including a quadric cone at its vertex. For the quadric assertion one may first use the minimum degree bound to reduce to a three-space. All contributing integral surfaces therefore have degree at least three and exponent at most $2/\sqrt3$. At dimension three the exponent is at most

$$
                   \max(3b,2b+1/2,b+2/\sqrt3)=b+2/\sqrt3<4a.
$$

Curves in $Z$ cost at most exponent $1/2$. For the numerical inequalities one may use $0.451801<a<0.451802$, $b<0.346681$, $2/\sqrt5<0.894428$ and $2/\sqrt3<1.154701$. The $O(H^4)$ slices now give the theorem.

## Reproduction and scope

From the code directory run

```
python -B slice-counts.py
```

The program enumerates nondecreasing sextuples, weights each by $6!$ divided by the product of multiplicity factorials and groups by moment vector. The square of the weight sum counts each ordered fiber. The sum of squared weights counts its diagonal. The program also totals the cross terms separately by the number of canceled pairs and the number of surviving distinct values.

At $H=20$ for powers one through four the diagonal count is $31\,397\,827\,200$, with $41\,608\,800$ further solutions. Of the latter $31\,104\,000$ have a canceled pair and $6\,220\,800$ use twelve distinct values. For example,

$$
             (1,6,7,8,14,15),\qquad(2,3,9,10,11,16)
$$

have identical first four moments. For powers $(1,2,3,5)$ and $(2,3,4,5)$ at $H=13$ the diagonal count is $1\,913\,068\,729$ in each case and there are no other solutions. The rational tests check the comparisons of exponents using bounds on the radicals at $D=24$. These computations check the counting conventions and numerical inequalities. The assertions for unbounded height depend on the geometric and determinant arguments.
