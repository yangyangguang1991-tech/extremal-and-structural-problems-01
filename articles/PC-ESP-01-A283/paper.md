# Three terms for the sharp logarithmic HLS stability constant at high dimension

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A283

We obtain a three-term expansion of the best stability coefficient for the squared $L^1$ distance to the family of conformal Jacobians in logarithmic Hardy-Littlewood-Sobolev inequalities. The real and CR coefficients first differ at order $l^{-2}$. The additional term comes from the exact norm of a quadratic projection and the conditional variance left after averaging on two sets.

## Theorem

In both models $\sigma$ denotes uniform probability and $Q$ is a quadratic form vanishing on constants. Its polarization is written $Q(F,G)$.

**Real sphere.** On $S^{d-1}$, $d\ge3$, take real $F\in H^{(d-1)/2}$ and $Q(F)=\langle F,PF\rangle/[2(d-1)!]$, where the degree-$k$ multiplier of $P$ for $k\ge1$ is $\Gamma(k+d-1)/\Gamma(k)$.

**CR sphere.** On $S^{2d-1}\subset\mathbb C^d$, $d\ge2$, use real CR pluriharmonic functions of finite energy. These are real sums of constants and pure holomorphic and antiholomorphic homogeneous components with $Q(F)=\langle F,A'F\rangle/(2d!)<\infty$, where $A'$ on either pure degree $k\ge1$ has multiplier $\Gamma(k+d)/\Gamma(k)$.

The Jacobians of the respective automorphisms are parametrized by the open unit ball. In the real and CR cases, respectively, they are

$$
 J_z(x)=\left(\frac{\sqrt{1-|z|^2}}{1-z\cdot x}\right)^{d-1},\qquad
 J_z(x)=\left(\frac{1-|z|^2}{|1-\langle x,z\rangle|^2}\right)^d ,
$$

where $\langle x,z\rangle=x\cdot\bar z$ in complex coordinates.

Use $l=d$ on the real sphere and $l=d+1$ on the CR sphere. With the logarithmic kernel $K$ below put $D(f)=\int f\log f-\langle f,K f\rangle$ and

$$
 \mathsf C_l=\inf_{f\notin\{J_z\}}\frac{D(f)}{\inf_z\|f-J_z\|_1^2},
$$

where $f$ ranges over finite-entropy probability densities. The family is closed in $L^1$ since parameters escaping to the boundary concentrate at a point along a subsequence. With $\theta=2/\pi$ we claim, separately for the two models,

$$
 \mathsf C_l=\frac12-\frac1{\pi l}
 -\frac{\theta}{2l^2}\big(\kappa+1-\theta\big)+O(l^{-7/3}),
 \qquad
 \kappa=\begin{cases}1&\mathrm{real},\\1/2&\mathrm{CR}.\end{cases}
$$

This result gives no explicit starting dimension. For uniform numerical lower bounds and the centered argument see [companion note PC-ESP-01-A282](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A282/paper.md). For the gamma argument see [companion note PC-ESP-01-A284](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A284/paper.md). We include both inputs to specify all hypotheses. In the proof $P$ will denote a projection once the energy operators have been introduced. The symbol $D$ here refers to a density deficit.

## Geometry and the dual kernel

Use the following distances, volume exponents and mean-zero kernels, respectively,

$$
 \begin{array}{c|c|c|c}
 &\rho(x,y)&N&K(x,y)\\ \hline
 \mathrm{real}&|x-y|&d-1&\tfrac{d-1}2(M-\log(1-x\cdot y))\\
 \mathrm{CR}&|1-\langle x,y\rangle|^{1/2}&2d&-d\log|1-\langle x,y\rangle|
 \end{array}
$$

Here $M=\int\log(1-x\cdot y)\,d\sigma(y)$. Both kernels are $-N\log\rho$ plus a constant. In the CR triangle inequality expand about an intermediate point $p$ and bound the mixed term by $|x-p||y-p|\le2\rho(x,p)\rho(y,p)$. In both cases $\sigma(B_\rho(x,r))\asymp r^N$ for $0<r\le1$, with constants depending on the dimension. In the CR case take $x$ at the first coordinate pole and write $y=(e^{i\theta}\sqrt{1-|w|^2},w)$. The small ball is sandwiched between boxes $|\theta|<c r^2$, $|w|<c r$ with two choices of $c$, and the smooth volume density is comparable to one there.

In real degree $k\ge1$ the eigenvalue of $K$ is $n!\Gamma(k)/(2\Gamma(k+n))$, $n=d-1$. Indeed the normalized zonal harmonic $Z_k(1)=1$ satisfies

$$
 \frac{\mathbb E[(1-t)^{-s}Z_k(t)]}{\mathbb E[(1-t)^{-s}]}
 =\frac{(s)_k}{(n-s)_k}
$$

for a uniform coordinate $t$, $s$ near zero and rising factorials. This follows by inserting Jacobi's Rodrigues formula for $(1-t^2)^{(n-2)/2}Z_k$, proportional to the $k$th derivative of $(1-t^2)^{k+(n-2)/2}$ with factor $(-1)^k/[2^k(n/2)_k]$, integrating by parts and using the beta integral. Differentiate at zero and apply the addition formula.

In the CR case the eigenvalue is $d!\Gamma(k)/(2\Gamma(k+d))$ on both pure components and zero elsewhere. The holomorphic projection kernel is $\binom{k+d-1}k\langle x,y\rangle^k$ by orthogonality and $\int |x^\alpha|^2=\alpha!(d-1)!/(|\alpha|+d-1)!$, obtained by polar integration of independent complex Gaussians. Multiplying by the asserted eigenvalue and adding the conjugate gives the logarithm series. Abel factors tending to one justify summation, since squared multipliers times multiplicities are summable and the Abel limit is pointwise correct off the diagonal.

In particular $\mathcal K(g)=\langle g,Kg\rangle$ is nonnegative and for mean-zero $g\in L^2$,

$$
 |\langle F,g\rangle|^2\le4 Q(F)\mathcal K(g).
$$

This follows componentwise by Cauchy, and any components in the kernel of $K$ other than constants are orthogonal to $F$.

## Exponential input

The sharp centered exponential input on the real two-sphere is due to [Gui and Moradifam, Theorem 1.2](https://arxiv.org/pdf/1605.06481#page=5), in the normalization of [Carlen, equation (52)](https://arxiv.org/pdf/2312.00614#page=14). In higher real dimensions use [Gui, Li, Wei and Ye, Theorem 1.2](https://arxiv.org/pdf/2608.13497#page=4). For the CR case use [Chen and Lu, Theorems C and 1.1](https://arxiv.org/pdf/2610.29877#page=4) and [their automorphism formulas](https://arxiv.org/pdf/2610.29877#page=8), with their $n=d-1$. For the CR inequality see also [Li and Sun, Corollary 1.2](https://arxiv.org/pdf/2610.31092#page=4), which permits omission of degree one from the energy. These results give

$$
 L(F):=\log\int e^{F-\bar F}\le Q(F)/2\quad
 \text{if }\int x e^F=0,\qquad \bar F=\int F .
$$

Equality requires a constant. The unrestricted bound is $L(F)\le Q(F)$, with equality on constants plus the log Jacobians.

## A centered inequality for densities

Use $H(f)=\int f\log f$ and $H(f\mid b)=\int f\log(f/b)$ for probability densities, with the usual zero convention. We need

$$
 H(f)\ge2\mathcal K(f)\quad\text{if }\int x f=0 .
$$

In the CR case this centered density inequality, including its sharpness and equality statement, is precisely [Li and Sun, Theorem 1, equation (1.10)](https://arxiv.org/pdf/2610.31092#page=4) with $m=1$, $N=d$ and $\mathcal K(f)=dS[f]$ in their notation. Their Section 2 also uses localized entropy and subcritical minimization. We give the argument in both geometries to identify the minimizing Jacobian and to prepare the quantitative distance estimates.

The classical unrestricted bound $\mathcal K(f)\le H(f)$ is the derivative of [Frank and Lieb, Theorem 2.2](https://arxiv.org/pdf/1010.5821#page=3) at zero kernel exponent in the real case. Normalize by the value at one and differentiate the squared norm with exponent $2n/(2n-\lambda)$ at $\lambda=0$, then multiply by $n$. Extend from bounded densities by truncation and renormalization, adding a constant to the kernel to use monotone convergence. For CR use [Branson, Fontana and Morpurgo, Theorem 4.1](https://arxiv.org/pdf/0712.3905#page=43). Cross integrals for two finite-entropy densities are absolutely convergent by applying these bounds to their average. Positive semidefiniteness on signed differences, also after removal of degree one, follows by bounded truncation.

For $1<\beta<2$ maximize $\beta\mathcal K(f)-H(f)$ among centered finite-entropy probabilities. No pluriharmonicity of the density is assumed. Every ball of radius $r$ has mass at most $b=1/(2-r^2)$ for $r$ small by integrating one plus the real coordinate toward its pole. Choose $r$ and $t$ so $\beta b<t<1$. On $\rho(x,y)<r$ apply

$$
 t K(x,y)f(y)\le f(y)\log f(y)-f(y)+e^{tK(x,y)} .
$$

The last term has bounded integral by the volume exponent. Integrating against $f(x)$ gives $\mathcal K(f)\le(b/t)H(f)+C$, bounding negative entropy by $1/e$ and using boundedness off this neighborhood. Hence maximizing sequences have bounded entropy.

Uniform integrability gives a subsequential weak measure limit with a density. The kernel integral is continuous along this sequence. Indeed on $\rho<r$ the positive kernel integral is at most $C(\sup_x f(B_\rho(x,r)))\int(f\log f)_++Cr^{N/2}$ by the same argument with $t=1/2$, tending uniformly to zero. Elsewhere use continuous truncation. Lower semicontinuity of entropy gives attainment. The maximizer is positive almost everywhere. Mixing in $\varepsilon$ of the constant density changes energy by $O(\varepsilon)$ and on a positive-measure zero set would change entropy by $\varepsilon\log\varepsilon$ times that measure, with the remaining increase at most $O(\varepsilon)$ by convexity.

Testing $f(1+t\psi)$ with bounded $\psi$ orthogonal to constants and coordinates under $f$ gives

$$
 \log f=2\beta K f+\ell\cdot_{\mathbb R}x+c
$$

by finite-dimensional linear algebra. The kernel potential is bounded by the same Young estimate at fixed $x$, since $K$ is bounded below. Hence $f$ is bounded above and away from zero. Spectral smoothing first puts $\log f$ in ordinary $H^{d-1}$ in the real case or $H^d$ in the CR case. These spaces are algebras since the ordinary dimensions are $d-1,2d-1$, respectively. Iteration gives smoothness.

## Automorphisms and the linear multiplier

Use the maps sending $z$ to zero with inverse given by changing $z$ to $-z$. For $z\ne0$ and $P_z$ the projection onto its real or complex line, the common expression is

$$
 \tau_z(x)=\frac{P_z x+\sqrt{1-|z|^2}(I-P_z)x-z}{1-\langle x,z\rangle},
 \qquad \tau_0(x)=x .
$$

Their surface Jacobians are $J_z$. In the real case this follows from the chord identity by a differential limit, and the CR formula is in [Chen and Lu, Section 2](https://arxiv.org/pdf/2610.29877#page=9). Directly

$$
 |1-\langle\tau_z x,\tau_z y\rangle|=
 \frac{(1-|z|^2)|1-\langle x,y\rangle|}
 {|1-\langle x,z\rangle||1-\langle z,y\rangle|}.
$$

Under pushforward both $H$ and $\mathcal K$ change by $-\int f\log J_z$ and their difference is invariant. The kernel energy of a zero-mass difference is invariant too.

Differentiate along $z=t v$ at zero. Although this variation need not preserve centering, it can be used in the multiplier equation. Both derivatives of $H,\mathcal K$ vanish by centering. Thus

$$
 \ell\cdot_{\mathbb R}\int[-v+\langle x,v\rangle x] f=0.
$$

If $\ell\ne0$ take $v=\ell$. The integrand paired with $\ell$ is at most $-|\ell|^2+|\langle x,\ell\rangle|^2$, strictly negative almost everywhere. Hence $\ell=0$. Now $\log f$ belongs to the required energy space, including the pure-component restriction in the CR case. Since $Q(2\beta K f)=\beta^2\mathcal K(f)$, apply the centered exponential theorem to $\log f$ to get

$$
 -c\le \tfrac{\beta^2}2\mathcal K(f),\qquad
 H(f)=2\beta\mathcal K(f)+c\ge\beta\mathcal K(f).
$$

The constant density gives zero, so the bound holds for every centered density. Let $\beta\uparrow2$. At equality the given density itself maximizes at $\beta=2$, and repeating positivity, regularity and the multiplier calculation yields equality in the centered exponential theorem. Thus $f=1$.

## Centering and sharp distances

There is a $z$ for which $h=(\tau_z)_* f$ is centered. Indeed the negative barycenter after pushforward extends continuously as the identity at the unit ball boundary by dominated convergence and absence of atoms. If it avoided zero, normalization would retract the closed ball onto the boundary. For centered $h$, $\int h\log J_w<0$ for $w\ne0$. To see this use $|1-\langle x,w\rangle|\ge1-\operatorname{Re}\langle x,w\rangle$ and the strict chord lower bound for $\log(1-|w|a)$ on $-1<a<1$, with $a=\operatorname{Re}\langle x,w/|w|\rangle$ of mean zero.

Thus the uniform density uniquely minimizes relative entropy to the family for centered $h$. The family is carried onto itself by simultaneous pushforward by the chain rule, and $\tau_z$ sends $J_z$ to one. Relative entropy is invariant under this joint change of variables, so $z$ uniquely minimizes $H(f\mid J_z)$, and

$$
 H(f\mid J_z)=H(h),\qquad
 \mathcal K(f-J_z)=\mathcal K(h).
$$

Their difference is the fixed deficit for every parameter. At the minimizing parameter $z$ the centered bound gives $D(f)\ge H(f\mid J_z)/2$ and $D(f)\ge\mathcal K(f-J_z)$. To verify sharpness take the already centered mixture $(J_{re}+J_{-re})/2$ for a unit vector $e$, $r\uparrow1$. Its entropy equals $H(J_{re})+O(1)$ by the mixing bound $\log 2$. The two self-energies each equal $H(J_{re})\to\infty$ by invariance and concentration. Cross energy stays bounded by separation, since outside a fixed cap at its own center each density tends uniformly to zero and $\sup_x\int |K(x,y)|\,d\sigma(y)<\infty$. Thus the mixture energy equals $H(J_{re})/2+O(1)$, giving both limiting ratios.

## The quadratic projection

Write $m=d$ in the real case and $m=2d$ in the CR case for the ordinary real ambient dimension. Let $P$ denote orthogonal projection onto degree two, retaining just the real part of the pure components in the CR case. Put $\theta=2/\pi$ and

$$
 B_m=\sup_{\|Y\|_2=1,\ PY=Y}\|Y\|_1 .
$$

Every such $Y$ extends to a trace-free real quadratic form $x^\top Cx$. Holomorphic quadratics have harmonic real and imaginary parts. For standard real Gaussian $Z$, independence of radius and direction gives

$$
 \int |Y|=\sqrt{1+2/m}\,
 \frac{\mathbb E|Z^\top C Z|}{\sqrt{\mathbb E|Z^\top C Z|^2}} .
$$

The trace-free gamma lemma proved at the end therefore yields

$$
 B_m=\sqrt{1+2/m}\,
 \frac{c(\lfloor m/2\rfloor/2)c(\lceil m/2\rceil/2)}{c(m/2)},\qquad
 c(s)=2s^{s-1/2}e^{-s}/\Gamma(s).
$$

The real extremizer comes from the closest split of the eigenvalue multiplicities, and in the CR case $\operatorname{Re}\sum_{j=1}^d x_j^2$ realizes the balanced split. By Stirling,

$$
 \log c(s)=\tfrac12\log(2/\pi)-1/(12s)+O(s^{-3}),\qquad
 B_m^2=\theta(1+1/m)+O(m^{-2}).
$$

Two uniform estimates for normalized $Y$ will be useful. There are absolute constants $c_0,C>0$ with

$$
 \int e^{c_0 |Y|}\le C,\qquad \sigma\{|Y|\le u\}\le C\sqrt u\qquad (0<u\le1).
$$

To see this diagonalize the Gaussian quadratic and normalize to variance one. Write $W=\sum a_i(Z_i^2-1)$, $2\sum a_i^2=1$. Then $W=Y(Z/|Z|)|Z|^2/\sqrt{m(m+2)}$. The independent radial factor belongs to $[1/3,3]$ with probability bounded below uniformly, by concentration for large $m$ and positivity in the finitely many smaller dimensions. For $|\tau|\le1/4$, the log moment generating function of $W$ is the sum of $-\tau a_i-\tfrac12\log(1-2\tau a_i)$, bounded by $C\tau^2\sum a_i^2$. Its characteristic function has modulus

$$
 \prod_i(1+4a_i^2 v^2)^{-1/4}\le(1+2v^2)^{-1/4}.
$$

Bound the small-ball indicator for $W$ by $e^{1/2}\exp(-W^2/(2u^2))$. Fourier inversion bounds its expectation by $C u\int e^{-u^2v^2/2}(1+2v^2)^{-1/4}\,dv\le C'\sqrt u$. The radial comparison proves both estimates.

## Upper bound at the true distance

Choose a quadratic $Y$ with equal numbers of positive and negative eigenvalues of equal magnitude on $k=2\lfloor m/2\rfloor$ coordinates and zero on any remaining coordinate. Normalize its spherical norm to one and use the pure example above in the CR case. Let $s=\operatorname{sgn}Y$. Then $s$ is even, has mean zero by exchanging the two blocks, and $|s|=1$ almost everywhere. In the CR case multiplication by the imaginary unit changes the sign. Put

$$
 \lambda=\frac1{2l},\qquad b_*=\|Ps\|_2^2,\qquad
 v=Ps-b_*s,\qquad h=s+2\lambda v .
$$

We have $(\int |Y|)^2\le b_*\le B_m^2$. The same gamma calculation on the $k$ active coordinates gives $\int|Y|=\sqrt{1+2/m}\,c(k/4)^2/c(k/2)$, so $b_*=B_m^2+O(m^{-2})$, also for odd $m$. Furthermore $\int sh=1$, $\|v\|_2^2=b_*(1-b_*)$, and $h$ is even, bounded in fixed dimension and mean zero.

For fixed dimension let $f_\varepsilon=1+\varepsilon h$ with $\varepsilon>0$ small. The deficit is $\varepsilon^2(\|h\|_2^2/2-\mathcal K(h))+O_l(\varepsilon^3)$. The distance to the Jacobians is at least $\varepsilon-O_l(\varepsilon^2)$. Indeed parameters giving distance at most $2\varepsilon$ have $\|J_z-1\|_1=O_l(\varepsilon)$. They must tend to zero by boundary concentration and interior injectivity. The first derivative of $J_z$ at zero is a real linear function of $x$ with $L^1$ norm a positive dimension-dependent multiple of $|z|$, so $|z|=O_l(\varepsilon)$. Evenness of $s$ kills this derivative under integration, and testing the distance against $s$ gives the bound.

Taking $\varepsilon\downarrow0$ first, use $\mathcal K(h)\ge\lambda\|Ph\|_2^2$ and $Ph=(1+2\lambda(1-b_*))Ps$ to get

$$
 \mathsf C_l\le\tfrac12-\lambda B_m^2-2\lambda^2\theta(1-\theta)+O(l^{-3}).
$$

Here the test has $\|h\|_2^2=1+4\lambda^2b_*(1-b_*)$. The correction $v$ supplies the second-order improvement over the unmodified sign test.

## Binary decomposition

Assume $f\ne1$ is centered. Put $U=\{f\ge1\}$, $p=\sigma(U)$, $q=1-p$ and $t=\|f-1\|_1/2$. Then $p,q>0$ and $0<t\le q$. Write

$$
 b=(1+t/p)1_U+(1-t/q)1_{U^c},\quad
 g=f-b,\quad R=H(f\mid b)=H(f)-H(b).
$$

Both block integrals of $g$ vanish. If $b=0$ on a block then $f$ vanishes there almost everywhere. Integrating the second derivative of the binary entropy gives

$$
 \frac{H(b)}{t^2}=\int_0^1\frac{1-s}{(p+st)(q-st)}\,ds
 \ge h=\frac2{1-4(p-1/2+t/3)^2-2t^2/9}.
$$

Indeed average $2/(1-4(p+st-1/2)^2)$ under density $2(1-s)$ and apply Jensen to the function of the square. The mean and variance of $s$ are $1/3,1/18$. The endpoint follows by continuity. In particular $h\ge2+8(p-1/2+t/3)^2+4t^2/9$.

## Controlling large values by entropy

For the lower bound take the centered representative by the automorphism argument. Its distance to the family is at most $2t$. Let $K_+$ be $K$ with degree one removed and denote the associated quadratic form by $\mathcal K_+$. It is positive semidefinite with operator norm $\lambda$. Only the case

$$
 \frac{D(f)}{4t^2}\le\tfrac12-\lambda B_m^2
$$

needs consideration. In particular $D(f)\le2t^2$ and the centered inequality gives $H(f)\le4t^2$. The binary integral implies $p>1/200$, $q\ge1/8$. Indeed its integrand is at least $(1-s)/(p+s)$ and at least $(1-s)/q$, giving $4\ge(1+p)\log((1+p)/p)-1$ and $4\ge1/(2q)$. Thus $b\le200$, $\|b-1\|_2^2=t^2/(pq)\le C t^2$ and $R\le4$.

Fix $L$ large and put $a=\log(L/200)-1\ge10$, $f_0=\min(f,L)$ and $f_1=(f-L)_+$. For the nonnegative integrand $x\log(x/b)-x+b$ of relative entropy, truncation toward $b$ decreases the value and the second derivative on $(0,L]$ is at least $1/L$. Thus

$$
 \|f_0-b\|_2^2\le2LR,\qquad\mathcal K_+(f_0-b)\le LR/l.
$$

On $f>L$ the integrand is at least $af$. With $m_1=\int f_1$,

$$
 m_1\le R/a,\qquad
 \int f_1\log f_1\le\int_{f>L} f\log f\le[1+(1+\log200)/a]R .
$$

Apply unrestricted logarithmic HLS to $f_1/m_1$ when $m_1>0$. Since $x^2\log(1/x)$ increases up to $4/10$, this gives

$$
 \mathcal K_+(f_1)\le [1+(1+\log200)/a]R^2/a+(R/a)^2\log(a/R).
$$

Zero terms are understood by limits. By positivity $\mathcal K_+(g)$ is at most twice the sum of the two bounds. Relative to $R$ the last display can be made uniformly small for $R\le4$ by fixing $a$ large, and then $L/l$ tends to zero. Hence $\mathcal K_+(g)\le R/4$ for large $l$.

Set $W=\mathcal K_+(b)=O(t^2/l)$. Positivity and centering now yield

$$
 D(f)\ge H(b)+R-(\sqrt W+\tfrac12\sqrt R)^2\ge H(b)+R/2-2W .
$$

The binary bound gives $t^2+(p-1/2)^2=O(l^{-1})$ and $R=O(t^2/l)=O(l^{-2})$. Return to the tail estimate with the same fixed $L$. Dividing it by $R$ now gives $O(l^{-2}\log l)$ uniformly, by monotonicity of $R\log(a/R)$ near zero. Consequently

$$
 \mathcal K_+(g)\le C R/l .
$$

## A second localization

Use $s=2\,1_U-1$ in the lower bound and put

$$
 u=(b-1)/(2t)=\frac{s-\bar s}{4pq},\qquad
 v=g/(2t),\qquad r=R/(4t^2),\qquad \beta=\|Ps\|_2^2 .
$$

Here $\beta\le B_m^2$ by duality. The binary bound gives $H(b)/(4t^2)\ge1/2+c_1(t^2+(p-1/2)^2)$ for an absolute $c_1>0$. The positive multipliers after degree two are at most $1/[l(l+1)]$. The bound on $\beta$ follows by testing $s$ against $Ps/\|Ps\|_2$ when $Ps\ne0$. Using $4pq=1-O(l^{-1})$,

$$
 \mathcal K_+(u)=\lambda\beta+O(l^{-2}),\qquad
 \mathcal K_+(v)=O(r/l),\qquad
 |\langle u,K_+v\rangle|\le C\sqrt r/l .
$$

Since $D(f)/(4t^2)=H(b)/(4t^2)+r-\mathcal K_+(u+v)$, comparison with the assumed upper bound and $2C\sqrt r/l\le r/4+4C^2/l^2$ gives

$$
 t^2+(p-1/2)^2+r=O(l^{-2}),\qquad B_m^2-\beta=O(l^{-1}).
$$

In particular the normalized quadratic $Y=Ps/\sqrt\beta$ satisfies $\int(|Y|-sY)\le B_m-\sqrt\beta=O(l^{-1})$. Outside $|Y|\le l^{-2/3}$ a sign mismatch costs at least $2l^{-2/3}$ in this integral, and inside the small-ball estimate applies. Thus the mismatch set has mass $O(l^{-1/3})$. As $\operatorname{sgn}Y$ is even, the squared norm of the entire odd projection of $s$ is $O(l^{-1/3})$. The degree-three contribution to $\mathcal K_+(u)$ is therefore $O(l^{-7/3})$. All degrees from four onward have multipliers $O(l^{-3})$. We conclude

$$
 \mathcal K_+(u)\le\lambda B_m^2+O(l^{-7/3}).
$$

By Cauchy in the kernel seminorm, the cross term outside degree two is $O(l^{-5/2})$, even using only the $O(l^{-2})$ bound for the higher part of $\mathcal K_+(u)$ and $\mathcal K_+(v)=O(l^{-3})$. All such pairings with the possibly unbounded $g$ follow by truncation, since the discarded projections have bounded smooth kernels in each fixed dimension.

## A sharp cross term

Write

$$
 Z=Pu-\frac{\|Pu\|_2^2}{\|u\|_2^2}u .
$$

The span of $1,u$ is the space of block constants. Thus $\int bZ=0$ and $\int g Z=\int g Pu$. Here $\|u\|_2^2=1/(4pq)=1+O(l^{-2})$, $\|Pu\|_2^2=\theta+O(l^{-1})$ and $\|b-1\|_\infty=O(l^{-1})$. Hence

$$
 \int bZ^2=\theta(1-\theta)+O(l^{-1}).
$$

The quadratic exponential estimate above, boundedness of $u$ and $\|Pu\|_2=O(1)$ give a uniform exponential moment of $|Z|$ with some fixed positive exponent. Therefore for $\alpha=4\lambda t$ the entropy inequality and Taylor expansion give

$$
 \begin{aligned}
 2\lambda\langle v,Pu\rangle
 &=\frac{\lambda}{t}\int gZ
 \le\frac{\lambda}{t\alpha}\left(R+\log\int b e^{\alpha Z}\right)\\
 &\le r+2\lambda^2\theta(1-\theta)+O(l^{-3}).
 \end{aligned}
$$

Indeed the logarithm equals $\alpha^2\int bZ^2/2+O(\alpha^3)$ uniformly. This choice cancels precisely the entropy remainder. Combining the estimates gives

$$
 \frac{D(f)}{4t^2}\ge\tfrac12-\lambda B_m^2-2\lambda^2\theta(1-\theta)-O(l^{-7/3}).
$$

Together with the true-distance upper test this proves the expansion upon substituting $m=l$ or $m=2(l-1)$. No interchange of the small-perturbation limit with the dimension limit is required.

## Appendix on the trace-free gamma estimate

We reset the notation for this argument. The needed formula follows by taking all shapes equal to $1/2$ under the linear constraint. We include the classification to distinguish the trace-free maximum from the unrestricted one.

Let $Y_i$ be independent gamma variables of rate one and shape $\alpha_i>0$, with densities $y^{\alpha_i-1}e^{-y}/\Gamma(\alpha_i)$ for $y>0$. For $m\ge2$ use real coefficients and write

$$
 X=\sum_{i=1}^m\lambda_i(Y_i-\alpha_i),\quad
 \sum_i\alpha_i\lambda_i^2=1,\quad
 A=\sum_i\alpha_i,\quad B=\sum_i\alpha_i\lambda_i,\quad
 c(s)=\frac{2s^{s-1/2}e^{-s}}{\Gamma(s)}.
$$

Let $a,b$ be the two smallest shapes counted with multiplicity.

**Theorem.** The sharp bounds are

$$
 \frac{c(a)c(b)}{c(a+b)}\le\mathbb E|X|\le c(A).
$$

The upper bound requires all coefficients equal up to a common choice of sign, hence all $1/\sqrt A$ or all $-1/\sqrt A$. The lower bound requires exactly two nonzero coefficients on a pair of smallest shapes, proportional to $(b,-a)$ in shape order, with divisor $\sqrt{ab(a+b)}$ and an arbitrary overall sign.

**Additional linear constraint.** If $B=0$, the minimum is unchanged and the exact maximum becomes

$$
 \frac{c(s)c(A-s)}{c(A)},\qquad
 s=\sum_{i\in I}\alpha_i,\quad |s-A/2|\ \text{minimal},
$$

where $I$ runs over nonempty proper subsets. Equality requires constant coefficients on the two parts of such a partition, proportional to $(A-s,-s)$ with divisor $\sqrt{s(A-s)A}$. Every partition tied for the closest split gives equality.

## Prior work and scope

[Eriksson, Theorem 1.3](https://airr.science/papers/ARR-2026-3YM4JP3EP89N6A78/versions/v1/ARR-2026-3YM4JP3EP89N6A78-v1.pdf#page=5) states the common-shape lower bound and equality cases for **every** $\alpha\ge1/2$. The [AIRR record](https://airr.science/papers/ARR-2026-3YM4JP3EP89N6A78/versions/v1/) marks the manuscript as unrefereed. Here its normalization agrees with ours by the duplication formula for the gamma function. The three values $1/2,1,2$ are examples within this range. We give a direct argument including unequal shapes, shapes below $1/2$, the upper bound and the extra linear constraint.

[Bartczak, Nayar and Zwara, Question 6](https://arxiv.org/pdf/2005.11705#page=13) asks about powers $p>2$. [Chasapis, Singh and Tkocz, Theorem 5](https://arxiv.org/pdf/2201.08284#page=4) treats integer moments. [Pang](https://arxiv.org/abs/2609.05914) studies higher absolute moments and [another manuscript by Eriksson](https://airr.science/papers/ARR-2026-19R9ENGD2X81HR2E/versions/v1/) reports results above two. None of those higher-power statements is used here. Our exponent is one throughout.

## The stationary equation in both problems

The objective $F=\mathbb E|X|$ is differentiable on the coefficient ellipsoid by dominated convergence, since $X$ has no atom and the coordinates have finite first moments. Extrema exist by compactness. Lagrange multipliers and homogeneity give

$$
 \mathbb E[(Y_i-\alpha_i)\operatorname{sgn}X]=F\alpha_i\lambda_i .
$$

For the constrained problem a term $\nu\alpha_i$ might initially occur on the right. The gradients of the constraints are independent because nonzero constant coefficients cannot have $B=0$. The total $T=\sum Y_i$ is independent of all proportions $Y_i/T$, as follows by the change of variables to total and proportions with Jacobian $T^{m-1}$. Since $B=0$, $\operatorname{sgn}X$ depends only on the proportions. Summing the multiplier equations gives zero on the left and $\nu A$ on the right. Thus the same equation holds.

Remove zero coefficients and combine all equal nonzero coefficients. A sum within a group is again gamma with the sum of shapes, independently across groups. The equations persist by summation. Use the same notation for the $k$ groups, now with distinct nonzero coefficients.

Choose a smooth nondecreasing $\phi$ equal to the sign outside $[-1,1]$ with derivative bounded below by a positive constant on $[-1/2,1/2]$. Put $\phi_\varepsilon(t)=\phi(t/\varepsilon)$ and

$$
 D_i=\mathbb E[Y_i\phi_\varepsilon'(X)],\qquad
 D_{ij}=\mathbb E[Y_iY_j\phi_\varepsilon'(X)].
$$

Integration by parts in $Y_i$ gives $\lambda_i D_i=\mathbb E[(Y_i-\alpha_i)\phi_\varepsilon(X)]$. The endpoint factor $y^{\alpha_i}e^{-y}$ vanishes for every allowed shape. Hence $D_i\to F\alpha_i$. Insert $Y_j$ before integrating and subtract the reversed identity for $i\ne j$ to obtain

$$
 (\lambda_i-\lambda_j)D_{ij}
   =\mathbb E[(\alpha_jY_i-\alpha_iY_j)\phi_\varepsilon(X)].
$$

The limit is $D_{ij}\to F\alpha_i\alpha_j$ because the coefficients are distinct. Finally

$$
 \sum_j\lambda_j D_{ij}-B D_i=\mathbb E[Y_i X\phi_\varepsilon'(X)]\to0
$$

since $X\phi_\varepsilon'(X)$ is uniformly bounded and tends to zero almost surely. Solving for the diagonal gives $D_{ii}\to F\alpha_i^2$. Thus

$$
 \lim_{\varepsilon\downarrow0}
 \mathbb E\big[(Y_i/\alpha_i-Y_j/\alpha_j)^2\phi_\varepsilon'(X)\big]=0.
$$

At every point in the open positive orthant on $\sum_i\lambda_i y_i=B$ the ratios $y_i/\alpha_i$ must therefore coincide. Otherwise a closed ball in the orthant centered at a violating point would have a positive lower bound for the squared difference and the joint density. Its slab $|X|\le\varepsilon/2$ has volume at least a constant times $\varepsilon$ for small $\varepsilon$, and the derivative there is bounded below by a positive multiple of $1/\varepsilon$. This contradicts the limit. No regularity of the density of $X$ at zero is required.

The hyperplane passes through the interior point $(\alpha_i)$ and its relatively open intersection has dimension $k-1$. Containment in a ray forces $k\le2$. If $k=2$, its line contains the origin, hence $B=0$.

## Candidate values and ordering

One nonzero group of total shape $s$ gives $(Y-s)/\sqrt s$ up to sign. Integration of $(y^se^{-y})'=(s-y)y^{s-1}e^{-y}$ on $[s,\infty)$ and centering give $\mathbb E|Y-s|/\sqrt s=c(s)$. This also settles the one-variable case.

Two groups of shapes $s,t$ produce $X=\pm(tY-sZ)/\sqrt{st(s+t)}$. The sum $Y+Z$ is independent of $U=Y/(Y+Z)$, which has law $\operatorname{Beta}(s,t)$. Integrating the derivative of $u^s(1-u)^t$ from $p=s/(s+t)$ to one yields

$$
 \mathbb E|U-p|=\frac{2p^s(1-p)^t}{(s+t)\mathrm B(s,t)},\qquad
 \mathbb E|X|=\frac{(s+t)^2\mathbb E|U-p|}{\sqrt{st(s+t)}}
 =\frac{c(s)c(t)}{c(s+t)}.
$$

These configurations are stationary. Zero coefficients give zero derivatives by independence. Within each group the conditional expectation of each coordinate given its group total is proportional to its shape. For two groups the common translation direction is tangent to the ellipsoid and has zero derivative by independence of total and proportions. The radial direction is fixed by homogeneity, proving the stationarity equation. The single group follows directly by the same conditional expectation.

By the Euler product,

$$
 (\log c)''(s)=\frac1s+\frac1{2s^2}-\sum_{j\ge0}\frac1{(s+j)^2}<0 .
$$

Indeed the strict trapezoidal upper sums of $(s+x)^{-2}$ exceed its integral $1/s$. Stirling's formula gives $c(s)\to\sqrt{2/\pi}$. Strict concavity of the logarithm and its finite limit force strict increase. Thus the two-group value increases strictly in each shape and lies strictly below either single-group value. Sorted group shapes are at least $a,b$ componentwise. Equality there requires two singleton groups, since all original shapes are positive and the two group totals would sum to the least possible two-coordinate sum. This proves the minimum. The unrestricted maximum uses all coordinates in one group. With $B=0$ only two-group configurations remain. Any unused coordinate could be added to one group, readjusting the two coefficients to preserve both constraints and strictly raising the value. With total fixed, strict log concavity gives precisely the closest splits asserted above.

## Quadratic forms and Dirichlet coordinates

For common shape $\alpha$, the unrestricted endpoints are $c(\alpha)^2/c(2\alpha)$ and $c(m\alpha)$. At $\alpha=1/2,1,2$ the lower values are $2/\pi,1/\sqrt2,3/4$, respectively. For a standard Gaussian $Z\in\mathbb R^m$ and a nonzero real symmetric matrix $C$, diagonalize and use $Z_i^2/2\sim\Gamma(1/2,1)$. Then

$$
 \frac2\pi\le
 \frac{\mathbb E|Z^\top C Z-\operatorname{tr}C|}{\sqrt{2\operatorname{tr}(C^2)}}
 \le c(m/2)<\sqrt{2/\pi}.
$$

For $m\ge2$ the lower endpoint requires precisely two nonzero opposite eigenvalues and the upper requires a scalar matrix. For trace zero and $m\ge2$, the exact upper endpoint is instead

$$
 \frac{c(\lfloor m/2\rfloor/2)c(\lceil m/2\rceil/2)}{c(m/2)}.
$$

There are two constant eigenvalue groups with sizes as equal as possible and weighted sum zero, including for odd $m$.
