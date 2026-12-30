# Taylor coefficients and the degree of curves on sections of equal power sums

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A165

Let $E$ consist of $r$ distinct positive integers, $D=\prod_{e\in E} e$, and let $k=r+t$. Write $U_{k,E}(H)$ for the number of ordered integer solutions of

$$
        \sum_{i=1}^k x_i^e=\sum_{i=1}^k y_i^e\quad(e\in E),\qquad
                         1\le x_i,y_i\le H
$$

with different multisets on the two sides. Equal multisets contribute $k!\lfloor H\rfloor^k+O_k(H^{k-1})$ since lists with repetitions cost one free coordinate. All parameters are fixed before $H$ tends to infinity.

**Theorem.** Let $h,d,t$ be positive integers and $m=t+h$. Suppose

$$
                          r\ge md+h.
$$

Then for every $\varepsilon>0$,

$$
        U_{k,E}(H)\ll_{E,t,h,d,\varepsilon}
                H^{k-h+m(d+1)^{-1/m}+\varepsilon}.
$$

One may thus save an arbitrarily large fixed power for fixed $t$ and sufficiently large $r$. There is also a growing range with a large saving. If $L=\log r$ and $1\le t\le L-2\log L-2$, then for sufficiently large $r$ one can take the exponent

$$
                         k+t-L+2\log L+1 .
$$

These are bounds for the exceptional pairs themselves. A diagonal asymptotic still has to account for repeated values on the diagonal. The estimates do not give a simultaneous limit with $r$ and $H$ growing together.

The method uses the Taylor expansion of a possible curve in a section through a specified point. The rank of the differential of the quadratic terms controls the first linear dependence in that expansion. A comparison for smaller savings and more terms appears in [companion note PC-ESP-01-A166](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A166/paper.md). Both notes give the counting estimates they use. For an earlier determinant covering in fixed degree see [Marmon](https://arxiv.org/pdf/0905.4443#page=1).

[Wooley](https://arxiv.org/pdf/2107.12238#page=1) discusses the distinction between sharp moment bounds and paucity of off-diagonal solutions. [Davidson and Wooley, Theorem 1.2](https://hexagonmath.org/pdf/2612.01303v1#page=2) derive moment bounds for general systems under weak Bombieri-Lang. An estimate with an unrestricted factor $H^\epsilon$ on the diagonal scale does not by itself yield the asymptotic here. [Salberger and Wooley, Corollary 1.4](https://www.math.purdue.edu/~twooley/publ/hyperqdb.pdf#page=3) already give power savings for a single sufficiently high power. In particular, for $e>(2k)^{4k}$ their single-equation estimate gives $O_e(H^{k-1/2})$ for the exceptional count and the other equations can be discarded.

## A uniqueness fact on the positive axis

Two positive lists of length $a$ with equal sums of any $a$ distinct positive integer powers coincide as multisets. [Melanova, Sturmfels and Winter, Proposition 24](https://arxiv.org/pdf/2106.13981#page=12) prove this also for nonnegative entries. For a direct argument, let $D(t)$ be the difference of the numbers of entries at most $t$. Its total variation is at most $2a$ and it starts and ends at zero. Ignoring intervals where it vanishes, the number $q$ of sign changes is at most $a-1$ if $D$ is nonzero. Each change uses at least two units of variation, and the endpoints cost at least two more.

Choose one positive separator at each sign change, allowing a jump point itself. From any $q+1$ of the given exponents $e$ form a nonzero linear combination of $t^{e-1}$ vanishing at these separators by solving $q$ homogeneous equations. Descartes' rule gives at most $q$ positive roots with multiplicity. Hence all these roots are simple and there are no others. Adjust the sign to obtain a polynomial $P$ with $D P\ge0$ almost everywhere and strict inequality on an interval. Yet $\int_0^\infty D(t)P(t)\,dt=0$ by the moment equalities, a contradiction.

## Cancellation and multiplicities

Cancel all common entries with multiplicities at cost $O_k(H^c)$ for $c$ canceled pairs. By the uniqueness fact, exceptional solutions have $c<t$. Write $u=t-c$. The remaining lists have length $r+u$. Merge equal values on each side, keeping signed multiplicities $a_i\ne0$. A fixed pattern gives $n\le 2(r+u)$ distinct positive nodes and equations

$$
           \sum_{i=1}^n a_i z_i^e=0\qquad(e\in E).
$$

The number of patterns is bounded. Every square generalized Vandermonde matrix at distinct positive nodes with distinct nonnegative integer exponents is invertible by Descartes' rule. Its determinant remains nonzero over $\mathbb C$. Thus for $n\le r$ the equations themselves preclude a nonzero weight vector. For $n>r$ every $r$ columns of the Jacobian are independent. Fixing all but $r$ variables leaves only isolated solutions of the kind under consideration, bounded in number by Bezout.

Set $b=r+u-h$ and $q=md$. The hypotheses give $b\ge q+1$ and $q\le r-1$. For $n-r\le b$ the preceding direct count costs $O(H^{c+b})=O(H^{k-h})$. Otherwise put $a=n-r$ and $M=a-b$. Then $1\le M\le u+h\le m$. We shall use $b$ affine linear equations through each selected point. We need smoothness only at that point.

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

The closed parameter locus of radical dimension at least $j$ has dimension at most $r-j$ for $1\le j\le r$. This is automatic if $R-1\le r-j$. Otherwise it misses the linear space of parameters vanishing at $r-j+1$ specified nodes. The latter has dimension $R-1-(r-j+1)$ by independence, so the projective dimension theorem gives the bound. Over the stratum of exact radical dimension $j$ the projective incidence has dimension at most $r-j+j-1=r-1$. We now take $R=r-1$. Define the linear map

$$
   \mathcal H_v:U\longrightarrow\mathbb C^r,\qquad
   w\longmapsto\left((e-1)\sum_i a_i z_i^{e-2}v_i w_i\right)_{e\in E},
$$

where the entry at $e=1$ is zero. If $\operatorname{rank}\mathcal H_v<q$, the restricted map to the selected $R$ output coordinates has rank at most $q-1$. For a projective direction $[v]$ of this kind, the projective fiber of the radical incidence above therefore has dimension at least $R-q$. Its total dimension is at most $r-1$, so the set of such $[v]$ in $\mathbb P(U)$ has dimension at most $q$. A general matrix $A$ with $b\ge q+1$ rows has kernel missing these projective directions. We can also impose full row rank on $U$ as $a>b$.

## The first dependence in a curve expansion

Suppose a complex integral curve through $z$, smooth there and of degree at most $d$, lies on the equations and on $Az'=Az$. Choose a coordinate with nonzero derivative as local parameter after subtracting its value at $z$. Write the resulting formal expansion as

$$
                   z'=z+\sum_{\ell\ge1}v_\ell T^\ell .
$$

In the chosen coordinate $i_0$, the entry of $v_1$ is one and those of subsequent $v_\ell$ are zero. A curve spans an affine space of dimension at most its degree. Indeed a hyperplane through a maximal affinely independent selection of points one short of a spanning set cuts at least that many points, and Bezout applies. Hence the coefficient vectors lie in a space of dimension at most $d$. For some $1\le j\le d$ we have independent $v_1,\ldots,v_j$ and

$$
           v_{j+1}=\sum_{\ell=2}^j\lambda_\ell v_\ell .
$$

The missing first term is forced by normalization. We count matrices admitting these necessary truncated equations, with no assumption that a truncated series extends to a curve.

Write $B=(a_i z_i^{e-1})_{e,i}$. At order $l$ in the moment equations, after division by $e$, the equations have the form $Bv_l=R_l(v_1,\ldots,v_{l-1})$, where $R_1=0$. At $j=1$, we have $v_2=0$ and the quadratic equations on $v_1$ have differential $\mathcal H_{v_1}$ of rank at least $q$. Their solution set at these points has dimension at most $a-q$ before normalization, and at most $a-q-1$ after fixing the nonzero coordinate to one by homogeneity.

For $j\ge2$, the first $j-1$ vectors together contribute at most $(j-1)(a-1)$ parameters. At each order the possible vectors lie in a translate of $U$, with the chosen coordinate fixed. The coordinate is nonconstant on $U$ since $v_1$ belongs to it. Allow the $j-1$ coefficients $\lambda_\ell$. At order $j+1$ the equations are

$$
 Bv_{j+1}+\left((e-1)\sum_i a_i z_i^{e-2}v_{1,i}v_{j,i}\right)_{e\in E}
            +S(v_1,\ldots,v_{j-1})=0 .
$$

Indeed the only nonlinear term involving $v_j$ comes from a product with $v_1$. After the dependence is substituted, the first term is already determined by the equations up to order $j$. The second term on the translate for $v_j$ has linear part $\mathcal H_{v_1}$. Keep the coefficient $\lambda_2$ free in this count. Before imposing $v_{j,i_0}=0$ the solutions are invariant under

$$
                 v_j\mapsto v_j+t'v_1,\qquad
                 \lambda_2\mapsto\lambda_2+2t' .
$$

In fact $Bv_1=0$ and the second-order equation gives $\mathcal H_{v_1}(v_1)=-2Bv_2$. This works even for $j=2$, since $Bv_2$ is fixed at that stage. The action preserves independence and translates the chosen coordinate freely. Hence its normalization removes one dimension in the joint space of $v_j$ and the coefficients. The overall bound is

$$
             (j-1)(a-1)+(j-1)+(a-q)-1=ja-q-1,
$$

also valid for $j=1$.

For each such collection the independent vectors impose $bj$ independent equations on the rows of $A$. The incidence therefore has dimension at most

$$
                 bn+j(a-b)-q-1\le bn+dm-q-1=bn-1.
$$

Thus for each fixed point the bad matrices have closure of positive codimension. All conditions are polynomial or rank conditions in a bounded number of parameters. Their projections are constructible by elimination. At any fixed point the bad projection is not dense, so after specialization every nonempty locally closed piece requires a nonzero polynomial equality of bounded degree. Multiplying one such equation per piece and using an integer grid larger than its degree gives a bounded list of matrices. Assign each point to one good matrix on that list. There are $O(H^b)$ possible values of $Az$. At an assigned point the slice is smooth of dimension $M$ by the rank condition on $U$. No degree-$d$ or lower curve smooth there passes through the point on that slice.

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

## Applying the cuts to the assigned points

Each slice has bounded total degree. Only components of dimension $M$ need be used initially, since all assigned points are smooth there. At every bounded-degree restart of positive dimension $j$ an integral component meeting the assigned set at one of its own smooth points has degree at least $d+1$. Indeed cut it by $j-1$ general hyperplanes through that point and independent on its tangent space. The resulting curve component is smooth at the point and has degree no greater than the degree of the component. This would contradict the curve exclusion in smaller degree.

When all assigned points on a bounded-degree component are singular, first reduce dimension at bounded cost. A nontrivial Jacobian minor of bounded degree suffices to contain these points. For example choose $j$ general linear coordinates giving a finite projection, then use one additional complementary coordinate at a time. The resulting hypersurface equations have degree bounded by the original degree and each has a generically nonzero derivative in its own additional coordinate by separability. Their derivative product vanishes at all singular points of the component. If it splits geometrically, rational points lie at intersections of distinct conjugates and one can also descend by Bezout.

At every bounded-degree restart that needs a cut, the exponent per dimension dropped is consequently at most $(d+1)^{-1/j}\le(d+1)^{-1/m}$. The recursion charges a stage ending in dimension $w$ for exactly $j-w$ drops, even if its intermediate component had smaller dimension. A direct dimension reduction at bounded cost does not increase this bound. There are at most $m$ drops. Taking the small losses sufficiently small yields $O(H^{m(d+1)^{-1/m}+\varepsilon})$ points per slice. Multiplying by $O(H^{b+c})$ proves the theorem.

## Growing parameters

At fixed $h,t$, taking $d=(2m)^m$ makes the correction $m(d+1)^{-1/m}<1/2$. For the growing range choose $m=\lceil L^2\rceil$, $h=m-t$ and $d=\lfloor(r-h)/m\rfloor$. Then $md+h\le r$ and $d\ge1$ for large $r$. Write $w=\log(d+1)=L-2\log L+o(1)$. Since $1-e^{-v}\ge v-v^2/2$ for $v\ge0$,

$$
          h-m(d+1)^{-1/m}\ge w-w^2/(2m)-t
                      =L-2\log L-1/2-t+o(1).
$$

An exponent loss of $1/4$ suffices to obtain the stated growing range. This comparison varies the fixed systems to which the theorem is applied, with no uniformity in their implied constants.
