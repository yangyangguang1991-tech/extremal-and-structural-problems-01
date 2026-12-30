# Covering radius under limited independence and the rounded Krawtchouk bound

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A215

For a probability distribution on the binary $n$-cube, define its covering radius to be the largest Hamming distance of any word from its nearest support point. A distribution has strength $k$ if every marginal on at most $k$ coordinates is uniform. Let $R(n,k)$ be the largest covering radius at strength $k$, for $1\le k\le n$. By translating a farthest word to zero, $R(n,k)$ is the largest integer $a$ for which weights in $[a,n]$ suffice. Let $S(n,k)$ be the largest $a$ for which weights in $[a,n-a]$ suffice.

[Bazzi, Section 10](https://arxiv.org/pdf/1707.00552#page=19) asks about the tightness of the covering bound for distributions at linear strength, and whether his central-band result extends to larger strengths. We address those distributional questions. [Boppana, Hastad, Lee and Viola](https://eccc.weizmann.ac.il/report/2016/102/) give bounds up to constant factors on the maximum strength for a prescribed central band. For a different setting involving orthogonal arrays see [Boyvalenkov, Ozbudak and Stoyanova](https://arxiv.org/abs/2605.03589). Here atom probabilities can vary. We impose no linearity or prescribed cardinality.

## The finite result

For $k=2d+1$ define two symmetric tridiagonal matrices on indices $0,\ldots,d$, with zero diagonal. Their entries at $(j-1,j)$ for $1\le j\le d$ are
$$
J(n,d)_{j-1,j}=\sqrt{j(n-j+1)},\qquad
\widetilde J_{j-1,j}=\sqrt{j(n+2-j)}
\frac{n+2-2j}{\sqrt{(n+2-2j)^2-1}} .
$$
Write $\lambda$ for the largest eigenvalue and set $Z=(n-\lambda(J))/2$, $\widetilde Z=(n-\lambda(\widetilde J))/2$. We prove
$$
Z-1<\widetilde Z\le Z,\qquad
\lfloor\widetilde Z\rfloor\le S(n,k)=R(n,k)\le\lfloor Z\rfloor .
$$
Here $Z$ is the smallest zero of the binary Krawtchouk polynomial of degree $d+1$ in the weight variable. For even strength we prove
$$
R(n,k)=R(n-1,k-1),\qquad
S(n,k)=\begin{cases}S(n,k+1),& k<n,\\0,& k=n.\end{cases}
$$
Thus the integer upper estimate for $R$ misses by at most one. The error relative to the unrounded root is strictly less than two.

## A finite moment cone

Let $X$ have the binomial law with parameters $n,1/2$. For an integer interval $G=[a,b]\cap\mathbb Z\subseteq[0,n]$, weights in $G$ support strength $k$ exactly when
$$
\mathbb E P(X)\ge0\quad\text{for every real polynomial of degree at most }k\text{ nonnegative on }G. \tag{1}
$$
Necessity follows by expanding a polynomial in the sum of the coordinates and reducing each positive power of a bit to the bit itself. Conversely, if the binomial moment vector were outside the convex hull of $(1,s,\ldots,s^k)$ for $s\in G$, separation would give a polynomial violating (1). Use the convex weights to choose a layer, then choose a uniform word in it. The probability of ones on any $j\le k$ prescribed positions is $\mathbb E\binom Xj/\binom nj=2^{-j}$ by moment matching. Inclusion and exclusion give every required marginal.

When $|G|\ge k+1$, normalize a nonzero polynomial in this cone by $\sum_{s\in G}P(s)=1$. This forms a compact polytope because values at $k+1$ distinct points control every coefficient. A vertex has at least $k$ independent active inequalities, hence exactly $k$ distinct simple grid zeros. Sort them into consecutive runs. A run between two positive values has even length by sign alternation. Pair adjacent zeros in each run, leaving at most one unpaired zero at either endpoint. Each pair $u,u+1$ contributes $(x-u)(x-u-1)$, nonnegative on all integers.

For odd $k=2d+1$ the rays consequently have, up to a positive factor, the form
$$
(x-a)Q(x)Q(x-1)\quad\text{or}\quad (b-x)Q(x)Q(x-1),\qquad \deg Q=d, \tag{2}
$$
where $Q$ has the lower member of each pair as a root. At even $k=2d$ they have the form
$$
Q(x)Q(x-1)\quad\text{or}\quad (x-a)(b-x)V(x)V(x-1),\quad \deg Q=d,\quad\deg V=d-1 . \tag{3}
$$
Only the polynomials built from such pairings are asserted to describe extreme rays.

## Two quadratic forms

Set $F(x,z)=(1+z)^x(1-z)^{n-x}$ and $f_j(x)=[z^j]F(x,z)$. Their degrees are $j$ with leading coefficients $2^j/j!$, as follows by expanding the exponential of $x\log((1+z)/(1-z))$. The binomial theorem gives
$$
\mathbb E F(X,z)F(X,w)=(1+zw)^n,\quad
\mathbb E (2X-n)F(X,z)F(X,w)=n(z+w)(1+zw)^{n-1}.
$$
Coefficient comparison gives squared norms $\binom nj$ and, in the normalized basis through degree $d$, the matrix $J$ for multiplication by $2X-n$ followed by orthogonal projection. Conjugation by alternating signs negates $J$, so
$$
\min_{0\ne Q,\ \deg Q\le d}\frac{\mathbb E XQ(X)^2}{\mathbb E Q(X)^2}=Z.
$$
At a zero of $f_{d+1}$ the vector of normalized evaluations satisfies the truncated recurrence, since only the last equation would have a term of degree $d+1$. Conversely the first coordinate of an eigenvector is nonzero by the nonvanishing adjacent entries. Successive equations determine the evaluation vector up to scale and the last equation forces $f_{d+1}$ to vanish. Taking $(x-a)Q(x)^2$ in (1) proves $R\le\lfloor Z\rfloor$.

Next use $g_j(x)=[z^j]\,(1+z)F(x,z)$, so $g_j(x-1)=[z^j]\,(1-z)F(x,z)$. In the two quadratic forms with product $Q(X)Q(X-1)$, symmetrizing in the two variables multiplies the generating functions by $1-zw$. Thus the first form is diagonal with
$$
D_j=\binom nj-\binom n{j-1}>0,\qquad 0\le j\le d.
$$
The second, weighted by $2X-n$, has adjacent entries $n(\binom{n-1}{j-1}-\binom{n-1}{j-2})$ before normalization, with negative lower indices interpreted as zero. Dividing by $\sqrt{D_jD_{j-1}}$ gives the indicated entries of $\widetilde J$. The quotient with numerator $\mathbb E XQ(X)Q(X-1)$ and denominator $\mathbb E Q(X)Q(X-1)$ consequently ranges from $\widetilde Z$ to $n-\widetilde Z$. In particular $a\le\widetilde Z$ suffices to make the expectations in (2) nonnegative when $b=n-a$. Taking the minimum over arbitrary polynomials instead of paired ones only gives a sufficient test.

## Comparing the largest eigenvalues

Entrywise comparison with a nonnegative maximizing vector gives $\lambda(\widetilde J)\ge\lambda(J)$. We show
$$
\lambda(\widetilde J)\le1+\lambda(J(n+1,d))<2+\lambda(J(n,d)).
$$
For $d=0$ this is immediate. Otherwise write $h_j=n+1-2j\ge2$ and $H=\operatorname{diag}(h_j)$. Let $u_{d+1}=0$ and take the left boundary coefficient to be zero. Define
$$
(Au)_j=ju_{j-1}+(n+1-j)u_{j+1},\qquad C=I+H^{-1}AH,
$$
$$
(Bu)_j=j(1+1/h_j)u_{j-1}+(n+1-j)(1-1/h_j)u_{j+1}.
$$
Positive diagonal changes of basis turn $A,B$ into $J(n+1,d),\widetilde J$, respectively, by taking square roots of the products of the two directed entries at each link. Indeed one chooses successive scaling ratios to equalize those two entries.

Take a positive Perron vector $u$ of $C$ with eigenvalue $\rho$. Its diagonal entries are one, and the left and right coefficients are $j(1+2/h_j)$ and $(n+1-j)(1-2/h_j)$. Including the missing nonnegative last coefficient makes each row sum $n$, so $\rho\le n$. Starting at row zero, the equation $(Cu)_j\le nu_j$ implies $u_{j+1}\le u_j$ whenever $u_{j-1}\ge u_j$, because the right coefficient is positive for $j<d$. Hence $u$ is nonincreasing. Now
$$
((C-B)u)_j=\frac{j}{h_j}(u_{j-1}-u_j)+
\frac{n+1-j}{h_j}(u_j-u_{j+1})\ge0.
$$
Thus $Bu\le\rho u$, proving the first comparison by taking a positive left Perron vector of $B$. This also gives $\widetilde Z\ge0$. Finally increasing $n$ by one increases the ordinary adjacent entry by
$$
\frac{\sqrt j}{\sqrt{n+2-j}+\sqrt{n+1-j}}<1/2
$$
because $j\le(n-1)/2$. The maximal absolute row sum of the difference is strictly less than one, proving the second comparison.

## Endpoints and parity

For $k=1$ use a uniform central layer, or mix the two nearest layers equally. Let $d\ge1$. When $n=2d+2$, the evaluations $f_j(n-1)=\binom nj(n-2j)/n$ are positive for $j\le d$ and vanish for $j=d+1$. Thus $n-2$ is the largest eigenvalue of $J$ and $Z=1$. The uniform distribution on odd words has strength $n-1$ and supports the symmetric interval with $a=1$. The strict increment bound just proved shows that $Z(n,d)$ increases strictly with $n$. For $n=2d+1$ we have $Z<1$ and strength $n$ forces full uniformity.

For $n>2d+2$, strict increase of the adjacent entries and the positive Perron vector imply $\lambda(J)>2d$. Hence $n-2a>2d$ whenever $a\le\lfloor Z\rfloor$, and $[a,n-a]$ contains at least $k+1$ integer points. Taking $a=\lfloor\widetilde Z\rfloor$ gives $S\ge a$ from (1) and (2). To see $S=R$, take $a=R$. Every left endpoint ray in (2) is nonnegative on the larger grid $[a,n]$, so its binomial expectation is nonnegative. Reflection about $n/2$ sends a right endpoint ray to a polynomial also nonnegative on $[a,n]$ because adjacent pairs remain adjacent. Symmetry preserves the expectation. The moment criterion gives $S\ge R$ and the reverse follows by inclusion.

At even $k=2d$ condition on one bit being zero. The weight does not change and strength drops by at most one, giving $R(n,k)\le R(n-1,k-1)$. Conversely let $a=R(n-1,k-1)$. The positive probability of $k-1$ prescribed zeros shows $a\le n-k$. Hence $[a,n]$ has enough points for (3). The first type of ray is nonnegative at all integers. The second has nonnegative expectation by
$$
\mathbb E[(n-X)P(X)]=(n/2)\mathbb E P(X'),\quad X'\sim\operatorname{Bin}(n-1,1/2),
$$
taking $P(x)=(x-a)V(x)V(x-1)$ of degree $k-1$, nonnegative on the grid $[a,n-1]$. This proves the reverse inequality. On a symmetric interval mix any feasible weight law with its reflection. All moments through $k$ are preserved and the centered moment of odd order $k+1$ is zero. This proves the extension for $S$ when $k<n$. At $k=n$ only full uniformity is possible.

## Consequences and exact decisions

For $d\to\infty$ with $d\le(n-1)/2$, the row sum gives $\lambda(J)\le2\sqrt{d(n-d+1)}$. On the last $\lfloor\sqrt d\rfloor$ coordinates every adjacent entry is $(1+o(1))\sqrt{d(n-d+1)}$ uniformly. The Rayleigh quotient of a constant vector there attains the same leading term. Thus, writing $T$ for either $R$ or $S$,
$$
T(n,k)=n/2-(1/\sqrt2+o(1))\sqrt{kn}\qquad (k\to\infty,\ k=o(n)),
$$
$$
T(n,k)/n\longrightarrow 1/2-\sqrt{(\alpha/2)(1-\alpha/2)}
\qquad(k/n\to\alpha\in(0,1]).
$$
In the endpoint case $S(n,n)=0$ this limit is immediate. In particular at fixed linear strength the distributional covering bound has the indicated leading term. The maximal strength in a band $|X-n/2|\le t$ with $\sqrt n\ll t\ll n$ is $(2+o(1))t^2/n$, by bracketing $k$ at $(2\pm\varepsilon)t^2/n$ for fixed positive $\varepsilon<2$ and using monotonicity. The root bound and rounding also give $n/2-S\le\sqrt{d(n-d+1)}+2$ with $d=\lfloor k/2\rfloor$ for $k<n$, which is at most $\sqrt{kn}$ for sufficiently large $n$ uniformly in $k$.

For completeness the two possible integers can always be distinguished by a finite test without solving a linear program. Reduce to odd strength and handle the endpoint cases above. If the floors differ, put $a=\lfloor Z\rfloor$. List all $d$ disjoint adjacent pairs inside $[a+1,n-a]$ and for each choice form $Q$ from the lower endpoints. Test the sign of $\sum_{x=0}^n\binom nx(x-a)Q(x)Q(x-1)$. All nonnegative signs imply attainment of $a$ by reflection and (2). A negative sign excludes $a$ by (1), leaving $a-1$. This is a finite characterization and can require many pair lists. It supplies no construction of a linear code with the same radius.
