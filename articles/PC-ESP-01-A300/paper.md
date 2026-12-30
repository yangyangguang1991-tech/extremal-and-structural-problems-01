# Small interior balls compared with the Gaussian limit

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A300

The joint probability of a centered interior ball of Gaussian mass at most one half lies strictly below its infinite-rank limit for every nondegenerate nonzero correlation.

## Result

Let $X,Y$ be independent standard Gaussian vectors in $\mathbb R^n$. Write $\gamma_n$ for their common law. For $0<|\rho|<1$ set

$$
 \begin{aligned}
 P_\rho f(x)&=\mathbb E f(\rho x+\sqrt{1-\rho^2}Y),\\
 S_\rho(E)&=\langle 1_E,P_\rho 1_E\rangle,\qquad m(E)=\int_E x\,d\gamma_n,\\
 J_\rho(E)&=S_\rho(E)-\rho|m(E)|^2 .
 \end{aligned}
$$

[Heilman's research statement, Conjecture 4](https://stevenheilman.org/~heilman/recentv13.pdf#page=12) asks about round cylinders for symmetric sets at positive correlation. See [Heilman's paper](https://arxiv.org/pdf/1511.00382#page=5) for the one-dimensional low-correlation result and the obstruction to using only balls and their complements of the full ambient dimension in general. All equality statements here are modulo null sets.

Let $C_{k,a}$ be the centered ball in dimension $k$ with standard Gaussian probability $0<a\le1/2$, and write $s=\rho^2$, $z=\Phi^{-1}(1-a)$. For a standard normal pair $(Z_1,Z_2)$ with correlation $s$ we prove

$$
          S_\rho(C_{k,a})<G_s(a):=\Pr(Z_1>z,Z_2>z).
$$

In fact the lower-gamma comparison below holds for all real shapes in $\{1/2\}\cup[1,\infty)$. The right side is the large-rank limit by the joint central limit theorem for squared coordinates, convergence of standardized quantiles and reflection of the limiting normal pair. Consequently no interior ball can maximize over unbounded ranks. Finite attainment below half volume is treated separately in [companion note PC-ESP-01-A299](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A299/paper.md). The endpoint formulas of [companion note PC-ESP-01-A298](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A298/paper.md) are proved here before comparing the derivatives.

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

We also use that $p^{p-1/2}\exp(-p)/\Gamma(p)$ increases strictly to $\varphi_0=1/\sqrt{2\pi}$. The limit is Stirling's formula. The second derivative of its logarithm is $1/p+1/(2p^2)-\sum_{j\ge0}(p+j)^{-2}<0$ by the Euler product and the strict trapezoidal upper bound for the integral of $(p+t)^{-2}$. Strict concavity with a finite limit proves the assertion.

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

We claim $T(a)<J(a)<I(a)$ where $J(a)=\varphi(z)$. At half volume $T(1/2)$ is strictly below the height at the mean and $I(1/2)>\varphi_0$ by $H_p>1$. Elsewhere differentiate the quantiles to get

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

## Reproduction

Run **node 157M-verify.cjs** and **node 157O-verify.cjs** in the code directory for the gamma median bounds used in the comparison, differential coefficients, quartic, density ratio and the finite coefficient tests. The all-index inequality is proved directly. The scripts do not prove the cited median theorems.
