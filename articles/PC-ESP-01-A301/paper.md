# Rank-one cylinders at very small volume uniformly in correlation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A301

We give a direct comparison of rank one with arbitrarily large competing ranks for extremely small volumes and every nonzero correlation of modulus below one. The proof uses an explicit hyperbolic kernel in rank one.

## Theorem

Let $X,Y$ be independent standard Gaussian vectors in $\mathbb R^n$. Write $\gamma_n$ for their common law. For $0<|\rho|<1$ set

$$
 \begin{aligned}
 P_\rho f(x)&=\mathbb E f(\rho x+\sqrt{1-\rho^2}Y),\\
 S_\rho(E)&=\langle 1_E,P_\rho 1_E\rangle,\qquad m(E)=\int_E x\,d\gamma_n,\\
 J_\rho(E)&=S_\rho(E)-\rho|m(E)|^2 .
 \end{aligned}
$$

[Heilman's research statement, Conjecture 4](https://stevenheilman.org/~heilman/recentv13.pdf#page=12) asks about round cylinders for symmetric sets at positive correlation. See [Heilman's paper](https://arxiv.org/pdf/1511.00382#page=5) for the one-dimensional low-correlation result and the obstruction to using only balls and their complements of the full ambient dimension in general. All equality statements here are modulo null sets.

Let $\Phi$ denote the standard normal distribution function. If

$$
       0<a\le a_0=\Pr(G_{1/2}>1024)=2\Phi(-\sqrt{2048}),
$$

the sole maximizers of $S_\rho$ among interior and exterior round cylinders of Gaussian mass $a$ in every dimension are rotations of $\{|x_1|>\Phi^{-1}(1-a/2)\}$. The upper-gamma comparison works against all real shapes $q\ge1$. For mass $1-a$ take complements. The explicit range is deliberately conservative. A different proof with the optimal threshold for integer ranks appears in [companion note PC-ESP-01-A302](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A302/paper.md). Here neither the rank switching theorem nor its finite threshold enclosures are needed.

We first include the interior comparison of [companion note PC-ESP-01-A300](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A300/paper.md). There $G_s(a)$ is the joint upper probability of two standard normal variables of correlation $s$ at their common upper $a$-quantile. A gamma variable $G_p$ always has unit rate and shape $p$.

## The joint gamma law

Let $X,Y$ be standard Gaussian vectors in $k$ dimensions with corresponding correlation $\rho$ and independent coordinate pairs. Write $p=k/2$, $s=\rho^2$, $U=|X|^2/2$, $V=|Y|^2/2$. A two-dimensional Gaussian integral for each coordinate gives

$$
 \mathbb E e^{-tU-uV}=[1+t+u+(1-s)tu]^{-p}.
$$

This is the classical Kibble bivariate gamma law. For the negative binomial mixture and the earlier work of Wicksell and Kibble see [LMoudden and Marchand, Example 1.1](https://www.usherbrooke.ca/mathematiques/fileadmin/sites/mathematiques/documents/Recherche/Publications/Rapports_de_recherche/rr171.pdf#page=2). For any real $p>0$, take $J$ with probability generating function $((1-s)/(1-sz))^p$. Given $J=j$, take independent gamma variables of shape $p+j$ and scale $1-s$. Substitution into the generating function gives the displayed transform. Thus the representation holds by uniqueness, and each marginal is a unit-rate gamma of shape $p$. We use $G_p$ for such a variable, and $x_p$ for its median.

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

It is positive, with a positive analytic extension at $a=1$ by the series. At the median write $d_p=p-x_p$ and $H_p=\sqrt{2\pi}\,x_p^{p-1/2}\exp(-x_p)/\Gamma(p)$. At the other end $R_p(0+)=H_p$. Indeed expansion and beta integration give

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

This equation holds at every fixed common threshold $x>0$ with $x_p$ replaced by $x$ and $d_p$ by $p-x$. We now denote the reversed coordinate by $t=(1-s)/(1+s)$ and use $a$ for probability. The subscript in the normalized derivative will identify the chosen threshold or shape.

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

The normalized height at the mean, $h(p)=p^{p-1/2}\exp(-p)/\Gamma(p)$, increases strictly to $\varphi_0=1/\sqrt{2\pi}$. The limit is Stirling's formula. The second derivative of its logarithm is $1/p+1/(2p^2)-\sum_{j\ge0}(p+j)^{-2}<0$ by the Euler product and the strict trapezoidal upper bound for the integral of $(p+t)^{-2}$. Strict concavity with a finite limit proves the assertion.

## Comparing the two endpoints

Set $p=k/2$, let $x$ be the lower $a$-quantile of the unit-rate gamma law with density $f$ and put $d=p-x>0$ by the median bound. Let $F(s)$ be the probability of the two lower events. Write $z=\Phi^{-1}(1-a)$ and $L=z^2/2$. For the normal pair of correlation $s$ let $G_s(a)$ be the probability both exceed $z$. With the reversed parameter $t=(1-s)/(1+s)$, write

$$
 R(t)=2\pi\sqrt{1-s^2}\,F'(s),\qquad
 R_0(t)=2\pi\sqrt{1-s^2}\,\partial_s G_s(a)=\exp[-L(1+t)].
$$

The normal derivative follows by differentiating the joint density in correlation, which gives its mixed spatial derivative, and integrating to the threshold. The gamma expression gives

$$
 R(1)=2\pi T(a)^2,\qquad R(0+)=\sqrt{2\pi}\, I(a),\qquad
 T(a)=x f(x)/\sqrt p,\qquad I(a)=\sqrt x f(x).
$$

We claim $T(a)<J(a)<I(a)$ where $J(a)=\varphi(z)$. At half volume $T(1/2)$ is strictly below $h(p)<\varphi_0$ since $x^p e^{-x}$ peaks at $p$, and $I(1/2)>\varphi_0$ by $H_p>1$. Elsewhere differentiate the quantiles to get

$$
 \begin{array}{ll}
 T'=(p-x)/\sqrt p,& TT''=-x/p,\\
 I'=(p-1/2-x)/\sqrt x,& II''=-(x+p-1/2)/(2x),\\
 J'=z,& JJ''=-1 .
 \end{array}
$$

Both $T,J$ tend to zero at the left endpoint. At a nonnegative interior maximum of $T-J$ we would have $T''-J''>0$. For $x\ge p-1/2$, $I-J$ is nonincreasing in $a$, hence positive. The median lies in this range. For $x<p-1/2$ a nonpositive interior minimum would imply $I''-J''<0$. The left endpoint limit is nonnegative, and at $p=1/2$ only the first range occurs. This proves the claim and therefore $R(0+)>R_0(0)$ and $R(1)<R_0(1)$.

## A quartic sign test

Set $M=t^2(1-t^2)$, $N=2t-4t^3-2x-2dt^2$, $P=d^2+2dt+(5t^2-1)/4$. The Bessel equation gives $MR''+NR'-PR=0$. Thus with $W=R'/R$ and $V=W+L=(\log(R/R_0))'$,

$$
 \begin{aligned}
 V'+(W-L+N/M)V&=D/M,\\
 D=P+NL-ML^2&=d^2-\tfrac14-2xL+2(d+L)t\\
 &\quad+(\tfrac54-2dL-L^2)t^2-4Lt^3+L^2t^4 .
 \end{aligned}
$$

We show that positive values of $D$ occupy at most one interval, disregarding isolated zeros with no sign change. For $L=0$ the polynomial increases strictly. For $0<L\le2$,

$$
 D''=\tfrac52-4dL-2L^2-12Lt(2-Lt).
$$

If its constant term is nonpositive, $D'$ decreases. Otherwise $L<\sqrt{5/4}$ and $D''$ decreases up to $\min(1,1/L)$. If $1/L<1$, then $12Lt(2-Lt)\ge12(2-\sqrt{5/4})>5/2$ on the remaining interval. Thus $D'$ starts positive and can change sign only once. For $2<L\le3$, $D'(1)=5/2+2L^2-10L+(2-4L)d<0$. Since $D'(0)>0$ and the cubic is positive at infinity, there is at most one sign change in $(0,1)$ in this case too.

For $L\ge3$ we show $D(1)=(d+1)^2-2(p+1)L<0$. Write $m=p+1$. We need $m-x<z\sqrt m$, immediate if $z\ge\sqrt m$. Otherwise $m>6$ and $\sqrt6\le z<\sqrt m$. Put $u=z/\sqrt m$ and $b=m(1-u)$. Compare $f$ with the normal density $g_m$ of mean and variance $m$. On $0<y\le b$,

$$
 \frac{d}{dy}\log\frac{f(y)}{g_m(y)}
               =\frac{(y-m)^2-2m}{ym}>0.
$$

Writing $f_m$ for the shape-$m$ gamma density, $f(b)=(m-1)f_m(b)/b$ and $f_m(m)\sqrt{2\pi m}<1$. It follows that

$$
 \log\frac{f(b)}{g_m(b)}
 <\log(1-1/m)+m[\log(1-u)+u+u^2/2]-2\log(1-u)<0.
$$

Indeed $m\sum_{j\ge3}u^j/j=z^2\sum_{i\ge1}u^i/(i+2)\ge2\sum_{i\ge1}u^i/i$ since $6i\ge2(i+2)$ for $i\ge1$. Thus $\Pr(G_p\le b)<\Phi(-z)=a$ and $x>b$. This gives the desired endpoint sign. For $L>0$ the cubic $D'$ starts and ends positive on the positive half-line, allowing at most the signs $+,-,+$. If a final increasing segment of $D$ occurs before one when $L\ge3$, it stays negative there. The sign test follows.

## Integration

A positive integrating factor $B$ gives

$$
              V(t)=-B(t)^{-1}\int_t^1 B(r)D(r)/M(r)\,dr .
$$

Indeed $R$ is positive analytic at one and $B(t)$ is asymptotic to a positive multiple of $(1-t)^{p+1}$ since $N(1)=-2(p+1)$. Thus the integral converges. Accumulate the weighted integral from right to left. A nonpositive segment cannot make the tail positive, the single positive segment can do so at most once, and a final nonpositive segment can reverse the sign at most once. There are no flat intervals since $D$ is a nonzero polynomial. Thus the ratio $R/R_0$ has at most one decreasing segment between any increasing segments. Its left limit is above one and its right endpoint is below one, forcing exactly one crossing on the decreasing part. Reversing to $s$, the difference of the gamma and normal probability derivatives is first negative and then positive. Both probabilities equal $a^2$ at independence and $a$ in the perfectly correlated limit. The gamma probability is therefore strictly smaller throughout the open interval.

## Different upper thresholds

Write $p=1/2$ and $q\ge1$, with respective upper $a$-quantiles $x=p+u$ and $y=q+v$ of the unit-rate gamma laws. Put $K=q-p$, $B=v-u$. For the joint upper probabilities $F_r(s)$ at shape $r$ define

$$
 t=\frac{1-s}{1+s},\qquad R_r(t)=2\pi\sqrt{1-s^2} F_r'(s),\qquad
 W_r=R_r'/R_r.
$$

For $r=p,q$ write $x_r=r+u_r$ for the corresponding threshold, using $x_p=x$ and $x_q=y$ in this comparison. By the differential equation just proved,

$$
 \begin{aligned}
 M(W_r'+W_r^2)+N_rW_r&=P_r,\qquad M=t^2(1-t^2),\\
 N_r&=2t-4t^3-2x_r+2u_r t^2,\qquad P_r=u_r^2-2u_r t+(5t^2-1)/4.
 \end{aligned}
$$

Only the probability derivative is in $s$. All other derivatives here are in $t$. The functions $R_r$ are positive and analytic at one, and

$$
 R_r(1)=2\pi T_r(a)^2,\qquad T_r(a)=x_r^r\exp(-x_r)/(\sqrt r\,\Gamma(r)).
$$

The last quantity $T_r(a)$ is the integral of the standardized gamma variable on the upper event by integration by parts.

## Quantile bounds uniform in the second shape

Take $x\ge1024$ and write $L=-\log a$, $P=B/K$ and $Q=B^2/(2Kx)$. We prove

$$
              0<P\le4\log x+4,\qquad 0<Q\le4,\qquad P+2Q\ge3/2 .
$$

Integrate the shape-one-half density over $[x,x+1]$ for a lower bound, and bound the power by $x^{-1/2}$ on the whole tail for an upper bound. Thus

$$
 e^{-x-1}/\sqrt{\pi(x+1)}\le a\le e^{-x}/\sqrt{\pi x},\qquad
              x<L\le x+\log x\le1.01x.
$$

For $v\ge0$ put $I_q(v)=v-q\log(1+v/q)$. We have

$$
 \frac{\exp[-I_q(v)]}{3e^2(1+v/\sqrt q)}
 \le\Pr(G_q>q+v)\le\exp[-I_q(v)] .
$$

The upper bound follows by exponential Markov optimization. The density of $r=\log(G_q/q)$ is $q^q e^{-q}\exp[-q(e^r-1-r)]/\Gamma(q)$ with prefactor at least $\sqrt q/e$ since $h(q)\ge h(1)=1/e$. Integrate to the right of $\log(1+v/q)$ for length $\ell=1/(\sqrt q+v)$. The exponent loss is at most $v\ell+(q+v)(e^\ell-1-\ell)\le2$ since $0\le\ell\le1$, $e^\ell-1-\ell\le\ell^2$ and $q+v\le(\sqrt q+v)^2$. At $v=\sqrt q$ we have $I_q(v)\le1/2$, so the actual quantile has $v>\sqrt q$.

The log moment generating function of the centered gamma is at most $qt^2/[2(1-t)]$ for $0<t<1$. Taking $t=\sqrt{2L}/(\sqrt q+\sqrt{2L})$ gives

$$
          v\le\sqrt{2qL}+L\le1.5\sqrt{qx}+1.01x .
$$

Using also $I_q(v)\le L$ gives

$$
 B\le\log x+1/2+q\log(4x),\qquad
 B\le1.5\sqrt{qx}+\log x+1/2\le2\sqrt{qx}.
$$

Indeed $1+v/q\le1+1.5\sqrt x+1.01x\le4x$. Since $K\ge q/2$, these yield the upper bounds once positivity is known.

For $1\le q\le x/32$ shift the tail integral by $3K$ and use $(t+3K)^{q-1}\ge t^{q-1}$ for $t\ge x$. Then

$$
 \frac{\Pr(G_q>x+3K)}{\Pr(G_{1/2}>x)}
 \ge e^{-3K}x^K\frac{\Gamma(1/2)}{\Gamma(q)}
 \ge (32/e^3)^K>1.
$$

Here $\psi(r)=\mathbb E\log G_r\le\log r$ by Jensen, giving $\Gamma(q)/\Gamma(1/2)\le q^K$. Thus $B>2K$.

For $q\ge x/32$ we have $v/\sqrt q\le8\sqrt x$, $v/q\le46$. The tail lower bound gives $I_q(v)\ge x-\log(3e^2(1+8\sqrt x))\ge0.99x$. The last inequality holds at 1024 using $3e^2(1+8\sqrt{1024})<2^{14}$ and $\log2<0.7$, and the margin is increasing. The inequality $\log(1+t)\ge2t/(2+t)$ gives $v(v-I_q(v))\ge2q I_q(v)$. Hence

$$
 vB\ge2q I_q(v)-0.01vx\ge1.52qx .
$$

Therefore $B>0$ and $P+2Q=B(v+1/2)/(Kx)>3/2$.

On $[q+v,\infty)$ the gamma log density has derivative at most $-(v+1)/(q+v)$. Translating and integrating this exponential tail ratio bounds the conditional mean excess by $(q+v)/(v+1)$. Thus

$$
 \frac{T_q(a)}a\le\frac v{\sqrt q}+\frac{q+v}{(v+1)\sqrt q}
 \le1.5\sqrt x+1.01x+2<\sqrt2(x-1/2)<\frac{T_{1/2}(a)}a .
$$

Here $v>\sqrt q$ and the rank-one conditional mean exceeds its threshold.

## A single crossing from the explicit rank-one kernel

Put $b=\sqrt{1-t^2}$ and $V_0=W_q-W_p$. Subtracting the two equations gives

$$
 V_0'+(W_q+W_p+N_q/M)V_0=2H/M,\qquad
 H=(K+B b^2)W_p+B(u+B/2-t).
$$

For $p=1/2$, $I_{1/2}(z)=\sqrt{2/(\pi z)}\sinh z$ by its series. With $z=xb/t$,

$$
 W_p=\frac{1+t}{2b^2}+\frac{x}{t^2}-\frac{x\coth z}{t^2 b}
    =-\frac{x}{b(1+b)}+\frac{1+t}{2b^2}-\frac{x(\coth z-1)}{t^2 b}.
$$

First let $0<b\le20/x$. We have $z\coth z\ge1+z^2/(3+z)$ since $(2z-3)e^{2z}+3+4z+2z^2$ has zero coefficients through degree three and positive coefficients thereafter. As $(1+t)/2\le1/t$,

$$
 W_p\le x/t^2-x^2/[t^3(3+z)]\le2x-x^2/23 .
$$

Indeed $t^3(3+z)=3t^3+xbt^2\le23$. Thus $H/K\le2x-x^2/23+x(P+Q)\le x(4\log x+10-x/23)<0$ by evaluation at 1024 and monotonicity.

For $b\ge20/x$ let

$$
 A=Pb+Qb(1+b),\qquad
 E=E_1-E_2=\frac{(1+b)(1+t)}{2bx}-\frac{(1+b)(\coth z-1)}{t^2}.
$$

Substitution gives

$$
 \Psi(b)=\frac{b(1+b)}{Kx}H
       =-1+A-\frac{P(1+2t)b(1+b)}{2x}+(1+Pb^2)E .
$$

We have $0<E\le2/(xb)\le1/10$ since

$$
 E_2/E_1=\frac{2z(\coth z-1)}{t(1+t)}
 \le \frac{2z^2(\coth z-1)}{xb}\le\frac2{xb}
$$

using $e^{2z}-1\ge2z^2$. For $b\ge9/10$, $A\ge(171/200)(P+2Q)\ge513/400$, so $\Psi\ge-1+(1-3/x)A>0$.

On $20/x\le b\le9/10$ use derivatives in $b$, with $t=\sqrt{1-b^2}$. Then

$$
 bE_1'=-\frac{1+t}{2xb}-\frac{b(1+b)}{2xt}\ge-\frac4{xb},\qquad
 E_2'/E_2=\frac1{1+b}+\frac{2b}{t^2}-(1+\coth z)\frac{x}{t^3}<0 .
$$

Thus $bE'\ge-1/5$. At any zero of $\Psi$, $Pb^2\le A$ implies $1\le A+(1+A)/10$, or $A\ge9/11$. With $bA'\ge A$, dropping positive terms and bounding the derivative of the subtracted term by $9A/(2x)$ after multiplication by $b$ gives

$$
                b\Psi'\ge A-9A/(2x)-(1+A)/5>0 .
$$

All zeros are therefore strict upward crossings, giving exactly one.

Returning to increasing $t$, $H$ is first positive and then negative. For the positive integrating factor $I$ of the $V_0$ equation, $I(t)$ is asymptotic to a positive multiple of $(1-t)^{q+1}$ near one by $N_q(1)=-2(1+q)$. Thus

$$
             V_0(t)=-2I(t)^{-1}\int_t^1 I(r)H(r)/M(r)\,dr .
$$

The signed tail integral makes $V_0$ positive throughout or first negative then positive. Hence $R_q/R_p$ increases or first decreases then increases. At $t=1$ it is $T_q(a)^2/T_p(a)^2<1$, so the strict derivative comparison holds for sufficiently small positive $s$.

The derivative ratio must exceed one somewhere. Indeed $F_r(0)=a^2$ and $F_r(1-)=a$ at each shape by independence and convergence in probability of the difference to zero. Otherwise the strict comparison near $s=0$ would contradict equal total increments. The shape of the derivative ratio therefore gives exactly one interior crossing from above to below one in increasing $t$. Returning to $s$, $F_q'-F_p'$ is first negative and then positive. Integrating from both endpoints proves

$$
                      F_q(s)<F_{1/2}(s)\qquad (0<s<1).
$$

Letting $q\to\infty$ along the half-integer ranks gives $F_{1/2}(s)\ge G_s(a)$ by the joint central limit theorem for the squared coordinates. The interior comparison proved above places every corresponding interior strictly below this normal limit, including rank one. Thus in the cylinder family only the rank-one exterior and its rotations maximize in the stated range. Complementation changes both scores by the same volume-dependent constant.

## Reproduction

Run **node 157M-verify.cjs** and **node 157O-verify.cjs** in the code directory for the gamma median bounds used in the comparison, differential coefficients, quartic, density ratio and the finite coefficient tests. The all-index inequality is proved directly. The scripts do not prove the cited median theorems.

Run **node 157P-verify.cjs** also for the different-rank equation, transformed expression for the forcing term and rational checks at the explicit cutoff. The calculation compares members of the cylinder family.
