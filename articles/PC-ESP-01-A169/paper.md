# Polynomial curves, dense sets of parameters and discrete fractional integrals

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A169

Let $\gamma=(P_1,\ldots,P_r)$ have integer polynomial coordinates of degrees at most $d$ with $1,P_1,\ldots,P_r$ independent over $\mathbb Q$. The coefficients may vary with the integer $H\ge2$. For finitely supported functions on $\mathbb Z^r$ put

$$
             A_H^\gamma f(x)=H^{-1}\sum_{n=1}^H f(x-\gamma(n)).
$$

Take $r\ge4$, $s=r+t$ and $0<\delta\le1/20$. We allow $1\le t\le\lfloor(r+1)/2\rfloor$ and also any larger $t$ with $S_r(t)>\delta$, using the explicit score in the growing-range test below. In particular this includes a range of order $r\log r/(4\log\log r)$ at large $r$.

**Averaging theorem.** Write $\sigma=s+\delta$ and $p_*=2-1/\sigma$. For $1\le p\le q\le\infty$ we have

$$
 \|A_H^\gamma f\|_q\ll_{r,d,s,\delta}
       H^{-\min\{1/p,\ 1-1/q,\ \sigma(1/p-1/q)\}}\|f\|_p .
$$

In particular the estimate at $p=p_*$ and $q=p_*'$ is strong type, with no extra power of $H$. A point mass and duality show optimality of the exponent where either of the first two terms is minimal. A translate of the parameter interval gives the same bounds by changing the polynomial coefficients.

We also have the uniform bound

$$
    \int_{[0,1]^r}\left|\sum_{n=1}^H b_n
             \exp(2\pi i\,\alpha\cdot\gamma(n))\right|^{2s}d\alpha
                      \ll_{r,d,s,\delta} H^s\|b\|_\infty^{2s}.
$$

This uses the supremum norm. For the fixed curve and unit coefficients we prove the main term $s!H^s$ with error $O_{\gamma,s,\delta}(H^{s-\delta})$.

## Prior results and scope

[Dendrinos, Hughes and Vitturi, Conjecture 1](https://arxiv.org/pdf/2012.06247#page=1) propose a three-term estimate with the sum of the separated degrees as the scale. Here $\sigma$ replaces that sum, leaving a gap in the third region. They adapt [Christ](https://doi.org/10.1155/S1073792898000610)'s method of refinements to discrete curves. [Kim, Theorem 1.1](https://arxiv.org/pdf/1106.0203#page=2), relates alternating counts allowing repeated labels to fractional integrals. [Hughes](https://arxiv.org/pdf/2201.11468#page=2) studies finite-type curves and subsets of parameters. Glidewell ([Theorem 1.1](https://arxiv.org/pdf/2611.23137#page=1) and [Theorem 1.3](https://arxiv.org/pdf/2611.23137#page=2)) treats the consecutive moment curve, with a longer odd system and a wider fractional integration range. We require distinct labels and obtain a strict saving for these tuples. None of the estimates below requires identifying an optimal endpoint for a general curve.

The weighted power-sum arguments in [companion note PC-ESP-01-A167](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A167/paper.md) and [companion note PC-ESP-01-A168](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A168/paper.md) appear here in the form needed for polynomial coordinates. They are included in full because the interval, coefficient dependence and behavior at infinity all matter. For the smaller dimensions see [companion note PC-ESP-01-A170](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A170/paper.md) and [companion note PC-ESP-01-A171](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A171/paper.md).

## Good parameter intervals

Use rational row operations to put the coordinates of the polynomial map $\gamma$ in strictly increasing positive degrees $e_1<\cdots<e_r$ and clear denominators. Subtract constants, modifying the right side of each equation as needed. These operations only test equality and need not preserve the ambient lattice bijectively. Write $P_j$ for the resulting polynomials, $D=\prod_j e_j$.

Split the real line at the roots of the Wronskians of all initial segments of the two lists

$$
               P_1',\ldots,P_r',\qquad P_2'',\ldots,P_r'' .
$$

The number of resulting intervals and singleton points is bounded in terms of the degree bound and $r$. The Wronskians are nonzero polynomials since their leading coefficients are products of leading coefficients times Vandermonde determinants on distinct degrees, using the falling factorial basis.

On each open interval every initial segment of length $j$ has invertible evaluation matrix at any $j$ distinct nodes there. Indeed its nonzero combinations have at most $j-1$ distinct zeros. Divide by the first member $f_1$, which never vanishes, differentiate and apply Rolle's theorem inductively. The Wronskian of the first $i$ functions $(f_j/f_1)'$ for $2\le j\le i+1$ is the old Wronskian of length $i+1$ divided by $f_1^{i+1}$ by triangular elimination. If the derivative vanishes identically the assertion is immediate. The real evaluation determinants remain nonzero over $\mathbb C$. On each such interval $P_1$ is strictly monotone, so the original map is injective. For distinct positive monomials the entire positive axis works, by Descartes' rule.

## Counting input

Work on one open interval from the preceding partition. For nonzero integer weights $a_i$ and an arbitrary right side $\mathbf h$, consider

$$
             \sum_{i=1}^n a_i \gamma(z_i)=\mathbf h,\qquad
             1\le z_i\le H,\quad z_i\ \text{pairwise distinct}.
$$

The needed estimate is $O(H^{\lfloor n/2\rfloor-\delta})$, uniformly in the coefficients, weights and right side. In the geometric arguments below the affine equations use the transformed polynomials, with the right side changed accordingly.

We prove this for $2\le n\le2s$ with a strict margin in the exponent. Only finitely many degree patterns and dimensions occur at fixed $r,d,s$, so the margin can be taken uniform.

## Integral points with logarithmic losses

Work in the chart $[1:x]\in\mathbb P^N$, $x\in\mathbb Z^N$, $\|x\|_\infty\le H$. Use projective degrees and reduced components over $\mathbb Q$ at each cut. Write $L=\log(2H)$. All exponents of $L$ below can depend on the fixed ambient dimension and fixed thresholds. The constants are independent of coefficient heights.

**A cut for small degrees.** For an integral variety of dimension $s\ge1$ and degree $d\le L^B$, with $B$ fixed, its points lie on a rational form not containing the variety, of degree at most

$$
                     K=H^{d^{-1/s}}L^{O(1)} .
$$

We may take $K$ integral and at least $L^B$. With no points use the form $1$. For $s=N$ the variety is $\mathbb P^N$ and $d=1$, so $\prod_{j\in\mathbb Z,\,|j|\le H}(X_1-jX_0)$ has the required degree $O(H)$. To project to a hypersurface while preserving the affine chart, at each step from $\mathbb P^n$ with $n\ge s+2$ choose a center at infinity. Avoid the variety at infinity and, from one smooth affine point of each geometric component belonging to no other component, avoid all tangent and secant directions to the variety, including limits. These bad directions have dimension at most $s$ in $\mathbb P^{n-1}$ and total degree $O_N(d^2)$ by linear projection from the chosen points. Each corresponding outside center gives a finite projection since the hyperplane bundle pulls back to an ample bundle. Above each chosen point's image there is a unique reduced point, giving generic degree one on each component with distinct images. Indeed the finite direct image is locally generated there by the unit by Nakayama's lemma. This preserves degree.

A proper closed set of degree $D$ lies on a nonzero form of degree at most $D$ by projection to hypersurfaces and multiplication. Hence we may use an integer center $a$ of size $d^{O_N(1)}$ up to a constant. A nonzero polynomial cannot vanish on a product grid longer than its degree in every variable. In the chart use $a_i x_j-a_j x_i$ for $j\ne i$ where $a_i\ne0$. Over the bounded number of projections the height increases by a polynomial factor in $d$.

On the resulting hypersurface use [Castryck, Cluckers, Dittmann and Nguyen, Proposition 4.2.1](https://arxiv.org/pdf/1904.13109#page=17) for the primitive irreducible affine equation. In the first alternative inside their minimum, the leading coefficient norm $T\ge1$ is harmless because

$$
       \sup_{T\ge1}(\log T) T^{-1/(s d^{1+1/s})}
                         =s d^{1+1/s}/\exp(1).
$$

The remaining factors are polynomial in $d$ and logarithmic in the height. Homogenize and pull back to obtain the cut. The projection argument separating any one outside point also shows that a degree-$d$ variety is defined set-theoretically by equations of degrees at most $d$. Use bases of their vanishing spaces and descent to $\mathbb Q$ for a rational variety.

**Hilbert functions.** Write $h_V(J)$ for the dimension of the degree-$J$ part of the homogeneous coordinate ring of a reduced equidimensional variety of dimension $s$ and degree $d$. Use the upper bound $h_V(J)\le d\binom{J+s}{s}$ of Chardin and the lower estimate of Chardin and Philippon when every geometric component is isolated among equations of degrees at most $M$. Here isolated means a maximal irreducible component, even if other components meet it. In that case

$$
                    h_V(J)\gg_N d J^s\qquad(J\ge 2NM+2).
$$

See [Galateau and Martinez, Theorems 2.6 and 2.7](https://arxiv.org/pdf/1710.04577#page=6), using the entire equidimensional set as a single input for the lower bound, and [Chardin and Philippon, Section 4](https://webusers.imj-prg.fr/~marc.chardin/publications/textes/11.RI.pdf#page=6). For clarity we include an interpolation proof of the lower estimate.

Extend scalars to the algebraic closure and take a general section of codimension $s$. The $d$ distinct points avoid all other components and remain isolated in the system. In a common affine chart of dimension $r=N-s$, take $r$ generic linear combinations $F$ of the equations. These points remain isolated by successively cutting the finitely many positive-dimensional components through them. Write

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

## Cutting large isolated components

Set $A_0=L^{N+1}$, $b=(N+1)2^N+1$, $B=b+2$ and $P_0>(N+2)b+5$. Suppose an integral component $V$ of dimension $s\ge1$ and degree $d>L^B$ is isolated among equations of degrees at most $M$ with $L^B\le M\le H^{O(1)}$. Its integral points are covered by $L^{O(1)}$ rational forms of degree at most $J=2NM+2$, none containing $V$. The dependence on the degrees of the equations matters when $d$ is much larger than $M$. Compare [Dehennin, Proposition 2.5](https://arxiv.org/pdf/2602.23942#page=7).

Take primes between $L^{P_0}$ and $2L^{P_0}$. If a point reduces to multiplicity $\mu\le d/A_0$ at any such prime, assign it to that prime and its residue class. Even the ambient classes number only $L^{O(1)}$. Set $R=\lfloor c_N dJ^s\rfloor$ for a small constant, so $R<h_V(J)$ by the lower estimate. An order-$R$ minor of the evaluation matrix on degree-$J$ monomials is at most $R!H^{JR}$ in absolute value, with logarithm $O(RJL)$ by Bezout. The local determinant estimate forces a nonzero minor to have log absolute value at least a constant times $R J A_0^{1/s}\log L$ for large $H$, a contradiction. The rank bound gives the required form.

All other points have multiplicity greater than $d/A_0$ for every prime in the interval. Use a matrix $U$ of independent indeterminates to project to $\mathbb P^{s+1}$. For each $p$, over $\mathbb F_p(U)$ take the fundamental cycle of the special fiber. Flatness, the dimension formula and the principal ideal theorem give total degree $d$ and pure dimension $s$ on the support. The associativity formula computes local multiplicities on this cycle even in the presence of embedded primes. The generic projection is finite there, and its pushforward is a degree-$d$ hypersurface cycle. The image point has multiplicity at least the original one. Indeed intersect with $s$ general hyperplanes through the image point. By the projection formula the local contributions upstairs sum to the image multiplicity. The corresponding parameter ideals are contained in the local maximal ideals, giving the lower bound by monotonicity of multiplicity.

Apply [Binyamini, Cluckers and Kato, Propositions 1 and 2](https://arxiv.org/pdf/2401.03982#page=5), including the plane case, to this projected equation. Each such set of projected points lies on a nonzero form of degree at most $O_N(A_0^{2^{s-1}})$. Pad to a common degree $J_0=O_N(L^b)$.

Evaluate the degree-$J_0$ monomials on the symbolic projections in characteristic zero. There are $O_N(L^{(s+1)b})$ columns. Every full column minor in $\mathbb Z[U]$ has coefficients of logarithmic size $O_N(L^{(s+2)b+1})$ by submultiplicativity of the sum of absolute coefficients and determinant expansion. Every prime used divides each coefficient by the rank drop modulo that prime. The logarithm of their product is $\gg L^{P_0}$ by the prime number theorem, so each minor vanishes identically. Rank deficiency is automatic if there are fewer rows than columns.

Choose a nonzero element of the kernel over $\mathbb Q(U)$. Generic projection to $\mathbb P^{s+1}$ in characteristic zero preserves the degree by the same secant argument as before. A purely transcendental extension preserves integrality, and $J_0<d$ for large $H$, so the pullback does not contain $V$. Specialize at a rational matrix avoiding the proper bad locus. This completes the cover since $J_0\le J$.

## Recovering an isolated component during recursion

Start with an integral $X$ of dimension $m$ and degree at most $L^B$. Make the small-degree cut of degree at most $K$ and consider its maximal components on $X$. We show that the selected points can be assigned to subvarieties of $X$ of dimensions $w<m$, degrees at most $L^B$ and total degree for each $w$ at most

$$
                           K^{m-w} L^{O(1)} .
$$

Intermediate components need not remain isolated among all equations imposed earlier. Let $V$ be one of dimension $s\ge1$, inside the first intersection. Write $B_V(M)$ for the common zeros of all homogeneous forms of degree at most $M$ vanishing on $V$. With $C=4N+4$, consider $M_i=C^iK$ for $0\le i\le N+1$. The sets $B_V(M_i)$ contain $V$ and lie in the first intersection, by the set-theoretic equations for $X$. The maximum dimension of a component containing $V$ decreases weakly and lies between $s$ and $m-1$. It therefore repeats at adjacent values $M,CM$.

Take a component $W$ of this maximum dimension $w$ containing $V$ at the later value. At the earlier one it lies in a component containing $V$ of the same dimension, so it is itself a maximal component there. This remains true for its geometric components. Since $V\subset W\subset B_V(CM)$, the vanishing spaces of $W$ and $V$ coincide through degree $CM$. Thus

$$
                (\deg W)K^w\ll_N h_W(CM)=h_V(CM)
                                       \ll_N(\deg V)K^s .
$$

If $\deg W>L^B$, cover its points by the large-component cuts of degree at most $2NM+2\le CM$. Each cuts $V$ properly because the vanishing spaces agree. Intersect these forms with $V$, lowering dimension and multiplying the sum of degrees by at most $K L^{O(1)}$. Otherwise assign the points of $V$ directly to $W$ and end this stage, even if $w>s$. Zero-dimensional components exit directly. By Bezout the total degree processed at dimension $s$ is at most $K^{m-s}L^{O(1)}$. The displayed comparison gives exactly the factor $K^{s-w}$ needed for the exits. This proves the asserted estimate.

Restart at each exit, now in a strictly smaller dimension than the stage began with. If each integral subvariety of dimension $j$ through an assigned point has degree at least $b_j$, an admissible exponent for the count, up to $L^{O(1)}$, is

$$
                         \sum_{i=1}^m\max_{i\le j\le m} b_j^{-1/j}.
$$

Indeed a drop from $j$ to $w$ contributes at most $(j-w)b_j^{-1/j}$, distributed over $w<i\le j$. Alternatively if all dimensions at least $u$ have lower bound $D$ and the smaller exits cost exponents $\psi(j)$, we can use

$$
                  \max_{0\le j<u}\{(m-j)D^{-1/m}+\psi(j)\}
                       \qquad(m\ge u).
$$

The estimates count only the assigned points throughout. Constants for bounded heights can be included by enlarging the implied constant.

## The tangent quadrics and projective sections

Fix a tuple of distinct integer nodes $z_i$ in one good open interval satisfying the weighted system with nonzero weights $a_i$. Assume $n>r$. Work over $\mathbb C$. Write

$$
  U=\ker(a_i P_j'(z_i))_{1\le j\le r,\,1\le i\le n},\qquad
  Q_g(v)=\sum_i a_i g(z_i)v_i^2,\qquad
  g\in\operatorname{span}(P_2'',\ldots,P_r'').
$$

Here $U$ has dimension $n-r$. Every line through the chosen point on the system has direction in $U$ annihilating all these quadrics, by expansion to second order. For nonzero $g$ with $h$ zeros among the nodes, $h\le r-2$. The radical of the polar form of $Q_g$ on $U$ has dimension at most $r-h$. Indeed a radical vector satisfies

$$
                  g(z_i)v_i=f(z_i),\qquad
               f\in\operatorname{span}(P_1',\ldots,P_r').
$$

The zeros impose $h$ independent conditions on $f$. Once $f$ is given the other coordinates of $v$ are fixed, and those at the zeros are determined if possible by $v\in U$ and independence of the corresponding columns.

The closed locus of $[g]\in\mathbb P^{r-2}$ where the radical has dimension at least $j$ has dimension at most $r-j$ for $1\le j\le r$. This is immediate for $j\le2$. For $j\ge3$ the locus misses the linear space given by vanishing at $r-j+1$ specified nodes. Apply the projective dimension theorem using independence of these conditions. On the stratum with radical dimension exactly $j$ the incidence with projective radical vectors has dimension at most $r-j+j-1=r-1$. Hence the locus in $\mathbb P(U)$ of dependent gradients of the $r-1$ quadrics has dimension at most $r-1$.

Homogenize each weighted equation to its own degree in $\mathbb P^n$. In the affine chart a rank defect requires every node to be a root of a single nonzero combination of the $P_j'$. The polynomial varies in projective dimension $r-1$ and has finitely many roots at every parameter, so the defect locus has dimension at most $r-1$. At infinity the leading monomials give the same argument, with the bound reduced by one after projectivizing. If $n-r>r-1$, the height theorem and this bound show that every component has the expected dimension $n-r$.

Take $\ell$ general hyperplanes through the specified point. Their equations in the affine chart are $Ax=Az$. When $\ell\ge r$ and $m=n-r-\ell\ge1$, they avoid the defect locus in their common intersection. They cut independently on $U$, and Bertini gives transversality elsewhere on the smooth part since the system has no other base point. We obtain a smooth projective complete intersection $Y$ of dimension $m$ and degree $D$, geometrically integral by connectedness. For $\ell=r-1$ the same argument allows at most isolated singularities. When $m\ge2$ the resulting complete intersection is still geometrically integral by Serre's criterion and connectedness. Indeed the expected dimension follows by proper intersection, the complete intersection is Cohen-Macaulay and the singular locus has codimension at least two.

When $\ell\ge r$, the same hyperplanes on directions avoid the dependent-gradient locus. Bertini on the smooth part of the common quadratic zero set shows that on $\mathbb P(T_zY)$ the quadrics have no common zero or independent differentials at all their common zeros. The dimension in the nonempty case is $m-r$. At dimension zero the direction set is finite and transverse. For $\ell=r-1$ the dependence locus after section has dimension at most zero, so the direction set has dimension at most $\max(0,m-r)$.

All generic choices made here or below can be taken from bounded grids of integer matrices. Rank conditions, projection of closed projective incidences and the dimension of fibers in bounded families give constructible bad sets. More explicitly eliminate the quantified variables before specializing the coefficients, nodes and right sides. Each nonempty locally closed piece of a nondense bad set after specialization must have a nonzero equality. Multiply one such equation per piece. The resulting nonzero polynomial has bounded degree and cannot vanish on the whole grid. Thus each point can be assigned a good matrix with only $O(H^\ell)$ levels $Az$ for each matrix. Conditions on directions apply at assigned points, even if they fail elsewhere on the same slice.

## Degrees in the upper half

Use [Salberger and Wooley, Theorem 2.3 and Lemma 2.2](https://www.math.purdue.edu/~twooley/publ/hyperqdb.pdf#page=9). On a smooth projective complete intersection $Y$ of dimension $m$ and degree $D$, any integral subvariety of dimension $a>m/2$ has degree divisible by $D$. Indeed integral weak Lefschetz identifies $H^{2(m-a)}(Y,\mathbb Z)$ with the corresponding group of the ambient projective space. Under Poincare duality the fundamental class is an integral multiple of the $(m-a)$-th power of the hyperplane class. Pairing with its $a$-th power gives the assertion. This applies to projective closures of affine components, without a smoothness assumption on the components.

## Degrees from contact with hyperplanes

Suppose a projective variety $Y$ is smooth of dimension $m$ at $z$, and $R$ equations vanishing on it have homogeneous linear and quadratic Taylor terms $L_i,Q_i$ there. Assume the common zeros of the $Q_i$ in $\mathbb P(T_zY)$ have independent differentials everywhere, allowing an empty common zero set. This condition persists in an open neighborhood on the smooth locus. Failure is the projection of a closed incidence in the projectivized tangent bundle.

Let $W$ be a geometrically integral subvariety of dimension $j\ge1$ through $z$. Take a smooth point $w$ of $W$ in this neighborhood and take all Taylor terms anew at $w$. Write $T=T_wY$, $S=T_wW$, and let $F$ be the common zero set of the quadrics on $\mathbb P(S)$. With $c=j-1-\dim F$ and $\dim\varnothing=-1$ we claim

$$
      c\ge\min\{j,R,\lceil j-(m-R+1)/2\rceil\},
                 \qquad \deg W\ge 2^c .
$$

For the first claim it suffices to take $F$ nonempty and $c<R$. On a largest component $F_0$ the gradients on $S$ have rank at most $c$, since their kernels contain the tangent space of its affine cone. Consider the pairs

$$
 ([v],[a])\in F_0\times\mathbb P^{R-1},
      \qquad \left.\sum_i a_i\,dQ_i(v)\right|_S=0.
$$

The incidence has dimension at least $j+R-2-2c$. Mapping to the projective class of the same combination of differentials on $T$ gives a morphism into $\mathbb P(\operatorname{Ann}_T S)$ by independence on $T$. If $j=m$ this is impossible. Otherwise it is finite because the pullback of the hyperplane bundle is the ample restriction of $\mathcal O(1,1)$, which cannot be trivial on a positive-dimensional projective fiber. Comparing with $m-j-1$ proves the first inequality.

For the degree bound take $c$ general linear combinations of the quadrics on $S$. They cut in codimension $c$ because at each step one can avoid the finitely many largest components outside the common base locus. Add $j-c$ general linear forms on $S$ so the only common affine zero is the origin. This homogeneous system of parameters in a polynomial ring is a regular sequence.

Use the same $c$ combinations of the corresponding affine linear Taylor terms as hyperplanes through $w$, and lift the other $j-c$ forms to ambient hyperplanes. In the regular local ring of $W$ the former have as initial forms the negatives of the chosen quadratic combinations, by the vanishing of the original equations. The latter have the chosen linear initial forms. Quotienting by these equations gives the graded quotient by their initial forms upon passing to associated graded rings, one step at a time since each initial form is regular modulo its predecessors. The Hilbert series is $(1+T)^c$ and the isolated intersection length is $2^c$. It is at most $\deg W$ by successive hyperplane intersections. At each step retain the cycle components through $w$, with multiplicities. The intersections there are proper by regularity and the retained total degree cannot increase. This also accounts for possible excess components elsewhere.

In particular if the original tangent quadrics have no common projective zero then $\deg W\ge2^j$. If the common directions are finite, one further general hyperplane through $z$ avoids them, so the same exponential bound applies inside that section wherever it is smooth at the assigned point. These arguments do not require $z$ to be smooth on $W$.

## Curves of small degree

For a smooth slice of dimension $m$ write $K_Y=\mathcal O_Y(\kappa)$ by adjunction, with $\kappa=\sum_j e_j-(m+r+1)$. In a covering family of integral curves of degree $d$, the normalization $f:C\to Y$ of a general member satisfies

$$
                 d(d-3)\ge 2g(C)-2\ge\kappa d .
$$

The first bound follows from the arithmetic genus of a general birational plane projection, with lines and conics immediate. For the second, normalize the generic curve, allowing a finite extension of the parameter field, and spread it out over a smooth open base as a smooth proper family. Generic smoothness of the dominant evaluation map gives $m-1$ parameter tangent vectors whose lifts together with the vertical tangent map to independent vectors at a general point. Along the general fiber their wedge with the vertical tangent gives a global nonzero map $T_C\to f^*\det T_Y$ because different local lifts differ by vertical vectors. Comparing degrees proves the bound.

Thus all integral curves of degree below $\kappa+3$ lie in a proper closed subset $Z$ of uniformly bounded degree. For each degree use the finite type Chow family of integral curves supported on $Y$, or the Hilbert schemes of the finitely many possible arithmetic genera. Incidence and containment are constructible. After specializing $Y$, no irreducible stratum has dominant evaluation. The union of their image closures is proper. For uniformity eliminate first, then specialize the finite locally closed description. Taking closures retains components of the closed conditions meeting the open conditions, with degrees bounded by Bezout. The construction is invariant over $\mathbb Q$ for a rational $Y$. Outside $Z$ any positive-dimensional subvariety through a point has degree at least $\kappa+3$, since hyperplanes through the point can cut it properly down to a curve of no larger degree.

## Small numbers of nodes

We bound distinct-node solutions by an exponent strictly smaller than $\lfloor n/2\rfloor-1/20$, for now with $r\ge4$. All inequalities between exponents allow a fixed power of $L$. For $2\le n\le2r-2$, the Jacobian has rank $\min(n,r)$ at these points. Fixing all but that many coordinates and applying Bezout to isolated solutions costs exponent at most $\lfloor n/2\rfloor-1$.

For $n=2r-1,2r$, take $g$ vanishing at $r-2$ specified nodes. Its restricted quadratic form has radical of dimension at most two on a space of dimension $n-r\ge3$. Thus at least one quadratic constraint is nonzero. Slice by $n-r-1$ general linear forms through the point, avoiding all line directions while leaving a curve smooth there. No global smoothness is needed. The curve component through the point is unique and geometrically integral, defined over $\mathbb Q$ by uniqueness at a rational smooth point. All components have bounded total degree. The curve through the point has degree at least two, giving exponent $n-r-1+1/2$ after summing over levels.

For $n=2r+1$, the same quadratic has rank at least $r-1\ge3$ and is irreducible. Choose a second independent $g$. The two restrictions are independent since any nonzero combination has radical dimension at most $r$ in dimension $r+1$. They have no common factor, so the possible directions have dimension at most $r-2$. Use $\ell=r-1$ to obtain an integral surface with no line through the assigned point. At $n=2r+2$ use $\ell=r$ to obtain the same direction exclusion on a smooth surface. The exponent after summing levels in either case is at most

$$
                  \ell+1/2+D^{-1/2},\qquad D\ge24,
$$

by the degree bounds $D$ and two for the surface and its relevant curves.

For larger $n$ write $n=2r+2u$ or $n=2r+2u-1$ with $u\ge2$. Use $\ell=r+1$ in the even case and $\ell=r$ in the odd case except where specified separately. Both give $m=2u-1$. After summing over levels we need a remaining exponent below $u-1-1/20$.

## Four equations at eleven or twelve nodes

We need a distinction at eleven nodes. At twelve use $\ell=4$ and $m=4$. At eleven with $D\ge36$ use $\ell=4$ and $m=3$. In this threefold case the directions are empty and $\kappa\ge 2$. On the complement of $Z$ the degree bounds from dimensions three to one are $D,D,5$, using weak Lefschetz for surfaces. The exponent is at most $3\cdot36^{-1/3}<0.909$. Indeed each step costs at most $36^{-1/3}$. On $Z$ surface degrees are at least $D$, so the exponent is at most $1/2+1/\sqrt D$. Restoring the four levels gives strictly less than $5-1/20$.

The only four-degree lists with $D<36$ are $(1,2,3,4)$ and $(1,2,3,5)$. For eleven nodes in these cases take $\ell=3$, leaving a fourfold. By triangular operations and removing constants, the first three polynomials are $x,x^2,x^3$. The last may be taken to be $x^4$ or $x^5+A x^4$ respectively. We show that the only possible singularities of a general section through an assigned point are isolated ordinary double points.

At infinity the defect locus has dimension at most two, so the three hyperplanes avoid it. In the affine chart a defect means that all nodes are roots of a common nonzero polynomial in the span of the four derivatives. Two or fewer distinct values give dimension at most two and can be avoided. For exactly three distinct values fix the partition into blocks and use the values $b_1,b_2,b_3$ as coordinates. To have dimension three in the solution set, all block weight sums must vanish, by the first moment. The right side must then vanish as well.

In the quintic case four distinct values are also possible. Their sum must be $-4A/5$, by the coefficient of the cubic term of the monic derivative combination. Thus a three-dimensional family would have to be dense in this affine hyperplane in the four values. The first moment would force all block weight sums equal. The second moment then forces these sums to be zero, since the sum of squares is nonconstant there. Once again the right side is zero. There are only finitely many partitions. All lower-dimensional exceptions can be avoided by the three general hyperplanes through the assigned point, whose coordinates are distinct.

At a general point of any surviving flat the derivative rank is three, by the first three derivatives. Take the linear combination of equations whose univariate derivative $f$ is monic and vanishes at the block values. In the quartic case it is the cubic with those three roots. In the quintic case it has degree four and the sum of its roots is $-4A/5$, giving also the fourth root when only three values are specified. It has simple roots generically on every such flat.

Write $I_j$ for the blocks. The tangent space $T$ cut out by the first three differentials has dimension eight. The Hessian of the remaining combination is the diagonal form

$$
                       \sum_j f'(b_j)\sum_{i\in I_j}a_i v_i^2 .
$$

It is nonsingular in the ambient space. The orthogonal complement of $T$ for this form consists of vectors constant on each block, of values $p(b_j)/f'(b_j)$ with $\deg p\le2$. These lie in $T$ since every block has total weight zero. They form the three-dimensional radical of the restriction. With three blocks this is exactly the tangent to the flat. With four blocks it is also the tangent to the flat, because $\sum_j p(b_j)/f'(b_j)=0$ by the leading coefficient in Lagrange interpolation.

The three hyperplanes cut this radical transversely. On the remaining five-dimensional tangent complement the Hessian is nonsingular, proving the ordinary double point assertion. Away from the defect locus the earlier Bertini argument applies. These generic choices use only the bounded incidence conditions already described.

For this nodal fourfold the degree bound $D$ for threefolds follows by a general hyperplane section avoiding the isolated singularities, then weak Lefschetz on the resulting smooth threefold. The covering-curve inequality also persists. Blowing up the nodes resolves them, with exceptional divisors smooth quadric threefolds. In a smooth local ambient fivefold the blowup adds four times the exceptional divisor to the canonical class while the hypersurface has multiplicity two. Adjunction therefore gives

$$
                     K_{\widetilde Y}=\pi^* K_Y+2\sum E_i .
$$

Strict transforms of general curves in a covering family are not contained in the exceptional divisors, so the intersection with this canonical bundle is at least $\kappa$ times their original degree. Their normalizations have unchanged genus. The wedge argument on the resolution gives the required inequality for the original family.

In all the fourfold cases, including the smooth twelve-node slice, $\kappa\ge1$ and only finitely many possible line directions remain at an assigned point. Thus there is no plane through it. Outside $Z$ all positive-dimensional degrees are at least four and dimensions above two have lower bound $D$. Put $a=D^{-1/4}$, $b=D^{-1/3}$. The exponent there is at most $2a+1$. On $Z$ a surface through an assigned point costs at most $3/2$ up to logarithms. Indeed take an additional hyperplane through that point avoiding the finite possible directions and cutting the surface properly. There are $O(H)$ levels and all resulting relevant curves have degree at least two. Even for a surface of degree at most $L^B$, boundedly many directions suffice to ensure a proper cut, since containing that surface is a proper linear condition. The total degree of the sections is polylogarithmic and the small-degree cut applies to each curve.

The exponent on $Z$ is therefore at most

$$
           \max\{3b,2b+1,b+3/2\}=b+3/2
$$

by the exit estimate with threshold three. Restoring $\ell$ gives an exponent at most $\ell+\max(2a+1,b+3/2)$, strictly below $\lfloor n/2\rfloor-1/20$ since $D\ge24$. In particular the twelve-node off-diagonal estimate retains at most a fixed power of the logarithm at its displayed exponent.

## A surface when the directions are finite and transverse

One terminal estimate needs care. Suppose the slice has only finitely many common tangent directions of the quadrics at assigned points and the common zeros are transverse. For an integral surface of degree $d\le L^B$ in the slice the assigned points cost exponent at most $4/3$, up to logarithms. There is no plane through an assigned point. In case of geometric splitting, rational points lie on intersections of pairs of conjugates, giving $O_N(d^2H)$ by Bezout and the grid bound. The latter bound in dimension $j$ is $O_N(dH^j)$, obtained recursively by fixing a nonconstant coordinate on each component.

For a geometrically integral surface of degree $d\ge3$, project finitely and birationally to $\mathbb P^3$ at cost polynomial in $d$ in height and fiber size as above. General plane sections are geometrically integral by Bertini. In a chart of plane parameters with third normal coordinate nonzero, eliminate the third affine coordinate and clear denominators. The ternary homogeneous equation has coefficients of degree at most $d$ in the normal and level. Use [Castryck and coauthors, Theorem 3.2.2](https://arxiv.org/pdf/1904.13109#page=10) on explicit Noether polynomials, adjoining an unused variable if needed. One of these degree-$d^2-1$ tests does not vanish generically. Choose an integer normal of size polynomial in $d$ for which the test is not identically zero in the level, by the grid argument. At most $O(d^3)$ levels fail. Count each bad level by the grid bound for curves since the surface cannot be contained in a plane. On all other levels use the small-degree cut for curves of degree $d$, followed by Bezout, with the two remaining integral coordinates. There are $H L^{O(1)}$ levels in total, giving exponent $1+1/d\le4/3$.

It remains to consider an integral quadric in its three-dimensional span. Three original coordinates can serve as affine coordinates on this rational span. If the top quadratic part has rank one, the affine equation over $\mathbb C$ has the form $\lambda^2+\nu+c=0$ with independent linear forms, by geometric integrality. This smooth surface is invariant along a fixed nonzero direction $v$ in their common kernel. Take a local curve through an assigned point with tangent $w$ independent of $v$. Translate the curve by arbitrary multiples $t v$. Differentiating the original equations along the curve and comparing the constant and linear coefficients in $t$ shows that $w\in T_zY$ and all the polar forms of the quadrics vanish on $(v,w)$. As $v$ is a line direction, transversality in the zero-dimensional common direction set forces $w$ proportional to $v$, a contradiction.

For rank at least two, evaluate the ten monomials of degree at most two in three variables at the assigned points. If the rank is below nine a second independent relation gives $O(H)$ by intersection. Otherwise minors recover an integer equation of height $H^{O(1)}$. Use a bounded invertible integer change on the points to get a binary quadratic part on levels of the third coordinate with nonzero discriminant and first coefficient nonzero. Choose a basis with those first two directions on a bounded grid and apply its adjugate to keep integral coordinates. The equation becomes

$$
             A x^2+B'xy+C y^2+D'(t)x+E'(t)y+F(t)=0,
                  \qquad \Delta=(B')^2-4AC\ne0 .
$$

Put $U'=2Ax+B'y+D'$, $J'=2B'D'-4AE'$, $K'=(D')^2-4AF$ and $V'=2\Delta y+J'$. Then

$$
                   (V')^2-4\Delta(U')^2=(J')^2-4\Delta K'.
$$

The right side has degree at most two in $t$ and is not identically zero since otherwise the equation splits over $\mathbb C$. The at most two zero levels cost $O(H)$ each. For each remaining level write the nonzero right side as $M$. All sizes are $H^{O(1)}$. For square $\Delta$ use signed divisors of $M$. Otherwise the principal ideal of $V'+2\sqrt{\Delta}U'$ divides $(M)$ in the quadratic field. There are at most $\tau(|M|)^2$ possibilities by prime ideal factorization, with $\tau$ the divisor function. Generators differ by units. Imaginary quadratic units have uniformly bounded order, and in the real case both conjugates have absolute values between $H^{-O(1)}$ and $H^{O(1)}$. Nontrivial absolute logarithms of units are separated from zero by $\log((1+\sqrt5)/2)$ by integral trace and norm. Thus there are $O(1+\log H)$ possible generators per ideal in the required range. Since the conversion of $(x,y)$ is injective, $O_\epsilon(H^\epsilon)$ points per such level suffice. Take $\epsilon=1/4$.

## The range through half the number of degrees

Let $r\ge5$, $u\ge2$ and $2u-1\le r$. Recall that the smooth slice has dimension $2u-1$. Every subvariety of dimension at least $u$ has degree at least $D$. If $u=2$, there are no line directions. Thus with $a=D^{-1/3}$ the exponent is at most $2a+1/2\le 2\cdot120^{-1/3}+1/2<0.906$, as required.

Let $u\ge3$. All common directions form a finite transverse set or the empty set. We treat the closed subset $Z$ swept out by the small curves separately. Here $Z$ means the closure of that union. Outside it the lower bound on every positive-dimensional degree is at least

$$
           E_u=2u^2-5u+4\le\kappa+3
$$

by $\sum e_j\ge r(r+1)/2$ and $r\ge2u-1$. With $a=((2u-1)!)^{-1/(2u-1)}$ the resulting exponent is at most

$$
                 u a+(u-1)\max\{a,E_u^{-1/(u-1)}\}.
$$

For $u=3$ this is $5\cdot120^{-1/5}<1.920$. For $u\ge4$, $a\le\exp(1)/(2u-1)$ by integration of the logarithm. If the maximum is $a$ the exponent is at most $\exp(1)$. Otherwise the saving from $u-1$ is at least

$$
             3(1-16^{-1/3})-4\exp(1)/7>0.25,
$$

since $E_u\ge16$ and $h(1-16^{-1/h})$ increases with $h>0$.

On $Z$, start at bounded degree and dimension at most $2u-2$. Put $b=((2u-1)!)^{-1/(2u-2)}$. At the first exit of dimension $j<u$ we may use $\psi(0)=0$ and $\psi(j)=(j+1)/2$ for $j\ge1$. To see this for $j\ge2$, take one additional hyperplane through the assigned point avoiding the finite common directions and cutting both the exit component properly and the ambient slice smoothly at the point. A bounded integer list suffices. The finite direction set has bounded size by Bezout and containment of the exit component is a proper linear condition, independent of its degree. There are $O(H)$ levels. On the new section no common direction remains, so contact with hyperplanes gives degree at least $2^i$ in dimension $i$ through the assigned point. The cut estimate on each resulting component therefore costs at most $(j-1)/2$, up to logarithms. Total degree and the number of such components are polylogarithmic. For $j=1$ use the grid bound directly.

For $u=3$ improve $\psi(2)$ to $4/3$ by the preceding surface argument. The maximum possible exponent on $Z$ is then at most

$$
        \max\{4b,3b+1,2b+4/3\}<1.938,\qquad b=120^{-1/4}.
$$

For $u\ge4$ the maximum of $(2u-2-j)b+\psi(j)$ is at $j=u-1$, since $b<1/2$. The saving is at least

$$
                  u/2-1-(u-1)b .
$$

It exceeds $0.27$ at $u=4$ since $b<0.242$. At $u\ge5$ it exceeds $0.14$ by $(u-1)b<\exp(1)/2$. Lower initial dimensions only decrease the cost. This proves the strict saving of more than $1/20$ throughout the indicated range. In particular at $u=3,r=5$ the exponent on the slice is at most $2\cdot120^{-1/4}+4/3$ up to a fixed power of $L$.

## A test beyond the fixed range

Let $h=\lfloor r/2\rfloor$ and $u>\lfloor(r+1)/2\rfloor$. Put $q=u-h$ and $\alpha_u=(r!)^{-1/(2u-1)}$. Define

$$
     S_r(u)=\sum_{i=1}^{h-1}
              \left(1-\max\{\alpha_u,2^{-i/(q+i)}\}\right)-u\alpha_u .
$$

On the smooth slice of dimension $m=2u-1$ the $R=r-1$ tangent quadrics have independent differentials wherever they vanish together in the projective tangent space. For $j<u$ the contact bound gives degree at least $2^{\max(0,j-q)}$ by substitution of $m,R$. Above that range degree is at least $D\ge r!$. Thus each dimension dropped at or above $u$ costs at most $\alpha_u$. As $j$ increases above $q$ and below $u$, the bound $2^{-(j-q)/j}$ decreases. Taking the maximum over all higher starting dimensions in the cut estimate gives a total exponent at most

$$
               u\alpha_u + q+
                \sum_{i=1}^{h-1}\max\{\alpha_u,2^{-i/(q+i)}\}.
$$

Subtracting from $u-1$ gives $S_r(u)$. For fixed $r$ this score decreases with $u$, so a strict lower bound at $t$ suffices for all these sizes through $t$.

For fixed $\eta>0$ and sufficiently large $r$ the score tends to infinity even at the integer part of

$$
 \frac{r(\log r-1)}{4z_r},\qquad
 z_r=\log\log r-\log\log\log r-\tfrac12\log(2\log 2)+\eta .
$$

Indeed for this $u$, $\log(r!)\ge r(\log r-1)$ gives

$$
        \alpha_u\le e^{-2z_r}
             =(2\log 2)e^{-2\eta}(\log\log r)^2/(\log r)^2 .
$$

In particular the second term always wins in the maximum since $\alpha_u<1/2$ for large $r$. Uniformly in $1\le i<h$, $i/(q+i)=(1+o(1))i/u=o(1)$ because $u\sim r\log r/(4\log\log r)$. Thus

$$
     \sum_{i=1}^{h-1}(1-2^{-i/(q+i)})
        =(1+o(1))\frac{(\log 2)r^2}{8u},
     \qquad
     u\alpha_u\le(e^{-2\eta}+o(1))\frac{(\log 2)r^2}{8u}.
$$

Since $r^2/u$ tends to infinity, the asserted strict margin follows. This asymptotic argument gives no numerical starting value of $r$.

For example, at $(r,t)=(12,7),(16,10),(20,13),(40,30),(100,87),(400,411)$ the respective lower bounds for $10^7 S_r(t)$ are

$$
                   4282912,\quad4318199,\quad5380341,\quad
                   4363242,\quad2079013,\quad3398200 .
$$

For each inverse root $d^{-1/l}$ used in the score take the least integer $v$ with $d v^l\ge10^{7l}$ and substitute $v/10^7$. Every rounding lowers the result or leaves it unchanged. These are sufficient parameter choices only.

## From distinct odd tuples to strong bounds

Here we give the counting implication used for averages. It holds for any collection of at most $H$ distinct steps indexed by integers. Assume that for every right side the number of ordered tuples of $2s-1$ distinct labels with alternating signed sum of steps equal to that right side is $O(H^{s-1-\delta})$, with $s\ge2$, $\delta>0$. Write $\sigma=s+\delta$, $p_*=2-1/\sigma$, and $\theta=1/p_*$. Let $A_H$ average translations by the steps, always with denominator $H$.

For nonempty finite sets $A,B$ join $a\in A$ to $b\in B$ if $b-a$ is a step. Let $I$ be the edge count and $P=|A||B|$. The bilinear form on indicators is $I/H$. Each vertex is incident to distinct labels. If either mean degree is at most $16s$, then

$$
             I/H\ll_s\min\{P/H,(P/H)^{1/2}\}.
$$

Indeed $I\le P$, $I/H\le\min(|A|,|B|)$ and $I\le16s\max(|A|,|B|)$.

Otherwise delete vertices whose current degree is below a quarter of their side's original mean. This removes at most half the edges. From any remaining vertex on the $B$ side follow walks of length $2s-1$, forbidding every previously used label. At most $2s-2$ labels are excluded at each step. This leaves at least a constant times

$$
                   (I/|B|)^s (I/|A|)^{s-1}
$$

walks. For each endpoint on the $A$ side the alternating sum of the steps is fixed. The start and ordered labels recover the walk. Summing the distinct-tuple bound over endpoints gives

$$
 I/H\ll\min\{P^{1/2}, H^{-(s+\delta)/(2s-1)}P^{s/(2s-1)}\}.
$$

Here the first bound uses the maximum degree $H$.

We have $1/2<\theta=(s+\delta)/(2s-1+2\delta)<s/(2s-1)$. Divide the two respective minima by $(P/H)^\theta$. They decay geometrically on either side of $P=H$ and $P=H^{2\sigma}$ respectively. In particular, for $\rho=\min(1-\theta,\theta-1/2,s/(2s-1)-\theta)>0$,

$$
        I/H\ll(P/H)^\theta
          \sum_{T\in\{H,H^{2\sigma}\}}2^{-\rho|\log_2(P/T)|}.
$$

To obtain strong type, order nonnegative finitely supported functions by decreasing values and take blocks of ranks $2^i$ through $2^{i+1}-1$, padding with zeros. Let $f_i,g_j$ be their block maxima. The preceding block dominates the next maximum, so $\|(2^{i\theta}f_i)_i\|_{p_*}\ll\|f\|_{p_*}$ and similarly for $g$. For a pair of blocks $P=2^{i+j}$. At fixed $i+j$ sum by Cauchy-Schwarz, using $p_*<2$ to bound the two sequence norms in $\ell^2$. The geometric factors are summable in $i+j$ uniformly in their centers. Positivity, duality and density yield

$$
             \|A_H f\|_{p_*'}\ll H^{-1/p_*}\|f\|_{p_*}.
$$

Interpolation with the elementary $\ell^1$ to $\ell^\infty$ bound gives the conjugate line segment $1\le p\le p_*$.

## Interpolation, subsets and fractional summation

Apply the walk argument on each good interval separately, with the same denominator $H$. Each singleton contributes at most $H^{-1}$ to the operator norm. Summing over the bounded number of intervals yields the asserted endpoint. In the $(1/p,1/q)$ triangle interpolate that point with the vertices $(0,0),(1,0),(1,1)$, using the elementary bounds $1,d/H,1$ there, since a nonconstant coordinate takes any value at most $d$ times. On each of the three resulting triangles the interpolated exponent equals the corresponding minimum in the theorem.

For $\mathcal X\subseteq\{1,\ldots,H\}$ of size $M\ge H^\beta$ with $1-\delta/(s-1)<\beta\le1$, put

$$
           \delta_\beta=s-1-(s-1-\delta)/\beta>0 .
$$

The average over $\mathcal X$ with denominator $M$ satisfies the same estimate with $M$ in place of $H$ and $s+\delta_\beta$ in place of $\sigma$. Indeed $H^{s-1-\delta}\le M^{s-1-\delta_\beta}$, and every interval uses at most $M$ steps. The constant may depend on $\beta$.

For $0<\lambda<1$ define

$$
               I_\lambda^\gamma f(x)=\sum_{n\ge1} n^{-\lambda} f(x-\gamma(n)).
$$

It maps $\ell^p$ boundedly to $\ell^q$ provided

$$
       1/p>1-\lambda,\qquad 1/q<\lambda,\qquad
                         1/p-1/q\ge (1-\lambda)/\sigma .
$$

Indeed the counting proof has a strict margin, so in the averaging estimate one may use a slightly larger $\delta'$ for these fixed parameters. All three decay exponents are then strictly larger than $1-\lambda$. Apply the bound to absolute values on successive dyadic intervals and sum the resulting geometric series. Equality in the last condition uses the margin at the stated $\sigma$ only.

## Moments and the role of fixed coefficients

Expand a moment on one good interval by orthogonality, taking absolute values of the coefficients. Count tuples by partitions into equality blocks of the parameters, adding the signs within each block. A zero-weight block uses at least two positions and has at most $H$ choices. If $b$ blocks have zero weight and $v$ have nonzero weight then $2b+v\le2s$. When $v\ge2$ the distinct-node estimate bounds the remaining choices by $O(H^{\lfloor v/2\rfloor-\delta})$. At $v=1$ the value is determined if it exists by injectivity. The term with $v=0$ is $O(H^s)$. These bounds give the asserted uniform moment estimate on each piece and hence on their union by the $L^{2s}$ triangle inequality. Singletons are harmless.

For a fixed curve only $O_\gamma(1)$ positive integers precede the final good interval. To bound a distinct-node count on the entire positive box, fix all labels in that exceptional set. Apply the interval estimate to the remaining labels when at least two remain. With at most one remaining there are boundedly many choices since a coordinate polynomial is nonconstant. This preserves the exponent for the full box with constants depending on the curve.

For fixed coefficients the leading partitions for the weighted problem are as follows. At even size and zero right side count perfect pairings of opposite weights. At odd size choose one singleton position $i$ and one parameter $x$ with $a_i\gamma(x)=\mathbf h$, pairing all remaining weights oppositely. Count all such choices even when $\mathbf h=0$. At zero right side also include one triple of total weight zero with the rest paired oppositely for odd size. Each partition contributes $H^{\lfloor n/2\rfloor}$ to leading order, with all parameters on separate blocks required distinct. Removing the forbidden coincidences costs a lower power. Indeed a partition with $b$ zero blocks and $v\ge2$ active blocks has cost $O(H^{b+\lfloor v/2\rfloor-\delta})$, and a single active block has boundedly many values. Only $b=\lfloor n/2\rfloor$ remains for the listed leading cases. For the balanced unit signs there are $s!$ leading pairings, giving the claimed main term.

Uniformity in coefficient height cannot be added to this fixed-curve main term. Take the coordinates $(2x-H-1)^{2j}$ for $1\le j\le r$. The curve satisfies independence, yet the values at $x$ and $H+1-x$ coincide. This gives order $H$ distinct-node solutions already for the difference of two values. For the balanced $2s$-th moment one can choose $s$ inputs with distinct reflection orbits and independently reflect each one on the other side, then permute. This gives at least $2^s s! H^s+O_s(H^{s-1})$ solutions. It is consistent with the uniform upper bound.

## Checking the exponents

Run the following from the code directory with Python 3 and assertions enabled.

```
python -B dimension-costs.py
```

The program tests the low-dimensional estimates, enumerates the two degree lists with four distinct positive degrees and product below 36, checks the four-block interpolation formula at sample values and computes six examples of the growing-range criterion. It uses integer comparisons of powers to round inverse roots upward. The control of arbitrary dimensions, the intersection argument and the determinant bounds require the proofs above.
