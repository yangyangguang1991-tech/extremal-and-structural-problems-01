# Curvature of the trial error and weighted zero radii

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Main article](paper.md) · [Midpoints](midpoints.md) · [Moving projections](moving.md) · [Certificate](curvature-check.py) · [Output](curvature-check.txt)

## Proposed comparison

With $K_p$ and $\mathcal C_p$ as in A023, the proposed inequality is
$$
 K_p(y)<\mathcal C_p\qquad(y>0,\quad 41/50\le p\le 47/50).
$$
This is a further restricted case of [Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The [announcement on page 4](https://arxiv.org/pdf/2612.21879#page=4) does not give a complete list of exponents. We do not assert priority.

The inputs are the continuous profile, first variation and factorization of A023 and the three preceding estimates. Use $Y=\pi p y$, $J=\pi p/\mathcal C_p$ and $J_*=2\pi/c_0$. At a stationary height use $u=p\log|F|$, $k=u_t(0)$, $d=k/Y$, $\ell=\coth Y-1/Y$ and $B=kY/p$. We refine the angular error of the trial product, then estimate the radii of the zeros using weights proportional to their contributions to $k$.

## 1. A uniform gain on the exterior

Let $X$ be the inverse phase. The moving projection argument gives $X'\ge\pi$, $X(q)\le\pi(1+q)$, $X(0)=a>.83\pi$ and complete monotonicity of $X'$. At an exterior point $X(t)$ with $t>0$, split the logarithmic kernel into $\log|q-t|$ and
$$
 V_t(q)=\log\frac{X(q)-X(t)}{q-t}+\log(X(q)+X(t))-2\log X(q).
$$
At $t$ take the continuous value. The first logarithm is convex because the divided difference is the integral of $X'$ at convex combinations of $q$ and $t$, hence completely monotone in $q$ and log convex. The second derivative of the other two terms is
$$
 X''\left(\frac1{X+X(t)}-\frac2X\right)
 +(X')^2\left(\frac2{X^2}-\frac1{(X+X(t))^2}\right).
$$
The first term is nonnegative. The last parenthesis decreases with $X$ and increases with $X(t)$. This proves
$$
 V_t''(q)\ge m(q)=\frac2{(1+q)^2}-\frac1{(1.83+q)^2}.
$$
The function $m$ is positive, decreasing and convex. On a cell of length $p$ centered at $c$, integrate the paired Taylor remainders at $c\pm v$. Convexity gives $m(c+w)+m(c-w)\ge2m(c)$ at every intermediate displacement. Thus the cell integral of $V_t$ exceeds $pV_t(c)$ by at least $p^3m(c)/24$. Use continuity at zero for the first cell.

On a band $l\le p\le P$, in the limit of infinitely many cells this reduces the logarithmic discrepancy by at least
$$
 A_0=\frac{l^3}{24}\left(\sum_{j=0}^{19}m((j+1/2)P)
 +\frac1P\int_{20.5P}^{\infty}m(v)\,dv\right).
$$
Indeed the remaining midpoint values dominate that tail integral by monotonicity. In the finite product use the first $n$ summands of the infinite lower sum. The full-lattice bound for the singular logarithm and the loss from missing negative cells are unchanged. Thus the first-moment upper bound for $J/J_*-1$ in the moving projection proof is multiplied by at most $(1+A_0+A_0^2/2)^{-1}$ in the limit. Only the active exterior cells contribute to the first-moment excess, so the finite bound passes to the limit by Fatou as in A023.

The resulting upper bounds for $\log(J/J_*)$ are as follows.

| $l$ | $P$ | $\Delta$ |
|---:|---:|---:|
| .82 | .86 | .0521 |
| .86 | .88 | .0533 |
| .88 | .89 | .0539 |
| .89 | .90 | .0549 |
| .90 | .91 | .0559 |
| .91 | .92 | .0569 |
| .92 | .93 | .0578 |
| .93 | .94 | .0588 |

Use 1,400 angular cells with the directed cosine and rational power bounds of the moving projection argument. The integral in $A_0$ is $2/(1+20.5P)-1/(1.83+20.5P)$. We have $e^\Delta<1.06061$. The increasing two-coefficient bound of the midpoint proof exceeds 1.06061 at $2Y=1.6$. Consequently a failure of strict comparison would give a positive stationary maximum with $Y<.8$ and a maximizer of integral $J$. The Green and radial inequalities used below hold through this height. Their inputs are the profile comparison for $Y\le1.07$, the increasing quartic $Q$ on this interval up to $.8$, and the real-radius product estimate, whose proof is unchanged.

## 2. Keeping the real normalization

On $L\le Y\le H$ put $e=H^2$. As in the moving projection proof the first disk is excluded by $Q(L)+l d_R/2>\Delta$, where $d_R$ denotes the real lower bound on $[-R,R]$. Write $T=e/R^2$. With $x_w=Y^2/|w|^2$ and $m_w=-Y\Im w/|w|^2$ for the zeros, the stationary product gives
$$
 u(0)\ge-dY^2/2-(T+.021)Y^2/12,\qquad
 |u_x(0)|\le Y^2(1/3+d)/R .
$$
Here $\log S(Y)-Y\ell/2\ge.00487Y^4$ by $1/180-.8^2/945>.00487$. Suppose $d\le x$ for a proposed test value $x$. For $b_0=\pi e^{u(0)}/J$ one has
$$
 b_0\ge b=.57095(1-h+h^2/2-h^3/6),\qquad
 h=\Delta+xe/2+(T+.021)e/12 .
$$
Put $v=(1-xL)/2$. The first variation in A023, before maximizing in $b_0$, now gives the necessary inequality
$$
 1/3-e/45\le x+v^2-(b-v)_+^2+e^2((1/3+x)/R)^2/4 .
$$
Indeed for fixed $d$ the largest value of $b_0(1-dY)-b_0^2$ subject to the lower bound occurs at $\max(b,(1-dY)/2)$. Replacing $Y$ by $L$ only increases the maximum. After adding $d$ the result increases up to $x$, since the derivative is $1-L\max(b,(1-dL)/2)>0$ in either piece. Retain any $K$ for which the test fails, giving $d>K$. Only successful tests are used.

## 3. A convex cost for a weighted inverse radius

Use $M\ge k/p$, initially $H/(3l-e)$ rounded up. This follows from $pB/(1+B)\le Y\ell\le Y^2/3$. For a nonreal zero $w=a_w-ib_w$ below the axis put $\rho=|w|^{-2}$ and $\beta=b_w\rho$. Then $0\le\beta\le M$. At a pair of boundary points $t,-t$ the sum of the two Poisson kernels is
$$
 \frac{2\beta}{\pi}
 \frac{1+t^2\rho}{(1-t^2\rho)^2+4\beta^2t^2}.
$$
On a radial cell $t_-\le t\le t_+$ with $t_+\le1.41R$, the ratio after the prefactor dominates
$$
 f_i(\rho)=\frac{1+t_-^2\rho}
 {1+4M^2t_+^2-(2-t_+^2/R^2)t_-^2\rho}.
$$
In fact $\xi=t^2\rho\le t_+^2/R^2<2$ and $\xi(2-\xi)\ge t_-^2\rho(2-t_+^2/R^2)$. The denominator is positive. Each $f_i$ is increasing and convex on $[0,1/R^2]$ by differentiation.

Take $t_+=i/200$, $t_-=(i-1)/200$, retaining cells through $\min(2.5,1.41R)$. Let $d_i\ge0$ be the real lower bound from the moving projection proof on the interval up to $t_+$. Define
$$
 \Phi(r)=\frac1{100\cdot3.14160}\sum_i d_i f_i(r).
$$
The Green cost $D_Y(w)$ is at least $\beta\Phi(\rho)$ by the Poisson inequality in the lower half-plane. Set $C$ to any positive lower bound for both $\Phi(0)$ and $C_\infty$ of the midpoint proof. Thus $Q(L)+kC\le\Delta$. This may give a contradiction directly, or a new bound $M=(\Delta-Q(L))/(l C)$ rounded up. Previous valid bounds may always be retained.

For disk enlargement to $R'>R$, remove the step of height $d_{R'}$ on $[-R',R']$ for a putative zero inside the larger disk. This costs at most $2R'd_{R'}/\pi$ in the coefficient of $\beta$ since $f_i(0)\le1$. Use zero for the remaining boundary lower bound wherever the old lower bound is below the step. The step itself contributes at least $d_{R'}/2$ by harmonic measure. A real zero in the disk has its full boundary charge. Consequently the necessary test, whenever the coefficient in parentheses is nonnegative, is
$$
 Q(L)+KL(C-2R'd_{R'}/\pi)+l d_{R'}/2\le\Delta.
$$
The certificate rounds the loss upwards. This test changes the radius only on a strict contradiction.

For the final radius define the probability distribution with mass $p\beta/k$ at each $\rho$ for the nonreal zeros and mass $k_0/k$ at zero for the exponential term. Real zeros have no such mass. The inner factorization gives total mass one and $K>0$ makes the normalization legitimate. If $\Phi(0)\le C_\infty$, Jensen and the full Green charge give
$$
 Q(L)+k\Phi(\mathbb E\rho)\le\Delta .
$$
For a test $r$ in $[0,1/R^2]$, $Q(L)+KL\Phi(r)>\Delta$ implies $\mathbb E\rho<r$. Keep $W=\min(T,er)$ in this case and otherwise use $T$, retaining any better earlier test at this final radius. Thus $Y^2\mathbb E\rho\le W$. The program rounds each summand of the discrete cost down and uses an additional unit per summand for an upper test at zero.

## 4. Applying the weighted bound twice

Put $B_0=B-\sum_w m_w$. In the probability just used, the weights are $m_w/B$ and $B_0/B$. From the odd half difference of the canonical product and Jensen,
$$
 -\tfrac12\log |F^*(iY)/F(iY)|
 \ge B_0+\sum_w\frac{m_w}{1+x_w}\ge\frac B{1+W}.
$$
Thus in the projection estimate we can use $E(B)=(1-e^{-2B/(1+W)})/2$. For the second application define
$$
\begin{gathered}
 D=\min\left\{\frac l{3l-e},\frac{\Delta-Q(L)}{LC}\right\},
 \qquad U=De/l,\qquad j_0=T-\frac{T^2}{3(1+T+2U)},\\
 \ell_*=\frac13-\frac{L^2}{45}+\frac{2e^2}{945}.
\end{gathered}
$$
Drop the second term defining $D$ at $L=0$. The earlier slope bound gives $K\le d\le D$ and $B\le U$. Expanding the Euler product fractions through the positive quadratic remainder gives $\ell/Y\le\ell_*$. Use $b(d)=(1+T+2de/l)\ell_*-d$ in the modulus estimate of the moving projection proof.

For $x=x_w$, $m=m_w$ and $z=x+2m$, the stationary logarithm bound yields
$$
 \log(1+z)-m-\frac{x+m}{1+z}
 \le\frac{j_0 x+2xm}{2(1+z)} .
$$
Indeed keep the negative cubic term from that bound, use $z^3\ge x^3$, and maximize $x-x^2/(3(1+T+2U))$ on $[0,T]$. The two weighted estimates are
$$
\begin{aligned}
 p\sum_w\frac{x_w}{1+z_w}
 &\le Y^2\left(\ell_*-\frac d{1+W+2U}\right),\\
 p\sum_w\frac{x_w m_w}{1+z_w}
 &\le dY^2\frac W{1+W}.
\end{aligned}
$$
For the first subtract the terms $pB_0+p\sum m_w/(1+z_w)$ from $Y\ell$ and use Jensen for the reciprocal, since the weighted average of $z_w$ is at most $W+2U$. For the second use $z_w\ge x_w$ and concavity of $x/(1+x)$.

Consequently in the last endpoint test of the moving projection proof replace its right side by
$$
 \frac14\left(j_0\left(\ell_*-\frac d{1+W+2U}\right)+\frac{2dW}{1+W}\right)-.00487L^2 .
$$
This follows on subtracting $(Y\ell+kY)/2$ from $u(iY)-u(0)$ and applying the preceding bounds. On the left replace $T$ by $W$ only in the estimate for the odd half difference and its rational lower bound. Keep the actual radius bound $T$ in the projection costs. The comparison remains concave minus an affine function of $d$, so testing $K$ and $D$ suffices. All required signs are checked before using the projection moments.

## 5. A sharper projection and a mixed term

We give the final test used in all eight bands. In the preceding estimate the term $2xm$ can be reduced to $2xm/(1+z)$ inside the numerator. Indeed
$$
 z^3-x^3=6xmz+8m^3\ge6xmz.
$$
Keeping this part of the cubic step before bounding the coefficient of $x$ gives the reduction. In the weighted sum use the increasing concave function $x/(1+x)^2$ on $[0,T]$, since $T<1$. Thus replace $2dW/(1+W)$ in the last display by $2dW/(1+W)^2$.

Take $c=.35$, $m=\min(t,2)$, $\lambda=m^2/4$, $r=2cH/R$, $A=2ceD/(l(1-r))$ and
$$
 \sigma=\min\{r^2/3,\ 2(2cHM)^2/3\}.
$$
Use the bound $M$ from the last charge test. For an individual zero the denominator of the geometric mean of the normalized phase derivatives at opposite displacements $v,-v$ is
$$
 \sqrt{(1-v^2\rho)^2+4v^2\beta^2}\le1+2v^2 M^2,
$$
since $0\le v^2\rho<1$. It is also at most $1+v^2/R^2$. Cauchy-Schwarz and the same integral average as in the moving projection estimate therefore allow $1+\lambda\sigma$ in the geometric mean bound in place of $1+r^2/3$. The exponential term has denominator one.

In $P_0(d),P_1(d)$ of the moving projection argument use $\sigma$ for $r^2/3$, $D$ for $D_*$ and the refined $b(d)$ above. The leading gain, after dividing by $m^2Y^2$, actually has denominator $1+\lambda(\sigma+2cde/l)$ in its positive term. The modulus cost has denominator $1-\lambda r^2$. Keep the full angular cost. Subtracting the coarser bound gives a further gain of at least $(1-\lambda)N(d)$, where
$$
 N(d)=\frac{cd(\sigma+2cKe/l)}{(1+\sigma+2cDe/l)^2}
       +\frac{c^2 b(d)r^2}{2(1-r^2)} .
$$
For the positive term subtract the reciprocals, bounding the product of denominators from above. For the cost use $1/(1-\lambda r^2)\ge1$ in the positive difference. The tail gain uses $1+\lambda\sigma\ge1$ in the numerator of the derivative and $1+\sigma$ in the denominator before adding the displacement term. Thus it still gives $P_1$.

The extra moment has the uniform lower bound
$$
 \mathbb E[m^2(1-\lambda)]\ge
 \frac4\pi\int_0^{.894}\left(v^2-\frac{v^4}{4(1-v^2)}\right)\,dv>.20.
$$
Indeed the unnormalized density is bounded below by that at exponent one and its integral above by $\pi/4$. Substitute $v=t/\sqrt{1+t^2}$ and truncate below $2/\sqrt5$. The primitive is $5v^3/12+v/4-\operatorname{arctanh}(v)/4$. The last inverse hyperbolic tangent is below $1.45$ by the positive series for $e^{2.9}$.

In full, the required contradiction on each surviving rectangle is
$$
\begin{aligned}
 &\frac{-\log(1-pE(B)/(1+p))-pB/2}{Y^2}
     +.422 P_0(d)+.0229 P_1(d)+.20N(d)\\
 &\qquad >
 \frac14\left(j_0\left(\ell_*-\frac d{1+W+2U}\right)+\frac{2dW}{(1+W)^2}\right)-.00487L^2 .
\end{aligned}
$$
The extra term $N$ is affine in $d$ and nonnegative. Hence concavity and the rational endpoint tests apply as before. At $t=0$ use the original zero displacement estimate without division by $m^2$.

Run **python -B curvature-check.py** beside **green-check.py** and **moving-check.py** with assertions enabled. There are 320 height cells in each of eight exponent bands. These comparisons depend on the analytic inputs stated above. See Parts IX and X for the next estimates.
