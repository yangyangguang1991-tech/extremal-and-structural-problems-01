# A uniform strict bound for small exponents and small scaled heights

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A018

We prove a local comparison without using zero asymptotics, uniqueness of the extremizer or the limit of the real point constant. For $0<p\le1/8$ and $0<Y=\pi p y\le0.0015$ we obtain $\log(S(Y)K_p(y)/\mathcal C_p)<0.161Y^2<\log S(Y)$. The proof details the singular first variation and incorporates the average over real projections used in [companion note PC-ESP-01-A019](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A019/paper.md).

## The point evaluation problem

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ whose restrictions to the real line are in $L^p$. Write $S(a)=\sinh(a)/a$ with $S(0)=1$, and put

$$
 K_p(y)=\frac1{S(\pi p y)}\sup_{0\ne F\in PW_\pi^p}
             \frac{|F(iy)|^p}{\int_{\mathbb R}|F|^p},
 \qquad \mathcal C_p=K_p(0).
$$

[Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57) asks whether $\sup_{y\ge0}K_p(y)$ is $\mathcal C_p$ for $0<p<2$ and $p/2$ for $p\ge2$. Their equation (9.2) gives $K_p(y)\to p/2$ at infinity. Their formulation corrects the earlier conjecture attributed to Korevaar. [Ortega-Cerda, Radchenko and Seip, p. 4](https://arxiv.org/pdf/2612.21879#page=4) report verifying Conjecture 9.3 for $p>2$ and some additional exponents. They do not list those additional exponents there. We make no claim of priority for the cases they report. At $p=2$ the Paley–Wiener reproducing kernel gives $K_2(y)=1$ identically.

We use the classical half-plane estimates also used in the proof of (9.2). In particular $e^{\pm i\pi z}F(z)$ belongs to $H^p$ in the corresponding upper or lower half-plane. To see the boundedness needed below, apply the Hardy power-mean bound on each horizontal line. Integration over a disk of radius one and subharmonicity give $\sup_{\mathbb R}|F|^p\le C_p'\int|F|^p$. The Bernstein inequality for complex translates, or the half-plane Poisson estimate with these boundary values, gives $|F(x+iv)|\le e^{\pi|v|}\sup_{\mathbb R}|F|$.

Write $Y=\pi p y$, use the variable $z=\pi p z_{\rm old}$ and put $J=\pi p/\mathcal C_p$. In these coordinates $J$ is the least integral of $|F|^p$ at type at most $1/p$ with $F(0)=1$. The supremum of $|F(iY)|^p$ under $\int_{\mathbb R}|F|^p=J$ is $S(Y)K_p(y)/\mathcal C_p$. We keep $y\ge0$, since conjugate reflection covers negative heights.

## Extremizers and the boundary logarithm

Choose $F$ extremizing at $iY$ with $\int |F|^p=J$. Every function of this type and integral has modulus at most one on the real line by real translation, hence its $p$th power modulus is at most $e^{|\Im z|}$ in the plane. This proves existence by normal families and Fatou's lemma, with rescaling if needed. A maximizer at zero can be made real on the line by normalizing its value and taking its real symmetric part. Its supremum on the horizontal line through $iY$ is at least one by reflection and the three-lines theorem. Real translation therefore gives

$$
 u=p\log|F|,\qquad W(x)=|F(x)|^p,\qquad
 u(iY)=\log\frac{S(Y)K_p(y)}{\mathcal C_p}\ge0 .
$$

For any nonzero function $H$ of the same class with $H(0)\ne0$ put $U=p\log|H|$. The logarithmic Poisson bound on $e^{iz/p}H(z)$ in the upper half-plane gives

$$
 \mathrm{pv}\int\frac{U(0)-U(x)}{x^2}\,dx\le\pi(1-U_t(0)),
$$

where $t$ denotes the upward coordinate. Subtract $U(0)$ at $it$, divide by $t$ and let $t\downarrow0$. Symmetric integration removes the linear term near zero. The tail is controlled by logarithmic integrability for bounded analytic functions. Averaging with the reflected bound gives the same inequality with right side $\pi$.

## Two elementary bounds

Take a real-point extremizer $H(0)=1$, $w=|H|^p$, $r=J/4$ and $w_*(x)=\min(1,r^2/x^2)$. The two masses are $J$. The tangent inequality for $-\log$ gives

$$
 \pi\ge\int\frac{-\log w}{x^2}\,dx\ge
 \int\frac{-\log w_*}{x^2}\,dx=4/r=16/J .
$$

Indeed the tangent correction $(w_*-w)/(x^2w_*)$ is at least $(w_*-w)/r^2$ inside and equals it outside. Hence $J>5$.

For a function $L$ normalized by $\int|L|^p=J$, a zero $w$, and $R>0$, replace $|x-w|$ by $|x-\Re w|$ and integrate the excess over $R^{-p}$ using $|L|\le1$. This gives

$$
 \int |L(x)/(x-w)|^p\,dx
 \le R^{-p}\left(J+\frac{2Rp}{1-p}\right).
$$

Setting $R=J/2$ allows the division constant $M=(2/J)(1-p)^{-1/p}<1.17$ for $p\le1/8$, by monotonicity of $-\log(1-p)/p$ and $0.4(8/7)^8<1.17$. Homogeneity removes the normalization.

## The cost of the imaginary component

We use a constant $M$ such that if $L$ has a zero $w$, then

$$
 \int |L(x)/(x-w)|^p\,dx\le M^p\int|L|^p .
$$

Division removes the zero without increasing type. For $L=F$, optimality at $iY$ gives $|w-iY|\ge1/M$. Assume $Y<1/M$ and rotate so that $F(0)>0$. Write $F^*(z)=\overline{F(\bar z)}$ and $F=F_1+iF_2$ with $F_1=(F+F^*)/2$, $F_2=(F-F^*)/(2i)$. Put

$$
 u_0=u(0),\quad \omega_0=e^{u_0},\qquad
 \epsilon=J^{-1}\int |F|^{p-2} F_2^2 .
$$

At real zeros the integrand is defined to be zero. Vary the quotient in the real direction $iF_2$. The bounded ratio on the line justifies differentiation and gives

$$
 \epsilon=\Re\frac{iF_2(iY)}{F(iY)},\qquad
 \Re\frac{F^*(iY)}{F(iY)}=1-2\epsilon.
$$

For $0<p<2$, concavity applied to $F_2^2/|F|^2$ with probability $W\,dx/J$ gives $\int|F_2|^p\le J\epsilon^{p/2}$. Apply the division bound to $F_2/z$ and use optimality at $iY$. It follows that $\epsilon\le MY\sqrt\epsilon$. In particular for $\epsilon<1/2$,

$$
 A=\epsilon/Y^2\le M^2,\qquad
 \frac{u(iY)-u(-iY)}2\le-\frac p2\log(1-2\epsilon)
 \le p\epsilon\left(1+\frac{\epsilon}{1-2\epsilon}\right).
$$

A more precise bound at zero follows by averaging real projections. Give $-\pi/2<\theta<\pi/2$ density proportional to $\cos^{p+2}\theta$. If $a^2+b^2=1$ then

$$
 \mathbb E|a+b\tan\theta|^p=a^2+\frac{b^2}{p+1}.
$$

Indeed, write $(a,b)=(\cos\phi,\sin\phi)$. After multiplying by the density, the numerator integrates $|\cos(\theta-\phi)|^p\cos^2\theta$. Translate over a full period $\pi$ and expand the square. The cross term vanishes by oddness, and integration by parts gives $\int\cos^p\theta\sin^2\theta=\int\cos^{p+2}\theta/(p+1)$ on this interval. Use $J\omega_0\le\int |F_1+F_2\tan\theta|^p$ and Tonelli's theorem with $(a,b)=(F_1,F_2)/|F|$. Thus

$$
 e^{u_0}\le1-\frac{p\epsilon}{1+p},\qquad
 \frac{u_0+(u(iY)-u(-iY))/2}{Y^2}
 \le pA\left(\frac p{1+p}+\frac{\epsilon}{1-2\epsilon}\right).
$$

## First variation below exponent one

Suppose $0<p<1$ and $F(0)\ne0$. Set

$$
 g=F'/F,\qquad v=u_x(0),\qquad k=u_t(0),\qquad
 \lambda=\frac{u_t(iY)-k}{Y}.
$$

The variation $\Psi=(F'-g(0)F)/z$ has a removable singularity at zero. We justify the identity

$$
 J\lambda=-\int\frac{W'(x)-vW(x)}x\,dx
 =\mathrm{pv}\int\frac{\omega_0-W(x)+vxW(x)}{x^2}\,dx .
$$

The $p$th powers of the suprema of $F$ and $F'$ on the intervals $[j,j+1]$ are summable. In fact the unit disk submean inequality and Cauchy estimates bound each term by a constant depending on $p$ times $\int W(x)/(1+(x-j)^2)\,dx$. To see this, bound $|F|^p$ off the line by the corresponding Poisson integral times $e^{|\Im z|}$ on disks of radius two about the interval. Integrating the Poisson kernel in the horizontal variable gives at most one for $|x-j|\le6$, and a constant times $(x-j)^{-2}$ elsewhere. Thus $\Psi$ belongs to the same space.

We also need $\int |F|^{p-1}|\Psi|<\infty$. Near zero this follows from nonvanishing. Elsewhere use

$$
 |F|^{p-1}|F'|\le |F_1|^{p-1}|F_1'|+|F_2|^{p-1}|F_2'|
$$

almost everywhere, omitting zero components. For $T=F_1,F_2$ with $T'$ nonzero as a function, the number of real critical points on $[j,j+1]$ is $O(1+|j|)$ by Jensen's zero count for $T'$ on disks centered at a fixed nonzero value point. On each monotonicity interval $\int|T|^{p-1}|T'|\le2\sup|T|^p/p$. The divisor $|x|$ compensates for the count on distant intervals. Compact intervals use the same variation bound away from zero.

Now $\big||1+h|^p-1\big|\le C_p'|h|$ permits dominated convergence for the real variation. On the evaluation side the logarithmic derivative is $p\Re[(g(iY)-g(0))/(iY)]=-\lambda$, giving the first equality. Locally $W$ is absolutely continuous, including at real zeros. Integrate by parts on the two sides with $W-\omega_0$ and a symmetric cutoff. The linear terms cancel at zero and boundedness removes the outer terms. This proves the second equality.

## Curvature and remainder

Put $w=W/\omega_0$, $w_0=(1+(\pi\omega_0 x/J)^2)^{-1}$ and $D(s)=s-1-\log s$. These weights have the same integral. Since $D'(w_0)=-(\pi\omega_0 x/J)^2$, the tangent term integrates to zero after division by $x^2$. Integration by parts gives

$$
 \int D(w)\frac{dx}{x^2}\ge\int D(w_0)\frac{dx}{x^2}
 =\pi^2\omega_0/J .
$$

Use the averaged logarithmic bound with $H=F$. Thus the contribution from $\omega_0-W$ to $\lambda$ is at most $\pi\omega_0/J-(\pi\omega_0/J)^2\le1/4$.

The disk of radius $R=0.8$ is zero-free by $1/M-Y>R$. The function $1-u$ is positive harmonic there. Harnack's inequality and $u(iY)\ge0$ give $1-u_0\le(R+Y)/(R-Y)<1.01$. Its circular Fourier coefficients yield

$$
 u(z)=u_0+\Re\sum_{j\ge1}b_jz^j,\qquad |b_j|\le2.1R^{-j}.
$$

By translation optimality $u_x(iY)=0$. Summing the differentiated series from $j=2$ and $j=3$, respectively, gives

$$
 |v|\le 7Y,\qquad |\lambda-u_{tt}(0)|\le13Y .
$$

For example, divide each tail by its indicated power of $Y$ and bound by $2.1R^{-m}(m-(m-1)Y/R)/(1-Y/R)^2$ for $m=2,3$. On $|x|\le1/5$, $|W'|\le2.1R^{-1}(1-1/(5R))^{-2}<4.7$. Hence

$$
 \left|\mathrm{pv}\int W(x)\frac{dx}x\right|\le0.4\cdot4.7+\log(1+5J)<1.1J .
$$

Subtract $W(0)$ inside. Outside, the two signs oppose each other, and either contribution is largest when a unit density fills the nearest interval of length $J$. The last inequality follows at $J=5$ and improves thereafter. Thus $u_{tt}(0)\le1/4+21Y$.

Here $\epsilon<0.000004$, so the average over projections gives $(u_0+(u(iY)-u(-iY))/2)/Y^2<0.0191$. In the symmetric average the terms of order four and higher contribute at most $2.1(Y/R)^4/(1-(Y/R)^2)<6Y^4$. We obtain

$$
 u(iY)\le(1/8+10.5Y+0.0191+6Y^2)Y^2
 <0.161Y^2<Y^2/6-Y^4/72\le\log S(Y).
$$

The last step uses $S(Y)\ge1+Y^2/6$. This proves the stated rectangle, with separate upper bounds on exponent and scaled height.
