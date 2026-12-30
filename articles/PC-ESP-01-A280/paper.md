# Redistribution between hemispheres and exclusion of large directional moments

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A280

Large absolute directional moments force a strict negative gap in a spectral entropy inequality. We improve the cap range by retaining the vector first-order condition and the degree-two contribution to the convexity bound.

## Theorem

For $n=3,4$ put $G=n!(-\Delta)^{-n/2}$, zero on constants, with eigenvalues $g_k=n![k(k+n-1)]^{-n/2}$ for $k\ge1$. Write $G_+$ for its restriction to degrees at least two, extended by zero on the remaining degrees. For a centered probability density $f$ on $S^n$ with uniform probability measure let

$$
 \mathcal F(f)=\langle f,G f\rangle-\int f\log f .
$$

For finite-entropy densities interpret the form by the kernels $G=2K+S$ defined below, with $K(x,y)=n(M_n-\log(1-x\cdot y))/2$, $M_n=\int\log(1-x\cdot y)d\sigma(x)$, and $S$ continuous. Put $H(f)=\int f\log f$, $D(f)=H(f)-\mathcal K(f)$, $\mathcal K(f)=\langle f,Kf\rangle$. Let

$$
 A=\max_{|v|=1}\int|x\cdot v| f,\qquad
 m=\max_{|v|=1}\int(x\cdot v)^2 f .
$$

Then $m\le A$ and

$$
 \begin{array}{c|c|c}
 n&\text{condition}&\text{conclusion}\\ \hline
 3&A\ge0.958&\mathcal F(f)<-0.005\\
 4&A\ge0.987&\mathcal F(f)<-0.006
 \end{array}
$$

This concerns the entropy relaxation of the question of [Zhou and Zou](https://arxiv.org/pdf/2610.26691#page=7). Together with [companion note PC-ESP-01-A277](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A277/paper.md) and [companion note PC-ESP-01-A278](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A278/paper.md) it confines a possible positive relaxed maximum to $0.44<m\le A<0.958$ or $0.368<m\le A<0.987$, respectively. The lower cutoffs there require stability. Our upper exclusion holds for every centered finite-entropy probability density and leaves the intermediate case open.

The refinement below extends these exclusions to $A\ge0.9568$ in dimension three and $A\ge0.9864$ in dimension four, with the same strict gaps.

For the proof we use the spectral identity with $S=2R$ and the centering and density stability estimates proved at the end. The corresponding distance theorem is also discussed in [companion note PC-ESP-01-A279](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A279/paper.md).

## The continuous kernel

Write $S=2R$ in the spectral identity, so $G=2K+S$. As a function of $s=x\cdot y$, $S$ is convex. The multipliers on positive Laplace eigenvalues are

$$
 S_3(\lambda)=3\int_0^1\frac{dt}{\lambda(\lambda+t)^{3/2}},\qquad
 S_4(\lambda)=\frac{48}{\lambda^2(\lambda+2)}.
$$

These follow from $P_k=\lambda_k\sqrt{\lambda_k+1}$ or $\lambda_k(\lambda_k+2)$. Both are positive mixtures of $e^{-u\lambda}$ by the gamma integral and convolution in time. The spherical heat kernels relative to probability satisfy

$$
 \partial_s p_u^{(n)}(s)=(n+1)e^{-nu}p_u^{(n+2)}(s).
$$

Indeed differentiating the zonal harmonic equation gives $(Z_k^{(n)})'=(\lambda_k/n)Z_{k-1}^{(n+2)}$ by evaluation at one. Also $d_{n,k}\lambda_k/n=(n+1)d_{n+2,k-1}$ by the multiplicity formula, with eigenvalues differing by $n$. Differentiate twice and use heat kernel positivity to see that $p_u^{(n)}-1$ is convex. The mixture giving $S$ is justified by summability of $\sum_{k\ge1}d_{n,k} S_n(\lambda_k)$ and $|Z_k|\le1$.

Let $S_*=(S(1)+S(-1))/2$. Bound $S$ by separate chords on $[-1,0]$ and $[0,1]$. Relative to the full chord the gain is $(S_*-S(0))(1-|s|)$. Since odd degrees cancel, all even degrees contribute nonnegatively to this gain coefficient. Since $Z_2(s)=((n+1)s^2-1)/n$, the degree-two factor $1-Z_2(0)=1+1/n$ exceeds $1+1/(n+1)$. Using this smaller value gives

$$
 S_*-S(0)\ge c_n=
 \frac{n(n+3)}{\lambda_2}\left(\frac{P_2}{\lambda_2^{n/2}}-1\right)
 \left(1+\frac1{n+1}\right).
$$

Using $\iint s f(x)f(y)=0$ and $\iint |s|f(x)f(y)\le A$ with product probability measure gives $\langle f,S f\rangle\le S_*-c_n\delta$ for $\delta=1-A$.

## Splitting into two probabilities

Let $v$ maximize the absolute moment. Set $a=x\cdot v$, $U=\{a\ge0\}$ and orient $v$ so $P=\int_U f\ge1/2$. Write $\eta=2P-1$. Then $0\le\eta\le\delta$ by centering. In fact

$$
 2\int_U x f=A v .
$$

To see this, differentiate the absolute moment along all tangents to the unit sphere at $v$. The equator is null, so dominated convergence applies. The resulting vector $\int\operatorname{sgn}(a)x f$ is parallel to $v$ and its component along $v$ is $A$.

For $z$ in the closed unit ball, on $U$ put

$$
 q_z(x)=\frac{\eta(1-z\cdot x)}{\int_U(1-z\cdot y) f(y)\,d\sigma(y)},\qquad
 g_+=(2-q_z)1_U f,\quad
 g_-=q_z1_U f+2\,1_{U^c}f .
$$

Take $q_z=0$ for $\eta=0$. The denominator is at least $\eta$ because $|\int_U x f|\le1-P$. Thus $0\le q_z\le1-z\cdot x\le2$ and $\int_U q_z f=\eta$. Both densities have unit mass and finite entropy, with average $f$. Choose $z$ to center $g_+$, by applying Brouwer to the map from $z$ to the centering parameter of $g_+$. Continuity follows from the $L^1$ formula and the centering lemma below, and the image lies in the open ball. Let $w$ center $g_-$, and $b=\int xg_+=-\int xg_-$. Then $|b-A v|\le\eta$, so $|b|\ge1-\delta-\eta$.

For any density centered by $z=r e$, with original barycenter $b'$, one has $b'\cdot z\ge |b'|^2$. Indeed write $X=T_{-z}Y$, $\mathbb E Y=0$, $u=e\cdot Y$, $t=e\cdot b'$. Directly

$$
 \begin{aligned}
 r-t&=(1-r^2)r\,\mathbb E[u^2/(1+ru)],\\
 t&=r\,\mathbb E[(1-u^2)/(1+ru)],\\
 b'-te&=-r\sqrt{1-r^2}\,\mathbb E[u(Y-ue)/(1+ru)] .
 \end{aligned}
$$

Cauchy gives $|b'-te|^2\le(r-t)t$ as required. Thus $|b-z/2|\le|z|/2$. Since $|Av-z/2|\le\eta+|z|/2$, squaring gives

$$
 A z\cdot v\ge A^2-\eta-\eta^2,\qquad
 -A w\cdot v\ge A^2-\eta-\eta^2.
$$

In particular both axial components toward their own poles are at least $1-2\delta/(1-\delta)$. In what follows $\delta\le1/20$. Take $\alpha^2\ge4\delta/(1-\delta)$ with $0<2\alpha^2\le3/5$. The transverse components are at most $\alpha$, so $z\cdot x\le\alpha$ on $U^c$, $w\cdot x\le\alpha$ on $U$, and $0\le h=1+z\cdot w\le2\alpha^2$.

## Cancellation of the self-energies

Let $\mathcal K(g,k)=\langle g,Kk\rangle$, $L_z(x)=\log(2/(1-z\cdot x))$, and $I=(H(g_+)+H(g_-))/2-H(f)$. The binary mixing identity gives

$$
 I=\log2-\tfrac12\int_U f\left[q_z\log(2/q_z)+(2-q_z)\log(2/(2-q_z))\right].
$$

Here $q_z\le1-z\cdot x\le1+\alpha$ on $U$, so

$$
 I\le\log2-\tfrac12\int_U q_z f L_z-\tfrac{1-\alpha}4\eta
$$

by $-\log(1-q_z/2)\ge q_z/2$. The density stability estimate proved below gives $D(g_+)\ge\mathcal K(g_+-B_z)$ and the analogous estimate for $g_-$. Therefore

$$
 \begin{aligned}
 2\mathcal K(f)-H(f)
 &=I+\mathcal K(g_+,g_-)-\tfrac12(D(g_+)+D(g_-))\\
 &\le I+\mathcal K(B_z,g_-)+\mathcal K(g_+,B_w)-\mathcal K(B_z,B_w).
 \end{aligned}
$$

The extra discarded square is $\mathcal K((g_+-B_z)-(g_--B_w))/2$.

Let $M(r)=\int\log(1-r e\cdot x)\,d\sigma(x)$, $M_n=M(1)$ and $1-\rho^2=(1-|z|^2)(1-|w|^2)/(1-z\cdot w)^2$, $\rho\ge0$. The transformation $T_z$ below sends $B_z$ to uniform probability. Applying its two-point formula and fixing the constant by $K1=0$ gives

$$
 \begin{aligned}
 K B_z(x)&=\tfrac n2[M(|z|)-\log(1-z\cdot x)],\\
 \mathcal K(B_z,B_w)&=\tfrac n2[M(|z|)+M(|w|)-\log(1-z\cdot w)-M(\rho)].
 \end{aligned}
$$

For the second line substitute $x=T_{-w}y$, so $1-z\cdot x=(1-z\cdot w)(1-u\cdot y)/(1+w\cdot y)$ with $|u|=\rho$. Concavity and the beta integral $M'(1)=1-\int(1-e\cdot x)^{-1}d\sigma=-1/(n-2)$ imply

$$
 M(\rho)-M_n\le(1-\rho)/(n-2)\le1-\rho^2
 \le h^2/(2-h)^2\le h/2.
$$

Here $h\ge1-|z||w|\ge\sqrt{(1-|z|^2)(1-|w|^2)}$. Since $\log(1-h/2)\le-h/2$, the mixed bound becomes

$$
 2\mathcal K(f)-H(f)\le I+K(-1)+\tfrac n2\left(\int L_z g_-+\int L_w g_+\right),
$$

where $K(-1)$ is the antipodal value.

## A uniform endpoint estimate

For $-1\le t\le\alpha$ the chord gives $\log(2/(1-t))\le C_\alpha(1+t)$, $C_\alpha=\log(2/(1-\alpha))/(1+\alpha)$. Outside the overlap the two linear integrals sum to

$$
 \begin{aligned}
 &\int_{U^c}(1+z\cdot x)g_-+\int_U(1+w\cdot x)g_+\\
 &=2-\eta-A z\cdot v+w\cdot b\\
 &\le 2-A^2+\eta^2-(1-\delta-\eta)^2
 \le (6-4\delta)\delta .
 \end{aligned}
$$

The last expression before bounding is increasing in $\eta\le\delta$. On the overlap Jensen gives

$$
 \int_U q_z f L_z\le\int_U q_z f\log(2/q_z)
 \le\eta\log((1+\eta)/\eta).
$$

The function $(n-1)\eta\log((1+\eta)/\eta)/2-(1-\alpha)\eta/4$ increases through $1/20$ by differentiation, with value zero at zero. Combining all terms gives

$$
 \begin{aligned}
 \mathcal F(f)&\le B_{1,n}+E_n(\delta,\alpha),\qquad B_{1,n}=\log2+K(-1)+S_*,\\
 E_n(\delta,\alpha)&=\tfrac n2 C_\alpha(6-4\delta)\delta
 +\tfrac{n-1}2\delta\log((1+\delta)/\delta)
 -\left(\tfrac{1-\alpha}4+c_n\right)\delta .
 \end{aligned}
$$

For fixed $\alpha$ this is increasing in $\delta\le1/20$, since $C_\alpha\ge\log2$ and $c_n<1$. In dimension three use $(\delta,\alpha)=(0.042,0.42)$, in dimension four $(0.013,0.23)$. The respective errors are less than $0.441909$ and $0.193709$. The concentration levels are less than $-0.452$ and $-0.201$, giving the claimed strict gaps.

## Finite verification

Run **python -B hemisphere.py** and **node 155E-verify.cjs** in the code directory. The first program checks the sharpened endpoint errors with rational arithmetic, a downward square root in $c_n$ and the logarithm series below through power 47 with its geometric tail. The second computes the two level bounds and additionally checks a coarser estimate with smaller ranges. The two error estimates are separate.

To reconstruct the levels put $M_n=-\log2+1/2$ for $n=3$ and $M_n=\log2+1-11/6$ for $n=4$, from differentiating the beta integral for $(1-x\cdot e)/2$ of parameters $(n/2,n/2)$. Then $K(-1)=n(M_n-\log2)/2$ and $S_*=R(1)+R(-1)$, using inner products as arguments. Use $Z_k(-1)=(-1)^k$ in the series below through degree 80 and add $2na_n/80^2$ for the tail. The Node program bounds the spectral ratio above by adding one to the integer square root of $\lfloor10^{32}P_k^2/\lambda_k^n\rfloor$ before division by $10^{16}$. For $1\le x\le2$, after reduction by powers of two, set $y=(x-1)/(x+1)$. After the log sum $2\sum_{j=0}^{J-1} y^{2j+1}/(2j+1)$ the error lies in $[0,2y^{2J+1}/((2J+1)(1-y^2))]$. The Node program uses $J=18$.

## An extended exclusion range

On the overlap, $(2-q)\log(2/(2-q))$ has second derivative $-1/(2-q)$. Its chord from zero to $1+\alpha$ bounds it below by $q(1-\alpha)C_\alpha$. The mixing bound therefore improves by replacing the deduction $(1-\alpha)\eta/4$ with $(1-\alpha)C_\alpha\eta/2$.

Keep the even degrees through $L=400$ in the two-chord gain. In place of $c_n$ use

$$
g_n=\sum_{\substack{2\le k\le400\\ k\ \mathrm{even}}}\frac{n(2k+n-1)}{\lambda_k}\left(\frac{P_k}{\lambda_k^{n/2}}-1\right)(1-Z_k(0)).
$$

All omitted even terms are nonnegative. The zonal recurrence gives $Z_0(0)=1$ and $Z_k(0)=-(k-1)Z_{k-2}(0)/(k+n-2)$ for positive even $k$. In computing the level, use the upper spectral ratio and add $2na_n/L^2$ as before. Use the lower ratio in $g_n$. For the two parameter choices below the resulting lower allowances for $g_n$ are positive and less than one, and $C_\alpha<1$. Thus the derivative of $\eta\log((1+\eta)/\eta)$ exceeds two for $0<\eta\le1/20$, so the overlap bound still increases. The first term of $E_n$ has derivative at least $(n/2)(6-8/20)\log2$, greater than the sum of the two subtracted coefficients. The final error remains increasing in $\delta$.

The table lists strict upper bounds for $10^6\mathcal F(f)$ valid up to each displayed $\delta$.

$$
\begin{array}{c|cc|c|r}n&\delta&\alpha&A\text{ at least}&\text{upper bound}\\\hline 3&0.0432&0.425&0.9568&-5941\\4&0.0136&0.235&0.9864&-6196\end{array}
$$

Run **python -B local-tests.py** from the article directory. For $n=3$ this bounds $\sqrt{1+1/\lambda_k}$ between consecutive multiples of $2^{-84}$ by squaring. For $n=4$ use $1+2/\lambda_k$ exactly. Bounds for logarithms use the series above with $J=25$, reducing numerator and denominator separately. The lower logarithm enters the entropy deduction and the upper logarithm enters positive costs. The final sum is rounded up after combining the exact rational bounds.

## Analytic ingredients

We include the required spectral and density estimates for independent use. In the sequel $M=M_n$. The final application of the centered inequality is to $D(g)\ge\mathcal K(g-B_z)$ when $T_z$ centers $g$, since $D$ is invariant and $\mathcal K(g-B_z)=\mathcal K((T_z)_*g)$.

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
