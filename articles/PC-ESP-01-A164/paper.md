# Threefold sections for equal power sums with two more terms than equations

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A164

Let $E$ consist of $r$ distinct positive integers, $D=\prod_{e\in E} e$, and let $k=r+t$. Write $U_{k,E}(H)$ for the number of ordered integer solutions of

$$
        \sum_{i=1}^k x_i^e=\sum_{i=1}^k y_i^e\quad(e\in E),\qquad
                         1\le x_i,y_i\le H
$$

with different multisets on the two sides. Equal multisets contribute $k!\lfloor H\rfloor^k+O_k(H^{k-1})$ since lists with repetitions cost one free coordinate. All parameters are fixed before $H$ tends to infinity.

**Theorem.** Suppose $t=2$ and $r\ge5$. Put $a=D^{-1/3}$, $b=D^{-1/2}$ and

$$
           \omega=3a+(1-a)(1/3+b).
$$

Then for every $\varepsilon>0$,

$$
          U_{k,E}(H)\ll_{E,\varepsilon}
               H^{k-1+\max(1/2+b,\omega)+\varepsilon}.
$$

Since $D\ge120$, the maximum is less than $0.947$. The full count is therefore $k!\lfloor H\rfloor^k+O_E(H^{k-1/20})$. The proof first cuts a threefold locally, then uses a global integral-point estimate on its surfaces after rescaling. For $r=4$ the numerical argument here does not suffice. See [companion note PC-ESP-01-A011](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A011/paper.md) for that separate case. The direction and surface arguments are shared with [companion note PC-ESP-01-A163](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A163/paper.md).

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

At most one pair cancels, so $u$ is one or two. Use $\ell=r+u-1$ in each case. This leaves dimension $1\le m=n-r-\ell\le u+1\le3$, and always $c+\ell=k-1$.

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

Here we may take $R=3$ in every case, so no line passes through an assigned point on its slice.

## Uniform choice of integer forms

Write the extra equations in the affine chart as $Az'=Az$. Each condition just used is open in $A$ and the initial point on the full rank locus. For instance a defective projective intersection, a defective intersection of tangent quadrics or a line in a given direction is tested by projective incidence and projection. A proper closed exceptional set in the matrix variables is obtained at each point. One can use a fixed bounded integer grid of matrices. Indeed elimination gives a fixed finite union of locally closed descriptions before specialization. Each nonempty bad piece after specialization has a nonzero equality, since otherwise it would be dense. The product of one such equation per piece has bounded degree. A grid longer in each coordinate than that degree cannot be contained in its zero set.

Assign each point to a good matrix. The integer vectors $Az$ take $O_{E,k}(H^\ell)$ values. Only points assigned to a slice need satisfy the stated direction conditions. Other points of that slice need not satisfy them.

## A global cut in bounded degree

Work in fixed $\mathbb P^N$ and count points $[1:x]$ with integral coordinates of absolute value at most $H\ge2$. Use projective degrees, take reduced components over $\mathbb Q$ at each cut and call a component isolated if it is a maximal irreducible subset of the zero locus. Intersections with other components are allowed. The following estimates are uniform in the coefficients. The small positive $\eta$ can be chosen after all dimensions are fixed.

**Bounded degree.** If an integral variety $V$ has bounded degree $d$ and dimension $s\ge1$, all its points under consideration lie on one rational form of degree

$$
                     O_{N,d,\eta}(H^{d^{-1/s}+\eta})
$$

which does not vanish identically on $V$. Ignore components at infinity. Project linearly onto $\mathbb P^{s+1}$ retaining the first coordinate. A general projection misses $V$ at its center and is finite, since the hyperplane bundle pulls back to an ample bundle. It is generically one-to-one. Indeed for distinct affine points, equality of projected coordinates imposes $s+1$ linear conditions on the matrix. Thus the double locus for a general matrix has dimension at most $s-1$, also after extension of scalars. In characteristic zero this preserves the degree. For bounded degree choose the matrix from a fixed integer grid. Here and below we use that conditions of fixed algebraic complexity on bounded-degree varieties are constructible in a finite type family, using Chow parameters or equations and elimination. A dense good locus contains an open set whose complement is contained in a hypersurface of bounded degree, uniformly in the parameters. One can see uniformity by writing the good condition as a fixed finite union of locally closed conditions before specialization. A dense piece after specialization has no nontrivial equalities, and multiplying its inequations suffices. A nonzero polynomial cannot vanish on a product grid longer in each coordinate than its degree.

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

## A local cut with bounded output degrees

For a geometrically integral affine variety of dimension $a\ge1$ and bounded degree $d\ge2$ in fixed ambient dimension $N$, let $\alpha=d^{-1/a}$. Integral points in the box of radius $H$ can be covered by boundedly many proper subvarieties of bounded degree at the original height, together with

$$
                            O(H^{a\alpha+\epsilon})
$$

proper subvarieties of bounded degree on each of which only one residue class modulo a prime $p\ge H^\alpha$ need be counted. On those pieces substitution $z=z_*+p w$ gives a box of radius $O(H^{1-\alpha})$ and extends to a projective linear isomorphism. We recall the determinant argument to specify coefficient uniformity. Constants can depend on $N,d,\epsilon$. Degree one can instead be counted by an independent coordinate projection.

If any polynomial of degree at most $d$ vanishes on all the points but not identically on the variety, take that intersection. Otherwise the space of relations through degree $d$ has a basis of integer polynomials of coefficient size $H^{O_{N,d}(1)}$, by minors of the evaluation matrix. Their differentials have generic rank $N-a$. Indeed choose $a$ general linear coordinates giving a finite projection. Adjoining any one complementary coordinate gives a hypersurface relation of degree at most $d$, with generically nonzero derivative in that coordinate by separability. Together these give the required rank.

Choose $N-a$ basis relations and a Jacobian minor nonzero generically. Its zero set on the variety is handled by direct intersection. Elsewhere the minor at an integral point is a nonzero integer of size $H^{O_{N,d}(1)}$. For a sufficiently small fixed $\xi>0$, take boundedly many distinct primes of size between $H^{\alpha+\xi}$ and twice that quantity, with product exceeding this bound. Each point can be assigned a prime not dividing its minor. At each prime there are $O_{N,d}(p^a)$ possible classes, since fixing the free coordinates leaves isolated simple solutions for the other coordinates by the chosen minor and Bezout over the residue field.

At a class with an integral point take it as center. Increments of the $a$ free coordinates in $p\mathbb Z_p$ determine all other increments by power series with integral coefficients. Solve degree by degree using the invertible minor. The series converge and uniqueness of the lift in this class for given free increments follows from the same minor. Expand an evaluation determinant of $M$ monomials at $M$ such points. Terms using a repeated monomial in the free increments have zero determinant. Thus the valuation is at least the sum of degrees of the first $M$ monomials in $a$ variables, ordered by degree, namely

$$
                \frac a{a+1}(a!)^{1/a}M^{1+1/a}+O_a(M).
$$

One may truncate modulo arbitrarily high powers first. For the columns choose the first $M$ independent monomials on the original variety in order of degree. The sum of their degrees is at most

$$
                \frac a{a+1}(a!/d)^{1/a}M^{1+1/a}+O_{N,d}(M).
$$

Indeed a general linear projection retaining the homogenizing coordinate gives a hypersurface of the same degree. Its filtered coordinate dimensions, bounded below by $d h^a/a!+O_{N,d}(h^{a-1}+1)$ through degree $h$, are lower bounds for those of the variety. Summing the resulting degree thresholds gives the estimate. For the projection, a general center at infinity misses the projective closure, and equality of the images of two distinct affine points imposes $a+1$ independent linear conditions on the matrix, so the map is generically one-to-one in characteristic zero.

The absolute determinant is at most $M!$ times $H$ raised to the latter degree sum. Since $\alpha+\xi>d^{-1/a}$, first choose a sufficiently large fixed $M$ and then take $H$ large. The valuation forces all determinants to vanish. The evaluation kernel gives a proper cut of bounded degree, also if fewer than $M$ points occur. Bezout and $a\xi<\epsilon$ finish the proof. Each irreducible component is considered over $\mathbb C$, so the argument does not require it to be initially defined over $\mathbb Q$.

## The exceptional curves on a threefold

Let $Y$ be a threefold slice. Every integral surface on it has degree divisible by $D$, by integral weak Lefschetz for the smooth projective complete intersection. Indeed its divisor class in $H^2(Y,\mathbb Z)$ is an integral multiple of the hyperplane class, and intersection with the square of that class gives the degree. Compare [Salberger and Wooley, Theorem 2.3](https://www.math.purdue.edu/~twooley/publ/hyperqdb.pdf#page=9). Adjunction gives

$$
                    K_Y=\mathcal O_Y\left(\sum_{e\in E}e-r-4\right),
$$

because $Y$ sits in a linear space of dimension $r+3$. The exponent is positive since $r\ge5$.

The lines and integral conics on $Y$ lie in a closed set $Z$ of bounded degree and dimension at most two. To see this, parameterize maps from $\mathbb P^1$ by tuples of quadratic binary forms with no common zero. These include parameterizations of all integral conics and double covers of lines. Substituting the forms in the equations of $Y$ gives bounded-degree coefficient conditions. The evaluation image has closure of bounded degree by elimination, with the coefficients of $Y$ treated as parameters. This construction is invariant under conjugation over $\mathbb Q$.

If a parameter component dominated $Y$ under evaluation, take its smooth open part. In characteristic zero the differential has full rank at a general pair and the derivative along $\mathbb P^1$ is nonzero. Slice the parameter space locally by transverse hyperplanes through that point to a smooth surface $B$ whose two tangent directions complete the rank. Evaluation on $\mathbb P^1\times B$ is still dominant and generically of full rank. Pullback of a nonzero regular top form on $Y$ would yield a nonzero regular top form there. This is impossible since the canonical bundle restricts to $\mathcal O(-2)$ on every projective-line fiber. Thus $Z$ is proper.

## The threefold count

On $Z$ the surface degrees are at least $D$. No line goes through a selected point. The surface bound with $l=2$ and the bounded-degree curve bound therefore give an exponent at most $1/2+b$, apart from arbitrarily small losses.

For the remaining points apply the local cut with $a$ as the inverse cube root of the degree. Every resulting surface, brought back by the inverse affine change of variables, lies on $Y$, so its degree is at least $D$. At assigned points off $Z$ any curve through such a point has degree at least three. Both properties survive the projective change of coordinates. On these surfaces the exponent in the smaller box is at most $1/3+b$ since $b<1/3$. Lower-dimensional pieces satisfy the same bound. For clarity, irreducible components of a rational cut that are permuted by conjugation can only contribute rational points on their pairwise intersections. These intersections have bounded degree. This reduces to the corresponding curve or point estimates without any uniformity assumption on a field of definition. The determinant cut can be taken rational by the evaluation kernel.

Thus the exponent before restoring the slice count is at most $3a+(1-a)(1/3+b)$, with the direct bounded-degree exceptions at original height costing at most $1/3+b$. For slices of dimensions two and one the exponents are at most $1/2+b$ and $1/D$ respectively. Adding $c+\ell=k-1$ proves the claim. All losses can be chosen sufficiently small since the depth is bounded.

The numerical bound uses $a<202741/10^6$ and $b<91288/10^6$ at $D=120$. Substitution in the increasing expression for $\omega$ gives the rational upper bound $118344522449/125000000000<0.947$.

## Finite checks

In the code directory run Python 3 with assertions enabled.

```
python -B sums-box.py
```

The program weights each nondecreasing list by its number of orderings. It compares the sum of squared moment-class sizes with a separate pair count, distinguishes common entries and tests rational inequalities for the estimates in this group. It checks examples and numerical inequalities only. The geometric assertions and the passage to arbitrarily large boxes use the proof above.
