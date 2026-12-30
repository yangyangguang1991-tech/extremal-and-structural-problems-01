# A square root in the disk and a lower bound for the cost of evaluation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Integral program](loss-trials.py) · [Integrals](loss-trials.txt) · [Grid program](loss.py) · [Comparisons](loss.txt)

## Statement

Let $1<p<2$. For entire functions of exponential type at most $\pi$ define
$$
 S(v)=\sinh(v)/v,\qquad S(0)=1,\qquad
 K_p(y)=\sup_{0<\|f\|_p<\infty}
 \frac{|f(iy)|^p}{S(\pi py)\int_{\mathbb R}|f|^p},
 \quad \mathcal C_p=K_p(0),\qquad M_p=1/\mathcal C_p .
$$
We propose the following restricted result on [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57).
$$
 1.06\le p\le1.963,\quad y\ge0.300
 \quad\Longrightarrow\quad K_p(y)<\mathcal C_p .
$$
It uses [Ortega-Cerdà, Radchenko and Seip, Theorem 1.2](https://arxiv.org/pdf/2612.21879#page=2) for monotonicity of $pM_p$. Their [announcement](https://arxiv.org/pdf/2612.21879#page=4) concerns other results on the conjecture and does not specify all the exponents. No priority is claimed. The proof below treats $0.300\le y\le0.400$. The [frequency estimate](band.md) treats larger heights. The height is the original imaginary coordinate.

## 1. Two estimates for one frequency functional

Fix $y>0$, put $t=2\pi y$, $d=2/p-1$ and let $f$ maximize the ratio. Existence follows from the real evaluation bound, Bernstein growth, normal families and Fatou with the norm fixed. The value at $iy$ is nonzero by the sinc trial. There is no zero $a$ in the upper half-plane. Otherwise $f(z)(z-\bar a)/(z-a)$ is entire of the same type and equal boundary modulus but has larger modulus at $iy$.

Use the following normalization from [the frequency argument, Sections 1 and 2](band.md).
$$
 g(z)=e^{i\pi(z-iy)}f(z)/f(iy),\quad
 g_0(z)=\left(\frac2{1-iz/y}\right)^{1+d},\quad
 h(z)=\left(\frac2{1-iz/y}\right)^{1-d}.
$$
On the real axis let $d\mu=|g_0|^p dx/(4\pi y)$, $X=g/g_0$ and
$$
 W(x)=e^{-2\pi ix}\frac{g_0(x)\overline{h(x)}}{|g_0(x)|^p}.
$$
Write $E$ for expectation under $\mu$. Then $|W|=1$, $EX=1$ and $E(XW)=0$. Indeed $\mu$ corresponds to normalized circle measure under the map $z=iy(1+\zeta)/(1-\zeta)$, and $X$ pulls back to an $H^p$ function equal to one at the center. The zero pairing follows from the lower half-plane $H^1$ product in the frequency argument.

Write $s=E|X|$, $N=(E|X|^p)^{1/p}$ and $a=|EW|$. We claim
$$
 N\ \ge\ \max\left\{\frac2{1+\sqrt{1-a^2}},\sqrt{1+(p-1)a^2}\right\}.
$$
The second term follows from $\|X-1\|_p\ge a$ and the scalar convexity inequality of [Ricard and Xu, Theorem 1](https://arxiv.org/pdf/1405.0431#page=2), also proved in the frequency argument.

For the first term, the zero-free disk function has an analytic square root $T$ equal to one at the center. It belongs to $H^{2p}$ since $|T|^{2p}=|X|^p$ on each interior circle. Hence $ET=1$ and $E|T|^2=s$. For every $c>0$,
$$
 c a=|E[(T^2-c)W]|
 \le\|T-\sqrt c\|_2\|T+\sqrt c\|_2
 =\sqrt{(s+c)^2-4c}.
$$
If $s\ge2$ there is nothing to prove. Otherwise take $c=s^2/(2-s)$ to get $a^2\le4(s-1)/s^2$. Since $s\ge1$, this gives the first term by $N\ge s$.

## 2. Improved lower estimate for the pairing

The gamma integral in [Section 1 of the frequency argument](band.md) gives
$$
 a=\frac{e^{-t}(2t)^d}{\Gamma(1+d)}\,\mathbb E(1+R/t)^d,
$$
where $R$ has density $2^{1-d}r^{-d}e^{-2r}/\Gamma(1-d)$ on the positive ray. Set $m=d(1-d)$ and $u=0.42m$. We will use
$$
 a\ge e^{-t}(2t)^d
 (1+u+u^2/2)\left(1+\frac m{2t+2-d}\right).
$$
For $v\ge0$ integration of the derivative gives $(1+v)^d\ge1+dv/(1+v)$. Under the law weighted by $R/\mathbb ER$ the mean is $(2-d)/2$, while $\mathbb ER=(1-d)/2$. Jensen applied to $r\mapsto1/(t+r)$ under the weighted law gives $\mathbb E[R/(t+R)]\ge(1-d)/(2t+2-d)$.

Euler's limit for Gamma gives
$$
 -\log\Gamma(1+d)=\sum_{j\ge1}
 [\log(1+d/j)-d\log(1+1/j)] .
$$
For $f_j(x)=\log(1+x/j)$ the bracket divided by $d(1-d)$ is the slope on $[0,d]$ minus the slope on $[d,1]$. It is a decreasing function of $d$ since $-f_j''$ decreases. Indeed, direct integration of $-f_j''$ gives
$$
 \int_0^d\frac{x}{d(j+x)^2}\,dx+
 \int_d^1\frac{1-x}{(1-d)(j+x)^2}\,dx .
$$
These triangles have constant area $1/2$. As $d$ increases, their normalized distributions move to the right. Their distribution functions at $x$ are $x^2/d$ for $x\le d$ and $1-(1-x)^2/(1-d)$ for $x\ge d$, each decreasing in $d$. Thus the quotient is bounded below by its limit $\log(1+1/j)-1/(j+1)$ at one. The first 256 terms already give
$$
 \log 257-\sum_{j=1}^{256}\frac1{j+1}>0.42.
$$
Exponentiation proves the claimed estimate.

## 3. Directed integration on the real line

Undoing the twist yields $K_p(y)=p/[2(1-e^{-pt})N^p]$. For each exponent row $[l,h_1]$ use one even real trial $F$ with $F(0)=1$ at its right endpoint. By the cited monotonicity theorem it suffices to prove
$$
 \frac{pM_p}{2}\le\frac{h_1 M_{h_1}}2
 \le h_1\int_0^\infty |F|^{h_1}
 <(1-e^{-pt})N^p .
$$
The two outermost rows use the corresponding costs for $1.10$ and $1.963$ from [the frequency table](band.txt). For the other rows the [trial list](loss-trials.py) specifies the displaced zeros of the cosine and sinc families $C,T$ from [the integral note](height.md). Each list is in increasing order, entirely inside the integration endpoint $96$. The functions are entire of type $\pi$ after pole removal.

Here is a quadrature estimate independent of the number of displaced zeros. Put $r=h_1$, $I=\int_0^\infty |F|^r$, and use a mesh of width $h=1/128$ on $[0,96]$. The first derivative of $|F|^r$ is locally absolutely continuous, including at zeros since $r>1$. Almost everywhere
$$
 (|F|^r)''\ge-r |F|^{r-1}|F''|.
$$
On each cell $[a,b]$ the integral minus the trapezoid equals the integral of the second derivative against $-(x-a)(b-x)/2$. Its error from above is therefore bounded by $rh^2/8$ times the integral of $|F|^{r-1}|F''|$. Extend the latter integral to the full positive ray. By Hölder and Bernstein's $L^r$ derivative bound, using evenness for the two half-line norms, it is at most $\pi^2 I$. Thus
$$
 I\le\frac{\text{upper trapezoids}+\text{upper tail}}{1-r\pi^2 h^2/8}.
$$
The endpoint enclosures at canceled poles, the trigonometric Taylor bounds, rational power comparisons and tail envelopes are as in [the integral note](height.md). Away from canceled poles, upper magnitudes are rounded up to multiples of $10^{-13}$ before taking positive powers. The same rounding is used on the initial tail envelope. The program uses only integer comparisons to certify each rounding direction.

## 4. Closed rectangles

Divide the exponent range into $[i/1000,(i+1)/1000]$ for $1060\le i<1963$ and the frequency coordinate into $[k/400,(k+1)/400]$ for $753\le k<1006$. The latter contains $2\pi[0.300,0.400]$. Let $P=i/1000$, let $d_0$ be the lower endpoint of $d$ and let $m_0$ be the smaller endpoint value of $d(1-d)$. Concavity permits this lower estimate.

In the bound on $a$, use the upper frequency endpoint for the negative exponential and the denominator $2t+2-d$, the lower for the positive power. There $2t>1$. Use $d_0,m_0$ throughout. Write $A$ for the resulting lower bound on $a^2$, and set
$$
 H=\frac{1-\sqrt{1-A}}{1+\sqrt{1-A}},\qquad R_0=(P-1)A .
$$
Then $N^p$ is bounded below by the larger of
$$
 1+PH+\frac{P(P-1)H^2}{2(1+H)},\qquad
 1+\frac P2R_0-\frac{P(2-P)}8R_0^2 .
$$
For the first expression bound the second derivative of $(1+x)^P$ below by $P(P-1)/(1+H)$ on $[0,H]$. For the second use the nonnegative third derivative of $(1+x)^{P/2}$. Powers and bases are reduced to their lower bounds before applying these estimates. The factor $1-e^{-pt}$ uses both lower endpoints.

The [integer calculation](loss.py) uses units of $10^{-15}$. It truncates $\log x=2\sum_{j\ge0}v^{2j+1}/(2j+1)$ at power 81 for $v=(x-1)/(x+1)>0$. For $\log257$ it uses $8\log2+\log(257/256)$. Exponential arguments lie between zero and six. The degree-40 Taylor sum is evaluated by nested multiplication with downward or upward rounding. Twice the first omitted term is less than two grid units. A square root is bounded above by the integer square root plus one unit.

Run these commands in the article directory with Python 3.10 or later and assertions enabled.
~~~sh
python -B height.py
python -B band.py
python -B loss-trials.py
python -B loss.py
~~~
Compare the four outputs with the corresponding text files, including the two inherited costs. For each row the last program gives the two exponent endpoints in thousandths, the upper cost in billionths, the smallest lower bound in billionths, the minimizing indices $i,k$ and the gap in billionths. The [output](loss.txt) records 228,459 rectangle tests. All row gaps must be positive. This finite comparison is conditional on the analytic reductions and does not reach all smaller positive heights.

## 5. A second integration and a second scalar test

[Staggered integration](loss-integrals.py) · [Output](loss-integrals.txt) · [Adaptive subdivision](loss-cross.py) · [Output](loss-cross.txt)

A separate check uses step $h=1/192$ and nodes $(j+1/2)h$ of either sign out to $L=144+h/2$. These nodes avoid the removable poles of both rational trials. On $[-L,L]$ let $U$ be the piecewise linear interpolant of $F$ at the nodes, and outside put $U=F$. On each interval $[a,b]$ between nodes the difference $F-U$ equals the integral of $-F''$ against the nonnegative kernel
$$
 \frac{(\min(x,z)-a)(b-\max(x,z))}{b-a}.
$$
Its integrals in either variable are at most $h^2/8$, by symmetry and the row integral $(x-a)(b-x)/2$. Hölder inside the integral, followed by integration in the other variable, gives
$$
 \|F-U\|_r\le(h^2/8)\|F''\|_r\le(\pi^2 h^2/8)\|F\|_r .
$$
Convexity bounds the power integral of the interpolant by the trapezoidal sum. On the positive half the central half-interval and its neighbor give one full node weight at $h/2$. The last weight at $L$ is half. Bounding the tail starting at 144 overcounts a nonnegative piece. Thus a second upper bound on $I$ is
$$
 \frac{\text{staggered trapezoids}+\text{upper tail from 144}}{(1-\pi^2 h^2/8)^2}.
$$
Indeed the triangle inequality gives exponent $r$ in the denominator and replacing it by two increases the quotient. For the sine family use the period average bound $2^{-r/2}$ by Jensen. The program computes the rational products directly at the shifted nodes, using a degree-25 sine majorant and rounding magnitudes up on a grid of step $10^{-14}$.

At $1.963$ this check uses the trial for $1.96$. Bound its integral at power two by summing the squares of its integer samples. This is exact by the orthonormal sinc basis and only finitely many samples are nonzero. Hölder interpolation of the full integrals with powers $37/40,3/40$ gives the required bound after dividing by two. The last column of **loss-integrals.txt** is the difference in billionths between the main grid target and the new upper cost.

Run **python -B loss-integrals.py** and **python -B loss-cross.py**. The latter checks the original trial costs by independent, adaptive subdivisions, using the error tolerances and subdivisions defined in the second program. The two tests change opposite sides of the comparison.
