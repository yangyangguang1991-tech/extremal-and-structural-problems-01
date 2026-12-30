# Averaging the curvature loss in the dual exponent

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Main article](paper.md) · [Covariance](covariance.md) · [Imaginary increment](increments.md) · [Signed projection](signed.md)

## Statement

In the notation of A024 we propose
$$
 K_p(y)\le\mathcal C_p\exp\{-0.0001(2-p)\min((\pi y)^2,1)\}
 \qquad(1.967\le p\le2,\ y\ge0).
$$
This concerns [Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The [announcement after (1.9)](https://arxiv.org/pdf/2612.21879#page=4) leaves some cases unspecified. We make no priority claim.

Put $a=\pi y$, $q=2+\tau=p/(p-1)$, $s=1+\tau$, $\epsilon=2-p=\tau/s$ and $T=33/967$. Thus $0\le\tau\le T<.035$. We use the dual kernels of A024, the two signed harmonics and clipping argument of Part VII, and the integral majorant for the imaginary increment in Part VI. Their earlier range conclusions are not assumed. Use $I(p)=\int |k|^p$, $k(x)=\sin(\pi x)/(\pi x)$, $N=I(p)^{-s}$, $S(v)=\sinh(v)/v$, $B=S(pa)^s$ and $M(q,a)=\int|G_a|^q$ for $G_a(x)=\operatorname{sinc}(\pi x+ia)$. Unmarked derivatives of $N,B$ and $M$ are in $q$.

## 1. Integrals over groups of periods

Use $L=-\log|k|$ and $U,V,J$ as in A024. The directed sums below give
$$
\begin{aligned}
 I''(2)&<.785,\qquad I''(1.96)<.891,\qquad I''(1.93)<.983,\\
 \int U L^2&<2.601,\qquad
 \int V^2(2.60+2.036 L)^2<2.27928<1.51^2 .
\end{aligned}
$$
Here $I''$ denotes differentiation in its own argument. The last integral measures the actual centered weight needed below.

For reproducibility, use **grouped-sinc.py**. In each half period put $|x|=n+r^3/2$ or $n+1-r^3/2$ for $0\le r\le1$. Symmetry gives measure $d(r^3)$. Use 1,536 subdivisions for $n<12$, 768 for $12\le n<72$ and 256 thereafter. Starting at $n$, enclose all periods from $n$ through $n+\max(1,\lfloor n/100\rfloor)-1$ with common bounds, stopping before 4,096. Use the first and last possible arguments $t=\pi|x|$ but the same ranges of sine and signed cosine after cancellation of $(-1)^n$.

Here are details of the enclosure. Divide the sine range by the positive argument range for $|k|$. Bound $k'$ by the range of $(\cos t-k)/t$ after removing the common sign. Before taking absolute values in $V$, add the intervals for $k/2$ and $(\cos t-k)/t^2$. On the first half period use decreasing $k$, increasing $|k'|$ and the alternating upper series through degree eight for
$$
 -k''(t)/2=\frac12\int_0^1 v^2\cos(tv)\,dv .
$$
This last function is nonnegative and decreasing there. Away from the origin the upper logarithm uses the upper argument and the lower positive sine. A tangent at the midpoint of the last period bounds the logarithm of the argument from above.

For a cell starting at $r=0$ away from the origin, use $\sin(\pi r^3/2)\ge r^3$. With $m$ subdivisions and upper argument $t_+$, take $b=\log(t_+m^3)$. The cell average of $(c+eL)^2$ is at most $(c+e(b+2))^2$ for $c,e\ge0$, by the first two moments of the negative logarithm on the unit interval. For $K$ an upper bound on $|k|$ in this cell with $K\le1$, $\log(1/K)\le b$ by evaluating at the positive endpoint. Thus in $K^{2-\delta}=K^2e^{\delta\log(1/K)}$ the singularity costs no extra power. For the tails use the decreasing integral from 4,095 in A024, with the corresponding first power or the stated logarithmic weight.

The scale is $10^{24}$. Machin's formula brackets $\pi$. The first sixteen terms in sine and cosine at the lower angle cost fewer than 40 units including argument error, since the angle is at most 1.58 and the degree-32 remainder is below one unit. After binary reduction the logarithm uses 27 odd terms in the inverse hyperbolic tangent series. Successive powers lose at most four units by contraction by $1/9$, so 250 units cover the accumulated error and tail. For $0\le z\le1$, use the exponential through degree four plus $z^5/100$, by the first omitted term and a geometric tail. Divide larger arguments by four and take fourth powers with upward rounding.

## 2. The integrated loss

The real-axis derivative $I'(2)=\gamma-1$ and the estimates above give $|I'(p)|<.453$, $1\le I(p)<1.015$, $N>.984$ and $|N'|<.468$. At the intermediate dual exponent $2+z$ use $p_z=2-z/(1+z)$. Convexity of $I''$ follows pointwise from the exponential. The chord from 1.96 to two therefore gives
$$
 I''(p_z)\le .785+2.65z,\qquad
 (I'(p_z)/I(p_z))^2\ge(.422/1.015)^2>.172 .
$$
Consequently $N''\ge-.719$. More precisely,
$$
 -(\log N)''(2+z)\le\frac{.613+2.65z}{(1+z)^3}
 \le .613+(2.65-2.7\cdot.613)z .
$$
The last inequality uses the secant bound $(1+z)^{-3}\le1-2.7z$ on $[0,T]$ and drops a negative square. In Taylor's formula the normalized density is $2(\tau-z)/\tau^2$ on $[0,\tau]$. Its mean is $\tau/3$, so the loss averages at most
$$
 A=.613+(2.65-2.7\cdot.613)T/3<.625 .
$$
We apply this only for $\tau>0$. By the same averaging, a variance bounded by $V_0 e^{1.5z}$ costs at most $V_0(1+(e^{1.5T}-1)/3)$, using the chord on $[0,T]$.

## 3. A sharper cosine bound

Use the cosine integral $C(a)$ of A024 with $f(t)=\log^2(2/\sqrt{1+t^2})/(1+t^2)$. On $.4\le a\le.43$ we obtain $C(a)>.139$. In fact
$$
 \pi a C(a)=\int_0^\infty -f'(t)\sin(2at)\,dt .
$$
The interior turning points of $f$ are $\sqrt3$ and $t_*=\sqrt{4e^2-1}$. Its total variation is $\log^2 2+2/(4e^2)<.55$. Integration by parts on the increasing interval gives
$$
 \int_0^\infty t|f'(t)|\,dt\le\int_0^\infty f(t)\,dt+2t_* f(t_*)<1.67
$$
using $\int_0^\infty f=\pi^3/24$. Here $e$ is the base of natural logarithms.

Take centers $a_0=.402,.406,\ldots,.430$ with half width $.002$. Sum $[f(j/100)-f((j+1)/100)]\sin(2a_0(j+.5)/100)$ for $0\le j<6000$. The frequency error is at most $.004\cdot1.67$, the midpoint error at most $.00432\cdot.55$ and the remaining tail at most $f(60)<.0033$. Subtract $.000002$ more for rounding and divide by the largest $\pi a$ in each interval.

The program **averaged-check.py** uses scale $10^{16}$. After binary reduction the logarithms use twenty odd terms, with each power error below three units by the recurrence $E_{\rm next}\le E/9+2/3+1$. The discarded tail is below one unit. At most ten binary shifts are needed. This gives absolute error below $10^{-10}$ for each ordinate. Reduce the sine argument to $[-\pi,\pi]$ and use seventeen terms. Reduction loses fewer than 25 units of angle. The successive Taylor multipliers have absolute values at most 1.65 initially and below .5 thereafter. The truncation error is below $10^{-20}$. Thus each sine error is below $10^{-10}$ and the stated rounding allowance covers the entire sum.

## 4. Positive heights away from zero

For $.4\le a\le.9$ put $h=4a$, $r=e^{-2a}$, $u=r^2$. Write $L_h=\int_0^\infty e^{-t}\log(1+h/t)\,dt$. The covariance calculation in Part VII improves further because
$$
 L_{2h}-L_h\le\log2-\frac12\int_0^\infty\frac{t e^{-t}}{t+h}\,dt
 \le .694-\frac1{2(2+h)}=:b_h .
$$
The first step uses $\log(1-v)\le-v$ and the second applies Cauchy to the first moment of the exponential distribution. With $c=.139$ up to $.43$, $.038$ up to $.5$ and $-.044$ thereafter, the variance under the Hilbert weight is at most
$$
\begin{aligned}
 V_0={}&\frac{(1+u).823-2rc}{1-u}+\frac u2+\frac{u^2}{8(1-u)}
 -\left(\frac{uL_h}{1-u}\right)^2\\
 &-\frac{u(L_h-u b_h)}{1-u}-\frac{u^2}{2}\log\frac{1+2h}{1+h}.
\end{aligned}
$$
As in Part VII, use $L_h\ge.577+\log h+(h+3)/(h^2+4h+2)$. In intervals of length $.001$ use the lower endpoint for increasing terms in subtractions, the upper endpoint for $b_h$, and the larger $u$ in $L_h-u b_h$. Use the smaller $u$ for the positive prefactor of this subtraction. In the leading fraction take the larger numerator and the smaller denominator.

The variance tilt is bounded by $e^{1.5z}$ by Part VI. The remaining curvature difference is greater than $.041$ from $S(pa)\ge1+(pa)^2/6$. With the derivative deficit $D$ of A024, the certificate gives
$$
 D(4a)-\frac{T}{2}\left[A+V_0\left(1+\frac{e^{1.5T}-1}3\right)-.041\right]>.0001 .
$$
For $a\ge.9$ use $D(3.6)$ and replace the bracket by $A+1.432^2e^{2.57T}$. Taylor's formula now gives $\log(NB/M)\ge.0001\tau$ for $a\ge.4$.

## 5. Small heights

Use $0<a\le.4$. With $W=N(B-1)-M(q,a)+M(q,0)$ the argument of Part VI gives $W(2)=0$ and $W'(2)>.154a^2$. The Euler product estimates of Part V now give $B\le1.12$, $B-1\le.774a^2$, $0\le B'\le.048a^2$ and $B''\ge.26a^2$. The linear logarithm in the double integral contributes at most $(-.922\cdot2/3+.048-.154)a^2<-.720a^2$. Thus
$$
 W''/a^2\ge-.719\cdot.774-2\cdot.468\cdot.048+.984\cdot.26
 -1.053\cdot2.601-.001+.720>-2.37 .
$$

Use the signed clipping estimate of Part VII. Its tail norm is below $.024\epsilon$ by the same calculation with $p\ge1.967$ and $J_0\le1.015$. The clipped residual after subtraction of the midpoint slope has Lipschitz constant at most $(e^{10\epsilon}-1+\epsilon)/2<.213$. Since $2-2\epsilon\ge1.93$, the projected comparison at $k$ now costs at most
$$
 \epsilon\sqrt{((.887+.992)/2)^2-.422^2}<.840\epsilon .
$$
The two square roots use the integral bounds in Section 1. Orthogonality and completion of the square give $\|H\|_2\le(.840+.024)\epsilon/\sqrt{1-.213^2}<.885\epsilon$ for the dual correction $H$.

For the real increment use the signed Hessian average of Part VII. Its positive bound remains $3.5\tau$ and $1.32q-.1<2.6$. After centering by $.9\tau$ the weight is at most $2.6+2.036L$. The direct integral estimate limits this cost to $1.51\tau a^2\|H\|_2$. For the imaginary increment the exponential factor remains below $1.001$. The integral in Part VI is independent of $p$. With $H_*=.885\cdot.033$ the remaining coefficient in units of $\tau a^2$ is at least
$$
 .154-1.185T-(1+T/2)1.001(.0485+22H_*^2)-1.51H_*>.000112 .
$$
Apply the dual estimate of A024 and $\mathcal C_p^s B\le1.12$, using $\tau/s=2-p$. This proves the proposed bound subject to the stated inputs. At the origin or exponent two use equality directly. Parts IX and X extend the ranges of the first eight estimates.

Run **python -B grouped-sinc.py** and **python -B averaged-check.py** in the article directory. Also run the certificates for Parts V to VII and the main article as described there. Read the integral bounds before using them as inputs to the scalar check.
