# Dimension dependence of the noise stability of half-measure balls

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A298

At half volume the noise stability of a Gaussian ball increases strictly with dimension at every nondegenerate nonzero correlation. The proof extends to real shapes at least one for the associated bivariate gamma law, with shape one half included separately.

## Statement

Let $B_n$ be the ball centered at the origin of standard Gaussian mass $1/2$ in dimension $n$, and write $S_\rho(B_n)$ for the probability that two standard Gaussian vectors of corresponding correlation $\rho$ both lie in it. For every $0<|\rho|<1$ and $1\le n<m$,

$$
 S_\rho(B_n)<S_\rho(B_m)<\frac14+\frac{\arcsin(\rho^2)}{2\pi}.
$$

The upper bound is the limit. Thus among half-volume round cylinders and their complements in a fixed dimension, only the full ball and its complement maximize. [Heilman's Conjecture 4](https://stevenheilman.org/~heilman/recentv13.pdf#page=12) concerns the larger class of symmetric sets. This argument compares cylinders directly, without assuming a solution to that optimization problem. A numerical check at selected ranks and correlations is given in [companion note PC-ESP-01-A297](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A297/paper.md).

## The joint gamma law

Let $X,Y$ be standard Gaussian vectors in $k$ dimensions with corresponding correlation $\rho$ and independent coordinate pairs. Write $p=k/2$, $s=\rho^2$, $U=|X|^2/2$, $V=|Y|^2/2$. A two-dimensional Gaussian integral for each coordinate gives

$$
 \mathbb E e^{-tU-uV}=[1+t+u+(1-s)tu]^{-p}.
$$

This is the classical Kibble bivariate gamma law. For the negative binomial mixture and the earlier work of Wicksell and Kibble see [LMoudden and Marchand, Example 1.1](https://www.usherbrooke.ca/mathematiques/fileadmin/sites/mathematiques/documents/Recherche/Publications/Rapports_de_recherche/rr171.pdf#page=2). For any real $p>0$, take $J$ with probability generating function $((1-s)/(1-sz))^p$. Given $J=j$, take independent gamma variables of shape $p+j$ and scale $1-s$. Substitution into the generating function gives the displayed transform. Thus the representation holds by uniqueness, and each marginal is a unit-rate gamma of shape $p$. We use $G_p$ for such a variable, and $x_p$ for its median.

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

## Differentiating the joint probability

Denote the joint density by $f_{p,s}$. For $x,y>0$ the derivative with respect to $s$ of the joint lower probability at $(x,y)$ is

$$
                           p f_{p+1,s}(x,y).
$$

Indeed the Laplace transform of the distribution function is the joint transform divided by $tu$. Differentiating yields $p[1+t+u+(1-s)tu]^{-p-1}$. To justify inversion, integrate this identity between two $s$ values strictly below one, then use uniqueness. The probabilities and integrated densities are continuous on the open quadrant by the mixture, with locally uniform convergence of the density series by its factorial denominators. This gives pointwise identities, then differentiation in the upper endpoint. The same formula holds for joint upper probabilities by fixed marginals.

Let $F_p(s)=\Pr(U\le x_p,V\le x_p)$. For $x=x_p$ summing the mixture gives

$$
 F_p'(s)=\frac{x^p s^{-p/2}\exp(-2x/(1-s))}{\Gamma(p)(1-s)}
               I_p\left(\frac{2x\sqrt s}{1-s}\right),\qquad
 I_p(z)=\sum_{j\ge0}\frac{(z/2)^{2j+p}}{j!\,\Gamma(j+p+1)} .
$$

The same derivative expression works at any common threshold $x$. Introduce the reversed parameter $a=(1-s)/(1+s)$, used here only as a change of variable. Define

$$
 \begin{aligned}
 R_p(a)&=2\pi\sqrt{1-s^2}\,F_p'(s)\\
 &=\frac{2\pi x^p}{\Gamma(p)}a^{-1/2}\exp[-x(1+a)/a]
     \left(\frac{1+a}{1-a}\right)^{p/2}
     I_p\left(\frac{x\sqrt{1-a^2}}a\right).
 \end{aligned}
$$

It is positive, with a positive analytic extension at $a=1$ by the series. At the other end $R_p(0+)=H_p$. Indeed expansion and beta integration give

$$
 I_p(z)=\frac{(z/2)^p}{\sqrt\pi\,\Gamma(p+1/2)}
        \int_{-1}^1 e^{zu}(1-u^2)^{p-1/2}\,du .
$$

With $v=z(1-u)$ the normalized expression $\sqrt{2\pi z}\exp(-z)I_p(z)$ becomes the integral of the rate-one gamma density of shape $p+1/2$ times $(1-v/(2z))^{p-1/2}1_{\{0<v<2z\}}$. Dominated convergence for $p\ge1/2$ gives limit one. The factor $\exp(x/a)$ cancels in $R_p$, leaving the stated endpoint.

## The differential comparison

From its series $I_p$ satisfies $z^2 I_p''+z I_p'-(z^2+p^2)I_p=0$. With derivatives in $a$, substitution yields

$$
 \begin{aligned}
 M R_p''+N_p R_p'-P_p R_p&=0,\\
 M&=a^2(1-a^2),\\
 N_p&=2a-4a^3-2x_p-2d_p a^2,\qquad
 P_p=d_p^2+2d_p a+(5a^2-1)/4 .
 \end{aligned}
$$

To check, set $z=x_p\sqrt{1-a^2}/a$, $L=x_p/a^2+p/(1-a^2)-1/(2a)$ for the log derivative of the prefactor, and $C=z'/z-z''/z'$. Then $z'/z=-1/[a(1-a^2)]$ and

$$
 N_p=M(C-2L),\qquad
 -P_p=M[L^2-L'-CL-(z^2+p^2)/(a^2(1-a^2)^2)] .
$$

Write $W_p=R_p'/R_p$. For $p<q$ in our shape set take the secant parameter $e$ above, $c=(d_p+d_q)/2$ and $g=e(a+c)/(1+ea^2)$. Then

$$
 N_p-N_q=2(x_q-x_p)(1+ea^2)>0,\qquad P_q-P_p=(N_p-N_q)g .
$$

Apply $M(W_p'+W_p^2)+N_pW_p=P_p$ at both shapes. With $U_0=W_p+g$, $V_0=W_q-W_p$ we obtain

$$
 \begin{aligned}
 U_0'+(W_p-g+N_p/M)U_0&=D/M,\\
 V_0'+(W_p+W_q+N_q/M)V_0&=(N_p-N_q)U_0/M,\\
 D&=P_p+N_p g+M(g'-g^2).
 \end{aligned}
$$

### The forcing term

For $0\le a\le1$,

$$
 0\le g\le4e/3,\qquad
 0<g'=\frac{e[1-ea(a+2c)]}{(1+ea^2)^2}\le e,\qquad
 |g''|\le(20/3)e^2 .
$$

The last follows from $(1+ea^2)g''=-2eg-4ea g'$. Thus $|g'-g^2|\le e$ and $|g''-2gg'|\le(28/3)e^2$. Also $N_p'\ge-(40/3)a$, $N_p\ge-2x_p-(8/3)a$, $M\le a$ and $|M'|\le2a$. Hence

$$
 D'\ge2d_p-2p e+
 \left[\frac52-\frac{40}3\frac43e-\frac83e-2e-\frac{28}3e^2\right]a>0
$$

by $d_p>27/100$, $pe<3/20$ and $e<2/25$. At the right endpoint,

$$
 D(1)=(1+d_p)^2-2(p+1)g(1)\ge1-2(3/20+2/25)(4/3)>0 .
$$

### Crossing and integration

For $Y'+B Y=H$ choose a positive integrating factor $I$ with $I'=BI$. For the first equation $I$ is asymptotic to a positive constant times $(1-a)^{p+1}$ at one since $N_p(1)=-2(p+1)$, $M\sim2(1-a)$ and the regular part of $B$ is bounded. For the second use $q$ instead. Both unknowns are bounded at one and $IH$ is integrable there. Thus in both equations

$$
                   Y(a)=-I(a)^{-1}\int_a^1 I(t)H(t)\,dt .
$$

In the first, $D/M$ is positive near one and can only change from negative to positive once. Its weighted tail starts positive near one and can cross zero at most once as the left endpoint moves left. Hence $U_0$ is negative throughout or first positive then negative with a unique zero. Applying the same integral to the second equation, $V_0$ is positive throughout or first negative then positive with a unique zero. Consequently $R_q/R_p$ increases throughout or first decreases then increases strictly.

The initial ratio $H_q/H_p$ is below one. The ratio must exceed one somewhere. Indeed $F_p(0)=1/4$ and $F_p(1-)=1/2$ at every shape, by independence and $\mathbb E(U-V)^2=2p(1-s)$ with continuous marginals. If the ratio stayed at most one, integrating the two derivatives over $s$ would give strictly different total increments. It follows that $R_q/R_p$ crosses one exactly once, from below, and is strictly above one at $a=1$.

The parameter $a$ decreases as $s$ increases. Thus $F_q'-F_p'$ is first strictly positive then strictly negative with one zero. Since $F_q-F_p$ vanishes at both ends, it is positive throughout. As $p\to\infty$ the standardized pair converges to a standard normal pair of correlation $s$ by expansion of the joint transform at frequencies of order $p^{-1/2}$, and the standardized median $-d_p/\sqrt p$ tends to zero. The quadrant probability is $1/4+\arcsin(s)/(2\pi)$ by a planar angle. The derivative at $s=0$ is $x_p^{2p}\exp(-2x_p)/(p\Gamma(p)^2)$ by the series, and increases strictly to $1/(2\pi)$ by the endpoint ratio and Stirling. This also proves strictness of the first-order gaps at independence.

## Reproduction

In the code directory run **node 157M-verify.cjs**. Its exact identities and rational inequalities check the transformed differential equation, the comparison functions, the median endpoint tests and the positive derivative bounds. The special-function limits, sign changes and integration argument are analytic.
