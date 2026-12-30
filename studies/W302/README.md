# The interior-ball comparison and the first switch for rank one

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W302 · First edition

The first switch of the optimal cylinder requires comparisons with the Gaussian limit and with all finite ranks.

## Scope of the combined argument

The endpoint depends on both comparisons. Each sign subdivision concerns cylinders at nonzero correlation. The resulting optimum is relative to this family.

## Articles and computations

The notation and programs in the main text follow A302. Each article below links to its complete argument, sources and reproduction instructions.

- [A302 · A volume threshold for rank-one cylinders at all correlations](../../articles/PC-ESP-01-A302/README.md) · [Full text](../../articles/PC-ESP-01-A302/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A302/code/README.md)
- [A300 · Small interior balls compared with the Gaussian limit](../../articles/PC-ESP-01-A300/README.md) · [Full text](../../articles/PC-ESP-01-A300/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A300/code/README.md)

## Main text

We identify the largest Gaussian mass at or below one half for which rank one maximizes ordinary noise stability among round cylinders at every nonzero correlation of modulus below one. The endpoint is included. Two independent exact subdivisions verify the sign condition in the proof.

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

Consider events defined by the length of the orthogonal projection onto a nonzero subspace being above or below a fixed radius. The rank is the subspace dimension. Let $\tau_1$ be the unique interior solution $T_{1/2}(a)=T_1(a)$ for the standardized gamma upper integrals below. We obtain

$$
                 0.17498466<\tau_1<0.17498467.
$$

At every $0<a\le\tau_1$ and in every dimension the unique maximizers in this family up to rotation are $\{|x_1|>\Phi^{-1}(1-a/2)\}$, with $\Phi$ the standard normal distribution function. If $\tau_1<a\le1/2$ and $n\ge2$, a rank-two exterior beats rank one for sufficiently small positive $|\rho|$. Use complements for larger volumes. This is a threshold for uniform optimality over correlations within the stated family.

We include the shape argument of [companion note PC-ESP-01-A286](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A286/paper.md) and the interior-ball comparison of [companion note PC-ESP-01-A300](../../articles/PC-ESP-01-A300/paper.md). The latter uses the notation $G_s(a)$ for a normal upper quadrant at correlation $s=\rho^2$ and equal marginal upper masses $a$. The rank-one proof starts with these two inputs. It does not require an assumption of optimality among general symmetric sets.

## Tail integrals and duality

For an integrable variable $X$ use

$$
 C_X(t)=\mathbb E(X-t)_+,\qquad
 \mathcal T_a(X)=\inf_t\{a t+C_X(t)\}\qquad (0<a<1).
$$

For the continuous laws with strictly increasing distribution on the interior of their interval support used below, the minimizer is the unique upper $a$-quantile $s$. Then $\mathcal T_a(X)=\mathbb E[X1_{\{X>s\}}]$. This is the maximum integral over events of probability $a$, with unique maximizing event up to null sets, by $(X-s)1_E\le(X-s)_+$. In particular $\mathcal T_a$ is Lipschitz for the $L^1$ distance of coupled variables. For centered $X$, $\mathcal T_a(X)=\mathcal T_{1-a}(-X)$.

Let $G_p$ denote a unit-rate gamma variable of shape $p>0$, with density $y^{p-1}e^{-y}/\Gamma(p)$ on $y>0$. All gamma summands in a sum are independent. Write $x_p(a)$ for its upper $a$-quantile. Integration by parts gives

$$
 T_p(a)=\mathcal T_a((G_p-p)/\sqrt p)
       =\frac{x_p(a)^p e^{-x_p(a)}}{\sqrt p\,\Gamma(p)} .
$$

## Differentiating the shape

Fix $0<a<1$. The distribution and quantile are smooth in positive shape, by dominated differentiation locally and a positive density at the quantile. Let $C(p,x)=\mathbb E(G_p-x)_+$ and $x=x_p(a)$. In

$$
 \sqrt p\,T_p(a)=C(p,x)+a(x-p)
$$

the derivatives of $x$ cancel. By adding an independent $G_h$ and taking $h\downarrow0$,

$$
 \begin{aligned}
 C_p(p,x)&=\int_0^\infty [C(p,x-t)-C(p,x)]e^{-t}\,dt/t\\
 &=a+\int_0^x f_p^0(x-y)L(y)\,dy,\qquad
 L(y)=\int_y^\infty(t-y)e^{-t}\,dt/t,
 \end{aligned}
$$

where $f_p^0$ is the gamma density. The difference lies in $[0,t]$ and $h\Gamma(h)\to1$, giving domination. The second line separates the two sides of the threshold. By parts and substitution,

$$
 \ell(y)=e^y L(y)=\int_0^\infty \frac{e^{-sy}}{(1+s)^2}\,ds
       =\mathbb E\frac{U}{U+y},\qquad U\sim G_1.
$$

Indeed $L(y)=\int_0^1 e^{-y/v}\,dv$ and $\mathbb E[Ue^{-sU}]=(1+s)^{-2}$. Dividing by $x f_p^0(x)$, with $W\sim{\rm Beta}(1,p)$, gives

$$
 \partial_p\log T_p(a)=\frac{G(p,x)-1/2}{p},
 \qquad G(p,x)=\mathbb E\ell(xW).
$$

At fixed $p$ this log derivative increases strictly with $a$ from $-1/(2p)$ to $1/(2p)$. Consequently for $p<q$ the log ratio $\log(T_q/T_p)$ increases strictly, with opposite signs at the two limits by integration. There is a unique intersection.

Write $x_*(p)$ for the solution of $G(p,x)=1/2$, and $a_*(p)=\Pr(G_p>x_*(p))$. Both are smooth by $G_x<0$ and differentiation under the beta density. Define $\psi=\Gamma'/\Gamma$ and

$$
 \delta(p)=\log p-\psi(p)-1/(2p).
$$

The recurrence $\psi(p+1)=\psi(p)+1/p$ gives

$$
 \delta(p)-\delta(p+1)
 =\frac1{2p}+\frac1{2(p+1)}-\log(1+1/p)
 =\int_0^1\frac{t(1-t)}{(p+t)^3}\,dt.
$$

The last equality is integration by parts twice. Log convexity of $\Gamma$ bounds $\psi(p)$ between $\log(p-1)$ and $\log p$ for $p>1$. Summing and comparing a decreasing series with an integral yields $\delta(p)>1/[12(p+1)^2]$. At a volume where $x_p(a)=p$, the explicit log derivative of $T_p$ is $\delta(p)$, so $x_*(p)>p$.

## A uniform threshold bound

We show

$$
                 0<x_*(p)-p<5/8\qquad (p>0).
$$

For $p\ge100$ put $r=1/p$, $c=5/8$, $S\sim G_1$ and $W=1-e^{-S/p}$. Then $A=(p+c)W=(1+cr)S\int_0^1e^{-rSv}\,dv$. For $Q(r)=\mathbb E\ell(A)$,

$$
 Q(0)=1/2,\qquad Q'(0)=1/12-c/6=-1/48.
$$

The first uses exchangeability of two exponentials. The second uses $\mathbb E[S^j\ell'(S)]=-j!/((j+1)(j+2))$ from the integral for $\ell$. Set $Z=1+S/100$ and $H=1.01$. Directly,

$$
 A\ge S/Z,\quad |A_r|\le S\max(c,HS/2),\quad
 |A_{rr}|\le S\max(cS,HS^2/3).
$$

Indeed $1-e^{-v}\ge v/(1+v)$ and each derivative is a difference of two nonnegative terms. Since $|y\ell'(y)|\le1/e<0.37$ and $|y^2\ell''(y)|\le4/e^2<0.55$, the derivatives are integrably dominated and

$$
 |Q''|\le0.55\mathbb E[Z^2(c^2+H^2S^2/4)]
     +0.37\mathbb E[Z(cS+HS^2/3)]<1.2
$$

by $\mathbb E S^j=j!$. Thus $Q(r)<1/2$ on $0<r\le1/100$.

For $0<p\le100$ we give a finite integer proof. In the representation by $S$, $W$ decreases with $p$, so $x_*(p)$ increases. For consecutive grid points $l<b$ it suffices to prove $G(b,l+5/8)<1/2$. Use steps $1/100$ from $0$ to $1$, then $1/20$ to $100$. The program **shape-bound.py** in the code directory checks exactly these 2080 inequalities as follows.

For $y>0$,

$$
 \ell(y)=1+\sum_{k\ge1}\frac{y^k}{(k-1)!}
                      (\gamma+\log y-H_{k-1}),
$$

where $\gamma=-\Gamma'(1)$ and $H_j=\sum_{i=1}^j1/i$. Indeed $\ell=1-ye^y\int_y^\infty e^{-s}\,ds/s$ and integration by parts in $\Gamma'(1)$ gives the constant in the small-$y$ expansion. Substitution into $y\ell'=(1+y)\ell-1$ verifies the series, since the homogeneous solution is a multiple of $ye^y$ and the difference is $o(y)$. The series converges absolutely with an integrable majorant for $0<y\le101$ by factorial decay, separating the term $y|\log y|$. Using $\mathbb E W^k=k!/(p+1)_k$ and its derivative in $k$ gives, with rising factorials,

$$
 1-G(p,x)=\sum_{k\ge1}\frac{x^k}{(p+1)_k}
       \left[k(\psi(p+k+1)-\log x)-1\right].
$$

Here the moment derivative multiplies the moment by $\psi(k+1)-\psi(p+k+1)$ and $\psi(k+1)=H_k-\gamma$. For $z>1/2$ we have $\psi(z)>\log(z-1/2)$ by summing $\log((z+1/2)/(z-1/2))>1/z$ along the recurrence to infinity. With $x=l+5/8$ and $p=b$ all terms after 400 are therefore positive.

Use the lower bound

$$
 \psi(p+2)-\log x>
 \log\frac{p+1000-1/2}{x}-\sum_{j=2}^{999}\frac1{p+j}.
$$

Reduce the log argument by powers of two to $u\in[1,2]$ and use the first 25 positive terms of $2\sum_{j\ge0}z^{2j+1}/(2j+1)$ with $z=(u-1)/(u+1)$, also for $\log 2$. Work in units of $10^{-25}$, rounding down positive log terms and rounding up subtracted reciprocals. Propagate the digamma lower bound by downward-rounded additions. Enclose each positive weight by both rounding directions, using the upper endpoint when its bracket lower bound is negative. The resulting lower sum minus $1/2$ exceeds $10^{-4}$ on every interval. This proves the threshold bound.

## The critical volume increases at every positive shape

Put $x=x_*(p)=p+c$, $A=xW$, $m(y)=-y\ell'(y)$ and $M=\mathbb E m(A)$. The function $m$ is positive and vanishes at both ends by the formula with $U$. At an interior maximum,

$$
 m=1-(1+y)\ell,\qquad 0=ym'=(1+y)m-y\ell,
 \qquad m=\frac{y}{1+3y+y^2}\le1/5 .
$$

Thus $M\le1/5$. Integrating the derivative of $w(1-w)^p\ell(xw)$ gives

$$
 \mathbb E[(1-W)m(A)]=\mathbb E[(1-(p+1)W)\ell(A)].
$$

Since $\mathbb E\ell(A)=1/2$ and $x\mathbb E[W\ell(A)]=1/2-M$,

$$
 \mathbb E[W m(A)]=(1-c)(1/2-M)/x .
$$

Along the root differentiate using $W=1-e^{-S/p}$. The logarithmic derivative of $W$ is $-h(S/p)/p$ where $h(t)=t/(e^t-1)$. The bounds $m\le1/5$ and $0<h<1$ give domination. Also $h(t)\le(1+e^{-t})/2$ by $\sinh t\ge t$. Hence

$$
 \frac{p x_*'(p)}x
 =\frac{\mathbb E[m(A) h(S/p)]}{M}
 \le1-\frac{(1-c)(1/2-M)}{2xM}
 \le1-\frac{3(1-c)}{4(p+c)} .
$$

At the same point differentiate $T_p(a)$ with $a$ held fixed at $a_*(p)$. The zero derivative gives

$$
 \frac p x\left.\partial_p x_p(a)\right|_{a=a_*(p)}
 =\frac p c\left[\log(1+c/p)+\delta(p)\right].
$$

The right side minus the preceding upper bound decreases with $c$. Evaluate at $c=5/8$, replace $\delta(p)$ by its recurrence and bound $\delta(p+1)>1/[12(p+2)^2]$. The log terms combine into $\log v$ with $v=(p+c)/(p+1)<1$. Using $\log v\ge(v-1/v)/2$ gives the lower bound

$$
 \frac{(7p+10)(7p^2+7p+30)}
 {60(p+1)(p+2)^2(8p+5)}>0 .
$$

As $\partial_a x_p<0$, differentiating $x_p(a_*(p))=x_*(p)$ now gives $a_*'(p)>0$. At zero shape the volume tends to zero since $\Pr(G_p>p)\le\mathbb E\sqrt{G_p}/\sqrt p=O(\sqrt p)$. At infinite shape the standardized threshold tends to zero, and the gamma central limit theorem gives the limit $1/2$.

## Consequences for a grid of ranks

For $a<1/2$ the score $T_p(a)$ increases strictly up to the unique $p$ satisfying $a_*(p)=a$, then decreases strictly. For $a\ge1/2$ it increases strictly throughout. On any increasing grid $0<p_1<p_2<\cdots\to\infty$ the unique crossing $\tau_k$ of $T_{p_k}$ and $T_{p_{k+1}}$ therefore satisfies

$$
 a_*(p_k)<\tau_k<a_*(p_{k+1}).
$$

Indeed compare the two scores at each endpoint by integrating the shape derivative. Thus $\tau_k$ increases strictly to $1/2$. With $\tau_0=0$, rank $k$ alone maximizes on $(\tau_{k-1},\tau_k)$, and exactly $k,k+1$ maximize at $\tau_k$. On a finite grid the last rank continues to maximize above the last switch. These conclusions use no classification of general Gaussian sets.

In the next calculations take the shape grid $p_k=k/2$. The ranks refer here to the maximization of the quadratic score $T_{k/2}$ over that grid.

## Integer checks and the first ten switches

Run **python shape-bound.py** for the uniform threshold bound. Separately **node 157A-verify.cjs** certifies the following strict brackets. Multiply the displayed integers by $10^{-8}$.

$$
 \begin{array}{r|rr@{\qquad}r|rr}
 k&\text{lower}&\text{upper}&k&\text{lower}&\text{upper}\\ \hline
 1&17498466&17498467&6&32302113&32302114\\
 2&23227445&23227446&7&33433488&33433489\\
 3&26707109&26707110&8&34372942&34372943\\
 4&29113082&29113083&9&35169139&35169140\\
 5&30903445&30903446&10&35855079&35855080
 \end{array}
$$

For example, the unique optimal ranks at $0.17,0.18,0.24$ are $1,2,3$ respectively. The script also checks increasing volumes $b_k=\Pr(G_{k/2}>(k+1)/2)<1/2$ for $1\le k\le1100$ and all 2198 comparisons of rank $k$ with its available neighbors at $b_k$. For $j=k\pm1$ set $p=j/2$, $y=(j+1)/2+5(j-k)/(12k)$ and $a'=\Pr(G_p>y)$. The threshold formula gives

$$
 T_p(b_k)\le T_p(a')+(b_k-a')(y-p)/\sqrt p .
$$

The exact score of rank $k$ strictly exceeds these upper bounds. The adjacent checks provide a separate finite test of the ordering.

Write $U=e^{-y}y^p/\Gamma(p+1)$. Integration by parts or expansion of the lower incomplete gamma integral gives

$$
 T_p(a')=\sqrt p\,U,\qquad
 1-a'=U\sum_{l\ge0} y^l/(p+1)_l .
$$

When all subsequent ratios are below $1/2$, the last included term bounds the remainder. The program uses outward rounding in units of $10^{-36}$, Machin's identity with alternating arctangent bounds for $\pi$, and integer square root bounds. It combines $j$ factors of $e^{-y/j}$ with the gamma recurrence to avoid rounding a tiny exponential to zero. It brackets the quantiles by bisection for both ranks at each proposed switch endpoint and requires strict separation of scores. Use the code directory for both commands.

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

## Uniform separation of the two upper quantiles

Now $q=k/2$ with integer $k\ge2$, and $a\le\tau_1$. The finite tail test below verifies $\Pr(G_{1/2}>9/10)>7/40>\tau_1$, so $u>2/5$. We prove

$$
                  v^2>u(K+v),\qquad v>u .
$$

Let $w(u)=u/2+\sqrt{Ku+u^2/4}$. Thus $w^2=u(K+w)$, $w>u$. It suffices to prove for $u\ge2/5$

$$
 A_q(u):=\Pr(G_q>q+w(u))>A_0(u):=\Pr(G_{1/2}>1/2+u).
$$

On $[2/5,1]$ split into 48 intervals $[b,c]$ of length $1/80$. Both functions decrease. For $2\le k\le199$, compare $A_q(c)>A_0(b)$ in all 9504 cases. For $q\ge100$ we have $w(c)/\sqrt q\le\sqrt c+c/20$ since $K+c/4\le q$. The standardized gamma density on $0\le z\le14/5$ is at least

$$
 \frac{q^{q-1/2}e^{-q}}{\Gamma(q)}
          \frac{e^{-z^2/2}}{1+z/\sqrt q}>\tfrac34\varphi(z)
$$

by $\log(1+t)\ge t-t^2/2$. The increasing prefactor at four is $128e^{-4}/6>(39/40)/\sqrt{2\pi}$ and the denominator is at most $1.28$. Thus test the remaining 48 inequalities

$$
           \tfrac34\int_{\sqrt c+c/20}^{14/5}\varphi(z)\,dz>A_0(b).
$$

Run **node 157Q-tail.cjs** in the code directory. It uses the positive gamma series and directed integer operations described above, with $\Pr(Z>z)=\Pr(G_{1/2}>z^2/2)/2$ for a standard normal $Z$ and $z>0$. The program checks the two constants and verifies that every lower endpoint minus the corresponding upper endpoint exceeds $1/500$.

For $u\ge1$ set $z=K+w$, $h=K/z$. Then $u=z(1-h)^2$, $du/dz=1-h^2$. Since $q+w=1/2+z$, the logarithmic derivative in $u$ of the positive density ratio $(-A_q')/(-A_0')$ is

$$
 L=1+\frac1{1+2u}
   -\frac{u+1-h}{(u+(1-h)^2/2)(1+h)}
   -\frac{2h^2}{u(1+h)^2}.
$$

The last term comes from the Jacobian $dz/du$. With $T=h/(1-h)>0$ and $R=u-1$, multiply by $(1+2u)[1+2u(1+T)^2]u(1+2T)^2$. The polynomial in rows $1,R,R^2,R^3$ and columns $T,T^2,T^3,T^4$ has coefficient matrix

$$
 \begin{pmatrix}10&18&18&8\\24&66&68&28\\18&62&70&28\\4&16&20&8\end{pmatrix}.
$$

It is strictly positive. The tail ratio is the weighted average of this increasing density ratio above $u$, with weight $-A_0'$, so it increases too. At one it is already greater than one. This proves the quantile separation.

## A polynomial controlling the derivative ratio

Let $\lambda=B/(K+B)$ and $C=(v^2-u^2)/(2(y-x))$. The separation gives

$$
 0<\lambda<1,\qquad C>u/2,\qquad
 C=\lambda u+\frac{K\lambda^2}{2(1-\lambda)}
       \ge\lambda u+\frac{\lambda^2}{4(1-\lambda)}.
$$

In the differential system take $H=1-\lambda t^2$, $G=C-\lambda t$, $g=G/H$. Then $N_p-N_q=2(y-x)H>0$ and $P_q-P_p=(N_p-N_q)g$. For $U_0=W_p+g$ and $V_0=W_q-W_p$,

$$
 \begin{aligned}
 U_0'+(W_p-g+N_p/M)U_0&=D/M,\\
 V_0'+(W_p+W_q+N_q/M)V_0&=(N_p-N_q)U_0/M,\\
 D&=P_p+N_p g+M(g'-g^2).
 \end{aligned}
$$

We prove $D$ is negative throughout or changes once from negative to positive. Expand

$$
 f(t)=H^2D=P_p H^2+N_p GH+M(-\lambda H+2\lambda tG-G^2).
$$

Let $d_i$ be the coefficients of $(1+Z)^6 f(Z/(1+Z))$. Then

$$
 d_0=x(x-1-2C)<0,\qquad d_1/6=d_0+(C+x\lambda-u)/3<0.
$$

The last expression decreases in $C$ and at $C=u/2$ is at most $-x/2+(x-u/2)/3$. The final coefficient satisfies

$$
             d_6/(1-\lambda)=(1-\lambda)(u-1)^2+3(\lambda-C).
$$

The certificate below proves for $i=2,3,4,5$ that $d_i\le0$ or $d_{i+1}>0$. Thus after ignoring zeros there is at most one change of sign, from negative to positive. Descartes' rule gives at most one positive root counted with multiplicity. Positive $Z$ corresponds exactly to $0<t<1$.

## Two exact certificates

Use $r=1/u\in[0,5/2]$, $h=u/C\in[0,2]$ and $\lambda\in[0,1]$. Multiplying the last quantile constraint by $4(1-\lambda)/C$ gives

$$
             E=4(1-\lambda)(1-\lambda h)-\lambda^2 rh\ge0 .
$$

Form $d_i/C^2$ for $2\le i\le5$, $d_6/[(1-\lambda)C^2]$ and $E$. With $1/C=rh$, $x/C=h+rh/2$, each has degree at most two separately in each variable, directly from $f$ and the factored last coefficient. The latter polynomial extends to the boundary, and $1-\lambda>0$ for actual parameters.

Run **node 157Q-verify.cjs**. The program scales the first five polynomials by 256 and $E$ by 16. It evaluates them on the 27 combinations of endpoints and midpoints. In each coordinate the three values $a,b,c$ become twice the quadratic Bernstein coefficients $(2a,4b-a-c,2c)$. The basis is nonnegative with sum one, so coefficient signs bound all values in a box. Discard a box only if every coefficient of $E$ is strictly negative, or accept it if each consecutive pair has all first coefficients nonpositive or all second coefficients strictly positive. Otherwise bisect cyclically. Each coefficient line gives children scaled by four,

$$
             (4a,2a+2b,a+2b+c),\qquad (a+2b+c,2b+2c,4c).
$$

The complete tree has 1093 nodes and 547 leaves with depth at most 20. Strict infeasibility keeps the boundary $K=1/2$ in scope.

For a second calculation run **python rank-one-cross.py**. It evaluates the log derivative directly with $du/dz=1-h^2$ on $R=0,1,2,3$ and $T=0,1,2,3,4$. After clearing denominators the degrees are at most three and four respectively, so these 20 points determine the polynomial including its zero constant column. For the sextic it samples the scaled differential expression at $Z=0,\ldots,6$ and reconstructs powers by Newton differences at each of the 27 parameter nodes. It checks both initial coefficients and the factored last coefficient, then uses three children per split with the quadratic blossom evaluated at the subinterval endpoints. The independent subdivision terminates at 687 leaves and maximum depth 13.

## At the critical endpoint

The positive integrating factors in the two equations for $U_0,V_0$ are asymptotic at one to positive multiples of $(1-t)^{p+1}$ and $(1-t)^{q+1}$ since $N_r(1)=-2(1+r)$. Both unknowns are bounded there. Each equation $Y'+bY=l$ thus yields $Y(t)=-I(t)^{-1}\int_t^1 I(r)l(r)\,dr$, $I'=bI$. Accumulating a positive-weight tail integral of $D$ gives $U_0$ at most the signs positive then negative as $t$ increases. A second integration gives $V_0$ at most negative then positive, allowing one-sign cases. Neither can vanish on an open interval by $d_0<0$. Hence $R_q/R_p$ has at most one decreasing stretch followed by an increasing stretch.

At $t=1$ the ratio is $T_q(a)^2/T_p(a)^2\le1$ by the grid theorem, with equality only for $q=1$ at $a=\tau_1$. There $0<u<v<1$ since $v=-\log\tau_1-1<1$. Evaluating the differential equation at one gives $W_r(1)=-(u_r-1)^2/[2(1+r)]$, so $V_0(1)>0$. In both cases the ratio is strictly below one just left of one, giving the strict derivative comparison for small positive $s$.

The derivative ratio must exceed one somewhere. Indeed $F_r(0)=a^2$ and $F_r(1-)=a$ at each shape by independence and convergence in probability of the difference to zero. Otherwise the strict comparison near $s=0$ would contradict equal total increments. The shape of the derivative ratio therefore gives exactly one interior crossing from above to below one in increasing $t$. Returning to $s$, $F_q'-F_p'$ is first negative and then positive. Integrating from both endpoints proves

$$
                      F_q(s)<F_{1/2}(s)\qquad (0<s<1).
$$

Letting $q\to\infty$ along the half-integer ranks gives $F_{1/2}(s)\ge G_s(a)$ by the joint central limit theorem for the squared coordinates. The interior comparison proved above places every corresponding interior strictly below this normal limit, including rank one. Thus in the cylinder family only the rank-one exterior and its rotations maximize in the stated range. Complementation changes both scores by the same volume-dependent constant.

If $a>\tau_1$ up to one half, the grid comparison gives $T_1(a)>T_{1/2}(a)$. For $p=1/2$ the density $f$ is strictly decreasing. The difference $D(a)=T_p(a)-T_p(1-a)$ vanishes at zero by continuity and at one half. Its derivative is $[x_p(a)+x_p(1-a)-2p]/\sqrt p$, and its second derivative is $[1/f(x_p(1-a))-1/f(x_p(a))]/\sqrt p<0$ below one half. Thus the rank-one interior, whose derivative in $s$ at independence is $T_p(1-a)^2$, cannot improve on the exterior at first order. Rank two strictly beats both for all sufficiently small positive $s$, proving sharpness.

## Further reproduction details

Run **node 157M-verify.cjs** and **node 157O-verify.cjs** in the code directory for the gamma median bounds used in the comparison, differential coefficients, quartic, density ratio and the finite coefficient tests. The all-index inequality is proved directly. The scripts do not prove the cited median theorems.

All commands for the shape grid and the two sign computations occur with the respective proofs. A separate direct argument on a much smaller volume range is given in [companion note PC-ESP-01-A301](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A301/paper.md).

## Attribution within the study

**A300 and A302.** For $0<a\le \tau_1$, the interior-ball comparison excludes interior cylinders of every rank from the maximizers. A302 also orders the rank-one exterior up to the first quadratic switch within the cylinder family.

## Related material

These articles in the same volume share arguments or background with this study.

- [A301 · Rank-one cylinders at very small volume uniformly in correlation](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A301/paper.md)
