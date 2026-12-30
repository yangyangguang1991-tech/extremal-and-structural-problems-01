# Relative entropy and negative Sobolev norm bounds for the logarithmic HLS deficit

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A279

We compare the logarithmic Hardy-Littlewood-Sobolev deficit on $S^n$, $n\ge2$, with two distances to conformal densities. A common centering parameter minimizes both. For $n\ge3$ a direct density argument at subcritical maxima also proves the centered inequality.

## Theorem

Use uniform probability $\sigma$, kernels acting with respect to $\sigma$ and

$$
 \begin{aligned}
 K(x,y)&=\tfrac n2(M-\log(1-x\cdot y)),\qquad M=\int\log(1-x\cdot y)\,d\sigma(x),\\
 B_z(x)&=\left(\sqrt{1-|z|^2}/(1-z\cdot x)\right)^n,\qquad |z|<1 .
 \end{aligned}
$$

For any finite-entropy probability density $f$ put $H(f)=\int f\log f$, $H(f\mid b)=\int f\log(f/b)$, $\mathcal K(f)=\langle f,K f\rangle$ and $D(f)=H(f)-\mathcal K(f)$. Then

$$
 D(f)\ge\tfrac12\min_z H(f\mid B_z),\qquad
 D(f)\ge\min_z\mathcal K(f-B_z).
$$

Both coefficients are sharp. Equality in either occurs precisely at a conformal density $B_z$. In particular $D(f)\ge\tfrac14\inf_z\|f-B_z\|_1^2$. The latter coefficient is improvable. Compare [Carlen, Theorem 5.1](https://arxiv.org/pdf/2312.00614#page=16) on $S^2$ and [companion note PC-ESP-01-A282](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A282/paper.md) for a further estimate. The quadratic distance uses the conformal inverse on differences of equal mass, distinct from the inverse spectral Laplacian power in higher dimensions.

## Spectral normalization

Write $\lambda_k=k(k+n-1)$, $P_k=(k)_n$ with rising factorials, $k\ge1$. For a uniform coordinate $t$ let

$$
 M=\mathbb E\log(1-t),\qquad K(x,y)=\tfrac n2(M-\log(1-x\cdot y)).
$$

The eigenvalues of $K$ are zero on constants and $n!/(2P_k)$ in degree $k$. Indeed, with normalized zonal harmonic $Z_k(1)=1$ and $v=(n-2)/2$, Jacobi's Rodrigues formula reads

$$
 (1-t^2)^v Z_k(t)=\frac{(-1)^k}{2^k(v+1)_k}
 \frac{d^k}{dt^k}(1-t^2)^{v+k}.
$$

Integrating by parts $k$ times against $(1-t)^{-s}$ for $s$ near zero leaves a beta integral, with all boundary terms zero. Division by the degree-zero integral gives

$$
 \frac{\mathbb E[(1-t)^{-s} Z_k(t)]}{\mathbb E[(1-t)^{-s}]}
 =\frac{(s)_k}{(n-s)_k}.
$$

Differentiate at zero and use the spherical harmonic addition formula. The degree-$k$ projection kernel is $d_k Z_k(x\cdot y)$ with $d_k=(2k+n-1)(k+n-2)!/[k!(n-1)!]$. Thus $|Z_k|\le1$. With all inverses taken to annihilate constants,

$$
 \begin{aligned}
 \tfrac{n!}{2}(-\Delta)^{-n/2}&=K+R,\\
 R(x,y)&=\sum_{k\ge1}\frac{n(2k+n-1)}{2\lambda_k}
 \left(\frac{P_k}{\lambda_k^{n/2}}-1\right) Z_k(x\cdot y).
 \end{aligned}
$$

This remainder is positive semidefinite and continuous. Pairing factors gives, for $a_n=n(n-1)(n-2)/12$,

$$
 0\le\log\frac{P_k}{\lambda_k^{n/2}}
 =\tfrac12\sum_{j=0}^{n-1}\log\left(1+\frac{j(n-1-j)}{\lambda_k}\right)
 \le\frac{a_n}{\lambda_k}.
$$

The uniform tail after degree $L$, $L^2\ge a_n$, is at most $n a_n/L^2$ by $e^z-1\le2z$ on $[0,1]$, $(2k+n-1)/\lambda_k\le2/k$ and $\sum_{k>L}k^{-3}\le1/(2L^2)$.

## Entropy and localization

For finite-entropy probabilities put $H(g)=\int g\log g$, $\mathcal K(g)=\langle g,Kg\rangle$, $D(g)=H(g)-\mathcal K(g)$, with $0\log0=0$. We use

$$
 D(g)\ge0.
$$

Indeed normalize the sharp spherical HLS inequality of [Frank and Lieb, Theorem 2.2](https://arxiv.org/pdf/1010.5821#page=3) for kernel $|x-y|^{-\lambda}$ by the value on constants. Differentiate at zero from the right and multiply by $n$. The norm squared on the right has exponent $2n/(2n-\lambda)$ and gives $H$. For bounded densities this follows by domination near zero. For general densities truncate and renormalize, adding a constant to make the kernel nonnegative before using monotone convergence. In particular all absolute integrals are finite, also for cross terms by taking the average of two densities. The same truncation gives $\mathcal K(g-h)\ge0$ for two such densities by spectral positivity.

If every chordal ball of fixed radius $r$ has mass at most $b$, then for $0<t<1$,

$$
 \mathcal K(g)\le(b/t)H(g)+C_{r,t,n}.
$$

Off the diagonal neighborhood the kernel is bounded. In it use $tK(x,y)g(y)\le g(y)\log g(y)-g(y)+e^{tK(x,y)}$. The exponential is uniformly integrable in $y$ since $K=n\log(1/|x-y|)+\mathrm{const}$. Integrating against $g(x)$ gives the factor $b$ on positive entropy and the negative part costs at most $1/e$ before division by $t$. For centered probabilities $b\le1/(2-r^2/2)$ by integrating $1+x\cdot\xi$ at a cap center $\xi$. Choosing $b<t<1$ yields $H(g)\le C_n(1+D(g))$ in that case.

## The unique centering parameter

For $z=\rho e$ in the open unit ball, $|e|=1$, $a=e\cdot x$, use

$$
 T_z x=\frac{(a-\rho)e+\sqrt{1-\rho^2}(x-ae)}{1-\rho a},\qquad
 B_z(x)=\left(\frac{\sqrt{1-|z|^2}}{1-z\cdot x}\right)^n .
$$

Directly $T_0$ is the identity, $T_z^{-1}=T_{-z}$ and

$$
 1-T_zx\cdot T_zy=(B_z(x)B_z(y))^{1/n}(1-x\cdot y).
$$

The differential limit gives Jacobian $B_z$. Under $h=(T_z)_*g$ both $H$ and $\mathcal K$ change by $-\int g\log B_z$, so $D$ is invariant. Here and below a density also denotes its probability measure. The map $z\mapsto-\int T_z x\,g(x)\,d\sigma(x)$ extends continuously as the identity on the boundary by dominated convergence and absence of atoms. A nonvanishing map would give a retraction after radial normalization. Thus one can choose $h$ with zero first moment. This is Hersch's centering lemma, as stated by [Laugesen, Corollary 6](https://arxiv.org/pdf/2006.12531#page=11).

If $h$ is centered then for $0<s<1$ and $-1<a<1$ strict concavity gives

$$
 \log(1-sa)>\tfrac{1+a}2\log(1-s)+\tfrac{1-a}2\log(1+s).
$$

Apply this to $a=e\cdot x$ and integrate against $h$ to obtain $\int h\log B_{se}<0$. For general $f$ center first by $z=\rho e$. Direct change of density gives $(T_z)_* B_w=B_y$ with

$$
 \begin{aligned}
 y&=\frac{(w\cdot e-\rho)e+\sqrt{1-\rho^2}(w-(w\cdot e)e)}{1-z\cdot w},\\
 1-|y|^2&=\frac{(1-|z|^2)(1-|w|^2)}{(1-z\cdot w)^2}.
 \end{aligned}
$$

Thus $y=0$ exactly when $w=z$. Relative entropy is invariant under joint pushforward, so this $z$ is the unique minimizer of $H(f\mid B_w)$. For zero-total-mass differences $\mathcal K$ is invariant by the two-point identity, and $K1=0$. Hence for $h=(T_z)_* f$,

$$
 \mathcal K(f-B_z)=\mathcal K(h),\qquad H(f\mid B_z)=H(h).
$$

Their difference is $D(f)$ for every $z$, so they have the same unique minimizer. In particular the centering parameter is unique. It depends continuously on the density in $L^1$. For converging densities take a converging subsequence of parameters in the closed ball. The integral against $T_z x$ has error bounded by the $L^1$ difference, so a boundary limit is impossible by the boundary formula and an interior limit must be the unique centering parameter.

## Maximization at bounded entropy

Suppose a maximizing sequence for $\langle f,G f\rangle-H(f)$ among centered probabilities has bounded entropy, where $G$ is a self-adjoint spherical harmonic multiplier of order $-n$ that annihilates constants and has kernel equal to a positive multiple of $K$ plus a continuous kernel. Uniform integrability gives a subsequence converging weakly as measures to a density, preserving the moments. The continuous term passes to the limit. For the logarithmic part the integral of the positive kernel at distances below $r$ is at most

$$
 C\sup_x\left(\int_{B_r(x)} f\right)\int(f\log f)_++C r^{n/2}
$$

by Young's inequality with $t=1/2$ as above. This tends uniformly to zero. Use continuous truncation elsewhere and lower semicontinuity of entropy. Thus a maximizer exists. It is positive almost everywhere, since mixing in $\varepsilon$ of the uniform density changes the quadratic term by $O(\varepsilon)$ and on a positive-measure zero set would change entropy by $\varepsilon\log\varepsilon$ times its measure. On the rest convexity bounds the entropy increase by $O(\varepsilon)$.

Test with $f(1+t\psi)$ for bounded $\psi$ satisfying $\int(1,x)\psi f=0$. The first variation vanishes on the kernel of this finite-dimensional moment map, giving

$$
 \log f=2Gf+\ell\cdot x+c.
$$

Young's estimate at each $x$ bounds $Gf$ in both directions by finite entropy and the kernel lower bound. Thus $f$ has positive upper and lower bounds. Spectral inversion gives $\log f\in H^n$, which is an algebra, and iteration gives smoothness. A smooth positive critical point is called stable if

$$
 2\langle h,G h\rangle\le\int h^2/f
 \qquad\text{whenever }\int h=\int x h=0
$$

for smooth real variations. This is necessary at a maximum by twice differentiating along $f+t h$.

## Centered inequality

The input for $n=2$ is [Gui and Moradifam, Theorem 1.2](https://arxiv.org/pdf/1605.06481#page=5), in the normalization of [Carlen, equation (52)](https://arxiv.org/pdf/2312.00614#page=14). For $n\ge3$ use [Gui, Li, Wei and Ye, Theorem 1.2](https://arxiv.org/pdf/2608.13497#page=4). For smooth real $v$ with $\int x e^v=0$ they give

$$
 \log\int e^v-\int v\le\tfrac18\langle v,K^{-1}v\rangle ,
$$

with equality only for constants. Substitution of $4K f$ would require centering its exponential. Instead fix $1<\beta<2$ and maximize $\beta\mathcal K(f)-H(f)$ over centered probabilities. Choose $r$ small so $b=1/(2-r^2/2)<1/\beta$ and take $\beta b<t<1$. The localization bound forces bounded entropy on every maximizing sequence. The preceding argument with $G=\beta K$ gives a smooth positive maximum with $\log f=2\beta K f+\ell\cdot x+c$.

Set $X_i=\nabla x_i\cdot\nabla$ and $M_f=\int xx^\top f$. Differentiating the kernel gives

$$
 (X_{i,x}+X_{i,y})K(x,y)=\tfrac n2(x_i+y_i).
$$

Apply $X_i$ to the critical equation, multiply by $f$ and integrate. The left side is $n\int x_i f=0$ and the symmetrized kernel term vanishes. Its derivative is locally integrable of order $|x-y|^{-1}$. Thus $(I-M_f)\ell=0$. Strict positivity implies $I-M_f>0$, and $\ell=0$.

Now $v=\log f$ qualifies in the exponential inequality. Consequently

$$
 -c\le\tfrac{\beta^2}2\mathcal K(f),\qquad
 H(f)=2\beta\mathcal K(f)+c\ge(2\beta-\beta^2/2)\mathcal K(f)
                          \ge\beta\mathcal K(f).
$$

Since the uniform density gives zero, this proves the inequality for all centered densities. Letting $\beta\uparrow2$ gives $H(f)\ge2\mathcal K(f)$. A density attaining equality is itself a maximizer at $\beta=2$. Positivity, regularity and the multiplier argument apply directly to it, and the equality classification for the exponential inequality gives $f=1$.

For arbitrary $f$ apply this result at the unique center to obtain both distance bounds and the equality statement. The estimate $H(f\mid b)\ge\|f-b\|_1^2/2$ follows by Jensen on $\{f\ge b\}$ and its complement, then by the binary entropy second derivative being at least four. This proves the asserted norm estimate.

## Sharpness

For a unit $e$ take $f_r=(B_{r e}+B_{-r e})/2$. It is centered. Put $L_r=H(B_{r e})=\mathcal K(B_{r e})$ by pushing forward to the uniform density. Concentration gives $L_r\to\infty$. Mixing changes the average entropy by at most $\log2$. The cross energy is bounded since the two caps separate and outside a fixed cap each corresponding density tends uniformly to zero, while $\sup_y\int|K(x,y)|\,d\sigma(x)<\infty$. Thus

$$
 H(f_r)=L_r+O(1),\quad\mathcal K(f_r)=L_r/2+O(1),\quad
 D(f_r)=L_r/2+O(1).
$$

The two claimed constants follow by taking ratios.

## A direct higher-dimensional argument

For $n\ge3$ we can avoid the improved exponential input by applying stability at the same subcritical maximum. The directional identity and the strict Cauchy estimate below are those of [Gui, Li, Wei and Ye, Theorem 3.3 and Lemma 3.7](https://arxiv.org/pdf/2608.13497#page=14), in the present notation. We derive them here from the density equation and use stability along affine variations of the density. Allow also $\beta=2$ when a maximum exists. Put $G=\beta K$ and $d=n+1$. Fix a unit eigenvector $v$ of $M_f$ with eigenvalue $m$, set $a=x\cdot v$, $X=\nabla a\cdot\nabla$ and $c'=1/m-1$. Write $Y=Xf-naf$, $h=Y+c'a f$. Integration by parts gives $\int h=\int xh=0$ and $\int aXf=dm-1$. Write $\Pi$ for projection off constants and linears and $G_+=\Pi G$. The kernel derivative formula and integration by parts give $G_+Y=\Pi XG f$, since the removed term is affine. As $\ell=0$, $XG f=Xf/(2f)$. Hence

$$
 \begin{aligned}
 0&\ge\langle h,Gh\rangle-\tfrac12\int h^2/f
 =c'\langle G_+(a f),Y\rangle+(c')^2\langle a f,G_+(a f)\rangle\\
 &=c'(dm-1)(1/2-\beta m/2)+(c')^2\langle a f,G_+(a f)\rangle.
 \end{aligned}
$$

For the last line, $\Pi(af)=af-dma$ and $\int aXG f=(dm-1)\beta/(2d)$ by integration against $da^2-1$.

On the other hand multiply $X\log f=2XG f$ by $a f$ and symmetrize. For independent $x,y$ distributed with density $f$, put $b=y\cdot v$ and $s=x\cdot y$. Then

$$
 dm-1=\tfrac{n\beta}2\left(2m-\mathbb E\frac{(a-b)^2}{1-s}\right)
 <n\beta\left(m-\frac m{1+m}\right)\le\frac{2n m^2}{1+m}.
$$

Indeed $\mathbb E(a-b)^2=2m$ and $\mathbb E[(a-b)^2(1-s)]=2m(1+m)$. Cauchy is strict since $1-s$ is nonconstant where $a\ne b$. Rearranging gives $(m-1)((n-1)m-1)>0$. Thus $m<1/(n-1)\le1/2$. Stability forces $m\le1/d$, so the trace gives equality in every direction. The pure term now vanishes, forcing $\Pi(x_i f)=0$ for all $i$ by strict spectral positivity there. Its remaining projection is $x_i$, hence $f=1$. Applying this first for $\beta<2$ and then at any equality point proves the higher-dimensional conclusion without a separate compactness assertion at criticality.
