# The covariance of the two logarithms in the dual kernel

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · Research manuscript

## Proposed extension

With the notation, reproducing identities, four certified integrals and correction argument of [A024](paper.md), we obtain for $1.98\le p\le2$ and every $y\ge0$
$$
 K_p(y)\le\mathcal C_p\exp\{-0.0008(2-p)\min((\pi y)^2,1)\}.
$$
At $1.985\le p\le2$ the coefficient in A024 is stronger. We address the extra exponent interval here. See [Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57) and the [related announcement](https://arxiv.org/pdf/2612.21879#page=4). No priority is inferred from the unspecified range in that announcement.

Write $a=\pi y$, $q=p/(p-1)=2+\tau$, $s=q-1$, $\epsilon=2-p=\tau/s$. Thus $0\le\tau\le1/49$. Keep $G_a=\operatorname{sinc}(\pi x+ia)$, $k=G_0$, $M(q,a)=\int |G_a|^q$, $m=S(2a)$, $I(p)=\int |k|^p$, $N=I(p)^{-s}$ and $B=S(pa)^s$. Primes in the exponent calculations refer to q unless indicated otherwise. The two kernels are $G_a$ and $G_a+H$ with $H=|F|^{p-2}F/J_0-k$ from the minimizing function $F$ at zero. All integrals on the line use $dx$.

## 1. Real integrals

By the original $I_1$ enclosure, $I''(p)<.86$ in the whole new range, where derivatives of I are in its own argument. Hence $|I'(p)|<.441$, $1\le I(p)<1.009$, $N\ge .99$, $|N'|<.46$ and $(\log N)'',N''\ge-.69$ by the calculation in A024. For the lower bound on N one can use $s\log I\le(50/49)\cdot .009<.01$.

Here is an extrapolation of the refined integral. The bound $I''(1.5)<13$ follows by using $\sup_{0<z\le1} z^{3/2}\log^2 z<1/4$ on $|x|\le2$. Outside, this function increases in z up to $1/(2\pi)$, so use $z=1/(\pi|x|)$ as majorant. With $u=\log(2\pi)<1.84$ the doubled tail is $4(u^2+4u+8)/(\pi^{3/2}\sqrt2)$. Interpolating $I''$ by Hölder between 1.5 and 1.97 gives
$$
 I''(1.96)\le(13\cdot .874^{46})^{1/47}<.926,\qquad I(1.96)<1.02.
$$
Monotonicity follows from $|k|\le1$.

## 2. Heights starting at .37

Use the variables $h=4a$, $r=e^{-2a}$, $\theta=e^{2\pi ix}$, $B_0=\log|2iy/(x+iy)|$, $V_0=\log|1-r\theta|$ and $Z=B_0+V_0$ of the kernel calculation. Under $d\mu_2=|G_a|^2dx/m$ the angle is uniform. The Poisson measure $P_y$ of A024 gives for $j\ge1$
$$
 \mathbb E_{P_y}(B_0\theta^j)=r^j L(jh)/2,\qquad
 L(v)=\int_0^\infty e^{-u}\log(1+v/u)\,du .
$$
Indeed the Fourier pairing in A024 uses the j-th power of the inner function in place of its first power, replacing h by jh. The zero moment vanishes. Multiplying by $|1-r\theta|^2/(1-r^2)$ gives
$$
 \mathbb E_{\mu_2}(B_0\cos(2\pi jx))
 =\frac{r^j}{2(1-r^2)}
 [L(jh)-L((j-1)h)-r^2(L((j+1)h)-L(jh))].
$$
This is nonnegative by concavity and increase of L. At $j=1$ it is at least $rL(h)/2$. The absolutely convergent series for $V_0$ has cosine coefficients $-r^j/j$ and zero mean. Consequently $2\operatorname{Cov}_{\mu_2}(B_0,V_0)\le-r^2L(h)$. Retaining this term improves the estimate obtained by the triangle inequality.

For $.37\le a\le.9$ the integration by parts for $C(a)$ in A024 gives $C(a)>-.059$. The sine is nonnegative up to $\sqrt3$ and the variation of the remaining part is below $.068$. The second moment of $B_0$, its mean $-r^2L(h)/(1-r^2)$ and the Fourier estimate for $V_0$ now give
$$
 \operatorname{Var}_{\mu_2} Z
 \le\frac{(1+r^2).823+.118r+r^2/2}{1-r^2}
 -\left(\frac{r^2L(h)}{1-r^2}\right)^2-r^2L(h)<1.1 .
$$
The certificate uses intervals of length $.005$. In the first term use r at the left endpoint. For each subtraction take $r^2$ at the right endpoint and the lower bound $.577+\log h+1/(1+h)$ at the left endpoint from A024. The squared mean of Z is bounded by the second moment of $B_0$, below $1.5^2$.

Since $Z\le\log(2.96)<1.09$, the density tilt multiplies this variance bound by at most $\exp(2.6\tau)$ as in A024. Thus $\operatorname{Var}_{\mu_q} Z<1.17$. From $.9$ onwards use the large-height bound $1.432^2$ of A024 before tilting, giving $2.17$ after the tilt. With $D$ the derivative deficit of A024, the respective estimates
$$
 D(1.48)-(1.17+.69)\tau/2>.0008,\qquad
 D(2)-(2.17+.69)\tau/2>.0008
$$
yield $\log(NB/M)\ge.0008\tau$ by Taylor expansion from $q=2$. Only positive heights are used here.

## 3. Small heights before correction

For $0<a\le.37$ put $W=N(B-1)-M(q,a)+M(q,0)$. At $q=2$ we have $W=0$ and $W'=mD(4a)>.158a^2$. For the last inequality divide $[0,.37]$ into intervals of length $.005$, using $m\ge1+2a^2/3$ at the left and the decrease of $D(4a)/a^2$ with the lower estimate at the right. Both properties of D are proved in A024.

We have $B\le1.12$, $B-1\le.76a^2$, $0\le B'\le.04a^2$ and $B''\ge.26a^2$. Indeed for $v=pa$,
$$
 B'/B=\log S(v)-v(\log S)'(v)/q
 \le v^2(1/6-1/(3q))+v^4/(45q).
$$
Use the Euler product for $(\log S)'(v)\ge v/3-v^3/45$ and $(\log S)''(v)\ge1/3-v^2/15$. The latter follows termwise from $(1-x)/(1+x)^2\ge1-3x$ for $x\ge0$. Then $(\log B)''=a^2(\log S)''(v)/s^3$. The other estimates follow by integration of the exponential or the bounds in A024 with $s\le50/49$.

Use $u=|G_a|^2-k^2$ and $w=\sqrt{k^2+v}$ for $0\le v\le u(x)$ in the double integral of A024. Write $\iint$ for integration over this region. Instead of dropping the linear logarithm, observe that
$$
 \iint\log w=(\gamma-1.5)(m-1)+B'(2)-mD(4a)\le-.73a^2 .
$$
Here $B'(2)$ means the derivative at the Hilbert exponent, with a fixed. This identity follows by differentiating W once at two. The sign uses $m-1\ge2a^2/3$.

The second derivative of the integrand $(q/2)w^\tau$ equals $w^\tau(\log w+(q/2)\log^2 w)$. For $w\le1$ it is at most $\log w+(1+3\tau/2)\log^2|k|$ by $1-e^{-v}\le v$ for $v\ge0$. For $w>1$ its excess over $\log w$ is at most $e^{.027\tau}(1+3\tau/2).027^2$. Since $\int u=m-1\le.70a^2$, this latter excess costs less than $.001a^2$. The integrable majorants in A024 still apply. Thus
$$
 W''/a^2\ge-.69\cdot.76-2\cdot.46\cdot.04+.99\cdot.26
              -1.031\cdot2.606-.001+.73>-2.30.
$$
This gives $W\ge\tau a^2(.158-1.15\tau)$.

## 4. The correction

The tail proof in A024 uses $J_0\le1.009$ and $1-\pi^{-p}>.88$. The same tail mass bound $3.2e^{-v/2}$ holds. With $\delta=\epsilon/p$ and $\rho=1/2-\delta$ the excess above logarithm ten has norm less than $.021$ by the bound
$$
 \frac{3.2}{p^2}e^{-10p\rho}(2/\rho^2+2\delta/\rho^3)<.021^2.
$$
For $u=-\log z$ set $m=\min(u,10)$ and $g(z)=ze^{\epsilon m}|m-.42|$, with $g(0)=0$. Splitting the exponential difference at $ze^{\epsilon m}$ gives the separate tail estimate above. The linear lower branch and the derivative on the upper branch show that $g$ has Lipschitz constant below $10e^{.2}<12.3$. Its squared norm at $|k|$ is below $.926-.84\cdot.422+.42^2\cdot1.02<.867^2$ by Section 1. The orthogonal projection calculation in A024 therefore gives
$$
 \|H\|_2\le
 \frac{1.009\cdot.888\epsilon}{\sqrt{1-(12.3\cdot1.009\cdot.02)^2}}
 \le .93\epsilon .
$$

For the imaginary increment the bound becomes $(1+\tau/2)1.001\cdot.82\cdot.776^{3/4}<.687$ times $\tau a^2\sqrt{\|H\|_2}$. For the real increment the old Hessian estimate still holds since $(3+\tau+2\log1.24)1.24^\tau<3.5$. The same average along the segment and Cauchy–Schwarz yield $1.954\tau a^2\|H\|_2$. Thus after both increments the remaining difference in the dual bound is at least
$$
 \tau a^2(.158-1.15\tau-.687\sqrt{.93\epsilon}-1.954\cdot.93\epsilon)
 \ge .003\tau a^2 .
$$
Divide by the upper bound $1.12$ for $\mathcal C_p^s B$, then by s. Since $\tau/s=2-p$, this proves the proposed comparison together with Section 2. At $a=0$ or $p=2$ use the exact identities.

## Reproduction

Run the four programs in [A024](paper.md) for the integral enclosures and then **python -B covariance-check.py** with assertions enabled. Compare with [the recorded output](covariance-check.txt). The additional certificate uses lower partial sums for the logarithm of arguments above one and positive exponential sums with a geometric bound for the remainder. The finite grid is used only through inequalities valid on entire intervals. In particular no sampling of an unknown extremizing function is assumed.
