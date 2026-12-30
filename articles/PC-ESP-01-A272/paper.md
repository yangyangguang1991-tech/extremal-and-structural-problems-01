# Projected induction under spherical moment constraints of arbitrary finite order

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A272

We obtain a sharp leading coefficient under moment constraints of any fixed finite order. A projection argument permits unequal limiting masses, without a rank assumption on derivatives of the moment map. The proof includes the local estimates used at each reduction in rank.

## The result

Use the ordinary volume $dV$ on the unit sphere $S^n$, $n\ge2$. Set

$$
 1<p<n,\qquad s=\frac{np}{n-p},\quad\alpha=\frac ps,\quad
 a=\frac{n-p}{p-1},\quad \kappa=K^p ,
$$

where $K$ is the sharp Euclidean constant in $\|f\|_s\le K\|\nabla f\|_p$. Write $E(v)=\int|\nabla v|^p\,dV$.

Fix an integer $\ell\ge1$. Write $\Theta=\Theta(\ell,\alpha,n)$ for the infimum of $\sum b_i^\alpha$ among discrete probabilities $\sum b_i\delta_{y_i}$ integrating all polynomial restrictions of degree at most $\ell$ as uniform spherical probability does. Let $u\in W^{1,p}(S^n)$ be nonzero and suppose $|u|^s dV/\|u\|_s^s$ has these same moments. Put $z=\|u\|_p/\|u\|_s$.

For $t>0$ small use $\mathcal L(t)=1+|\log t|$ and put

$$
 W(t)=
 \begin{cases}
 t^p,&s\le2,\\
 t^{2\alpha},&s>2,\ a>p,\\
 t^{2\alpha}\mathcal L(t)^{-2\alpha/p},&a=p,\\
 t^{2\alpha p/(p+2\alpha-2\alpha p/a)},&2\alpha<a<p,\\
 t^p\mathcal L(t)^{p/2},&a=2\alpha,\\
 t^p,&a<2\alpha .
 \end{cases}
$$

Set $W(0)=0$ and continue positively and continuously away from zero. Here $a=p$ is $n=p^2$ and $a=2\alpha$ is $n=2p-2$. If $s\le2$, then $p\le2n/(n+2)$ and $a>p$. If $a\le2\alpha$, then $p>2$ since $n>p$. The cases are therefore disjoint. Near zero $W$ is increasing and dominates $t^p$ up to a constant.

**Theorem.** There is a constant depending on $n,p,\ell$ and the fixed continuation of $W$ such that

$$
 \Theta\|u\|_s^p\le\kappa E(u)+C\|u\|_s^p W(z).
$$

The leading coefficient is sharp. In particular the power $p$ inequality with leading coefficient $\kappa/\Theta$ holds for $1<p\le2n/(n+2)$ and for $(n+2)/2<p<n$. For a pure power $W(z)=z^\theta$ near zero this also gives

$$
 \|u\|_s^\theta\le (K/\Theta^{1/p})^\theta\|\nabla u\|_p^\theta+C'\|u\|_p^\theta .
$$

Indeed $1-t^{\theta/p}\le C(1-t)$ for $0\le t\le1$ and the case $t\ge1$ is immediate, using $t=\kappa E(u)/(\Theta\|u\|_s^p)$. At $a=p$ one may take $\theta=2\alpha$ with the displayed logarithmic improvement in the normalized inequality. At $a=2\alpha$ one obtains every $0<\theta<p$.

For background see [Putterman's account of the Hang-Wang theorem and cubature](https://arxiv.org/pdf/2012.08109#page=3). [Zhou and Zou, Theorems 1.1, 1.2, 1.6 and Corollary 1.8](https://arxiv.org/pdf/2610.26691#page=6) give sharp results for particular moment orders, a transfer of failure at power $p$ and other remainder estimates. Under their unconstrained hypothesis the corollary gives powers $2p(n-p)/(2(n-p)+p^2)$ for $1<p\le2$ and $2\alpha$ for $p>2$. A full power classification with matching mass tests and designs appears in [companion note PC-ESP-01-A270](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A270/paper.md). The present theorem makes no such assumption and leaves the general optimal remainder open.

## The local estimate used below

For a nonnegative $v\in W^{1,p}(S^n)$ put

$$
 m=\int v^s\,dV,\quad z=\|v\|_p,\quad D=\kappa E(v)-m^\alpha,\quad
 V=\min_{y\in S^n}\int(1-x\cdot y)v^s\,dV .
$$

Consider sequences supported in a cap of fixed small geodesic radius $R$ about $\xi_0$ such that $v^s dV\rightharpoonup m_0\delta_{\xi_0}$, $m_0>0$, $z\to0$ and $D\to0$. We write $D_+=\max(D,0)$. Constants denoted by $C$ in the cap bounds can depend on $n,p,m_0$ but are uniform for small fixed $R$. A subscript allows additional dependence. The index from which a bound holds may depend on the chosen cap and sequence.

For all sufficiently small fixed $R$ we will use

$$
 V^\alpha\le C R^{2\alpha} D_++C_R W(z),\qquad D\ge-C W(z).
$$

We include its proof from [companion note PC-ESP-01-A273](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A273/paper.md), which also gives lower examples for the local problem. In this local part $z$ denotes the lower norm without division by the critical norm. The latter stays bounded above and away from zero.

We will also use $D\ge-CW(z)$. This follows from the unconstrained power classification of [Zhou and Zou, Theorem 1.1](https://arxiv.org/pdf/2611.41329#page=5) since the mass and energy stay between positive constants and the power inequalities can be converted smoothly to the $p$th power here. For $p\le2$ one can use power $p$. For $p>2$ with $a\ge p$ one can use power two. For $2<a<p$ the available power $2p/(p+2-2p/a)$ exceeds the power in $W$, by monotonicity of $x p/(p+x-xp/a)$ on $[2\alpha,2]$. At $a=2$ the power in $W$ is strictly below $p$, and at $a<2$ the unconstrained power $p$ is available.

## Projection and stability

We use the stereographic method of [Frank, Jin, Wang and Xiong, Section 2](https://arxiv.org/pdf/2610.20001#page=4). Project from a pole $\zeta$, put $b(y)=2/(1+|y|^2)$, $f(y)=b(y)^{n/s}v(x(y))$ and $Z_\zeta=\nabla\log|x-\zeta|^2$ on the sphere. Since $|x-\zeta|^2=2b(y)$,

$$
 \int_{\mathbb R^n}f^s=m,\qquad
 \int_{\mathbb R^n}|\nabla f|^p
 =\int_{S^n}|\nabla v+(n/s)v Z_\zeta|^p\,dV .
$$

For uniform $\zeta$, $\mathbb E Z_\zeta=0$ and $\mathbb E|Z_\zeta|^p<\infty$ since $p<n$. The formula holds for almost every pole by smooth approximation and convergence of the gradient expressions on the product space. For smooth functions the projected functions belong to the homogeneous Sobolev class, as seen by cutting off their $O(|y|^{-2n/s})$ tails. For poles on the opposite side of the support the formulas hold directly for Sobolev data in a bounded chart.

For the Taylor remainder of $|A+B|^p$ after the linear term use $C|B|^p$ when $p\le2$, and $C(|A|^{p-2}|B|^2+|B|^p)$ when $p>2$. These follow by integrating the derivative on $|B|\le|A|/2$ and by direct comparison otherwise. The linear term vanishes on averaging. Put $J=0$ for $p\le2$ and $J=\int|\nabla v|^{p-2}v^2\,dV$ otherwise. In the latter case $J\le E(v)^{1-2/p}z^2$. Each Euclidean deficit is nonnegative. Thus in a fixed positive-measure cap around the opposite pole we can choose a projection whose deficit is at most twice the full mean divided by the probability of that cap. In particular

$$
 0\le\delta=\kappa\int_{\mathbb R^n}|\nabla f|^p-m^\alpha
 \le C(D_++J+z^p)=o(1).
$$

In particular $\|f\|_p\asymp z$ and the chart has uniform metric bounds on the support.

Apply [Figalli and Zhang, Theorem 1.1](https://arxiv.org/pdf/2003.04037#page=3). The norms in the deficit stay between positive constants, so norm and power deficits are comparable. There is a Euclidean optimizer $U$ with

$$
 \begin{aligned}
 U(y)&=A\lambda^{-(n-p)/p}
 \big(1+|(y-y_*)/\lambda|^{p/(p-1)}\big)^{-(n-p)/p},\\
 e&=f-U,\qquad
 \|\nabla e\|_p^{\max(2,p)}+\|e\|_s^{\max(2,p)}\le C\delta .
 \end{aligned}
$$

Nonnegativity and the limiting mass give $0<c\le A\le C$. The $s$th power densities differ in $L^1$ by $o(1)$. The uniform chart bounds and concentration therefore force $\lambda\to0$ and $y_*$ to approach the image of $\xi_0$. Indeed a fixed fraction of the optimizer mass lies at distances comparable to $\lambda$, and a ball of radius $o(\lambda)$ holds vanishing mass. For fixed $R$ the support of $f$ is eventually contained in $B_{CR}(y_*)$. On the ball of radius $\lambda$ the optimizer has $L^p$ norm at least $c\lambda$, while the error has norm at most $C\lambda\|e\|_s=o(\lambda)$. In particular $\lambda\le Cz$.

Writing $r=|y-y_*|$, the optimizer for $r\ge\lambda$ satisfies

$$
 U\asymp\lambda^{a/p}r^{-a},\qquad
 |\nabla U|\asymp\lambda^{a/p}r^{-a-1},\qquad
 \int_{r>t}|\nabla U|^p\asymp(\lambda/t)^a\quad(t\ge\lambda).
$$

## Critical exponents at most two

Suppose $s\le2$. In this case $2\alpha\ge p$. Use the multiplier $q(x)=\min(1,(|x-\xi_0|/(2R))^{2/s})$. Its gradient is bounded by $C/R$ and it tends to zero in $L^s(v^s dV)$ along the sequence. Write $H=\int q^p|\nabla v|^p dV$. Convexity with weights $1-q^p,q^p$ gives

$$
 E((1-q^p)v)\le E(v)-H+p^p\int v^p|\nabla q|^p\,dV .
$$

At $q=0$ the inequality follows directly. The last integral is at most $C_R z^p$. To control the mass loss we need concentration on scale $z$. In the chosen chart the mass of $U^s$ outside radius $A_0 z$ about $y_*$ can be made arbitrarily small by increasing $A_0$, since $\lambda\le Cz$. Thus it is convenient to replace $\xi_0$ in the multiplier by $y=x(y_*)$ and $2R$ by $4R$. The same gradient bound and vanishing hold. For any fixed $\epsilon>0$ choose $A_0$ so the mass of $v^s$ outside chordal radius $A_0 z$ about $y$ is eventually below $\epsilon$. Since $q^p=O_{R,A_0}(z^{2\alpha})$ inside, we have

$$
 m^\alpha-\|(1-q^p)v\|_s^p
 \le C\int q^p v^s\,dV\le C_{R,A_0}z^p+C\epsilon^{1-\alpha}\|qv\|_s^p .
$$

The first inequality uses the positive limiting mass. Ordinary Sobolev gives $\|qv\|_s^p\le CH+C_R z^p$. Use the unconstrained sharp inequality at power $p$ on $(1-q^p)v$, then choose $\epsilon$ small to absorb the $H$ term. It follows that $H\le C D_++C_R z^p$. Since $1-x\cdot y=|x-y|^2/2$ and the multiplier is untruncated on the support,

$$
 V^\alpha\le C R^{2\alpha}\|qv\|_s^p
 \le C R^{2\alpha}D_++C_R z^p .
$$

## A localized estimate for the projection error

Suppose $p>2$ and $a<p$. The following argument uses the compact support method of [Frank and coauthors, Lemma 2.2 and its proof](https://arxiv.org/pdf/2610.20001#page=7). Retaining the radial integral when $a\ge2$ also isolates the single logarithm at $a=2$. Since $f=0$ outside $B_{CR}(y_*)$, stability and the tail integral give $(\lambda/R)^a\le C\delta$. On this ball

$$
 \int U^p\le C\lambda^a R^{p-a},\qquad
 \int |e|^p\le C R^p\delta,\qquad z^p\le C R^p\delta .
$$

The last inequality follows by addition and the tail bound. The projection formulas give

$$
 J\le C z^p+C\int_{r<CR}|\nabla f|^{p-2}f^2 .
$$

The part with $|\nabla e|^{p-2}$ is bounded by $C\delta^{(p-2)/p}z^2\le C R^2\delta$. For the part with $|\nabla U|^{p-2}$ split according to $f\le2U$ and $f>2U$. On the latter region, $f\le2|e|$ and $|\nabla U|/U\le a/r$. The integrand is at most $C r^{2-p}|e|^p$, whose integral is bounded by $C R^2\delta$ using the Euclidean Hardy inequality for $1<p<n$. On the former region the radial bound is

$$
 \int_{r<CR}|\nabla U|^{p-2}U^2
 \le C\left(\lambda^2+\lambda^a\int_\lambda^{CR} r^{1-a}\,dr\right).
$$

For $a<2$ this is $O(\lambda^a R^{2-a})=O(R^2\delta)$. Substituting and absorbing for small $R$ yields, with $L=1+|\log\lambda|$,

$$
 \delta\le
 \begin{cases}
 C D_+,&a<2,\\
 C(D_++\lambda^2 L),&a=2,\\
 C(D_++\lambda^2),&2<a<p .
 \end{cases}
$$

At $a<2$ the projection estimate before replacing $D$ by $D_+$ also implies $D>0$ eventually. Indeed the mean Euclidean deficit is at most $D+C(J+z^p)$ and at least a fixed multiple of the selected deficit by the selection rule. Since $(\lambda/R)^a\le C\delta$, this deficit is nonzero.

## Annular control when the critical exponent exceeds two

Now $s>2$, so $2\alpha<p$. For each $t\ge\lambda$ we claim, on the annulus $A_t=\{t<r<2t\}$,

$$
 \begin{aligned}
 \|e\|_{L^s(A_t)}^p+t^{-p}\|e\|_{L^p(A_t)}^p
 &\le C\delta &&(p\ge2),\\
 &\le C\big(\delta+\delta^{p/2}(\lambda/t)^{a(1-p/2)}\big)
 &&(p<2).
 \end{aligned}
$$

For $p\ge2$ this follows directly by stability and Hölder. To verify the second line we need more than the unweighted norm estimate. Expand $\kappa\int|\nabla f|^p-\|f\|_s^p$ at $U$. The linear terms cancel by stationarity. The remainder of $\|\cdot\|_s^p$ is bounded by $C\|e\|_s^2\le C\delta$. Indeed the segment stays away from zero in $L^s$, and twice differentiating $\int |U+\theta e|^s$ gives a bound by $s(s-1)\|U+\theta e\|_s^{s-2}\|e\|_s^2$. The lower Taylor bound for the gradient is $c(|\nabla U|+|\nabla e|)^{p-2}|\nabla e|^2$, by integrating the smallest Hessian eigenvalue of $|\cdot|^p$ along the segment, with zero assigned to the zero pair. Thus

$$
 \int_{\mathbb R^n} (|\nabla U|+|\nabla e|)^{p-2}|\nabla e|^2\le C\delta .
$$

For $H_t=\int_{r>t}|\nabla e|^p$, Hölder gives

$$
 H_t\le C\delta^{p/2}\big(H_t+(\lambda/t)^a\big)^{1-p/2}.
$$

Splitting according to which summand is larger yields the desired expression for $H_t$. For the annular function bounds use the exterior Hardy estimate

$$
 \int_{r>t}|e|^p r^{-p}\le (p/(n-p))^p H_t .
$$

To see it, integrate the divergence of $(y-y_*)r^{-p}$ against $|e|^p$. The inner boundary term is nonpositive, and Hölder finishes the estimate. One may first take smooth compactly supported data and then approximate in the homogeneous space. This gives the annular $L^p$ bound and the ordinary Sobolev inequality on the rescaled unit annulus gives the $L^s$ bound. This proves the claim with constants independent of $t$.

## The fractional moment

Measure distances from $x(y_*)$. On the support, chordal distance is at most $Cr$. The optimizer contributes on each annulus $\|U\|_{L^s(A_t)}^p\asymp(\lambda/t)^a$. The preceding estimate and weighted arithmetic-geometric mean give $\|f\|_{L^s(A_t)}^p\le C(\delta+(\lambda/t)^a)$. Inside radius $\lambda$ use bounded mass. By subadditivity of the power $\alpha$, summing the annuli $t=2^j\lambda$ up to $CR$ gives for $a>2\alpha$

$$
 V^\alpha\le C R^{2\alpha}\delta+C\lambda^{2\alpha}.
$$

For $a\le2\alpha$ we have $p>2$ and use the full $L^s$ bound on $e$ before summing. The radial density of the rescaled $U^s$ at large radius $r'$ has order $(r')^{-1-n/(p-1)}$. Consequently

$$
 V^\alpha\le C R^{2\alpha}\delta+
 \begin{cases}
 C\lambda^a L^\alpha,&a=2\alpha,\\
 C R^{2\alpha-a}\lambda^a,&a<2\alpha ,
 \end{cases}
 \qquad L=1+|\log\lambda|.
$$

In the strict last case $(\lambda/R)^a\le C\delta\le C D_+$, so no lower-order error is needed. If $a>p$ then $a>2\alpha$ and $z^{\min(p,2)}\le z^{2\alpha}$ for small $z$. Thus $\lambda\le Cz$ and the projection estimate suffice in this case.

For $2\alpha\le a\le p$ put $X=\lambda^{2\alpha}$ if $a>2\alpha$ and $X=\lambda^a L^\alpha$ at equality. For $a=p$ we have $2\alpha<\min(2,p)$, so the direct projection error $C z^{\min(p,2)}$ is bounded by $C W(z)$ even with the inverse logarithm. For $a<p$ and $p>2$ use the localized projection estimate, observing $\lambda^2 L=o(X)$. For $a<p$ and $p\le2$ there is only a $z^p$ error. Altogether

$$
 \delta\le C(D_++W(z)+X),\qquad
 V^\alpha\le C R^{2\alpha} D_++C W(z)+C X .
$$

It remains to treat $X>R^{2\alpha}D_+$ and $X>W(z)$, so $\delta\le C_R X$.

## Recovering the scale from the lower norm

Take $T=\tau\lambda X^{-1/a}$ with a small fixed $\tau>0$ depending on $R$. Then $T/\lambda\to\infty$ and $T\to0$, using the logarithm in the equality case. On each annulus with $\lambda\le t\le T$,

$$
 \int_{A_t}U^p\ge c\,t^p(\lambda/t)^a,\qquad
 \delta/(\lambda/t)^a\le C_R\tau^a .
$$

In both annular estimates above the error divided by $t^p(\lambda/t)^a$ tends uniformly to zero as $\tau\downarrow0$ in the sense of these upper bounds. In particular we may arrange $\|e\|_{L^p(A_t)}\le\|U\|_{L^p(A_t)}/2$. There is no need for the annulus to be inside the support of $f$.

For $a<p$ take $t=T$ to get

$$
 z^p\ge c_R\lambda^p X^{-(p-a)/a}.
$$

If $a>2\alpha$ this gives $X\le C_R z^{2\alpha p/(p+2\alpha-2\alpha p/a)}$. If $a=2\alpha$ it gives $X\le C_R z^p L^{p/2}$, and $z^p<X=\lambda^a L^\alpha$ implies $L\le C\mathcal L(z)$ by taking logarithms.

For $a=p$, sum instead over all disjoint dyadic annuli with $\lambda\le t\le T$. Each contributes at least $c\lambda^p$ and there are at least $c L$ such annuli eventually. Hence $z^p\ge c\lambda^p L$. Since $\lambda\le Cz$, $L\ge c\mathcal L(z)$ for small $z$. This gives the inverse logarithm in $W$ and completes the bound.

## A finite-dimensional estimate with errors

Return to the global problem with $u\ge0$ normalized by $\|u\|_s=1$, so $z=\|u\|_p$. Take any $C^2$ map $\Phi:S^n\to\mathbb R^d$ with $\|\Phi\|_\infty\le1$ and fixed bounds through order two. For an orthogonal projection $P$, $L\ge1$ fixed and $c=1/4$, define for a probability $\mu$

$$
 \mathcal A_P(\mu)=\inf_\nu
 \left[\sum_i b_i^\alpha+L|Pe|^\alpha+c|e|\right],
 \qquad e=\int\Phi\,d(\mu-\nu),\quad \nu=\sum b_i\delta_{y_i}.
$$

Candidates are arbitrary finite nonnegative atomic measures including zero, with no mass constraint. Extend by $m^\alpha\mathcal A_P(\mu/m)$ for total mass $m>0$, and by zero at zero mass. Expressed in the original units the last penalty is then $c m^{\alpha-1}|e|$ and the other terms are unchanged in form.

Choose $\tau>0$ so small that $L(2\tau)^\alpha+c<1/2$ and a continuous nondecreasing $h_0$ equal to $1/2$ up to $\tau/2$ and to one from $\tau$ onward. Write

$$
 E_P(u)=\int h_0(|P\Phi(x)|)|\nabla u|^p\,dV .
$$

We prove uniformly over projections and the indicated maps that

$$
 \mathcal A_P(u^s dV)\le\kappa E_P(u)+C W(z).
$$

Induct on the rank of $P$. At rank zero the empty measure costs at most $1/4$. As $z\to0$ the unconstrained inequality at power $\min(p,2)$ gives $\liminf\kappa E_P(u)\ge1/2$. Away from zero $W(z)$ has a positive minimum on the bounded range allowed by Hölder, which covers the other case.

## Equality in the concentration limit

We recall the measure argument used in the induction.

Suppose $u\ge0$, $\|u\|_s=1$, $z=\|u\|_p\to0$ and $E(u)$ stays bounded. Pass to weak measure limits $u^s dV\rightharpoonup\mu$ and $|\nabla u|^p dV\rightharpoonup\nu$. Applying the sharp unconstrained inequality at power $\min(p,2)$ to $\chi u$ and taking limits for each smooth multiplier $\chi$ gives

$$
 \left(\int|\chi|^s d\mu\right)^\alpha\le\kappa\int|\chi|^p d\nu .
$$

The gradient error is bounded in $L^p$ by $z\|\nabla\chi\|_\infty$. By approximation for the joint finite measure $\mu+\nu$ the same holds for indicator functions. Thus $\mu$ is purely atomic. A nonatomic part of fixed positive mass could be divided into arbitrarily many sets of equal mass, forcing $\nu(S^n)$ to be infinite. For $\mu=\sum b_i\delta_{\xi_i}$ on distinct points we have $\nu(\{\xi_i\})\ge b_i^\alpha/\kappa$ and $\sum b_i^\alpha<\infty$.

Assume the claim at all smaller ranks and suppose at the current rank a sequence satisfies

$$
 \mathcal A_P(u^s dV)>\kappa E_P(u)+L_jW(z),\qquad L_j\to\infty.
$$

The maps and projections may vary. The empty candidate gives a uniform bound, so $z\to0$ and the energies stay bounded. Pass to convergent projections $P_\infty$, uniformly convergent maps $\Phi_\infty$ and the measure limits just described, taking the weighted energy to converge as well. Put $t_i=|P_\infty\Phi_\infty(\xi_i)|$. Uniform convergence of the weights and continuity for each fixed finite candidate give

$$
 \begin{aligned}
 \sum h_0(t_i)b_i^\alpha
 &\le\lim\kappa E_P(u)
 \le\limsup\mathcal A_P(u^s dV)\\
 &\le\mathcal A_{P_\infty}(\mu)
 \le\sum h_0(t_i)b_i^\alpha .
 \end{aligned}
$$

The limiting functional uses $\Phi_\infty$. For the last inequality discard the atoms with $t_i\le2\tau$ and keep the others, which have weight one. Each discarded term costs at most $L t_i^\alpha b_i^\alpha+c b_i\le (L(2\tau)^\alpha+c)b_i^\alpha$ by subadditivity. This is strictly below $h_0(t_i)b_i^\alpha$. Infinite retained sets can first be truncated with errors going to zero. Equality throughout forces every $t_i>2\tau$.

The vectors $\Phi_\infty(\xi_i)$ are linearly independent. Any finite relation would let us perturb those masses in both directions by sufficiently small multiples of the relation. The full moment stays unchanged. Strict concavity would lower the cost in at least one direction, also after truncating any remote tail with sufficiently small error. Thus there are $k\le d$ atoms. Equality and the positive lower bound of the weight also force $\nu$ to consist exactly of the gradient masses $b_i^\alpha/\kappa$ at these points.

## Reducing the rank

Select indices $I$ giving a basis of the span of the projected limiting vectors. It is nonempty. For points $y_i\to\xi_i$ to be fixed below, set

$$
 F=\operatorname{span}\{P\Phi(y_i):i\in I\},\qquad P'=P-\Pi_F ,
$$

where $\Pi_F$ is orthogonal projection. Independence persists with bounded inverse on the span. Thus $P'$ is a projection of lower rank and $P'\Phi(\xi_i)\to0$ for every $i$. On disjoint caps of fixed sufficiently small radius $3R$ centered at the $\xi_i$, we have eventually

$$
 h_0(|P\Phi|)=1,\qquad h_0(|P'\Phi|)=1/2.
$$

This follows by the common derivative bound and $t_i>2\tau$. Elsewhere the second weight is no larger than the first. Constants may now depend on the fixed limiting data. All choices of $R$ below are fixed before taking the sequence limit.

Let $r_i$ denote geodesic distance to $\xi_i$. On $r_i\le R$ take $\eta_i=1$, on $R<r_i<2R$ take $\eta_i=1-((r_i-R)/R)^p$ and use zero elsewhere. Let $\chi$ be zero inside all $2R$ caps, increase linearly out to $3R$ and equal one beyond. Set

$$
 v_i=\eta_i u,\quad w=\chi u,\quad B_i=\{3R/2<r_i<3R\},
 \quad H=\sum_i\int_{B_i}|\nabla u|^p dV.
$$

Write $m_i=\int v_i^s dV$, $m=\int w^s dV$. Use the unit direction of $\int x v_i^s dV$ for $y_i$, realizing the minimum $V_i$ of the local moment. Since $m_i\to b_i>0$, these choices indeed converge to $\xi_i$.

For $t=(r_i-R)/R$ on the inner transition, convexity gives

$$
 |\nabla((1-t^p)u)|^p\le(1-t^p)|\nabla u|^p+p^p R^{-p}u^p .
$$

On the outer transition use $\tfrac12|\nabla(\chi u)|^p\le\tfrac34|\nabla u|^p+C_pR^{-p}u^p$. Hence with $c_0=\min(2^{-p},1/4)$,

$$
 \sum_i E(v_i)+E_{P'}(w)+c_0 H\le E_P(u)+C_R z^p .
$$

The gradient limit and the fixed cutoffs give $E(w)\to0$, $D_i=\kappa E(v_i)-m_i^\alpha\to0$, while $m\to0$ by concentration.

## Transition masses and their moments

Let $q_i$ be the integral of $(1-\eta_i^s-\chi^s)u^s$ on the $3R$ cap and $q=\sum q_i\to0$. On $R<r_i\le3R/2$ we have $\eta_i\ge1-2^{-p}$ and $1-x\cdot y_i\ge c'R^2$ eventually. On $B_i$ the rescaled Sobolev estimate reads

$$
 \left(\int_{B_i}u^s\,dV\right)^\alpha
 \le C\int_{B_i}|\nabla u|^p\,dV+C R^{-p}\int_{B_i}u^p\,dV .
$$

Normal coordinates and scaling from a fixed annulus make the first coefficient uniform. By subadditivity these two regions give

$$
 q^\alpha\le C R^{-2\alpha}\sum_i V_i^\alpha+C H+C_R z^p .
$$

Place the retained and transition masses at $y_i$. We have

$$
 \int\Phi u^s\,dV=\sum_i(m_i+q_i)\Phi(y_i)+\int\Phi w^s\,dV+e_0,
 \quad |e_0|\le C\sum_i V_i+C R q .
$$

Indeed $\int(x-y_i)v_i^s dV=-V_i y_i$, and the integrated quadratic Taylor error is $O(V_i)$ after radial extension of $\Phi$. On the transition use the Lipschitz bound. The local estimate gives

$$
 V_i^\alpha\le C R^{2\alpha}(D_i)_++C_R W(z),
 \qquad (D_i)_+\le D_i+C W(z).
$$

Here $\|v_i\|_p\le z$, and the finitely many limiting masses are positive. We conclude

$$
 |e_0|^\alpha\le C R^\alpha\left(\sum_i(D_i)_++H\right)+C_R W(z).
$$

## Using the lower rank and adjusting the weights

If $m>0$ apply the lower-rank assertion to $w/m^{1/s}$, approximate the infimum to within $W(z)$ in original units and rescale the masses. With $e=\int\Phi w^s dV-\sum_j a_j\Phi(x_j)$ this gives

$$
 \sum_j a_j^\alpha+L|P'e|^\alpha+c m^{\alpha-1}|e|
 \le\kappa E_{P'}(w)+C W(z).
$$

We justify the uniform remainder under rescaling. Write $y=\|w\|_p\le z$ and $t=y/m^{1/s}$, which is bounded. For $t$ away from zero, $m^\alpha W(t)\le C y^p\le C W(z)$. Near zero, for a pure power $\theta\le p$ the multiplier of $y^\theta$ is $m^{(p-\theta)/s}\le1$. The positive logarithmic power is controlled by $\mathcal L(t)\le\mathcal L(y)$. For the inverse logarithm the ratio to $W(y)$ is bounded by

$$
 m^{(p-2\alpha)/s}\big(1+|\log m|/s\big)^{2\alpha/p},
$$

uniform because $p>2\alpha$ in that case. This proves the asserted scaling by monotonicity near zero. When $m=0$ use the empty candidate and $e=0$, omitting the last penalty. In every case $e\to0$.

Solve on the basis $I$ for real numbers $\Delta_i$ with

$$
 \sum_{i\in I}\Delta_i P\Phi(y_i)=\Pi_F e,\qquad
 \sum_{i\in I}|\Delta_i|\le C|e|.
$$

Take $\Delta_i=0$ otherwise. The masses $m_i+q_i+\Delta_i$ are eventually positive. Use these at $y_i$ together with the lower-rank atoms. Merging repeated points can only lower the cost. The full error is $e_0+e-\sum\Delta_i\Phi(y_i)$ and the projected error is $P e_0+P'e$. Local Lipschitz continuity of the power at positive masses gives

$$
 \begin{aligned}
 \mathcal A_P(u^s dV)
 &\le\sum m_i^\alpha+\sum a_j^\alpha+L|P'e|^\alpha+
 C|e|+C q+C|e_0|^\alpha\\
 &\le\sum m_i^\alpha+\kappa E_{P'}(w)+C q+C|e_0|^\alpha+C W(z).
 \end{aligned}
$$

Indeed $c m^{\alpha-1}\to\infty$ along positive remaining masses and absorbs the fixed multiple of $|e|$. Inserting the energy inequality gives

$$
 \begin{aligned}
 \mathcal A_P(u^s dV)&\le \kappa E_P(u)-\sum_i D_i-\kappa c_0 H\\
 &\quad+C R^\alpha\left(\sum_i(D_i)_++H\right)+Cq+C_R W(z).
 \end{aligned}
$$

Choose $R$ small to absorb the $R^\alpha$ term. With $R$ fixed, $q^\alpha\le C_R(\sum (D_i)_++H+W(z))$ by the transition estimate. Hence $q=q^{1-\alpha}q^\alpha$ can also be absorbed eventually. Negative parts of the $D_i$ cost at most $C W(z)$. The resulting fixed remainder contradicts $L_j\to\infty$ and proves the uniform assertion.

## Restoring exact moments

Let $H$ be the vector whose entries form a basis of the zero-mean polynomial restrictions of degree at most $\ell$. Choose $B_0$ large so $\Phi=(1,H)/B_0$ has norm at most one and take $P=I$. The target is $M=(1,0)/B_0$. The convex hull of the values of $H$ contains zero in its interior. Otherwise a nonzero linear combination would be nonnegative everywhere and have mean zero, contradicting independence. Consequently the cone of $\Phi$ contains a neighborhood of $M$.

For an atomic candidate with small nonzero error $e=M-\int\Phi\,d\nu$ put $t=C_*|e|<1$. Multiply its masses by $1-t$. The missing moment is $t(M+(1-t)e/t)$. Choose $C_*$ large enough that the parenthesis lies in the neighborhood. By the finite-dimensional convex hull theorem it can be filled after multiplication by $t$ with at most $d+1$ nonnegative atoms of total mass $O(t)$ by the constant coordinate. Their power cost is at most $C|e|^\alpha$. With zero error nothing needs to be added. For large error choose $L$ so that $L|e|^\alpha\ge\Theta$, finite by the same convex hull theorem. Choosing this fixed $L$ also larger than the small-error constant gives $\mathcal A_I\ge\Theta$ on the required probabilities. Since $E_I\le E$, the theorem follows.

## Sharpness

For a finite exact probability $\sum b_i\delta_{y_i}$ rotate any nonnegative radial spherical function $w$ to centers $y_i$, obtaining $w_i$. Put $U=(\sum b_i w_i^s)^{1/s}$. The integrals of a zero-mean polynomial against the rotated densities are polynomial restrictions of the same degree bound in the center by the Funk-Hecke formula, with zero mean by rotation. Thus $U$ obeys the constraints. The chain rule for the finite $\ell^s$ norm and $s>p$ give

$$
 \|U\|_s=\|w\|_s,\qquad E(U)\le\sum b_i^\alpha E(w),
 \qquad \|U\|_p^p\le\sum b_i^\alpha\|w\|_p^p .
$$

Use a radial Euclidean optimizer rescaled into normal coordinates and cut off inside a fixed cap. Its normalized energy tends to $1/\kappa$ and its lower norm to zero by scaling and tail integrability, or by first cutting off the Euclidean function and then concentrating it. Finally take power sums approaching $\Theta$. Countably atomic probabilities can be truncated and corrected by the preceding cone argument at a vanishing extra cost. This proves sharpness of the leading coefficient and completes the analytic argument. The sharper local obstructions impose no corresponding necessity on the general global remainder by this proof.
