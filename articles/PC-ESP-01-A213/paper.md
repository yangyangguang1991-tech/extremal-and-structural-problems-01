# Positive Gaussian quadrature on a lattice and exact binomial support for growing moduli

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A213

Let $K(n,m,c)$ be the largest $k$ for which some $k$-wise uniform distribution on $n$ bits has Hamming weight congruent to $c$ modulo $m$ almost surely. Write $J(\sigma,\delta)$ for the largest degree through which a finite nonnegative quadrature rule on $\delta+\mathbb Z$ agrees exactly with the centered Gaussian of standard deviation $\sigma$. Constants are included among the test polynomials.

**Theorem.** There are a common constant $A_*$ and constants $A_m=A_*+O(m^{-2})$ such that, uniformly in the residue and in the real shift,

$$
 \begin{aligned}
  K(n,m,c)&=A_m T+O(\log(2T)),\qquad T=n/m^2,\\
  J(\sigma,\delta)&=4A_*\sigma^2+O(\log(2+\sigma)).
 \end{aligned}
$$

The first estimate holds for all sufficiently large $m$ and $T$, with independent lower thresholds. The second is for $\sigma$ sufficiently large. Thus the first leading term may be replaced by $A_*T$ at additional cost $O(T/m^2)$, with no restriction relating $\log m$ to $T$. We have $\pi^2/8<A_*<1+\sqrt{1+\pi^2}$. A [numerical certificate PC-ESP-01-A214](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A214/paper.md) gives $A_*=2.7351241351\ldots$ but is unnecessary for the proof.

[Boppana, Hastad, Lee and Viola](https://people.kth.se/~johanh/bhlv.pdf#page=2) give the order of the modular support problem. The [fixed-modulus argument PC-ESP-01-A211](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A211/paper.md) uses a symmetric grid after conditioning. Here a real polynomial square corrects the phase for arbitrary shifts without changing the length. The Gaussian equilibrium is classical. See [Liechty and Wang, Section 3.1](https://math.depaul.edu/kliechty/Karl_Papers/BM_onCircle.pdf#page=30) and [Levy and Maida, Section 4](https://arxiv.org/pdf/1503.00502#page=18). The external parameter after scaling $x=As$ to unit mass is $8A$. The onset of saturation and the quadrature threshold are distinct. For positive quadrature with other node choices see [Pinkse](https://arxiv.org/pdf/2609.26840).

For $A>0$ maximize

$$
          \iint\log|x-t|v(x)v(t)\,dx\,dt-4\int x^2v(x)\,dx
$$

over real-line densities $0\le v\le1$ of mass $A$ and finite second moment. Use the unique maximizer and put

$$
     U(z)=\int\log|z-t|v(t)\,dt,\quad W(z)=U(z)-2\operatorname{Re}(z^2),
     \qquad H=\min_{y\ge0}(W(iy)-2\pi y).
$$

Write $L$ for the equilibrium level, so $v=1$ where $W>L$ on the real axis and $v=0$ where $W<L$, almost everywhere. The critical mass $A_*$ is defined by $H=L$.

## Equilibria for the Gaussian and binomial scales

It is useful to keep the exact binomial external field. For large integers $m$ put

$$
 V_m(z)=m^2\left((1/2+z/m)\log(1+2z/m)+(1/2-z/m)\log(1-2z/m)\right),
 \qquad V_\infty(z)=2z^2.
$$

Use the branches continuing from zero into the upper half-plane. On the real axis for finite $m$ work only on $[-m/2,m/2]$ with endpoint limits. For either field $V$ maximize logarithmic energy minus $2\int V(x)v(x)\,dx$ with the same cap and mass. Write $W=U-\operatorname{Re} V$, using the corresponding level and optimizer. We use $A$ in a compact positive interval containing $[\pi^2/8,1+\sqrt{1+\pi^2}]$ in its interior.

On a large compact real interval existence follows by weak compactness and truncating the logarithm below at $\log\epsilon$, at cost at most $2\epsilon$ in potential. Strict concavity follows since a nonzero bounded difference of zero mass has negative logarithmic energy. Indeed integrate

$$
          -\log r=\frac12\int_0^\infty(e^{-tr^2}-e^{-t})\,dt/t .
$$

The absolute integral for each $r$ is $|\log r|$ including the factor $1/2$. This is integrable against the product of the absolute differences by local boundedness and the moment condition. The constant cancels and the Gaussian quadratic forms are strictly positive by Fourier transformation. Thus the optimizer is unique and even. A mass transfer shows that the essential supremum of $W$ where $v<1$ is at most the essential infimum where $v>0$. Both sets have positive measure and cover the interval, so continuity and connectedness force equality. This is $L$. Conversely the level conditions suffice by the first variation and strict concavity.

The support stays in a fixed $[-R_0,R_0]$ for the masses under consideration. Indeed take $2C>\sup A$. In $[-C,C]$ there is space for additional density, so $L\ge-2-\max_{[-C,C]} V$, uniformly bounded below. At the right edge $R$ of the support we have

$$
             L\le W(R)\le A\log R-2R^2
$$

by evenness, $|R^2-t^2|\le R^2$ and $V_m(x)\ge2x^2$ by the second derivative. This proves the assertion. For the Gaussian problem expanding the compact interval now gives the same optimizer. Any competitor of finite second moment may be truncated with the lost mass restored in a fixed interval with slack, since the negative logarithm is locally integrable and the positive part is controlled by the second moment.

The optimizers vary weakly continuously with the mass. Approximate a competitor at nearby masses by mixing with zero or with a fixed, larger saturated interval. Compactness and uniqueness give the claim. Truncation yields locally uniform convergence of potentials, and strict level inequalities pass to limits of the levels on compact subintervals. Uniqueness of the level then gives its continuity.

## Quantitative comparison

For two masses $A_2>A_1$ at the same field set $D=(U_2-L_2)-(U_1-L_1)$. On $\{D<0\}$ the level conditions imply $v_2\le v_1$ on the real line, extending densities by zero. Since $\Delta D=2\pi(v_2-v_1)\,dx$ on that line and $D$ tends to positive infinity at infinity, superharmonicity on the negative set gives $D\ge0$. Outside the common support interval,

$$
       D(z)\ge (A_2-A_1)\log\left|\frac{z+\sqrt{z^2-R_0^2}}{R_0}\right|
$$

with square root asymptotic to $z$. Subtract the right side, obtaining a harmonic function extending over infinity and nonnegative on the boundary of the slit. The minimum principle applies.

For the same mass and two fields the difference of normalized logarithmic potentials $D$ instead satisfies $|D|\le\epsilon$ throughout the plane, where $\epsilon$ bounds the field difference on the common support interval. Indeed $D$ is superharmonic where $D<-\epsilon$ because there the first level inequality argument still applies, and it extends harmonically over infinity by equal mass. The negative excursion would have an interior minimum on the sphere. If the entire sphere were such an excursion, superharmonicity would force a constant and identical densities. In that case the levels, as essential suprema on the common unsaturated set, differ by at most $\epsilon$, taking the supremum in the common interval enlarged to contain slack on both sides. Reverse the roles to get the other inequality. We may choose $R_0$ with this enlargement from the start.

On each fixed compact neighborhood of the common interval and of the saddle region below, $V_m-V_\infty=O(m^{-2})$ by expansion. Hence on such sets $W_m-L_m$ differs from $W_\infty-L_\infty$ by $O(m^{-2})$. Off the real line the same holds for any fixed derivative by interior harmonic estimates. In this notation a field subscript does not specify the mass.

## The critical mass and its perturbation

For $V_\infty$ compare $W(a-x+iy)-W(a+x+iy)$ for $a,x>0$. In its negative set this difference is superharmonic by the density ordering. Its boundary value at $x=0$ is zero and its behavior at infinity is $8ax+o(1)$. Thus it is nonnegative. In the first quadrant $W_x$ is nonpositive harmonic and nonconstant, so strictly negative. On the positive imaginary axis $W_{xx}<0$ by the first Fourier coefficient of $W_x$ on a circle in the upper half-plane centered on that axis, using oddness and the strict sign. Hence $W_{yy}>0$ there. Since

$$
         W_y(iy)=4y+\int\frac{y v(t)}{t^2+y^2}\,dt\in(4y,4y+\pi),
$$

the minimum defining $H$ occurs at a unique $y_*$ in $(\pi/4,\pi/2)$. Evaluating the mass comparison at the larger mass's minimizer shows that $H-L$ increases at least linearly, with constant $\operatorname{arsinh}(\pi/(4R_0))$.

At $A=\pi^2/8$ the density $4\sqrt{(a^2-x^2)_+}/\pi$ with $a^2=A/2$ has maximum one and satisfies the level conditions. Its Cauchy transform is $4(z-\sqrt{z^2-a^2})$ by cosine substitution, so $W$ is constant on the support and smaller outside. Thus $W(0)=L$ and $H<L$. Conversely for $A>1$, $R\ge A/2$ gives $L\le A\log(A/2)-A^2/2$ by the edge bound. Filling the central interval of length $A$ minimizes $U(0)$, so

$$
                  H>A\log(A/2)-A-\pi^2/2
$$

by $U(iy_*)>U(0)$. At $A=1+\sqrt{1+\pi^2}$ this proves $H>L$. These comparisons prove existence and uniqueness of $A_*$, since the mass comparison applies on any compact positive mass range.

For large finite $m$ define $H_m$ by minimizing $W_m(iy)-2\pi y$ on $[1/2,2]$. This is the only height range needed. On it the Gaussian curvature $W_{yy}$ has a uniform positive lower bound by continuity and compactness. The derivative has strict opposite signs after subtraction of $2\pi$ at the ends. Hence the same is true for $V_m$ by the derivative comparison. There is a unique interior minimizing height, again denoted $y_*$. Also along that horizontal line, on any fixed compact interval of real parts, $W_m$ has a unique maximum at zero for sufficiently large $m$. This follows from evenness, the strict Gaussian inequality away from the axis and the uniform negative horizontal curvature near it.

By the quantitative comparisons $H_m-L_m$ is continuous, increases at least linearly in $A$ with a uniform constant and differs from its Gaussian counterpart by $O(m^{-2})$. It has a unique zero $A_m$ in the chosen mass range, with

$$
                             A_m=A_*+O(m^{-2}).
$$

Write $A_\infty=A_*$ and use $H,W,L$ without subscripts when treating either scale.

## The grids and rounding estimates

In the binomial problem take $T=n/m^2$, $N=n/m=mT$, $t_j=(j-n/2)/N$ and $B_j=2^{-n}\binom nj$. The target is the law of $t_X$ with $X$ binomial of parameters $n,1/2$. The allowed grid $G$ has $j\equiv c\bmod m$ and initial weights $w(t_j)=mB_j$. Prescribed uniformity is equivalent to matching moments on this grid. Expanding powers gives necessity and sampling uniformly within the chosen weight layer gives sufficiency, by falling factorial moments for any set of ones and inclusion and exclusion for the other patterns.

In the Gaussian problem put $T=4\sigma^2$ and divide the variable by $T$. The target density and initial weights are

$$
 g_T(x)=\sqrt{2T/\pi}\,e^{-2Tx^2},\qquad
             w(x)=g_T(x)/T,\qquad x=(j+\delta)/T,\ j\in\mathbb Z .
$$

Both grids have spacing $1/T$. Uniformly on fixed compact intervals, for sufficiently large $m$ and $T$,

$$
                       \log w(x)=-T V(x)-\tfrac12\log T+O(1)
$$

by Stirling's inequalities in the binomial case, where $m/\sqrt n=1/\sqrt T$.

Round the measure $Tv(t)\,dt$ on grid cells of length $1/T$ centered at the nodes. Each mass is at most one. Select a point whenever the integer part of the cumulative sum increases. Only cells meeting a fixed compact interval need consideration. For the upper bound group consecutive nodes into disjoint adjacent pairs, divide their combined masses by two for rounding and select both or neither. Any unpaired endpoint can be left far outside the support. Write $Y$ for the selected set and $P_Y(z)=\prod_{s\in Y}(z-s)$. Pairing makes $P_Y$ nonnegative on the grid. In either construction the node count differs from the measure by $O(1)$ on intervals, so $|Y|=AT+O(1)$. Also

$$
 \min_Y W\ge L-O(\log(2T)/T),\qquad
 \sup_{G\setminus Y}W\le L+O(\log(2T)/T).
$$

Indeed a selected cell or pair meets positive density and an omitted one meets unsaturated density. The potential has modulus $O(h\log(2/h))$ at distances $h\le1/2$ by integrating near the logarithmic singularity and using the derivative elsewhere. On compact real intervals the fields have bounded derivative for large $m$. Farther out $W<L$ follows directly from the support bound and $V\ge2x^2$.

At grid points $x$ in any fixed compact interval,

$$
         \log\prod_{s\in Y\setminus\{x\}}|x-s|=T U(x)+O(\log(2T)).
$$

Truncate the logarithm below at $-\log T$ and integrate by parts against the interval discrepancy, using total variation $O(\log(2T))$. The deleted term has at most this size and the other terms are unchanged by spacing. The continuous truncation costs at most two. On compact subsets of the upper half-plane the error in $\log|P_Y|-T U$ and any fixed derivative is $O(1)$ by the same argument, even on deleting one root. All constants are uniform in the shifts.

## Exact representation of the initial error

For real polynomials of degree $O(T)$ put $\mathcal D(P)=\sum_G wP-\mathbb E P$, with expectation under the corresponding target. For each $y>0$,

$$
   \mathcal D(P)=2\operatorname{Re}\sum_{h\in\mathcal H}\xi_h
      \int_{\mathbb R+iy}e^{2\pi i hTz}G_T(z)P(z)\,dz
$$

with left-to-right integration. For the Gaussian use $\mathcal H=\{1,2,\ldots\}$, $\xi_h=e^{-2\pi i h\delta}$ and $G_T=g_T$ by Poisson summation and upward contour translation. For the binomial use $\mathcal H=\{1,\ldots,m-1\}$ and

$$
 \xi_h=e^{2\pi i h(n/2-c)/m},\qquad
 G_T(z)=\frac{i^{n+1}n!}{2\pi\,2^nN^n}
                 \frac{e^{-i\pi Nz}}{\prod_{j=0}^n(z-t_j)} .
$$

Indeed expand $m\mathbf1_{j\equiv c}-1$ in the nonconstant characters and integrate by residues. The derivative of the denominator at $t_j$ is $N^{-n}(-1)^{n-j}j!(n-j)!$ and $i^n e^{-i\pi N t_j}=(-1)^{n-j}$. Reversing the upper edge of a positive contour gives $-i^n/i=i^{n+1}$. The lower edge at $h$ is the conjugate of the upper contribution at $m-h$ since $\overline{\xi_{m-h}}=(-1)^n\xi_h$. This also accounts for the middle frequency at even modulus. The vertical sides vanish at infinity because the degree bound is smaller than $n$ when $m$ is sufficiently large.

## Uniform kernel estimates

On fixed compact subsets of the upper half-plane we have

$$
 \log|G_T(z)|=\tfrac12\log T-T\operatorname{Re}V(z)+O(1),
 \qquad G_T'/G_T=-T V'(z)+O(1).
$$

The Gaussian case is immediate. For the binomial kernel and $1/3\le y\le3$, uniformly in real $x$ for $z=x+iy$,

$$
      G_T'/G_T=-i\pi N-N\int_{-m/2}^{m/2}\frac{dt}{z-t}+O(1)
$$

by bounded total variation. The integral is $-i\pi+\log(1+2z/m)-\log(1-2z/m)$ using continuous branches. This gives the derivative formula and hence bounds for its derivatives on smaller compact sets by analyticity. The same proof works for other fixed positive height ranges.

For normalization apply the trapezoidal rule to $f(t)=\log|iy-t|$. With $R=\sqrt{m^2/4+y^2}$,

$$
 \sum_{j=0}^n f(t_j)=N\{m\log R-m+2y\arctan(m/(2y))\}+\log R+O(N^{-1}).
$$

The integral of $|f''|$ is uniformly bounded. Substituting in the exact kernel, Stirling's formula gives $\tfrac12\log(2T/\pi)-T\operatorname{Re}V_m(iy)+O(1)$. The $-\log R$ contribution cancels the extra $\log m$ from the factorial. Integrate the derivative horizontally to obtain the estimate.

For $0\le x\le m$ the real part of the logarithmic derivative is

$$
 -\frac N2\log\frac{(x+m/2)^2+y^2}{(x-m/2)^2+y^2}+O(1)
                     \le -c T x+O(1)
$$

by $\log(a/b)\ge(a-b)/a$. At $x\ge m$ the original product gives a derivative at most $-c'n/x$ by bounding each summand. The negative side follows by symmetry. Hence for any fixed $D_0,D_1,B>0$, a fixed sufficiently large $R_1$ gives

$$
 \int_{|x|\ge R_1}|G_T(x+iy)|(D_0+|x|)^{D_1T}\,dx+
 \sum_{x\in G,\ |x|\ge R_1}w(x)(D_0+|x|)^{D_1T}\le e^{-BT}.
$$

Indeed the negative quadratic dominates the logarithmic growth through $m$. Beyond it integrate a power $(x/m)^{-c'n+D_1T}$ from an exponentially small initial bound. For the binomial grid use $w(x)\ll T^{-1/2}e^{-2Tx^2}$ up to $|x|=m/4$ by Stirling and convexity, then the total weight bound $2m e^{-n/8}$ by Hoeffding's inequality. For sufficiently large $m$, $D_1 T\log(D_0+m)+\log(2m)$ is less than $n/16$. The Gaussian estimates follow immediately. We fix the tail cutoff before taking the lower bound on $m$ needed for the horizontal maximum on the remaining compact set.

## Positive weights with finite support

Take $A=A_m-C\log(2T)/T$, including the convention $m=\infty$ for the Gaussian. Thus $L-H\ge c C\log(2T)/T$. Use single cells. At height $y_*$ the horizontal maximum, kernel and product estimates give, uniformly for $s\in Y$ and $P_s=P_{Y\setminus\{s\}}$,

$$
 |\mathcal D(P_s)|\le\exp(TH+O(\log(2T))).
$$

Frequencies above the first carry the extra factor $e^{-2\pi(h-1)Ty_*}$, so summing costs a bounded factor even when $m$ grows arbitrarily fast. Choose the tail bound with $B$ larger than the uniform absolute heights and levels plus one. We may also truncate the initial grid to $[-R_1,R_1]$ with all roots retained, obtaining the same estimate for the truncated error $\mathcal D_{R_1}$. On the other hand

$$
 w(s)|P_s(s)|\ge\exp(TL-O(\log(2T))).
$$

For large fixed $C$ replace the weight at $s$ by $w(s)-\mathcal D_{R_1}(P_s)/P_s(s)$ at each selected node and keep the other retained weights unchanged. The estimates ensure strict positivity, uniformly since the constants apply throughout the fixed mass interval. Lagrange interpolation proves agreement through degree $|Y|-1$, including normalization. This is the lower bound.

## A separating polynomial at every shift

Now take $A=A_m+C\log(2T)/T$ and paired cells, so $H-L\ge c C\log(2T)/T$. Set $f_T(z)=e^{2\pi iTz}G_T(z)P_Y(z)$. In a fixed disk near $iy_*$ this has no zero or pole. There

$$
 \frac1T\frac{f_T'}{f_T}=D(z)+O(1/T),\qquad
 D(z)=2\pi i-V'(z)+\int\frac{v(t)}{z-t}\,dt .
$$

By symmetry and the minimizing condition $D(iy_*)=0$, $D'(iy_*)=W_{xx}(iy_*)=-\kappa$ is real and bounded away from zero. All required derivatives are uniformly bounded. Rouche's theorem on a circle of sufficiently large constant radius times $1/T$ gives $z_T=x_T+iy_T=iy_*+O(1/T)$ with $f_T'(z_T)=0$. Use the height $y_T$ in the integral.

Choose bounded real $a_T,b_T$ so that

$$
             \xi_1 f_T(z_T)(a_T+b_T z_T)^2=|f_T(z_T)|.
$$

Indeed prescribe $a_T+b_T z_T$ to be a unit square root of the required phase. Its imaginary part fixes $b_T$ since $y_T$ is bounded below. This corrects an arbitrary grid shift while keeping $P(z)=P_Y(z)(a_T+b_T z)^2$ nonnegative on the grid.

For small real $s$ we have

$$
  \frac{f_T(z_T+s)}{f_T(z_T)}
     =\exp\left(T\left[\tfrac12(-\kappa+O(1/T))s^2+O(|s|^3)\right]\right).
$$

The local modulus is bounded by $e^{-T\kappa s^2/4}$ on a fixed short interval. Elsewhere the horizontal maximum gives a uniform exponential gap on compact sets by the Gaussian comparison, and the tails have already been bounded. Changing variables by $\sqrt T$ gives

$$
 \xi_1\int_{\mathbb R+iy_T} f_T(z)(a_T+b_T z)^2\,dz
       =|f_T(z_T)|\sqrt{\frac{2\pi}{T\kappa}}(1+o(1)).
$$

Here $\log|f_T(z_T)|=TH+O(\log(2T))$ by the compact estimates and displacement bound. The Gaussian domination gives uniform relative error, for example by first cutting off the rescaled variable at a large fixed value. All higher frequencies together are exponentially smaller by the geometric series. Hence $\mathcal D(P)$ is positive of size $\exp(TH+O(\log(2T)))$.

At the roots $P$ vanishes. At other grid points in the compact interval $wP\le\exp(TL+O(\log(2T)))$ by rounding, and there are $O(T)$ of them. The tail is negligible. For $C$ large the total is smaller than the discrepancy, so $\mathbb E P<0$. This excludes every nonnegative quadrature rule matching through degree $|Y|+2$, including countable rules with the required finite moments. Together with the construction and $|Y|=AT+O(1)$ this proves both estimates.

For fixed sufficiently large $m$, letting $n$ tend to infinity identifies $A_m/m^2$ with the limiting order fraction. The comparison with $A_*$ therefore also gives an error of order $m^{-4}$ in that fraction. The logarithmic remainder leaves the possibility of further improvement.

## Exact finite decisions and the boundary case

General solvability on the full integer lattice, including conditions at zero expectations and a decision procedure, is treated by [Infusino and Onnis, Theorem 4.2 and Section 5](https://arxiv.org/pdf/2611.34748#page=7). See also [Infusino, Kuna, Lebowitz and Speer](https://arxiv.org/pdf/1504.02989) for the nonnegative integers. Translation reduces any fixed grid here to the full lattice. The following elementary search is included to verify Gaussian examples. We make no priority claim for lattice moment feasibility.

Fix a degree $k$ and consider the convex hull of the vectors $(1,x,\ldots,x^k)$ on the grid, using finite convex combinations. Every feasible point has a representation on at most $k+1$ nodes by Caratheodory's theorem. We may pad with zero weights, so enumeration and exact Vandermonde interpolation eventually find a feasible representation. If the target is outside the hull there is a nonzero polynomial of degree at most $k$ nonnegative on the grid and with target expectation at most zero. Indeed the hull has full relative dimension by the Vandermonde determinant. Its relative interior agrees with that of its closure. Use strict separation from the closure or a supporting hyperplane at a missing boundary point.

Normalize the nonnegative polynomials to have value sum one on any fixed $k+1$ distinct grid nodes. This base is compact by interpolation. Minimize expectation at an extreme point. Such a polynomial of degree $d$ has $d$ distinct grid roots. Otherwise choose a nonproportional perturbation of degree at most $d$ vanishing at all its grid roots and subtract a multiple of the original to preserve normalization to first order. The ratio to the original polynomial is bounded at all other grid points by discreteness and the degree bound. Small perturbations in either direction preserve nonnegativity, contradicting extremality. Degree zero has strictly positive expectation. Since the grid extends both ways, $d$ must be even and the roots are in disjoint consecutive pairs by the signs between simple roots.

A strictly negative expectation is a certificate of impossibility. With zero expectation any matching law must be on the roots. The unique possible weights there are obtained from the moments of degrees below $d$, and all moments through $k$ must be checked. In particular at $\sigma=\delta=1/2$ equality in the bound $x^2\ge1/4$ forces support on $\pm1/2$. Equal weights give order three but the fourth moment is $1/16$ instead of $3/16$. Thus testing only strict negative expectations could miss the obstruction.

For rational variance and shift we can interleave the two enumerations on increasing finite windows and use exact rational arithmetic. Each decision terminates by the preceding alternatives. Increasing the degree eventually finds an obstruction, even without the asymptotic theorem. Otherwise we could match arbitrarily many moments. The resulting sequence would be tight by the second moments. Along a weakly convergent subsequence each individual moment converges by uniform bounds on a higher even moment, and support stays on the closed grid. The Gaussian moments determine the law, for example by the everywhere convergent exponential series using the even moments to integrate the hyperbolic cosine. A Gaussian cannot be supported on the grid.

## Reproduction

Run the following commands with Python 3.9 or later and assertions enabled in the code directory.

```
python -B gaussian-grid.py
python -B gaussian-grid.py 1/4 1/2
python -B grid-support.py
```

The first command checks fifteen pairs of exact witnesses, including the equality case. For shifts $0,1/3,1/2$ in that order, standard deviations $1/3,1/2,2/3,3/4,1$ give the rows

$$
               \begin{pmatrix}3&1&1\\3&3&3\\7&5&5\\7&5&5\\11&11&13\end{pmatrix}.
$$

The optional two arguments are **variance** and shift. The second command runs the increasing search for the boundary example. Its output gives indices relative to the shift reduced modulo one. Search can take substantial time for larger inputs. The last command checks 48 finite binomial cases with independent primal and dual conditions.
