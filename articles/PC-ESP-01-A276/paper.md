# Concentration thresholds for Onofri remainders and fourteen cases of attainment

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A276

We compute the exact loss-of-compactness level for low moments, classify the limiting configurations and obtain smooth extremizers in fourteen cases. A negative concentration level does not determine the sign of the optimum, which is always nonnegative.

## Statement

Use uniform probability $\sigma$ on $S^n$, $n\ge2$, and the nonpositive Laplacian. Let $m=1,2,3$ and take $N=2,n+2,2(n+1)$ respectively. On real mean-zero $u\in H^{n/2}(S^n)$ set

$$
 E(u)=\langle u,(-\Delta)^{n/2}u\rangle,\qquad
 J(u)=\log\int e^{nu}\,d\sigma-\frac n{2N(n-1)!}E(u).
$$

Use the spectral power, also in odd dimension. Require the probability proportional to $e^{nu}\,d\sigma$ to agree with $\sigma$ on polynomial restrictions through degree $m$. Write $C_{\rm best}(m,n)=\sup J$ on this class. See [Zhou and Zou, Theorems 1.4 and 1.5](https://arxiv.org/pdf/2610.26691#page=7) for the problem and positive results. The conformally covariant operator in higher dimensions has a different spectrum.

**Theorem.** The supremum over admissible sequences with $E(u_j)\to\infty$ of $\limsup J(u_j)$ is $B_{m,n}$, the explicit pair sum below. The level is negative for $2\le n\le4$ when $m=1$, for $2\le n\le6$ when $m=2$, and for $2\le n\le7$ when $m=3$. Every maximizing sequence for $C_{\rm best}$ then has a strongly convergent subsequence in $H^{n/2}$, and all maximizers are smooth.

We include the lower construction from [companion note PC-ESP-01-A275](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A275/paper.md) to give both directions.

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

## A symmetric concentrating sequence

Let $X=\{\xi_1,\ldots,\xi_N\}$ be an antipodal pair, a regular simplex or all signed coordinate vectors, respectively. For any smooth positive probability density $f$ invariant under the orthogonal symmetries of $X$, set

$$
 u=N(n-1)!(-\Delta)^{-n/2}(f-1).
$$

The normalized exponential inherits those symmetries. Central inversion suffices for the pair. For the simplex, coordinate permutations on the zero-sum hyperplane in $\mathbb R^{n+2}$ force zero mean and a scalar second moment of trace one. For the signed axes all odd moments vanish, with scalar second moment by signed permutations. Thus $u$ is admissible. Moment matching alone by $f$ would not justify this step. For $H(f)=\int f\log f\,d\sigma$, Jensen applied with $f\,d\sigma$ gives

$$
 J(u)\ge n\langle u,f\rangle-H(f)-\frac{nE(u)}{2N(n-1)!}
      = N\langle f,(K+R)f\rangle-H(f).
$$

Take $0<r<1$ and

$$
 b_i(x)=\frac{1-r^2}{1-2r x\cdot\xi_i+r^2},\qquad
 f_i=b_i^n,\qquad f=N^{-1}\sum_i f_i.
$$

The sphere map $T_i(x)=b_i(x)(x-r\xi_i)-r\xi_i$ has inverse obtained by reversing the parameter. Direct subtraction gives

$$
 1-T_i(x)\cdot T_i(y)=b_i(x)b_i(y)(1-x\cdot y).
$$

Its Jacobian is $b_i^n$ by the differential limit. Hence each $f_i$ has mass one and concentrates at $\xi_i$ as $r\uparrow1$. Changing variables in the two-point identity gives $\langle f_i,K f_i\rangle=H(f_i)$. Cross energies converge to $K(\xi_i,\xi_j)$ for $i\ne j$. On disjoint fixed caps around the respective centers use continuity. Off its own cap a density is uniformly $O((1-r)^n)$ and $\sup_y\int |K(x,y)|\,d\sigma(x)<\infty$.

Also $H(f)=H(f_1)-\log N+o(1)$. The error is the average under $f$ of the discrete entropy of $p_i=f_i/\sum f_j$. Under $f_i$, all other ratios $f_j/f_i$ tend to zero in probability by the displayed denominators, and the discrete entropy is bounded by $\log N$. Consequently $E(u)\to\infty$, since $H(f_1)\to\infty$ by concentration, and

$$
 \liminf J(u)\ge B_{m,n}:=\log N+\frac1N\sum_{i\ne j}K(\xi_i,\xi_j)
                         +\frac1N\sum_{i,j}R(\xi_i,\xi_j).
$$

The auxiliary density used to construct $u$ need not be its normalized exponential.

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

The differential limit gives Jacobian $B_z$. Under $h=(T_z)_*g$ both $H$ and $\mathcal K$ change by $-\int g\log B_z$, so $D$ is invariant. Here and below a density also denotes its probability measure. The map $z\mapsto-\int T_z x\,g(x)\,d\sigma(x)$ extends continuously as the identity on the boundary by dominated convergence and absence of atoms. A nonvanishing map would give a retraction after radial normalization. This proves the Hersch centering assertion, namely $h$ can be chosen with zero first moment.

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

**At the threshold.** If $\mathcal F_N(f_j)\to B_{m,n}$, the same proof for the selected cuts gives $\limsup_j\sum_{i>0}D(g_i)\le C r^2(1+|\log r|)$. Indeed the cap estimate retained a fixed negative coefficient. Taking radii to zero sufficiently slowly by a diagonal choice makes the individual deficits tend to zero while preserving the limiting block masses.

## Passage from densities to functions

For a mean-zero smooth $v$, the entropy identity for the probability proportional to $e^{tv}$ and $H\ge\mathcal K$ give $\log\int e^{tv}\le C_n t^2 E(v)$ by completing the square, since $P_k$ and $\lambda_k^{n/2}$ are comparable. Approximation and Fatou extend this to $H^{n/2}$. For admissible $u$ let $f=e^{nu}/\int e^{nu}$, in every finite $L^q$. The exact square completion reads

$$
 \mathcal F_N(f)-J(u)=\frac n{2N(n-1)!}
 E\big(u-N(n-1)!(-\Delta)^{-n/2}(f-1)\big).
$$

When $E(u_j)\to\infty$ and $J(u_j)$ is bounded below we must have $H(f_j)\to\infty$. Otherwise on a subsequence the identity $n\langle u_j,f_j\rangle-H(f_j)=\log\int e^{nu_j}$ and the spectral Cauchy bound $|\langle u_j,f_j\rangle|\le C\sqrt{E(u_j)H(f_j)}$ give a contradiction. Thus the density upper bound applies to any subsequence contributing a finite or positive infinite upper limit. The symmetric construction proves the opposite bound. If $J(u_j)$ tends to the level at diverging energy, the squared error above necessarily tends to zero as well.

## Evaluation

From one vertex the other inner products with multiplicities are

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

## Attainment

Since $J(0)=0$, the strict gap rules out unbounded energy for a maximizing sequence. Mean zero gives boundedness in $H^{n/2}$. Take a weakly converging subsequence with almost everywhere convergence. The exponential estimate gives uniform integrability for every fixed power, so the constraints and the logarithm pass to the limit. Lower semicontinuity of energy gives attainment and convergence of the energies gives strong convergence.

Take a basis $H_i$ of mean-zero polynomial restrictions through degree $m$. The differentials of $\int H_i e^{nu}$ on the mean-zero space are independent. Otherwise $H e^{nu}$ would be constant for a nonzero combination $H$, and integration forces that constant to vanish. Differentiability follows from the exponential estimate and the Taylor remainder bounded by a constant times $|h|^2 e^{n|h|}$ for an increment $h$, using Hölder and the finite-exponent Sobolev embeddings. The multiplier equation is therefore

$$
 (-\Delta)^{n/2}u=N(n-1)!\left[(1+\sum_i c_i H_i)
 \frac{e^{nu}}{\int e^{nu}}-1\right].
$$

Its right side is in $L^2$, giving $u\in H^n$. This is an algebra, and iteration proves smoothness. We have neither shown that all multipliers vanish nor excluded nonconstant maximizers in the first-moment questions in dimensions three and four.
