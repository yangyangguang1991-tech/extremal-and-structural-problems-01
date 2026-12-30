# Height thresholds for point evaluation in Paley-Wiener spaces

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-A024](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A024) · Question 007

## 1. The comparison

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ in $L^p(\mathbb R)$. Put $S(v)=\sinh(v)/v$ with $S(0)=1$. Write

$$
 K_p(y)=\sup_{0\ne f\in PW_\pi^p}
 \frac{|f(iy)|^p}{S(\pi p y)\int_{\mathbb R}|f(x)|^p\,dx},
 \qquad M_p=1/K_p(0).
$$

**Theorem.** For each closed exponent interval in the table, $K_p(y)<K_p(0)$ at every real height $y$ at least as large as the listed threshold. At a shared endpoint use the smaller threshold. Heights are in the original coordinate, with no factor of $\pi$ absorbed.

$$
\begin{array}{c|c@{\qquad\qquad}c|c}
p & y_{\min} &p& y_{\min}\\ \hline
{}[1.060,1.100]&0.273 &[1.500,1.600]&0.242\\
{}[1.100,1.150]&0.270 &[1.600,1.700]&0.235\\
{}[1.150,1.200]&0.266 &[1.700,1.850]&0.221\\
{}[1.200,1.325]&0.251 &[1.850,1.900]&0.217\\
{}[1.325,1.400]&0.255 &[1.900,1.950]&0.208\\
{}[1.400,1.450]&0.248 &[1.950,1.960]&0.185\\
{}[1.450,1.500]&0.245 &[1.960,1.963]&0.174
\end{array}
$$

This is a restricted result on [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The only input about the variation of the real extremal value is the strict increase of $pM_p$ in [Ortega-Cerdà, Radchenko and Seip, Theorem 1.2](https://arxiv.org/pdf/2612.21879#page=2). Their [discussion following (1.9)](https://arxiv.org/pdf/2612.21879#page=4) reports the upper branch and some further exponents without listing all of them. We claim no priority for those cases.

The argument develops the square root and phase moments in [the companion matrix calculation](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A024/matrix.md). Bounds for the Gamma function on a parameter interval and a separate integral estimate allow smaller thresholds. Neither the behavior at all smaller heights nor monotonicity in height follows from the theorem.

## 2. Normalization and the orthogonal phase

Fix $y>0$ and an exponent in the table. An extremizer $f$ for $K_p(y)$ exists. In fact normalize a maximizing sequence to have norm one. The finite real evaluation bound applied to translates and the Bernstein growth bound give a normal family. Fatou bounds the norm of a limit by one, and the sinc function gives positive evaluation. If the limiting norm were smaller than one, normalization would improve the optimum. No zero $a$ lies in the open upper half-plane, since replacing $f(z)$ by $f(z)(z-\bar a)/(z-a)$ preserves type and boundary modulus while improving evaluation.

Put $t=2\pi y$, $d=2/p-1$, $u=x/y$ and use expectation under $du/(\pi(1+u^2))$. Set

$$
 X=e^{i\pi(x-iy)}\frac{f(x)}{f(iy)}
 \left(\frac{1-iu}{2}\right)^{1+d},\qquad
 \chi=\frac{1+iu}{1-iu},\qquad W=e^{-itu}\chi^d .
$$

The argument of $\chi$ is $2\arctan u$. Under the disk map $(u-i)/(u+i)=-\chi$, the factor in $X$ is the normalized $1/p$ power of the conformal derivative. The upper modulation $e^{i\pi z}f(z)$ is bounded in the upper half-plane by Bernstein growth and belongs to $H^p$ by the Poisson majorant of its integrable boundary power. Thus $X$ in disk coordinates belongs to $H^p$ and has center value one. Its analytic square root $T$ with $T(0)=1$ in disk coordinates belongs to $H^{2p}$. In particular

$$
 ET=EX=1,\qquad E(\chi T)=E\chi=E\chi^2=0,\qquad E(XW)=0 .
$$

For the last equality the integrand against $du$ is a constant times the bounded lower modulation $e^{-i\pi yu}f(yu)$ times $(1+iu)^{d-1}$. Insert $(1+iu/L)^{-2}$, close the contour below, and let $L$ increase to infinity by dominated convergence, using $E|X|<\infty$. The separate logarithms defining the powers are real at $u=0$.

Direct cancellation gives

$$
 N=\|X\|_p\ge1,\qquad
 K_p(y)=\frac{p}{2(1-e^{-pt})N^p}.
$$

It is enough to show $(1-e^{-pt})N^p>pM_p/2$. All norms from this point through Section 5 are probability norms.

## 3. Three neighboring moments

With $\theta=2\arctan u$ define $I_b(t)=E(e^{-itu}e^{ib\theta})$. Reflection gives a real value. For $-1<b<1$,

$$
 I_b(t)=\frac{e^{-t}(2t)^b}{\Gamma(1+b)}
 \mathbb E(1+Z/t)^b,\qquad Z\sim\operatorname{Gamma}(1-b,\text{ rate }2).
$$

Indeed, against Lebesgue measure the weight apart from the oscillation is $(1-iu)^{-1-b}(1+iu)^{-1+b}/\pi$. The product without $1/\pi$ is the characteristic function of the difference of independent Gamma variables of shapes $1+b,1-b$ and rate one. Its absolute value is integrable. Fourier inversion gives twice the density at $t>0$. Convolving the densities at $t+v$ and $v$ for $v>0$ proves the formula.

Write $a=I_d(t)$, $h=I_{d-1}(t)$ and $k=I_{d+1}(t)$. For $v\ge0$,

$$
 (1+v)^d\ge1+\frac{dv}{1+(1-d)v/2}.
$$

The derivatives have the required order because the tangent at zero dominates $(1+v)^{(1-d)/2}$. Weight the Gamma density for $b=d$ by $Z/\mathbb EZ$. The mean of the new variable is $(2-d)/2$, and the original mean is $(1-d)/2$. Jensen's inequality for a reciprocal gives the first bound below. For the second take $b=d-1$ and use convexity of the negative power.

$$
\begin{aligned}
 a&\ge\frac{e^{-t}(2t)^d}{\Gamma(1+d)}
 \left(1+\frac{d(1-d)}{2t+(1-d)(2-d)/2}\right),\\
 h&\ge\frac{d e^{-t}}{\Gamma(1+d)}(2t+2-d)^{d-1}.
\end{aligned}
$$

The measure in $\theta$ is uniform on $(-\pi,\pi)$. Integrate the derivative of $(1+\cos\theta)e^{ib\theta-it\tan(\theta/2)}$. The boundary term vanishes and the derivative is bounded. This gives $(b+1)I_{b+1}+(b-1)I_{b-1}=2(t-b)I_b$. Hence

$$
 k=\frac{2(t-d)a+(1-d)h}{1+d},\qquad
 I_{d-2}(t)=\frac{da-2(t+1-d)h}{2-d}.
$$

## 4. A weighted estimate below the splitting exponent

Take $1<P\le p\le3/2$, put $q=P/(P-1)$ and $Q=q/2$. For positive constants $s,c,r$ with $D=1-s^2-c^2>0$ set

$$
 e=2sc,\quad Y=\Re W,\quad L=(1-eY)^{1/2},
 \qquad v=sW-c,\quad z=1+r\chi .
$$

For the two coordinates of $T$ the real quadratic form $L|T|^2+\Re(vT^2)$ has matrix

$$
 A=\begin{pmatrix}L+\Re v&-\Im v\\-\Im v&L-\Re v\end{pmatrix}.
$$

Its trace is positive and its determinant equals $D$. For $b=(\Re z,-\Im z)^{\mathsf T}$, direct multiplication gives $D b^{\mathsf T} A^{-1} b=L|z|^2-\Re(v\bar z^2)$. Apply Cauchy-Schwarz to the real vector of $T$ multiplied by $A^{1/2}$ and to $A^{-1/2}b$. Since $E(zT)=1$, $ET^2=1$, $E(WT^2)=0$ and $E\bar z^2=1$, we get

$$
 D\le\big(E[L|T|^2]-c\big)\big(E[L|z|^2]+c-sH\big),
 \qquad H=E(W\bar z^2).
$$

Both factors are positive. With $B=1+r^2$, one more application of Cauchy-Schwarz and the recurrence in Section 3 give

$$
\begin{aligned}
 E[L|z|^2]&\le J=\sqrt{B\big(B(1-ea)-er(h+k)\big)},\\
 H&=\left(1+\frac{r^2d}{2-d}\right)a
 +2r\left(1-\frac{r(t+1-d)}{2-d}\right)h .
\end{aligned}
$$

Hölder gives $E[L|T|^2]\le\|L\|_q N$. The chord of $(1-eY)^Q$ on $[-1,1]$ bounds $EL^q$ from above by $V=((1+a)(1-e)^Q+(1-a)(1+e)^Q)/2$. Therefore

$$
 N^p\ge N^P\ge \left(c+\frac{D}{J+c-sH}\right)^P V^{1-P}.
$$

## 5. A quadratic estimate above the splitting exponent

For $3/2\le P\le p<2$ take $q=P/(P-1)$, $Q=q/2$ and $j=2d$. Here $0<j<1$ and $1<Q\le3/2$. By Section 3 and the tangent bound at one for a power of exponent $j$,

$$
 E Y^2=\frac{1+I_j(2t)}2,\qquad
 I_j(2t)\le\frac{e^{-2t}(4t)^j}{\Gamma(1+j)}
 \left(1+\frac{j(1-j)}{4t}\right).
$$

For $0<s<1$ set $F=1+s^2$ and $w=2s/F$. The coefficients of $Y^i$ for $i\ge2$ in $(1-wY)^Q$ are nonnegative. Since $Y^i\le Y^2$ on $[-1,1]$ and $w<1$,

$$
 |1-sW|^q\le F^Q-\lambda Y+\eta Y^2,\qquad
 \lambda=2sQ F^{Q-1},\qquad
 \eta=(1-s)^{2Q}-F^Q+\lambda.
$$

By $E[X(1-sW)]=1$ and Hölder, any upper bound $U$ for $I_j(2t)$ gives

$$
 N^p\ge N^P\ge\big(F^Q-\lambda a+\eta(1+U)/2\big)^{1-P}.
$$

### Gamma bounds on closed intervals

Put $g(x)=-\log\Gamma(1+x)$ for $0\le x\le1$. Twice differentiating the Euler product gives $-g''(x)=\sum_{n\ge1}(n+x)^{-2}<2$, with uniform convergence by comparison. Concavity bounds $g$ below by its smaller endpoint value on any subinterval. Subtracting the chord and comparing with the parabola $(x-l)(h-x)$ on $[l,h]$ bounds $g$ from above by its larger endpoint value plus $(h-l)^2/4$.

Thus if $d\in[d_0,d_1]$ and $\delta=d_1-d_0$, the lower and upper estimates needed in the two tests are

$$
 \frac1{\Gamma(1+d)}\ge G=\frac1{\max_{i=0,1}\Gamma(1+d_i)},
 \qquad
 \frac1{\Gamma(1+2d)}\le
 \frac{\exp(\delta^2)}{\min_{i=0,1}\Gamma(1+2d_i)}.
$$

Only the second test uses the upper estimate, where $2d_1<1$.

## 6. Real-axis costs

For an exponent row ending at $\beta$, monotonicity gives $pM_p/2\le\beta M_\beta/2$. The exact decimal lists in [phase-costs.py](phase-costs.py) prescribe a family index $a\in\{0,1\}$ and displaced zeros $y_i$ for $1\le i\le n$. Write $v_i=i+a/2$ and take the real trial

$$
 f(x)=f_a(x)\prod_{i=1}^n\frac{1-x^2/y_i^2}{1-x^2/v_i^2},
 \qquad f_0(x)=\frac{\sin\pi x}{\pi x},\quad
 f_1(x)=\frac{\cos\pi x}{1-4x^2}.
$$

The removable poles cancel against simple zeros. The resulting even entire function has type at most $\pi$, value one at zero and integrable $\beta$th power. Thus $\beta I$ with $I=\int_0^\infty|f|^\beta$ is an upper bound. The lists use the trial families from [the square-root calculation](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A024/loss.md). The integral at $1.963$ uses the zeros for $1.960$ and the actual power $1.963$.

Use $m=160$, $A=128$ and the symmetric trapezoids with nodes $\pm(j+1/2)/m$ for $0\le j\le Am$. Write $B$ for half the trapezoidal integral. The first positive node has full weight because the grid crosses zero. The last has half weight. The derivative of $|f|^\beta$ is locally absolutely continuous even at zeros because $\beta>1$. Its second derivative is at least $-\beta |f|^{\beta-1}|f''|$ almost everywhere. Integrate against the trapezoid error kernel $-(x-l)(h-x)/2$ on each cell $[l,h]$. By Hölder and Bernstein's inequality $\|f''\|_\beta\le\pi^2\|f\|_\beta$, the excess over $B$ for the positive half is at most $\beta\pi^2 I/(8m^2)$.

For $x\ge A$ the absolute value of the rational envelope is at most $C(A/x)^{1+a}$. In the sine case take $C=\prod_i(v_i/y_i)^2/(\pi A)$ because $y_i>v_i$. In the cosine case take the exact envelope at $A$, since $x^2/(4x^2-1)$ and all factors $(x^2-y_i^2)/(x^2-v_i^2)$ decrease there. The mean of the absolute trigonometric power on each unit interval is $\mu=\Gamma((1+\beta)/2)/(\sqrt{\pi}\,\Gamma(1+\beta/2))$ by the beta integral. Summing the left envelopes starting at $A$ and integrating their decreasing tail gives

$$
 \beta I\le
 \frac{\beta[B+C^\beta\mu(1+A/((1+a)\beta-1))]}
 {1-\beta\pi^2/(8m^2)}.
$$

## 7. Bounds on the rectangles

Divide the table into the 30 rows of [phase-boxes.py](phase-boxes.py). In each closed rectangle let $P$ be its lower exponent and let $[d_0,d_1]$, $[t_0,t_1]$ be the ranges of $d,t$. The computation covers all heights from the indicated endpoint through $1.1$. In particular $t_0>1$. Put $m_*=\min_i d_i(1-d_i)$ for $i=0,1$. By concavity and Section 3 the following are lower bounds.

$$
\begin{aligned}
 a_*&=e^{-t_1}G(2t_0)^{d_0}
 \left(1+\frac{m_*}{2t_1+(1-d_0)(2-d_0)/2}\right),\\
 h_*&=e^{-t_1}Gd_0(2t_1+2-d_0)^{d_0-1},\\
 k_*&=\frac{2(t_0-d_1)a_*+(1-d_1)h_*}{1+d_1}.
\end{aligned}
$$

For rectangles ending at or below $3/2$ take $s=3a_*/5$, $r=1/20$ and $c=P-1$. Use the three lower bounds to increase $J$ and use $a_*$ to increase $V$. To decrease $H$ replace $d/(2-d)$ by $d_0/(2-d_0)$ and $(t+1-d)/(2-d)$ by $(t_1+1-d_0)/(2-d_1)$ before using $a_*,h_*$. The coefficient of $h_*$ is checked positive.

On rectangles starting at or above $3/2$ take $s=a_*(1/Q-(2-P)a_*/10)$. Use $a_*$ for the linear term and take

$$
 U=\frac{e^{-2t_0+\delta^2}(4t_1)^{2d_1}}{\min_i\Gamma(1+2d_i)}
 \left(1+\frac{2d_1(1-2d_0)}{4t_0}\right).
$$

Multiply the lower bound for $N^p$ by $1-e^{-Pt_0}$. For $y\ge1.1$ use $N\ge1$ and the smallest $p$ of the row. Every comparison uses the same upper cost from Section 6. All tests use 136-bit ball arithmetic. If a finite rectangle fails the strict margin test, the program retains both closed halves and checks both. Integer areas give an additional check on coverage.

Run [verify.py](verify.py) with Python 3.12 and python-flint 0.9.0. The [real costs](phase-costs.txt) lie below the targets by at least $62258\cdot10^{-9}$. All 7195 terminal rectangles in the [height computation](phase-boxes.txt) exceed their targets by at least $20396\cdot10^{-12}$. This proves the stated strict inequalities.
