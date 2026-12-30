# Fractional powers of local second moments and sharp logarithmic factors on small spherical caps

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A273

For concentrating spherical Sobolev near optimizers we control a fractional power of the second moment. The estimates distinguish the logarithmic factors at $n=p^2$ and $n=2p-2$. A family of truncated optimizers proves local sharpness in the range specified below.

## Statement

Use the ordinary volume $dV$ on the unit sphere $S^n$, $n\ge2$. Set

$$
 1<p<n,\qquad s=\frac{np}{n-p},\quad\alpha=\frac ps,\quad
 a=\frac{n-p}{p-1},\quad \kappa=K^p ,
$$

where $K$ is the sharp Euclidean constant in $\|f\|_s\le K\|\nabla f\|_p$. Write $E(v)=\int|\nabla v|^p\,dV$.

For a nonnegative $v\in W^{1,p}(S^n)$ put

$$
 m=\int v^s\,dV,\quad z=\|v\|_p,\quad D=\kappa E(v)-m^\alpha,\quad
 V=\min_{y\in S^n}\int(1-x\cdot y)v^s\,dV .
$$

Consider sequences supported in a cap of fixed small geodesic radius $R$ about $\xi_0$ such that $v^s dV\rightharpoonup m_0\delta_{\xi_0}$, $m_0>0$, $z\to0$ and $D\to0$. We write $D_+=\max(D,0)$. Constants denoted by $C$ in the cap bounds can depend on $n,p,m_0$ but are uniform for small fixed $R$. A subscript allows additional dependence. The index from which a bound holds may depend on the chosen cap and sequence.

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

**Theorem.** For every sufficiently small fixed $R$ one has eventually

$$
 V^\alpha\le C R^{2\alpha} D_++C_R W(z),\qquad D\ge-C W(z).
$$

For $s>2$, $a\ge2\alpha$, replacing $W$ by any $o(W)$ in the first estimate cannot work with $C$ uniform in $R$. In contrast, for $a<2\alpha$ one can omit the $W$ term in that estimate. The result is used for general moments in [companion note PC-ESP-01-A272](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A272/paper.md). The square in [companion note PC-ESP-01-A271](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A271/paper.md) has different scaling.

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

## Necessity for the local estimate

For $s>2$ and $a\ge2\alpha$ the order of $W$ cannot be reduced to $o(W)$ in the stated local estimate with arbitrarily small caps. To prove this, use geodesic coordinates at $\xi_0$ and the radial optimizer $U$ above with fixed amplitude and center zero. For small $\lambda$ cut it off smoothly at radii $T,2T$, with derivative bounded by $C/T$. For $a\ge p$ choose fixed $T<R/3$. For $2\alpha<a<p$ choose $T=\lambda^{1-2\alpha/a}$. For $a=2\alpha$ take $T=L^{-1/2}$. In all cases $T/\lambda\to\infty$, and the support is eventually in the cap.

The mass concentrates at the center with positive limit. Radial symmetry gives the minimizing center exactly. Integrating over the core and the annuli up to $T$ gives

$$
 \begin{aligned}
 V^\alpha&\asymp X,\quad
 X=\begin{cases}\lambda^{2\alpha},&a>2\alpha,\\
 \lambda^a L^\alpha,&a=2\alpha,\end{cases}\\
 z^p&\asymp
 \begin{cases}
 \lambda^p,&a>p,\\
 \lambda^p L,&a=p,\\
 \lambda^a T^{p-a},&a<p .
 \end{cases}
 \end{aligned}
$$

Indeed an annulus of radius $t\ge\lambda$ contributes order $t^p(\lambda/t)^a$ to the lower norm power and order $t^2(\lambda/t)^{a/\alpha}$ to the second moment before raising it to $\alpha$. At $a=2\alpha$ the number of dyadic annuli is comparable to $L$. These estimates give $W(z)\asymp X$.

For the deficit, the gradient tail and cutoff annulus cost $O((\lambda/T)^a)$, and the omitted critical mass costs $O((\lambda/T)^{a/\alpha})$. Radial gradients in normal coordinates have their Euclidean length, and the volume density differs from one by $O(r^2)$. Up to radius $T$ its error in the energy is bounded by

$$
 C\left(\lambda^2+\lambda^a\int_\lambda^T t^{1-a}dt\right)
$$

and in mass by $O(V)$. Since the uncut Euclidean deficit vanishes, these comparisons give $|D|\le C X$. For $a\ge p$ the fixed-cutoff errors with constants depending on $T$ are $o(X)$, since $a\ge p>2\alpha$ and $2>2\alpha$. In the two shrinking-cutoff cases the constants are independent of the prescribed cap radius. The lower comparison $V^\alpha\ge cX$ also has $c$ independent of small fixed $R$ for sufficiently small $\lambda$. Choosing $R$ so that the coefficient on $D_+$ cannot absorb this lower bound proves necessity. In particular the logarithmic power $p/2$ at $n=2p-2$ is forced locally. This argument does not show that any global constrained remainder has the same obstruction.
