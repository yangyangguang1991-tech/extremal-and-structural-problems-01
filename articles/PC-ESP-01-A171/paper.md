# Five alternating steps on polynomial curves in the plane

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A171

Let $\gamma=(P_1,\ldots,P_r)$ have integer polynomial coordinates of degrees at most $d$ with $1,P_1,\ldots,P_r$ independent over $\mathbb Q$. The coefficients may vary with the integer $H\ge2$. For finitely supported functions on $\mathbb Z^r$ put

$$
             A_H^\gamma f(x)=H^{-1}\sum_{n=1}^H f(x-\gamma(n)).
$$

Take $r=2$, $s=3$ and $\delta=1/20$. Assume that the distinct positive degrees after rational row reduction have product at least four, excluding $(1,2)$ and $(1,3)$. The endpoint is $p_*=102/61$. For higher dimensions compare the [companion note PC-ESP-01-A169](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A169/paper.md).

**Averaging theorem.** Write $\sigma=s+\delta$ and $p_*=2-1/\sigma$. For $1\le p\le q\le\infty$ we have

$$
 \|A_H^\gamma f\|_q\ll_{r,d,s,\delta}
       H^{-\min\{1/p,\ 1-1/q,\ \sigma(1/p-1/q)\}}\|f\|_p .
$$

In particular the estimate at $p=p_*$ and $q=p_*'$ is strong type, with no extra power of $H$. A point mass and duality show optimality of the exponent where either of the first two terms is minimal. A translate of the parameter interval gives the same bounds by changing the polynomial coefficients.

## Prior results and scope

[Dendrinos, Hughes and Vitturi, Conjecture 1](https://arxiv.org/pdf/2012.06247#page=1) propose a three-term estimate with the sum of the separated degrees as the scale. Here $\sigma$ replaces that sum, leaving a gap in the third region. They adapt [Christ](https://doi.org/10.1155/S1073792898000610)'s method of refinements to discrete curves. [Kim, Theorem 1.1](https://arxiv.org/pdf/1106.0203#page=2), relates alternating counts allowing repeated labels to fractional integrals. [Hughes](https://arxiv.org/pdf/2201.11468#page=2) studies finite-type curves and subsets of parameters. Glidewell ([Theorem 1.1](https://arxiv.org/pdf/2611.23137#page=1) and [Theorem 1.3](https://arxiv.org/pdf/2611.23137#page=2)) treats the consecutive moment curve. In dimension two his odd system also has five terms. His planar curve has degrees one and two, outside the range considered here. We require distinct labels and obtain a strict saving for these tuples. None of the estimates below requires identifying an optimal endpoint for a general curve.

## Good parameter intervals

Use rational row operations to put the coordinates of the polynomial map $\gamma$ in strictly increasing positive degrees $e_1<\cdots<e_r$ and clear denominators. Subtract constants, modifying the right side of each equation as needed. These operations only test equality and need not preserve the ambient lattice bijectively. Write $P_j$ for the resulting polynomials, $D=\prod_j e_j$.

Split the real line at the roots of the Wronskians of all initial segments of the two lists

$$
               P_1',\ldots,P_r',\qquad P_2'',\ldots,P_r'' .
$$

The number of resulting intervals and singleton points is bounded in terms of the degree bound and $r$. The Wronskians are nonzero polynomials since their leading coefficients are products of leading coefficients times Vandermonde determinants on distinct degrees, using the falling factorial basis.

On each open interval every initial segment of length $j$ has invertible evaluation matrix at any $j$ distinct nodes there. Indeed its nonzero combinations have at most $j-1$ distinct zeros. Divide by the first member $f_1$, which never vanishes, differentiate and apply Rolle's theorem inductively. The Wronskian of the first $i$ functions $(f_j/f_1)'$ for $2\le j\le i+1$ is the old Wronskian of length $i+1$ divided by $f_1^{i+1}$ by triangular elimination. If the derivative vanishes identically the assertion is immediate. The real evaluation determinants remain nonzero over $\mathbb C$. On each such interval $P_1$ is strictly monotone, so the original map is injective. For distinct positive monomials the entire positive axis works, by Descartes' rule.

## The five-step equation

Write $a=e_1$, $b=e_2$, $D=ab$. In the good-interval construction also split at every zero of a nonzero $P_j''$, and, if $a\ge2$, at the zeros of the Wronskian of $P_1'',P_2''$. For every right side, count distinct integer nodes $z_i$ in one good open interval with $1\le z_i\le H$ satisfying

$$
       \sum_{i=1}^5\epsilon_i\gamma(z_i)=\mathbf h,\qquad
                        \epsilon_i=(-1)^{i+1}.
$$

We will bound the count by $O_d(H^{2-\delta'})$ for some $\delta'>1/20$. Call these nodes, as a tuple, a selected point. The signs have sum one. We do not assert such a bound for arbitrary weights.

## Integral points with logarithmic losses

Work in the chart $[1:x]\in\mathbb P^N$, $x\in\mathbb Z^N$, $\|x\|_\infty\le H$. Use projective degrees and reduced components over $\mathbb Q$ at each cut. Write $L=\log(2H)$. All exponents of $L$ below can depend on the fixed ambient dimension and fixed thresholds. The constants are independent of coefficient heights.

**A cut for small degrees.** For an integral variety of dimension $s\ge1$ and degree $d\le L^B$, with $B$ fixed, its points lie on a rational form not containing the variety, of degree at most

$$
                     K=H^{d^{-1/s}}L^{O(1)} .
$$

We may take $K$ integral and at least $L^B$. Use $1$ for no points. For $s=N$ take $\prod_{j\in\mathbb Z,\,|j|\le H}(X_1-jX_0)$ since $d=1$. To project to a hypersurface while preserving the affine chart, at each step from $\mathbb P^n$ with $n\ge s+2$ choose a center at infinity. Avoid the variety at infinity and, from one smooth affine point of each geometric component belonging to no other component, avoid all tangent and secant directions to the variety, including limits. These bad directions have dimension at most $s$ in $\mathbb P^{n-1}$ and total degree $O_N(d^2)$ by linear projection from the chosen points. Each corresponding outside center gives a finite projection since the hyperplane bundle pulls back to an ample bundle. Above each chosen point's image there is a unique reduced point, giving generic degree one on each component with distinct images. Indeed the finite direct image is locally generated there by the unit by Nakayama's lemma. This preserves degree.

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

## Planes and exceptional surfaces

Use the preceding geometric description with $n=5$, $r=2$, $a_i=\epsilon_i$. The original projective threefold $X$ is also geometrically integral, since its rank-defect locus has dimension at most one and the same complete-intersection argument applies.

Suppose an affine plane through a selected point is parametrized by $z_i+v_i(t)$ with linear forms on $\mathbb C^2$ spanning its dual. Group the nonzero forms by direction, writing $v_i=c_i L$ in each group. The highest power gives the binary identity $\sum_i\epsilon_i v_i^b=0$. If every group coefficient $\sum\epsilon_i c_i^b$ is zero, there are exactly two groups, each of size at least two and at least one of size two. In the direction killing the other group the derivative equations contradict independence of the two columns at that pair.

Otherwise the distinct powers $L^b$ admit a nontrivial dependence. By the Vandermonde determinant this needs at least $b+2$ directions. Since $D\ge4$, only $(a,b)=(2,3)$ with all five directions distinct can remain. Here the map

$$
                     u\longmapsto\sum_i\epsilon_i u_i v_i^2
$$

has rank three. By differentiating the cubic identity its kernel contains the two-dimensional space of all $(v_i(t))_i$ and so equals it. The quadratic identity puts the all-ones vector in this space. Evaluating the cubic at the corresponding parameter gives $\sum_i\epsilon_i=0$, a contradiction.

Consequently any proper closed subset of $X$ of uniformly bounded degree costs at most $O_d(H^{3/2}(\log(2H))^{O_d(1)})$ at selected points. A surface component meeting the selected set has degree $e\ge2$ by the plane exclusion. If it splits geometrically, its rational points lie on intersections of distinct conjugates, of bounded degree and dimension at most one. For a geometrically integral surface use parallel hyperplanes $Ax=t$. Bertini gives a geometrically integral curve of degree $e$ for a general pair $(A,t)$. The bad pairs are contained in the zero set of a nonzero polynomial of bounded degree by elimination in the bounded family, as in the grid argument above. Choose a bounded integer row $A$ for which this polynomial is nonzero as a polynomial in $t$ and $Ax$ is nonconstant on the surface. Only boundedly many levels fail. Each of those costs $O_d(H)$ by a proper hyperplane cut and projection. On the other $O_d(H)$ integer levels the small-degree cut and Bezout cost $H^{1/e}$ times a power of the logarithm per curve. This gives the asserted exponent. Here and below the bounded exceptional sets can be defined over the rationals since the data and the full incidences are rational. Components of dimension one or zero obey the same bound by projection.

## Products of degrees at least five

The tangent space $U$ has dimension three. If $a\ge2$, use both second derivatives in the radical calculation. The good interval guarantees at most one zero of any nonzero combination and the radical has dimension at most two. Thus the two quadrics on $U$ are independent. A curve of actual line directions in $\mathbb P(U)$ would give a common irreducible factor, necessarily linear. All directions on this projective line are actual directions by closedness, giving a forbidden plane.

When $a=1$ normalize the linear equation to $\sum\epsilon_i z_i=h$. In its affine four-space the threefold is a hypersurface. The surface at infinity in $\mathbb P^3$ is

$$
                  \sum_i\epsilon_i v_i=0,\qquad
                  \sum_i\epsilon_i v_i^b=0 .
$$

It has only finitely many singular points since a rank defect forces all $v_i^{b-1}$ equal. It is geometrically integral since otherwise a repeated component or intersection of components would give singularities of positive dimension.

Suppose that infinitely many lines pass through some selected point. The nonzero second fundamental form there must be nondegenerate. Otherwise its zero set consists of one or two lines and one would consist of actual directions. Thus the full smooth conic is present, so the plane section of the surface at infinity by $\mathbb P(U)$ is not geometrically integral since $b>2$.

On the smooth affine locus map a point to its plane of tangent directions in the space at infinity. At the specified point the differential has rank three, since in affine coordinates differentiating the gradient modulo its own span gives precisely the Hessian on the tangent space. Hence the map is dominant. Bertini gives geometric integrality of a general plane section of the surface at infinity. The preimage of bad planes therefore has closure of dimension at most two, with bounded degree. For example on each plane chart the factorization loci for the restricted homogeneous form are images of products of projective spaces under multiplication. Substitute the gradient in defining equations and take the closure on the smooth charts. If there are no such points we need no exceptional set.

Outside the exceptional set, if any, there are only finitely many actual directions, uniformly bounded by the degree of the defining conditions. Choose one hyperplane through the point avoiding these directions. The preceding section argument gives a geometrically integral surface of degree $D$ with no line through the selected point. The bounded grid of hyperplanes costs $O_d(H)$ levels. The remaining exponent is at most

$$
             \max(2/\sqrt D,\ 1/2+1/\sqrt D)
                         \le 1/2+1/\sqrt 5 < 0.948.
$$

This proves the required saving after absorption of logarithms.

## The quartic threefold

It remains to take $a=1$, $b=4$. Write $P=P_2$. The surface at infinity is smooth. Indeed any singular point would have coordinates proportional to cube roots of unity with signed sum zero. The three signed multiplicities would have to be equal, whereas their sum is one.

There are also only finitely many affine singularities. Each must satisfy $P'(z_i)=\lambda$ for all $i$. On a positive-dimensional family $\lambda$ would be nonconstant since every fiber is finite. Take a sequence with $|\lambda|$ tending to infinity, possible since the image contains a nonempty Zariski open set. After division by a common cube root of $\lambda/(4\operatorname{lc}(P))$, the coordinates are bounded and on a subsequence tend to cube roots of unity. The linear equation gives the same contradiction.

If the union of lines covers $X$, some irreducible family of lines dominates it. If the general line misses all singularities, vary it over a smooth open subset of the parameter family. The evaluation map is generically submersive in characteristic zero. Infinitesimal variations provide global sections of the normal bundle of a general line $L$ spanning its generic fiber. Their exterior product gives $\deg\det N_{L/X}\ge0$. This would imply $-K_X\cdot L\ge2$, whereas adjunction for a quartic in $\mathbb P^4$ gives one. Thus a general line meets a singularity. Finiteness and irreducibility give one common singular point. The union of these lines is then a cone with that vertex, equal to $X$ after closure.

If $X$ is not a cone, the union of lines is a proper closed subset of bounded degree by the incidence on the Grassmannian and projective elimination. Outside it every integral surface through a selected point has degree at least three. A geometrically integral surface of degree two spans a three-space by the degree bound for nondegenerate varieties and is swept out by lines through all its points. A geometrically reducible one of degree two consists of planes. Using lower bounds $4,3,2$ in dimensions $3,2,1$ gives exponent at most $3\cdot4^{-1/3}<1.890$.

## Primitive directions on the cone

In the cone case the vertex $w$ is affine by smoothness at infinity. Its multiplicity four gives

$$
             \sum_i\epsilon_i P'''(w_i)v_i^3=0
                     \qquad\text{whenever }\sum_i\epsilon_i v_i=0.
$$

Eliminate $v_5$. Mixed terms force $P'''(w_5)=0$ and the pure terms then force all $P'''(w_i)=0$. The derivative is linear, so all $w_i=h$. When there is a selected point, $h$ is an integer of absolute value at most $5H$. Hence $v=z-w$ is nonzero of height at most $6H$. Its projective direction lies on the fixed quartic surface at infinity and on no line of that surface. Such a line would span a forbidden plane with the vertex.

For projective height at most $T\ge3$, use [Castryck, Cluckers, Dittmann and Nguyen, Theorem 3.1.1](https://arxiv.org/pdf/1904.13109#page=9) on this fixed surface in $\mathbb P^3$. With a coordinate eliminated, heights cannot increase. We get a proper cut of degree at most $K=T^{3/4}(\log(2T))^{O(1)}$, with curve components of total degree at most $4K$. For each geometrically integral curve of degree $e\ge2$ the bound of [Binyamini, Cluckers and Kato, Theorem 1](https://arxiv.org/pdf/2401.03982#page=2) is

$$
                        O(e^2 T^{2/e}(\log T)^{12}).
$$

The components of degrees two through eight cost $O(KT(\log T)^{12})$ in total. For larger degrees use $T^{2/e}\le T^{1/4}$ and sum the squares of the degrees to get $O(K^2T^{1/4}(\log T)^{12})$. Rational points on a component not defined over $\mathbb Q$ belong to its intersection with a distinct conjugate, costing $O(K^2)$ overall by Bezout. This gives exponent $7/4$ up to logarithms.

At primitive height between $T$ and $2T$ a direction has $O(H/T)$ signed integer multiples to consider. Summing the geometric series, including the finitely many small directions, proves the same exponent in $H$ up to logarithms. All cases therefore permit, for example, $\delta'=51/1000$ after absorbing the logarithms. This proves the distinct-label estimate.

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

Apply the walk argument on each good interval separately, with the same denominator $H$. Each singleton contributes at most $H^{-1}$ to the operator norm. Summing over the bounded number of intervals yields the asserted endpoint. In the $(1/p,1/q)$ triangle interpolate that point with the vertices $(0,0),(1,0),(1,1)$, using the bounds $1,d/H,1$ there. A nonconstant coordinate assumes each value at most $d$ times. On each of the three resulting triangles the interpolated exponent equals the corresponding minimum in the theorem.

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

## Finite checks

Run the following from the code directory with Python 3 and assertions enabled.

```
python -B five-moments.py
```

The program tests the fourth-difference identity by direct enumeration through height 12 and by grouping powers through height 42. The total at 42 is 842. It also counts primitive signed quartic directions associated with the planar five-step calculation. These are finite checks only.
