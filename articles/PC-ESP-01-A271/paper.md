# Local second moments of near extremizers for a spherical Sobolev inequality

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A271

The second moment of a localized near optimizer enters quadratically when a limiting cubature formula has equal masses. We bound its square with a term quadratic in the positive Sobolev error and explicit lower-norm scales. The borderline at $n=p^2$ uses a sum over disjoint annuli.

## Local estimate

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

**Squared moment estimate.** Let $\mathcal L(z)=1+|\log z|$. The following bounds hold on the above sequences.

$$
 \begin{aligned}
 V^2&\le C D_+^2+C_R B(z)^2,\\
 B(z)&=
 \begin{cases}
 z^p,&p<2\ \text{or}\ (p,n)=(2,3),\\
 z^2,&p\ge2,\ a>p,\\
 z^2\mathcal L(z)^{-2/p},&p\ge2,\ a=p,\\
 z^{2p/(p+2-2p/a)},&p>2,\ 2<a<p,\\
 z^p\mathcal L(z)^{(p-2)/2},&p>2,\ a=2,\\
 0,&p>2,\ a<2 .
 \end{cases}
 \end{aligned}
$$

In particular $V^2\le o(1)D_++C_R z^\rho$ with $\rho=2$ for $p\le2$, $\rho=p$ for $p>2$, $a\le2$, $\rho=2p/(p+2-2p/a)$ for $2<a<p$, and $\rho=4$ for $p>2$, $a\ge p$. The logarithm at $a=2$ disappears in this weaker statement since $z^{2p}\mathcal L(z)^{p-2}=o(z^p)$.

## A two-sided multiplier

For every $p$ under consideration,

$$
 V\le C(D_++z^{\min(p,2)}).
$$

Use the unconstrained sharp inequality at power $\min(p,2)$ from [Zhou and Zou, Theorem 1.1](https://arxiv.org/pdf/2611.41329#page=5). For bounded mass and energy it yields $\|w\|_s^p\le\kappa E(w)+C\|w\|_p^{\min(p,2)}$ by raising to a power at least one on a bounded interval.

Let $\bar x=m^{-1}\int x v^s\,dV$, $X=x_j-\bar x_j$, $b_\pm=1\pm X/4$ and $w_\pm=b_\pm^{1/p}v$. Since $b_\pm\in[1/2,3/2]$, uniform strict convexity of $t^{s/p}$ on this interval and the zero mean of $X$ against $v^s$ give

$$
 \|w_\pm\|_s^p\ge m^\alpha+c\int X^2 v^s\,dV .
$$

The linear terms in the expansions of the two gradient powers at $b_\pm^{1/p}\nabla v$ equal $v|\nabla v|^{p-2}\nabla v\cdot\nabla b_\pm$, with value zero at a critical point. They cancel in the sum. Taylor remainders are bounded by $Cv^p$ if $p\le2$, and by $C(|\nabla v|^{p-2}v^2+v^p)$ otherwise, as follows by splitting at half the length of the base vector. Hölder and bounded energy give total integral $O(z^{\min(p,2)})$. Summing over coordinates gives the claimed bound since the total variance is $m(1-|\bar x|^2)\ge m(1-|\bar x|)=V$. This settles the first two cases.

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

## Recovering an unsquared scale

Consider the remaining cases with $p\ge2$ and $a\le p$. Among them, $a<2$ requires $p>2$. The compact support result of [Frank, Jin, Wang and Xiong, Lemma 2.2](https://arxiv.org/pdf/2610.20001#page=7) for limiting mass $m_0$ gives $D>0$ and $V=o(D)$ after fixing a sufficiently small cap. Choose the cap radius strictly below their threshold so its closure lies in an allowed open cap. This settles that case.

For $2\le a\le p$, the optimizer density has finite scaled second moment since $n/(p-1)>2$. Using $x(y_*)$ as a test center and $|f|^s\le C(U^s+|e|^s)$ on the bounded chart gives

$$
 V\le C(\lambda^2+\delta^{s/p}).
$$

For every $T\ge\lambda$ integration over $T<r<2T$ gives

$$
 \int_{T<r<2T}U^p\ge c\lambda^a T^{p-a},
 \qquad \int_{T<r<2T}|e|^p\le C T^p\delta.
$$

Thus when $\delta(T/\lambda)^a$ is small enough, the $L^p$ norm of $f$ on this annulus is at least half that of $U$. This comparison, related to [Zhou and Zou, Section 3](https://arxiv.org/pdf/2611.41329#page=29), is valid even if $f$ vanishes on part of the annulus.

If $a=p$ and $D_+\ge z^2$ use the multiplier estimate. Otherwise $\delta\le C z^2$ by projection. Take dyadic $T$ from $\lambda$ up to $\tau\lambda z^{-2/p}$, with $\tau>0$ fixed sufficiently small. There are at least $c\mathcal L(z)$ disjoint annuli, each contributing at least $c\lambda^p$ to $\|f\|_p^p$. Hence $\lambda^2\le C z^2\mathcal L(z)^{-2/p}$, and $\delta^{s/p}$ is of smaller order. This proves the asserted inverse logarithm.

Finally let $2\le a<p$, and set $L_0=L$ for $a=2$, $L_0=1$ otherwise. We have $\delta\le C(D_++\lambda^2 L_0)$. Since $(\lambda^2 L_0)^{s/p}=o(\lambda^2)$, if $D_+\ge\lambda^2$ then $V\le C D_+$. Otherwise $V\le C\lambda^2$ and we take $T=\tau\lambda^{1-2/a}L_0^{-1/a}$. The annular estimate gives

$$
 z^p\ge c\lambda^{p+2-2p/a}L_0^{-(p-a)/a}.
$$

When $a>2$ this proves the claimed power bound immediately. At $a=2$ the conclusion is immediate if $\lambda^2\le z^p$, and otherwise $L\le C\mathcal L(z)$ follows by taking logarithms. This proves $V\le C z^p\mathcal L(z)^{(p-2)/2}$ in the remaining case. Squaring completes the estimate.

## Scope

The constants in the local comparison are analytic. At $n=3p-2$ the squared moment bound is compatible with failure of the sharp unconstrained inequality at outer power $p$. The application to equal limiting masses is in [companion note PC-ESP-01-A270](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A270/paper.md). A different power of the moment and lower examples for that power are treated in [companion note PC-ESP-01-A273](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A273/paper.md).
