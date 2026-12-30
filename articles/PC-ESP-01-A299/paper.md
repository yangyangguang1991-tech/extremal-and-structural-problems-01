# Finite attainment of the optimal cylinder rank and classification near half measure

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A299

Within the family of round cylinders and their complements, an optimal finite rank exists away from half volume. The normalized comparison remains smooth at both endpoints of the correlation interval, yielding uniform asymptotics for the accumulating rank transitions.

## Results

Let $X,Y$ be independent standard Gaussian vectors in $\mathbb R^n$. Write $\gamma_n$ for their common law. For $0<|\rho|<1$ set

$$
 \begin{aligned}
 P_\rho f(x)&=\mathbb E f(\rho x+\sqrt{1-\rho^2}Y),\\
 S_\rho(E)&=\langle 1_E,P_\rho 1_E\rangle,\qquad m(E)=\int_E x\,d\gamma_n,\\
 J_\rho(E)&=S_\rho(E)-\rho|m(E)|^2 .
 \end{aligned}
$$

[Heilman's research statement, Conjecture 4](https://stevenheilman.org/~heilman/recentv13.pdf#page=12) asks about round cylinders for symmetric sets at positive correlation. See [Heilman's paper](https://arxiv.org/pdf/1511.00382#page=5) for the one-dimensional low-correlation result and the obstruction to using only balls and their complements of the full ambient dimension in general. All equality statements here are modulo null sets.

Let $0<a\le1/2$. Write $B_k(a)$ for the exterior cylinder of Gaussian mass $a$ in $k$ active directions. The competing family includes the interiors of the same mass. For squared correlation $0<s=\rho^2<1$, put

$$
 G_s=\tfrac14+\arcsin(s)/(2\pi),\qquad
 w=\sqrt{(1-s)/(1+s)},\qquad D_s=w(1-w^2).
$$

**Finite attainment.** For $a<1/2$ a finite rank maximizes even without a dimension cap. On compact volume intervals strictly between zero and one half, the maximizing ranks are bounded independently of $s$.

**Half volume.** Uniformly in $k\ge1$ and $0<s<1$,

$$
 G_s-S_\rho(B_k(1/2))\asymp D_s/k,\qquad
 S_\rho(B_{k+1}(1/2))-S_\rho(B_k(1/2))\asymp D_s/k^2 .
$$

**Nearby volumes.** There is an absolute neighborhood below half volume on which the exterior is optimal and the maximizing ranks change successively at ordered adjacent crossings. With an ambient dimension cap, truncate the optimal ranks to that dimension, identifying duplicates. The crossings satisfy uniformly

$$
 \begin{aligned}
 \tau_k(s)&=1/2-\frac{5-s}{6(1+s)\sqrt{\pi k}}+O(k^{-3/2}),\\
 \tau_k'(s)&=\frac{1}{(1+s)^2\sqrt{\pi k}}+O(k^{-3/2}).
 \end{aligned}
$$

Along any path $a\uparrow1/2$, allowing $s$ to vary, each maximizing rank without a cap satisfies

$$
            k(1/2-a)^2=\frac{(5-s)^2}{36\pi(1+s)^2}+O(1/k).
$$

The leading coefficient tends to $25/(36\pi)$ at independence and $1/(9\pi)$ at perfect correlation. Above half volume take complements.

Only the cylinder family is compared. We include the median argument from [companion note PC-ESP-01-A298](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A298/paper.md) and the frequency expansion from [companion note PC-ESP-01-A296](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A296/paper.md), then remove the endpoint degeneracies. During the median comparison the auxiliary parameter called $a$ there is unrelated to the volume.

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

## An integral for real scales

Let $\Phi,\varphi$ be the standard normal distribution function and density, $\varphi_0=\varphi(0)$, $a=1-\Phi(z)$ and $s=\rho^2$. Write

$$
 Q=\sum_i\lambda_i(x_i^2-1),\quad \sum_i\lambda_i^2=1/2,\quad
 \mu=2\sum_i\lambda_i^2\delta_{\lambda_i},\quad
 m=\max_i|\lambda_i|,\quad h=\int v\,d\mu,\quad V=\int(v-h)^2d\mu .
$$

Here $\delta_v$ is a unit point mass and $m$ without an argument denotes the maximum coefficient modulus. Replacing $\mu$ by $\delta_h$ gives a unit-variance random variable $Q_h=2h(G_p-p)$ with a rate-one gamma $G_p$ of shape $p=1/(4h^2)$ if $h\ne0$, and a standard normal if $h=0$. Indeed their log characteristic functions are $\int K_t\,d\mu$ and $K_t(h)$, with

$$
 K_t(v)=\frac{-itv-\tfrac12\log(1-2itv)}{2v^2},\qquad K_t(0)=-t^2/2 .
$$

Use logs continued from zero. Write $q,q_h$ for upper $a$-quantiles, $g,g_h$ for the densities, $H=1_{\{Q>q\}}$, $T=\mathbb E QH$ and $T_h=\mathbb E[Q_h1_{\{Q_h>q_h\}}]$. For $h=b_k=1/\sqrt{2k}$ the event for $Q_h$ is the exterior cylinder $B_k(a)$ in $k$ active coordinates.

For frequencies $t,u$ and $0\le y\le s_0<1$ put

$$
 \begin{aligned}
 D_v&=1-2iv(t+u)-4(1-y)v^2tu,\qquad
 K_{t,u,y}(v)=\frac{-iv(t+u)-\tfrac12\log D_v}{2v^2},\\
 \phi_\mu&=\exp\left(\int K_{t,u,y}\,d\mu\right),\qquad
 A_\mu=\int D_v^{-1}d\mu,\qquad \partial_y\phi_\mu=-tu A_\mu\phi_\mu .
 \end{aligned}
$$

For an actual quadratic form, $\phi_\mu$ is its joint characteristic function on vectors with corresponding correlation $\sqrt y$, by the two-dimensional Gaussian integral in each coordinate. For small $m$ or a small single scale define

$$
 \begin{aligned}
 \mathcal L(\mu,q,y)&=(2\pi)^{-2}\int_{\mathbb R^2}
          e^{-i(t+u)q}\phi_\mu A_\mu\,dt\,du,\\
 \mathcal F(h,z,s)&=\int_0^1\mathcal L(\delta_h,q_h,\theta s)\,d\theta .
 \end{aligned}
$$

These integrals are real by simultaneous reversal of the frequencies. The point-mass formula requires no Gaussian space of noninteger dimension.

**Regularity.** Let $\ell=|t|+|u|$. For the matrix $M$ with diagonal one and off-diagonal $\sqrt y$, the eigenvalues $\alpha,\beta$ of $M^{1/2}\operatorname{diag}(t,u)M^{1/2}$ have sum $t+u$, product $(1-y)tu$ and squared sum $t^2+u^2+2ytu\ge(1-s_0)\ell^2/2$. Thus $D_v=(1-2i\alpha v)(1-2i\beta v)$, $K_{t,u,y}=K_\alpha+K_\beta$ with continuous extension, and $|D_v|\ge(1+c v^2\ell^2)^{1/2}$. For $m\le10^{-2}$, the decrease of $\log(1+c v^2\ell^2)/v^2$ in $v^2$ gives $|\phi_\mu|\le C(1+\ell)^{-100}$, also valid for small single scales. The one-variable kernel has $j$th scale derivative bounded by $C_j|t|^{j+2}$ by the integral Taylor remainder of its numerator at zero. Use $\partial_y K_{t,u,y}=-tu/D_v$ to avoid differentiating eigenvalues at zero. Mixed derivatives of $1/D_v$ of order $j$ grow at most as $C_j(1+\ell)^{2j}$ by the product rule. Up to total order five in scale, threshold and $y$, derivatives of the integrand thus cost at most $C(1+\ell)^{40}$ times the decay. Constants may depend on $s_0$.

The marginal quantile is also five times continuously differentiable near $(h,z)=(0,0)$ by positivity of the limiting density and inversion. In detail, use

$$
 \tfrac12+\pi^{-1}\arctan(x/\epsilon)
 =\tfrac12+\pi^{-1}\int_0^\infty e^{-\epsilon t}\sin(tx)\,dt/t
$$

for the upper step, first at $\epsilon>0$, then by dominated convergence. At zero frequency the imaginary part is $O(t)$, and derivatives supply either a threshold factor $t$ or a log derivative $O(t^2)$. At infinity use the displayed decay. The implicit function theorem applies. Higher prescribed finite orders follow on shrinking the allowed scale. Derivatives at $s=0$ can be read from the right.

**Probability identity.** In the product of the two regularized steps the one-sided terms are independent of $y$. For the sine product take half the real difference of the phased characteristic functions at $(t,-u)$ and $(t,u)$. Differentiation in $y$ cancels the two denominators, and the four quadrants combine into $\mathcal L$. Integrate from zero to $s$ and remove the damping using the uniform decay. Independence at zero and evenness give

$$
 S_\rho(\{Q>q\})=a^2+s\int_0^1\mathcal L(\mu,q,\theta s)\,d\theta,\qquad
 S_\rho(B_k(a))=a^2+s\mathcal F(b_k,z,s)
$$

for sufficiently small coefficients and sufficiently large $k$, respectively. At $s=0$, $\mathcal L(\mu,q,0)=\|\Pi_2H\|_2^2$ by the Hermite expansion for the even event, where $\Pi_2$ is projection onto total degree two (the Gaussian noise operator multiplies degree $j$ by $\rho^j$ by the Hermite generating function). For $\delta_h$ the two inversions separate and each equals $(1+2h q_h)g_h(q_h)=T_h$. Indeed the extra factor $(1-2ith)^{-1}$ raises the gamma shape by one, and integration by parts gives the last equality also for the reflected law. At zero scale the factor is one. Thus $\mathcal F(h,z,0)=T_h^2$.

## A uniform expansion of the cylinder score

For $0\le s\le s_0<1$ write $w=\sqrt{(1-s)/(1+s)}$. We prove

$$
 \begin{aligned}
 \mathcal F(h,z,s)
 &=\frac{\arcsin s}{2\pi s}+\varphi_0^2\left[-\frac{1+w^2}{1+w}z^2+
                 \frac{2w(1+w^2)}3 hz\right.\\
 &\hspace{31mm}\left.-\frac{w(1+w^2)(2+3w^2)}9 h^2\right]
 +O_{s_0}((|h|+|z|)^4)
 \end{aligned}
$$

with the continuous convention at zero. The error is of the same order after one $s$ derivative, by the five derivatives established above.

Write $\tau=t+u$, $\eta=t-u$, $d=(1-y)tu$, $P_j=\alpha^j+\beta^j$. At scale zero,

$$
 \begin{aligned}
 K_{t,u,y}(h)&=-P_2/2-\tfrac{2i}3hP_3+h^2P_4+O_{t,u}(h^3),\\
 -\log D_h&=2ih\tau-2h^2 P_2+O_{t,u}(h^3),\\
 q_h&=z-2h/3+O((|z|+|h|)^3).
 \end{aligned}
$$

Indeed the one-variable linear log term is $-2it^3 h/3$. The sine formula gives derivative $2\varphi_0/3$ for the distribution function at zero with respect to shape coordinate $h$, hence quantile derivative $-2/3$. Reflection gives $q_{-h}(-z)=-q_h(z)$ and excludes all quadratic terms. In the integrand for $\mathcal L$, remove $e^{-P_2/2}$. The linear exponent is $i(hA-z\tau)$ with $A=\tfrac23(4\tau-P_3)$. The integrated quadratic correction comes from

$$
               h^2(P_4-2P_2)-\tfrac12(hA-z\tau)^2.
$$

Odd total degrees vanish by $\mathcal F(-h,-z,s)=\mathcal F(h,z,s)$ from frequency reversal. The frequencywise expansions identify derivatives only. The uniform error follows from differentiating the convergent integrals.

Normalizing $e^{-P_2/2}$ with the Fourier prefactor gives mass $\varphi_0^2/\sqrt{1-y^2}$. Set $r=(1-y)/(1+y)$. In the normalized law, for independent standard normals $X,Y$,

$$
 \begin{aligned}
 \tau&=\sqrt{1+r}\,X,\qquad \eta=\sqrt{2/(1-y)}\,Y,\qquad
 d=(rX^2-Y^2)/2,\\
 P_2&=X^2+Y^2,\qquad P_3=\tau[(1-r/2)X^2+3Y^2/2],\qquad P_4=P_2^2-2d^2 .
 \end{aligned}
$$

Using the first four even moments $1,1,3,15$, the expectations of the coefficients of $z^2,hz,h^2$ are

$$
 -(1+r)/2,\qquad (1+r)(3r-1)/3,\qquad (1+r)(2+3r-15r^2)/18 .
$$

For the last, the two contributions before subtraction are $\mathbb E(P_4-2P_2)=5/2+r-3r^2/2$ and $\mathbb E(A^2/2)=(1+r)(43-30r+15r^2)/18$. Integrate with $v=\sqrt r$, $dy/\sqrt{1-y^2}=-2dv/(1+v^2)$. The three primitives for integration from $w$ to one are

$$
           -v,\qquad \tfrac23(v^3-v),\qquad \tfrac19(2v+v^3-3v^5).
$$

Divide the increments by $s=(1-w^2)/(1+w^2)$ and multiply by $\varphi_0^2$. The constant integrates to $\varphi_0^2\arcsin(s)/s$, proving the expansion. At zero squared correlation the three quadratic coefficients after removing $\varphi_0^2$ are $-1,4/3,-10/9$.

## Removing the degeneracies at both ends

Return to $a=1-\Phi(z)$ for volume and $s=\rho^2$. For real $h\ne0$ use the Kibble pair of shape $p=1/(4h^2)$ and apply $u\mapsto2h(u-p)$ to both coordinates. Write $S(h,z,s)$ for the probability that both exceed the marginal upper $a$-quantile $q_h$ in this standardized scale. At $h=0$ use a standard normal pair of correlation $s$. Thus positive $b_k=1/\sqrt{2k}$ gives an exterior cylinder and $-b_k$ the interior of the same mass. At $s=0$ all scores are $a^2$, and they tend to $a$ as $s\uparrow1$ since the standardized difference has variance $2(1-s)$ and each marginal is continuous.

Let

$$
 w=\sqrt{\frac{1-s}{1+s}},\qquad D_s=s w(1+w^2)=w(1-w^2),\qquad
 \mathcal P(h,z,s)=\frac{S(h,z,s)-S(0,z,s)}{D_s}.
$$

For small $|h|$ and $z$ in any given compact interval we show that the normalized difference and all needed derivatives extend continuously to the endpoints. The preceding two-frequency identity applies to the transformed Kibble pair by the same regularized sine inversion, also for noninteger shape. For $y<1$, set $L(h,z,y)=\partial_y S(h,z,y)=\mathcal L(\delta_h,q_h,y)$. Substitute $\tau=t+u$, $v=\sqrt{1-y}(t-u)$. With $K=(-ih\tau-\tfrac12\log D)/(2h^2)$ by extension at zero,

$$
 \begin{aligned}
 D&=1-2ih\tau-h^2[(1-y)\tau^2-v^2],\\
 R(h,z,y)&=\sqrt{1-y^2}\,L(h,z,y)
   =\frac{\sqrt{1+y}}{2(2\pi)^2}
        \int_{\mathbb R^2}e^{-i\tau q_h+K}D^{-1}\,d\tau\,dv .
 \end{aligned}
$$

Here the two real roots $\alpha,\beta$ have sum $\tau$, product $((1-y)\tau^2-v^2)/4$ and squared sum $((1+y)\tau^2+v^2)/2$. The determinant modulus is at least $(1+c h^2(\tau^2+v^2))^{1/2}$ uniformly over $[0,1]$. The same derivative estimates hold after this substitution, using $\partial_y K=-\tau^2/(4D)$, first the integral remainder for scale derivatives, then the product rule. Shrink the allowed scales to obtain as much polynomial decay as needed for any prescribed finite order. The marginal quantile is smooth on the given compact interval for sufficiently small scale, by uniform density inversion and strict positivity of the normal density there.

Write $\Delta R(y)=R(h,z,y)-R(0,z,y)$. We have both identities

$$
 \mathcal P=\frac1{D_s}\int_0^s\frac{\Delta R(y)}{\sqrt{1-y^2}}\,dy
       =-\frac1{D_s}\int_s^1\frac{\Delta R(y)}{\sqrt{1-y^2}}\,dy .
$$

In the first use $y=st$ near zero. In the second use $y=1-(1-s)t$ near one. These cancel $s$ and $\sqrt{1-s}$ respectively, leaving at worst a factor $t^{-1/2}$ with uniformly smooth multipliers. This proves the extension, also for the mixed derivatives used below.

## A first-order term at arbitrary fixed volume

We obtain

$$
 \mathcal P_h(0,z,s)=\tfrac23\varphi_0^2 z\exp[-(1+w^2)z^2/2].
$$

Indeed $\partial_h q_h|_0=2(z^2-1)/3$ by the marginal kernel expansion. The linear term $-2it^3 e^{-t^2/2}/3$ in the characteristic function inverts to $-2\varphi'''/3$ in the density and $-2\varphi''/3$ in the distribution function. Differentiate the quantile equation. For $r=(1-y)/(1+y)$, normalize the Gaussian frequency integral to write $\tau=\sqrt{1+r}\,X$, $v=\sqrt2\,Y$ with independent standard normals. As before $\alpha^3+\beta^3=\tau[(1-r/2)X^2+3Y^2/2]$. The multiplier for one scale derivative at zero is

$$
           \tfrac23 i\tau[4-z^2-(1-r/2)X^2-3Y^2/2].
$$

Apply the first and third derivatives of $\mathbb E e^{-i\tau z}=\exp[-(1+r)z^2/2]$. This gives

$$
 R_h(0,z,y)=\tfrac13\varphi_0^2(1+r)z
 [3r-1+r(1-r)z^2]\exp[-(1+r)z^2/2].
$$

Set $u=\sqrt r$ and use $dy/\sqrt{1-y^2}=-2du/(1+u^2)$. The remaining bracket times the exponential is the derivative of $u(u^2-1)\exp[-(1+u^2)z^2/2]$. Evaluate from $w$ to one and divide by $D_s$ to obtain the formula.

On a fixed compact interval of positive $z$ this derivative is uniformly positive over the closed squared-correlation interval. Hence one sufficiently large fixed rank gives a positive uniform lower bound on $\mathcal P$ in the exterior orientation. Yet $\mathcal P(\pm b_k,z,s)=O(b_k)$ uniformly. Beyond a common finite rank neither orientation can compete. This proves finite attainment with a rank bound uniform in correlation and locally uniform in volume.

## Finite ranks near half volume

We check strict orientation even after division by the factor vanishing at the two endpoints. For fixed $p=k/2$ put

$$
 C(x,s)=\Pr(U>x,V>x)-\Pr(U>x)^2,\qquad
 H(x)=\sqrt{2\pi}\,x^{p-1/2}\exp(-x)/\Gamma(p).
$$

The density identity gives $C_s>0$ with the Bessel expression above. Set $t=2x\sqrt s/(1-s)$, $r=\sqrt{x^2+t^2}$, $d=p-x$ and $T=tI_p'(t)/I_p(t)$. Then $2x/(1-s)=x+r$ and

$$
 x\partial_x\log C_s=T-r+d=:Z .
$$

At the median $x=x_p$ we have $0<d<1/3$. The equation $tT'=t^2+p^2-T^2$ gives

$$
 tZ'+(T+r-d)Z=2x d+(2d-1)r+x^2/r .
$$

The forcing decreases strictly from $4xd$ to minus infinity, and $Z(0+)=2d>0$. Multiplying by a positive integrating factor on the open interval shows that $Z$ can change sign at most once, from positive to negative.

At $s=0$ the covariance vanishes. At $s=1$ it is the product of the two marginal tail probabilities on opposite sides. Both endpoint values have zero $x$ derivative at the median. To exchange integration and differentiation, the series gives regularity at zero. At one,

$$
           \sqrt{1-s^2}\,C_s(x,s)\longrightarrow H(x)/(2\pi)
$$

locally uniformly in $x>0$, also after one $x$ derivative. Indeed for $J(t)=\sqrt{2\pi t}\exp(-t)I_p(t)$, differentiate the Bessel integral before substituting $v=t(1-u)$. In $tJ'(t)$ the extra factor in the normalized integral is $p+1/2-v$, with mean zero in the limiting gamma law. Thus $J(t)\to1$, $tJ'(t)\to0$ by domination, and the remaining explicit factors and derivatives converge uniformly on each positive compact interval. This gives an integrable $O((1-s)^{-1/2})$ bound.

Consequently $\int_0^1 C_{sx}(x_p,s)\,ds=0$, so the change of sign must occur. It follows that $C_x(x_p,s)>0$ throughout the open interval. Moreover $C_x(x_p,s)/D_s$ has positive endpoint limits. At zero use $Z(0+)>0$, and at one integrate back from the endpoint using $H'(x_p)=H(x_p)(d-1/2)/x_p<0$.

Let $x_+(z),x_-(z)$ have upper and lower tail $a=1-\Phi(z)$ respectively. The normalized orientation difference

$$
        [C(x_+(z),s)-C(x_-(z),s)]/D_s
$$

vanishes at $z=0$ and has uniformly positive $z$ derivative there because $x_+'(0)-x_-'(0)>0$. Indeed both covariances have identical endpoint values for every $z$, so apply the two endpoint integrals to their difference. The preceding uniform derivative limits give continuity including the endpoints. Thus for each fixed rank the exterior wins uniformly over $0<s<1$ at sufficiently small positive $z$.

## Joining finite and large ranks

The scale expansion on $s<1$, divided by the endpoint factor after subtracting the normal score, gives at $h=z=0$

$$
       \mathcal P_{hz}=\tfrac23\varphi_0^2,\qquad
       \mathcal P_{hh}=-\tfrac29\varphi_0^2(2+3w^2).
$$

The identities extend to $[0,1]$. Their signs hold with a uniform gap in one fixed neighborhood. The same reflection identity holds for $\mathcal P$. Integrating the mixed derivative shows that positive scale beats negative scale for positive $z$ in this neighborhood. By the implicit function theorem the unique continuous maximum there satisfies

$$
             b_*(z,s)=\frac{3(1+s)}{5-s}z+O(z^3)
$$

uniformly with one $s$ derivative. For high ranks use the average of $\mathcal P_h$ between $b_{k+1}$ and $b_k$. Its $z$ derivative is bounded below and the averages increase strictly with $k$ by negative curvature. They are negative at zero. Thus the nearby adjacent zeros exist and are ordered. Writing $\bar b=(b_k+b_{k+1})/2$, the zero equation is

$$
 0=\mathcal P_{hz}(0,0,s)\left[z_k-\bar b(5-s)/(3(1+s))\right]+O(b_k^3).
$$

By smoothness and reflection the error at $z=O(b_k)$ has $s$ derivative $O(b_k^3)$ and $z$ derivative $O(b_k^2)$. Hence $z_k'=O(b_k)$ and the expansion for $z_k$ holds after one derivative. Since $\bar b=b_k+O(b_k^3)$, this proves the two asserted expansions of $1-\Phi(z_k)$, uniformly now over the full correlation range.

At half volume,

$$
 \mathcal P(h,0,s)=-\tfrac19\varphi_0^2(2+3w^2)h^2+O(h^4).
$$

Its $h$ derivative has the corresponding linear term with error $O(h^3)$. This gives both high-rank deficit orders, using $b_k-b_{k+1}\asymp k^{-3/2}$. For each finite rank, both gaps are positive in the open interval by the median comparison. After division by $D_s$ both endpoint limits are also strictly positive. At zero use strict increase of $F_p'(0)$ to $1/(2\pi)$. At one integrate backwards and use strict decrease of $H_p$ to one. Continuity of these quotients gives both orders for all ranks after enlarging the constants.

Fix $K$ so $k\ge K$ lies in the high-rank range. For each $k<K$ the strict normalized adjacent gap at half volume persists nearby, by the two endpoint integrals with common endpoint probabilities for equal volumes. The finite-rank orientation comparison also persists. Take a common neighborhood and require $b_*<b_K$. Thus smaller ranks cannot interfere and a dimension cap below $K$ always selects the full available rank in that neighborhood. Above it strict concavity selects one of the two ranks bracketing $b_*$, or the nearest endpoint if capped. Without a cap, $b_k=b_*+O(b_*^3)$ for every maximizing rank. As $1/2-a=\varphi_0 z+O(z^3)$, this proves the uniform rank asymptotic.

## Reproduction

In the code directory run **node 157M-verify.cjs**. Its exact identities and rational inequalities check the transformed differential equation, the comparison functions, the median endpoint tests and the positive derivative bounds. The special-function limits, sign changes and integration argument are analytic.

Run **node 157K-verify.cjs** for the centered Gaussian integrals and **node 157N-verify.cjs** for the frequency substitution, first-order multiplier, primitives, Bessel identity and endpoint coefficients. The extension and uniformity arguments are analytic.
