# Two successive linear sections for equal sums of arbitrary powers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A166

Let $E$ consist of $r$ distinct positive integers, $D=\prod_{e\in E} e$, and let $k=r+t$. Write $U_{k,E}(H)$ for the number of ordered integer solutions of

$$
        \sum_{i=1}^k x_i^e=\sum_{i=1}^k y_i^e\quad(e\in E),\qquad
                         1\le x_i,y_i\le H
$$

with different multisets on the two sides. Equal multisets contribute $k!\lfloor H\rfloor^k+O_k(H^{k-1})$ since lists with repetitions cost one free coordinate. All parameters are fixed before $H$ tends to infinity.

**Theorem.** Suppose $t\ge1$ and $r\ge t+2$. Define

$$
           B_1=D^{-1/2},\qquad B_t=tD^{-1/(2t-1)}\quad(t\ge2).
$$

For every $\varepsilon>0$ one has

$$
           U_{k,E}(H)\ll_{E,t,\varepsilon} H^{k-1/2+B_t+\varepsilon}.
$$

In particular $B_t<1/2$ gives a diagonal asymptotic. For fixed $\eta>0$ and large $r$ this holds throughout

$$
                     1\le t\le \frac r2\left(1-\frac{1+\eta}{\log r}\right).
$$

The argument uses two separate linear sections. The first produces a smooth projective variety. The second is chosen only after reaching a smaller component, to remove lines at a specified point. A different approach by longer expansions in [companion note PC-ESP-01-A165](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A165/paper.md) can give larger savings when $t$ is small. The sharper ranges of [companion note PC-ESP-01-A167](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A167/paper.md) and [companion note PC-ESP-01-A168](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A168/paper.md) use additional degree estimates. The general point estimates below are included in each article that needs them.

[Wooley](https://arxiv.org/pdf/2107.12238#page=1) discusses the distinction between sharp moment bounds and paucity of off-diagonal solutions. [Davidson and Wooley, Theorem 1.2](https://hexagonmath.org/pdf/2612.01303v1#page=2) derive moment bounds for general systems under weak Bombieri-Lang. An estimate with an unrestricted factor $H^\epsilon$ on the diagonal scale does not by itself yield the asymptotic here. [Salberger and Wooley, Corollary 1.4](https://www.math.purdue.edu/~twooley/publ/hyperqdb.pdf#page=3) already give power savings for a single sufficiently high power. In particular, for $e>(2k)^{4k}$ their single-equation estimate gives $O_e(H^{k-1/2})$ for the exceptional count and the other equations can be discarded.

## A uniqueness fact on the positive axis

Two positive lists of length $a$ with equal sums of any $a$ distinct positive integer powers coincide as multisets. [Melanova, Sturmfels and Winter, Proposition 24](https://arxiv.org/pdf/2106.13981#page=12) prove this also for nonnegative entries. For a direct argument, let $D(t)$ be the difference of the numbers of entries at most $t$. Its total variation is at most $2a$ and it starts and ends at zero. Ignoring intervals where it vanishes, the number $q$ of sign changes is at most $a-1$ if $D$ is nonzero. Each change uses at least two units of variation, and the endpoints cost at least two more.

Choose one positive separator at each sign change, allowing a jump point itself. From any $q+1$ of the given exponents $e$ form a nonzero linear combination of $t^{e-1}$ vanishing at these separators by solving $q$ homogeneous equations. Descartes' rule gives at most $q$ positive roots with multiplicity. Hence all these roots are simple and there are no others. Adjust the sign to obtain a polynomial $P$ with $D P\ge0$ almost everywhere and strict inequality on an interval. Yet $\int_0^\infty D(t)P(t)\,dt=0$ by the moment equalities, a contradiction.

## Cancellation and multiplicities

Cancel all common entries with multiplicities at cost $O_k(H^c)$ for $c$ canceled pairs. By the uniqueness fact, exceptional solutions have $c<t$. Write $u=t-c$. The remaining lists have length $r+u$. Merge equal values on each side, keeping signed multiplicities $a_i\ne0$. A fixed pattern gives $n\le 2(r+u)$ distinct positive nodes and equations

$$
           \sum_{i=1}^n a_i z_i^e=0\qquad(e\in E).
$$

The number of patterns is bounded. Every square generalized Vandermonde matrix at distinct positive nodes with distinct nonnegative integer exponents is invertible by Descartes' rule. Its determinant remains nonzero over $\mathbb C$. Thus for $n\le r$ the equations themselves preclude a nonzero weight vector. For $n>r$ every $r$ columns of the Jacobian are independent. Fixing all but $r$ variables leaves only isolated solutions of the kind under consideration, bounded in number by Bezout. When $n-r\le r+u-1$ this suffices for $O_{E,k}(H^{k-1})$ including cancellation.

Write $\sigma=0$ for $u=1$ and $\sigma=1$ otherwise. Take $\ell=r+\sigma$, $j=u-\sigma$, so that $\ell+j=r+u$. The dimension $m=n-r-\ell$ satisfies $j\le m\le 2u-\sigma$ and $m\le 2j+1$. In particular dimensions greater than $j$ are in the upper half.

## Smooth sections through assigned points

Assume $n-r\ge r+u$. We use $\ell\ge r$ linear equations through a selected point, leaving dimension $m=n-r-\ell\ge1$. Work over $\mathbb C$ and homogenize in $\mathbb P^n$ with one extra coordinate. The defect locus of the $r$ gradients has dimension at most $r-1$. Indeed some nonzero combination of the monomials $T^{e-1}$ must vanish at every node. Its projective parameter has dimension $r-1$ and each polynomial has finitely many roots. Adjoining a free homogenizing coordinate and projectivizing preserves the bound. By the height theorem every component has dimension at least $n-r$, and any larger component would lie in the defect locus.

General hyperplanes through the chosen smooth point avoid this locus in their common intersection by dimension. They are independent on the tangent space at the point. Away from it the linear system is base point free, so successive applications of Bertini give smoothness on the remaining smooth locus. Thus the resulting $Y$ is a smooth projective complete intersection of dimension $m$ and degree $D$. It is geometrically integral by connectedness of positive-dimensional projective complete intersections.

## Quadrics on the tangent space

Choose $R$ exponents in $E$ of degree at least two, with $1\le R\le r$. Before slicing let

$$
 U=\ker(a_i z_i^{e-1})_{e\in E,\,1\le i\le n},\qquad
 Q_g(v)=\sum_i a_i g(z_i)v_i^2 ,
$$

where $g$ is in the span of the chosen $R$ monomials $T^{e-2}$. A direction of a line through $z$ on the original system belongs to $U$ and annihilates all $Q_g$, by comparing the first two coefficients along that line.

If $[g]\in\mathbb P^{R-1}$ has $h$ zeros among the nodes then $h\le R-1$. If $v$ is in the radical of the restricted bilinear form on $U$, then

$$
                 g(z_i)v_i=f(z_i),\qquad
                 f\in\operatorname{span}\{T^{e-1}:e\in E\}.
$$

The zeros impose $h$ independent conditions on $f$. Given $f$, all other coordinates of $v$ are fixed and the $h$ remaining ones are uniquely determined if possible by $v\in U$. Hence the radical has dimension at most $r-h$.

The closed parameter locus of radical dimension at least $j$ has dimension at most $r-j$ for $1\le j\le r$. This is automatic if $R-1\le r-j$. Otherwise it misses the linear space of parameters vanishing at $r-j+1$ specified nodes. The latter has dimension $R-1-(r-j+1)$ by independence, so the projective dimension theorem gives the bound. Over the stratum of exact radical dimension $j$ the projective incidence has dimension at most $r-j+j-1=r-1$. It follows that the locus of dependent gradients of these quadrics in $\mathbb P(U)$ has dimension at most $r-1$.

The $\ell$ general linear conditions on directions therefore avoid the defect locus. On the smooth part of the common zero set they cut transversely by Bertini. In $\mathbb P(T_zY)$ the $R$ quadrics now have empty common zero set or independent differentials there, with dimension $m-1-R$ in the nonempty case. In particular for $m\le R$ no line on $Y$ passes through the assigned point.

Take $R=r-1$. We have $m-j\le u$ and $u\le r-2$, so $m-1-R\le j-2$. Thus a further $j-1$ general linear conditions on directions avoid every possible line through the point.

## Uniform choice of integer forms

Write the extra equations in the affine chart as $Az'=Az$. Each condition just used is open in $A$ and the initial point on the full rank locus. For instance a defective projective intersection, a defective intersection of tangent quadrics or a line in a given direction is tested by projective incidence and projection. A proper closed exceptional set in the matrix variables is obtained at each point. One can use a fixed bounded integer grid of matrices. Indeed elimination gives a fixed finite union of locally closed descriptions before specialization. Each nonempty bad piece after specialization has a nonzero equality, since otherwise it would be dense. The product of one such equation per piece has bounded degree. A grid longer in each coordinate than that degree cannot be contained in its zero set.

Assign each point to a good matrix. The integer vectors $Az$ take $O_{E,k}(H^\ell)$ values. Only points assigned to a slice need satisfy the stated direction conditions. Other points of that slice need not satisfy them.

## Degrees in the upper half

Use [Salberger and Wooley, Theorem 2.3 and Lemma 2.2](https://www.math.purdue.edu/~twooley/publ/hyperqdb.pdf#page=9). On a smooth projective complete intersection $Y$ of dimension $m$ and degree $D$, any integral subvariety of dimension $a>m/2$ has degree divisible by $D$. Indeed integral weak Lefschetz identifies $H^{2(m-a)}(Y,\mathbb Z)$ with the corresponding group of the ambient projective space. Under Poincare duality the fundamental class is an integral multiple of the $(m-a)$-th power of the hyperplane class. Pairing with its $a$-th power gives the assertion. This applies to projective closures of affine components, without a smoothness assumption on the components.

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

## The second section

Suppose a bounded-degree component $W$ of dimension $j$ on $Y$ has been reached, possibly after auxiliary cuts. Its singular points cost $O(H^{j-1})$. To see uniformity, project by general linear coordinates to $j$ independent coordinates and one complementary coordinate at a time. Each image hypersurface has degree at most $\deg W$ and its derivative in the extra coordinate is generically nonzero. The product of the derivatives contains the singular locus in its zero set on $W$ and is nonzero generically. Use Bezout and the elementary grid estimate $O(d H^a)$ in dimension $a$ and degree $d$, obtained recursively by fixing a nonconstant coordinate on each component. One can treat geometric components separately throughout this step.

At a smooth assigned point take an integer matrix $M$ of $j-1$ additional rows. Impose rank $j-1$ on $T_zW$ as well as avoidance of the directions already described at $z$ on $Y$. Each is a dense open condition in $M$. The grid argument applies even when $W$ depends on previous cuts, since the tangent plane enters only as a matrix of fixed size. For $j=1$ the matrix is empty and no direction remains.

For each of the $O(H^{j-1})$ levels of a fixed $M$, the selected points lie on curve components that are smooth there. These curves have bounded total degree by Bezout, even if components of higher dimension occur elsewhere on the section. None can be a line. Integral points on each cost $O(H^{1/2+\varepsilon})$ by the bounded-degree estimate. A complex curve not defined over $\mathbb Q$ has its rational points on the intersection with a distinct conjugate, also of bounded degree. The terminal cost is therefore $H^{j-1/2+\varepsilon}$.

## Combining the two sections

Put $\alpha=D^{-1/m}$. Every bounded-degree restart in dimensions above $j$ has degree at least $D$. Each dimension drop up to the first arrival at dimension $j$ therefore costs at most $\alpha$, with arbitrarily small losses, by the global cut and the recursion through large components.

If a stage exits below $j$ in dimension $j-l$, $l\ge1$, charge the $l$ extra drops at $\alpha$ and use the elementary grid estimate, paying at most

$$
                     l\alpha+j-l .
$$

For $\alpha\le1/2$ this is at most $j-1/2$. If $\alpha>1/2$, the assumptions $r\ge t+2$ and $m\le2t$ would require $r!\le D<2^{2t}$. But $(t+2)!\ge4^t$ holds for $t\ge1$ by induction. Thus $\alpha\le1/2$ always. This also covers paths on which a restart drops extra dimensions at bounded cost. On bounded-degree components at dimension $j$ use the second section proved above. Hence the total exponent including the levels of the first section and cancellation is at most

$$
          c+\ell+(m-j)\alpha+j-1/2+\varepsilon
             \le k-1/2+B_t+\varepsilon .
$$

Indeed $m-j\le u$, and $uD^{-1/(2u-1)}$ increases with $u\ge2$. At $u=1$ the corresponding term is at most $D^{-1/2}$. The same inequality includes the patterns counted directly.

Finally, write $L=\log r$. For $t\ge2$ in the stated asymptotic range,

$$
       \log B_t\le L-\log 2-\frac{L-1}{1-(1+\eta)/L}
             \le -\log 2-\eta+o(1),
$$

using $\log(r!)\ge r(\log r-1)$. This proves the range assertion. The bound describes a family of fixed systems and does not control their implied constants uniformly.
