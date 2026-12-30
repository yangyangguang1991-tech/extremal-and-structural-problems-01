# A signed projection and a centered Hessian estimate

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Main article](paper.md) · [Covariance](covariance.md) · [Imaginary increment](increments.md) · [Certificate](signed-check.py) · [Output](signed-check.txt)

## Result and inputs

Write $K_p(y)$ for the normalized point evaluation power of A024 and $\mathcal C_p=K_p(0)$. We propose
$$
 K_p(y)\le\mathcal C_p\exp\{-0.0001(2-p)\min((\pi y)^2,1)\}
 \qquad (1.970\le p\le2,\ y\ge0).
$$
On smaller exponent intervals keep any stronger bounds from the earlier estimates. See [Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57) and the [announcement of further cases](https://arxiv.org/pdf/2612.21879#page=4). The announcement does not list the additional exponents. We make no claim about priority.

We use the reproducing identities, derivative deficit $D$, segment argument and real integral enclosures of A024. The covariance formula and the estimate for the logarithmic integral in the imaginary increment argument are also inputs. Neither of the two earlier range conclusions is needed.

Write $a=\pi y$, $q=p/(p-1)=2+\tau$, $s=q-1$, $\epsilon=2-p=\tau/s$, $k(x)=\operatorname{sinc}(\pi x)$ and $G_a(x)=\operatorname{sinc}(\pi x+ia)$ with $\operatorname{sinc}(v)=\sin(v)/v$. Let $I(p)=\int |k|^p$, $M(q,a)=\int |G_a|^q$, $N=I(p)^{-s}$, $S(v)=\sinh(v)/v$ and $B=S(pa)^s$. Use continuous values at zero. All real integrals use $dx$. Differentiation in the dual exponent follows the curve $p=q/(q-1)$.

Since $\tau\le3/97$, $I''(1.97)<.874$ and $-I'(2)=1-\gamma$, we have $|I'(p)|<.45$, $1\le I(p)<1.014$ and $N>.985$. Thus $|N'|<.464$ and $(\log N)'',N''\ge-.701$ by retaining the square $(.422/1.014)^2$ as in A024.

## 1. Two harmonics at positive heights

Let $.4\le a\le.9$, $h=4a$, $r=e^{-2a}$ and $u=r^2$. Use $B_0,V_0,Z=B_0+V_0$, $\mu_2$ and $L(h)=\int_0^\infty e^{-t}\log(1+h/t)\,dt$ as in the covariance argument. The first two nonzero modes give
$$
 2\operatorname{Cov}_{\mu_2}(B_0,V_0)
 \le-\frac{u}{1-u}(L(h)-.694u)-\frac{u^2}2\log\frac{1+2h}{1+h}.
$$
Indeed $L(2h)-L(h)\le\log2<.694$ by the defining integral. The same difference is at least $\log((1+2h)/(1+h))$ by Jensen, since $\log((t+2h)/(t+h))$ is convex in $t$. For the second cosine coefficient, replace the next difference by this second difference using concavity of $L$. All subsequent signed terms are nonpositive.

A useful lower bound is
$$
 L(h)\ge .577+\log h+\frac{h+3}{h^2+4h+2}.
$$
In the representation $L(h)=\gamma+\log h+\int_0^\infty e^{-t}/(h+t)\,dt$, insert the factor $1-(t^2-4t+2)^2/(h^2+4h+2)^2$ in the last integral. The quotient after division by $t+h$ is a polynomial. Its integral follows from the factorial moments of the exponential density.

For $.4\le a\le.43$ the cosine integral $C(a)$ of A024 exceeds $.111$. In its integration by parts use
$$
 f(t)=\frac{\log^2(2/\sqrt{1+t^2})}{1+t^2},\qquad
 C(a)=-\frac1{\pi a}\int_0^\infty f'(t)\sin(2at)\,dt .
$$
The integrand with the minus sign is nonnegative through $\sqrt3$. On $[0,1.6]$ use $\sin z\ge z-z^3/6$ and integrate by parts once more. Beyond $\sqrt3$ the variation of $f$ is less than $.068$. Thus
$$
 C(a)\ge\frac2\pi\left(\int_0^{1.6}f(t)(1-2(.43)^2 t^2)\,dt-.0016\right)
          -\frac{.068}{.4\pi}.
$$
Here $f(1.6)<.001$. The integral has a positive decreasing integrand. Use a right sum with mesh $.001$. For $.43\le a\le.5$ and $.5\le a\le.9$ use respectively $.038$ and $-.044$ from A024.

For any of these lower bounds $c$ we obtain
$$
\begin{aligned}
 \operatorname{Var}_{\mu_2} Z\le{}&
 \frac{(1+u).823-2rc}{1-u}+\frac u2+\frac{u^2}{8(1-u)}
 -\left(\frac{uL(h)}{1-u}\right)^2\\
 &-\frac{u(L(h)-.694u)}{1-u}-\frac{u^2}2\log\frac{1+2h}{1+h}.
\end{aligned}
$$
The first harmonic in the second moment of $V_0$ has been kept separately. For all later terms use $1/j^2\le1/4$. The mean and supremum bounds of the imaginary increment proof multiply the variance by at most $e^{1.5\tau}$ under the tilt to $\mu_q$. The positive curvature difference is at least $.042$ by $S(v)\ge1+v^2/6$.

On each interval of length $.001$ use the lower height in $D(4a)$, the lower and upper radii as appropriate, and the lower height for the increasing functions of $h$ in the subtractions. In the first covariance term use the larger $u$ inside the parenthesis and the smaller outside. It follows that
$$
 D(4a)-(\operatorname{Var}_{\mu_q} Z+.701-.042)\tau/2>.0001.
$$
These estimates also apply at every intermediate dual exponent. From $.9$ onwards use $D(3.6)$ and the variance bound $1.432^2 e^{2.57\tau}$ of A024, dropping the positive curvature difference. Taylor at two now gives $\log(NB/M)\ge .0001\tau$ throughout $a\ge.4$.

## 2. A signed estimate for the correcting kernel

Normalize the real minimizer by $F(0)=1$, and put $J_0=\int|F|^p$, $A=|F|^{-\epsilon}F/J_0$ and $H=A-k$. Use zero values at zeros. Then $1\le J_0\le I(p)$, $|F|\le1$, $H$ annihilates the band and $F-k$ is orthogonal to $k$. We prove $\|H\|_2\le .923\epsilon$.

For $|v|\le1$ put $T(v)=v\exp(\epsilon\min(-\log|v|,10))$ with $T(0)=0$. The slopes on both sides of zero lie in $[1-\epsilon,e^{10\epsilon}]$, including the one-sided slopes at the clipping points. Write $c$ for the midpoint of this interval, so $c\ge1$ and $T(v)-cv$ has Lipschitz constant less than $.19$. By the tail estimate in A024,
$$
 \|J_0 A-T(F)\|_2\le .023\epsilon .
$$
Indeed the pointwise error is at most $\epsilon |F|^{1-\epsilon}(-\log|F|-10)_+$. The tail coefficient is at most $2+1.014/.88<3.2$. With $\rho=1/2-\epsilon/p$ the squared coefficient is bounded by
$$
 \frac{3.2}{p^2}e^{-10p\rho}\left(\frac2{\rho^2}+\frac{2\epsilon}{p\rho^3}\right)<.023^2 .
$$
In particular $A\in L^2$, so the orthogonality to the Hilbert band follows by density as in the main paper.

Let $\Pi$ project off the span of $k$. The squared norm of $\Pi T(k)$ is the variance of $\exp(\epsilon\min(L,10))$ under the probability $k^2dx$, with $L=-\log|k|$. Clipping from above decreases variance by the independent-copy formula. Under this measure the mean of $e^{\epsilon L}-1$ is at least $.422\epsilon$. The trapezoid bound for the exponential gives
$$
 \|e^{\epsilon L}-1\|_{L^2(k^2dx)}
 \le\frac\epsilon2(\sqrt{I''(2)}+\sqrt{I''(2-2\epsilon)}).
$$
The covariance paper gives $I''(1.5)<13$. Interpolate by Hölder to get $I''(1.94)\le (13^3 .874^{44})^{1/47}<1.020^2$ while $I''(2)<.935^2$. Subtracting the squared mean gives $\|\Pi T(k)\|_2\le.882\epsilon$.

For $d=\|F-k\|_2$ project $J_0A-cF$ by $\Pi$. The resulting two terms are orthogonal. The Lipschitz and clipping bounds therefore yield
$$
 J_0^2\|H\|_2^2+c^2d^2\le ((.882+.023)\epsilon+.19d)^2 .
$$
Maximize the right side minus $d^2$ to get the asserted estimate.

## 3. Centering the signed second derivative

For $0<a\le.4$ let $R=\Re G_a-k$ and $I=\Im G_a$ in the rest of this section. In the real increment of A024 write $\Psi(z)=|z|^{2+\tau}-|z|^2$. We can subtract $.9\tau$ from the averaged real Hessian entry since $\int RH=0$. We average before taking the absolute value.

For $z_0=k+wR+iI$ and $0\le w\le1$ the main paper gives $|z_0|\ge e^{-.04}|k|$. For every $b\ge0$,
$$
 \int_0^1\log^-|1-bv|\,dv\le1.28 .
$$
For $b\le1$ the integral is at most one. For $b\ge2$ it equals $2/b$. In between it is $1-x\log x/(1+x)$ with $x=b-1$. Use $x(-\log x-.28)\le e^{-1.28}<.28$.

The least Hessian eigenvalue satisfies $q|z|^\tau-2\ge \tau(1-q\log^-|z|)$ for $z\ne0$. The upper bound $3.5\tau$ from A024 still holds on the entire segment since $(3+\tau+2\log1.24)1.24^\tau<3.5$. Use $b=|H/z_0|$ and average along the segment in $v$ first. The possible singularities are integrable. Thus almost everywhere
$$
 \left|\int_0^1\partial_{11}\Psi(z_0+vH)\,dv-.9\tau\right|
 \le\tau(2.6+qL)
$$
since $1.32q-.1<2.6$. The integrability needed before averaging also follows from the same logarithmic majorant.

Use $V$ in A024 with $|R|\le a^2 V$. Plancherel for $\sin(t)/t$ gives $\int V^2 dx\ge1/20$ since its leading term in absolute value is half the second derivative in $t=\pi x$, whose squared norm before the factor $1/4$ is $\int_0^1 v^4dv$. With $b=q/2$ we obtain
$$
 \int V^2(2.6+qL)^2dx
 \le b^2\,3.815-\frac{(4.45b)^2-2.6^2}{20}<1.804^2.
$$
Indeed the quadratic logarithm terms cancel in the subtraction and the remaining linear term has nonnegative sign. Cauchy-Schwarz bounds the real increment by $1.804\tau a^2\|H\|_2$.

## 4. Combining the bounds

Write $W=N(B-1)-M(q,a)+M(q,0)$. The derivative at two still exceeds $.154a^2$. As in the imaginary increment proof, $B\le1.12$, $B-1\le.77a^2$, $0\le B'\le.046a^2$ and $B''\ge.26a^2$. The linear logarithm contributes at most $(-.922\cdot2/3+.046-.154)a^2<-.722a^2$ to the second derivative of the difference of kernel integrals. Therefore
$$
 W''/a^2\ge-.701\cdot.77-2\cdot.464\cdot.046+.985\cdot.26
 -1.047\cdot2.606-.001+.722>-2.34.
$$
The quadratic bound on the imaginary increment continues to hold because its logarithmic integral depends only on the height range, and the factor $1.001$ remains valid. With $h_0=.923\epsilon$, the remaining deficit in units of $\tau a^2$ is at least
$$
 .154-1.17\tau-(1+\tau/2)1.001(.0485+22h_0^2)-1.804h_0>.001 .
$$
Divide by $\mathcal C_p^sB\le1.12$ and apply the logarithmic dual estimate of A024. Since $\tau/s=2-p$ this proves the proposed coefficient. Equality at $a=0$ or $p=2$ follows directly.

Run **python -B signed-check.py** with assertions enabled, together with the integral and increment certificates. The code imports elementary bounds from **increment-check.py**. It tests a decreasing right sum, positive exponential series with a geometric tail and lower logarithms from the inverse hyperbolic tangent series. It does not use a discretization of the unknown minimizer.
