# Midpoint errors and the cost of the full zero set

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Main article](paper.md) · [Stationary-height argument](stationary.md) · [Arithmetic certificate](green-check.py) · [Output](green-check.txt)

## Statement

Let $S(v)=\sinh(v)/v$ with $S(0)=1$. Let $K_p(y)$ be the supremum of $|f(iy)|^p/\int_{\mathbb R}|f|^p$ over nonzero entire functions of type at most $\pi$ with finite real integral, divided by $S(\pi p y)$. Write $\mathcal C_p=K_p(0)$. We propose the strict inequality
$$
K_p(y)<\mathcal C_p\qquad (y>0,\quad 1/3\le p\le 7/10).
$$
The argument depends on the continuous profile and auxiliary estimates proved in the main article A023. We use identities from the stationary-height argument, with new ranges justified below. Neither its numerical rectangles nor its conclusion on an adjacent interval are inputs.

This is a partial answer to [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The authors of [Paley–Wiener extremals via conformal maps, p. 4](https://arxiv.org/pdf/2612.21879#page=4) announce verification above two and at additional exponents without listing them. We infer no priority from the announcement.

## 1. A bound for the trial product

Use the coordinates of A023, so $Y=\pi p y$, the type is at most $1/p$, and $J=\pi p/\mathcal C_p$. The profile has $J_*=2\pi/c_0$, $1.1419<c_0<1.14191$ and $2.63<a<2.64$. For the inverse phase $X$ of the outer ray put $H_0(q)=X(q)^{-2}$.

**Divided differences.** The phase derivative gives
$$
X'(q)=(\pi c_0/2) X(q)^2 w(X(q)).
$$
The right side is a completely monotone function of $X$ on $(a,\infty)$ by the outer-ray lemma of A023. Thus $X'$ is completely monotone in $q>0$. Indeed, induct on the order of the derivative of $X'$. A term with $m$ factors of derivatives of $X$ in the derivative of order $n$ has sign $(-1)^m(-1)^{n-m}$, by the chain rule and the induction hypothesis. The same calculation for the composition with $x^{-2}$ gives complete monotonicity of $H_0$. Hence $-H_0'$ is positive and log convex, by the Laplace representation for completely monotone functions and Hölder's inequality.

For fixed $t>0$ this makes
$$
\log\left|1-\frac{X(t)^2}{X(q)^2}\right|-\log|q-t|
=\log\int_0^1[-H_0'(t+v(q-t))]\,dv-\log H_0(t)
$$
convex in $q$. The integral preserves log convexity by Hölder. The singularity at $t$ has been removed. The divided difference extends continuously to zero since $X(0)=a>0$.

**Midpoint discrepancy.** For $0<t<np$ let $D+i\psi$ be the boundary difference for the first $n$ cells of A023 at $X(t)$. The preceding convex term contributes a nonpositive midpoint error. The remaining error, for $\log|q-t|$, only increases on adjoining any omitted cell of the full lattice, by concavity on that cell. Consequently, almost everywhere,
$$
D\le p\log(2|\cos(\pi t/p)|).
$$
Here is the normalization. Scale out $p$, write $z=t/p$ and take cells from $-m$ to $m$. At $z=0$ the sum of the log midpoint values is $2\log(\Gamma(m+1/2)/\Gamma(1/2))$. Subtracting $2m\log m-2m$ gives the limit $\log 2$ by Stirling's formula. For fixed $z$ the change of the integral tends to zero, by evaluating the antiderivative at the two ends. The change of the sum tends to $\log|\cos\pi z|$ by the Euler product paired about zero. Midpoints themselves may be omitted.

Use the exact first moment $\mathbb E e^D\cos\psi=1$ of A023. The integrand of $\mathbb E e^D-1=\mathbb E[e^D(1-\cos\psi)]$ vanishes outside the active cells. Within a folded cell put $u=2\,\mathrm{dist}(t/p,\mathbb Z)$. The majorant is
$$
g_p(u)=(2\cos(\pi u/2))^p(1-\cos(\pi p u/2)),\qquad 0\le u\le1.
$$
It need not increase. The folded density is decreasing by the convexity proved in A023. Integrating its upper level sets bounds the weighted average by the largest average over an initial interval $[0,v]$. The total exterior probability is below $.269$. Fatou's lemma with the infinite trial product now gives
$$
 J/J_*-1 \le .269\sup_{0<v\le1} v^{-1}\int_0^v g_p(u)\,du.
$$

| Lower $l$ | Upper $P$ | Bound for $J/J_*-1$ | Log bound $\Delta$ |
|---:|---:|---:|---:|
| $1/3$ | $1/2$ | .022985 | .0232 |
| $1/2$ | $3/5$ | .030947 | .0310 |
| $3/5$ | $2/3$ | .037042 | .0367 |
| $2/3$ | $7/10$ | .040114 | .0395 |

The certificate partitions $[0,1]$ into 1,200 equal cells. Use an upper bound for the cosine base at the left, with exponent $P$ for a bound at least one and $l$ otherwise. Bound the other factor at the right with $P$. Prefix averages of a step function are monotone on each cell or constant, so the cell ends suffice. For the last column use $\log(1+x)\le x-x^2/2+x^3/3$. Only the last column enters the subsequent comparisons.

## 2. An extra coefficient at a positive maximum

Suppose strictness fails. Since $J/J_*<1.041<c_0$, the Hardy estimate in A023 gives strictness at sufficiently large heights. As in the stationary-height argument, continuity and compactness yield a maximum at some $Y>0$ and an extremizer $F$ of integral $J$. Keep it fixed. Put $u=p\log|F|$ and $\ell=\coth Y-1/Y$. Then
$$
u(iY)\ge\log S(Y),\quad u_x(iY)=0,\quad u_t(iY)=\ell
$$
for vertical coordinate $t$. An upper half-plane zero could be reflected to increase the value. Hence $A(z)=e^{iz/2}F(z)^{p/2}$ is analytic in that half-plane for a choice of logarithm and belongs to $H^2$ by the Hardy bound for $e^{iz/p}F$.

Map the disk by $z=iY(1+\zeta)/(1-\zeta)$. The disk function $A(z)/(1-\zeta)$ has squared norm $J/(4\pi Y)$ with normalized arc measure, by the Hardy change of variables. Its logarithmic derivative at zero is $1+Y(\ell-1)=2Y/(e^{2Y}-1)$. Keeping the first two coefficients in Parseval gives
$$
 J/J_*\ge c_0(1-e^{-t})\left(1+\left(\frac{t}{e^t-1}\right)^2\right),\qquad t=2Y .
$$
Write $u=t/(e^t-1)$. After removing $c_0$ the derivative is $e^{-t}(1-2(t-1)u-u^2)$. For $t\ge1.5$ the decreasing $u$ is below $.44$, and $e^t-1>(5/2)t(t-1)$. To see the latter put $x=t-2$. For $-.5\le x\le0$ use $e^t\ge7(1+x)$, leaving $1-x/2-5x^2/2>0$. For $x\ge0$ include $7x^2/2$, leaving $1-x/2+x^2>0$. Thus the derivative is positive since $.8+.44^2<1$. At $t=1.5$ the bound including $c_0$ exceeds $1.051$, so $Y<.75$.

## 3. Charging all the zeros

Write $s=\sqrt{1+Y^2/a^2}$ and $\kappa=2-s$. In the slit domain of A023 let
$$
 D_Y(w)=G_D(iY,w)-\kappa\int_{-a}^a G_D(X,w)\,d\omega(X),
 \qquad Q(Y)=(1/6-.11237)Y^2-(1/180+2.58/(4\cdot2.63^4))Y^4 .
$$
The Green comparison gives $D_Y\ge0$. In particular $pD_Y(w)+Q(Y)\le\Delta$ for each zero in the domain. We first exclude a closed disk of radius $R>Y$ as specified below. This ensures $F(0)\ne0$ before derivatives at zero are used.

Write the zeros as $w=a_w-ib_w$ with multiplicity, $b_w\ge0$. Put $k=u_t(0)$. By A023, $\Theta=F^*/F$ is inner in the upper half-plane. It extends through the real axis after canceling common zeros, so its only possible singular factor is an exponential at infinity. The inner factorization gives
$$
 k=k_0+p\sum_{b_w>0} b_w/|w|^2,\qquad k_0\ge0,\qquad
 |\Theta(x+it)|\le e^{-2k_0t/p}\quad(t>0).
$$
For the derivative at zero use the zero-free disk and the convergence of the Blaschke sum to differentiate the logarithmic moduli there. In the lower half-plane $u(x-it)\le(1-2k_0)t$ for $t>0$. Also $k_0\le1$, since otherwise $e^{iz/p}F$ would be bounded on both half-planes and decay in the lower one.

There is an extra charge for the exponential. In the right half-plane coordinates $\xi$ of A023 write $Z=z(\xi)$ and $\sigma=2\xi/(1+\xi^2)$. The harmonic function $H=a\Re\sigma-\Im Z$ is nonnegative and vanishes almost everywhere on the boundary. The preceding bounds give $u(Z)-a\Re\sigma+k_0H\le0$ in both half-planes of $Z$. Factor the bounded function obtained by multiplying $e^{-a\sigma/p}F(Z)$ by $\exp(k_0(a\sigma+iZ)/p)$. Its boundary modulus and zeros are unchanged. Restoring the harmonic term gives
$$
 \Delta\ge Q(Y)+k_0 C_\infty+p\sum_{w\in D}D_Y(w),
 \qquad C_\infty=as-Y-\kappa(a-1).
 \tag{1}
$$
Indeed the inner average of $H$ is $a\int r\,d\mu(r)=a-1$. Divide the folded identity of A023 by the density of $P_1$ and take the outer coordinate to infinity. The inner ratios converge boundedly to $r$ and the outer density ratio tends to $1/a$. All other potential differences are nonnegative. One may first keep a finite set of zeros and then increase the set. Real zeros on the cuts have $b_w=0$.

**Real lower bound.** For $0\le L\le Y\le H_1\le.75$ use
$$
 s_-=\sqrt{1+L^2/2.64^2},\quad s_+=\sqrt{1+H_1^2/2.63^2},\quad
 v=1-t^2/2.63^2,\quad b=\sqrt v.
$$
For $0<t<2.63$ the following is a lower bound for $D_Y$ on $[-t,t]$:
$$
 d(t)=\max\{0,\operatorname{arctanh}(b/s_+)-
 (2-s_-)(v/2+\log(1+b)+.594v^2/4)\}.
 \tag{2}
$$
In the real-radius proof of A023 the quotient $y_0(x)/(1-x^2)$ decreases and is the average of $\cos(cxt)$ with density proportional to $y_0(t)$ on $[-1,1]$. The second moment under that density is at most $1/5$, by comparison with the density proportional to $1-t^2$ and reverse Chebyshev on the positive half. Thus the quotient is at least $1-.174x^2$ since $c<1.316$. The lower polynomial for $v_0(x)/x$ in the exterior-mass proof gives $1-.420x^2$ or more. With $x^2=1-u^2$ the profile product is at least $u^3(1-.594(1-u^2))$. Integrating $A'(u)/2=(1-\text{profile product})/(1-u^2)$ up to $b$ gives the expression in parentheses in (2). Use the monotonicity of the **true difference** in the real-radius variable before substituting $b$. The approximation $d$ needs no monotonicity.

**Disk and slope.** A nonnegative harmonic function in the lower half-plane majorizes the Poisson integral of any smaller nonnegative boundary data. An interval subtends at least a right angle in the closed half disk on its diameter. Hence $Q(L)+ld(R)/2>\Delta$ excludes a zero of modulus at most $R$ using (2), also on the real diameter. This first step uses only the single-zero bound.

For an excluded radius $R$ define $C_R$ as any positive lower bound for both $C_\infty$ and
$$
 \frac2\pi\int_0^R\frac{D_Y(t)}{1+(t/R)^2}\,dt .
$$
The paired Poisson kernels at $t,-t$ for $w$ with $r=|w|\ge R$ have sum at least $2b_w/(\pi(r^2+t^2))$ by convexity of the reciprocal. Thus $D_Y(w)\ge (b_w/r^2) C_R$ for each lower zero, and (1) yields
$$
 Q(L)+k C_R\le\Delta .                                    \tag{3}
$$

If a zero has modulus at most $R'\ge R$, subtract the boundary step of height $d=d(R')$ on $[-R',R']$ for this zero only. Its harmonic extension costs at least $d/2$ there. Applying the previous pairing to the nonnegative remainder on $[-R,R]$ loses at most $d R/2$ in the integral coefficient, since $(2/\pi)\int_0^R dt/(1+(t/R)^2)=R/2$. For a real zero just use its boundary value. As $p b_w/r^2\le k$, we obtain the necessary condition
$$
 Q(L)+k(C_R-dR/2)+ld/2\le\Delta.                            \tag{4}
$$
In particular (4) never counts a Poisson contribution twice.

## 4. Closing the height intervals

Use equations (2) and (3) of the stationary-height argument with $T=H_1^2/R^2$ and $B=kY/p$. They require the established disk, stationarity and the inner factorization. The first variation of A023 applies since $p<1$. For a proposed $K\in[.08,.12]$ we have $k/Y>K$ whenever
$$
 1/3-H_1^2/45>K+(1-KL)^2/4+H_1^4((1/3+K)/R)^2/4 .
$$
Indeed the function $b+(1-bY)^2/4$ is increasing on $0\le b\le K$, and $|u_x(0)|\le Y^2(1/3+K)/R$ if $k/Y\le K$. Use $\ell/Y\ge1/3-Y^2/45$. With this lower bound for $k$, (3) may already contradict the cap. Otherwise (4) can enlarge the disk whenever $C_R-dR/2\ge0$ and substitution of $KL$ violates (4). Each successful enlargement preserves earlier lower bounds for $k/Y$.

For the remaining rectangles put $e=H_1^2$. The symbols $x_w,m_w$ of the stationary-height argument satisfy $x_w\ge m_w^2$. Thus
$$
 \frac{x_w+m_w}{1+x_w+2m_w}\ge\frac{m_w}{1+m_w}.
$$
Using the residual term and $m_w\le B$ gives $Y\ell\ge pB/(1+B)$. Combining with (3) yields
$$
 \frac{K}{p}\le B/Y^2\le b/e,\qquad
 b=\min\left\{\frac e{3l-e},\,\frac{(\Delta-Q(L))e}{lLC_R}\right\},
$$
omitting the second term when $L=0$. This avoids extrapolation of the exterior-mass bootstrap.

Write $E(x)=(1-\exp(-2x/(1+T)))/2$ and $f(x)=-\log(1-pE(x)/(1+p))-px/2$. Projection and the canonical product give
$$
 f(B)/Y^2\le (T+.021)/12-.0049L^2 .
$$
Here $1/180-.75^2/945>.0049$ replaces the smaller-height constant. No upper bound for the imaginary part is needed. The projection inequality holds for these exponents by the real integral identity of A023. For $r(x)=1/(1+T+x+x^2/3)$ set
$$
 U(x)=r(x)/(1+P)-1/2+lr(x)^2 x/(2(1+P)^2).
$$
As in the stationary-height argument $f(x)/(px)\ge U(x)$. Concavity and $f(0)=0$ reduce the lower bound to
$$
 \frac{f(B)}{Y^2}\ge \min\{K U(Ke/l),lbU(b)/e\}
$$
when $U(b)>0$. The first term uses the decrease of $f(x)/x$ for the actual exponent before bounding it by $U$. The second uses $p\ge l$ after the positivity test. Each remaining rectangle gives a strict contradiction.

## 5. Arithmetic and scope

Run **python -B green-check.py** without optimization. All table comparisons use integers or rational numbers. For cosine the even and odd final indices in the alternating series give upper and lower bounds. Rational powers use the next grid point after an integer root comparison. For (2) the grid is $10^{-13}$. In the logarithm routine reduce by powers of two, then sum 16 terms of the inverse hyperbolic tangent series at an argument at most $1/3$. This rounds down. In the upper bound for $\log(1+b)$ only the reduced interval $[1,2]$ is needed. Rounding the argument down loses at most one grid unit. For the powers, if an odd power has error at most two units, multiplying by the rounded square and rounding down costs at most $2/9+2/3+1<2$ units. The remaining series after doubling is bounded by $2(1/3)^{33}/(33(1-1/9))$. The added 1,000 grid units more than cover these errors and division roundings. Lower logarithms need no allowance.

For each of 150 height intervals of length $.005$, the integral for $C_R$ uses the lower bound (2) at the right end of every cell, valid on the entire preceding interval, with the decreasing rational weight at that end. The other bound is $1+4.26(s_--1)-H_1\le C_\infty$. The code takes the lesser. The radius search uses only successful strict inequalities, so missing a possible radius could only cause failure of a certificate. See the transcript for the counts and margins.

This proves the proposed extension subject to the indicated analytic ingredients. It gives no assertion of monotonicity in height and makes no claim for all exponents below two.
