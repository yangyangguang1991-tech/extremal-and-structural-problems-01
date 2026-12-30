# A translated sinc trial and the logarithmic loss

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Article](paper.md) · [Covariance](covariance.md) · [Imaginary part](increments.md) · [Signed projection](signed.md) · [Averaged loss](averaged.md)

## Proposed estimate

Use the definitions of A024 for entire functions of exponential type at most $\pi$. In particular, $K_p(y)$ is the supremum of $|f(iy)|^p$ divided by the real $p$-power integral and $S(\pi p y)$, where $S(v)=\sinh(v)/v$ by continuity. Write $\mathcal C_p=K_p(0)$. We propose
$$
 K_p(y)\le\mathcal C_p\exp\{-10^{-4}(2-p)\min((\pi y)^2,1)\}
 \quad(1.963\le p\le2,\ y\ge0).
$$
This addresses part of [Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The [announcement after (1.9)](https://arxiv.org/pdf/2612.21879#page=4) does not specify every additional exponent. We make no priority claim.

Set $a=\pi y$, $\epsilon=2-p$, $q=p/(p-1)=2+\tau$, $s=1+\tau$ and $T=37/963$. Then $\epsilon=\tau/s$ and $0\le\tau\le T$. Use the real sinc $k(x)=\sin(\pi x)/(\pi x)$, $I(p)=\int|k|^p$, $G_a(x)=k(x+iy)$, $M(q,a)=\int|G_a|^q$, $N=I(p)^{-s}$ and $B=S(pa)^s$. Except for derivatives of $I$ itself, differentiation is in $q$. We use the reproducing identities, derivative deficit and integral estimates of the article and its four linked notes, with the changed exponent bounds checked here. The cases $a=0$ and $p=2$ follow directly. Take $a,\epsilon>0$ below.

## 1. Gain in the real constant

Define $\psi(x)=k(x-1)+k(x+1)$. It vanishes at zero and has squared norm two by orthogonality. We claim
$$
 -\int |k|^{-\epsilon}k\psi>.4449\epsilon,\qquad
 \int |k|^{-\epsilon}\psi^2<2.492 .
$$
For the first claim, $k\psi=-2\sin^2(\pi x)/(\pi^2(x^2-1))$ has zero periodization. Indeed the partial fractions with poles at $1,-1$ telescope after summing over integer shifts. Subtract the periodic factor $(\pi/|\sin(\pi x)|)^\epsilon$ from the weight under the integral. This is justified by absolute convergence, since the sine square cancels any singularity and the tails are summable. The remaining factor is
$$
 (\pi/|\sin(\pi x)|)^\epsilon (|x|^\epsilon-1).
$$
For $|x|\ge1$ this is at least $\epsilon\log|x|$. For $0<|x|<1$ its absolute value is at least $-\epsilon\log|x|$ by writing it as $|k|^{-\epsilon}(1-|x|^{-\epsilon})$ and using $|k|\le1$. The sign of $-k\psi$ changes at precisely the required threshold, apart from isolated zeros. Thus the coefficient is bounded below by
$$
 \frac4{\pi^2}\int_0^\infty\sin^2(\pi x)\frac{\log x}{x^2-1}\,dx>.4449 .
$$
The quotient decreases by $\log t\le t-1$ with $t=x^{-2}$ and has value $1/2$ at one. Use right endpoints on 256 cells per period through 16, and the smaller sine at the two endpoints. On each remaining period $[n,n+1]$ use one half the quotient at $n+1$. This gives at least $(1+\log17)/34$ for the unscaled tail by an integral comparison. In the program a degree-eleven lower sine polynomial and a positive logarithm series after dyadic reduction give rational lower sums.

For the second claim first take the weight $|k|^{-1/4}$. On $[-2,2]$ bound $(\pi|x|)^{1/4}$ by $1.59$. Since $\|\psi\|_\infty^2\le2$ by Hilbert evaluation, the integral of $\psi^2|\sin(\pi x)|^{-1/4}$ there is at most $2+8/3$. Indeed the integral of the sine weight on one period is at most $4/3$ by the triangular lower bound on the absolute sine. On $|x|\ge2$ use $|\psi(x)|\le(8/3)|k(x)|$. The total on both tails is less than
$$
 2(8/3)^2\pi^{-7/4}\cdot.637\cdot1.1<1.35 ,
$$
where the period mean of the sine power is at most $2/\pi$, and $\sum_{n\ge2}n^{-7/4}\le2^{-7/4}+(4/3)2^{-3/4}<1.1$. The integral at $1/4$ is below $8.78$. Interpolating the weight with exponent zero gives $2(4.39)^{4\epsilon}<2.492$.

Use $k+.178\epsilon\psi$ as a trial. Concavity of $v^{p/2}$ at $v=k^2$ applied to its squared value gives, off the null set of zeros,
$$
 1/\mathcal C_p\le I(p)-p\epsilon^2(.178\cdot.4449-1.246\cdot.178^2).
$$
All terms are integrable by the bounds just obtained. Since $I(p)<1.017$ as verified below, $-\log(1-v)\ge v$ gives
$$
 \log(\mathcal C_p^s/N)>.0765s\epsilon^2=.0765\tau\epsilon.
$$

## 2. Heights at least .4 in the variable $a$

Use the [grouped sums](grouped-sinc.py) and $I'(2)=\gamma-1$. They give $|I'(p)|<.456$, $1\le I(p)<1.017$, $N>.982$ and $.399<|(\log N)'|\le.473$. Indeed $(\log N)'=-\log I+I'/(sI)$, with both terms nonpositive. Also $N\le1$. At $q=2+z$, the bound on $-(\log N)''$ from Section 2 of the averaged loss note is still valid, since $(.422/1.017)^2>.172$ and $p\ge1.96$. Its affine upper bound is
$$
 A(z)=.613+(2.65-2.7\cdot.613)z.
$$
In Taylor's formula the normalized density is $2(\tau-z)/\tau^2$ on $[0,\tau]$, of mean $\tau/3$. Write $\bar A=A(T/3)<.626$.

For $.4\le a\le.9$ use $V_0$ with the three cosine bounds from Section 4 of the averaged loss note. These Hilbert estimates are independent of the exponent. The tilt multiplies the variance by at most $e^{1.5z}$ and the positive curvature difference is greater than $.041$ by the lower quadratic bound for $S(pa)$. By the chord of the exponential the averaged tilt is at most $1+(e^{1.5T}-1)/3$. The derivative deficit $D$ and the same 500 height intervals as in that note give
$$
 D(4a)-\frac T2\left(\bar A+V_0(1+(e^{1.5T}-1)/3)-.041\right)
       +.0765\frac T{1+T}>.0001.
$$
For intermediate $\tau$, divide the Taylor inequality for $\log(\mathcal C_p^sB/M)$ by $\tau$. The lower estimate is at least the linear interpolation of the last test and $D(4a)$, since $\epsilon\ge\tau/(1+T)$. For $a\ge.9$ use $D(3.6)$ with the bracket $\bar A+1.432^2e^{2.57T}$, discarding the trial gain. This proves the required logarithmic bound at these heights by the uncorrected reproducing kernel.

## 3. A partition of the squared-modulus increment

Take $0<a\le.4$. Write $W=N(B-1)-M(q,a)+M(q,0)$. Then $W(2)=0$, $W'(2)=S(2a)D(4a)$ and
$$
 W'(2)/a^2>
 \begin{cases}
 .170 &0<a\le.28,\\
 .154 &.28<a\le.4.
 \end{cases}
$$
Use intervals of length $.001$, the decreasing ratio $D(4a)/a^2$ at the right and $1+2a^2/3$ at the left. By the Euler product inequalities in the covariance note,
$$
 B\le1.12,\quad 0\le B-1\le.776a^2,\quad
 0\le B'\le.047a^2,\quad B''\ge.259a^2 .
$$
From $N''=N((\log N)''+((\log N)')^2)$ a nonnegative upper bound for $-N''$ is $A(z)-.982\cdot.399^2$. Its Taylor average is below $.470$. The nonnegativity justifies multiplying by the uniform bound for $B-1$ before averaging.

Use $u=|G_a|^2-k^2$, $0\le v\le u$, $w=\sqrt{k^2+v}$ and $L=-\log|k|$. As in Section 3 of the covariance note, the integral of $\log w$ with measure $dv\,dx$ is at most $(-.922\cdot2/3+.047-.154)a^2<-.721a^2$. The integrand for the second derivative is bounded by
$$
 \log w+(1+3z/2)(\log^- w)^2
$$
on $w\le1$, where $\log^- w=\max(0,-\log w)$. On $w>1$ the excess above $\log w$ integrates to less than $.001a^2$ as checked in the scalar program. The averaged multiplier of the square is at most $1+T/2$.

Let $t=\pi|x|$ and $U=(1.055-k^2)/(t^2+.16)$ as in the article, so $0\le u\le a^2U$. On the smaller height range use $\int U L^2<2.601$. For $a\ge.28$, a positive cell upper bound $U_c$ allows extension to $0\le v/a^2\le U_c$. Split this enlarged interval into quarters. With $k_c$ a cell lower bound on $|k|$, the integral of the square divided by $a^2$ at this $x$ is at most
$$
 \frac{U_c}4\left[L^2+\frac14\sum_{j=1}^3
 \left(\log^-\!\left(k_c^2+\frac{49jU_c}{2500}\right)\right)^2\right].
$$
This uses the left endpoint of each quarter. The use of an upper bound in the logarithm is justified by first enlarging the whole integration interval. On the first quarter keep the integrated logarithmic bound at a singular endpoint. The directed sum is less than $2.22$. Denote the appropriate bound by $R$. Taylor's formula gives
$$
 W/(\tau a^2)\ge W'(2)/a^2-\tfrac{\tau}2
 \left(.470\cdot.776+2\cdot.473\cdot.047-.982\cdot.259+
 (1+T/2)R+.001-.721\right).
$$

## 4. The correcting kernel

Use the signed projection in Section 2 of the signed estimate. Hölder gives $I''(1.926)\le(.983^{213}13^2)^{1/215}<1.005^2$ by interpolation from $1.93$ and $1.5$. With $\sqrt{I''(2)}<.887$ the projected clipped norm at $k$ costs at most $.847\epsilon$ by the trapezoid and variance argument. The clipping tail costs $.025\epsilon$, and the residual Lipschitz constant is below $.243$. The same orthogonal decomposition therefore gives $\|H\|_2\le.900\epsilon$ for the correction $H$ of the article.

The real Hessian estimate in Section 3 of the signed estimate uses $(3+T+.432)e^{.216T}<3.5$ and $1.32(2+T)-.1<2.6$. With $q<2.039$ the weighted norm is at most $1.51\cdot 2039/2036<1.513$ by comparison with the grouped integral. Thus the real cost in units of $\tau a^2$ is at most $1.513\|H\|_2$.

For the imaginary cost retain the parameter 22 and the envelope $J$ of the imaginary increment note. The improved bound is
$$
 \int J^2\left(\log(1+b)-\frac b{2(1+b)}\right)dx<.04465,\qquad
 b=\frac{\sqrt{1+J^2/(11k^2)}-1}2 .
$$
Use [quarter-integrals.py](quarter-integrals.py) for both new integral bounds. It uses the same cubic coordinates, grouped periods, integer scale, logarithm enclosures and sine enclosures as the averaged loss note, ending at 2048 periods. For the squared logarithm tail revert to the full $UL^2$ bound. For the imaginary cost use a rounded upper square root, since the bracket increases in $b$. On the first cell of a half period away from the origin, $|k|\ge r^3/t_+$ with cubic coordinate $r$. Thus for $m$ subdivisions the cell average of the bracket is at most $1+\log(1+J_+t_+m^3/6)$ by integration with respect to $r^3$. For the tail use the sum estimate from the imaginary increment note starting at 2048.

Finally put $H_*=.900\cdot.037$. The scalar calculation verifies on both height ranges
$$
 W/(\tau a^2)-(1+T/2)1.001(.04465+22H_*^2)-1.513H_*>.0001\cdot1.12 .
$$
In the dual comparison $N\le\mathcal C_p^s$ by the sinc trial, and $\mathcal C_p^sB\le1.12$. Dividing by this last factor and using $\tau/s=\epsilon$ proves the claimed bound subject to the analytic inputs.

Run **python -B quarter-integrals.py** and **python -B direction-check.py**, in addition to the prerequisites in the four linked notes. See the [integral transcript](quarter-integrals.txt), [scalar program](direction-check.py) and [scalar transcript](direction-check.txt). The scalar calculation takes the stated integral bounds as inputs. All quantities at isolated singular points are interpreted almost everywhere.
