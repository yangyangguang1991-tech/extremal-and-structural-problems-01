# A diagonal asymptotic for six terms and four arbitrary positive powers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A011

Let $E$ consist of four distinct positive integers. Write $J_{6,E}(H)$ for the number of ordered solutions of

$$
            \sum_{i=1}^6 x_i^e=\sum_{i=1}^6 y_i^e\quad(e\in E),
            \qquad 1\le x_i,y_i\le H,\quad x_i,y_i\in\mathbb Z.
$$

**Theorem.** With $D=\prod_{e\in E}e\ge24$, for every $\epsilon>0$,

$$
 J_{6,E}(H)=6!\lfloor H\rfloor^6+
            O_{E,\epsilon}(H^{11/2+D^{-1/3}+\epsilon}).
$$

In particular the error exponent before the arbitrarily small loss is at most $5.846681$. The positivity of the box is used twice. No translation invariance is required. The [companion note PC-ESP-01-A012](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A012/paper.md) treats consecutive powers separately, with a stronger line exclusion and a smaller error. Both articles give the point-counting and low-degree arguments in full.

[Wooley](https://arxiv.org/pdf/2107.12238#page=1) discusses the distinction between sharp moment bounds and paucity of off-diagonal solutions. [Davidson and Wooley, Theorem 1.2](https://hexagonmath.org/pdf/2612.01303v1#page=2) derive moment bounds for general systems under weak Bombieri-Lang. An estimate with an unrestricted factor $H^\epsilon$ on the diagonal scale does not by itself yield the asymptotic here. [Salberger and Wooley, Corollary 1.4](https://www.math.purdue.edu/~twooley/publ/hyperqdb.pdf#page=3) already give power savings for a single sufficiently high power. For example, with six terms the bound $O_e(H^{11/2})$ applies for $e>12^{24}$, and one can discard the other equations in that case.

## Removing coincidences

Equal multisets contribute $6!\lfloor H\rfloor^6+O(H^5)$ since repetitions cost one free value. Cancel $c$ common pairs including multiplicities at cost $O(H^c)$. There are no nontrivial remainders with $s=6-c\le4$. Indeed take the difference of the two counting functions of entries at most $t$. If nonzero, its nonzero intervals have at most $s-1$ changes of sign. The initial and final steps cost one unit each and each change costs at least two of the available $2s$ units of variation.

Choose one positive separating point for each change, possibly at a jump. For $j$ changes take $j+1$ functions among $t^{e-1}$ and a nontrivial linear combination vanishing at these $j$ points. Descartes' rule of signs makes the roots simple and excludes any other positive root. Choose its sign to agree with the counting difference. Their product has positive integral, whereas integration of each monomial against the counting difference gives zero by the moment identities.

Thus $c\le1$ off the diagonal. Combine repetitions on each side to obtain distinct positive $z_i$ with fixed signed nonzero integral weights $\varepsilon_i$. We have $n\le12-2c$ and $\sum_i\varepsilon_i z_i^e=0$. At positive distinct arguments every square generalized Vandermonde matrix for distinct exponents is invertible by the same root bound, hence also over $\mathbb C$. There is no solution for $n\le4$. Otherwise the equations have full Jacobian rank at every selected point. The components through these points have dimension $n-4$ and bounded degree. A finite linear projection to that dimension chosen on a bounded grid gives $O_E(H^{n-4})$ points by counting the image and using Bezout for the fibers. This suffices for $n\le9$ if $c=0$ or $n\le8$ if $c=1$.

## Directions of lines and the choice of slices

In the remaining cases $9\le n\le12$. Fix a selected point $z$. Any direction of a complex line $z+tv$ on the system satisfies

$$
 v\in U=\ker(\varepsilon_i z_i^{e-1})_{e\in E,1\le i\le n},
 \qquad Q_g(v)=\sum_i\varepsilon_i g(z_i)v_i^2=0,
$$

where $g$ ranges over the span of any three of the monomials $t^{e-2}$ with $e\ge2$. Here $\dim U=n-4$. A nonzero $g$ vanishes at $r\le2$ of the coordinates. If $v$ lies in the radical of $Q_g|_U$, orthogonality gives

$$
              g(z_i)v_i=h(z_i),\qquad
              h\in\operatorname{span}\{t^{e-1}:e\in E\}.
$$

The $r$ zeros leave dimension $4-r$ for $h$. Given $h$, the other coordinates of $v$ are determined, and the remaining $r$ are determined by the independent columns in the definition of $U$. The radical therefore has dimension at most $4-r$.

In the parameter plane of $[g]$ the closed locus with radical dimension at least $j$ has dimension at most $4-j$ for $1\le j\le4$. For $j\le2$ there is nothing to prove. For $j=3$ the locus misses a form vanishing at two prescribed coordinates. For $j=4$ it misses the entire line of forms vanishing at one prescribed coordinate. Projective dimension then gives the assertion. Over the stratum of exact dimension $j$ the incidence of projective radical vectors has dimension at most $4-j+j-1=3$. This bounds the locus of dependent gradients. Elsewhere the common zero set of the three quadrics in $\mathbb P(U)$ has local dimension $n-8$. Thus all possible line directions have dimension at most $\max(3,n-8)$.

In $\mathbb P^n$ with one homogenizing coordinate the original equations have rank defect only if a single nonzero $h$ as above vanishes at all $n$ coordinates. This set has dimension at most three because $[h]$ has three parameters and each $h$ has finitely many roots. Adding the homogenizing coordinate and projectivizing preserves the bound. The height theorem and the Jacobian criterion now give a complete intersection, since $n-4>3$. The rank defect for any three equations has dimension at most two by the same argument.

Take four general hyperplanes through $z$. They avoid the singular locus, cut the tangent space independently and give a smooth complete intersection $Y$ by Bertini away from $z$. At the same time impose smoothness for the system of the first three powers in increasing order. In direction space the four hyperplanes leave finitely many lines through $z$ when $n=12$ and none for $n\le11$. In particular there is never a plane through $z$ on $Y$.

Write the slice as $A z'=A z$ in the affine chart. All good conditions hold on a nonempty open set of matrices, of bounded complexity by elimination. The grid argument below permits $A$ from a fixed integer list. The right hand sides take $O_E(H^4)$ values. Assign each point to one good slice, of dimension $n-8$ and degree $D$. Only points selected for a given slice need be counted there.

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

In fact $R\le3/2+b$. Write $x=(24/D)^{1/12}\le1$, so $a=a_0x^3$ and $b=b_0x^4$ with $a_0=24^{-1/4}$ and $b_0=24^{-1/3}$. As $b\le a$, the last term is at most $2a+u$. Each of $4a-b$, $3a+1/4-b$ and $2a+u-b$ is increasing in $x$ by $6a_0>4b_0$. At $x=1$ each is less than $3/2$, using

$$
  0.451801<a_0<0.451802,\quad 0.346680<b_0<0.346681,
  \qquad u<0.894428 .
$$

On $Z$ we only need the absence of a plane through the selected points. For a bounded-degree geometrically integral surface of degree $d\ge2$, take a bounded integer linear function on the affine chart whose general fiber has integral projective closure of degree $d$. Indeed Bertini gives a dense open set of good hyperplanes, and we can choose a direction whose pencil with the hyperplane at infinity meets this set. The grid argument and bounded-degree elimination give a bounded direction and only boundedly many exceptional levels. On $O(H)$ regular levels use the curve estimate. On each exceptional level bounded degree gives $O(H)$ by projection. Hence the surface exponent is at most $1+1/d\le3/2$. Lines are allowed. A plane contains no selected point. Every threefold in $Z$ has degree at least $D$ and thus exponent at most

$$
                 \max(3b,2b+1,b+3/2)=b+3/2.
$$

This completes the bound on each fourfold. For $n=11$ the same threefold estimate applies directly to the slice. For $n=10$ each selected point avoids lines, giving the surface exponent $\max(2/\sqrt D,1/\sqrt D+1/2)$, and for $n=9$ the curve exponent is $1/D$. Restoring the factor $O(H^{4+c})$ is harmless since $c\le1$ for $n\le10$, $c=0$ otherwise and $D^{-1/2}\le b$. This proves the theorem.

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
