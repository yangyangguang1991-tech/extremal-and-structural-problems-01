# Small-correlation cylinders and the first displacement of a switching curve

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A294

For volumes in compact subintervals below one half, we classify the optimal rank for small nonzero correlation in every ambient dimension. The adjacent switch curves move to larger volumes. We compute their derivatives with respect to squared correlation and obtain the first-order asymptotic with a relative error of order $1/k$.

## Setting

Let $X,Y$ be independent standard Gaussian vectors in $\mathbb R^n$. Write $\gamma_n$ for their common law. For $0<|\rho|<1$ set

$$
 \begin{aligned}
 P_\rho f(x)&=\mathbb E f(\rho x+\sqrt{1-\rho^2}Y),\\
 S_\rho(E)&=\langle 1_E,P_\rho 1_E\rangle,\qquad m(E)=\int_E x\,d\gamma_n,\\
 J_\rho(E)&=S_\rho(E)-\rho|m(E)|^2 .
 \end{aligned}
$$

[Heilman's research statement, Conjecture 4](https://stevenheilman.org/~heilman/recentv13.pdf#page=12) asks about round cylinders for symmetric sets at positive correlation. See [Heilman's paper](https://arxiv.org/pdf/1511.00382#page=5) for the one-dimensional low-correlation result and the obstruction to using only balls and their complements of the full ambient dimension in general. All equality statements here are modulo null sets.

For volume $0<a<1/2$ write $B_k(a)$ for the exterior of an origin-centered ball in $k$ active directions, with the remaining coordinates free. For the integrated standardized gamma tails $T_p$ defined below set $\tau_0=0$ and let $\tau_j$ be the unique intersection volume of $T_{j/2}$ and $T_{(j+1)/2}$. We prove $\tau_j\uparrow1/2$ strictly.

**Theorem.** At fixed $0<a<1/2$ and for $0<|\rho|<\rho_a$ independently of $n$, the maximum of $J_\rho$ at volume $a$ in dimension $n$ is $S_\rho(B_k(a))$ with

$$
          \tau_{j-1}<a\le\tau_j,\qquad k=\min(j,n).
$$

Only the rotations of this exterior cylinder maximize. More generally on a compact interval $I\subset(0,1/2)$ there is $s_I>0$ such that for every $a\in I$, $0<s=\rho^2<s_I$ use the rule

$$
          \tau_{j-1}(s)\le a\le\tau_j(s),\qquad k=\min(j,n).
$$

Use every resulting rank in case of ties, identifying duplicates. The nearby switch curves are analytic, with $\tau_k(0)=\tau_k$ and $\tau_k'(0)=d_k>0$ satisfying $\sqrt{\pi k}\,d_k\to1$. Only switches on a slightly enlarged interval need be moved. The same classification applies to ordinary stability on sets of zero mean vector, and on all measurable sets when $\rho<0$. Above half volume take complements. Half volume requires a separate estimate, developed in [companion note PC-ESP-01-A288](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A288/paper.md). No uniform statement at either endpoint of $(0,1/2)$ is inferred by compactness.

The arguments about the quadratic functional, compactness and shape are shared with [companion note PC-ESP-01-A290](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A290/paper.md), [companion note PC-ESP-01-A287](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A287/paper.md) and [companion note PC-ESP-01-A286](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A286/paper.md). We give all needed proofs. The only finite calculation required for the general order of the switches is the critical threshold enclosure.

The local estimate and degree-four comparison also occur in [companion note PC-ESP-01-A291](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A291/paper.md).

## Hermite expansion

Let $\Pi_j$ be the orthogonal projection onto total Hermite degree $j$. Applying $P_\rho$ to the generating function $\exp(v\cdot x-|v|^2/2)$ replaces $v$ by $\rho v$. Thus $P_\rho=\sum_{j\ge0}\rho^j\Pi_j$ by Hermite completeness, and $\|\Pi_1 1_E\|_2^2=|m(E)|^2$. The unit vectors of degree two are $(x^\top Cx-\operatorname{tr} C)/\sqrt2$ with $C$ symmetric of unit Frobenius norm. This gives $\|\Pi_2 1_E\|_2^2=\mathcal W(E)/2$ and, uniformly in dimension at volume $a$,

$$
 J_\rho(E)=a^2+\rho^2\mathcal W(E)/2+O(|\rho|^3)
$$

by Parseval. Here $\mathcal W(E)=\|\int_E(xx^\top-I)d\gamma_n\|_{\rm F}^2$.

## Quadratic comparison used below

The following reduction is included so that the noise argument can be checked independently. We write $B_{k,a}$ for the centered ball in $k$ dimensions of Gaussian mass $a$. The notation $B_k(a)$ refers to the exterior cylinder.

**Fixed-dimension theorem.** For $0<a\le1/2$,

$$
 \max_{\gamma_n(E)=a}\mathcal W(E)=2\max_{1\le k\le n} T_{k/2}(a)^2 .
$$

Here $T_p(a)$ is the integrated upper tail of a standardized gamma law, defined below. For $a<1/2$ the equality sets are the rotations of $B_{k,1-a}^c\times\mathbb R^{n-k}$ for maximizing ranks $k$, modulo null sets. For $a=1/2$ they are precisely the full-dimensional ball and its complement. For volumes above one half take complements. The input set may be arbitrary.

**All-dimensions theorem.** For $0<a<1$ write $b=\min(a,1-a)$ for the smaller volume. Then

$$
 W_*(a):=\sup_{n,E:\ \gamma_n(E)=a}\mathcal W(E)=
 2\sup_{k\ge1}T_{k/2}(b)^2
$$

with $T_p$ defined below. For $b<1/2$ the supremum is attained at finite rank. The smaller side of an equality set is, up to null sets and rotation, the exterior of a round cylinder of optimal rank. At half volume $W_*(1/2)=1/\pi$ and no finite-dimensional set attains it. As $\varepsilon=1/2-b\downarrow0$ every optimal rank $k$ satisfies

$$
 k\varepsilon^2\longrightarrow25/(36\pi),\qquad
 W_*(a)=1/\pi-\tfrac65\varepsilon^2+o(\varepsilon^2).
$$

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

## Passage to unbounded rank

Use $p=k\alpha$, $u=p^{-1/2}$ and $z=\Phi^{-1}(1-a)$, with $\Phi,\varphi$ the standard normal distribution and density. Uniformly for $z$ in a compact set,

$$
 y_p=\frac{x_p(a)-p}{\sqrt p}=z+(z^2-1)u/3+O(u^2).
$$

For detail, Stirling expansion of the standardized gamma density on $|y|\le p^{1/20}$ gives

$$
 \varphi(y)\left[1+u(y^3/3-y)+O(u^2(1+|y|^6))\right].
$$

Indeed the log correction follows by expanding $(p-1)\log(1+uy)-y/u+y^2/2$ and the normalizing constant, and the cubic correction is uniformly small on this interval. Outside it, use the moment generating function $e^{-s\sqrt p}(1-s/\sqrt p)^{-p}$ with $s=\pm p^{1/20}/2$ for an $O(e^{-c p^{1/10}})$ probability bound. Integrate and invert using positivity of the limiting density on compact intervals. Hence

$$
 \begin{aligned}
 \log(T_p(a)/\varphi(0))
 &=p[\log(1+u y_p)-u y_p]-u^2/12+O(u^6)\\
 &=-z^2/2+zu/3+O(u^2).
 \end{aligned}
$$

For $a<1/2$ some finite rank strictly exceeds the limit $\varphi(z)$, so a maximum exists at finite rank. At half volume every finite rank has

$$
 T_p(1/2)\le \frac{p^{p-1/2}e^{-p}}{\Gamma(p)}<\varphi(0).
$$

For the strict comparison the logarithm of the middle expression has second derivative $1/p+1/(2p^2)-\sum_{j\ge0}(p+j)^{-2}<0$ by the strict trapezoidal upper bound for the integral of $(p+x)^{-2}$. Its limit is finite by Stirling, so it increases strictly toward that limit.

As $\varepsilon=1/2-a\downarrow0$, any optimal rank tends to infinity by this strict inequality and continuity at every fixed rank. For $z,u\to0$ the same expansions give

$$
 \begin{aligned}
 \log(T_p(a)/\varphi(0))
 &=-z^2/2+zu/3-5u^2/36+o(z^2+u^2)\\
 &=-3z^2/10-\tfrac5{36}(u-6z/5)^2+o(z^2+u^2).
 \end{aligned}
$$

Indeed $y_p=z-u/3+O(uz^2+u^2)$ suffices at this order. Rounding $1/[\alpha(6z/5)^2]$ to a nearest integer gives $u/z\to6/5$. An unbounded ratio along an optimizing sequence would admit a subsequence tending to infinity, whose loss is asymptotic to $5u^2/36$, contradicting this trial. For bounded ratios the completed square forces $u/z\to6/5$. Since $z\sim\sqrt{2\pi}\varepsilon$, we obtain

$$
 k\varepsilon^2\to\frac{25}{72\pi\alpha},\qquad
 2\sup_{j\ge1}T_{j\alpha}(a)^2
 =\frac1\pi-\frac65\varepsilon^2+o(\varepsilon^2).
$$

## Compactness with varying ambient dimension

The weak-limit representation below is classical. [Bogachev, Kosov, Nourdin and Poly, Theorem 1.2](https://arxiv.org/pdf/1305.5990#page=2) give a vector version and credit the scalar result to Arcones, with earlier work by Sevastyanov. See also [Nourdin and Poly, Theorem 3.1](https://arxiv.org/pdf/1205.2684#page=5) and their [erratum](https://doi.org/10.1214/ECP.v17-2383). We include the scalar argument to track the limiting coefficients. We then use optimality to rule out both an independent Gaussian remainder and an infinite sequence of nonzero coefficients.

Fix $0<a<1/2$, set $F_*=\sqrt{W_*(a)/2}$ and let $\mathcal W(E_j)\to W_*(a)$ at fixed volume $a$. Eventually $C_{E_j}\ne0$. Diagonalize its unit normalization, order by decreasing absolute eigenvalue, multiply the eigenvalues by $\sqrt2$ and pad with zeros. The corresponding

$$
 X_j=\sum_i\lambda_{ji}(Y_i-1/2),\quad \sum_i\lambda_{ji}^2/2=1
$$

satisfy $\mathbb E[X_j1_{E_j}]\to F_*$ and $\mathcal T_a(X_j)\to F_*$. Pass to a subsequence with coordinatewise limits $\lambda_i$. Then

$$
 X_j\Rightarrow X=\sigma Z+\sum_i\lambda_i(Y_i-1/2),\qquad
 \sigma^2=1-\sum_i\lambda_i^2/2 ,
$$

where $Z$ is an independent standard Gaussian and the series converges in $L^2$. Indeed beyond $m$ every coefficient is at most $\sqrt{2/(m+1)}$ in modulus. For fixed frequency $v$ the log characteristic function of the remainder is

$$
 -\tfrac14v^2\sum_{i>m}\lambda_{ji}^2+O_v(m^{-1/2})
$$

by Taylor expansion of $-iv\lambda/2-\tfrac12\log(1-iv\lambda)$. Take the limits first in $j$, then in $m$.

These limiting laws have continuous distributions strictly increasing inside their support. For a nonzero gamma term condition on the rest. The translated open half-lines where the conditional density is positive fill the interior up to the essential endpoint, with a positive probability of covering each interior point. The Gaussian case is immediate. Thus quantiles converge, and uniform integrability gives $\mathcal T_a(X)=F_*$. Conversely every law of this form is approximable by finite admissible sums. Truncate the series and replace the missing variance, including $\sigma^2$, by a large block of equal gamma coefficients. The central limit theorem and the vanishing $L^2$ tail give the claim. Hence $X$ maximizes in this entire class.

## Excluding infinitely many active coefficients

Otherwise group the equal nonzero coefficients into $u_i(V_i-p_i)$ with positive half-integer shapes. Each group is finite and infinitely many distinct values occur. The one-group variation above applies with the rest fixed and the full sum renormalized. For any finite subset $I$ of at least three groups add an independent $u_iG_1$ to each selected group. At the quantile $s$ the density $h_I$ satisfies

$$
             h_I(s)=F_*,\qquad h_I'(s)=h_I''(s)=0
$$

by the finite convolution identities.

In fact $\sum_i |u_i|<\infty$. Otherwise choose finite sets containing the first three groups whose signed sums diverge to one infinity. Centered added terms have uniformly bounded total variance since $\sum_i u_i^2<\infty$. The first three enlarged groups have a fixed bounded continuous convolution density vanishing at infinity. Convolving it with the remaining tight centered laws and translating by a diverging amount gives $h_I(s)\to0$, a contradiction.

Enlarge the first $m$ groups and let $m\to\infty$. The limiting sum exists by absolute summability of the shifts and square summability of centered scales. The fixed three enlarged groups have characteristic function $O(|v|^{-9/2})$, so their density and first two derivatives are continuous, bounded and vanish at infinity by Fourier inversion. Weak convergence of the remainder passes all three identities to the density $h_\infty$.

Write $h_\infty=A*B$ with $A$ the first enlarged density. The rest $B$ is log concave as a pointwise limit of finite enlarged convolutions, including the Gaussian when present. Keep the second and third enlarged terms fixed in this limit. Their convolution and first derivative are continuous and bounded, so $B$ is continuously differentiable with bounded derivative. Its derivative is integrable by unimodality. At $s$ the curvature covariance formula applies pointwise. The first score strictly decreases and the second is nondecreasing as a function of the integration variable. Zero covariance forces the second score to be constant throughout the open overlap. Its value is zero since $h_\infty'(s)=0$. But the overlap in the variable of $B$ is the intersection of its positive interval with an open half-line. At least one end then reaches its support endpoint or infinity. Constancy at a positive height up to that end violates continuity or integrability. Thus the covariance is negative, a contradiction.

## Excluding a Gaussian remainder

If only finitely many groups remain and $\sigma>0$, the pure Gaussian is excluded by the strict finite-rank trial above. Varying the Gaussian coefficient gives $g(s)=F_*$ by Gaussian integration by parts. For three or more groups the enlarged convolution including the Gaussian contradicts negative log curvature as before. For exactly two groups $h=g_{12}$ satisfies

$$
 F_*=g(s)=h(s)+(u_1+u_2)h'(s)+u_1u_2h''(s)=F_*+u_1u_2h''(s),
$$

again impossible. We give the one-group argument next.

## Excluding a single finite group mixed with a Gaussian

Suppose $X=\sigma Z+v(V-q)$, with $Z$ standard normal independent of $V\sim G_q$, $\sigma>0$, $v\ne0$, $q$ a positive half-integer and $\sigma^2+qv^2=1$. Suppose it attains the all-rank maximum $F$ in a class allowing Gaussian and gamma summands. Such a mixture can be approximated by replacing the Gaussian with a large standardized gamma group, using the central limit theorem and uniform integrability. Thus the admissible tests below preserve the all-rank upper bound.

Let $g$ be its density and $h=g_v$ the enlarged density. Varying both coefficients and integrating by parts in the Gaussian and gamma variables gives $g(s)=h(s)=F$ at the upper quantile $s$. Since $g=h+v h'$, the mode of $h$ is $s$ and $g'(s)=v h''(s)\ne0$ by the curvature formula.

For independent $W=\sqrt2(G_{1/2}-1/2)$ introduce

$$
 X_t=\sqrt{\sigma^2-t^2}\, Z+v(V-q)+tW .
$$

The threshold expectation $J(b,y)=\mathbb E(\sqrt b Z+v(V-q)-y)_+$ satisfies $\partial_b J=\partial_{yy}J/2$ by differentiation of the Gaussian kernel. For $b$ near $\sigma^2$ the first $y$ derivative is bounded and higher derivatives are uniformly bounded by derivatives of a Gaussian density. Taylor expansion using the first two moments of $W$ therefore gives

$$
 \mathbb E J(\sigma^2-t^2,y-tW)
 =J(\sigma^2,y)-\tfrac16t^3\mathbb E W^3\,g'(y)+O(t^4).
$$

The same holds after one $y$ derivative, since $W$ has finite fourth moment. The new quantile is $s+O(t^3)$ as $g(s)>0$, so moving it changes the objective by $O(t^6)$. Thus $\mathcal T_a(X_t)=F-t^3\mathbb E W^3\,g'(s)/6+O(t^4)$. Since $\mathbb E W^3\ne0$ one sign improves the value. This excludes the mixture.

## Recovering the set in eigenvector coordinates

We have $\sigma=0$ and a finite optimizer, hence exactly one positive group of optimal rank $k$. Coordinatewise convergence with equality of norms now gives strong $\ell^2$ convergence. In a common Gaussian product space $X_j\to X$ in $L^2$. Put $E_*=\{X>s\}$. Equal volumes give

$$
 \mathbb E[|X-s|1_{E_j\triangle E_*}]
      =F_*-\mathbb E[X1_{E_j}]\to0 .
$$

Since $\Pr(|X-s|\le\eta)\to0$ as $\eta\downarrow0$, the symmetric difference tends to zero in measure. Eventually $n_j\ge k$ by convergence of the first $k$ coefficients. The rotation diagonalizes $C_{E_j}$, so all mixed second moments between the first $k$ coordinates and the rest vanish exactly.

## Strict bounds on the radius

[Heilman, Theorem 1.7](https://arxiv.org/pdf/1511.00382#page=7) gives a direction of strict improvement for a ball or its complement in dimension $k\ge2$ when its squared radius exceeds $k+2$. The argument below also treats the endpoint $k+2$ and tests a perturbation in an extra dimension.

At an optimal rank $k$ write $p=k/2$, $X=(G_p-p)/\sqrt p$, $x=x_p(a)$ and $s=(x-p)/\sqrt p$. The active squared radius is $t=2x$. Use $g_j$ for the density with shape raised by $j$ while leaving the scale and centering fixed. Then $g_1(s)=F=T_p(a)$ and $g_0(s)=pF/x$.

Take a spare independent $W=\sqrt2(G_{1/2}-1/2)$. Before variance normalization,

$$
 \mathcal T_a(X+\epsilon W)=F+\epsilon^2g_0(s)/2
             -\epsilon^3\mathbb E[W^3]g_0'(s)/6+O(\epsilon^4).
$$

Taylor expand $C_X(y-\epsilon W)$ near $s$ with bounded derivatives up to order four on an interior neighborhood. The part with displacement greater than half the neighborhood width is negligible by the exponential tail and the Lipschitz bound. The probability expansion gives a quantile change $O(\epsilon^2)$ and substituting it costs only $O(\epsilon^4)$ in the objective. Division by $\sqrt{1+\epsilon^2}$ excludes $x<p$. For $x=p$ the quadratic term cancels but $g_0'(s)\ne0$ since the log derivative of the original gamma density at $p$ is $-1/p$. One sign of $\epsilon$ improves the value. This proves $t>k$.

For $k\ge2$ take a unit tangent $U=\sum_{i\le k} b_i(Y_i-1/2)$ with $\sum b_i=0$, $\sum b_i^2/2=1$. Given $G_p=\sum_iY_i$, the proportions have the Dirichlet law with parameters $1/2$. The conditional mean of $U$ is zero, and its next two moments are

$$
 \frac{G_p^2}{p(p+1)},\qquad
 \frac{G_p^3\sum_i b_i^3}{p(p+1)(p+2)}.
$$

These follow by expanding and using $\mathbb E\prod_i(Y_i/G_p)^{d_i}=\prod_i(1/2)_{d_i}/(p)_{\sum d_i}$ with rising factorials, from the simplex integral. Hence

$$
 \mathcal T_a(X+\epsilon U)
 =F+\epsilon^2g_2(s)/2-\epsilon^3\left(\sum_i b_i^3\right)g_3'(s)/6+O(\epsilon^4).
$$

Indeed for fixed proportions the sum is multiplied by a positive scale bounded away from zero. Differentiating the threshold expectation twice gives the conditional second moment times density and a third differentiation gives minus the threshold derivative of the conditional third moment times density. Equivalently differentiate the tail integral with its moving endpoint. The quantile again moves by $O(\epsilon^2)$. Now $g_2(s)=Fx/(p+1)$ so $x\le p+1$. At equality $g_3'(s)\ne0$ since the raised law has mode at original argument $p+2$. If $k\ge3$, normalize $(1,1,-2,0,\ldots)$ to give a nonzero cubic sum, contradicting optimality after normalization.

For $k=2$, equality would give $a=e^{-2}$. For a standard normal $Z$,

$$
 \Pr(|Z|>3/2)<0.134<e^{-2}<0.136<\Pr(|Z|>1).
$$

For instance integrate the Taylor polynomials of $e^{-z^2/2}$ through powers 8 and 9 of $z^2/2$ for upper and lower bounds, using $3.141<\pi<3.142$ and $2.718<e<2.719$. Thus $1/2<x_{1/2}(a)<9/8$ and

$$
 T_{1/2}(a)>\sqrt{2/\pi}\sqrt{9/8}\,e^{-9/8}>2e^{-2}=T_1(a).
$$

For the second inequality square and use $e^{7/4}>16\pi/9$ by the positive series through degree five. This rules out the remaining equality. We have $t<k+2$ whenever $k\ge2$. There is no such bound required for the single active coordinate.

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

From now on the shape grid is $p_k=k/2$. To replicate the finite part of the critical threshold proof, run **python shape-bound.py** in the code directory.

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

## Resolving a tie by degree four

Write $B_k(a)=\{\sum_{i=1}^kx_i^2>2x_{k/2}(a)\}$ for an exterior cylinder. Suppose at $a=\tau_k$ the ranks with shapes $p=k/2$ and $q=p+1/2$ tie for the quadratic optimum. Put $c_r=x_r(a)-r$. We show $0<c_p<c_q<1$.

First $\Pr(G_r>r)$ increases strictly with $r$. The density of $y=\log(G_r/r)$ is proportional to $\exp(-r V(y))$ with $V(y)=e^y-1-y$. At a level $w>0$ the two roots $v,-u$ have $u>v>0$ since $\sinh v>v$. The negative-to-positive conditional odds are $(e^v-1)/(1-e^{-u})$. Their logarithmic derivative in $w$ is

$$
 1/[4\sinh^2(v/2)]-1/[4\sinh^2(u/2)]>0.
$$

Increasing shape reweights the level by a strictly decreasing exponential. Its covariance with the decreasing conditional probability of the positive side is strictly positive, proving the assertion. For $z\ge0$ the density ratio of $G_q-q$ to $G_p-p$ has positive log derivative $(1+z)(1/(p+z)-1/(q+z))$. The ratio of their upper tails therefore also increases, being an average of that ratio over $[z,\infty)$. It exceeds one at zero. As $c_p>0$ by the strict radius result, we obtain $c_p<c_q$. Since $k+1\ge2$ we have $c_q<1$, which also handles a tie involving rank one.

The invariant directions at degrees two and four in $k$ coordinates have unit polynomials

$$
 \frac{u-k}{\sqrt{2k}},\qquad
 \frac{u^2-2(k+2)u+k(k+2)}{\sqrt{8k(k+2)}} .
$$

Indeed a rotation-invariant polynomial depends only on $u=|z|^2$, and the norms and orthogonality follow from $\mathbb E u^j=2^j(k/2)_j$. Integrating on $u>t=2x_p(a)$ by parts gives

$$
 R_p(a):=\frac{\|\Pi_4 1_{B_k(a)}\|_2^2}{\|\Pi_2 1_{B_k(a)}\|_2^2}
       =\frac{(t-k-2)^2}{4(k+2)}=\frac{(1-c_p)^2}{2(p+1)} .
$$

In fact the integrals of the two unnormalized numerators are $2tw(t)$ and $2tw(t)(t-k-2)$. Thus $R_p>R_q$. The cylinders have no odd contributions and the remaining terms are $O(|\rho|^6)$. At a quadratic tie the smaller rank wins by at least a positive constant times $|\rho|^4$ for sufficiently small nonzero $|\rho|$.

## A finite choice of ranks near each fixed volume

Fix $a_0\in(0,1/2)$ and let $K$ be its one or two all-dimension quadratic ranks. Put $m=\max K$. For $n\ge m$ the local estimate holds for all $k\in K$ at nearby $a$, in eigenvector coordinates for $C_E$. The radius bounds are strict at $a_0$. The density and kernel derivative bounds, shell endpoint losses and the gap $\beta-2w(t)L$ persist on a small closed interval. Thus both the neighborhood and the correlation bound can be chosen uniformly there.

Outside the union of these neighborhoods the quadratic score is separated below $2\max_{k\in K}T_{k/2}(a)^2$ for all $a$ close enough to $a_0$. To see this, otherwise take $a_i\to a_0$ and offending sets with projected norm approaching the reference from below or better. For any unit quadratic polynomial $Q$ in the second degree,

$$
 |\mathcal T_{a_i}(Q)-\mathcal T_{a_0}(Q)|\le\sqrt{|a_i-a_0|}
$$

by nesting its quantile events and Cauchy-Schwarz. Hence the norms necessarily converge to the maximum at $a_0$. Use the original normalized second projections $Q_i$ in their own eigenvector bases. The compactness proof at $a_0$ gives strong $L^2$ convergence along a subsequence to an optimal quadratic form $Q$ of a rank in $K$. With upper $a_0$-quantile $z$,

$$
 \int |Q-z|\,|1_{E_i}-1_{\{Q>z\}}|\,d\gamma
 =\mathcal T_{a_0}(Q)-\int_{E_i}Q\,d\gamma+z(a_i-a_0)\to0.
$$

There is no atom at $z$. Adjusting the reference volume back to $a_i$ costs $|a_i-a_0|$ in symmetric difference. This contradicts failure of the neighborhood condition. Thus the uniform Hermite remainder rules out all other sets for small nonzero $|\rho|$.

For $n<m$ the sole quadratic winner at $a_0$ in the available dimension is rank $n$, by the order of the switches. If $n\ge2$, then $a_0>\tau_{n-1}$ and

$$
       2x_{n/2}(a_0)<2x_{n/2}(\tau_{n-1})<n+2 .
$$

The last bound follows from all-rank optimality at $\tau_{n-1}$. No lower bound on the squared radius is needed in the absence of free coordinates, and for $n=1$ no trace-free part occurs. Thus the local argument is again uniform near $a_0$. For the gap outside the neighborhood, unit quadratic forms now have compact coefficient space, and the same weighted symmetric-difference argument applies to their subsequential limit. There are just finitely many $n<m$. This proves the reduction near $a_0$.

## An analytic curve at each quadratic tie

Use $p=k/2$, $q=p+1/2$, $c_p(a)=x_p(a)-p$, $v_p(a)=c_p(a)/\sqrt p$, $s=\rho^2$. By the degree-four calculation,

$$
 F_k(a,s)=\frac{S_{\sqrt s}(B_k(a))-a^2}{s}
 =T_p(a)^2\left[1+sR_p(a)\right]+O_k(s^2).
$$

The extension at $s=0$ is real analytic near each $0<a<1$. Replace the exterior by the interior using complementation and scale the two copies of the ball to unit radius. The Jacobian and Gaussian kernel are analytic in a small complex neighborhood of the positive radius and zero correlation, uniformly on the fixed integration region. The quantile is analytic by the positive density, and odd powers of $\rho$ vanish.

At $a=\tau_k$ write $T=T_p(a)=T_q(a)$. Since $T_p'(a)=v_p(a)$ by the quantile formula,

$$
 \partial_a(F_k-F_{k+1})(a,0)=2T(v_p-v_q)<0.
$$

For strictness, differentiate the shape identity to obtain

$$
 \partial_a\partial_p\log T_p(a)
 =\frac{\mathbb E[-W\ell'(x_p(a)W)]}{p f_p^0(x_p(a))}>0.
$$

The bound $|y\ell'(y)|\le1/e$ justifies differentiation. Integrate from $p$ to $q$ at the tie. Thus by the analytic implicit function theorem there is one local crossing, with the smaller rank winning to its left, and

$$
 \tau_k(s)=\tau_k+d_k s+O_k(s^2),\qquad
 d_k=\frac{T(R_p-R_q)}{2(v_q-v_p)}>0 .
$$

The numerator is positive by the strict degree-four comparison. On a slightly enlarged compact interval inside $(0,1/2)$ only finitely many switches occur. Choose disjoint neighborhoods of these points and a finite subcover by the single-winner neighborhoods on the remaining compact set. Decrease the common correlation bound to preserve the order and the local comparisons. This gives the asserted rule, including at a fixed quadratic tie, where the moving switch lies to its right. Complementation and the sign of the removed first-degree term give the claims about ordinary stability.

## Asymptotic speed

Take $a=\tau_k$ and $p\le r\le q$. There exists $r_*\in(p,q)$ with $a=a_*(r_*)$. Uniformly for $0\le c\le5/8$ the Taylor bounds in the threshold calculation give

$$
 G(r,r+c)=1/2+(1/12-c/6)/r+O(r^{-2}).
$$

Thus $c_{r_*}(a)=1/2+O(1/r_*)$. With $a$ held fixed and $c=c_r(a)$ in $[2/5,3/5]$, we obtain

$$
 \begin{aligned}
 D_r&=\partial_r\log T_r(a)=(1/12-c/6)/r^2+O(r^{-3}),\\
 \partial_r x_r(a)&=\frac{r+c}{c}\,[\log(1+c/r)+\delta(r)-D_r]
 =1+\frac{c/2+1/6}{r}+O(r^{-2}).
 \end{aligned}
$$

Indeed the trapezoidal recurrence for $\delta$ gives $\delta(r)=1/(12r^2)+O(r^{-3})$ by replacing $(r+j+t)^{-3}$ by $(r+j)^{-3}$ with total error $O(r^{-3})$ and comparing to the integral. Starting at $r_*$, a derivative of $c$ bounded by $C/r$ cannot take it out of this interval over a distance at most $1/2$ for large $p$. Therefore uniformly

$$
 c=1/2+O(1/r),\quad
 \partial_r c=\frac5{12r}+O(r^{-2}),\quad
 \partial_r R_r=-\frac1{3r^2}+O(r^{-3}),\quad
 \partial_r v_r=\frac1{6r^{3/2}}+O(r^{-5/2}).
$$

For the last two derivatives use $R_r=(1-c)^2/[2(r+1)]$ and $v_r=c/\sqrt r$. Integrating and using $T=(2\pi)^{-1/2}(1+O(1/p))$ by Stirling gives

$$
                  d_k=\frac1{\sqrt{\pi k}}\left(1+O(k^{-1})\right).
$$

This estimate concerns the derivative at zero. The local Taylor remainder in $s$ can depend on rank.

## Reproducing the switch enclosures

The following integers $l,m$ mean $\tau_k\in10^{-10}(l,l+1)$ and $d_k\in10^{-10}(m,m+1)$.

$$
 \begin{array}{r|rr@{\quad}r|rr}
 k&l&m&k&l&m\\ \hline
 1&1749846659& 977436155&6&3230211308&1367085922\\
 2&2322744535&1239568920&7&3343348814&1347350748\\
 3&2670710967&1340371455&8&3437294213&1323697900\\
 4&2911308267&1375169578&9&3516913972&1298317963\\
 5&3090344531&1378901824&10&3585507960&1272441668
 \end{array}
$$

Run **node 157H-verify.cjs** in the code directory. For $x>0$ write $U=e^{-x}x^p/\Gamma(p+1)$. Then $T_p=\sqrt p\,U$ at upper mass $\Pr(G_p>x)$ and the lower mass is $U\sum_{j\ge0}x^j/(p+1)_j$ by integration by parts. Once the subsequent ratios are below $1/2$, the last retained term bounds the remainder. All interval endpoints are multiples of $10^{-36}$. The code uses an alternating arctangent enclosure in Machin's formula, square roots by integer bounds, and the positive exponential series at $x/k\le4$ followed by reciprocation. Combining the small factors with the gamma recurrence encloses $U$. The script checks both initial signs, bisects each switch interval using enclosed quantiles, and bounds the speed formula over the full resulting interval, verifying the signs of both differences. These ten enclosures are separate from the proof of the general speed law.

## Reproduction and scope

In the code directory run **node 157-verify.cjs**, **node 157F-verify.cjs** and **node 157G-verify.cjs**. The first checks rational identities including the compressed trace, enlargement kernels and mode derivatives. Its last asymptotic identities are additional checks. The second tests the two-sign average and tail slope comparisons on finite integer grids. The third checks algebra for the reflected law and convolution, including 1200 terms of the power comparison. The series proof for all indices, conditional differentiation, curvature and global sign conclusions are analytic.
