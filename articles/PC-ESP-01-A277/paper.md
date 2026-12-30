# Entropy and second moments of stable densities in dimensions three and four

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A277

We relax the first-moment exponential problem to a density maximization, prove smooth attainment of this upper bound and derive a two-sided second-moment exclusion by an unweighted trace test.

## Problem and conclusions

Use uniform probability $\sigma$ on $S^n$, $n\ge2$, and the nonpositive Laplacian. Let $m=1,2,3$ and take $N=2,n+2,2(n+1)$ respectively. On real mean-zero $u\in H^{n/2}(S^n)$ set

$$
 E(u)=\langle u,(-\Delta)^{n/2}u\rangle,\qquad
 J(u)=\log\int e^{nu}\,d\sigma-\frac n{2N(n-1)!}E(u).
$$

Use the spectral power, also in odd dimension. Require the probability proportional to $e^{nu}\,d\sigma$ to agree with $\sigma$ on polynomial restrictions through degree $m$. Write $C_{\rm best}(m,n)=\sup J$ on this class. See [Zhou and Zou, Theorems 1.4 and 1.5](https://arxiv.org/pdf/2610.26691#page=7) for the problem and positive results. The conformally covariant operator in higher dimensions has a different spectrum.

For $n=3,4$ put $G=n!(-\Delta)^{-n/2}$, zero on constants, with eigenvalues $g_k=n![k(k+n-1)]^{-n/2}$ for $k\ge1$. Write $G_+$ for its restriction to degrees at least two, extended by zero on the remaining degrees. For a centered probability density $f$ on $S^n$ with uniform probability measure let

$$
 \mathcal F(f)=\langle f,G f\rangle-\int f\log f .
$$

**Context.** The question after [Zhou and Zou, Theorem 1.5](https://arxiv.org/pdf/2610.26691#page=7) concerns the best additive remainder for exponentials with zero first moment. The second-variation approach is motivated by [Gui, Li, Wei and Ye, Section 3](https://arxiv.org/pdf/2608.13497#page=13) and [Section 4](https://arxiv.org/pdf/2608.13497#page=15) for the conformal operator. Here the variation is in a probability density and the operator is a spectral power of the Laplacian.

**Theorem.** Among centered finite-entropy probabilities,

$$
 0\le C_{\rm best}(1,n)\le\max_f\mathcal F(f).
$$

A maximizer is smooth and positive. For every nonconstant smooth positive stable critical point of $\mathcal F$, at least one eigenvalue of $M=\int xx^\top f$ lies outside $[1/(d+\beta),1/(d-\beta)]$, where $d=n+1$ and $\beta=9/20$ for $n=3$, $\beta=29/50$ for $n=4$. This is a necessary condition in the relaxed problem. A positive maximum in that problem would not by itself give a positive exponential remainder.

Indeed the kernel representation below shows $G=2(K+R)$. For smooth mean-zero $v$, the entropy identity and $H\ge\mathcal K$ below imply $\log\int e^{tv}\le C_n t^2 E(v)$ by square completion using $P_k\asymp\lambda_k^{n/2}$. Approximation and Fatou extend this to $H^{n/2}$. Thus $f=e^{nu}/\int e^{nu}$ has finite entropy. Complete the square in $n\langle u,f\rangle-nE(u)/(4(n-1)!)$ to obtain the asserted upper bound with a supremum. We prove attainment next.

## Compactness for the density problem

We establish a concentration bound for all three moment orders. A density is admissible if it integrates all polynomial restrictions of degree at most $m$ as $\sigma$ does. Let $X$ consist of an antipodal pair, the vertices of a regular simplex or the signed coordinate vectors for $m=1,2,3$, respectively. Write $N=|X|$. For any vertex $\xi$ define the level using the kernels below.

$$
B_{m,n}=\log N+\sum_{y\in X\setminus\{\xi\}}K(\xi,y)+\sum_{y\in X}R(\xi,y).
$$

Transitivity and rotational invariance make the value independent of the vertex. The existence argument needs $m=1$ and $n=3,4$. For antipodes $X=\{\xi,-\xi\}$, the level to be used is

$$
 B_{1,n}=\log2+K(\xi,-\xi)+R(\xi,\xi)+R(\xi,-\xi).
$$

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

## Centering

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

## A cap with slightly too much mass

The nonnegative polynomials for the three orders are

$$
 Q_1(t)=(1+t)/2,\quad Q_2(t)=((1+(n+1)t)/(n+2))^2,\quad Q_3(t)=t^2(1+t)/2 .
$$

Each has $Q_m(1)=1$ and uniform mean $1/N$ by the first three moments. If a conditional density $g$ carries mass $b$ of an admissible probability $f$, then for every unit $\xi$,

$$
 b\int Q_m(x\cdot\xi)g\le1/N,\qquad
 (Nb-1)_+\le C\int |x-\xi|^2g(x)\,d\sigma(x).
$$

Let the conditioning set be a cap of chordal radius at most $2r$, with $b\ge1/(2N)$. We claim

$$
 Nb^2\mathcal K(g)-b H(g)
 \le C r^2(1+|\log r|)(1+D(g))-Nb^2 D(g).
$$

The left side equals $b(Nb-1)H(g)-Nb^2D(g)$. Center as above to write $g=(T_{-\rho e})_*\nu$ with $\nu$ centered. Put $L=\tfrac12\log((1+\rho)/(1-\rho))$. The scale bound gives $H(g)\le C(1+D(g))+nL$. The cap center gives $(Nb-1)_+\le C r^2$, sufficient if $L\le8\log(1/r)$.

Otherwise the displayed transformation gives $|T_{-\rho e}x-e|\le C e^{-L}/|x+e|$. The support of $\nu$ meets $x\cdot e\ge0$ by centering. Hence the whole cap lies within $Cr$ of $e$. Except on $A=\{|x+e|<e^{-L/2}\}$ the squared distance of the image to $e$ is at most $Ce^{-L}$. Since $\sigma(A)\le Ce^{-nL/2}$, binary relative entropy gives

$$
 \nu(A)\le\frac{H(\nu)+\log 2}{\log(1/\sigma(A))}
 \le C(1+D(g))/L.
$$

This follows by Jensen on $A$ and its complement. The moment about $e$ is thus at most $Ce^{-L}+Cr^2(1+D(g))/L$. Use this bound for the product with $nL$ and the cap-center bound for the remaining product. Since $Le^{-L}=O(r^2)$ the claim follows. For small $r$ the negative term absorbs all the errors involving $D(g)$, with a fixed positive multiple of $D(g)$ to spare.

## All limits at diverging entropy

Consider admissible probabilities $f_j$ with $H(f_j)\to\infty$ and

$$
 \mathcal F_N(f_j)=N\langle f_j,(K+R)f_j\rangle-H(f_j)
$$

bounded below. Pass to a weak probability limit $\mu$. Its atoms have mass at most $1/N$ by $Q_m$. If all were strictly smaller, all sufficiently late measures would have mass bounded by a fixed $b<1/N$ on every ball of some fixed radius. Otherwise take shrinking radii and a converging subsequence of centers and test against fixed closed balls about the limit. Choosing $Nb<t<1$ in the localization estimate gives a contradiction since $R$ is bounded.

Write the saturated atoms as $x_1,\ldots,x_q$. At each such atom $Q_m(x_i\cdot x)$ must vanish on the remaining support. In particular $\mu$ is singular, and each of these atoms has positive separation from all remaining support. For small fixed $r$ cut out disjoint caps about them with radii between $r$ and $2r$. Write $b_i,g_i$ for masses and conditional densities, using index zero for the complement and omitting zero masses. All choices give the same limiting restricted measures because the intervening closed annuli have zero limiting mass. In particular $b_i\to1/N$ for $i>0$. Entropy splits as $\sum_i b_i H(g_i)+\sum_i b_i\log b_i$.

**Cutting cross terms.** Choose the radii independently and uniformly on $[r,2r]$. A pair is split by a given boundary with probability at most $\min(1,|x-y|/r)$. Multiplying by $|K|$ gives a bounded kernel extending continuously by zero across the diagonal. Thus radii can be chosen for each $j$ so the total absolute interaction between caps and complement is bounded for fixed $r$. If $q=N$ it can even be made $o(1)$. For distance less than $r/2$ insert a continuous cutoff supported at distance less than $r$, then use weak product convergence and the vanishing diagonal value. At larger distances use $b_0\to0$ uniformly.

If $q<N$, the complement has a nonzero singular limit, so $H(g_0)\to\infty$ by lower semicontinuity of relative entropy. This also follows by covering the limiting support there by open sets of arbitrarily small volume and applying binary entropy. The unnormalized complement has uniformly at most $d<1/N$ mass on small fixed balls eventually by the same compactness argument. Use the localization estimate with $b=d/b_0$, $Nd<t<1$, to get

$$
 Nb_0^2\mathcal K(g_0)-b_0H(g_0)
 \le -(1-Nd/t)b_0 H(g_0)+C\to-\infty .
$$

All saturated blocks are bounded above by the cap estimate, while cross terms, mixing entropy and the continuous kernel are bounded. This is impossible.

Thus $q=N$. The roots of $Q_m$ force an antipodal pair, a simplex or $2(n+1)$ points with distinct inner products restricted to $0,-1$. In the last case one must fill both ends of $n+1$ orthogonal axes. Hence the limiting measure is uniform on the appropriate $X$ up to rotation. In the complement $Nb_0\le1$ eventually, so its self-interaction less entropy is nonpositive. The mixing term tends to $\log N$, interactions between distinct caps converge by separation and the continuous remainder passes to the limit. First taking the upper limit, then $r\downarrow0$, yields

$$
 \limsup\mathcal F_N(f_j)\le B_{m,n}.
$$

**At the threshold.** If $\mathcal F_N(f_j)\to B_{m,n}$, the preceding argument gives the following estimate for the selected cuts. We have $\limsup_j\sum_{i>0}D(g_i)\le C r^2(1+|\log r|)$. Indeed the cap estimate retained a fixed negative coefficient. Taking radii to zero sufficiently slowly by a diagonal choice makes the individual deficits tend to zero while preserving the limiting block masses.

## Evaluation of the level

From one vertex the other inner products with multiplicities for the pair, simplex and signed axes, respectively, are

$$
 \mathcal T_1=\{(-1,1)\},\quad
 \mathcal T_2=\{(-1/(n+1),n+1)\},\quad
 \mathcal T_3=\{(-1,1),(0,2n)\}.
$$

Put $W_k=1+\sum_{(t,b)\in\mathcal T_m} b Z_k(t)$. Then $0\le W_k\le N$ by the addition formula applied to the equal masses. Through degree $L$ the value is

$$
 \begin{aligned}
 B^{(L)}_{m,n}={}&\log N+\frac n2\sum_{(t,b)\in\mathcal T_m} b(M-\log(1-t))\\
 &+\frac n2\sum_{k=1}^L \frac{2k+n-1}{\lambda_k}
 \left(\frac{P_k}{\lambda_k^{n/2}}-1\right) W_k .
 \end{aligned}
$$

These are increasing in the weak sense and converge to $B_{m,n}$. Use $Z_0=1$, $Z_1=t$ and $(k+n-1)Z_{k+1}=(2k+n-1)tZ_k-kZ_{k-1}$. The variable $(1-t)/2$ for a random uniform coordinate has law $\operatorname{Beta}(n/2,n/2)$. Differentiating its beta integral gives, with harmonic numbers $H_j$,

$$
 M=\begin{cases}
 \log 2+H_{n/2-1}-H_{n-1},& n\ \text{even},\\
 -\log 2+H_{n-1}-H_{(n-1)/2},& n\ \text{odd}.
 \end{cases}
$$

For rational log arguments reduce by powers of two to $1\le x\le2$, also treating $\log 2$ this way. With $y=(x-1)/(x+1)$ use

$$
 0\le \log x-2\sum_{j=0}^{17}\frac{y^{2j+1}}{2j+1}
 \le \frac{2y^{37}}{37(1-y^2)}.
$$

**Numerical upper certificate.** Run **node 155A-verify.cjs** in the code directory. With $L=80$ the code uses the integer square root of $\lfloor10^{32}P_k^2/\lambda_k^n\rfloor$ plus one, divided by $10^{16}$. It rounds the logarithms outwards and adds $n N a_n/80^2$ for the full tail. In increasing order of dimension the strict upper bounds are

$$
 \begin{array}{c|c|l}
 m&n&B_{m,n}\ \text{bounded above by}\\ \hline
 1&2\text{--}4&-0.306,\ -0.452,\ -0.201\\
 2&2\text{--}6&-0.397,\ -0.800,\ -1.062,\ -1.036,\ -0.543\\
 3&2\text{--}7&-0.435,\ -0.927,\ -1.339,\ -1.541,\ -1.383,\ -0.673
 \end{array}
$$

The finite calculation tests the bounds on the series. The reduction to this series is analytic.

Since $\mathcal F=\mathcal F_2$, a maximizing sequence cannot have unbounded entropy. A subsequence with entropy tending to infinity would have negative upper limit, while $\mathcal F(1)=0$.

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

## Harmonic identities

In eigenvector coordinates of $M=\int xx^\top f$ let $m_i$ be its eigenvalues, $d=n+1$, $F=f-1=\sum_{k\ge2} F_k$ the harmonic expansion, $u_k=\|F_k\|_2$ and $X_i v=\nabla x_i\cdot\nabla v$. Write $A_{i,k},B_{i,k}$ for the degree $k+1,k-1$ projections of $x_i F_k$. These are its only components. For a homogeneous harmonic polynomial $P$ of degree $k$, $x_iP-|x|^2\partial_i P/(2k+n-1)$ is harmonic. Consequently

$$
 \begin{aligned}
 X_i F_k&=-k A_{i,k}+(k+n-1) B_{i,k},\\
 \sum_i\|A_{i,k}\|_2^2&=a_k u_k^2,\qquad
 \sum_i\|B_{i,k}\|_2^2=b_k u_k^2,\\
 a_k&=\frac{k+n-1}{2k+n-1},\qquad b_k=\frac{k}{2k+n-1}.
 \end{aligned}
$$

The norm identities follow from $\sum x_i^2=1$ and $\sum x_i X_i F_k=0$. Also $\sum_i\langle A_{i,k},B_{i,k+2}\rangle=0$ by summing $\langle x_i F_k,x_i F_{k+2}\rangle$, since only degree $k+1$ overlaps. With $\mu=1/d$, $z_i=m_i-\mu$ and $V=\sum z_i^2$, the uniform fourth moments give

$$
 F_2=\tfrac12 d(d+2)\sum_i z_i x_i^2,\qquad
 u_2^2=\tfrac12 d(d+2)V.
$$

Indeed $\int x_i^2x_j^2=(1+2\delta_{ij})/[d(d+2)]$ and off-diagonal second moments vanish. Integration by parts gives $\int X_i f=0$ and $\int x_jX_i f=d M_{ij}-\delta_{ij}$. Therefore $h_i=X_i f-(d-1/m_i)x_i f$ are admissible tests.

## An unweighted trace test

Put $s_i=d-1/m_i$, $B_*=\max_i|s_i|$ and $\lambda_k=k(k+n-1)$. Testing the gradient of the critical equation against $\nabla f$ eliminates the linear multiplier by centering. Hence

$$
 \sum_i\int h_i^2/f
 =\int|\nabla f|^2/f-\sum_i s_i^2m_i
 =2\sum_{k\ge2}\lambda_k g_k u_k^2-\sum_i s_i^2m_i .
$$

Sum the stability inequalities, dropping the nonnegative pure multiplication term on the energy side. Orthogonality and the harmonic identities give

$$
 -L_2 u_2^2+\sum_{k\ge3}D_k u_k^2+\tfrac12\sum_i s_i^2 m_i
 \le 2\mathcal B ,
$$

where

$$
 \begin{aligned}
 \mathcal B&=\sum_i s_i\langle X_i F,G_+(x_i F)\rangle,\\
 L_2&=\lambda_2(g_2-2g_3/(n+3)),\\
 D_k&=\lambda_k\left(\frac{k g_{k+1}+(k+n-1)g_{k-1}}{2k+n-1}-g_k\right).
 \end{aligned}
$$

The missing downward term at $k=2$ is essential here.

## Positive higher modes

Write $c=n-1$, $q=n/2$ and expand $n![(k-z)(k+c-z)]^{-q}=\sum_{j\ge0}A_j z^j$ at zero for $k\ge3$. The coefficients are positive and $A_{j+1}\ge A_j/(k+c)$ by raising the index in the second binomial series, since $q\ge1$. Now

$$
 A_1/g_k=q(2k+c)/\lambda_k,\quad
 A_2/g_k=\frac{q(q+1)(2k+c)^2}{2\lambda_k^2}-\frac q{\lambda_k}.
$$

Using $(2k+c)^2\ge4\lambda_k$ gives $D_k\ge\lambda_k(c A_1/(2k+c)+A_2)\ge n^2 g_k$. Pairing each positive even coefficient with the preceding odd one gives

$$
 g_{k-1}+g_{k+1}-2g_k\ge(g_{k-1}-g_{k+1})/(k+c).
$$

Substitute into $2D_k/\lambda_k$, which equals the left side plus $c(g_{k-1}-g_{k+1})/(2k+c)$. It follows that

$$
 \frac{\lambda_k(g_{k-1}-g_{k+1})}{2k+c}\le H_nD_k,\qquad
 H_n=\frac2{c+1+3/(3+c)} .
$$

## Bounding the mixed term

We first prove the exclusion with the more conservative choice $B_*\le\beta=2/5$. At a single degree $k\ge3$ replace both multipliers $g_{k\pm1}$ by $g_k$ for the moment. The contribution to $\mathcal B$ becomes

$$
 \tfrac12g_k\sum_i s_i(d\int x_i^2 F_k^2-u_k^2)
$$

by integration by parts. Since $-\sum s_i=\sum s_i^2m_i\le B_*^2$, its absolute value is at most $B_*(d+\beta)g_k u_k^2/2$. Restoring the multipliers costs at most $B_*\lambda_k(g_{k-1}-g_{k+1})u_k^2/(2k+c)$ by the projection norm identities. At degree two only the upward term remains, bounded by $2B_*g_3u_2^2$.

For two different degrees only a gap of two contributes, with combined term $d g_{k+1}\sum_i s_i\langle A_{i,k},B_{i,k+2}\rangle$ since $-k+(k+2+c)=d$. Bounding products by half the sum of squares gives a total absolute bound

$$
 \tfrac{dB_*}{2}\left(g_3u_2^2+\sum_{k\ge3}W_k u_k^2\right),\qquad
 W_k=\frac{(k+c)g_{k+1}+k g_{k-1}}{2k+c}.
$$

The ratio $g_{k-1}/g_k$ decreases in $k$ and is bounded by $(15/8)^{3/2}<2.6$ or $(18/10)^2<3.3$, respectively. Thus $W_k\le U_n g_k$ with $U_3=9/5$ and $U_4=43/20$. In $2\mathcal B$ the coefficient relative to $D_k u_k^2$ for $k\ge3$ is at most

$$
 2\beta\left(\frac{d+\beta+dU_n}{2n^2}+H_n\right)<1 .
$$

Finally $\sum_i s_i^2m_i=d^2\sum_i z_i^2/m_i$, so

$$
 \tfrac12\sum_i s_i^2m_i\ge\frac{d(d-\beta)}{d+2}u_2^2,\qquad
 \frac{d(d-\beta)}{d+2}> L_2+2\beta(2+d/2)g_3.
$$

For the last comparison combine the $g_3$ coefficients first, then use $g_2<0.266$, $g_3<0.104$ in dimension three and $g_2=0.24$, $g_3=2/27<0.075$ in dimension four. Hence every $u_k$ must vanish. Run **node 155B-verify.cjs** in the code directory for the finite comparisons. The harmonic estimates and the variational argument are analytic.

## Larger exclusion intervals

To attain the stated values of $\beta$, repeat the trace estimate under $B_*\le\beta$ with two refinements. In the binomial series for $A_j$, raise the index of the first factor. Its term of index $i$ gains the factor $(q+i)/((i+1)k)\ge1/k$. All these terms occur without duplication in $A_{j+1}$. Thus $A_{j+1}\ge A_j/k$. Summing over the positive odd indices gives

$$
g_{k-1}+g_{k+1}-2g_k\ge(g_{k-1}-g_{k+1})/k.
$$

Since $c+(2k+c)/k\ge c+2=d$, the exact expression for $2D_k/\lambda_k$ now permits $H_n=2/d$.

Next use $g_{k+1}\le g_k$ in $W_k$. With $w_3=3/(6+c)$ and $w_k=1/2$ for $k\ge4$ we obtain

$$
\frac{W_k}{g_k}\le 1+w_k\left[\left(\frac{k(k+c)}{(k-1)(k+c-1)}\right)^{n/2}-1\right].
$$

Each factor $k/(k-1)$ and $(k+c)/(k+c-1)$ decreases. It therefore suffices to substitute $k=3,4$. This yields $U_3=8/5$ and $U_4=177/100$ as upper bounds.

For $\beta=9/20$ and $29/50$, respectively, the resulting higher-mode coefficients $2\beta((d+\beta+dU_n)/(2n^2)+2/d)$ are $397/400$ and $78967/80000$. The remaining degree-two comparison has surplus

$$
\frac{d(d-\beta)}{d+2}-2d g_2-\left[2\beta(2+d/2)-\frac{4d}{d+2}\right]g_3.
$$

This exceeds $0.148$ and $0.582$, respectively. For instance, after checking positivity of the bracket, use the upper bounds $n!\,2^{100}/\lfloor 2^{100}\lambda_k^{n/2}\rfloor$ for $g_k$ at $k=2,3$. Hence all the nonconstant modes vanish whenever $B_*\le\beta$, proving the theorem. Run **python -B local-tests.py** from the article directory with assertions enabled to check these rational comparisons and the concentration bounds.

A stronger one-sided restriction is available in [companion note PC-ESP-01-A278](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A278/paper.md). Neither test proves that the two first-moment remainders vanish.

## A global test using the antipodal average

There is also a direct bound that requires neither stationarity nor smoothness. Let $f\ge0$ be any centered probability density and put

$$
 E(x)=\tfrac12(f(x)+f(-x)),\qquad O(x)=f(x)-E(x),\qquad M=\|E\|_\infty.
$$

The notation $E$ in this section denotes a density, distinct from the energy $E(u)$ of the exponential problem. Suppose $1<M<\infty$. Then

$$
 \begin{aligned}
 \mathcal F(f)&\le -(b(M)-g_2)\|E-1\|_2^2-
              \left(\frac1{2M}-g_3\right)\|O\|_2^2,\\
 b(M)&=\frac{M\log M-M+1}{(M-1)^2}.
 \end{aligned}
$$

The same inequality holds for $M=1$ with $b(1)=1/2$. In particular,

$$
 \mathcal F(f)\le-\frac1{2000}\|f-1\|_2^2
 \quad\text{if}\quad
 \begin{cases}
 M\le9/2,& n=3,\\
 M\le11/2,&n=4.
 \end{cases}
$$

This covers every centered density whose antipodal average is a quadratic polynomial on the sphere, with no restriction on the degrees of its odd part. Indeed the average then has the form $x^\top Bx$ for a symmetric matrix, absorbing the constant into the diagonal. Nonnegativity implies $B\ge0$. Its trace is $d=n+1$ by normalization, hence $M\le d$. In particular this covers all centered nonnegative spherical polynomials of degree at most three.

To prove the estimate note that $|O|\le E$ and $f\le2M$. For $|v|\le1$ put

$$
 L(v)=\tfrac12[(1+v)\log(1+v)+(1-v)\log(1-v)]
$$

with the continuous endpoint convention. Then $L(v)\ge v^2/2$ with strict inequality for $v\ne0$, since $L(0)=L'(0)=0$ and $L''(v)=1/(1-v^2)$ inside the interval. Pairing antipodal points gives

$$
 \int f\log f-\int E\log E=\int E L(O/E)\ge \frac1{2M}\int O^2 ,
$$

where the integrand vanishes at $E=0$. For $s\ge0$ Taylor's formula with integral remainder gives

$$
 s\log s-s+1=(s-1)^2\int_0^1\frac{1-t}{1+t(s-1)}\,dt .
$$

The endpoint $s=0$ follows by continuity. The integral decreases in $s$ and equals $b(M)$ at $M$. Apply this bound to $E$ and use its mass one. The even nonconstant modes have degree at least two. Centering removes the first harmonics of $O$, leaving odd degrees at least three. These subspaces are orthogonal and invariant under $G$, whose multipliers decrease. Subtraction gives the claim. In fact, whenever $M\le1/(2g_3)$ replacing $f$ by $E$ strictly increases $\mathcal F$ unless $f=E$ almost everywhere.

For the numerical margins one may use $g_2<0.266$, $g_3<0.104$ for $n=3$ and $g_2=0.24$, $g_3=2/27$ for $n=4$. The lower bounds

$$
 \log(9/2)>1.5040,\qquad \log(11/2)>1.7047
$$

follow by summing $2z^{2j+1}/(2j+1)$ for $0\le j<14$ with $z=(M-1)/(M+1)$ at the respective endpoints and dropping the positive tail. From the code directory run **python -B antipodal.py** to check the rational comparisons. Thus a nonconstant maximizing density in the unrestricted relaxation must exceed the indicated cap in antipodal average. The estimate does not exclude such densities. The accompanying antipodal supplement proves strict negativity for nonconstant densities up to $M=1/(2g_3)$ inclusive. It extends the uniform $1/2000$ gap to $M\le24/5$ and $M\le67/10$ in dimensions three and four, respectively.
