# Gaussian second moments and stability at half volume

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W288 · First edition

Quantile pairing excludes mixed signs at half mass. Fourier estimates give two-sided bounds for the stability deficit in sufficiently large dimensions. The median is the common endpoint for the two orientations.

## Scope of the combined argument

Excluding mixed signs is a fixed-dimensional argument. A supremum across dimensions need not be attained in any particular dimension. The low-correlation bound for $J_\rho(E)=S_\rho(E)-\rho|m(E)|^2$ applies to all sets of half measure. For ordinary stability the comparison assumes a zero first moment at positive correlation and requires no such condition at negative correlation.

## Articles and computations

The notation and programs in the main text follow A288. Each article below links to its complete argument, sources and reproduction instructions.

- [A288 · Pairing quantiles and excluding mixed signs in the half-measure problem](../../articles/PC-ESP-01-A288/README.md) · [Full text](../../articles/PC-ESP-01-A288/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A288/code/README.md)
- [A292 · The half-measure supremum and dimensional convergence at low correlation](../../articles/PC-ESP-01-A292/README.md) · [Full text](../../articles/PC-ESP-01-A292/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A292/code/README.md)
- [A293 · Uniqueness of the high-dimensional ball at half measure and the stability exponent](../../articles/PC-ESP-01-A293/README.md) · [Full text](../../articles/PC-ESP-01-A293/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A293/code/README.md)

## Main text

A quantile pairing rules out two groups of opposite signs in the half-volume quadratic problem. Combining the exact finite-dimensional classification with a uniform comparison in large dimension gives the sharp order of stability for small nonzero correlations.

## Main results

Let $X,Y$ be independent standard Gaussian vectors in $\mathbb R^n$. Write $\gamma_n$ for their common law. For $0<|\rho|<1$ set

$$
 \begin{aligned}
 P_\rho f(x)&=\mathbb E f(\rho x+\sqrt{1-\rho^2}Y),\\
 S_\rho(E)&=\langle 1_E,P_\rho 1_E\rangle,\qquad m(E)=\int_E x\,d\gamma_n,\\
 J_\rho(E)&=S_\rho(E)-\rho|m(E)|^2 .
 \end{aligned}
$$

[Heilman's research statement, Conjecture 4](https://stevenheilman.org/~heilman/recentv13.pdf#page=12) asks about round cylinders for symmetric sets at positive correlation. See [Heilman's paper](https://arxiv.org/pdf/1511.00382#page=5) for the one-dimensional low-correlation result and the obstruction to using only balls and their complements of the full ambient dimension in general. All equality statements here are modulo null sets.

At $\gamma_n(E)=1/2$ let $B_n$ be the origin-centered ball of this volume and $d(E)$ the smaller symmetric-difference measure from $B_n$ or $B_n^c$. We prove for every $n\ge1$

$$
 \mathcal W(E)=\left\|\int_E(xx^\top-I)\,d\gamma_n\right\|_{\rm F}^2
 \le 2T_{n/2}(1/2)^2,
$$

with equality exactly at those two sets. This part uses neither a dimension threshold nor a computer calculation. Furthermore there are absolute $c,\rho_0>0$ such that

$$
 S_\rho(B_n)-J_\rho(E)\ge c\,\rho^2 d(E)^2/n
              \qquad(0<|\rho|<\rho_0).
$$

This gives the ordinary-stability comparison for all sets with $m(E)=0$, including symmetric sets, and for all half-volume sets if $\rho<0$. Dividing by $\rho^2$ and passing to zero gives a deficit at least $2c\,d(E)^2/n$ in the first inequality.

The pairing also occurs in [companion note PC-ESP-01-A289](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A289/paper.md). We reproduce the large-dimension comparison of [companion note PC-ESP-01-A293](../../articles/PC-ESP-01-A293/paper.md) and the local estimate of [companion note PC-ESP-01-A291](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A291/paper.md) to cover all dimensions in one argument. The pairing alone concerns a median-centered absolute deviation. Other volumes incur a threshold cost that the pairing does not control.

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

## Classification at half volume

There are at most two active groups. Two distinct same-sign groups are impossible by the mode comparison. For opposite groups the quantile pairing strictly improves the value by flipping one sign and preserving the variance. This argument does not require bounded density of the difference. Thus there is just one group, with either sign, and the spare-coordinate test forces all $n$ entries to occur. Applying the upper-event equality condition at shape $\alpha=1/2$ gives the ball or its complement and the value $2T_{n/2}(1/2)^2$ for the squared matrix norm.

## A dimension-independent estimate for large dimensions

We first prove the second result for all sufficiently large dimensions. In the Fourier argument the coefficients multiply $x_i^2-1$, so they are half the coefficients multiplying $Y_i-1/2$ in the preceding reduction.

## Hermite expansion

Let $\Pi_j$ be the orthogonal projection onto total Hermite degree $j$. Applying $P_\rho$ to the generating function $\exp(v\cdot x-|v|^2/2)$ replaces $v$ by $\rho v$. Thus $P_\rho=\sum_{j\ge0}\rho^j\Pi_j$ by Hermite completeness, and $\|\Pi_1 1_E\|_2^2=|m(E)|^2$. The unit vectors of degree two are $(x^\top Cx-\operatorname{tr} C)/\sqrt2$ with $C$ symmetric of unit Frobenius norm. This gives $\|\Pi_2 1_E\|_2^2=\mathcal W(E)/2$ and, uniformly in dimension at volume $a$,

$$
 J_\rho(E)=a^2+\rho^2\mathcal W(E)/2+O(|\rho|^3)
$$

by Parseval. Here $\mathcal W(E)=\|\int_E(xx^\top-I)d\gamma_n\|_{\rm F}^2$.

## A compactness lemma for absolute moments

Write $\varphi$ and $\Phi$ for the standard normal density and distribution function, $\varphi_0=\varphi(0)$. For a unit quadratic form in the second Hermite degree use eigenvector coordinates

$$
 Q=\sum_i\lambda_i(x_i^2-1),\qquad \sum_i\lambda_i^2=1/2.
$$

We need the strict bound $\mathbb E Q_+<\varphi_0$ in every finite dimension and the implication

$$
              \mathbb E Q_+\to\varphi_0
              \quad\Longrightarrow\quad m=\max_i|\lambda_i|\to0 .
$$

The finite first-variation argument is shared with [companion note PC-ESP-01-A284](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A284/paper.md). For comparison, [Eriksson, Theorem 1.3](https://airr.science/papers/ARR-2026-3YM4JP3EP89N6A78/versions/v1/ARR-2026-3YM4JP3EP89N6A78-v1.pdf#page=5) treats the lower absolute-moment bound. Here we prove the needed upper bound and analyze equality in the closure.

Combine identical nonzero coefficients, using $x_i^2/2$ of gamma shape $1/2$ and rate one. Thus we consider

$$
 X=\sigma Z+\sum_i u_i(V_i-p_i),\qquad
 \sigma^2+\sum_i p_i u_i^2=1 ,
$$

with independent standard normal $Z$ and unit-rate gamma variables $V_i$ of positive half-integer shapes $p_i$, distinct nonzero $u_i$ and a finite or countable sum. The series converges in $L^2$. First maximize $F=\mathbb E X_+$ for finite quadratic forms in a fixed dimension, so $\sigma=0$ and the coefficient sphere is compact. The same calculation below applies to any maximizer in the full displayed class.

Differentiation under the expectation is valid by integrability and absence of an atom at zero. Vary a coefficient and renormalize the whole variable. Then

$$
 \mathbb E[(V_i-p_i)1_{\{X>0\}}]=F p_i u_i,\qquad
 \mathbb E[Z1_{\{X>0\}}]=F\sigma\quad(\sigma>0).
$$

Let $\eta_\epsilon$ be a smoothed increasing step, changing only on $[-\epsilon,\epsilon]$, with derivative bounded by $C/\epsilon$ and at least $c/\epsilon$ on the middle half. Use $D_i=\mathbb E[V_i\eta_\epsilon'(X)]$ and similarly $D_{ij}$ with $V_i V_j$. Integrating by parts in the gamma density gives $u_iD_i=\mathbb E[(V_i-p_i)\eta_\epsilon(X)]$, so $D_i\to Fp_i$. Inserting $V_j$ and subtracting the reversed identity yields for $i\ne j$

$$
 (u_i-u_j)D_{ij}=\mathbb E[(p_jV_i-p_iV_j)\eta_\epsilon(X)],
 \qquad D_{ij}\to Fp_i p_j.
$$

If $\sigma>0$, Gaussian integration by parts gives $\mathbb E\eta_\epsilon'(X)\to F$ and

$$
 u_i\mathbb E[V_i Z\eta_\epsilon'(X)]
  =\mathbb E[(V_i-p_i)Z\eta_\epsilon(X)]
  =\sigma\mathbb E[(V_i-p_i)\eta_\epsilon'(X)]\to0 .
$$

Now $\mathbb E[V_i X\eta_\epsilon'(X)]\to0$ by dominated convergence. Expand $X$ in this identity. For a tail $R$ excluding the fixed index $i$,

$$
 |\mathbb E[V_i R\eta_\epsilon'(X)]|\le C_i\,\mathbb E|R|
$$

uniformly, by conditioning on all but $V_i$ and using boundedness of $v f_{V_i}(v)$ with the change of variable of slope $u_i$. The right side tends to zero as the tail recedes. All distinct centered terms thus vanish in the limit, giving $D_{ii}\to Fp_i^2$. This argument does not require absolute summability of the scales.

For any distinct pair the smoothed slice integral of $(V_i/p_i-V_j/p_j)^2$ therefore tends to zero. For a finite sum with $\sigma=0$, the hyperplane $\sum u_i(v_i-p_i)=0$ in the positive orthant must be contained in the ray of proportional coordinates. Indeed a violating point has a small closed neighborhood with positive lower bounds for both the density and the square, and the middle slab has volume at least $c'\epsilon$. This forces at most two groups, with $p_1u_1+p_2u_2=0$ if there are two. Put

$$
                   c(p)=2p^{p-1/2}e^{-p}/\Gamma(p).
$$

One group gives $2F=c(p)$ by integration by parts. Two groups of shapes $p,q$ give $2F=c(p)c(q)/c(p+q)$. Indeed the unit sum is, up to sign, $(qV_1-pV_2)/\sqrt{pq(p+q)}$. The proportion $V_1/(V_1+V_2)$ is beta with parameters $p,q$, independently of the total. Integrate the derivative of $w^p(1-w)^q$ from $p/(p+q)$ to one and use centering to double the upper contribution. Now $(\log c)''=1/p+1/(2p^2)-\sum_{j\ge0}(p+j)^{-2}<0$ by the Euler product and strict trapezoidal inequality. Stirling gives the finite limit $2\varphi_0$ for $c$, hence strict increase. Both types yield $F<\varphi_0$.

All sums in the larger class are distributional limits of finite quadratic forms with bounded second moments, by truncation and replacement of the missing variance with many equal coefficients using the central limit theorem. Hence $F\le\varphi_0$ throughout, and equality makes the law a maximizer, so the preceding variation applies. If $\sigma>0$ and any gamma group is present, the smoothed slice integral of $(V_i-p_i)^2$ tends to zero by the three moment limits. This contradicts the positive Gaussian density of the remaining summands after conditioning on $V_i$, or the strictly positive density of their convolution with the Gaussian. In the purely gamma case with infinitely many groups, select a pair. The remaining sum has a continuous density positive on an open interval about zero. For example separate finitely many further groups of total shape above two, whose convolution has bounded continuous density positive near zero by Fourier decay and positivity on each open support. Convolve with the remaining tail, which puts positive mass arbitrarily close to zero by a further finite truncation and the small tail variance. Near $(p_i,p_j)$ choose a small rectangle of positive density away from the line of proportional coordinates. The remainder density supplies a uniform positive lower bound in the smoothed slice there, again a contradiction. Thus only the pure Gaussian can attain equality.

Finally order coefficients by modulus, pad by zeros and take a coordinatewise converging subsequence. For a fixed frequency $t$ the log characteristic function after the first $l$ terms is

$$
 -t^2\sum_{i>l}\lambda_i^2+O_t(l^{-1/2})
$$

by expansion of $-it\lambda-\tfrac12\log(1-2it\lambda)$ and $|\lambda_{l+1}|\le1/\sqrt{2(l+1)}$. First pass to the subsequence limit for a fixed head, then let $l$ grow. The lost variance supplies an independent Gaussian in the limit. Uniform integrability passes $F$ to the limit, so a sequence approaching $\varphi_0$ can have no subsequence retaining a nonzero leading coefficient. This proves the lemma.

## Uniform Fourier estimates

Assume $A=\|\Pi_2 1_E\|_2>0$ and set

$$
 Q=\Pi_2 1_E/A=\sum_i\lambda_i(x_i^2-1),\quad S_j=\sum_i\lambda_i^j,
 \quad S_2=1/2,\quad m=\max_i|\lambda_i|,\quad \delta=\sqrt{S_4}.
$$

Here $m$ without an argument is a scalar. We have $m^2\le\delta\le m/\sqrt2$, $S_3^2\le S_4/2$. Set $s=\rho^2$ and $R_\rho=P_\rho-\Pi_0-\rho\Pi_1-s\Pi_2$. In the Fourier arguments take $m\le1/100$, with further smallness as needed. For any $I$ with $\sum_I\lambda_i^2\ge1/8$ and fixed $b>0$,

$$
 \prod_{i\in I}(1+bt^2\lambda_i^2)^{-1/4}
 \le (1+bt^2/10^4)^{-10^4/32}\le C_b(1+|t|)^{-100}
$$

by the chord bound for $\log(1+bt^2x)$ on $[0,10^{-4}]$. In particular the characteristic function

$$
 \phi(t)=\prod_i e^{-it\lambda_i}(1-2it\lambda_i)^{-1/2}
$$

has this decay. Use logarithms continued from zero. For all real $t$,

$$
 \log\phi(t)=-t^2/2-\tfrac{4i}3 S_3 t^3+2S_4t^4+O(m S_4 |t|^5).
$$

The fifth log derivative is bounded termwise by $C|\lambda_i|^5$ since $|1-2it\lambda_i|\ge1$. The corresponding errors after degrees two and three are bounded by $C\delta|t|^3$ and $C S_4|t|^4$. Taylor expand the exponential along the segment from the Gaussian log to this log. The modulus throughout is bounded by $C(1+|t|)^{-100}$ by linear interpolation of real parts. Hence

$$
 \begin{aligned}
 \operatorname{Re}\phi(t)
 &=e^{-t^2/2}(1+2S_4 t^4-\tfrac89 S_3^2t^6)+\mathcal E(t),\\
 |\mathcal E(t)|&\le C m S_4(|t|^5+|t|^7+|t|^9)(1+|t|)^{-100}.
 \end{aligned}
$$

In the quadratic term use the product of the two truncation errors to bound the change from squaring just the cubic. For the cubic remainder $\delta^3\le mS_4$. Integrate against $t^{-2}$ using $\mathbb E|Q|=(2/\pi)\int_0^\infty(1-\operatorname{Re}\phi(t))\,dt/t^2$, obtained from the scalar identity by Tonelli. Gaussian integration gives

$$
 F:=\mathbb E Q_+=\varphi_0[1-2S_4+\tfrac83 S_3^2+O(m S_4)] .
$$

Thus $\varphi_0-F\asymp\delta^2$ for sufficiently small $m$. All implicit constants here and below are independent of dimension.

## A joint sign probability

At correlation $\sqrt s$, $0\le s\le1/4$, write $\phi_s(t,u)$ for the characteristic function of the two copies of $Q$. Gaussian integration gives

$$
 \phi_s=\prod_i e^{-i\lambda_i(t+u)}d_i^{-1/2},\quad
 d_i=1-2i\lambda_i(t+u)-4(1-s)\lambda_i^2tu,\quad
 \psi_s=e^{-(t^2+u^2+2stu)/2}.
$$

Let $L=|t|+|u|$. With $M$ the two-coordinate covariance matrix of diagonal one and off-diagonal $\sqrt s$, the eigenvalues $\alpha,\beta$ of $M^{1/2}\operatorname{diag}(t,u)M^{1/2}$ satisfy

$$
 \alpha^2+\beta^2=t^2+u^2+2stu\asymp L^2,\qquad
 d_i=(1-2i\alpha\lambda_i)(1-2i\beta\lambda_i).
$$

Thus $|d_i|\ge1$ and $|\phi_s|\le C(1+L)^{-100}$. Apply the one-variable estimates at both eigenvalues. The log difference from $\psi_s$ is $O(\delta L^3)$, its real part $O(\delta^2 L^4)$. The exponential segment estimate gives

$$
 |\phi_s-\psi_s|\le C\delta L^3(1+L)^{-100},\qquad
 |\operatorname{Re}\phi_s-\psi_s|\le C\delta^2(L^4+L^6)(1+L)^{-100}.
$$

Differentiate the determinant formula, without differentiating its eigenvalues. Then

$$
 \partial_s^2\phi_s=(tu)^2 B\phi_s,\quad
 B=4\left(\sum_i\lambda_i^2/d_i\right)^2+8\sum_i\lambda_i^4/d_i^2,
 \quad \partial_s^2\psi_s=(tu)^2\psi_s .
$$

As a function of $\lambda_i$, $1/d_i$ has first two derivatives bounded by $CL$ and $CL^2$ using the two factors. Thus the first sum differs from $1/2$ by $O(\delta L)$, with expansion $1/2+2i(t+u)S_3+O(\delta^2L^2)$. This gives $|B-1|\le C(\delta L+\delta^2)$ and $|\operatorname{Re}B-1|\le C\delta^2(1+L^2)$. Expanding $(B-1)(\phi_s-\psi_s)+(B-1)\psi_s+\phi_s-\psi_s$ yields

$$
 |\operatorname{Re}\partial_s^2(\phi_s-\psi_s)|
 \le C(tu)^2\delta^2(1+L)^{-80}.
$$

Use regularized steps

$$
 h_\epsilon(v)=\tfrac12+\pi^{-1}\arctan(v/\epsilon)
 =\tfrac12+\pi^{-1}\int_0^\infty e^{-\epsilon t}\sin(tv)\,dt/t.
$$

In the product expectation, single-variable terms are independent of $s$. The sine product has expectation $\tfrac12\operatorname{Re}[\phi_s(t,-u)-\phi_s(t,u)]$. Compare with the standard normal pair of correlation $s$ using $\psi_s$. At positive $\epsilon$ the second moments and damping justify Fubini. The first derivative has a factor $tu$ with a bounded multiplier times the decaying characteristic function. The second derivative of the difference, divided by $tu$, is integrable by the preceding estimate. Subtract each expectation's constant and linear terms at zero. The remaining difference is at most $Cs^2\delta^2$.

As $\epsilon\downarrow0$ both steps converge in $L^2$. For $H=1_{\{Q>0\}}$ the limiting constant and linear coefficients are $(\mathbb E H)^2$ and $\|\Pi_2H\|_2^2$ by evenness in the original Gaussian vector and the Hermite expansion. For the standard normal step they are $1/4$ and $\varphi_0^2$. Its quadrant probability is $G(\rho)=1/4+\arcsin(s)/(2\pi)$ by the angle between two half-planes. Consequently

$$
 \left|\langle H,R_\rho H\rangle-
    [\arcsin(s)/(2\pi)-s\varphi_0^2]\right|\le Cs^2\delta^2 .
$$

Evenness also gives the identity for the opposite sign of $\rho$.

## Conditional tails

For fixed $x$ put $z=Q(x)$ and

$$
 W(x)=1+|z|+\delta^{-1}\left|\sum_i\lambda_i^2(x_i^2-1)\right|
             +\delta^{-1}\sum_i|\lambda_i|^3 x_i^2.
$$

For $Q(\sqrt s\,x+\sqrt{1-s}\,Y)$ the conditional log characteristic function and its normal comparison are

$$
 L_s=\sum_i[-it\lambda_i-\tfrac12\log d_i+its\lambda_i x_i^2/d_i],
 \qquad L_s^0=itsz-(1-s^2)t^2/2 ,
$$

where now $d_i=1-2it(1-s)\lambda_i$. For $j=0,1,2$ and $0\le s\le1/2$,

$$
 |\partial_s^j(L_s-L_s^0)|\le C\delta W(x)(|t|^2+|t|^3).
$$

Indeed extract $itsz$. Taylor expansion in $1-s$ at zero gives the centered term $-(1-s)^2t^2\lambda_i^2+O(|t\lambda_i|^3)$ with the same error order after up to two derivatives. The remaining sum is $-2t^2s(1-s)\sum_i\lambda_i^2 x_i^2/d_i$. Replacing $1/d_i$ by one costs $O(|t\lambda_i|)$ in the reciprocal and its first two derivatives since $|t\lambda_i/d_i|$ is bounded. Separate the mean $1/2$ to obtain the stated quadratic term and use $\sum|\lambda_i|^3\le\delta/\sqrt2$.

The noncentral term has nonpositive real part. Thus the conditional characteristic function decays as $C(1+|t|)^{-100}$ uniformly in $x$ by the chord estimate, as does the comparison. Interpolate along the log segment. Differentiating the integral of the log difference times the interpolated exponential introduces at most two additional log derivatives bounded by $CW(x)(1+|t|)^3$. Thus for $j=0,1,2$,

$$
 |\partial_s^j(e^{L_s}-e^{L_s^0})|
 \le C\delta W(x)^4 |t|^2(1+|t|)^{-75}.
$$

The one-sided sine integral now permits two derivatives and removal of the damping, also from the right at zero. The second derivative of $P_{\sqrt s}H(x)-\Phi(sz/\sqrt{1-s^2})$ is bounded by $C\delta W(x)^4$. Its first term has derivative $\Pi_2H$ at zero almost everywhere, by the $L^2$ Hermite limit along a pointwise convergent subsequence. Subtracting constant and linear parts gives

$$
 R_\rho H(x)=\Phi(sz/\sqrt{1-s^2})-1/2-s\varphi_0 z
                 +O(s^2\delta W(x)^4).
$$

## Two estimates for small changes of sets

For any fixed threshold $q$ and $|f|\le1$ set $D_*=\int |f|\min(1,|Q-q|)\,d\gamma_n$. Split coordinates into $I,J$ each carrying at least $1/8$ in squared coefficients, by adding until the first group reaches $1/8$. The chord estimate and Fourier inversion give uniformly bounded densities of $Q_I,Q_J$.

Suppose $|W|\le W_I+W_J$ for nonnegative weights depending only on the indicated blocks with bounded eighth moments. The preceding weight has this property by restricting its sums while keeping the full $\delta$. A centered diagonal quadratic with bounded squared coefficient sum has bounded eighth moment by expansion, as each surviving index occurs at least twice. For a nonnegative combination of squares use the bounded coefficient sum and the triangle inequality.

Conditioning on $I$, for $\tau>0$ we have

$$
 \begin{aligned}
 \int_{|Q-q|\le1}|f|W_I^4
 &\le D_*/\tau+\int W_I^4\,1_{\{|Q-q|\le\tau W_I^4\}}\\
 &\le D_*/\tau+C\tau\mathbb E W_I^8 .
 \end{aligned}
$$

Every unmarked integral uses Gaussian probability. Off this region use Cauchy-Schwarz. Taking $\tau=\sqrt{D_*}$, exchanging the blocks and using a limit if $D_*=0$ proves

$$
                     \int |f|W^4\le C\sqrt{D_*}.
$$

For $P=P_{1/\sqrt2}$ the conditional density bound follows by inversion at $s=1/2$. Thus for $0<v\le1$,

$$
 |Pf|\le Cv+v^{-1}P(|f|\min(1,|Q-q|)).
$$

Choose $v$ pointwise as the square root of the last $P$-average, using a limit at zero. Squaring and integrating gives $\langle f,P_{1/2}f\rangle=\|Pf\|_2^2\le C D_*$. By the spectrum for $|\rho|\le1/2$,

$$
           |\langle f,R_\rho f\rangle|\le C|\rho|^3D_*.
$$

## A two-sided deficit estimate

Take $q=0$, $f=1_E-H$, $D=\int |Q||f|=F-A$ and

$$
 D_s=\int \min(1/s,|Q|)|f|,\qquad
 I_s=\int |f|[\Phi(s|Q|/\sqrt{1-s^2})-1/2].
$$

The sign of $f$ is opposite to that of $Q$ wherever $f\ne0$, apart from null sets. Hence the conditional estimate and the two-block bound give

$$
 \langle f,R_\rho H\rangle=s\varphi_0 D-I_s+O(s^2\delta\sqrt{D_*}).
$$

Here $I_s\asymp sD_s$ uniformly for $0<s\le1/4$, by the positive normal density on a compact interval and monotonicity beyond it. Also $D_*\le D_s\le D$. Although $H$ need not have half volume, we expand only the remainder at $H$, keeping $1/4+sA^2$ from $E$. Thus

$$
 \begin{aligned}
 G(\rho)-J_\rho(E)
 &=s(\varphi_0-F)(\varphi_0+F-2D)+2I_s-sD^2+\mathcal R,\\
 |\mathcal R|&\le C(s^2\delta^2+s^2\delta\sqrt{D_*}+|\rho|^3 D_*).
 \end{aligned}
$$

As $A\to\varphi_0$, $A\le F\le\varphi_0$ forces $D\to0$ and $m\to0$ by the compactness lemma. On $|Q|>1$ use the bounded fourth moment to get $D\le D_*+C D_*^{3/4}$. Choose an absolute $\eta>0$ small enough that $A>\varphi_0-\eta$ ensures all preceding smallness assumptions, and $sD^2\le I_s$. Absorbing the error by decreasing the correlation bound then yields

$$
             G(\rho)-J_\rho(E)\asymp s(\delta^2+D_s).
$$

For $0<A\le\varphi_0-\eta$ the left side is comparable to $s$ by Parseval and $G(\rho)=1/4+s\varphi_0^2+O(s^3)$. On this range $\delta^2+D_s$ is bounded above, and also away from zero. Otherwise $m^2\le\delta\to0$ gives $F\to\varphi_0$ by the Fourier expansion, while $D_*\to0$ implies $D\to0$, a contradiction. Thus the same two-sided comparison holds for every $A>0$. At $A=0$ the deficit is comparable to $s$.

## Dimension and sharpness

Since $\delta^2\ge1/(4n)$, the lower dimension bound follows. For the exterior of the half-volume ball, symmetry and monotonicity give $Q=(|x|^2-n)/\sqrt{2n}$ with $\delta^2=1/(4n)$. The distribution at zero differs from $1/2$ by $O(\delta)$ by the regularized sine formula and $|\phi(t)-e^{-t^2/2}|\le C\delta |t|^3(1+|t|)^{-100}$. Inversion also gives density within $O(\delta)$ of the normal density uniformly. Thus the median is $O(n^{-1/2})$, and $f$ is supported between the median and zero, giving $D\le C/n$. This proves the upper estimate in large dimension, and Parseval covers the finitely many other dimensions after increasing the constant. The ball and its complement have the same stability. They have zero first moment, and $S_\rho(E)\le J_\rho(E)$ for $\rho<0$. This proves the claims about the supremum and its nonattainment.

## Comparing with equal coefficients

We now change the threshold to the median. Replace $E$ by its complement if necessary so $S_3\ge0$. Let $b=(2n)^{-1/2}$, $Q_b=b(|x|^2-n)$, and use subscript $b$ for the corresponding equal-coefficient quantities. Set

$$
 \begin{aligned}
 L&=S_4-b^2/2=\sum_i(\lambda_i^2-b^2)^2,\\
 V&=S_4-2S_3^2=\sum_i(\lambda_i^2-2S_3\lambda_i)^2,\\
 e&=L+V,\qquad h=S_3-b/2,\qquad r=|h|+e .
 \end{aligned}
$$

Both losses are nonnegative and $e=0$ forces all coefficients to be $b$. As $2(S_3^2-b^2/4)=L-V$ and $S_3\ge0$, we have $h^2\le e/2$, $b|h|\le e$, $r\le C\sqrt e$ and $\delta r\le Ce$ by $\delta\le\sqrt L+b/\sqrt2$. Also $b\le m$ and $e\le2\delta^2\le m^2$. The probability measure $\mu=2\sum_i\lambda_i^2\delta_{\lambda_i}$ has first two moments $2S_3,2S_4$, so $\int(v-b)^2d\mu=2L-4bh\le Ce$. Denote general minus equal-coefficient quantities by $\Delta$. For a smooth function $K$ on $[-m,m]$,

$$
 \begin{aligned}
 \int K\,d\mu-K(b)
 &=2h K'(0)+O(e\|K''\|_\infty)\\
 &=2h K'(0)+L K''(0)+O(me\|K'''\|_\infty).
 \end{aligned}
$$

Expand at $b$ and use $b|h|\le e$, then apply the first line to the remainder after subtracting the Taylor polynomial of degree two at zero.

Let $q$ be the median of $Q$, $H=1_{\{Q>q\}}$, $T=\mathbb E QH$ and $H_b=1_{\{Q_b>q_b\}}=1_{B_n^c}$ almost everywhere. Define $K_t(v)=(-itv-\tfrac12\log(1-2itv))/(2v^2)$ with continuous extension at zero. The second-order integral remainder of the numerator gives $\|\partial_v^j K_t\|_\infty\le C_j |t|^{j+2}$ for $0\le j\le3$. As $\log\phi=\int K_t\,d\mu$, with $U_t=-4it^3/3$ and $P_t=2t^4$,

$$
 \begin{aligned}
 \log\phi&=-t^2/2+U_t S_3+O(\delta^2|t|^4),\\
 \Delta\log\phi&=U_t h+P_t L+O(me|t|^5)=U_t h+O(e|t|^4).
 \end{aligned}
$$

Along the log segment at parameter $\theta$ from the equal end, the exponential differs from $e^{-t^2/2}[1+U_t(b/2+\theta h)]$ by $O(\delta^2(|t|^4+|t|^6)(1+|t|)^{-100})$. This follows by expansion from the Gaussian log using the same decay at both ends. Multiply by $\Delta\log\phi$ and integrate, using $\delta^2|h|\le Cme$. With $w_j(t)=(1+|t|)^{-j}$,

$$
 \begin{aligned}
 \Delta\operatorname{Re}\phi
 &=e^{-t^2/2}\left[P_t L+\tfrac12 U_t^2\Delta(S_3^2)\right]
                           +O(me|t|^5 w_{80}(t)),\\
 \Delta\phi&=e^{-t^2/2} U_t h+O(e|t|^4 w_{80}(t)).
 \end{aligned}
$$

The absolute-moment identity now gives

$$
 \Delta\mathbb E Q_+=\varphi_0[-2L+\tfrac83\Delta(S_3^2)]+O(me).
$$

## Median correction

Let $g$ be the density of $Q$ and $C(y)=\Pr(Q\le y)-1/2$. The one-sided sine formula at zero integrates $-\operatorname{Im}\phi(t)/(\pi t)$ on the positive half-line. Use the preceding difference estimate and the individual expansion at the Gaussian log. Density inversion and multiplication by frequency for the derivative give

$$
 \begin{aligned}
 C(0)&=\tfrac43\varphi_0 S_3+O(\delta^2),&
 \Delta C(0)&=\tfrac43\varphi_0 h+O(e),\\
 \|g-\varphi\|_\infty+\|g'-\varphi'\|_\infty&\le C_1\delta,&
 \|\Delta g\|_\infty&\le C_1 r .
 \end{aligned}
$$

The density stays positive near zero so $|q|+|q_b|\le C_2\delta$. On this interval write $C(y)=\varphi_0(y+4S_3/3)+R(y)$. Then $|R|\le C_3\delta^2$, $|R'|\le C_3\delta$ and $|\Delta R|\le C_3 e$ at the same argument by $\delta r\le Ce$. Comparing the two zero equations first gives $|q-q_b|\le C_4 r$, then

$$
            q=-4S_3/3+O(\delta^2),\qquad q-q_b=-4h/3+O(e).
$$

Since $T=\mathbb E Q_++\int_0^q C(y)\,dy$, with oriented integrals,

$$
 T=\mathbb E Q_+-\tfrac89\varphi_0 S_3^2
  +\tfrac12\varphi_0(q+4S_3/3)^2+\int_0^q R(y)\,dy .
$$

The last two terms have differences $O(me)$. For the square use the sum and difference of its factors. For the integral use $O(\delta e)$ at common endpoints and $O(\delta^2 r)$ for the endpoint change. Combining the absolute-moment and median formulas yields

$$
                   T_b-T=\varphi_0(\tfrac{10}9 L+\tfrac89 V)+O(me).
$$

## Comparison of the higher projections

Use the joint characteristic function above with the phase $e^{-i(t+u)q}$ included, writing the result as $\chi$. With $\ell=|t|+|u|$ and the eigenvalues $\alpha,\beta$ used there,

$$
 \log\chi=\int(K_\alpha+K_\beta)\,d\mu-i(t+u)q,\qquad
        \partial_s^2\chi=(tu)^2 B\chi.
$$

The log difference is $O(r(1+\ell)^4)$ and its real part $O(e(1+\ell)^4)$ since the linear term of the kernel in $v$ is imaginary. Either log has imaginary part $O(\delta(1+\ell)^3)$. Interpolate the exponentials and use $\delta r\le Ce$ to get

$$
 |\Delta\chi|\le C r(1+\ell)^{-90},\quad
 |\Delta\operatorname{Re}\chi|\le C e(1+\ell)^{-90},\quad
 |\operatorname{Im}\chi|\le C\delta(1+\ell)^{-90}.
$$

With $D(v)=(1-2i\alpha v)(1-2i\beta v)$ the derivative factor is

$$
 B=\left(\int D(v)^{-1}d\mu\right)^2+4\int v^2D(v)^{-2}d\mu .
$$

Each integrand has first and second derivatives bounded by $C(1+\ell)^2$ with purely imaginary or zero first derivative at zero. The kernel comparison and $\int |v|d\mu\le\sqrt2\delta$ give

$$
 |\Delta B|\le Cr(1+\ell)^4,\quad
 |\Delta\operatorname{Re}B|\le Ce(1+\ell)^4,\quad
 |\operatorname{Im}B|\le C\delta(1+\ell)^2 .
$$

Thus $|\Delta\operatorname{Re}\partial_s^2\chi|\le C(tu)^2 e(1+\ell)^{-80}$. The regularized sine product argument, subtracting the constant and first-order term in $s$ on each side, proves

$$
                    |\Delta\langle H,R_\rho H\rangle|\le C s^2 e .
$$

For the second projection, coordinate sign symmetry removes mixed terms. Gamma integration by parts with a smoothed step, then inversion or convolution with one added exponential, gives

$$
 \Pi_2 H=\sum_i\lambda_i G(\lambda_i)(x_i^2-1),\qquad
 G(v)=\int_0^\infty g(q-2vw)e^{-w}\,dw.
$$

Indeed integrating $(x_i^2-1)1_{\{Q>q\}}$ against the Gaussian law supplies $2\lambda_i$ times the density at $q$ with the shape of $x_i^2/2$ raised by one. The formula also holds with zero coefficient by independence. As $|g'(y)|\le C(\delta+|y|)$, we have $|G'(v)|\le Cm$ on $[-m,m]$. Replace all $G(\lambda_i)$ by $G(b)$ and use the bound on $\int(v-b)^2d\mu$. Orthogonal projection onto the span of $Q$ is the best such constant choice, so

$$
 U=\Pi_2H-TQ,\qquad \|U\|_2\le Cm\sqrt e .
$$

At the equal end the remainder is zero. The degree-two difference and the higher estimate now give

$$
 S_\rho(B_n)-S_\rho(\{Q>q\})
      =s(T_b^2-T^2-\|U\|_2^2)+O(s^2 e)\asymp s e
$$

for small $m,|\rho|$, since $T,T_b\to\varphi_0$. Both sides are zero when $e=0$.

## A conditional comparison with a real coefficient

Here is a common estimate for an equal scale $d$ of either sign. Let $\mu=2\sum_i\lambda_i^2\delta_{\lambda_i}$ and let $Q_d$ denote $2d(G_p-p)$ with $p=1/(4d^2)$, $G_p$ a rate-one gamma variable. Use a standard normal at $d=0$. Write $g_d$ for its density. The one-variable log kernel is

$$
 K_t(v)=\frac{-itv-\tfrac12\log(1-2itv)}{2v^2},\qquad K_t(0)=-t^2/2.
$$

Let $q$ be an upper quantile of $Q$ with $|q|$ small, $H=1_{\{Q>q\}}$, $T=\mathbb E[QH]$, $U=\Pi_2H-TQ$ and $T_d(q)=(1+2dq)g_d(q)$. The last quantity is the upper integral at threshold $q$ by gamma integration by parts, including the reflected law. Suppose $\gamma_n(E)=\mathbb E H$ and $Q$ is its normalized projection. Define

$$
 f=1_E-H,\quad D=\int |Q-q||f|=T-A,\quad
 D_s=\int \min(1/s,|Q-q|)|f|,\quad D_*=D_1 .
$$

For $|d|\le m$, assume that parameters $B\ge0$ and $\eta\ge m+|q|$ satisfy, with fixed implicit constants,

$$
 \int(v-d)^2d\mu(v)\le C B,\quad
 \|U\|_2+|T-T_d(q)|\le C\eta\sqrt B .
$$

We use $B\le1$. For sufficiently small $m,|q|,s>0$ (allowing $q=0$) we prove

$$
 -\langle f,P_\rho H\rangle
     =M_s+O\big(s(\eta+s)\sqrt{B D_*}\big),
       \qquad c sD_s\le M_s\le C sD_s .
$$

### A monotone comparison function

Project $w\in\mathbb R$ onto the half-line $1/2+dw_*\ge0$ to obtain $w_*$, with $w_*=w$ at $d=0$. For $d\ne0$ let $p_s(w)$ be the probability of exceeding $q$ for

$$
 2d(1-s)G_{p+N}-1/(2d)+s(w-w_*),\qquad
 N\sim{\rm Poisson}\left(\frac{s(1+2dw_*)}{4d^2(1-s)}\right).
$$

Conditionally on $N$ use the indicated gamma law. For $d=0$ use a normal of mean $sw$ and variance $1-s^2$. Inside the half-line, Poisson increments add independent gamma increments for increasing mean. For $d<0$ the mean decreases with $w$ but the multiplier reverses order, so in both cases $p_s$ is nondecreasing. Outside the half-line the deterministic shift is increasing and the two pieces join continuously.

Write $D(v)=1-2it(1-s)v$ in frequency calculations. The comparison log characteristic function is

$$
 L_s^d(t)=K_{(1-s)t}(d)+itsw
          -2t^2s(1-s)(1/2+dw_*)/D(d)
$$

by the gamma and Poisson transforms. It also gives the normal at $d=0$. The $s$ derivative at zero is $it[w_* /(1-2itd)+w-w_*]$. The regularized sine inversion therefore gives

$$
 \partial_s p_0(w)=T_d(q)w_*+g_d(q)(w-w_*).
$$

In fact division by $1-2itd$ adds one gamma shape without changing centering, and the density at $q$ becomes $(1+2dq)g_d(q)$.

On the two open pieces the $w$ derivative of the log is $its/D(d)$ inside and $its$ outside. Thus $p_s'(w)/s$ is the density at $q$ of the comparison law with one independent $2d(1-s)G_1$ added inside, and of the unmodified law outside. This follows by sine inversion, with the factor $it$ canceling the denominator. Both characteristic functions have the uniform decay $C(1+|t|)^{-100}$ from the centered part, since $1/2+dw_*\ge0$. Indeed for $d\ne0$ the centered modulus is $(1+4(1-s)^2t^2d^2)^{-1/(8d^2)}$ and the chord bound applies. Consequently $0\le p_s'(w)\le Cs$ globally on each piece.

For $|w-q|\le1/s$ the two densities at $q$ differ from $\varphi(q-sw)$ by $o(1)$ uniformly as $m,s\to0$ with $|q|\le1/2$. After subtracting the mean term $itsw$, the log tends to $-t^2/2$ for every fixed frequency since $s|dw_*|\le |d|(1+s|q|)$ and $K_{(1-s)t}(d)\to-t^2/2$. The extra exponential factor tends to one as well. The uniform integrable bound gives uniform density convergence by inversion, or by applying dominated convergence along each sequence. Hence $p_s'(w)\ge cs$ on this range on both pieces, since $|q-sw|\le2$. Integrate and use monotonicity past the range to obtain

$$
 M_s=-\langle f,p_s(Q)-p_s(q)\rangle\asymp sD_s .
$$

The signs are fixed because $f$ is nonnegative below the threshold and nonpositive above it.

### The conditional error

Set $w=Q(x)$ and

$$
 U_1=\sum_i\lambda_i(\lambda_i-d)(x_i^2-1),\quad
 U_2=\sum_i\lambda_i^2|\lambda_i-d|x_i^2,\quad
 W=1+|w|+(|U_1|+U_2)/\sqrt B .
$$

For $B=0$ the nonzero scales coincide and the two conditional laws below are identical, by their log formulas. Otherwise the squared coefficient sum of $U_1$ is $O(B)$ and the sum for $U_2$ is $O(\sqrt B)$ by Cauchy-Schwarz. Also

$$
       \sum_i\lambda_i^2 x_i^2=1/2+dw+U_1\ge0,\qquad
          |d|\,|w-w_*|\le |U_1|.
$$

The true conditional variable $Q(\sqrt s\,x+\sqrt{1-s}Y)$ has log characteristic function

$$
 L_s(t)=\int K_{(1-s)t}\,d\mu+itsw
              -2t^2s(1-s)\sum_i\lambda_i^2 x_i^2/D(\lambda_i).
$$

For $0\le j\le2$ we have

$$
 |\partial_s^j(L_s-L_s^d)|\le C\sqrt B W |t|^2(1+|t|)^4 .
$$

For the first term use the integral Taylor remainder of the numerator in $K$ at zero, which gives $|\partial_v\partial_s^j K_{(1-s)t}(v)|\le C |t|^3(1+|t|)^2$, and $\int|v-d|d\mu\le C\sqrt B$. Replacing $1/D(\lambda_i)$ by $1/D(d)$ in the sum costs $C|t|(1+|t|)^2U_2$ up to two derivatives by the mean value theorem. The remaining error in the numerator is bounded by $2|U_1|$. The first two derivatives of each log are $O(W(1+|t|)^4)$. Both characteristic functions satisfy the stated decay, using the chord estimate and the nonpositive real part of the noncentral term. The same true-law estimate holds up to $s=1/2$ and gives the conditional density bound used in the two-block argument.

Interpolate on the log segment and differentiate twice. After division by $|t|$ in the sine formula the difference of second derivatives is bounded by $C\sqrt B W^4|t|(1+|t|)^{-75}$, integrable. Thus $|\partial_s^2(P_{\sqrt s}H(x)-p_s(w))|\le C\sqrt B W^4$. At zero the difference is constant in $x$, and the first term has right derivative $\Pi_2 H$ almost everywhere by the $L^2$ Hermite difference quotient and a pointwise convergent subsequence. Evenness gives

$$
 \begin{aligned}
 P_\rho H(x)-p_s(w)={}&\text{constant}
  +s[(T-T_d(q))w+U(x)\\
   &\hspace{20mm}+(T_d(q)-g_d(q))(w-w_*)]+O(s^2\sqrt B W^4).
 \end{aligned}
$$

As $|T_d(q)-g_d(q)|\le C|d||q|$, the last linear term is bounded by $C\eta\sqrt B W$. The weights split into blocks with bounded eighth moments. So does $|U|/(\eta\sqrt B)$ by the norm hypothesis and the diagonal quadratic form of $U$. Thus $\int |f|W^4\le C\sqrt{D_*}$ and $\int|f||U|\le C\eta\sqrt{B D_*}$ by the two-block argument. Pairing the expansion with $f$ proves the conditional comparison.

## Returning to the set

We have $\Pi_2 f=-D Q-U$ and $\int f=0$. Since $H$ is even, the two-block estimate yields

$$
 \begin{aligned}
 J_\rho(E)-S_\rho(\{Q>q\})
 &=-2M_s+s(D^2+\|U\|_2^2)\\
 &\quad+O\big(s(\eta+s)\sqrt{B D_*}+|\rho|^3 D_*\big).
 \end{aligned}
$$

Here $D\le D_*+C D_*^{3/4}$ by Hölder on $|Q-q|>1$, using the bounded fourth moment. Consequently for every fixed $\xi>0$ and all sufficiently small $\eta,D_*,|\rho|$,

$$
 -C sD_s-\xi sB\le J_\rho(E)-S_\rho(\{Q>q\})\le -c sD_s+\xi sB
$$

by $D_*\le D_s$ and the product inequality. This estimate controls the error even if $B$ vanishes much faster than the inverse dimension.

## The deficit in a fixed large dimension

Apply the conditional comparison with $d=b$, $B=e$ and $\eta=Cm$. Indeed $|q|\le C\delta$, $\|U\|_2\le Cm\sqrt e$, and

$$
 |T_b-T_b(q)|\le C\delta |q-q_b|\le Ce
$$

by integrating $y g_b(y)$ between the thresholds. Here $T_b$ without argument always uses $q_b$. The estimate for $T_b-T$ and $e\le m^2$ give $|T-T_b(q)|\le Cm\sqrt e$. Taking $\xi$ smaller than half the lower comparison constant for the two median events yields

$$
                S_\rho(B_n)-J_\rho(E)\asymp s(e+D_s)
$$

provided $m,D_*,|\rho|$ are sufficiently small. In this formula $D_s$ uses the median $q$, and $S_3\ge0$ fixes the orientation. All constants are absolute.

For $A\to\varphi_0$, the absolute-moment lemma forces $m\to0$ since $A\le\mathbb E Q_+\le\varphi_0$. Moreover $D_*\le D=T-A\le\varphi_0-A$. Choose $\epsilon>0$ fixed so $A>\varphi_0-\epsilon$ suffices. Choose $N$ so large that $T_b>\varphi_0-\epsilon/2$ for every $n\ge N$, by the central limit theorem and uniform integrability. When $A\le\varphi_0-\epsilon$, Parseval gives a deficit comparable to $s$ for small $|\rho|$, including $A=0$.

For $A>0$ in this latter range the two-sided formula remains valid. Indeed $e+D_s$ is bounded, and if it tended to zero then $D_*\to0$ would force $D\to0$ by Hölder. The fourth moments are bounded and medians are bounded by the unit second moment. Along a subsequence with $n\to\infty$ we have $\delta^2=L+b^2/2\to0$, so $T\to\varphi_0$ by the median expansion. Along any fixed-dimension subsequence take a coefficient limit. The condition $e=0$ forces equal positive coefficients, so $T\to T_b$ by convergence of the upper integral. In either case $A=T-D$ contradicts its gap. Thus the comparison holds across the stated range.

## Distance to the ball and sharp orders

Write $d(E)$ for the smaller distance in Gaussian symmetric difference to $B_n$ and its complement. In the near-optimal case $A>\varphi_0-\epsilon$, the density bound and a split at $|Q-q|=\sqrt{D_*}$ yield $\|f\|_1\le C\sqrt{D_*}$. Also

$$
 \frac{b^2}{2}\sum_i(\lambda_i-b)^2
 \le\sum_i(\lambda_i-b)^2[\lambda_i^2+(\lambda_i+b)^2]\le Ce
$$

by completing the square and using $L$ and the weighted second moment about $b$. On $H\ne H_b$,

$$
 |Q-q|\le |q-q_b|+|(Q-Q_b)_I|+|(Q-Q_b)_J|.
$$

Use a union bound with three times each summand. For the term involving $I$, condition on that block and use the bounded density of $Q_J$ to get probability at most $C\mathbb E|(Q-Q_b)_I|$. Interchange the blocks for the other term. Therefore $\|H-H_b\|_1\le C(r+\|Q-Q_b\|_2)\le C\sqrt{ne}$. This and the deficit comparison give $S_\rho(B_n)-J_\rho(E)\ge c s d(E)^2/n$. The case away from the optimum follows from $d(E)\le1$. Dividing by $s$ and taking $\rho\to0$ proves the degree-two version.

For sharpness take the half-volume ball in just $\lfloor n/2\rfloor$ coordinates with the remaining coordinates free. Its stability differs from the full ball by $O(s/n)$ by the dimension estimate above. The two normalized squared radii converge jointly to normals of correlation $1/\sqrt2$ by the independent block central limit theorem, with medians tending to zero. Hence $d(E)\to1/4$ by the quadrant formula. The factor $1/n$ cannot be improved in order. At any fixed sufficiently large dimension exchange mass $u$ immediately inside the sphere for the same mass immediately outside in concentric shells. Then $d(E)=2u$ for small $u$. The potential is Lipschitz on this shell and the radial density is positive at the boundary, so the linear loss is $O(u^2)$ at fixed small positive correlation. The self-interaction is nonnegative by the spectrum and the exchange has zero mean vector. This rules out any smaller distance exponent.

## A local estimate with unrestricted free coordinates

Consider $B=\{u>t\}$ with $u=|z|^2$, $x=(z,y)$, $z\in\mathbb R^k$. Write $\theta=z/|z|$, let $w$ be the $\chi_k^2$ density and put $\beta=2tw(t)/k$. Assume $t>0$, $t<k+2$ if $k\ge2$, and $t>k$ if $y$ is present. Assume $\gamma_n(E)=\gamma_n(B)=a$ and all cross moments of $E$ between $z$ and $y$ vanish. We prove that for sufficiently small $d=\gamma_n(E\triangle B)$ and $|\rho|$,

$$
             S_\rho(B)-J_\rho(E)\ge c\rho^2d^2.
$$

All constants may depend on $k,t$ and are locally uniform under the strict inequalities, independent of the number of free coordinates.

Gamma integration by parts gives $\Pi_2 1_B=\beta(u-k)/2$. The radial function $P_\rho1_B$ is strictly increasing in $u$ when $\rho\ne0$. Indeed slice the complementary ball along the direction of the translated mean. Each nondegenerate symmetric interval has strictly decreasing normal mass as the shift length increases. On $|u-t|\le\eta<t/2$,

$$
 P_\rho 1_B=a+\rho^2\beta(u-k)/2+O_{k,t}(\rho^4)
$$

also after one $u$ derivative of the expansion. Integrate the complementary event on the bounded ball using the Gaussian kernel, which is smooth in these parameters, and use evenness in $\rho$.

Write $f=1_E-1_B=f_0+f_1$ with $f_0$ restricted to the shell $|u-t|\le\eta$ and $f_1$ its remainder. Put $D_0=\int |u-t||f_0|\,d\gamma_n$ and $b=\int |f_1|\,d\gamma_n$. Subtract the potential at $u=t$ using $\int f=0$. The signs on the two sides and the endpoint losses imply

$$
 -2\langle f,P_\rho1_B\rangle/\rho^2
 \ge(\beta-O(\rho^2))D_0+c_\eta b
$$

for $c_\eta>0$. To bound the degree-two term let $M_\eta=\max_{|u-t|\le\eta}w(u)$ and

$$
 h(\theta,y)=\int f_0 w(u)\,du,\qquad h_0(\theta,y)=\int |f_0|w(u)\,du.
$$

On each ray a mass $l$ on either side costs at least $l^2/(2M_\eta)$ in first absolute moment about $t$, by filling first next to the boundary. The signs differ, hence

$$
       \|h\|_2^2\le2M_\eta D_0,\qquad
       \|h_0\|_2^2\le4M_\eta D_0
$$

in the direction and free variables.

For the second projection only block diagonal matrices need be tested because the cross moments vanish. Let $C$ be the trace-free part in the active block and $D$ the free block of a unit matrix. Restrict the unit quadratic form to $u=t$ and subtract its spherical and Gaussian mean there. The result

$$
 V=\frac{t\theta^\top C\theta+y^\top Dy-\operatorname{tr}D}{\sqrt2},
 \qquad
 \|V\|_2^2=\frac{t^2}{k(k+2)}\|C\|_{\rm F}^2+\|D\|_{\rm F}^2
$$

uses the spherical fourth moments, obtained by factoring a Gaussian fourth moment into radius and direction. Let $L$ be the maximum of zero, $t^2/[k(k+2)]$ when $k\ge2$, and $1$ when free coordinates are present. Then $\|V\|_2^2\le L$. Replacing $u$ by $t$ on the shell costs $O(D_0)$. Dropping the constant costs $O_{k,t}(b)$ because $\int f_0=-\int f_1$. Off the shell Hölder gives $O(b^{3/4})$, since unit centered Gaussian quadratic forms have bounded fourth moment by diagonalization and independence. Consequently

$$
 \|\Pi_2 f\|_2\le\sqrt{2M_\eta L D_0}+O_{k,t}(D_0+b+b^{3/4}).
$$

The radius assumptions give $2w(t)L<\beta$. First choose $\eta$ small, then $d$ small so the error is $o(\sqrt{D_0+b})$. Thus for some $\epsilon>0$,

$$
       \|\Pi_2 f\|_2^2\le(\beta-\epsilon)D_0+c_\eta b/4.
$$

## Summing the higher degrees

For $|\rho|\le1/2$ the absolute value of the contribution of degrees at least three in $\langle f,P_\rho f\rangle$ is bounded by $8|\rho|^3\langle f,P_{1/2}f\rangle$. Positivity as a quadratic form bounds the last inner product by twice the sum of the two separate contributions. By contraction the off-shell contribution is at most $b$. The sharper bound $b^{4/3}$ also follows from [Nelson hypercontractivity, Theorem 5.1 in this survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC7658741/) applied to $P_{1/\sqrt2}:L^{3/2}\to L^2$.

On the shell, the density of two correlated active vectors relative to product measure is bounded on the fixed compact region. Integrate absolute values in the active variables and leave the free-coordinate operator unchanged. With $H(y)=\int h_0(\theta,y)\,d\sigma(\theta)$ for uniform spherical probability $\sigma$,

$$
 \langle f_0,P_{1/2}f_0\rangle
 \le C\langle H,P_{1/2}^{(y)}H\rangle
 \le C\|H\|_2^2\le C\|h_0\|_2^2\le C'D_0.
$$

The convention without free coordinates uses constants in place of functions of $y$. Since $m(B)=0$ and the masses agree,

$$
 J_\rho(E)-S_\rho(B)=2\langle f,P_\rho1_B\rangle+
 \rho^2\|\Pi_2 f\|_2^2+\sum_{j\ge3}\rho^j\|\Pi_j f\|_2^2.
$$

The preceding estimates give a deficit at least $c\rho^2(D_0+b)$ for sufficiently small $|\rho|$. This implies the stated local result by $d\le\|h_0\|_2+b$ and $b^2\le b$.

## The remaining fixed dimensions

At half volume the full exterior ball has squared radius $t=2x_{n/2}(1/2)<n$ by the equal-height comparison. There are no free coordinates. Thus the local estimate applies also to the complement by taking complements of both sets. For a sequence approaching the quadratic maximum in fixed dimension, take a convergent subsequence of unit normalized second projections in the finite-dimensional polynomial space. The limit $Q$ is optimal, since the integral over the varying sets changes by at most the $L^2$ norm of the difference. If $s$ denotes its median, then

$$
 \int |Q-s|\,|1_{E_i}-1_{\{Q>s\}}|\,d\gamma_n
       =\mathcal T_{1/2}(Q)-\int_{E_i}Q\,d\gamma_n\to0 .
$$

No atom occurs at the threshold. The classification gives convergence in measure to the ball or its complement. Consequently sets outside both local neighborhoods have a fixed positive quadratic gap. Parseval with uniform $O(|\rho|^3)$ remainder there, and the local estimate inside, prove the desired comparison with constants depending on $n$. Take the minimum of these positive correlation thresholds for $n<N$ and the large-dimension threshold. For the deficit constant take the corresponding minimum using $n$ times each finite-dimensional constant. This yields the asserted absolute constants for every $n$.

## Reproduction

In the code directory run **node 157D-verify.cjs** for exact polynomial and rational identities involving determinants, Fourier coefficients, conditional variance and the deficit formula. The Fourier bounds, limiting steps and compactness argument require the analysis given here.

Run **node 157E-verify.cjs** for the coefficient losses, median correction, shifted conditional law and projection identities. These exact checks cover selected algebraic steps. No numerical value of the correlation bound or the starting dimension is needed or supplied.

Also run **node 157-verify.cjs** and **node 157F-verify.cjs** for the two-group algebra and finite tests of the pairing identity. The continuous pairing proof and the passage from fixed to unbounded dimension are analytic.

## Attribution within the study

**A288 and A292.** The limiting quadrant probability and truncation estimate in A292 concern half mass. The order of the deficit and the fixed-dimensional uniqueness of the ball and its complement are separate conclusions.

**A288 and A293.** A288 combines the large-dimensional estimate of A293 with a finite-dimensional sign and quantile argument. The two-sided estimate assumes a nonzero quadratic projection.

**A292 and A293.** The comparison independent of dimension and the stability estimate use a common truncation in reciprocal squared correlation. The inverse-dimension and distance exponents have different sharpness examples.
