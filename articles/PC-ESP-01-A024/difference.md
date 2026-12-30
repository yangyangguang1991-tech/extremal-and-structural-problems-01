# Two central differences for imaginary evaluation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Integer calculation](difference.py) · [Output](difference.txt) · [Independent ball calculation](difference-cross.py) · [Output](difference-cross.txt)

## Claim and scope

Let the supremum range over entire functions $f$ of type at most $\pi$ and define
$$
 S(t)=\sinh(t)/t,\quad S(0)=1,\qquad
 K_p(y)=\sup_{0<\Vert f\Vert_p<\infty}
 \frac{|f(iy)|^p}{S(\pi p y)\int_{\mathbb R}|f|^p}.
$$
Under the stated assumptions we obtain $K_p(y)<K_p(0)$ at all positive heights through the radius in this table. Both endpoints of each exponent interval are included. The height is the original imaginary coordinate.

| Exponents | Radius |
|---|---:|
| 1.06 to 1.625 | 0.012 |
| 1.625 to 1.75 | 0.009 |
| 1.75 to 1.84375 | 0.006 |
| 1.84375 to 1.90625 | 0.004 |
| 1.90625 to 1.9375 | 0.003 |
| 1.9375 to 1.963 | 0.002 |

This addresses part of [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The proof uses the curvature estimate in [the strip argument](strip.md), including the cited maps of [Ortega-Cerdà, Radchenko and Seip](https://arxiv.org/pdf/2612.21879#page=11). The [announcement of additional cases](https://arxiv.org/pdf/2612.21879#page=4) does not specify every exponent. No priority is asserted. The [upper thresholds](matrix.md) leave an open interval of intermediate heights.

## 1. Real evaluation and its translates

Take $1<p<2$, $q=p/(p-1)$ and $h=p-1$. Let $\phi$ be the real even minimizer with $\phi(0)=1$ and put
$$
 M=\int|\phi|^p,\qquad B=|\phi|^{p-2}\phi,\qquad H=-\phi''(0).
$$
Use zero for $B$ at a zero. By the [real evaluation identity](axis.md), $\int B f=Mf(0)$ on this space. In particular $\int |B|^q=M$. The positive zeros $\tau_n$ satisfy $\tau_n\ge n$ and $H=2\sum \tau_n^{-2}$. For $|s|\le1$ the product for $\phi$ gives
$$
 1-\phi(s)\le Hs^2/2,\qquad H<3.29-(51/50)(2-p).
$$
The first follows by bounding the loss in a product of numbers in $[0,1]$ by the sum of their losses. The second is the curvature input.

Choose an extremizer $F=U+iV$ for $K_p(y)$ with positive value at $iy$ and $\int |F|^p=M$. Reflection and averaging allow $U,V$ real on the line, respectively even and odd. Define
$$
 e=1-U(0),\quad w=\Vert U-\phi\Vert_p/M^{1/p},\quad
 D^2=M^{-1}\int |F|^{p-2}V^2 .
$$
An integrand at a zero of $F$ is taken as zero. The segment argument in [Section 4 of the strip estimate](strip.md) gives
$$
 2e\ge D^2+h w^2,\qquad \Vert V\Vert_p\le M^{1/p}D .
$$
These two norm inequalities have no small-height hypothesis. The segment from $\phi$ to $U$ stays in the closed norm ball. Hölder applied to its second variation yields the term $h w^2$, and the tangent inequality for the power $p/2$ at $|F|^2$ yields the term $D^2$. Bernstein's inequality and evaluation at real points bound the second derivative of $U-\phi$ by $\pi^2 w$. Evenness and the product estimate imply
$$
 1-U(s)\le e+(H+\pi^2 w)s^2/2 \quad (|s|\le1).
$$

## 2. A scalar inequality and its use under the integral

Let $j$ take the two values $1,k$ with $k>1$. Choose positive weights $\lambda_1=\lambda$, $\lambda_k=1-\lambda$ and positive numbers $a_j$ with $\sum_j j^2a_j=1$. Set
$$
 m_j=\frac{2\lambda_j}{j a_j},\quad
 G_p(r)=\frac{|1+r|^p+|1-r|^p-2}{2p},\quad
 L_p(r)=\sum_j a_j G_p(m_j r).
$$
Suppose $L_p(r)\le C r^2$ for all $r\ge0$. We convert this scalar assertion into a bound for the odd derivative.

Take $t>0$ with $kt\le1$. At each real $x$ abbreviate
$$
 v_{j,+}=B(x-jt),\quad v_{j,-}=B(x+jt),\quad
 A_j=(v_{j,+}+v_{j,-})/2,\quad
 Z=\sum_j\lambda_j(v_{j,+}-v_{j,-})/(2j).
$$
For real $u$ with $|u|=|F(x)|$ choose the sign so that $u\sum a_j A_j\ge U(x)\sum a_j A_j$. Define
$$
 R=\sum_j a_j\left(\frac{|v_{j,+}|^q+|v_{j,-}|^q}{2q}
                +\frac{|u|^p}{p}-uA_j\right).
$$
Young's inequality on the pairs $(u\pm m_js,v_{j,\pm})$, then averaging and summing, gives for any real $s$ and $u\ne0$
$$
 R\ge 2sZ-|u|^p L_p(s/u)
   \ge 2sZ-C|u|^{p-2}s^2 .
$$
Here $L_p$ is even and $a_jm_j/2=\lambda_j/j$. Maximizing the quadratic in $s$ gives $|F|^{2-p}Z^2\le CR$. At $u=0$ the same bound holds because $R\ge0$.

Translation of the real evaluation identity gives
$$
 \int A_j U=M U(jt),\qquad \int ZV=M\sum_j \lambda_j V(jt)/j .
$$
By the sign choice, the integral of $R$ is at most $M\sum a_j(1-U(jt))$. Apply Cauchy-Schwarz with the two opposite powers of $|F|$ and put $a=\sum_j a_j$. Then
$$
 \left|\sum_j\lambda_j V(jt)/(jt)\right|
 \le D\sqrt{C\left(a e/t^2+(H+\pi^2 w)/2\right)} .
$$
The averaging step controls the weight at the actual extremizer. No estimate of a negative power of the real minimizer near its zeros is needed.

## 3. Absorbing the deficit

For $0<y\le Y\le0.012$ set
$$
 T=5.18\,t^2\sum_j j^2\lambda_j+6Y^2,\qquad
 X=C\left(a e/t^2+(H+\pi^2 w)/2\right).
$$
The real third derivative of $V$ has absolute value at most $\pi^3D$. Taylor's theorem at the origin bounds the cost of replacing the weighted differences by $V'(0)$ by $5.18\,t^2D\sum j^2\lambda_j$. On the imaginary axis the residual odd terms cost at most $6Dy^3$. The even series for $\phi$ beyond degree two costs at most $5y^4$, and the terms of $U-\phi$ beyond the constant at most $5wy^2$. These follow from Bernstein's inequality for every derivative and the series for $\sinh$ and $\cosh$ at $\pi Y$. Thus
$$
 F(iy)\le1-e+Hy^2/2+5y^4+5wy^2+yD(\sqrt X+T).
$$
Choose $b>0$ and $0<d<1$, and put $J=C(1+b)$. Require
$$
 d(1-d)\ge Y^2 J a/(2t^2).
$$
Use $yD(\sqrt X+T)\le dD^2/2+y^2((1+b)X+(1+1/b)T^2)/(2d)$. The coefficient of $e$ in this upper bound for $F$ is at most $-d$ after the term $-e$ is included. Replace $-de$ by $-d(D^2+h w^2)/2$. The terms in $D^2$ now cancel. The remaining terms involving $w$ satisfy
$$
 y^2(5+\pi^2J/(4d))w-dh w^2/2
 \le \frac{y^4}{2dh}(5+2.47J/d)^2 .
$$
Use $\log F(iy)\le F(iy)-1$ and $\log S(v)\ge v^2/6-v^4/72$ for real $v$. Since $10+\pi^4p^3/36<33$,
$$
 \frac{2}{py^2}\log\frac{K_p(y)}{K_p(0)}
 \le H+\frac{JH/2+(1+1/b)T^2}{d}
       +Y^2\left(33+\frac{(5+2.47J/d)^2}{dh}\right)-\frac{p\pi^2}{3}.
$$

## 4. Closed intervals and constants

The three choices of $k,\lambda,a_1,a_k$ are
$$
 (3,1/2,5/8,1/24),\qquad
 (3,3/4,13/16,1/48),\qquad
 (2,4/5,4/5,1/20)
$$
in order, numbered 0, 1 and 2. Each line specifies the endpoints of $1024h$, the choice, $1000Y$, $10000t$, $10000b$, $10000d$ and the maximal step in $1024h$ in the integer check.

| Left | Right | Choice | Radius | Step in the difference | Split coefficient | Absorption | Cell width |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 61 | 320 | 0 | 12 | 330 | 300 | 9400 | 8 |
| 320 | 640 | 1 | 12 | 480 | 240 | 9500 | 12 |
| 640 | 768 | 1 | 9 | 420 | 170 | 9600 | 10 |
| 768 | 864 | 2 | 6 | 420 | 90 | 9800 | 8 |
| 864 | 928 | 2 | 4 | 360 | 60 | 9850 | 4 |
| 928 | 960 | 2 | 3 | 310 | 45 | 9900 | 3 |
| 960 | 987 | 2 | 2 | 255 | 30 | 9945 | 1 |

On each cell $p_0\le p\le P$ use $P$ to bound $H$ above by $3.29-1.02(2-P)$ and $p_0$ in $h$ and in the negative term, using $\pi^2/3>3.28986$. Use $P$ also in $G_p$. Indeed $v^p\le1+(p/P)(v^P-1)$ for $v\ge0$. The elementary numerical bounds on $\pi$ here and in Section 3 follow from $3.1415926<\pi<3.1415927$, for instance by the alternating arctangent series in Machin's identity.

## 5. Verifying the scalar bound for every real argument

For $0\le z\le1$ the even binomial expansion of $G_P(z)$ has nonnegative coefficients and starts at degree two. Hence $G_P(z)\le G_P(1)z^2$ by continuity. This controls $0\le r\le1/8$ since every $m_j\le8$. For the upper tail Jensen and subadditivity give
$$
 G_P(z)\le ((1+z^2)^{P/2}-1)/P\le z^P/P\qquad (z\ge0).
$$
Thus the bound for $L_P(r)/r^2$ from these powers decreases for increasing $r$.

Run **python -B difference.py** with standard Python 3.10 or later. For $1/8\le r\le4$ split each of the five successive dyadic intervals into 64 equal pieces. The function $L_P$ is convex. On $[u,v]$ a bound of $C_0$ at both endpoints for $L_P(r)/r^2$ gives the bound
$$
 C_0\frac{(u+v)^2}{4uv}\le C_0\left(1+\frac1{4\cdot64\cdot65}\right)
$$
throughout. Indeed the chord of $r^2$ there is $(u+v)r-uv$. Use the larger of this inflated bound and both tail bounds. For all powers $P=n/1024$ round the nonnegative base up in units of $2^{-58}$, take ten successive upward-rounded integer square roots in the same units and multiply the factors selected by the binary expansion of $n$, rounding up at every multiplication. The remaining operations use exact fractions. The first two numbers after the cell count in each output row are lower bounds in billionths for the absorption margin and the negative of the logarithmic upper bound. Both are positive on all 139 cells.

Run **python -B difference-cross.py** with Python 3.11 and python-flint 0.9.0. This uses 160-bit real balls, 174 exponent cells, the upper tail from 5 and adaptive subdivision of $[1/8,5]$. First choose a positive dyadic $C$ that leaves margins greater than $1/5000$ and $1/1000$ in the two tests. On a subinterval $[u,v]$ verify $Cu^2>L_P(u)$, $Cv^2>L_P(v)$ and $2Cuv>L_P(u)+L_P(v)$. These tests give positive values for the three Bernstein coefficients for $Cr^2$ minus the chord of $L_P$. They suffice by convexity. A total of 2,847 subintervals pass. Neither program assumes that endpoint sampling alone controls the interior. Both verify finite inequalities under the analytic inputs above.
