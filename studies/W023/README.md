# Evaluation on the imaginary axis at small exponents

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W023 · First edition

The main article treats exponents through $2/9$. At positive height the subsequent arguments compare the evaluation norm with its real-axis value. A stationary-height estimate reaches $1/3$, and a midpoint estimate over the full zero set reaches $7/10$. A moving real projection gives the proposed extension to $41/50$, curvature estimates to $47/50$ and the shifted trial zeros to $1.06$.

[Shifted trial zeros through 1.06](../../articles/PC-ESP-01-A023/paired.md)

[Extension through 47/50](../../articles/PC-ESP-01-A023/curvature.md) · [Certificate](../../articles/PC-ESP-01-A023/curvature-check.py)

[Extension through 41/50](../../articles/PC-ESP-01-A023/moving.md) · [Certificate](../../articles/PC-ESP-01-A023/moving-check.py)

[Extension through one third](../../articles/PC-ESP-01-A023/stationary.md) · [Certificate](../../articles/PC-ESP-01-A023/slope-certificate.py)

## Scope of the combined argument

The conformal inequality in A017 and the continuous profile developed in A023 enter at different stages. A019 provides an alternative normalization, while A020 and A022 give other estimates. The height cutoffs vary with the argument. At the common endpoint $1/3$ both comparisons are strict for positive height.

[All zeros and the range through 7/10](../../articles/PC-ESP-01-A023/midpoints.md)

## Articles and computations

The notation and programs in the main text follow A023. Each article below links to its complete argument, sources and reproduction instructions.

- [A023 · Analytic moments and the all-height comparison up to exponent 2/9](../../articles/PC-ESP-01-A023/README.md) · [Full text](../../articles/PC-ESP-01-A023/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A023/code/README.md)
- [A017 · A conformal dual estimate for evaluation on the imaginary axis](../../articles/PC-ESP-01-A017/README.md) · [Full text](../../articles/PC-ESP-01-A017/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A017/code/README.md)
- [A019 · Small-exponent moment estimates and angles of zeros](../../articles/PC-ESP-01-A019/README.md) · [Full text](../../articles/PC-ESP-01-A019/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A019/code/README.md)
- [A020 · Two trial estimates and the all-height comparison up to exponent 1/18](../../articles/PC-ESP-01-A020/README.md) · [Full text](../../articles/PC-ESP-01-A020/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A020/code/README.md)
- [A021 · Convexity of the phase density and the all-height bound up to exponent 1/8](../../articles/PC-ESP-01-A021/README.md) · [Full text](../../articles/PC-ESP-01-A021/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A021/code/README.md)
- [A022 · An exterior Holder inequality and the all-height bound up to exponent 1/6](../../articles/PC-ESP-01-A022/README.md) · [Full text](../../articles/PC-ESP-01-A022/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A022/code/README.md)

## Main text

We prove $K_p(y)<\mathcal C_p$ for $0<p\le2/9$ and every $y>0$. A tilted analytic moment gives the real-axis comparison $\mathcal C_p\ge c_0p/(2(1+0.1502p^2))$. The local proof combines the exact real projection average, a bound on the odd part of a canonical product and an exterior integral estimate. We include the phase and exterior arguments of [companion note PC-ESP-01-A021](../../articles/PC-ESP-01-A021/paper.md) and [companion note PC-ESP-01-A022](../../articles/PC-ESP-01-A022/paper.md).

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

The proof below incorporates the single-point argument of [companion note PC-ESP-01-A017](../../articles/PC-ESP-01-A017/paper.md) and the local estimates of [companion note PC-ESP-01-A019](../../articles/PC-ESP-01-A019/paper.md). We give the underlying calculations here to make the ranges and dependencies explicit. The local analysis uses its own $u,W,M,k,\mu$ and $L$, independently of the folded measures. The all-height conclusion concerns the strict maximum at height zero. It gives no monotonicity assertion on the rest of the ray.

## Profile and two folded measures

We use $c_0=\lim_{p\downarrow0}2\mathcal C_p/p$, $J_*=2\pi/c_0$ and the following properties proved in the appendices. Let $a=2c$, $\alpha=c c_0$, $B=\pi/(2\alpha)$ and let $y_0,v_0$ be the even and odd solutions of

$$
 Z''+\left(c^2+\frac d{1-x^2}\right)Z=0,\qquad
 y_0(0)=v_0'(0)=1,\qquad y_0(1)=0.
$$

The even solution is positive on $[0,1)$, $b=-y_0'(1)$, $v_0(1)=1/b$ and $b^2=\pi\alpha d$. In particular $v_0>0$ on $(0,1)$ by $(v_0/y_0)'=1/y_0^2$. It is concave there, so $1/b\le v_0(x)/x\le1$. The spectral enclosures below give

$$
 \begin{gathered}
  2.63<a<2.64,\quad 0.60<d<0.61,\quad b<2,\quad B<1.05,\\
  1.1419<c_0<1.14191,\qquad
  \beta/2=(c^2+d)/(12c^2)<0.11237 .
 \end{gathered}
$$

Set $\sigma_X=\sqrt{1-X^2/a^2}$ for $|X|\le a$, and $\sigma_X=i\sqrt{X^2/a^2-1}$ otherwise. For the function $G$ of the appendices let

$$
 w(X)=|G(\sigma_X)|,\qquad d\omega=w(X)\,dX/J_*,\qquad J_*=\int w=2aB .
$$

Thus $w(ax)=|v_0(x)/x|^2$ for $x>0$, with continuation from below for $x>1$. The probability $\omega$ is even. Folding by absolute value and changing to $r=\sigma_X$ inside and $t=-i\sigma_X$ outside gives the two measures

$$
 \begin{aligned}
 d\mu(r)&=\frac{G(r)r}{B\sqrt{1-r^2}}\,dr,\qquad
 d\nu(t)=\frac{tM(it)}{B(1+t^2)}\,dt,\\
 H(r)&=\sqrt{1-r^2}\,G(r),\qquad
 M(it)=\frac{2t}\pi\int_0^1\frac{H(r)}{r^2+t^2}\,dr.
 \end{aligned}
$$

For $s>0$ let $P_s(dt)=2s\,dt/(\pi(s^2+t^2))$ on $t>0$. We use $P_s g$ for its integral against $g$. The measure identity in the continuous comparison reads

$$
 \int P_r g\,d\mu(r)+\int g\,d\nu=P_1 g .
$$

## A comparison on the real radius

Suppose $0\le Y\le1.07$ and set $s=\sqrt{1+Y^2/a^2}=1+h$, $k=1-h$. Thus $0\le h<0.08$. Define an even probability $\omega_s$ by its folded parts

$$
 k\mu,\qquad k\nu+P_s-kP_1 .
$$

Indeed $P_s\ge P_1/s$ and $1/s-k=h^2/s$. For $0<u\le1$ we claim

$$
 K(s,u)\ge kA(u),\qquad K(r,u)=\log\left|\frac{r+u}{r-u}\right|,
 \qquad A(u)=\int K(r,u)\,d\mu(r) .
$$

Write $x=\sqrt{1-u^2}$. The principal value identity in the continuous comparison gives $(K(1,u)-A(u))'=\pi u\Im M(u+i0)/(B(1-u^2))$. Substituting $\Im M=xG(u)\tan\theta(u)$ and $\tan\theta(u)=y_0(x)/(\alpha v_0(x))$ gives

$$
 A'(u)=\frac{2(1-L)}{1-u^2},\qquad L=\frac{u y_0(x)v_0(x)}x .
$$

Here $L\ge u^3/2$. Indeed the finite Fourier identity for $y_0(x)/(1-x^2)$ makes this ratio the normalized average of $\cos(cxt)$ with positive weight $y_0(t)$ on $[-1,1]$. It decreases to $b/2$ on $[0,1]$. Use also $v_0(x)/x\ge1/b$. If $u\ge0.88$, the potential on $[0,x]$ is less than $2.54$. Integrating twice with $y_0(t)\le1$ and $v_0(t)\le t$ gives $y_0(x)\ge1-1.27x^2$ and $v_0(x)/x\ge1-0.43x^2$. As $u\ge1-0.54x^2$, we have $1-L\le2.5(1-u^2)$.

Put $\lambda=1-s^{-2}$ and $D=1-u^2/s^2$. The desired derivative comparison is equivalent to

$$
 \lambda u^2/D\le h^2+(1-h^2)L.
$$

For $u\le0.34$ the left side is at most $2.3hu^2$, and the right side is at least $h^2+0.49u^3$. Maximizing the cubic difference gives $2.3hu^2-0.49u^3\le8h^3\le h^2$. On $[0.34,0.88]$ the quotient $\lambda/D$ increases with $s$. For $s=1.08$ the concave function $u(1-u^2/s^2)$ exceeds $2\lambda$ at both endpoints, so the left side is at most $u^3/2$. For $0.88\le u<1$ we have $D<0.34$, whence $(1-h^2)(1-L)\le(1-u^2)/D$. Integration from zero and passage to the endpoint prove the claim.

## A single complex evaluation

Map the right half-plane to the plane cut along $(-\infty,-a]$ and $[a,\infty)$ by

$$
 z(\xi)=a\frac{\xi^2-1}{\xi^2+1},\qquad
 \sigma(\xi)=\frac{2\xi}{1+\xi^2},\qquad
 \xi_*=e^{i\arctan(Y/a)}.
$$

Then $1-z^2/a^2=\sigma^2$, $\Re\sigma>0$, $|\Im z|\le a\Re\sigma$, $z(\xi_*)=iY$ and $\sigma(\xi_*)=s$. Put $\xi_X=\sqrt{(a+X)/(a-X)}$ inside the gap. We have

$$
 \mathcal K(\xi_*,q)\ge k\int_{|X|<a}\mathcal K(\xi_X,q)\,d\omega(X),
 \qquad
 \mathcal K(\xi,q)=\log\left|\frac{\xi+\bar q}{\xi-q}\right|
 \quad(\Re q>0).
$$

For $q>0$ put $u=2q/(1+q^2)$. The left side is $K(s,u)/2$. Pairing $\xi_X$ with its reciprocal gives the sum $K(r,u)$, so the real-radius comparison applies. In either quadrant the difference is harmonic except for a possible positive infinite pole at $\xi_*$. Its boundary values vanish on the imaginary axis away from zero. At zero and infinity the integral tends to zero since $\mathcal K(t,q)\le\mathcal K(t,|q|)$ for real $t>0$ and $A(u)\to0$ as $u\to0$. On compact subintervals of the positive ray the logarithmic potential is continuous by local boundedness of the density in $\xi_X$. The minimum principle proves the assertion. Divide by $2\Re q$ and approach $it$ normally, or multiply by $q/2$ and take $q\to+\infty$ on the real axis. Fatou's lemma gives the same comparisons for $\Re\xi/|\xi-it|^2$ and $\Re\xi$.

For a nonzero admissible $F$ set $b_F(X)=p\log|F(X)|-\log w(X)$. Let $b_e(t)$ denote its average over $X=\pm a\sqrt{1+t^2}$. The function $e^{-a\sigma/p}F(z(\xi))$ is bounded. Its half-plane factorization gives

$$
 p\log|F(z(\xi))|-\log|G(\sigma(\xi))|
   =\mathcal P_\xi b_F-V(\xi).
$$

Here $\mathcal P_\xi$ integrates the boundary function $b_F(z(iu))$ against harmonic measure, and $V$ is a positive sum or integral of the three kernels just compared. The linear terms $a\Re\sigma$ cancel by the Poisson representation of $\log|G|-a\Re\sigma$. This representation pulls back through $\sigma$ by uniqueness for bounded data and monotone convergence applied separately to the two signs. The boundary logarithm of a nonzero bounded analytic function is integrable against harmonic measure. The weight term is integrable by its logarithmic growth and the rational boundary map.

The involution $\xi\mapsto1/\bar\xi$ fixes $\xi_*$ and sends $z$ to $-\bar z$. Thus $\mathcal P_{\xi_*}b_F=P_s b_e$ and the average at $\xi_X,\xi_{-X}$ is $P_r b_e$. Indeed after pairing, the boundary function is $b_e(|\sigma(iu)|)$, so the same pullback argument applies. If $F(iY)\ne0$, then $V(\xi_*)$ is finite and dominates $k$ times the inner integral of $V$. Combining the preceding identities with the folded measure identity yields

$$
 p\log|F(iY)|-\log G(s)\le\int b_F\,d\omega_s .
$$

This compares the value at $iY$ itself. No symmetry of $F$ is required. With $R_s=d\omega_s/d\omega$, Jensen's inequality applied to $|F|^p/(wR_s)$ yields

$$
 \frac{|F(iY)|^p}{\int |F|^p}\le\frac{G(s)}{J_*}
       \exp\left(\int R_s\log R_s\,d\omega\right).
$$

The estimate holds trivially when $F(iY)=0$. The entropy is finite by the next calculation.

## Entropy of the displaced measure

On the outer part we have

$$
 f(t)=\frac{d\nu}{dP_1}=\frac{\pi t M(it)}{2B}
 =\frac1B\int_0^1 H(r)\frac{t^2}{r^2+t^2}\,dr .
$$

As $t\to\infty$, $M(it)=\sqrt{1+t^2}\,w(a\sqrt{1+t^2})$ and $w(X)\sim2/(c_0 X^2)$ give $f(\infty)=1/a$. Thus $\int H=B/a$. Under density $aH/B$ the mean of $r^2$ is at most $a\pi/(16B)=a^2c_0/16<1/2$, by $G(r)\le1$ and $\int_0^1 r^2\sqrt{1-r^2}\,dr=\pi/16$. Jensen's inequality gives the first of the bounds

$$
 f(t)\ge\frac1a\frac{t^2}{t^2+1/2},\qquad f(t)\ge0.08\min(t,1).
$$

For the second integrate only over $0<r<1/2$, where $G(r)\ge1/b^2>1/4$. This gives $f(t)\ge(\sqrt3/(8B))t\arctan(1/(2t))$. Use $\arctan(1/2)>0.46$ up to $t=1$ and monotonicity thereafter.

Write $R_s=k+b_1+b_2$ with both corrections zero inside and, outside,

$$
 b_1=\frac{s-1/s}{f}\frac{t^2}{s^2+t^2},\qquad
 b_2=\frac{h^2}{sf}.
$$

We have $0\le b_1\le2ah$, $\int b_1\,d\omega=h/s$, and $b_2\,d\nu=(h^2/s)dP_1$. The stronger moment bound above gives

$$
 \int b_1^2\,d\omega\le4ah^2\int\frac{t^2(t^2+1/2)}{(1+t^2)^2}\,dP_1
 =\frac{7a}{4}h^2 .
$$

Indeed $t=\tan\theta$ makes the last average the sum of the averages of $\sin^4\theta$ and $\sin^2\theta\cos^2\theta/2$. For $\Phi(v)=v\log v-v+1$, Taylor's theorem gives

$$
 \int\Phi(k+b_1)\,d\omega
 \le\frac{\int(b_1-h)^2\,d\omega}{2k}
 \le\frac{1+7a/4-2/s}{2k}h^2\le2.05h^2 .
$$

The increase on adding $b_2$ is at most $(h^2/s)P_1\log R_s$ by convexity, using the outer value of $R_s$. Here $k+b_1\le1+4.28h$ and $b_2\le0.08\max(1,1/t)$. Bounding the density by $2/\pi$ up to 1 and using the mass $1/2$ above 1 gives

$$
 P_1\log R_s\le0.295+0.04+
  \frac2\pi(1.08\log1.08-0.08\log0.08)<0.53.
$$

The last term integrates $\log(1+0.08/t)$ on $(0,1)$. Consequently $\int R_s\log R_s\,d\omega\le2.58h^2$.

## The resulting global bound

The positive phase measure $dN$ in the appendix gives

$$
 \log G(s)=\int_a^\infty\log(1+Y^2/t^2)\,dN(t)\le\beta Y^2/2 .
$$

The quadratic coefficient follows by differentiating at zero. The Euler product and $\log(1+x)\ge x-x^2/2$ for $x\ge0$ give $\log S(Y)\ge Y^2/6-Y^4/180$. On rescaling the single-point bound by $\pi p/S(Y)$ we obtain, up to $Y=1.07$,

$$
 \begin{aligned}
 \log\frac{c_0p}{2K_p(y)}&\ge(1/6-0.11237)Y^2-Y^4/180-2.58h^2\\
 &\ge (1/6-0.11237)Y^2-
 \left(\frac1{180}+\frac{2.58}{4\cdot2.63^4}\right)Y^4 .
 \end{aligned}
$$

For a uniform coefficient use the first line and $h^2=Y^2h/(a^2(2+h))$. The coefficient is at least

$$
 \frac16-0.11237-\frac{1.07^2}{180}
              -\frac{2.58\cdot0.08}{2.63^2\cdot2.08}>\frac1{30}.
$$

For $Y\ge1.07$ the [Hardy estimate used by Brevig and collaborators](https://arxiv.org/pdf/2210.13922#page=57) gives

$$
 K_p(y)\le\frac p{2(1-e^{-2Y})}<1.13335\,p/2 .
$$

Indeed point evaluation at $iy$ in the upper half-plane has power bound $1/(4\pi y)$ before undoing the exponential twist. This also follows by mapping the disk center to $iy$ and including the analytic $1/p$ power of the conformal derivative in the disk mean inequality.

## Trial zeros at midpoints of the phase

Write $X(q)=N^{-1}(q)$ on the outer ray, with $X(0)=a$. For $n\ge1$ put $T_n=X(np)$, $\xi_j=X((j-1/2)p)$. In $\Re s>0$ form the analytic difference

$$
 A(s,u)=\log(1-a^2(1-s^2)/u^2),\qquad
 Z_n(s)=p\sum_{j=1}^n A(s,\xi_j)-\int_a^{T_n}A(s,u)\,dN(u)
$$

with logarithms real for positive $s$. Write $Z_n(\sigma_X)=D+i\psi$ with boundary values from the right. For each fixed $n$, $e^{Z_n}$ is bounded analytic. On compact sets the discrete factors are bounded above. In the continuous integral the real part is bounded below uniformly by factoring $u^2-a^2(1-s^2)$ into two linear factors, using the bounded density $N'$ and local integrability of the negative logarithm uniformly under translation. At infinity the terms $2np\log|s|$ cancel.

The real parts of the boundary functions of $e^{jZ_n}$ are even for each positive integer $j$. Taking their Poisson integrals at $r$ and using the folded measure identity gives, with expectation under $\omega$,

$$
 \mathbb E e^{jD}\cos(j\psi)=\Re e^{jZ_n(1)}=1,\qquad \mathbb E D=0 .
$$

For the last identity apply the same rule to each $\Re A$. Indeed it is a constant plus two logarithms of distances from boundary points. Each is the Poisson integral of its boundary data, by the elementary Poisson integral of $\log|t-t_0|$ or by first translating its singularity outside the half-plane and passing to the limit. The value at 1 is zero for $\Re A$. Exchange of integration on the finite interval in $u$ follows from the integrable logarithmic singularities and $w(X)=O(X^{-2})$.

The phase error vanishes inside and beyond $T_n$. On $a<|X|<T_n$ it equals

$$
 \psi=\pi p\left(\left\lfloor N(|X|)/p+1/2\right\rfloor-N(|X|)/p\right)
$$

almost everywhere, so $|\psi|\le\pi p/2$. The product $F_0(z)=\prod_{j\ge1}(1-z^2/\xi_j^2)$ converges locally uniformly. Since $N(t)\le t/\pi$, we have $\xi_j\ge\pi p(j-1/2)$, and the Euler product gives $|F_0(z)|\le\cosh(|z|/p)$. The phase representation of $\log w$ now gives $e^D\to|F_0(X)|^p/w(X)$ almost everywhere. As $F_0(0)=1$, any uniform upper bound for $\mathbb E e^D$ is an upper bound for $J/J_*$ by Fatou's lemma. In particular $J/J_*\le\sec(\pi p/2)$ for $0<p<1$, by the first moment.

## Complete monotonicity on the outer ray

Put $L(x)=x^2w(ax)$ and $V(x)=d/(x^2-1)$ for $x>1$. The product of $v_0$ and its conjugate satisfies

$$
 L'''+4c^2L'=4VL'+2V'L,\qquad L(\infty)=L_\infty=\frac2{c_0a^2},
$$

by differentiating and using the second-order equation. We show $(-1)^jL^{(j)}\ge0$ there for all integers $j\ge0$. Since $V(x)=d\int_0^\infty e^{-xt}\sinh t\,dt$, seek a second solution $L_\infty+\int_0^\infty e^{-xt}\rho(t)\,dt$ with

$$
 t(t^2+4c^2)\rho(t)=2dL_\infty t\sinh t+
 2d\int_0^t(t+s)\sinh(t-s)\rho(s)\,ds .
$$

Start with zero and iterate the right side divided by the left coefficient. The approximants increase. Setting $f_n(t)=e^{-t}\rho_n(t)$ and using $e^{-u}\sinh u\le1/2$ gives

$$
 f_{n+1}(t)\le\frac{dL_\infty+2d\int_0^t f_n(s)\,ds}{t^2+4c^2}.
$$

Induction bounds them by the integrable function

$$
 \frac{dL_\infty}{t^2+4c^2}
 \exp\left(\int_0^t\frac{2d}{s^2+4c^2}\,ds\right).
$$

Monotone convergence supplies $\rho\ge0$. All derivatives of the transform exist for $x>1$, and convolution gives exactly the displayed third-order equation with the same limit at infinity.

For uniqueness choose a real basis $Z_1,Z_2$ of the second-order equation with $Z_1(x)=\cos(cx)+o(1)$ and $Z_2(x)=\sin(cx)+o(1)$. Indeed after removing the free fundamental matrix the first-order system has coefficients $O(V(x))$ integrable on $[2,\infty)$. Gronwall bounds the transformed matrix and its inverse. Both have integrable derivative there, so their limits exist and are inverse to one another. Renormalize by the inverse limit. The three products $Z_1^2,Z_1 Z_2,Z_2^2$ span the third-order solution space. They solve the equation and any combination tending to zero gives a quadratic form vanishing on the unit circle by taking $cx=2n\pi+\theta$. Thus the two solutions coincide on $[2,\infty)$ and hence everywhere on $x>1$. This proves complete monotonicity.

By the phase derivative $\pi N'(X)=2/(c_0 X^2w(X))$, $N'$ increases to $1/\pi$ and $X(q)$ is increasing and concave. The pushforward of the folded exterior measure by $q=N(|X|)$ has density

$$
 \kappa(q)=\frac{2w(X(q))}{J_*N'(X(q))}
          =\frac{c_0^2}{2}\left(X(q)w(X(q))\right)^2 .
$$

This is decreasing and convex. Indeed $Xw(X)=aL(x)/x$ for $x=X/a$, the product of two completely monotone functions up to a constant. Its square is decreasing and convex by the product rule, and composition with an increasing concave map preserves these two properties.

## Exterior mass and phase moments

We give a quantitative bound $m=\omega\{|X|>a\}<0.27$. The spectral enclosures imply $c<1.316$, $d<0.603$, $B<1.047$. Put $b_1^2=c^2+d$. Variation of constants gives $v_0(x)\le\sin(b_1x)/b_1$ on $[0,1]$, since the residual forcing is $-d x^2v_0(x)/(1-x^2)$ with nonpositive sign and nonnegative sine kernel. As $2.32<b_1^2<2.34$, the alternating expansion gives $v_0(x)\le x(1-x^2/3)$. Integrating the differential equation twice with this upper bound yields

$$
 \begin{aligned}
 \frac{v_0(x)}x
 &\ge 1-\frac{b_1^2}6x^2+\frac{b_1^2/3-d}{20}x^4
   -\frac{2d}3\sum_{j\ge3}\frac{x^{2j}}{2j(2j+1)}\\
 &\ge P(x):=1-0.390x^2+0.008x^4-0.037x^6 .
 \end{aligned}
$$

The coefficient sum from $j=3$ is $1-\log2-1/6-1/20$. The polynomial is positive, so

$$
 1-m\ge\frac1{1.047}\int_0^1P(x)^2\,dx>0.731 .
$$

Fold each cell $[jp,(j+1)p]$ onto $[0,1/2]$ in the variable $t=\operatorname{dist}(q/p,\mathbb Z)$. The folded weight is proportional to $\kappa((j+t)p)+\kappa((j+1-t)p)$ and is decreasing by convexity. For an increasing nonnegative function of $t$, its weighted average is at most the ordinary average by the reversed Chebyshev integral inequality, obtained by integrating the product of differences over two copies of the interval. Hence for any nonnegative increasing function $g$ with $g(0)=0$,

$$
 \mathbb E g(|\psi|)\le m\int_0^1 g(\pi p t/2)\,dt .
$$

In particular $\mathbb E\psi^2\le m\pi^2p^2/12$ and $\mathbb E\psi^4\le m\pi^4p^4/80$.

## The square identity and a tilted first moment

First we record an estimate using only two analytic moments. Put $C=\cos\psi$ and $B_2=\cos(2\psi)$. When $p\le1/5$, $B_2\ge1-\pi^2/50>0.802=\eta$. Even the relaxed exterior mass $m<0.30$ gives $\mathbb E\psi^2\le Vp^2$ and $\mathbb E\psi^4\le W_4p^4$ with $V=0.24675$, $W_4=0.3654$. Completing the square with both midpoint identities gives

$$
 \mathbb E B_2(e^D-C/B_2)^2
 =\mathbb E(C^2/B_2)-1=\mathbb E\frac{\sin^2\psi}{B_2}\le Vp^2/\eta.
$$

Now $\mathbb E e^D-1=\mathbb E e^D(1-C)$. Split off $C/B_2$ from $e^D$ and apply Cauchy-Schwarz to the difference. The bounds $1-C\le\psi^2/2$ and $C-B_2\le3\psi^2/2$ give

$$
 \mathbb E e^D-1\le p^2\left(\frac{p\sqrt{VW_4}}{2\eta}
                        +\frac V2+\frac{3p^2W_4}{4\eta}\right)
 <0.175p^2.
$$

To extend the interval use just the first analytic moment and the mean of $D$. Fix $\tau=0.18$ and put $T=(1+1/\tau)(1-C)$. For $p\le2/9$ we have $0\le T\le x_p=(1+1/\tau)\pi^2p^2/8<0.4$. Since $\mathbb E(e^DC)=1$ and $\mathbb E D=0$,

$$
 \mathbb E e^D-1=\tau\mathbb E[1+D-(1-T)e^D]
 \le\tau\mathbb E[-\log(1-T)] .
$$

The maximum at fixed $T$ occurs at $D=-\log(1-T)$. The bound on exterior mass above gives $m<0.269$. By the folded cell comparison, $1-\cos u\le u^2/2$ and the logarithm series,

$$
 \mathbb E e^D-1\le0.269\tau
 \left(\sum_{j=1}^8\frac{x_p^j}{j(2j+1)}
       +\frac{x_p^9}{9\cdot19(1-x_p)}\right)
 <0.1502p^2 .
$$

After division by $p^2$ every term increases weakly with $p$. The endpoint test uses $\pi<3.14160$. Fatou's lemma therefore gives $J/J_*\le1+0.1502p^2$ throughout the enlarged interval.

## From a trial bound to a height bound

Suppose $J/J_*\le1+\delta$ with $\delta<0.0075$. Beyond $Y=1.07$ the Hardy estimate gives $K_p(y)<\mathcal C_p$, since $(1+0.0075)/(1-e^{-2.14})<1.1419$. For a proposed cutoff $Y_0<1.07$, set

$$
 Q(z)=(1/6-0.11237)z-\left(1/180+2.58/(4\cdot2.63^4)\right)z^2 .
$$

If $Q(Y_0^2)>\delta$ then $K_p(y)<\mathcal C_p$ for every $Y\ge Y_0$. Indeed $Q(1.07^2)>0.03$ and $Q$ is concave. The global bound on the interval gives $\log(c_0p/(2K_p(y)))>\log(J/J_*)$. Also $J\ge J_*>5.5$ by the continuous comparison and $c_0<1.14191$.

For $p\le1/8$ we have $0.1502/64<Q(0.28^2)$. For $1/8\le p\le1/6$ we have $0.1502/36<Q(0.32^2)$. For $1/6\le p\le2/9$ the comparison is closer,

$$
 0.1502\cdot4/81<0.00742<Q(0.38^2).
$$

We treat the three remaining small-height ranges below, dividing the last exponent interval at $1/5$.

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

## A moment estimate for division by a zero

Assume $0<p\le2/9$ and $J\ge J_0$ where $5.45\le J_0\le5.5$. Define

$$
 D(p)=\frac4{J_0}\left(\frac1{1+p}-0.178(1+p/2)\right),
 \qquad M_p=\frac12(1-pD(p))^{-1/p}.
$$

For any real $a$ and any function $H$ of the scaled class we claim

$$
 \int |x-a|^p |H(x)|^p\,dx\ge M_p^{-p}\int |H|^p .
$$

Normalize $V=|H|^p$ to have integral $J$ and maximum $m\le1$ at $x_0$. Existence of a maximum follows from bounded derivative and integrability. The averaged boundary estimate there gives $\int\log(m/V(x))/(x-x_0)^2\,dx\le\pi$. Take the symmetric decreasing rearrangement $V^\#$ about zero. Integration by levels shows that the distance moment decreases on centering each high set at the point of evaluation. Likewise $\int\log(m/V^\#(x))\,dx/x^2\le\pi$, since centering each high set minimizes the integral of the inverse square over its complement.

Set $R=2$. By $V^\#\le m$,

$$
 \int |x|^p V^\#\ge JR^p-\frac{2mR^{1+p}p}{1+p}
       +\int_{|x|>R}(|x|^p-R^p)V^\#(x)\,dx.
$$

For the probability $R\,dx/(2x^2)$ on the outer region, $v=R/|x|$ is uniform on $(0,1)$. The arithmetic-geometric mean inequality on that region gives a lower bound for the last term of

$$
 2mR^{1+p}\exp\left(2+p-\frac{\pi R}{2}+
                         \int_0^1\log(1-v^p)\,dv\right).
$$

Here the Jacobian contributes $2$ in the exponent. Since $1-v^p\ge p(-\log v)v^{p/2}$ by the hyperbolic sine inequality and $\int_0^1\log(-\log v)\,dv=-\gamma$ by the gamma integral, the exponential factor exceeds $0.178p(1+p/2)$, using $\gamma<0.578$ and $e^{2-0.578-\pi}>0.178$. This proves the claim by $m\le1$.

The function $M_p$ decreases. Indeed $0<D<0.604$ and $D'+D^2<0$ by substitution. Differentiating the series for $-\log(1-pD)/p$ gives an upper bound $(D'+D^2)/(1-pD)$ for its derivative, since the terms other than $D'/(1-pD)$ have sum $\sum_{j\ge2}(j-1)p^{j-2}D^j/j$. Thus a bound $M\ge M_p$ at the left endpoint suffices, using the right limit at zero if necessary. For a zero $w$ of $L$ apply the moment inequality to $H=L/(z-w)$ with $a=\Re w$ and use $|x-w|\ge |x-a|$.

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

## Retaining both slopes

Let $P(x)=1-vx+b x^2$ with $b>v^2/4$. In the first variation write $\omega_0-W+vxW=\omega_0-PW+bx^2W$. Apply $1-s\le-\log s$ with $s=PW/\omega_0$ and use the upper half-plane logarithmic bound. This gives

$$
 J\lambda\le\pi\omega_0(1-k)-2\pi\omega_0\sqrt{b-v^2/4}+bJ.
$$

Indeed $\mathrm{pv}\int\log P(x)\,dx/x^2=2\pi\sqrt{b-v^2/4}$. Integrate by parts and use $P'/(xP)=-v/x+(vb x+2b-v^2)/P$. The term proportional to $P'/P$ integrates to zero on symmetric cutoffs, and the remaining term is evaluated by completing the square. With $b_0=\pi\omega_0/J$ and $b=v^2/4+b_0^2$ this yields

$$
 \lambda\le b_0(1-k)-b_0^2+v^2/4\le((1-k)^2+v^2)/4 .
$$

## Location and angles of the zeros

The upper half-plane contains no zero of $F$, since reflecting one would preserve the real modulus and increase the evaluation. On $t>0$,

$$
 u(x+it)=\delta t+(\mathcal P_t*u)(x),\qquad \delta\le1 ,
$$

where $\mathcal P_t$ is the Poisson kernel on the full line. Apply the positive harmonic representation to $t-u$. Finite singular mass can occur only at isolated real zeros because elsewhere the boundary data are locally smooth and bounded. Logarithmic growth excludes atoms there. If $\delta<1$, multiplication by $e^{-i\eta z/p}$ with $0<\eta<\min(1,1-\delta)$ preserves the allowed type in both half-planes and improves evaluation, so $\delta=1$. The Poisson upper bound for $F^*$ now gives $|\Theta|\le1$ in the upper half-plane for $\Theta=F^*/F$.

Write the zeros with multiplicities as $w=a-ib$, $b\ge0$, and put $r=|w|$, $R=|w-iY|$, $\mu=p\sum r^{-2}$. Dividing $\Theta$ by any finite product of Blaschke factors for the reflected lower zeros leaves modulus at most one. On the positive imaginary axis $-\log|\Theta(it)|=2kt/p+O(t^2)$, and each factor contributes $2bt/r^2+O_w(t^2)$. Increasing the finite set proves $k\ge p\sum b/r^2\ge0$.

For $Y/r\le q<1$ at every zero we have

$$
 0\le k/p\le A Y(1+q^2)\left(1+\frac{\epsilon}{1-2\epsilon}\right),
 \qquad r^2\ge\frac{M^{-2}-Y^2}{1+2Yk/p} .
$$

To see the first estimate, Hadamard factorization gives

$$
 kY-\frac{u(iY)-u(-iY)}2
 =p\sum_w\left(\frac{bY}{r^2}-
          \frac12\operatorname{arctanh}\frac{2bY}{r^2+Y^2}\right).
$$

The linear term of each canonical factor is included. By $\operatorname{arctanh}(x)\ge x$ for $0\le x<1$ the right side is at most $kYq^2/(1+q^2)$. Use the earlier bound on the odd part. The second estimate follows from $R^2=r^2+2bY+Y^2\ge M^{-2}$ and $b/r^2\le k/p$.

Translation gives $u_x(iY)=0$. Subtracting the logarithmic derivatives in the canonical product gives $p(g(iY)-g(0))=-iYp\sum 1/(w(w-iY))$. Consequently

$$
 \begin{aligned}
 \lambda&=p\sum\Re\frac1{w(w-iY)},\\
 |v|&\le pY\sum\frac{|a|(2b+Y)}{r^2R^2}
                  \le2YM k+Y^2 M\mu,\\
 \mu-\lambda&=p\sum\frac{(b+Y)(2b+Y)}{r^2R^2}
           \le 2k^2/p+3M^2Yk+M^2Y^2\mu.
 \end{aligned}
$$

Use $|a|\le R$, $1/R\le M$, and $\sum b^2/(r^2R^2)\le(\sum b/r^2)^2$. All series of reciprocal squares converge by exponential type.

## A uniform estimate for the even part

Let $L=(u(iY)+u(-iY)-2u_0)/Y^2$. The following estimate avoids a separate Taylor remainder for each radius,

$$
 L=\frac p{Y^2}\sum_w\log|1+Y^2/w^2|
 \le\lambda+3M^2 Yk+\tfrac12 M^2Y^2\mu .
$$

For a single zero set $t=Y/r<1$, $s=b/r$, $x=t^2$, $\ell=R^2/r^2=1+x+2st$. Since $|1+Y^2/w^2|^2=(1+x)^2-4s^2x$,

$$
 \log|1+Y^2/w^2|\le\log(1+x)-2s^2x/(1+x)^2 .
$$

Put $D=\log(1+x)/x$. Subtract $\Re(1/(w(w-iY)))$ from the logarithm divided by $Y^2$, and multiply by $R^2$. The result is bounded by

$$
 (1+x)D-1+st\left(1+2D+\frac{2st}{1+x}-\frac{4s^2}{(1+x)^2}\right).
$$

The first two terms give at most $x/2$, by integrating $\log(1+x)\le x$. The last two terms inside parentheses give at most $x/4$ by completing a square. Since $D\le1-x/(2(1+x))$ by integrating $z/(1+z)$ on $[0,x]$, the parentheses are at most 3. Sum the resulting $(x/2+3st)/R^2$ against $p$ and use the angle bound.

For iteration, if the open disk of radius $\rho>Y$ contains no zero, Harnack's inequality for $\rho-u$ and its first circular Fourier coefficient give $|v|\le2(\rho+Y)/(\rho-Y)$. This supplies an initial bound before using the inequalities for $\mu$ and $v$.

## Explicit local rectangle

For $0<p\le1/8$ and $0<Y\le0.28$ take $J_0=5.45$. Then $M=\tfrac12 e^{4\cdot0.822/5.45}$ can be rounded up to $0.92$. The division estimate gives $r\ge1/M-Y>0.8$, $Y/r<0.35$, $A\le0.92^2$ and $\epsilon<0.067$. Hence $k/p<0.30$ and $k<0.04$. Starting with $\rho=0.8$ gives $|v|<5$. The slope bounds imply

$$
 \mu\le\frac{0.25+v^2/4+(0.60+3\cdot0.92^2\cdot0.28-0.5+0.01)0.04}{1-0.92^2\cdot0.28^2},
 \qquad |v|\le0.021+0.073\mu .
$$

Successive substitution gives $\mu<7.01$, $|v|<0.534$, $\mu<0.381$, $|v|<0.049$, $\mu<0.305$, $|v|<0.044$. Thus

$$
 \begin{aligned}
 L&\le0.25+0.044^2/4+(3\cdot0.92^2\cdot0.28-0.5+0.01)0.04
                   +0.067\cdot0.305/2<0.270,\\
 u(iY)/Y^2&\le L/2+(0.92^2/8)(1/9+0.067/0.866)<0.156 .
 \end{aligned}
$$

The Euler product gives $\log S(Y)\ge Y^2/6-Y^4/180>0.166Y^2$. This proves strict comparison in the full rectangle.

## Exterior comparison with explicit bounds

In the local notation above suppose that $u(iY)\ge\log S(Y)$, and consider one row of the following bounds. Write $[l,P]$ for the exponent interval and $H$ for the upper limit on $Y$. In the moment inequality now take $J_0=5.5$. We have $5.5<J<5.55$ because $J/J_*\le1.0075$ in the ranges under consideration. All numbers in the tables are exact terminating decimals or fractions.

$$
 \begin{array}{ccccccccc}
 l&P&H&M&h_0&h&\mu_1&v_1&L_1\\\hline
 1/8&1/6&.32&.847&.30&.28&.32&.056&.274\\
 1/6&1/5&.38&.828&.356&.336&.36&.087&.295\\
 1/5&2/9&.38&.814&.34&.32&.352&.086&.289
 \end{array}
$$

The first pass uses $M$ for division, $h_0,h$ for successive upper bounds on $k/p$, and $\mu_1,v_1,L_1$ for upper bounds on $\mu,|v|,L$. To reproduce the calculation set

$$
 \begin{aligned}
 e&=M^2H^2,\qquad \Phi(a,q^2)=aH(1+q^2)
                     \left(1+\frac{aH^2}{1-2aH^2}\right),\\
 r_0^2&=\frac{M^{-2}-H^2}{1+2H h_0}.
 \end{aligned}
$$

In each row $(2M)^{-l}<1-lD(l)$, giving the division bound on the full interval by monotonicity. First $r\ge1/M-Y$, so $k/p\le\Phi(M^2,H^2/(1/M-H)^2)<h_0$. Then $r^2\ge r_0^2>1$, so $k/p\le\Phi(M^2,H^2/r_0^2)<h$. Both bounds use the odd part of the product. The unit disk now supplies the initial bound $z=2(1+H)/(1-H)$ for $|v|$.

Put $K=Ph$. Starting at that $z$, perform five updates in the indicated order,

$$
 U=\frac{1/4+z^2/4+(2h+3M^2H-1/2+K/4)K}{1-e},
 \qquad z=2HMK+H^2 M U .
$$

The inequalities for the slopes show inductively that $U$ bounds $\mu$ and $z$ bounds $|v|$. The coefficient multiplying $K$ is positive, so replacing $k$ by $K$ in this upper bound is valid. The results are below $\mu_1,v_1$. The even-part estimate then gives

$$
 L\le1/4+v_1^2/4+(3M^2H-1/2+K/4)K+e\mu_1/2<L_1 .
$$

## A lower bound for central mass

The second table uses the same row order.

$$
 \begin{array}{ccccccccc}
 l&\delta_0&m_0&A_0&b_*&h_2&\mu_2&v_2&L_2\\\hline
 1/8&.011&1.067&.492&.559&.19&.29&.045&.264\\
 1/6&.021&1.0543&.485&.553&.230&.321&.068&.276\\
 1/5&.021&1.0543&.47&.553&.221&.312&.068&.274
 \end{array}
$$

Here $-\delta_0$ bounds $u_0$ from below. Indeed the assumed failure, the Euler product and the odd part give

$$
 u_0\ge\left(1/6-H^2/180-L_1/2-PM^2(1+e/(1-2e))\right)Y^2>-\delta_0 .
$$

Set $a=0.55$. For $|x|\le a$ the symmetric product, $r>1$ and the series for $-\log(1-t)$ imply

$$
 \frac{u(x)+u(-x)}2=u_0+\frac p2\sum\log|1-x^2/w^2|
 \ge u_0-\frac{\mu_1}2\left(x^2+\frac{x^4}{2(1-a^2)}\right).
$$

Indeed each factor has modulus at least $1-x^2/r^2$. Integrate $e^u\ge1+u$ to get

$$
 \int_{-a}^a W(x)\,dx\ge
 2a\left[1-\delta_0-\frac{\mu_1 a^2}2
                 \left(\frac13+\frac{a^2}{10(1-a^2)}\right)\right]>m_0 .
$$

## An exterior Hölder inequality

We claim $A\le A_0$. If $\epsilon>0$ normalize $F_2/z$ by a positive constant $c_1$ so that $V=|F_2(x)/x|^p/c_1^p$ has integral $J$. Thus $V\le1$ and optimality at $iY$ gives $\epsilon/Y\le c_1$, whence $A\le c_1^2/\epsilon$. On $\Omega=\{|x|>a\}$ let $D_0=1-m_0/5.55$. Then

$$
 M^{-p}-\frac{0.2a^p}{1+p}\le
  \frac1J\int_\Omega |x|^p V(x)\,dx
 \le(\epsilon/c_1^2)^{p/2}D_0^{1-p/2}.
$$

The lower bound subtracts the largest possible central contribution from the moment estimate. For the upper bound write $|F_2|^p=(|F|^{p-2}F_2^2)^{p/2}W^{1-p/2}$. Apply Hölder's inequality on $\Omega$, enlarging only the first integral to the entire line.

It is enough to prove

$$
 B(p):=M^{-p}-\frac{0.2a^p}{1+p}-D_0(A_0D_0)^{-p/2}>0 .
$$

The function $B$ is concave on the row. Indeed $-\log M<0.21$, $M^{-p}<1.05$ and $-\log(A_0D_0)>0.8$. The second derivative of the first term is less than $0.21^2\cdot1.05$, the subtracted middle function is convex, and the final subtracted function has second derivative at least $0.8^2 D_0/4$. At both endpoints $B>0.00025$ by integer powers. More precisely, each factor $x^{n/d}$ is bracketed between consecutive multiples of $10^{-8}$ by comparing their $d$th powers with $x^n$, using the lower bound on the first term and upper bounds on both subtractions. Thus $A\le A_0$, also immediate for $\epsilon=0$.

## Returning to the curvature inequality

The new angle bound is $k/p\le\Phi(A_0,H^2)<h_2$. Also $b_0\ge\pi(1-\delta_0)/5.55>b_*>1/2$. Hence $b_0(1-k)-b_0^2$ decreases with $b_0$ on the allowed range. Put $K_2=Ph_2$. Reusing the slope and even-part bounds gives

$$
 \begin{aligned}
 \mu&\le\frac{b_*(1-b_*)+v_1^2/4+(2h_2+3M^2H-b_*)K_2}{1-e}<\mu_2,\\
 |v|&\le2HMK_2+H^2M\mu_2<v_2,\\
 L&\le b_*(1-b_*)+v_2^2/4+(3M^2H-b_*)K_2+e\mu_2/2<L_2 .
 \end{aligned}
$$

The coefficients of $K_2$ are positive. Combining with the exact average over projections yields

$$
 \frac{u(iY)}{Y^2}\le\frac{L_2}2+PA_0
 \left(\frac P{1+P}+\frac{A_0H^2}{1-2A_0H^2}\right)
 <0.165<1/6-H^2/180.
$$

This contradicts $u(iY)\ge\log S(Y)$.

## Reproduction and scope

Run **python -B slope-check.py** in the code directory. The script uses rational arithmetic and integer powers with $3.14159<\pi<3.14160$. It checks all three exterior rows, the phase mass polynomial, the truncated logarithm bound, the Hardy comparison by an exponential series lower bound and the height cutoffs. The spectral parameter checks are described below. The additional **node 149K-verify.cjs** tests the square-moment bound and a looser comparison on $[1/6,1/5]$. It does not test the extension to $2/9$.

This completes the argument through $2/9$. The [stationary-height supplement](../../articles/PC-ESP-01-A023/stationary.md) treats the next interval.

## Appendix on the limiting profile

For independent reading we include the spectral and conformal arguments of [companion note PC-ESP-01-A229](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A229/paper.md). Notation starts afresh here. In particular $I_p$ is the quantity denoted by $J$ in the main argument, $y$ is an even solution, and the final appendix below uses unnormalized measures.

## Normalization and prior results

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ with finite $p$th power integral on the real line. Throughout, $p>0$. Set
$$
 \mathcal C_p=\sup_{0\ne f\in PW_\pi^p}
 \frac{|f(0)|^p}{\int_{\mathbb R}|f|^p},\qquad
 I_p=\frac{\pi p}{\mathcal C_p},\qquad
 c_0=\lim_{p\downarrow0}\frac{2\mathcal C_p}{p}.
$$
Under $F(z)=f(z/(\pi p))$, the number $I_p$ is the infimum of $\int_{\mathbb R}|F|^p$ for entire functions of type at most $1/p$ with $F(0)=1$. All integrals without a domain below are over the real line.

[Brevig, Chirre, Ortega-Cerda and Seip, Theorem 1.3](https://arxiv.org/pdf/2210.13922#page=4) treat the limit and give bounds. The question just after Conjecture 3.4 in [Ortega-Cerda's ICM lecture, Section 3](https://epubs.siam.org/doi/full/10.1137/25M1804261) asks for its analytic value. [Ortega-Cerda, Radchenko and Seip](https://arxiv.org/abs/2612.21879) report uniqueness and evenness of the point-evaluation minimizer for all positive exponents and strict increase of the exponent times its minimum power integral. Their conformal maps describe a fixed positive exponent. We do not claim those results here. The [discussion after their equation (1.9)](https://arxiv.org/pdf/2612.21879#page=4) explicitly points to a calculation of the limiting constant by conformal methods. The authors leave the endpoint analysis, including Conjecture 9.10, outside the scope of that paper. We make no priority claim.

## The scalar equation

For $0<c<\pi/2$ use $d=d(c)=\lambda_1^1(c^2)$ in the [DLMF convention for spheroidal functions](https://dlmf.nist.gov/30.2#i). Write $y$ and $v$ for the even and odd solutions of
$$
 u''+\left(c^2+\frac{d}{1-x^2}\right)u=0,\qquad
 y(0)=1,\quad v'(0)=1,
$$
and $K(c)=\int_{-1}^1 y(t)\,dt$. The condition on $d$ means $y(1)=0$ and $y>0$ on $[0,1)$. Indeed $u=\sqrt{1-x^2}U$ gives
$$
 ((1-x^2)U')'+[d+c^2(1-x^2)-(1-x^2)^{-1}]U=0.
$$
The [regular endpoint condition](https://dlmf.nist.gov/30.3#i) and [zero count](https://dlmf.nist.gov/30.4#ii) select the indicated ground state. In the convention with $\chi-c^2x^2$, the parameter is $\chi=d+c^2$.

We will show that exactly one such $c$ satisfies
$$
 c^3K(c)^2=2\pi d(c).
$$
For this $c$ set
$$
 I=\int_0^1\left(\frac{v(x)}x\right)^2\frac{dx}{\sqrt{1-x^2}},\qquad
 b=-y'(1),\qquad B_0=\frac{b}{c^2K}.
$$
We prove $a=2c$ and $c_0=\pi/(2cI)$. Here $a$ and the functions $\zeta,g,G,w$ are defined in the continuous comparison proved in the appendix. We use only its conformal geometry to identify the scalar parameters. Its extremal argument is needed to pass from $G$ to $c_0$.

## Schwarzian of the boundary map

For $s$ in the first quadrant put
$$
 x=\sqrt{1-s^2},\qquad h(s)=\frac1{1-e^{-\zeta(s)}},\qquad T(x)=-i h(s).
$$
The root is positive on $0<s<1$ and maps the quadrant onto the fourth quadrant. Since $\Re e^{-\zeta}<1$ in $\Omega$, $T$ has negative imaginary part and is locally univalent. On $0<x<1$ its value $\cot\theta(s)$ increases from zero to infinity. On $x=-it$, $t>0$, it is purely imaginary and $h(\sqrt{1+t^2})$ increases from zero to 1. For $x>1$ write $\phi=\Im\zeta(i\sqrt{x^2-1})$. Then
$$
 T(x)=-\tfrac12\cot(\phi/2)-i/2
$$
in the meromorphic sense.

At $x=0$ the simple zero of $h^2$ in the $s$ coordinate gives an analytic odd extension in $x$, with $\alpha=T'(0)>0$. Reflect by $T(-\bar x)=-\overline{T(x)}$ across the negative imaginary axis. Along the real axis away from $\pm1$ the values on each arc are on a horizontal line. Reflection of the original map and its inverse across regular analytic arcs gives local univalence there, using the reciprocal coordinate at poles. Thus the Schwarzian
$$
 \{T,x\}=T'''/T'-\tfrac32(T''/T')^2
$$
has real boundary values and extends by reflection to an even holomorphic function off $\pm1$.

Near 1 in the lower half-plane put $L=T+(2\pi)^{-1}\log(1-x)$ with $0<\arg(1-x)<\pi$. It is real on both diameter segments and $\Im L\le1/2$ inside. Reflection gives a Laurent expansion with real coefficients $a_j$ in $x-1$. On $x=1+\rho e^{-it}$, $0<t<\pi$, integrate the nonnegative function $1/2-\Im L$ against $\sin t$. Only the constant and modes of order one contribute, so the integral is $O(\rho^{-1})$. Since $|\sin nt|\le n\sin t$, each fixed sine coefficient is $O_n(\rho^{-1})$. Orthogonality forces $a_{-n}=0$ for $n\ge2$. Without a pole $\Re T$ would tend to positive infinity from the right, contradicting the cotangent formula. The sign from the left now gives
$$
 T(x)=\frac{\ell}{1-x}-\frac1{2\pi}\log(1-x)+O(1),\qquad\ell>0 ,
$$
with analytic remainder. The double pole cancels in the Schwarzian, leaving at most a simple pole.

At infinity $\zeta(s(x))=iax-i\pi+O(x^{-1})$ in the fourth quadrant with a differentiable Laurent expansion by the squared local coordinate. The chain rule gives $\{T,x\}=\{\zeta(s(x)),x\}-(\zeta(s(x))')^2/2\to a^2/2$. Reflection, evenness and Liouville's theorem therefore give, for a real $d$,
$$
 \tfrac12\{T,x\}=c^2+\frac d{1-x^2},\qquad c=a/2 .
$$

## Matching the two ends

For these provisional parameters the differential equation and the initial values at zero imply
$$
 T=\alpha v/y,\qquad T'=\alpha/y^2,\qquad yv'-y'v=1.
$$
Indeed the quotient has the same Schwarzian and agrees through order two at zero. It has no pole on $[0,1)$, so $y>0$ there. Since $(1-x)^2 T'$ is analytic and nonzero at 1, $y$ has an analytic simple zero at 1. Evenness removes the other singularity and the equation continues $y$ to an entire function. This identifies the ground state. Expanding the equation and then matching the simple pole of $T'$ yields
$$
 y(x)=b(1-x)(1-\tfrac d4(1-x)+O((1-x)^2)),\qquad
 b^2=\pi\alpha d .
$$
In particular $d>0$.

Put $J_F(z)=\int_{-1}^1 y(t)e^{iczt}\,dt$. Integrate the differential equation after multiplication by $(1-t^2)e^{iczt}$, twice by parts. Both boundary terms vanish as $y(\pm1)=0$. This gives
$$
 (1-z^2)J_F''-4zJ_F'+[d-2+c^2(1-z^2)]J_F=0 .
$$
The even solution $y(z)/(1-z^2)$ obeys the same equation. Comparing at zero gives $y(z)=(1-z^2)J_F(z)/K$. See [Karoui and Souabni](https://arxiv.org/abs/1512.02614) for the related weighted finite Fourier transform. Three integrations by parts in $J_F$, retaining the first nonzero endpoint terms, give
$$
 y(z)=B_0(e^{icz}+e^{-icz})+O(e^{c|\Im z|}/|z|).
$$
For $x=-it$, the derivative of $h(\sqrt{1+t^2})$ with respect to $t$ is $\alpha/y(-it)^2$. Integration to infinity gives
$$
 1-h(\sqrt{1+t^2})\sim\frac{\alpha}{2cB_0^2}e^{-2ct}.
$$
The conformal expansion at the upper right end gives leading coefficient 1. Thus $\alpha=2cB_0^2$, which combined with $b^2=\pi\alpha d$ gives the scalar equation.

For two ground states the integrated Wronskian identity reads
$$
 (d_2-d_1)\int_0^1\frac{y_1y_2}{1-x^2}\,dx
 =-(c_2^2-c_1^2)\int_0^1 y_1y_2\,dx.
$$
Hence $d$ decreases strictly from 2 at zero, where $y=1-x^2$, to zero at $\pi/2$, where $y=\cos(\pi x/2)$. This comparison also excludes $c\ge\pi/2$ when $d>0$. For $0<c_1<c_2<\pi/2$ put $Y_j(\xi)=y_j(\xi/c_j)$. The potential $1+d_j/(c_j^2-\xi^2)$ is smaller for $j=2$ on $[0,c_1)$. Thus $(Y_1Y_2'-Y_1'Y_2)'>0$ there, and $Y_2>Y_1$ on the open interval since their initial data agree. Consequently $cK=2\int_0^cY\,d\xi$ increases strictly. The left side of the scalar equation increases while the right side decreases, proving uniqueness. The conformal construction gave existence.

## Recovery of the limiting profile

Consider $D(s)=(v(x)/x)^2=-h(s)^2y(x)^2/(\alpha^2x^2)$. It is real on both positive-axis intervals and analytic at 1 since $v$ is odd with $v'(0)=1$. Reflect into the right half-plane. The expansion of $T$ at $x=1$ gives continuity at $s=0$. On $s=i\tau$, $\tau>0$, continue $v$ from below to $x=\sqrt{1+\tau^2}$. Then
$$
 D(i\tau)e^{-\zeta(i\tau)}
 =\frac{y(x)^2}{4\alpha^2x^2\sin^2(\phi/2)}\ge0.
$$
Use continuity at a zero of the sine, where $T$ has a pole and $y$ a simple zero. Since $G(i\tau)e^{-\zeta(i\tau)}>0$, the quotient $D/G$ is continuous and real on the imaginary axis and reflects to an entire function.

At large $s$ in the closed first quadrant, $x=-is+O(1/s)$ and
$$
 1-e^{-\zeta(s)}=1+e^{-2cs}(1+O(1/s)).
$$
Outside disks of radius $\pi/(8c)$ centered at the zeros of $1+e^{-2cs}$ the latter leading expression stays uniformly away from zero by periodicity and decay in the real direction. The expansion of $y$ gives
$$
 D(s)=\frac{B_0^2}{\alpha^2}e^{2cs}s^{-2}(1+O(1/s)),\qquad
 G(s)=e^{-g(1)}e^{2cs}s^{-2}(1+O(1/s)).
$$
Reflection bounds $D/G$ off the disks in every quadrant. The maximum principle fills the disks. Liouville's theorem and the value 1 at $s=1$ yield $D=G$. Substituting $x=\sqrt{1-s^2}$ in the appendix formula proves $B=I$ and $c_0=\pi/(2cI)$.

## Eliminating the integral

As $x=\sqrt{1-s^2}\to0$ from the fourth quadrant, $T(x)=\alpha x+O(x^3)$ implies $e^{-\zeta(s)}=1+i/(\alpha x)+O(x)$. The function $M=xG e^{-\zeta}$ therefore tends to $i/\alpha$ as $s\to1$. Its Cauchy integral in the appendix at $s=1+i\epsilon$ tends to $2iI/\pi$, since $|r^2-(1+i\epsilon)^2|\ge1-r^2$ permits dominated convergence. Thus
$$
 I=\frac{\pi}{2\alpha},\qquad c_0=\frac{\alpha}{c}=2B_0^2=\frac{2b^2}{c^4K^2}.
$$
For $x>1$ write $X=ax$ and $\phi=\pi N(X)$. The boundary formula and the Wronskian yield
$$
 T(x)=-\tfrac12\cot(\phi/2)-i/2,\qquad
 T'(x)=\frac{\alpha}{y(x)^2},\qquad
 x^2 w(X)=\frac{y(x)^2}{4\alpha^2\sin^2(\phi/2)}.
$$
Differentiate the cotangent expression to get $d\phi/dx=1/(\alpha x^2 w(X))$. Continuity of the positive weight and analyticity of the phase extend the identity through the poles. Hence
$$
 \pi N'(X)=\frac{2}{c_0 X^2 w(X)}\quad(X>a),\qquad
 \int_{|X|>a}w(X)\,dX=\frac4{\pi c_0}\int_a^\infty\frac{dX}{X^2 N'(X)} .
$$
Since $w(a)=v(1)^2=1/b^2$ by the Wronskian, $N'(a+)=d/a$. The differentiated Laurent expansion gives $\pi N'(X)\to1$, so $w(X)\sim2/(c_0 X^2)$. On the gap, $v(x)=x-(c^2+d)x^3/6+O(x^5)$, giving the central curvature in the type-one scaling,
$$
 \beta=-(\log w)''(0)=G'(1)/a^2=\frac{c^2+d}{6c^2}.
$$

## Certifying the parameters by a real recurrence

Put $k=c^2$ and $t=1-x$. Normalize the endpoint solution $P(t)=\sum_{n\ge0}p_nt^n$ by $p_0=0,p_1=1$ and take negative subscripts as zero. Multiplying the equation by $t(2-t)$ gives
$$
 2n(n+1)p_{n+1}=[n(n-1)-d]p_n-2kp_{n-1}+kp_{n-2},\qquad n\ge1.
$$
In each tested box $0<k<2$, $0<d<1$, the program checks $|p_n|\le1$ and $|p_n|\le4\rho^n$ for $n\le16$ with $\rho=3/5$. For $n\ge16$ the latter bound propagates by
$$
 \frac1{2\rho}+\frac2{n(n+1)\rho^2}+\frac1{n(n+1)\rho^3}<1.
$$
This also implies the first bound there. Write
$$
 S=P(1),\qquad D_1=P'(1),\qquad U_0=\sum_{n\ge0}\frac{p_n}{n+1},\qquad K=2U_0/S .
$$
After degree $N$ the error in each of $S,D_1,U_0,2U_0$ is at most $10(N+3)\rho^{N+1}$ by geometric summation. The program checks $\sum_{n\ge2}|p_n|<1$ with the tail included. Hence $P(t)>0$ for $0<t\le1$.

The script supplies two rational endpoints $c_L<c_R$ and a separate $d$ interval at each. For fixed $c$ it verifies $D_1>0$ at the lower endpoint of $d$ and $D_1<0$ at the upper one. Continuity gives a root. Positivity makes the even continuation of $P(1-x)/S$ the ground state. On each full $d$ interval the sign of $c^3K^2-2\pi d$ is negative at $c_L$ and positive at $c_R$, respectively. The strict comparisons proved above enclose $c$ and, by decreasing $d(c)$, enclose $d$ from the right box's lower endpoint to the left box's upper endpoint. Subsequent calculations use the enclosing rectangle.

All interval endpoints are scaled integers. Products use the four endpoint products rounded down and up, and interval division first verifies positivity before enclosing the reciprocal. Indices computed as ordinary numbers are exact integers within the safe range. The Machin identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ is evaluated by alternating series with the first omitted term as an error bound. In the degree-256 version the scale is $10^{90}$, the arctangent length is 100 and the power tail allowance is $10^{-49}$. For $N=640$ these parameters are $10^{160}$, 145 and $10^{-120}$. Both arctangent tails before taking the linear combination are smaller than a single unit of their respective scales.

## Endpoint certificate and interpretation

For the selected eigenfunction $b=1/S$ and $K=2U_0/S$. The integral-free formula is
$$
 \boxed{\displaystyle c_0=\frac1{2c^4U_0^2}} .
$$
Thus the same recurrence that tests $P'(1)=0$ also gives the limiting value. The only spectral constraints to bracket are the derivative condition and the scalar equation. There is no numerical quadrature.

Run **node 139A-verify-short.cjs** in the code directory for $N=256$ or **node spectral-precision.cjs** for $N=640$. Both require only Node.js. The longer run verifies 90 common decimal places for $c,d,K,c_0,\beta$ by comparison of the two integer quotients after rescaling. To display shorter rigorous bounds, set
$$
 \begin{aligned}
 c_*&=1.141906025241765477340998633268404748378270268,\\
 \beta_*&=0.224734779463564726158534815550227371289957271 .
 \end{aligned}
$$
Both $c_0-c_*$ and $\beta-\beta_*$ lie strictly between zero and $10^{-45}$. The companion odd-solution computation uses the same spectral rectangle, so the agreement tests only the subsequent evaluation. The curvature here is for the logarithm of the continuous power profile.

## Appendix on the continuous extremal problem

For independent reading we include the underlying continuous comparison of [companion note PC-ESP-01-A225](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A225/paper.md). Its $H$ and $M$ refer to the boundary transform. Its constant $B$ is the weighted integral denoted by $I$ in the spectral calculation.

## The domain and its phase

Let $Q$ be the first quadrant. In coordinates $\zeta=u+i\eta$ take the domain
$$
 \Omega=\{\eta>-\pi,\ u>f(\eta)\},\qquad
 f(\eta)=\begin{cases}
 0&\eta\ge0,\\
 \log\cos\eta&-\pi/2<\eta<0,\\
 -\infty&-\pi<\eta\le-\pi/2.
 \end{cases}
$$
Choose the map $\zeta:Q\to\Omega$ taking $0,1,\infty$ to the origin, the left end and the upper right end respectively. Translation to the right contracts any loop after moving it into the convex region $u>0$. The two ends give distinct prime ends. Vertical crosscuts separate the left channel and large quarter circles centered at $-i\pi$ separate the upper right end. The local coordinates below straighten each end to one point. All finite boundary points lie on locally simple arcs. Thus the [Caratheodory prime end theorem](https://content.ems.press/assets/public/full-texts/books/291/chapters/online-pdf/978-3-98547-572-8-chapter-5792.pdf) gives the indicated normalization. The positive imaginary axis maps to itself, $(0,1)$ to the curved arc and $(1,\infty)$ to the lower horizontal edge.

After changing signs the curved arc is $t+i\arccos(e^{-t})$. [Eremenko and Yuditskii, pp. 3 and 9](https://arxiv.org/pdf/math/0604324#page=3) use this arc in approximation of the sign function. The horizontal edge and the region determining the normalization here are different.

At the upper right end use $(\zeta+i\pi)^2$ and $s^2$. Schwarz reflection gives a locally univalent map at infinity in these coordinates, with a simple pole and positive leading coefficient. At the left end $\xi=1/(e^{-\zeta}-1)$ maps the boundary arcs to the negative imaginary and negative real axes. Locally $\xi$ ranges over the third quadrant and $\xi^2$ straightens it. Reflection again gives local univalence. Hence for some $a>0$,
$$
 \zeta(s)=as-i\pi+O(s^{-1})\quad(s\to\infty),\qquad
 \xi(s)^2\ \text{has a simple zero at }1.
$$
Define $\theta(t)=-\Im\zeta(t+i0)$ for $0<t<1$ and set $\theta(t)=\pi$ for $t>1$. On the first interval $\theta$ increases strictly from zero to $\pi/2$. Reflect by $\zeta(-\bar s)=-\overline{\zeta(s)}$. In the upper half-plane $\Im(\zeta-as)$ is bounded with boundary values $-\theta(|t|)$. The Poisson integral determines it and the imaginary axis fixes the additive real constant. Consequently
$$
 \zeta(s)=as-\frac{2s}{\pi}\int_0^\infty\frac{\theta(t)}{t^2-s^2}\,dt .
$$
In particular $\phi(y)=\Im\zeta(iy)$ increases strictly from zero. Dividing by $y$ and letting $y\downarrow0$ gives $(2/\pi)\int_0^\infty\theta(t)t^{-2}\,dt\le a$ by monotone convergence. Reflection of the map and its inverse shows $\phi'(y)>0$ at every $y>0$.

## The weight

For $\Re s\ge0$ put
$$
 g(s)=as-2\log(1+s)+\frac2\pi\int_0^1\frac{\theta(t)}{t+s}\,dt,\qquad
 G(s)=e^{g(s)-g(1)}.
$$
The preceding integrability bound gives continuity up to the axis, including a one-sided first derivative at zero. Define
$$
 w(X)=
 \begin{cases}
 G(\sqrt{1-X^2/a^2})& |X|\le a,\\
 |G(i\sqrt{X^2/a^2-1})|& |X|>a .
 \end{cases}
$$
The weight is positive and continuous with $w(0)=1$. Subtracting the representation of $\zeta$ and integrating the tail gives, in the first quadrant,
$$
 g(s)-\zeta(s)=\frac2\pi\int_0^1\frac{t\theta(t)}{t^2-s^2}\,dt-\log(1-s^2),
$$
where the logarithm is real on the imaginary axis. Therefore $\Im g(iy)=\phi(y)$ for $y>0$. Also $|G(iy)|\asymp(1+y^2)^{-1}$, so $w(X)\asymp(1+X^2)^{-1}$. Write
$$
 P_r b=\frac{2r}{\pi}\int_0^\infty\frac{b(y)}{r^2+y^2}\,dy,\qquad r>0 .
$$
The real part of $g(s)-as-g(1)$ grows at most logarithmically in the right half-plane. Its Poisson integral has the same growth and the difference extends by odd reflection to a sublinear harmonic function vanishing on the axis. Thus
$$
 \log G(r)=ar+P_r\log|G(i\,\cdot)|.
$$

## Boundary values of an auxiliary transform

Put $H(s)=\sqrt{1-s^2}G(s)$ with the positive branch on the imaginary axis, and $M=He^{-\zeta}$. Since $M(iy)=\sqrt{1+y^2}|G(iy)|$, reflect across the imaginary axis. For $0<r<1$ the arc equation gives
$$
 M(r+i0)=H(r)(1+i\tan\theta(r)).
$$
On $(1,\infty)$ the boundary value is purely imaginary. The simple zero of $\xi^2$ cancels the square root singularity at 1. Thus $M$ is bounded there, bounded at zero and $O(|s|^{-1})$ at infinity. The Poisson integral of its real part, with the imaginary constant fixed by decay, gives
$$
 M(s)=-\frac{2is}{\pi}\int_0^1\frac{H(r)}{r^2-s^2}\,dr,\qquad\Im s>0.
$$
In the comparison below take $R(r)=1$ and $\widetilde w=w$.

## A logarithmic lower bound

In what follows $R$ is smooth on $(0,1)$, continuous and positive on $[0,1]$. We use only that $\Im M(r+i0)>0$ on $(0,1)$ and that the transform above has density $H(r)R(r)$. Write
$$
 \begin{aligned}
 B&=\int_0^1 G(r)R(r)\frac{dr}{\sqrt{1-r^2}},\\
 d\mu(r)&=G(r)R(r)\frac{r\,dr}{\sqrt{1-r^2}},\qquad
 d\nu(y)=\frac{yM(iy)}{1+y^2}\,dy .
 \end{aligned}
$$
On the positive axis these are the inner and outer parts of $\widetilde w(X)\,dX/a$, where $\widetilde w$ equals $w$ times $R(\sqrt{1-X^2/a^2})$ inside the gap $|X|<a$ and equals $w$ outside. Substitution of the transform at $iy$ yields
$$
 \int P_r b\,d\mu(r)+\int b\,d\nu=B P_1 b .
$$
Indeed the combined factor is
$$
 \frac{r^2}{r^2+y^2}+\frac{y^2(1-r^2)}{(1+y^2)(r^2+y^2)}
 =\frac1{1+y^2}.
$$
Tonelli's theorem first gives the identity for nonnegative functions, then subtraction gives it whenever $P_1|b|<\infty$. In particular $\int\widetilde w=2aB$.

For $\Re q>0$ put
$$
 K(r,q)=\log\left|\frac{r+q}{r-q}\right|,\qquad
 D(q)=BK(1,q)-\int K(r,q)\,d\mu(r).
$$
This is the half-plane Green kernel evaluated at a real point. For $0<q<1$, differentiate the logarithmic potential in principal value, subtracting the locally smooth density at $q$. Combining the fractions and taking the imaginary boundary value of $M$ gives
$$
 \begin{aligned}
 D'(q)&=\frac{2B}{1-q^2}-2\,\mathrm{pv}\int_0^1
 \frac{r^2G(r)R(r)}{(r^2-q^2)\sqrt{1-r^2}}\,dr\\
 &=-\frac{2q^2}{1-q^2}\,\mathrm{pv}\int_0^1
 \frac{H(r)R(r)}{r^2-q^2}\,dr
 =\frac{\pi q}{1-q^2}\Im M(q+i0)>0 .
 \end{aligned}
$$
The density belongs to $L^{3/2}$, so the integrated logarithm is continuous even at the endpoints by local $L^3$ continuity of translated logarithms. Thus $D(0)=0$ and $D(q)\to+\infty$ at 1. Off the segment in the right half-plane, $D$ is harmonic, zero on the imaginary axis and uniformly small at infinity. Apply the minimum principle on truncated domains and then its strict form. We obtain $D(q)>0$ throughout the open half-plane, interpreting the value at 1 as infinite.

Now take an entire function $F$ of type at most $1/p$ with $F(0)=1$ and finite power integral. Plancherel-Polya boundedness and the Bernstein growth estimate give $|F(z)|\le C_F e^{|\Im z|/p}$. Set
$$
 A(s)=F(a\sqrt{1-s^2})F(-a\sqrt{1-s^2}),\qquad U(s)=\tfrac p2\log|A(s)|.
$$
Evenness of the product makes $A$ entire, with $A(1)=1$. Since $|1-s^2|\le1+|s|^2$, the imaginary part of the square root has modulus at most $\Re s$ in the right half-plane. Hence $e^{-2as/p}A(s)$ is bounded there. Half-plane factorization gives
$$
 U(r)-\log G(r)=P_r b-V(r),\qquad
 b(y)=U(iy)-\log|G(iy)|.
$$
Here $b$ is even with $P_1|b|<\infty$. To see the form of $V$, divide the bounded analytic function by its Blaschke product. Subtract its remaining logarithmic modulus from a constant upper bound and represent the resulting positive harmonic function by a boundary measure and a linear term. The absolutely continuous part gives the boundary logarithm, which is integrable against harmonic measure at 1. The omitted nonnegative terms in $V$ are the zero kernels $K(r,q)$ with weight $p/2$ per multiplicity, a multiple of $r$, and a positive mixture of $r/(r^2+t^2)$ from any singular part.

For each such term $\int V\,d\mu\le BV(1)$. For the zero kernels this was just proved. The linear kernel leaves $\int_0^1 HR\,dr$ and the boundary kernel leaves
$$
 \frac{t^2}{1+t^2}\int_0^1\frac{H(r)R(r)}{r^2+t^2}\,dr
$$
for $t\ne0$, with zero remainder by direct subtraction at $t=0$. Tonelli's theorem applies to the positive sums. Since $P_1b=V(1)$, the measure identity yields
$$
 \frac1{2a}\int\widetilde w(X)\log\frac{|F(X)|^p}{w(X)}\,dX
 =B V(1)-\int V\,d\mu\ge0 .
$$
The positive part is integrable by boundedness of $\widetilde w/w$ and $\log^+ t\le t$. The identity for the symmetrized logarithm then controls the negative part on both half-axes.

## Passing from a continuous phase to zeros

Define $N(t)=0$ on $[0,a]$ and $N(t)=\phi(\sqrt{t^2/a^2-1})/\pi$ above $a$. The phase integral gives $N(t)\le t/\pi$ and $N(t)=t/\pi-1+O(1/t)$ at infinity. Differentiating the integral for $\phi$ is justified by the integrable majorant $\theta(u)/u^2$. The derivative is bounded. Since the derivative of $\sqrt{t^2-a^2}$ decreases, the largest increment occurs next to $a$, giving
$$
 N(t+h)-N(t)\le C(h+\sqrt h),\qquad t\ge0,\ h>0.
$$
For $\Im z>0$ we claim
$$
 \mathcal W(z)=\int_a^\infty \log(1-z^2/t^2)\,dN(t)
 =g(\sqrt{1-z^2/a^2})-g(1).
$$
Use the logarithm real on the positive imaginary axis and the root with positive real part. The integral converges by $\int t^{-2}\,dN<\infty$ and extends continuously to the boundary. Indeed the integral of a local logarithmic singularity on a ball of radius $\epsilon$ is $O(\sqrt\epsilon(1+|\log\epsilon|))$ by the increment bound and layer integration. The imaginary boundary values on $X>a$ are $-\pi N(X)$ on both sides, since the root approaches the negative imaginary axis. The values agree by symmetry on the negative ray and vanish in the gap. Reflect the difference to an entire function. For $t>2|z|$ the logarithm is $O(|z|^2/t^2)$. Elsewhere split its real part into $\log|t-z|+\log|t+z|-2\log t$, using the local bound at distances below 1. This gives growth $O((1+|z|)\log(2+|z|))$ for the difference. It is therefore affine, real on both axes and zero at zero. This proves the claim, including
$$
 \log w(X)=\int_a^\infty\log|1-X^2/t^2|\,dN(t).
$$

Choose $t_j$ by $N(t_j)=jp$ for $j\ge1$ and let $F_p(z)=\prod_{j\ge1}(1-z^2/t_j^2)$. As $t_j\ge\pi jp$, the Euler product bounds its modulus by $\sinh(|z|/p)/(|z|/p)$. It is admissible in type and normalization. Write $dN_p=p\sum_j\delta_{t_j}$. Then $|N_p-N|\le p$.

For $X\ge0$ and $0<p<1/2$ define
$$
 \ell(t)=\log|1-X^2/t^2|,\quad L=\log(4(2+X)/p^2),\quad k=\max(\ell,-L).
$$
The variation of $k$ on $[a,\infty)$ is at most $2L+\log(1+X^2/a^2)$ by its two monotonicity intervals. Integration by parts bounds $\int\ell\,dN_p$ above by $\int k\,dN$ plus $p$ times this variation. For $v\ge L$, $\ell<-v$ implies $|t-X|\le2Xe^{-v}$. Thus
$$
 \int(k-\ell)\,dN\le C\int_L^\infty(Xe^{-v}+\sqrt X e^{-v/2})\,dv=O(p)
$$
uniformly. By symmetry for all real $X$ we get
$$
 |F_p(X)|^p\le w(X)\exp\{Cp(1+\log(1/p)+\log(2+|X|))\}.
$$
For small $p$ the right side is integrable. Using $e^u-1\le u e^u$ for $u\ge0$ and the quadratic decay of $w$ gives $I_p\le\int w+O(p\log(1/p))$.

## The value and stability

With $R=1$ the logarithmic bound and $\log t\le t-1$ imply $\int |F|^p\ge J:=\int w=2aB$. The product construction gives $\lim_{p\downarrow0} I_p=J$. In particular
$$
 c_0=\frac{\pi}{aB},\qquad B=\int_0^1\frac{G(r)}{\sqrt{1-r^2}}\,dr .
$$
The scalar inequality $t-1-\log t\ge(\sqrt t-1)^2$ also yields
$$
 \int (|F|^{p/2}-\sqrt w)^2\le \int|F|^p-J.
$$
Consequently every asymptotically optimal family has power densities converging in $L^1$ to $w$ by Cauchy-Schwarz. Equality for finite $p$ forces $|F|^p=w$ everywhere by continuity. There are then no real zeros and, by strict positivity of the Green remainder, $A$ has no zeros in the right half-plane. Any nonreal zero $z$ of $F$ would give such a zero through $s^2=1-z^2/a^2$. Hadamard factorization would now make $F$ the exponential of an affine polynomial, incompatible with integrability. The infimum is attained by normal families, since the fixed-type point bound controls real suprema of a minimizing sequence and Fatou's lemma applies. Hence $2\mathcal C_p/p<c_0$ for every fixed $p>0$.

## Additional arguments and certificates

### [A017](../../articles/PC-ESP-01-A017/paper.md)

### Consequence at small exponents

For $0<p\le1/20$, $\cos(\pi p/2)\ge1-\pi^2p^2/8$ gives $\log(J/J_*)\le1.25p^2$. Thus $K_p(y)<\mathcal C_p$ for $7p\le Y\le1.07$. Above that range use $1.13335\sec(\pi/40)<1.1419$. The remaining range satisfies $0\le y<7/\pi$. The measure bound alone does not decide this interval. See [companion note PC-ESP-01-A023](../../articles/PC-ESP-01-A023/paper.md) for a comparison with the exact real-axis constant.

### [A019](../../articles/PC-ESP-01-A019/paper.md)

We need $J\ge5.45$. Indeed applying the real evaluation estimate at exponent $p/n$ to $f(z/n)^n$ gives $\mathcal C_p/p\le\mathcal C_{p/n}/(p/n)$. Now use [Brevig and collaborators, Theorem 1.3](https://arxiv.org/pdf/2210.13922#page=4) and $2\pi/1.1481785>5.45$.

### [A020](../../articles/PC-ESP-01-A020/paper.md)

### An independent density comparison

Here is another way to control the trial functions, useful when estimates are available only at a single Poisson kernel. For the full-line density $P_a^{\rm line}(X)=a/(\pi(X^2+a^2))$ we have $d\omega\le1.6P_a^{\rm line}\,dX$. To see this, put $b_1^2=c^2+d$. Variation of constants gives

$$
 \frac{\sin(b_1x)}{b_1}-v_0(x)
 =\int_0^x\frac{\sin(b_1(x-t))}{b_1}\frac{d\,t^2}{1-t^2}v_0(t)\,dt\ge0
 \qquad (0<x<1).
$$

Since $2.32<b_1^2<2.36$, the alternating expansion yields $v_0(x)/x\le1-b_1^2x^2/6+b_1^4x^4/120\le1-x^2/3$. With $x=|X|/a$ the density ratio on the inner segment is at most $\alpha(1+x^2)(1-x^2/3)^2\le\alpha\cdot256/243<1.6$.

On the outside use the density $f$ from the entropy argument. We have $f(t)\le1/a$. Also $H(r)\le x(1-x^2/3)^2<1/2$ for $x=\sqrt{1-r^2}$, so $f(t)\le\pi t/(4B)$. Thus the density ratio is at most

$$
 \begin{cases}
 \alpha(2+t^2)/(2\sqrt{1+t^2})&0<t\le1/2,\\
 (2+t^2)/(at\sqrt{1+t^2})&t\ge1/2 .
 \end{cases}
$$

Both maxima occur at $1/2$ and are less than $1.6$.

Use the midpoint difference in the upper $z$ half-plane by substituting $s=\sqrt{1-z^2/a^2}$, with positive real part. At $z=ia$ its value $\delta$ is real with $|\delta|\le(p/2)\log2$. Indeed the discrete and continuous counting functions differ by at most $p/2$ and agree at $T_n$. Integration by parts against $\log(1+a^2/t^2)$ gives the bound. For general $z$ the argument of $1-z^2/t^2$ varies monotonically through at most $\pi$, giving the same phase bound as before. Poisson averaging each logarithmic distance gives $\int D P_a^{\rm line}=\delta$. The boundary integral of the real part of the exponential is at most $e^\delta$ by positivity. Hence for $0<p\le1/40$,

$$
 \begin{aligned}
 \mathbb E e^D-1&=\mathbb E(e^D-1-D)\\
 &\le1.6\left(e^\delta\sec(\pi p/2)-1-\delta\right)\le2.1p^2 .
 \end{aligned}
$$

For the last step use $e^{|\delta|}<1.009$, $|\delta|<0.347p$, and $\sec u-1\le u^2/(2-u^2)$. The first folded moment gives a stronger bound here without density domination.

### [A022](../../articles/PC-ESP-01-A022/paper.md)

### A reverse entropy estimate

Put $R=e^D\cos\psi$ and $h=\sec\psi-1$. For $p\le1/6$ we have $\cos\psi\ge1-\pi^2/288>0.965$, so

$$
 0\le h\le\psi^2/(2\cdot0.965)\le1.28p^2,\qquad
 \mathbb E h\le0.116p^2 .
$$

The midpoint identities give $\mathbb E R=1$ and $\mathbb E(-\log R)=\mathbb E\log(1+h)\le0.116p^2$. By Pinsker's inequality, $\mathbb E(R-1)_+\le\sqrt{0.116/2}\,p<0.241p$. Indeed partition into $R>1$ and its complement and apply Jensen on both. If the two probabilities of the first event are $a,b$ under the original and tilted laws, the binary relative entropy as a function of $a$ has minimum zero at $b$ and second derivative at least four. The entropy therefore dominates $2(a-b)^2$.

Thus $\mathbb E e^D=1+\mathbb E Rh\le1+(0.116+1.28\cdot0.241p)p^2$. At $p\le1/8$ we can instead use $\cos\psi>0.98$, $h\le1.26p^2$, $\mathbb E h\le0.114p^2$ and $\sqrt{0.114/2}<0.239$. Applying Fatou's lemma to the trial products yields

$$
 J/J_*\le
 \begin{cases}
 1+0.152p^2&0<p\le1/8,\\
 1+0.168p^2&1/8<p\le1/6.
 \end{cases}
$$

## Attribution within the study

**A020 and A021.** A020 gives a single-Poisson comparison. A021 derives the $1/8$ range using complete monotonicity and a folded phase. Neither argument establishes monotonicity of the evaluation constant in height.

**A022 and A023.** A023 uses a tilted first moment and three exterior estimates. The entropy argument of A022 uses Pinsker’s inequality and two separate verification programs. The stationary argument has its own proof.

**A017 and A020.** The global comparison uses a deficit at a single point. For $0<p\le 1/20$, A017 gives the strict comparison at $Y\ge 7p$. For $0<Y<7p$, use the local rectangle up to $Y=0.28$ and the global estimate from $Y=0.28$ in A023. A020 gives an alternative trial estimate using a single Poisson density.

**A017 and A021.** A021 uses the complex evaluation argument of A017. Convex phase weights improve the real-axis trial estimate. The corollary at $1/20$ gives a variant.

**A019 and A020.** The threshold $1/8$ in A019 concerns a local rectangle. The threshold $1/18$ in A020 concerns a trial bound for all heights.

**A019 and A021.** The angular inequalities and the rectangle through height $0.28$ occur in both papers. A021 treats the remaining heights by a trial bound. The alternative estimate for $J$ gives a separate lower bound.

**A019 and A022.** A022 starts from the local argument and reduces the bound on the imaginary component by integrating outside a central interval. The range through $1/6$ also requires a comparison of masses.

**A019 and A023.** Both articles use division by a zero. Passing from the cutoff $0.22$ to $2/9$ uses an explicit monotonicity inequality. The two numbers differ.

## Related material

These articles in the same volume share arguments or background with this study.

- [A225 · A conformal formula for the small-exponent limit of point evaluation](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A225/paper.md)
- [A229 · An integral-free formula for the small-exponent constant and a phase derivative](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A229/paper.md)
