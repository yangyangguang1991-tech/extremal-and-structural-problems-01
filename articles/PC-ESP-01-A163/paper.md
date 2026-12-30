# Surface sections and paucity for arbitrary sets of positive powers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A163

Let $E$ consist of $r$ distinct positive integers, $D=\prod_{e\in E} e$, and let $k=r+t$. Write $U_{k,E}(H)$ for the number of ordered integer solutions of

$$
        \sum_{i=1}^k x_i^e=\sum_{i=1}^k y_i^e\quad(e\in E),\qquad
                         1\le x_i,y_i\le H
$$

with different multisets on the two sides. Equal multisets contribute $k!\lfloor H\rfloor^k+O_k(H^{k-1})$ since lists with repetitions cost one free coordinate. All parameters are fixed before $H$ tends to infinity.

**Theorem.** If $t=1$, $k\ge3$ and $D>4$, then for every $\varepsilon>0$,

$$
               U_{k,E}(H)\ll_{E,\varepsilon}
                           H^{k-1/2+1/\sqrt D+\varepsilon}.
$$

Combining this with the classical small cases gives a diagonal asymptotic with a power saving for every such list length and exponent set with $t=1$ except $k=3$, $E=\{1,2\}$. Individual small cases have stronger results. The argument counts points on smooth surfaces using one global cut and separates the bounded and unbounded curve degrees. For an independent approach to omission of a single lower power see [companion note PC-ESP-01-A162](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A162/paper.md). The threefold extension in [companion note PC-ESP-01-A164](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A164/paper.md) shares the surface estimate and direction calculation.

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

Here $u=1$, $c=0$ and the only remaining possibilities are $n=2r+1,2r+2$. Use $\ell=r$ in each case, leaving a curve or a surface respectively.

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

For a surface take $R=2$ whenever possible. The only other surface case has $k=3$, $n=6$, $E=\{1,b\}$ with $b\ge5$. Then all multiplicities have absolute value one. For a line $z+\lambda v$, group the six indices by $\alpha_i=v_i/z_i$. The identity

$$
                 \sum_i a_i z_i^b (1+\lambda\alpha_i)^b=0
$$

and the ordinary Vandermonde determinant on the at most six distinct ratios show that each group has signed sum of $b$-th powers zero. No group can have size one or two because the nodes are positive and distinct. Thus there are at most two groups. Their directions lie in a finite union of projective spaces of dimension at most one. Two general linear conditions avoid them. This excludes every line through the assigned point also in this case.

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

Apply [Castryck, Cluckers, Dittmann and Nguyen, Proposition 4.2.1](https://arxiv.org/pdf/1904.13109#page=17) to the primitive irreducible affine equation of the projected hypersurface at height $O_{N,d}(H)$. In their estimate the leading coefficient norm $u\ge1$ occurs in a term bounded for fixed $d,s$ by a constant times $(\log u+1+\log H)/u^{1/(s d^{1+1/s})}$. Homogenize and pull back. For a curve this gives $O_{N,d,\eta}(H^{1/d+\eta})$ points by Bezout. For absolutely irreducible plane curves of fixed degree $d\ge2$ this exponent follows already from [Bombieri and Pila, Theorem 5](https://people.maths.ox.ac.uk/pila/Ovals.pdf#page=17). A bounded-degree variety can itself be defined set-theoretically by equations of bounded degree. For each outside point take a linear projection to a hypersurface separating that point, then take a basis of the equations so obtained, degree by degree.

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

## Total and boundary cases

On the curve slices the exponent is $1/D$ and on the surfaces it is at most $1/2+1/\sqrt D$, since line directions have been excluded and $2/\sqrt D<1/2+1/\sqrt D$. Adding $r=k-1$ for the number of slices proves the assertion.

For $D\le4$ we must have $k=3$ and $E=\{1,b\}$ for $2\le b\le4$.

- For $b=2$ the full count has leading term $18H^3\log H/\pi^2$ by Rogovskaya, as recorded by [Vaughan and Wooley](https://www.math.purdue.edu/~twooley/publ/non.pdf#page=4).
- For $b=3$, [Vaughan and Wooley, Theorem 1.2](https://www.math.purdue.edu/~twooley/publ/non.pdf#page=3) give the order $H^2(\log H)^5$ for the exceptional part.
- For $b=4$ the bound of Greaves recorded by [Tsui and Wooley](https://www.math.purdue.edu/~twooley/publ/1999%20t42p.pdf#page=2) has error $O_\varepsilon(H^{17/6+\varepsilon})$. Their discussion also covers $b>4$.

Other overlaps include [Wooley, Theorem 1](https://www.math.purdue.edu/~twooley/publ/1996%20t32p.pdf#page=1) for degrees two and three, [Tsui and Wooley, Theorem 1](https://www.math.purdue.edu/~twooley/publ/1999%20t42p.pdf#page=1) for degrees two and four. For four terms with powers one, two and either four or three, see [Vaughan and Wooley, Theorem 1.3](https://www.math.purdue.edu/~twooley/publ/non.pdf#page=4) and [Theorem 1.5](https://www.math.purdue.edu/~twooley/publ/non.pdf#page=5), respectively. [Wooley](https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/paucity-problem-for-certain-symmetric-diophantine-equations/4BEF9F26069F2FDB193F3AA3DC84111F) also studies systems of linear combinations of elementary symmetric polynomials under a degree-sum hypothesis.

## Finite checks

In the code directory run Python 3 with assertions enabled.

```
python -B sums-box.py
```

The program weights each nondecreasing list by its number of orderings. It compares the sum of squared moment-class sizes with a separate pair count, distinguishes common entries and tests rational inequalities for the estimates in this group. It checks examples and numerical inequalities only. The geometric assertions and the passage to arbitrarily large boxes use the proof above.
