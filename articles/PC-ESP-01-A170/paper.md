# Three polynomial coordinates and the extra term for five weighted moments

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A170

Let $\gamma=(P_1,\ldots,P_r)$ have integer polynomial coordinates of degrees at most $d$ with $1,P_1,\ldots,P_r$ independent over $\mathbb Q$. The coefficients may vary with the integer $H\ge2$. For finitely supported functions on $\mathbb Z^r$ put

$$
             A_H^\gamma f(x)=H^{-1}\sum_{n=1}^H f(x-\gamma(n)).
$$

Take $r=3$, $s=4$, $\delta=1/20$. The conjugate endpoint is $p_*=142/81$. We prove a uniform estimate for the odd walk and account for extra main terms in a related weighted five-variable count. The latter include a complete classification for the fourth-difference weights. Compare the higher-dimensional [companion note PC-ESP-01-A169](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A169/paper.md).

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

We consider $2\le n\le8$. The sole possible exception to that distinct-node saving is at $n=5$ with separated degrees one through three, zero total weight and zero right side.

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

## A restriction on linear spaces

The following interpolation observation is useful. If at most seven distinct projective points admit a dependence of their degree-$d'$ Veronese images with every coefficient nonzero, where $d'\ge3$, the points are collinear. If a line contains at least five and there is an outside point, one hyperplane through the line and at most one further hyperplane separate that point from the others. Otherwise, fix a point and group the others by the lines through it. Each group has size at most three. Arrange the groups consecutively in at most six slots, pad with blanks, then pair slots $i$ and $i+3$. Each pair of actual points lies on a hyperplane avoiding the fixed point. Singletons can be separated too. Taking products and padding to degree $d'$ gives a form isolating the fixed point, a contradiction. In projective dimension one the collinearity conclusion is immediate. At least $d'+2$ points are needed for a dependence, since $d'$ hyperplanes can separate any one of at most $d'+1$ points.

Write an affine $k$-plane through the assigned point as $z_i+v_i(t)$, $t\in\mathbb C^k$, where the linear forms $v_i$ span the dual parameter space. Discard zero slopes and group the others by their projective directions, writing $v_i=c_i L$ within a group. With $d'$ the largest degree, a group cancels at top degree if $\sum a_i c_i^{d'}=0$. Such a group has size at least two. Any remaining groups furnish a dependence of the indicated powers by comparing leading terms. A group of two whose direction is independent of all other directions is impossible. Choose a parameter vector exciting just this group and differentiate. The two corresponding derivative columns would be dependent.

For seven nodes a three-plane is impossible. If all groups cancel there must be three independent groups and one has size two. Otherwise the noncanceling groups have at least five directions, all on a projective line, spanning just two vector dimensions. To reach three dimensions would require a single additional canceling group of two, again impossible.

For five nodes a two-plane whose groups all cancel is excluded in the same way. Otherwise $d'=3$ and the five directions are distinct with no zero slope. The three polynomials reduce by triangular operations to $x,x^2,x^3$ after constants are removed. Thus $\sum a_i v_i^{\otimes e}=0$ for $e=1,2,3$. If $\sum a_i\ne0$, add the zero slope with weight $-\sum a_i$. All moments through degree three including the constant then vanish. Homogenizing the affine slope points gives a cubic Veronese relation on six points, which cannot be collinear since they include zero and span a plane. Hence $\sum a_i=0$.

The degree-two term in the cubic equation now gives $\sum a_i z_i v_i^{\otimes2}=0$. The map $b\mapsto\sum a_i b_i v_i^{\otimes2}$ has rank three by the distinct projective directions. Its two-dimensional kernel contains the space of vectors $(v_i(t))_i$ by the leading cubic identity. Thus $z$ belongs to this space as well. The plane passes through zero and the original right side is zero, including the case with constant terms since the weights sum to zero.

## A global cut in bounded degree

Work in fixed $\mathbb P^N$ and count points $[1:x]$ with integral coordinates of absolute value at most $H\ge2$. Use projective degrees, take reduced components over $\mathbb Q$ at each cut and call a component isolated if it is a maximal irreducible subset of the zero locus. Intersections with other components are allowed. The following estimates are uniform in the coefficients. The small positive $\eta$ can be chosen after all dimensions are fixed.

**Bounded degree.** If an integral variety $V$ has bounded degree $d$ and dimension $s\ge1$, all its points under consideration lie on one rational form of degree

$$
                     O_{N,d,\eta}(H^{d^{-1/s}+\eta})
$$

which does not vanish identically on $V$. Use $1$ if no points occur. If $s=N$, take $\prod_{j\in\mathbb Z,\,|j|\le H}(X_1-jX_0)$ since $d=1$. Otherwise project linearly onto $\mathbb P^{s+1}$ retaining the first coordinate. A general projection misses $V$ at its center and is finite, since the hyperplane bundle pulls back to an ample bundle. It is generically one-to-one. Indeed for distinct affine points, equality of projected coordinates imposes $s+1$ linear conditions on the matrix. Thus the double locus for a general matrix has dimension at most $s-1$, also after extension of scalars. In characteristic zero this preserves the degree. For bounded degree choose the matrix from a fixed integer grid. Here and below we use that conditions of fixed algebraic complexity on bounded-degree varieties are constructible in a finite type family, using Chow parameters or equations and elimination. A dense good locus contains an open set whose complement is contained in a hypersurface of bounded degree, uniformly in the parameters. One can see uniformity by writing the good condition as a fixed finite union of locally closed conditions before specialization. A dense piece after specialization has no nontrivial equalities, and multiplying its inequations suffices. A nonzero polynomial cannot vanish on a product grid longer in each coordinate than its degree.

Apply [Castryck, Cluckers, Dittmann and Nguyen, Proposition 4.2.1](https://arxiv.org/pdf/1904.13109#page=17) to the primitive irreducible affine equation of the projected hypersurface at height $O_{N,d}(H)$. In their estimate the leading coefficient norm $u\ge1$ occurs in a term bounded for fixed $d,s$ by a constant times $(\log u+1+\log H)/u^{1/(s d^{1+1/s})}$. Homogenize and pull back. For a curve this gives $O_{N,d,\eta}(H^{1/d+\eta})$ points by Bezout. A bounded-degree variety can itself be defined set-theoretically by equations of bounded degree. For each outside point take a linear projection to a hypersurface separating that point, then take a basis of the equations so obtained, degree by degree.

## Counting on a surface

Let $V$ be a geometrically integral surface over $\mathbb Q$ of bounded degree $d$. Suppose every geometrically integral curve through a point counted on it has degree at least $l$. Put $b_d=d^{-1/2}$. Up to an arbitrarily small exponent loss the number of points is bounded by the power of $H$ with exponent

$$
                       \max\{2b_d,\ b_d+1/l\}.
$$

Indeed the preceding cut and Bezout give a union of curves of total degree $O(H^{b_d+\eta})$. At bounded degree $e$ the curve estimate above suffices on each integral component meeting the selected points. For degrees $e>2/\eta$ use [Binyamini, Cluckers and Kato, Theorem 1](https://arxiv.org/pdf/2401.03982#page=2) on the projective closure, which gives

$$
                O_N(e^2 H^{2/e}(\log H)^{12})
$$

over $\mathbb Q$ for $H>2$. The projective height on this chart is at most $H$. The sum of squared degrees is at most the square of their sum. Thus these terms cost at most $O(H^{2b_d+3\eta}(\log H)^{12})$. Let $\eta$ be sufficiently small. If an integral curve splits geometrically, rational points belong to the intersections of distinct conjugate components, also bounded by the sum of pairwise degree products. An integral surface of bounded degree that splits geometrically can similarly be treated by its lower-dimensional intersections using the curve bound there.

## Counts away from the five-node exception

For $2\le n\le4$ fix all but $\min(n,3)$ variables. The independent Jacobian columns give isolated solutions of bounded number by Bezout. At five nodes outside the exceptional case the true line directions form a proper closed subset of the projective tangent line. Otherwise the whole affine tangent plane would lie on the system. One general hyperplane avoids these directions and gives a curve smooth at the point. Its component has degree at least two, so the exponent is at most $1+1/2$.

At six nodes choose $g$ vanishing at one specified node. The radical bound gives dimension at most two in a three-dimensional space. Thus one quadratic constraint is nontrivial. Two general linear equations give a curve with no line through the point and total exponent at most $2+1/2$.

At seven nodes the two quadrics on a four-dimensional tangent space are independent since each nonzero combination has radical dimension at most three. If the true direction set in the projective three-space had a surface component, its irreducible equation would divide both quadrics. Their independence forces the common factor to be linear. A whole projective plane of true directions would give an affine three-plane, already excluded. Thus two general hyperplanes avoid all true line directions. The resulting surface has at most isolated singularities and degree $D\ge6$, with the integral and smoothness properties established above. The surface estimate gives a total exponent at most $2+1/2+1/\sqrt6<2.909$.

At eight nodes three general hyperplanes leave a smooth surface without a line through the assigned point by the tangent quadrics calculation. The corresponding exponent is at most $3+1/2+1/\sqrt6<3.909$. All these bounds permit an arbitrarily small loss. In particular the odd walk of length seven always has a strict margin over the required saving. The true directions used above are defined by setting each coefficient along the proposed line equal to zero, so the same bounded grids apply.

## The additional main term at five nodes

Suppose $d'=3$, $n=5$, $\sum_i a_i=0$ and $\mathbf h=0$. This reduces to vanishing moments of orders zero through three, even in the presence of constant terms. Write $\mathcal V(a)$ for the ordered primitive lists of five distinct nonnegative integers $v_i$ with minimum zero, greatest common divisor one and these weighted moments zero. There are at most 120 lists. Choose the positions of the minimum and maximum, normalize them to zero and one, and solve for the other three. The ordinary Vandermonde determinant gives independent derivatives at every distinct solution. Bezout bounds the count by six per choice of endpoints and a rational normalized list has just one primitive representative.

All distinct positive solutions are uniquely $z_i=x+yv_i$ with positive integers $x,y$. Translation and dilation preserve the identities in both directions by the zeroth through third moments. For $M_v=\max_i v_i$ the number for one pattern is

$$
                   \sum_{y\ge1}(H-M_v y)_+=H^2/(2M_v)+O(H)
$$

by monotone integral comparison, uniformly in $M_v$. The extra coefficient of $H^2$ is therefore $\sum_{v\in\mathcal V(a)}1/(2M_v)$ and the count on any one interval is $O(H^2)$.

**An exact example.** For the fourth-difference weights $(1,-4,6,-4,1)$ an arithmetic progression works by the elementary finite-difference identity. Conversely translate the position of weight six to zero. Write $A,B$ for the two positions of weight one and $C,D'$ for those of weight minus four, meaning their translated values. Put $S=C+D'$ and $Q=CD'$. The first two equations give $A+B=4S$ and $AB=6S^2+4Q$. The third reduces to $S(S^2+3Q)=0$. If $S\ne0$, the discriminant of the polynomial with roots $C,D'$ is $7S^2/3$, impossible over the rationals. Thus $S=0$, $A=-B$, $C=-D'$ and $A=\pm2C$.

It follows that either all values coincide or the five values form an arithmetic progression, with the endpoints and inner pair separately exchangeable. The exact number of ordered solutions in the box, including repetitions, is

$$
                     H+4\sum_{y\ge1}(H-4y)_+ .
$$

The additional leading coefficient is $1/2$. This calculation concerns the converse and multiplicities of the familiar arithmetic-progression construction.

**Effect on partitions.** In the fixed-curve expansion below, whenever there are five active blocks in the exceptional case, use exponent two instead of $2-\delta$. With $b$ zero blocks this can affect the leading power only at $n=5$ or $7$, with the five active positions all singletons and the remaining positions paired oppositely. Indeed $2b+5\le n\le8$ and $b+2=\lfloor n/2\rfloor$ forces exactly these possibilities. For each such choice add the displayed primitive-list coefficient for the five selected weights if they sum to zero and the original right side is zero. Excluding their five values from a free opposite pair changes only a lower-order term. For the balanced eight-variable moment, $b+2\le3$, so no new main term is present.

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

## Moments and the role of fixed coefficients

Expand a moment on one good interval by orthogonality, taking absolute values of the coefficients. Count tuples by partitions into equality blocks of the parameters, adding the signs within each block. A zero-weight block uses at least two positions and has at most $H$ choices. If $b$ blocks have zero weight and $v$ have nonzero weight then $2b+v\le2s$. Except in the five-node case just analyzed, when $v\ge2$ the distinct-node estimate bounds the remaining choices by $O(H^{\lfloor v/2\rfloor-\delta})$. At $v=1$ the value is determined if it exists by injectivity. The term with $v=0$ is $O(H^s)$. These bounds give the asserted uniform moment estimate on each piece and hence on their union by the $L^{2s}$ triangle inequality. Singletons are harmless.

For a fixed curve only $O_\gamma(1)$ positive integers precede the final good interval. To bound a distinct-node count on the entire positive box, fix all labels in that exceptional set. Apply the interval estimate to the remaining labels when at least two remain. With at most one remaining there are boundedly many choices since a coordinate polynomial is nonconstant. If exactly five remaining labels encounter the exception after fixing some labels, their cost is at most $O(H^2)$, sufficient at the original size of at least six. At size five the stated exception is retained. This gives the required estimates with constants depending on the fixed curve.

With the five-node correction above, the other leading partitions for the weighted problem are as follows. At even size and zero right side count perfect pairings of opposite weights. At odd size choose one singleton position $i$ and one parameter $x$ with $a_i\gamma(x)=\mathbf h$, pairing all remaining weights oppositely. Count all such choices even when $\mathbf h=0$. At zero right side also include one triple of total weight zero with the rest paired oppositely for odd size. Each partition contributes $H^{\lfloor n/2\rfloor}$ to leading order, with all parameters on separate blocks required distinct. Removing the forbidden coincidences costs a lower power. Outside that correction, a partition with $b$ zero blocks and $v\ge2$ active blocks has cost $O(H^{b+\lfloor v/2\rfloor-\delta})$, and a single active block has boundedly many values. Only $b=\lfloor n/2\rfloor$ remains for the listed leading cases. For the balanced unit signs there are $s!$ leading pairings, giving the claimed main term.

Uniformity in coefficient height cannot be added to this fixed-curve main term. Take the coordinates $(2x-H-1)^{2j}$ for $1\le j\le r$. The curve satisfies independence, yet the values at $x$ and $H+1-x$ coincide. This gives order $H$ distinct-node solutions already for the difference of two values. For the balanced $2s$-th moment one can choose $s$ inputs with distinct reflection orbits and independently reflect each one on the other side, then permute. This gives at least $2^s s! H^s+O_s(H^{s-1})$ solutions. It is consistent with the uniform upper bound.

## Finite checks

Run the following from the code directory with Python 3 and assertions enabled.

```
python -B five-moments.py
```

The program tests the fourth-difference identity by direct enumeration through height 12 and by grouping powers through height 42. The total at 42 is 842. It also counts primitive signed quartic directions associated with the planar five-step calculation. These are finite checks only.
