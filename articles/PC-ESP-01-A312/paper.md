# Sharp normal bounds for equal-tail widths of chi distributions

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A312

We bound the separation of equal-tail chi quantiles and the derivative of that separation by their normal counterparts after scaling. In one dimension we obtain the exact best derivative constant. We give two finite checks of the curvature argument for the higher shapes.

The median estimate is included from [companion note PC-ESP-01-A298](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A298/paper.md). The width comparison is used for complementary volumes in [companion note PC-ESP-01-A313](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A313/paper.md).

## A normal comparison for the width

Let $G$ have the unit-rate gamma law of shape $p\in\{1/2\}\cup[1,\infty)$, and let $x_p$ be its median. Write $a<b$ for quantiles of $\sqrt G$ with equal left and right tails $u=\Phi(-z)$, $z>0$, for the standard normal distribution function $\Phi$ and density $\varphi$. Write $t=b-a$. We prove

$$
           0<\frac{dt}{dz}<\lambda^{-1/2},
 \qquad \lambda=
 \begin{cases}
  1,&p\ge1,\\
  2e^{-2x_{1/2}},&p=1/2 .
 \end{cases}
$$

Hence $t<z/\sqrt\lambda$. For $p=d/2$ this variable is the Gaussian radius divided by $\sqrt2$. The constant one is sharp uniformly over large shapes. Indeed the standardized gamma variable converges in distribution to the standard normal by its moment generating function, and the square root expansion at $p$ gives $t\to z$ at fixed $z$. The constant at shape one half is sharp even for that single shape, by the limit of the derivative at $z=0$.

## Median estimates and the endpoint coefficient

Write $d_p=p-x_p$. By the Chen-Rubin bounds and [Berg and Pedersen, p. 2 and Theorem 3.3 on p. 7](https://arxiv.org/pdf/math/0411282#page=2), together with their [strict convexity theorem](https://arxiv.org/pdf/math/0609442#page=1),

$$
             0<d_p<1/3,\qquad 0<d_p'<1,\qquad d_p''<0 .
$$

For the positivity of $x_p'$ one can also use strict convexity and increase of the median by independent gamma addition. We compare any $p<q$ in $\{1/2\}\cup[1,\infty)$. Define

$$
       e=\frac{d_q-d_p}{x_q-x_p},\qquad
       H_p=\sqrt{2\pi}\,x_p^{p-1/2}\exp(-x_p)/\Gamma(p).
$$

We show $d_p>27/100$, $e<2/25$, $pe<3/20$ and $H_p>H_q$.

First $x_{1/2}<23/100$. At $b=23/100$ the distribution function is bounded below by

$$
       \frac{2\sqrt b}{\sqrt\pi}(1-b/3+b^2/10-b^3/42)>1/2
$$

using the cubic exponential lower bound and $\pi<22/7$. Also $0.693<x_1=\log2<0.7$ by the series $2\sum_{j\ge0}3^{-2j-1}/(2j+1)$. The largest relevant secant slope of $d$ is bounded by its slope from $1/2$ to one. Indeed for $p\ge1$ use the left secant ending at one and concavity, and for $p=1/2$ use $q\ge1$. That slope is less than $0.037/0.5$, so $e<37/463<2/25$. For $p\ge1$,

$$
 p d_p'\le\frac{p}{p-1/2}(d_p-d_{1/2})<2(d_p-27/100).
$$

Thus $pe\le p(1+e)d_p'<(27/25)2(1/3-27/100)<3/20$. At $p=1/2$ the bound follows directly.

The same elementary bounds give $H_{1/2}^2=2\exp(-2x_{1/2})>\pi\log(2)/2=H_1^2$. For continuous $p\ge1$, write $x=x_p$, $d=d_p$, $\psi=\Gamma'/\Gamma$. We use

$$
 \log p-\psi(p)-\frac1{2p}
 =\int_0^\infty e^{-pt}
       \left(\frac1{1-e^{-t}}-\frac1t-\frac12\right)dt<\frac1{12p^2}.
$$

Differentiate both sides of the identity using $\psi'(p)=\sum_{j\ge0}(p+j)^{-2}$ and use the common limit zero at infinity, by log convexity of $\Gamma$ and its unit-step recurrence. The integrand bracket is below $t/12$ since $\coth v<1/v+v/3$ for $v=t/2>0$, obtained by comparing series after multiplying by $v\sinh v$. Consequently

$$
 \begin{aligned}
 x(\log H_p)'&=x[\log(1-d/p)+\log p-\psi(p)]+(d-1/2)(1-d_p')\\
 &<\frac1p[1/12-d(1-d)/2+(1/2-d)p d_p'] .
 \end{aligned}
$$

Here expanding the logarithm gives $x\log(1-d/p)\le-d+d^2/(2p)+d^3/[6p(p-d)]$, and the last term is below $d/(12p^2)$ since $2pd^2<p-d$. The bracket is negative as

$$
 \frac{d(1-d)}2-\frac1{12}-2(1/2-d)(d-27/100)
 =\tfrac32d^2-\tfrac{26}{25}d+\tfrac{14}{75}>0
$$

by its negative discriminant. This proves the endpoint comparisons. In particular $H_p\downarrow1$ along these shapes by Stirling and boundedness of $d_p$.

## The harmonic mean of the endpoint densities

Let $M=p-1/2$, $f(r)=2r^{2M}e^{-r^2}/\Gamma(p)$, $A=f(a)$ and $B=f(b)$. Put

$$
 \begin{aligned}
 H&=\frac{2AB}{A+B},\qquad \alpha=\frac{B}{A+B},\quad
 \beta=\frac{A}{A+B},\quad \delta=\beta-\alpha,\\
 S&=a+b,\qquad v=(b-a)/S .
 \end{aligned}
$$

We have $A>B$ and $bB>aA$. For the first inequality, $AA_{uu}=-2(1+M/a^2)$ and similarly for $B$. For $M>0$ a nonpositive interior minimum of $A-B$ would have negative second derivative, whereas the difference vanishes at both endpoints of $0<u<1/2$. For $M=0$ use the decreasing density. For the second, write $L=aA$, $R=bB$. Direct differentiation gives $L L_{uu}=-4a^2$, $R R_{uu}=-4b^2$. Both tend to zero at $u=0$ and agree at half, and a nonpositive interior minimum of $R-L$ is impossible by the same argument.

Consequently $0<\delta<v<1$. Since $a_u=1/A,b_u=-1/B$,

$$
 \begin{aligned}
 t_z&=2\varphi(z)/H,\qquad a_t=-\alpha,\quad b_t=\beta,\\
 S_t&=\delta,\qquad (ab)_t=S(\delta-v)/2<0 .
 \end{aligned}
$$

In particular $S>2\sqrt{x_p}$ and $ab<x_p$. For $l_x=1+M/x^2$, $g_x=x-M/x$, define

$$
      Z=\alpha g_a+\beta g_b,\qquad w=1-\delta^2,\qquad q=M/(ab).
$$

Since $A_u=-2g_a$, $B_u=2g_b$, differentiating the harmonic mean gives

$$
 \begin{aligned}
 H_{uu}/H&=\alpha A_{uu}/A+\beta B_{uu}/B
            -2\alpha\beta(A_u/A-B_u/B)^2,\\
 F=-HH_{uu}/4&=2(\alpha^3 l_a+\beta^3 l_b)+2wZ^2 .
 \end{aligned}
$$

Also $\delta=\tanh((\log A-\log B)/2)$, hence

$$
 \begin{aligned}
 \delta_t&=w Z,\qquad
 Z=\frac S2[1-q+(1+q)\delta v],\\
 Z_t&=\beta^2 l_b-\alpha^2 l_a+wZt(1+q)/2 .
 \end{aligned}
$$

## A crossing argument and the sharp one-dimensional constant

Write $J=2\sqrt\lambda\,\varphi(\Phi^{-1}(1-u))$, so $JJ_{uu}=-4\lambda$. At $u=1/2$ both first derivatives vanish, and $H/J=H_p/\sqrt\lambda$ by the median calculation. Thus $H>J$ there if $p\ge1$ and equality holds for $p=1/2$. We will prove

$$
                t>0,\quad F\le\lambda\quad\Longrightarrow\quad F_t>0 .
$$

This forces the sublevel region, if nonempty away from zero, to be an initial interval in $t$. On it $H_{uu}-J_{uu}>0$ as long as $H>J$. Going left from half volume, a positive difference therefore cannot decrease. In the equality case $F(0)=1/2+2x_{1/2}<0.96<\lambda$ since $x_{1/2}<23/100$ and $2e^{-2x_{1/2}}>2(1-46/100)$. The second derivative difference is already positive at the center, initiating the strict comparison. On the remaining interval $F>\lambda$ a nonpositive interior minimum of $H-J$ would have negative second derivative. At zero volume both limits are zero. This proves $H>J$ for $0<u<1/2$, hence the width estimate, with equality in the limiting derivative at half volume when $p=1/2$.

For this latter shape $M=q=0$ gives

$$
  F=(1+3\delta^2)/2+2(1-\delta^2)Z^2,\qquad
  Z>0,\quad Z_t=\delta+wZt/2>0,\quad\delta_t>0 .
$$

If $Z^2\ge3/4$ then $F\ge2>\lambda$. Otherwise both partial derivatives in $\delta,Z$ are strictly positive for $t>0$, proving the implication.

## Reducing the remaining shapes to polynomial signs

For every real $p\ge1$ we have $p-x_p\ge1-\log2>3/10$ by the median estimates. Thus $q>M/x_p>7/10$. Applying the arithmetic-geometric mean inequality to the two terms involving $M$ in $F$ gives

$$
            F\ge (1+3\delta^2)/2+q(1-\delta^2)^{3/2}/2 .
$$

At $q\ge1$ use $(1-x)^{3/2}\ge1-3x/2$ with the coefficient one in place of $q$ to obtain $F>1$ for $t>0$. Consequently $F\le1$ implies

$$
         7/10<q<1,\qquad
         \delta^2\le\frac{1-q}{3-3q/2}\le\frac2{13}<4/25 .
$$

Write $r=\delta/v$, $T=v^2$, $P=SZ$, $U=(1-T)P$. Here $r,T\in(0,1)$ and $P>0$. The density ratio gives

$$
 \begin{aligned}
  \frac{\operatorname{arctanh}\delta}{v}
    &=\frac{S^2}2\left[1-q(1-T)\frac{\operatorname{arctanh}v}{v}\right],\\
  P&=\frac{S^2}2[1-q+(1+q)rT] .
 \end{aligned}
$$

The series gives $2T/3\le1-(1-T)\operatorname{arctanh}(v)/v\le T$. When $r\le1/5$, $(1+q)r\le2q/3$, so $U\le P\le r/(1-\delta^2)<1/4$. When $r\ge11/20$, $(1+q)r\ge q$, hence $P\ge\operatorname{arctanh}(\delta)/v\ge r$, or $U\ge V=r(1-T)$.

Differentiation gives

$$
 \begin{aligned}
 F_t={}&7wZ(\beta^2 l_b-\alpha^2 l_a)
           +4M(\alpha^4/a^3-\beta^4/b^3)\\
        &+2w^2Z^2t(1+q)-4\delta w Z^3 .
 \end{aligned}
$$

With $w=1-r^2T$ this reduces to $S(1-T)^2 F_t/v=A_2 U^2+B_2 U+C_2$ where

$$
 \begin{aligned}
 A_2={}&2w[(1+q)(1-2r^2T)-r(1-q)],\\
 B_2={}&7w[r(1-T)-q(1-r)(1-rT)],\\
 C_2={}&q[3-4r+T(1-12r+18r^2-4r^3)\\
       &\qquad+T^2r^2(6-12r+3r^2)+T^3r^4].
 \end{aligned}
$$

Clearly $A_2>0$ on $0\le r,T\le1$, $7/10\le q\le1$, $r^2T\le4/25$. The following strict positivity checks on that domain suffice.

$$
 \begin{array}{c|l}
   r &\text{polynomials positive on the indicated region}\\ \hline
   {[0,1/5]} & C_2,\quad 4C_2+B_2\\
   {[1/5,11/20]} &4A_2C_2-B_2^2\\
   {[11/20,1]} &2A_2V+B_2,\quad A_2V^2+B_2V+C_2
 \end{array}
$$

In the first region the linear part is positive on $[0,1/4]$, in the second the quadratic has no real roots, and in the last it is positive and increasing for $U\ge V$. This gives the required sign of $F_t$.

## Two exact verifications

In the code directory run **node 158-identities.cjs** to expand the identities for $Z$, its derivative and the reduction of $F_t$. Next run **node 158-verify.cjs**. On each interval $[a/d,b/d]$ substitute $(a+bX)/(d(1+X))$ and clear positive denominators. Nonnegative coefficients with positive coefficients at every corner imply strict positivity on the closed box by homogenizing in each variable. Subdivide cyclically until each test succeeds or $25r^2T-4>0$ excludes the whole box. The tree has 54 leaves including 25 exclusions, with maximum depth 11.

As a separate check run **python -B width-cross.py**. This reconstructs $C_2$ as $q$ times the odd part of $(1-rv)^4(1+v)^3$ divided by $v$. Each test has degrees at most $(8,5,2)$ in $(r,T,q)$ from the formulas above. Exact evaluation on a tensor grid with $(9,6,3)$ nodes and rational inversion of the Bernstein basis matrices therefore reconstruct all coefficients. Their signs are checked after midpoint subdivision in the order $T,r,q$ using scaled de Casteljau interpolation. Strictly positive coefficients suffice by the partition of unity. The three regions require respectively 1, 30 and 14 leaves, with 0, 10 and 9 excluded. Both sign tests are finite proofs of the specified inequalities. Neither certifies the analytic comparison step.
