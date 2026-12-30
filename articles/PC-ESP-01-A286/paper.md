# Optimal gamma shapes and successive changes of rank in a Gaussian quadratic functional

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A286

We prove that the standardized gamma upper integral at a fixed volume below one half is strictly unimodal in positive shape. This gives successive optimal ranks on any unbounded increasing grid. The proof uses one finite integer bound. For Gaussian quadratic moments we include the reduction to cylinders, a finite rank bound and certified brackets for ten changes of rank.

## Problem and result

Let $\gamma_n$ be standard Gaussian probability on $\mathbb R^n$ and $B_{k,a}$ the origin-centered ball of $\gamma_k$-measure $a$. For measurable $E$ use

$$
 \mathcal W(E)=\left\|\int_E(xx^\top-I)\,d\gamma_n\right\|_{\rm F}^2 .
$$

[Heilman, Question 1](https://arxiv.org/pdf/1511.00382#page=7) asks for a comparison with balls and their complements, allowing all dimensions, for symmetric sets and a sum of squared diagonal entries. See also [the journal version](https://doi.org/10.1007/s10959-020-01031-y). The question is about a quadratic functional. Heilman's counterexamples to a general same-dimensional comparison at nonzero correlation are discussed in [the original paper](https://arxiv.org/pdf/1511.00382#page=5).

For $a\in(0,1/2)$ the maximizing rank for the smaller side of a set is $k$ between two successive switch volumes $\tau_{k-1}$ and $\tau_k$. At $\tau_k$ both $k$ and $k+1$ occur. Each rank occurs on an open interval, and the switch volumes increase to $1/2$. The optimal value is $2T_{k/2}(a)^2$. The continuous shape proof below is independent of the set classification. The classification used to interpret it is included from [companion note PC-ESP-01-A290](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A290/paper.md). No conclusion about positive correlation is needed.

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

The exact score of rank $k$ strictly exceeds these upper bounds. At $b_{320}$ the rank bound is already below 1100. The adjacent checks provide a separate finite test of the ordering.

Write $U=e^{-y}y^p/\Gamma(p+1)$. Integration by parts or expansion of the lower incomplete gamma integral gives

$$
 T_p(a')=\sqrt p\,U,\qquad
 1-a'=U\sum_{l\ge0} y^l/(p+1)_l .
$$

When all subsequent ratios are below $1/2$, the last included term bounds the remainder. The supplementary integer check in the article directory also uses $\psi(z)>\log z-1/(2z)-1/(12z^2)$ for $z>0$. To see this, compare the integral for $\delta(z)-\delta(z+1)$ with one sixth of the integral of $(z+t)^{-3}$ over $[0,1]$. Pair $t$ with $1-t$ on the first half of the interval. The sum of the paired inverse cubes decreases strictly, while $t(1-t)$ increases. The integral of their product is strictly below the product of their averages times the interval length, by integrating the two-point difference inequality. Summing in $z,z+1,\ldots$ gives $\delta(z)<1/(12z^2)$. The supplementary decimal bisections are diagnostics. The strict switch brackets use the integer intervals below.

The program uses outward rounding in units of $10^{-36}$, Machin's identity with alternating arctangent bounds for $\pi$, and integer square root bounds. It combines $j$ factors of $e^{-y/j}$ with the gamma recurrence to avoid rounding a tiny exponential to zero. It brackets the quantiles by bisection for both ranks at each proposed switch endpoint and requires strict separation of scores. Use the code directory for both commands.

## Reduction from arbitrary measurable sets

For completeness we give the argument that justifies selecting these ranks for the matrix functional.

For standard Gaussian probability $\gamma_n$ let

$$
 C_E=\int_E(xx^\top-I)\,d\gamma_n,\qquad \mathcal W(E)=\|C_E\|_{\rm F}^2.
$$

By Frobenius duality, diagonalization and rotation invariance,

$$
 \sup_{\gamma_n(E)=a}\sqrt{\mathcal W(E)}
 =\sqrt2\max_{\sum_i\lambda_i^2/2=1}
       \mathcal T_a\left(\sum_{i=1}^n\lambda_i(Y_i-1/2)\right),
 \qquad Y_i=x_i^2/2\sim G_{1/2}.
$$

Indeed multiply the eigenvalues of a unit Frobenius matrix by $\sqrt2$ to obtain the coefficients. The coefficient maximum exists by continuity and compactness. At equality the test matrix is $C_E/\|C_E\|_{\rm F}$ and the set is its upper quantile event. The optimum is positive, as seen from any rank-one upper event. For the sum of squared diagonal entries in fixed coordinates, equality additionally requires $C_E$ to be diagonal there.

## At most two distinct active coefficients

Two related arguments concern different optimization problems. [Székely and Bakirov](https://link.springer.com/content/pdf/10.1007/s00440-003-0262-6.pdf#page=9) analyze tail probabilities of nonnegative Gaussian quadratic forms at fixed mean. [Yu, Lemma 6](https://arxiv.org/pdf/1607.02689#page=13) proves a mode and curvature result for mixtures of gamma densities with two added exponentials. We give the details for an integrated upper tail with fixed variance and allow both signs.

We prove the coefficient reduction for independent copies of $G_\alpha$ for any common shape $\alpha>0$, with $\sum\alpha\lambda_i^2=1$. At a maximum omit zeros and combine equal nonzero coefficients. Write

$$
 X=\sum_{i=1}^m u_i(V_i-p_i),\quad V_i\sim G_{p_i},\quad
 \sum_i p_i u_i^2=1,\qquad F=\mathcal T_a(X)>0,
$$

where $p_i$ is $\alpha$ times the group size and the $u_i$ are distinct and nonzero. Write $s$ for the upper quantile. Under small changes of the coefficients the quantile converges to $s$ by weak convergence and strict increase there. Squeezing the difference of the two optimal integrals by using each old and new event in the other problem gives the derivative. Lagrange multipliers and homogeneity yield

$$
 \mathbb E[(V_i-p_i)1_{\{X>s\}}]=F p_i u_i .
$$

Write $g$ for the density and add a subscript $i$ to indicate convolution with an independent $u_i G_1$. This increases a shape by one while leaving the centering constant unchanged. Subscripts may repeat. Each singly enlarged density is bounded and continuous, by convolution of an $L^1$ density with a bounded one. Gamma integration by parts gives

$$
 \mathbb E[(V_i-p_i)\phi(X)]=u_i\mathbb E[V_i\phi'(X)] .
$$

Multiplication by $V_i$ raises the shape by one and supplies $p_i$. Smooth approximation to the step therefore gives $g_i(s)=F$. The distributional derivative of the scaled exponential kernel yields

$$
 (1+u_i\partial)g_{I i}=g_I,\qquad
 g_{I i j}=\frac{u_i g_{I i}-u_j g_{I j}}{u_i-u_j}\quad(i\ne j).
$$

The formulas hold for negative scales as well. By induction $g_I(s)=F$ for each nonempty set of distinct indices. Moreover $g_I'(s)=0$ for at least two such indices, and $g_I''(s)=0$ for at least three. These are classical derivatives by the identities between continuous functions.

**Curvature of a convolution.** A translated, scaled, possibly reflected gamma density of shape greater than one is bounded and continuous with integrable weak derivative and strictly decreasing logarithmic derivative inside its support. The same properties hold for a nondegenerate Gaussian. For $h=A*B$ evaluate at an interior point $x$ under conditional density $A(y)B(x-y)/h(x)$. From $h'=A'*B=A*B'$ and $h''=A'*B'$,

$$
 (\log h)''(x)=
 \operatorname{Cov}_x\big((\log A)'(y),(\log B)'(x-y)\big).
$$

For two factors this holds almost everywhere. The two functions are strictly oppositely ordered on an interval carrying positive conditional density, so the covariance is strictly negative by the independent-copy formula. Since $h'$ is locally absolutely continuous, the logarithmic derivative is strictly decreasing. For at least three factors take $A$ a single factor and $B$ the convolution of the rest. Now $B'$ is bounded and continuous, and $A'*B'$ is continuous with absolute convergence everywhere. Induction gives strict negativity at every interior point. For two same-sign gamma factors the identity also holds at each interior point. Their endpoints in the convolution integral are separated, and scaling to a fixed interval leaves integrable endpoint powers greater than $-1$. With a Gaussian factor its bounded derivatives suffice.

Apply this to $h=g_{1\ldots m}$. If $m\ge3$, the identities $h(s)=F$, $h'(s)=h''(s)=0$ contradict pointwise negative logarithmic curvature. For $m=2$ the point $s$ is the unique mode of $g_{12}$.

## Excluding two same-sign groups

By sign reversal and complementation consider $u>v>0$ with group shapes $p,q$ and arbitrary $0<a<1$. Use subscripts $u,v$ for the two enlargements and write $h=g_{uv}$. For a linear coefficient perturbation $X+\varepsilon U$ on the active coordinates,

$$
 \left.\frac{d^2}{d\varepsilon^2}\right|_0\mathcal T_a(X+\varepsilon U)
 =g(s)\operatorname{Var}(U\mid X=s).
$$

Indeed the positive scaled gamma coordinates can be changed to their sum and proportions. On compact interior intervals of the sum, the densities and required derivatives are dominated on the fixed simplex by a constant times its integrable Dirichlet weight. Equivalently condition on the original proportions and solve the perturbed linear threshold for the sum, whose coefficient stays bounded away from zero. Differentiation of the probability constraint gives quantile derivative $\mathbb E[U\mid X=s]$, and differentiating the optimal integral's first derivative gives the variance formula. At a variance-one tangent perturbation, division by $\sqrt{1+\varepsilon^2}$ forces this second derivative to be at most $F$.

If at least two coordinates have scale $v$, choose $U=\sum b_j(Y_j-\alpha)$ on those coordinates with $\sum b_j=0$ and $\sum\alpha b_j^2=1$. Given the group's sum $V$, the proportions $\theta_j=Y_j/V$ have second moments $(\alpha^2+\alpha\delta_{ij})/[q(q+1)]$. Thus the conditional mean is zero and second moment $V^2/[q(q+1)]$, giving second derivative $g_{vv}(s)$. Yet the kernel identities give

$$
 g_{vv}=(u/v)h+(1-u/v)(h*\operatorname{Law}(vG_1)).
$$

At the unique mode $s$ the convolution is strictly smaller than $h(s)=F$, so $g_{vv}(s)>F$, a contradiction. Consequently $q=\alpha$ and $p\ge q$.

Write $B=pu+qv$, $S=s+B$ and $[U]=g(s)\mathbb E[U\mid X=s]$. The enlarged shapes give $[V_1]=pF$, $[V_2]=qF$, $[V_1 V_2]=pqF$ and $Sg(s)=BF$. On $uV_1+vV_2=S$ it follows that

$$
 [V_1^2]=p(p+s/u)F,\qquad [V_2^2]=q(q+s/v)F .
$$

For $U=b_1(V_1-p)+b_2(V_2-q)$ the second derivative is therefore

$$
 Fs\left[\frac{p b_1^2}{u}+\frac{q b_2^2}{v}
                 -\frac{(p b_1+q b_2)^2}{B}\right].
$$

The bracket has null vector $(u,v)$ in the inner product with weights $p,q$. Its value on a unit tangent is its trace $1/u+1/v-(p+q)/B=1/(uvB)$ since $pu^2+qv^2=1$. Hence a maximum requires $s\le uvB$.

## A strict inequality for the mode

Set $x=v/u\in(0,1)$, $A=p+qx$, $V=p+qx^2$. If $M(x)$ is the mode of $G_{p+1}+xG_{q+1}$ then $u=1/\sqrt V$ and $s=u(M-A)$, so the necessary condition reads $M-A\le x A/V$. We prove the strict opposite for every $p\ge q>0$.

The density at $y>0$ is proportional to

$$
 y^{p+q+1}e^{-y}\int_0^1 w^q(1-w)^p e^{-(1/x-1)yw}\,dw .
$$

Write $\mu(k)$ for the mean of $w$ under the integral weight with exponential $e^{-kw}$, and $H(k)=p+q+1-k\mu(k)$. The logarithmic derivative is $(H((1/x-1)y)-y)/y$, so $M=H((1/x-1)M)$. The strict negative curvature at the mode proves smooth dependence. Integrating the derivative of $w^{q+1}(1-w)^{p+1}e^{-kw}$ and using $\mu'=-\operatorname{Var}(w)$ gives $H'=(k+H)\mu-(q+1)$. At the mode, with $T=M-A$,

$$
 H'=\frac{x-T}{1-x},\quad
 1-(1/x-1)H'=T/x>0,\quad
 M'=\frac{M(T-x)}{x(1-x)T}.
$$

The sign follows from the mode curvature. At any interior zero of $D(x)=T-xA/V$, substitution gives

$$
 D'(x)=A(qx^2-p)/V^2<0.
$$

At $x=1$, $D(1)=0$ and $\mu(0)=(q+1)/(p+q+2)$ gives

$$
 M'(1)=\frac{(p+q+1)(q+1)}{p+q+2},\qquad
 D'(1)=\frac{q-p}{(p+q)(p+q+2)}.
$$

For $p>q$ this yields positivity just left of one. All interior crossings would have to go from positive to negative, so $D>0$ throughout. For $p=q$ continuity in the shape gives $D\ge0$ by taking $p\downarrow q$, and the strictly negative derivative at any interior zero excludes equality. This excludes two distinct same-sign groups.

## Pairing quantiles at half volume

For an integrable variable $X$ with continuous strictly increasing quantile function $Q_X$ set, for $0<z<1/2$,

$$
 r=\frac{Q_X(1-z)-Q_X(z)}2,\qquad
 m_X(r)=\frac{Q_X(1-z)+Q_X(z)}2 .
$$

Assume $r$ ranges over $(0,\infty)$ and $m_X$ is strictly increasing to infinity. It is automatically 1-Lipschitz since the upper endpoint increases as the lower decreases, and extends to the median at zero. With $z$ uniform on $(0,1/2)$ and an independent fair sign, $X$ has the law of $m_X(r)\pm r$. The radius has full support in $(0,\infty)$.

**Lemma.** For independent $X,Y$ satisfying these hypotheses,

$$
 \min_y\mathbb E|X+Y-y|>\min_y\mathbb E|X-Y-y|.
$$

Take a median $t$ of $X+Y$. If $t\ge m_X(0)+m_Y(0)$, choose $r_0$ so $b=m_X(r_0)$ and $c=m_Y(r_0)$ sum to $t$. Otherwise choose $b\le m_X(0)$ and $c\le m_Y(0)$ with the same sum. Given independent radii $r,l$ let $A=m_X(r)-b$, $B=m_Y(l)-c$ and

$$
 K(w)=\tfrac12\max(|w|,r+l)+\tfrac12\max(|w|,|r-l|).
$$

Averaging the two signs gives $K(A+B)$ for $|X+Y-t|$ and $K(A-B)$ for $|X-Y-(b-c)|$. For $AB\ge0$ the first is at least the second. If $AB<0$ then $r_0$ exists and separates the radii. Hence $|A\pm B|\le|r-r_0|+|l-r_0|=|r-l|$, giving equality. For large $r=l$ both $A,B>0$ and the second maximum in $K$ gives strict improvement. By continuity and full support this occurs on a set of positive probability. Integrate and minimize on the difference side. This proves the lemma.

**Gamma verification.** Positive scaling and translation preserve the hypotheses. For a gamma density of shape $p$ the left quantile has higher density than the right at equal tails. This is immediate for $p\le1$. For $p>1$ let $m=p-1$. At a common density height, the two points $b<m<c$ satisfy $bc<m^2$ since $\log f(me^w)-\log f(me^{-w})=m(2w-e^w+e^{-w})<0$ for $w>0$. The derivatives of left and right tail probabilities with respect to the height are $b/(m-b)$ and $c/(c-m)$, respectively. The first is smaller by $1/b+1/c>2/m$. Starting at height zero shows the right tail is larger at equal height, in particular the median exceeds the mode. Thus equal tails give the asserted strict order of densities, also when both points are right of the mode. Differentiating the quantile pair proves strict increase of its midpoint. Unbounded growth follows from the finite left endpoint and infinite right endpoint.

For centered $Z$, $\mathcal T_{1/2}(Z)=\tfrac12\min_y\mathbb E|Z-y|$. Consequently for any independent $X=u(G_p-p)$ and $Y=v(G_q-q)$ with $p,q,u,v>0$,

$$
 \mathcal T_{1/2}(X+Y)>\mathcal T_{1/2}(X-Y).
$$

## A gamma law and its reflection

We now compare the tails for all volumes. First take $Y=G_q-q$ and let

$$
 H(t)=C_Y(t)-C_{-Y}(t).
$$

For centered $Z$, $C_Z(-t)=t+C_{-Z}(t)$, so $H$ is odd. Put $f(y)=y^{q-1}e^{-y}/\Gamma(q)$ and $h(y)=yf(y)$ for $y>0$, setting both to zero elsewhere. Gamma integration by parts gives for $t>0$

$$
 D(t)=H(t)-tH'(t)=h(q+t)-h(q-t)>0.
$$

For $t<q$ use $q\log((q+t)/(q-t))>2t$ and otherwise the second term vanishes. Thus

$$
 H(t)=t\int_t^\infty D(y)y^{-2}\,dy>0.
$$

It is continuously differentiable with exponential decay at both ends, and $H'(0)=2\Pr(G_q<q)-1>0$. Indeed the density of $\log(G_q/q)$ is proportional to $\exp(q(w-e^w))$, higher at $-w$ than at $w>0$.

For $t>0$ away from $q$, $H''(t)=f(q+t)-f(q-t)$. When $q\le1$ this is negative on $(0,q)$ and positive thereafter. When $q>1$ the ratio $f(q-t)/f(q+t)$ on $(0,q)$ has logarithmic derivative $2(q-t^2)/(q^2-t^2)$. It rises from one to its maximum at $\sqrt q$ and then drops to zero. Thus the change from negative to positive in $H''$ occurs beyond $\sqrt q$. In all cases $H'$ tends to zero from below at infinity. There is a unique peak $t_m>0$, with strict increase before it and strict decrease after it.

## Logarithmic concavity on the decreasing side

We claim $\log H(e^z)$ is concave for $z\ge\log t_m$. Set $t=e^z$ and $t_0=q$ for $q\le1$, $t_0=\sqrt q$ otherwise. If $t_m<t<t_0$, then $H''<0$ and $H'<0$ give the assertion by differentiation.

For $t\ge t_0$ first prove concavity of $\log D(e^z)$. For $t\ge q$ only $h(q+t)$ occurs, with decreasing logarithmic derivative $-t^2/(q+t)$ in $z$. In the remaining interval $q>1$, $\sqrt q\le t<q$, set

$$
 w=q\log\frac{q+t}{q-t}-2t,\qquad K=\frac{dw}{dz}=\frac{2t^3}{q^2-t^2}.
$$

Now $D(t)=h(q+t)(1-e^{-w})$. The log derivative is $-t^2/(q+t)+K/(e^w-1)$ and

$$
 \frac{d}{dz}\log\frac{K}{e^w-1}
 =\frac{3q^2-t^2}{q^2-t^2}-\frac{K}{1-e^{-w}}.
$$

For $r=t^2/q^2\in(0,1)$ the series comparison

$$
 \frac wt=\sum_{k\ge1}\frac{2r^k}{2k+1}
 <\sum_{k\ge1}\frac{(1-3^{-k})r^k}{k}
 =\log\frac{1-r/3}{1-r}
$$

follows termwise from $3^k\ge2k+1$ by the binomial theorem, strictly for $k\ge2$. Since $t\ge\sqrt q>1$, concavity of $1-e^{-x}$ yields

$$
 1-e^{-w}\le t(1-e^{-w/t})<\frac{2tr}{3-r}
 =\frac{2t^3}{3q^2-t^2}.
$$

Hence the last logarithmic derivative is negative. The extra term $K/(e^w-1)$ tends to zero like $O((q-t)^{q-1})$ as $t\uparrow q$, giving a continuous join. Thus $D(e^z)$ is log concave for $t\ge t_0$.

Finally $H(e^z)=e^z\int_z^\infty e^{-y}D(e^y)\,dy$. For a positive log-concave integrable function $g$ on a right ray, its tail divided by $g(z)$ is $\int_0^\infty g(z+w)/g(z)\,dw$, nonincreasing. Thus the log derivative of its tail is nonincreasing. This proves the claim above $t_0$ and continuous differentiability joins the intervals when necessary. A general positive scale $v$ replaces $H(t)$ by $v H(t/v)$ and preserves all these properties.

## Convolution and a single crossing

Take $X=u(G_p-p)$ independently and $Y=v(G_q-q)$, and use the scaled $H$ and $t_m$. Write $\alpha=1/u$, $k(x)=x^{p-1}e^{-\alpha x}1_{\{x>0\}}$ and $s=t+up$. Then

$$
 C_{X+Y}(t)-C_{X-Y}(t)=\frac{\alpha^p}{\Gamma(p)}L(s),\qquad
 L(s)=\int_0^\infty k(x)H(s-x)\,dx .
$$

This is continuous and integrable with negative sign for $s\le0$. Since $H$ is integrable and odd, $\int L=0$, so $L$ takes positive values.

For $p\ge1$ and $s_2>s_1>0$ the ratio

$$
 \frac{k(s_2-y)}{k(s_1-y)}
 =e^{-\alpha(s_2-s_1)}
 \left(1+\frac{s_2-s_1}{s_1-y}\right)^{p-1}\quad(y<s_1)
$$

is nondecreasing in $y$. With $c$ its value at zero, the integral over $y<s_1$ in $L(s_2)$ is at least $cL(s_1)$ by the sign of $H(y)$. The remaining interval $s_1<y<s_2$ contributes strictly positively.

For $0<p<1$, oddness gives

$$
 \begin{aligned}
 e^{\alpha s}L(s)={}&s^p\int_0^1 H(sx)(1-x)^{p-1}e^{\alpha sx}\,dx\\
 &-\int_0^\infty H(y)(s+y)^{p-1}e^{-\alpha y}\,dy.
 \end{aligned}
$$

For $0<s\le t_m$ the first term strictly increases and the subtracted integral decreases. For $s\ge t_m$ instead use

$$
 \frac{e^{\alpha s}L(s)}{s^p H(s)}
 =\int_0^\infty \frac{H(sx)}{H(s)}
 \left[1_{\{x<1\}}(1-x)^{p-1}e^{\alpha sx}-(1+x)^{p-1}e^{-\alpha sx}\right]dx ,
$$

where the first term is taken as zero outside $x<1$. For $0<x<1$ the bracket is positive and strictly increasing. The ratio is nondecreasing since the numerator increases while $sx\le t_m$, and subsequently by concavity in log coordinates. For $x>1$ the bracket is negative and strictly increasing, and the ratio is nonincreasing by the same concavity. Both integrands therefore increase strictly. The singularity at one is integrable. The two positive normalizations at the joining point preserve signs.

It follows in all cases that the two functions of $t$ cross just once, from negative difference to positive, at $t_*>-up$. Let $U=X+Y$, $V=X-Y$, $a_U=\Pr(U>t_*)$, $a_V=\Pr(V>t_*)$. Both thresholds are interior, so $0<a_U\le a_V<1$ by the derivative $-a_U+a_V\ge0$. Denote the upper quantiles by $b_U(a),b_V(a)$ and let $\Delta(a)=\mathcal T_a(U)-\mathcal T_a(V)$.

For $a<a_U$, evaluate both threshold objectives at $b_U(a)>t_*$ to get $\Delta(a)>0$. For $a>a_V$, use $b_V(a)<t_*$ to get $\Delta(a)<0$. In between,

$$
 \Delta'(a)=b_U(a)-b_V(a)<0
$$

because $b_U(a)<t_*<b_V(a)$ and integration of quantiles gives the derivatives. Thus there is exactly one zero, also when $a_U=a_V$ by simultaneous minimization at $t_*$. The half-volume comparison places the zero strictly above $1/2$. In particular

$$
 \mathcal T_a(X+Y)>\mathcal T_a(X-Y)\qquad (0<a\le1/2).
$$

## Choosing the orientation

For $H_p(x)=x^p e^{-x}/\Gamma(p)$ and $0<h<H_p(p)$ let $x_-<p<x_+$ have height $h$. Then

$$
 x_+-p>p-x_-,\qquad x_+<p^2/x_- .
$$

The first comparison follows from $\log((1+u)/(1-u))>2u$ for $0<u<1$. For the second compare $p e^{\pm v}$ using $e^v-e^{-v}>2v$ for $v>0$. Since the gamma density is $H_p(x)/x$, the derivatives in $h$ of the left and right tail probabilities are $1/(p-x_-)$ and $1/(x_+-p)$, respectively. The left is larger, and both tails start at zero. In particular $\Pr(G_p<p)>1/2$. For $a<1/2$ if the upper quantile lies to the right of $p$, the left tail at equal height exceeds $a$, so the lower quantile has smaller height. Otherwise both quantiles lie on the increasing branch. Thus $T_p(a)>T_p(1-a)$ for $a<1/2$.

## No spare coordinate at half volume

A single active group with equal coefficient and shape $p$ has the standardized gamma law or its reflection. At $a=1/2$ their values coincide. Take the positive orientation $Z=(G_p-p)/\sqrt p$, with density $g$, median $s$ and $x=x_p(1/2)<p$. The explicit expression gives

$$
 F=\mathcal T_{1/2}(Z)=xg(s)/p<g(s).
$$

If a coordinate is unused, take an independent standardized $W=(G_\alpha-\alpha)/\sqrt\alpha$ on it. In an interior neighborhood of $s$, $C_Z''=g$. Consequently

$$
 \mathcal T_{1/2}\left(\frac{Z+\varepsilon W}{\sqrt{1+\varepsilon^2}}\right)
 = F+\tfrac12\varepsilon^2(g(s)-F)+o(\varepsilon^2).
$$

Indeed Taylor expand $\mathbb E C_Z(y-\varepsilon W)$ uniformly near $s$ to second order. When $|\varepsilon W|$ exceeds half the neighborhood width the exponential tail and the Lipschitz bound on $C_Z$ make the error negligible. The same expansion for the bounded tail probability shows the new quantile is $s+O(\varepsilon^2)$ before rescaling. Substituting it into the minimized objective changes only higher orders. Strict increase contradicts maximality.

## Finishing the classification

At a coefficient maximum only one or two groups are possible. Two distinct same-sign groups have been excluded. For $a\le1/2$, two opposite groups can be written $X-Y$ as above. Replacing this by $X+Y$ preserves variance and the number of coordinates and strictly increases the objective. Thus exactly one group remains. The orientation and spare-coordinate arguments give, for every common shape $\alpha>0$,

$$
 \max_{\sum_{i=1}^n\alpha\lambda_i^2=1}
 \mathcal T_a\left(\sum_{i=1}^n\lambda_i(Y_i-\alpha)\right)
 =\max_{1\le k\le n}T_{k\alpha}(a)\qquad (0<a\le1/2).
$$

For $a<1/2$ every maximizer uses $k$ identical positive entries $1/\sqrt{k\alpha}$ and zeros elsewhere, for an optimal $k$. At half volume it uses all entries with a common sign. Conversely each listed choice gives equality by gamma addition. For the Gaussian application $\alpha=1/2$ and a positive group gives the exterior of a round cylinder. The negative sign gives the interior. Duality gives the stated equality classification, and complementation reverses the sign of $C_E$.

## A finite search bound for Gaussian ranks

The upper cutoff on the squared radius agrees with the instability above $k+2$ in [Heilman, Theorem 1.7](https://arxiv.org/pdf/1511.00382#page=7). We derive the required non-strict bound directly on the coefficient sphere.

We apply the grid result at $p_k=k/2$. At a maximizing rank with $k\ge2$ the upper quantile $x=x_{k/2}(a)$ obeys $x\le p+1$, $p=k/2$. Indeed split two of the equal coefficients by a tangent of variance one with opposite entries, then renormalize. As in the variance computation above the second derivative before renormalizing is the density with shape raised twice at the standardized quantile, hence $F x/(p+1)$ since the once-raised density is $F=T_p(a)$. It cannot exceed $F$.

The equal-height comparison $x_+<p^2/x_-$ gives

$$
 \frac1{p-x_-}-\frac1{x_+-p}<\frac1p,\qquad
 2\Pr(G_p\le p)-1<H_p(p)/p
$$

by integration in height. Since the ordinary density decreases on $[p,p+1]$,

$$
 1/2-a<3H_p(p)/(2p)<3/(2\sqrt{\pi k}),
 \qquad k<9/[4\pi(1/2-a)^2].
$$

Here $H_p(p)/\sqrt p$ increases to $1/\sqrt{2\pi}$ by $\delta(p)>0$ and Stirling's formula. The rank bound also holds trivially at $k=1$. At half volume the increasing score tends to $1/\sqrt{2\pi}$ by the gamma central limit theorem and uniform integrability, so the best squared matrix norm is $1/\pi$ without a finite maximizer.

## Reproduction and scope

In the code directory run **node 157-verify.cjs**, **node 157F-verify.cjs** and **node 157G-verify.cjs**. The first checks rational identities including the compressed trace, enlargement kernels and mode derivatives. Its last asymptotic identities are additional checks. The second tests the two-sign average and tail slope comparisons on finite integer grids. The third checks algebra for the reflected law and convolution, including 1200 terms of the power comparison. The series proof for all indices, conditional differentiation, curvature and global sign conclusions are analytic.
