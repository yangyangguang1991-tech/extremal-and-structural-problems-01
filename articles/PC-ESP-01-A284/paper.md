# Sharp first absolute moments of centered gamma sums with and without a linear constraint

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A284

A smoothed first variation classifies all stationary coefficient patterns for centered independent gamma sums at the first absolute moment. An additional zero weighted sum condition leads to an exact partition problem and a sharp trace-free Gaussian inequality.

## Results

Let $Y_i$ be independent gamma variables of rate one and shape $\alpha_i>0$, with densities $y^{\alpha_i-1}e^{-y}/\Gamma(\alpha_i)$ for $y>0$. For $m\ge2$ use real coefficients and write

$$
 X=\sum_{i=1}^m\lambda_i(Y_i-\alpha_i),\quad
 \sum_i\alpha_i\lambda_i^2=1,\quad
 A=\sum_i\alpha_i,\quad B=\sum_i\alpha_i\lambda_i,\quad
 c(s)=\frac{2s^{s-1/2}e^{-s}}{\Gamma(s)}.
$$

Let $a,b$ be the two smallest shapes counted with multiplicity.

**Theorem.** The sharp bounds are

$$
 \frac{c(a)c(b)}{c(a+b)}\le\mathbb E|X|\le c(A).
$$

The upper bound requires all coefficients equal up to a common choice of sign, hence all $1/\sqrt A$ or all $-1/\sqrt A$. The lower bound requires exactly two nonzero coefficients on a pair of smallest shapes, proportional to $(b,-a)$ in shape order, with divisor $\sqrt{ab(a+b)}$ and an arbitrary overall sign.

**Additional linear constraint.** If $B=0$, the minimum is unchanged and the exact maximum becomes

$$
 \frac{c(s)c(A-s)}{c(A)},\qquad
 s=\sum_{i\in I}\alpha_i,\quad |s-A/2|\ \text{minimal},
$$

where $I$ runs over nonempty proper subsets. Equality requires constant coefficients on the two parts of such a partition, proportional to $(A-s,-s)$ with divisor $\sqrt{s(A-s)A}$. Every partition tied for the closest split gives equality.

## Prior work and scope

[Eriksson, Theorem 1.3](https://airr.science/papers/ARR-2026-3YM4JP3EP89N6A78/versions/v1/ARR-2026-3YM4JP3EP89N6A78-v1.pdf#page=5) states the common-shape lower bound and equality cases for **every** $\alpha\ge1/2$. The [AIRR record](https://airr.science/papers/ARR-2026-3YM4JP3EP89N6A78/versions/v1/) marks the manuscript as unrefereed. The three values $1/2,1,2$ are examples within this range. We give a direct argument including unequal shapes, shapes below $1/2$, the upper bound and the extra linear constraint.

[Bartczak, Nayar and Zwara, Question 6](https://arxiv.org/pdf/2005.11705#page=13) asks about powers $p>2$. [Chasapis, Singh and Tkocz, Theorem 5](https://arxiv.org/pdf/2201.08284#page=4) treats integer moments. [Pang](https://arxiv.org/abs/2609.05914) studies higher absolute moments and [another manuscript by Eriksson](https://airr.science/papers/ARR-2026-19R9ENGD2X81HR2E/versions/v1/) reports results above two. None of those higher-power statements is used here. Our exponent is one throughout.

## The stationary equation in both problems

The objective $F=\mathbb E|X|$ is differentiable on the coefficient ellipsoid by dominated convergence, since $X$ has no atom and the coordinates have finite first moments. Extrema exist by compactness. Lagrange multipliers and homogeneity give

$$
 \mathbb E[(Y_i-\alpha_i)\operatorname{sgn}X]=F\alpha_i\lambda_i .
$$

For the constrained problem a term $\nu\alpha_i$ might initially occur on the right. The gradients of the constraints are independent because nonzero constant coefficients cannot have $B=0$. The total $T=\sum Y_i$ is independent of all proportions $Y_i/T$, as follows by the change of variables to total and proportions with Jacobian $T^{m-1}$. Since $B=0$, $\operatorname{sgn}X$ depends only on the proportions. Summing the multiplier equations gives zero on the left and $\nu A$ on the right. Thus the same equation holds.

Remove zero coefficients and combine all equal nonzero coefficients. A sum within a group is again gamma with the sum of shapes, independently across groups. The equations persist by summation. Use the same notation for the $k$ groups, now with distinct nonzero coefficients.

Choose a smooth nondecreasing $\phi$ equal to the sign outside $[-1,1]$ with derivative bounded below by a positive constant on $[-1/2,1/2]$. Put $\phi_\varepsilon(t)=\phi(t/\varepsilon)$ and

$$
 D_i=\mathbb E[Y_i\phi_\varepsilon'(X)],\qquad
 D_{ij}=\mathbb E[Y_iY_j\phi_\varepsilon'(X)].
$$

Integration by parts in $Y_i$ gives $\lambda_i D_i=\mathbb E[(Y_i-\alpha_i)\phi_\varepsilon(X)]$. The endpoint factor $y^{\alpha_i}e^{-y}$ vanishes for every allowed shape. Hence $D_i\to F\alpha_i$. Insert $Y_j$ before integrating and subtract the reversed identity for $i\ne j$ to obtain

$$
 (\lambda_i-\lambda_j)D_{ij}
   =\mathbb E[(\alpha_jY_i-\alpha_iY_j)\phi_\varepsilon(X)].
$$

The limit is $D_{ij}\to F\alpha_i\alpha_j$ because the coefficients are distinct. Finally

$$
 \sum_j\lambda_j D_{ij}-B D_i=\mathbb E[Y_i X\phi_\varepsilon'(X)]\to0
$$

since $X\phi_\varepsilon'(X)$ is uniformly bounded and tends to zero almost surely. Solving for the diagonal gives $D_{ii}\to F\alpha_i^2$. Thus

$$
 \lim_{\varepsilon\downarrow0}
 \mathbb E\big[(Y_i/\alpha_i-Y_j/\alpha_j)^2\phi_\varepsilon'(X)\big]=0.
$$

At every point in the open positive orthant on $\sum_i\lambda_i y_i=B$ the ratios $y_i/\alpha_i$ must therefore coincide. Otherwise a closed ball in the orthant centered at a violating point would have a positive lower bound for the squared difference and the joint density. Its slab $|X|\le\varepsilon/2$ has volume at least a constant times $\varepsilon$ for small $\varepsilon$, and the derivative there is bounded below by a positive multiple of $1/\varepsilon$. This contradicts the limit. No regularity of the density of $X$ at zero is required.

The hyperplane passes through the interior point $(\alpha_i)$ and its relatively open intersection has dimension $k-1$. Containment in a ray forces $k\le2$. If $k=2$, its line contains the origin, hence $B=0$.

## Candidate values and ordering

One nonzero group of total shape $s$ gives $(Y-s)/\sqrt s$ up to sign. Integration of $(y^se^{-y})'=(s-y)y^{s-1}e^{-y}$ on $[s,\infty)$ and centering give $\mathbb E|Y-s|/\sqrt s=c(s)$. This also settles the one-variable case.

Two groups of shapes $s,t$ produce $X=\pm(tY-sZ)/\sqrt{st(s+t)}$. The sum $Y+Z$ is independent of $U=Y/(Y+Z)$, which has law $\operatorname{Beta}(s,t)$. Integrating the derivative of $u^s(1-u)^t$ from $p=s/(s+t)$ to one yields

$$
 \mathbb E|U-p|=\frac{2p^s(1-p)^t}{(s+t)\mathrm B(s,t)},\qquad
 \mathbb E|X|=\frac{(s+t)^2\mathbb E|U-p|}{\sqrt{st(s+t)}}
 =\frac{c(s)c(t)}{c(s+t)}.
$$

These configurations are stationary. Zero coefficients give zero derivatives by independence. Within each group the conditional expectation of each coordinate given its group total is proportional to its shape. For two groups the common translation direction is tangent to the ellipsoid and has zero derivative by independence of total and proportions. The radial direction is fixed by homogeneity, proving the stationarity equation. The single group follows directly by the same conditional expectation.

By the Euler product,

$$
 (\log c)''(s)=\frac1s+\frac1{2s^2}-\sum_{j\ge0}\frac1{(s+j)^2}<0 .
$$

Indeed the strict trapezoidal upper sums of $(s+x)^{-2}$ exceed its integral $1/s$. Stirling's formula gives $c(s)\to\sqrt{2/\pi}$. Strict concavity of the logarithm and its finite limit force strict increase. Thus the two-group value increases strictly in each shape and lies strictly below either single-group value. Sorted group shapes are at least $a,b$ componentwise. Equality there requires two singleton groups, since all original shapes are positive and the two group totals would sum to the least possible two-coordinate sum. This proves the minimum. The unrestricted maximum uses all coordinates in one group. With $B=0$ only two-group configurations remain. Any unused coordinate could be added to one group, readjusting the two coefficients to preserve both constraints and strictly raising the value. With total fixed, strict log concavity gives precisely the closest splits asserted above.

## Quadratic forms and Dirichlet coordinates

For common shape $\alpha$, the unrestricted endpoints are $c(\alpha)^2/c(2\alpha)$ and $c(m\alpha)$. At $\alpha=1/2,1,2$ the lower values are $2/\pi,1/\sqrt2,3/4$, respectively. For a standard Gaussian $Z\in\mathbb R^m$ and a nonzero real symmetric matrix $C$, diagonalize and use $Z_i^2/2\sim\Gamma(1/2,1)$. Then

$$
 \frac2\pi\le
 \frac{\mathbb E|Z^\top C Z-\operatorname{tr}C|}{\sqrt{2\operatorname{tr}(C^2)}}
 \le c(m/2)<\sqrt{2/\pi}.
$$

The lower endpoint requires precisely two nonzero opposite eigenvalues and the upper requires a scalar matrix. For trace zero, the exact upper endpoint is instead

$$
 \frac{c(\lfloor m/2\rfloor/2)c(\lceil m/2\rceil/2)}{c(m/2)}.
$$

There are two constant eigenvalue groups with sizes as equal as possible and weighted sum zero, including for odd $m$. Finally if $(U_i)$ has the Dirichlet law of the given shapes, under $B=0$ the variable $\sum\lambda_i U_i$ has variance $1/[A(A+1)]$, because $X=T\sum\lambda_i U_i$ and $\mathbb ET^2=A(A+1)$. Its mean absolute value divided by its standard deviation has the same sharp endpoints as in the constrained theorem multiplied by $\sqrt{1+1/A}$. These are analytic consequences and require no numerical optimization.
