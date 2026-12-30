# Logarithmic HLS stability on real and CR spheres and a uniform distance bound

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A282

We derive sharp relative-entropy and kernel-energy distance bounds from centered logarithmic Hardy-Littlewood-Sobolev inequalities. A binary entropy estimate and a kernel row bound give a uniform coefficient of $0.273$ for the squared $L^1$ distance. A polynomial certificate raises it to $0.27318$.

## Models

In both models $\sigma$ denotes uniform probability and $Q$ is a quadratic form vanishing on constants. Its polarization is written $Q(F,G)$.

**Real sphere.** On $S^{d-1}$, $d\ge3$, take real $F\in H^{(d-1)/2}$ and $Q(F)=\langle F,PF\rangle/[2(d-1)!]$, where the degree-$k$ multiplier of $P$ for $k\ge1$ is $\Gamma(k+d-1)/\Gamma(k)$.

**CR sphere.** On $S^{2d-1}\subset\mathbb C^d$, $d\ge2$, use real CR pluriharmonic functions of finite energy. These are real sums of constants and pure holomorphic and antiholomorphic homogeneous components with $Q(F)=\langle F,A'F\rangle/(2d!)<\infty$, where $A'$ on either pure degree $k\ge1$ has multiplier $\Gamma(k+d)/\Gamma(k)$.

The Jacobians of the respective automorphisms are parametrized by the open unit ball. In the real and CR cases, respectively, they are

$$
 J_z(x)=\left(\frac{\sqrt{1-|z|^2}}{1-z\cdot x}\right)^{d-1},\qquad
 J_z(x)=\left(\frac{1-|z|^2}{|1-\langle x,z\rangle|^2}\right)^d ,
$$

where $\langle x,z\rangle=x\cdot\bar z$ in complex coordinates.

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

## Statement

Let $l=d$ in the real case and $l=d+1$ in the CR case. For every finite-entropy probability density $f$ put $D(f)=H(f)-\mathcal K(f)$, where $H$ denotes entropy relative to $\sigma$. Then

$$
 \begin{aligned}
 D(f)&\ge\tfrac12\min_z H(f\mid J_z),\qquad
 D(f)\ge\min_z\mathcal K(f-J_z),\\
 D(f)&\ge c_l\inf_z\|f-J_z\|_1^2 .
 \end{aligned}
$$

The first two constants are sharp. For arbitrary CR densities the kernel energy is only semidefinite, since it annihilates the mixed modes. Both estimates are equalities at Jacobians, and equality in either forces a Jacobian by the centered rigidity argument below. For the last one we prove the following lower bounds, using the column with largest index at most $l$.

$$
 \begin{array}{c|rrrrr}
 l&3&4&5&6&8\\
 1000 c_l&273&283&289&293&298\\ \hline
 l&10&15&20&30&80\\
 1000 c_l&301&305&308&310&313
 \end{array}
$$

Here the distance is the integral of the absolute difference, twice total variation. [Carlen, Theorem 5.1](https://arxiv.org/pdf/2312.00614#page=16) gives $1/8$ on $S^2$ with the perturbation variable $f-1$. The kernel there differs by a constant immaterial to the perturbation. See also [the journal article](https://www.sciencedirect.com/science/article/abs/pii/S0022123624005068). We make no optimality claim for the numerical table. The real centered argument is shared with [companion note PC-ESP-01-A279](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A279/paper.md) and is included in the joint proof.

## Exponential input

The sharp centered exponential input in dimension two is due to [Gui and Moradifam, Theorem 1.2](https://arxiv.org/pdf/1605.06481#page=5), in the normalization of [Carlen, equation (52)](https://arxiv.org/pdf/2312.00614#page=14). In higher real dimensions use [Gui, Li, Wei and Ye, Theorem 1.2](https://arxiv.org/pdf/2608.13497#page=4). For the CR case use [Chen and Lu, Theorems C and 1.1](https://arxiv.org/pdf/2610.29877#page=4) and [their automorphism formulas](https://arxiv.org/pdf/2610.29877#page=8), with their $n=d-1$. For the CR inequality see also [Li and Sun, Corollary 1.2](https://arxiv.org/pdf/2610.31092#page=4), which permits omission of degree one from the energy. These results give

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

Their difference is the fixed deficit for every parameter. The centered estimate gives both sharp distance inequalities. To verify sharpness take the already centered mixture $(J_{re}+J_{-re})/2$ for a unit vector $e$, $r\uparrow1$. Its entropy equals $H(J_{re})+O(1)$ by the mixing bound $\log 2$. The two self-energies each equal $H(J_{re})\to\infty$ by invariance and concentration. Cross energy stays bounded by separation, since outside a fixed cap at its own center each density tends uniformly to zero and $\sup_x\int |K(x,y)|\,d\sigma(y)<\infty$. Thus the mixture energy equals $H(J_{re})/2+O(1)$, giving both limiting ratios.

Since joint pushforward preserves $L^1$ distances, it suffices to bound the deficit of a centered density below by $c_l\|f-1\|_1^2$.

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

## A uniform row bound

Let $K_+$ denote $K$ after deleting degree one. Then

$$
 0\le K_+\le\lambda I,\qquad \lambda=1/(2l),\qquad
 \sup_x\|K_+(x,\cdot)\|_2<0.54.
$$

The spectral bound follows from degree two. By transitivity the squared row norm is the sum of squared eigenvalues times their multiplicities. In the real case the summand is

$$
 T_{n,k}=\frac{n(2k+n-1)}{4k(k+n-1)\binom{n+k-1}{k-1}}.
$$

At $k=2$ it is $n(n+3)/(8(n+1)^2)\le9/64$ for $n\ge2$. For $k\ge3$ its ratio under $n\mapsto n+1$ is at most $(n+1)^2/[n(k+n)]\le1$, since $(2k+n)(k+n-1)\le(2k+n-1)(k+n)$. At $n=2$ the summand equals $1/k^2-1/(k+1)^2$. Hence the sum is at most $9/64+1/9<0.54^2$.

In the CR case the term is $d^2/(2k^2\binom{k+d-1}{k})$. At $k=2$ this equals $d/[4(d+1)]$. For $k\ge3$ the ratio under $d\mapsto d+1$ is $(d+1)^2/[d(k+d)]\le1$. Sum degrees three through 32 for $d=2,\ldots,8$, using the $d=8$ row with degree-two allowance $1/4$ for all $d\ge8$. The omitted tail is at most $\sum_{k>32}2/k^3\le1/1024$ using $d=2$. The rational checks below verify all seven bounds.

## Residual and cross terms

Put $M=1+t/p$. The density $1+g/M$ is nonnegative with mass one. By the unrestricted logarithmic HLS bound,

$$
 \langle g,K_+g\rangle\le M^2 H(1+g/M)\le M R.
$$

For the second inequality use $M\psi(g/M)\le b\psi(g/b)$ pointwise by convexity of $\psi(y)=(1+y)\log(1+y)-y$ and $\psi(0)=0$. Define

$$
 \begin{aligned}
 V&=\lambda\|b-1\|_2^2-\langle b,K_+ b\rangle,\quad
 Z=K_+ b-\lambda(b-1),\\
 B&=0.54t/\sqrt{p q}+\lambda t/q.
 \end{aligned}
$$

Then $V\ge0$, $\|Z\|_2^2\le\lambda V$ by the spectral theorem and $Z\le B$ by the row estimate and $\|b-1\|_2=t/\sqrt{pq}$. Since $g$ integrates to zero on both blocks, $\int g Z=\langle g,K_+ b\rangle$.

For $0<\alpha B<3$, Jensen under $f$ gives the entropy inequality

$$
 \begin{aligned}
 \int g Z&\le R/\alpha+\alpha^{-1}\log\int b e^{\alpha Z}-\int bZ\\
 &\le R/\alpha+\frac{\alpha M\lambda V}{2(1-\alpha B/3)}.
 \end{aligned}
$$

Use $\log x\le x-1$ and bound the exponential remainder using $j!\ge2\cdot3^{j-2}$ for $j\ge2$ on the positive axis and the quadratic remainder on the negative axis. Taking $\alpha=1/(M\lambda+B/3)$ gives $2\int g Z\le(2M\lambda+2B/3)R+V$. Since $f$ is centered, its kernel energy equals its $K_+$ energy. Expanding with $f=b+g$ cancels $V$ and yields

$$
 \mathcal K(f)\le\frac{\lambda t^2}{pq}+C R,\qquad C=M(1+2\lambda)+2B/3.
$$

## Certificate for all parameters

To show $D(f)\ge c t^2$ take $c=4c_l$. If $H(f)\ge2ct^2$ this follows from the centered estimate. Otherwise $h\le2c$ and $R/t^2\le2c-h$, so it suffices that

$$
 h-\lambda/(pq)-(C-1)(2c-h)>c
 \quad(0<p<1,\quad0<t\le1-p,\quad h\le2c).
$$

Use the largest $\lambda$ in each range. Run **node binary-check.cjs** in the code directory. After checking the row sums the program subdivides the unit square for $(p,t)$ into dyadic rectangles. For $[a,b]\times[u,v]$ it discards $a+u>1$. Take $r$ equal to the distance from zero to $[6a-3+2u,6b-3+2v]$. A lower bound for $h$ is $18/(9-r^2-2u^2)$ when the denominator is positive. If nonpositive there is no feasible point since the exact denominator is positive by the binary integral. Discard rectangles with this lower bound above $2c$. Bound $pq$ below by the smaller endpoint product, using a downward integer square root for $\sqrt{pq}$. Round $h$ down and all costs, $c,\lambda$ up to multiples of $2^{-30}$. Unresolved rectangles, including those with a zero denominator in a cost bound, are subdivided until the strict comparison closes, with a failure at depth 30. The actual leaf counts and maximum depths are

$$
 \begin{array}{c|rrrrr}
 \text{lower endpoint of }l&3&4&5&6&8\\
 \text{leaves}&1606&1768&1654&1252&955\\
 \text{depth}&10&10&10&9&9\\ \hline
 \text{lower endpoint of }l&10&15&20&30&80\\
 \text{leaves}&700&592&2392&1294&2098\\
 \text{depth}&8&8&10&9&10
 \end{array}
$$

The independent re-evaluation of the weaker numerical targets in **node 155G-verify.cjs** uses the polynomial bound on $h$, row allowance $0.82$ and denominator $2^{24}$. These checks certify the respective finite comparisons. The analytic hypotheses and inequalities above are required in addition.

## A polynomial certificate for sharper coefficients

The next table improves each coefficient. Use the greatest listed index not exceeding $l$ as before.

$$
\begin{array}{c|rrrrr}l&3&4&5&6&8\\10^6c_l&273180&283210&289250&293340&298540\\\hline l&10&15&20&30&80\\10^6c_l&301720&306040&308240&310470&313300\end{array}
$$

It suffices to prove $Ch-(2C-1)c-\lambda/(pq)\ge0$ when $h\le2c$, since a non-strict comparison gives the asserted lower bound. Here $c=4c_l$. The left side decreases with $\lambda$ on that region because $C$ increases and $h-2c\le0$. Thus it suffices to use $\lambda$ at the lower index of each range.

Put $u=x^2$, $v=(1-x)^2$, $p=u/(u+v)$, $q=v/(u+v)$ and $t=sq$ for $0<x<1$, $0<s\le1$. This covers the entire required parameter domain by setting $x=\sqrt p/(\sqrt p+\sqrt q)$. Define

$$
\begin{aligned} D_0&=(6-2s)u+(2s-s^2)v,\\ A_0&=(1+2\lambda)(u+sv)+\tfrac{2s}3\left(\tfrac{27}{50}x(1-x)+\lambda u\right).\end{aligned}
$$

Then $h=3(u+v)^2/(vD_0)$ and $C=A_0/u$. Multiplying the desired comparison by the positive $uvD_0$ gives the polynomial

$$
3A_0(u+v)^2-D_0\left((2A_0-u)c\,v+\lambda(u+v)^2\right).
$$

It has degree at most six in $x$ and three in $s$. We prove nonnegativity on the entire closed square, including the additional boundary points of the polynomial problem. Run **python -B local-tests.py** from the article directory with assertions enabled. The script reconstructs the polynomial in the product Bernstein basis by forward differences at integer arguments. For one variable of degree at most $m$, the monomial of degree $k$ has Bernstein coefficient $\binom{j}{k}/\binom{m}{k}$ at index $j\ge k$ and zero otherwise, by the binomial theorem. This verifies the change of basis used in the calculation.

The basis functions are nonnegative and sum to one. A rectangle is accepted when every coefficient is nonnegative. Otherwise split both coordinates at the midpoint by successive pairwise averaging of adjacent coefficients, the de Casteljau subdivision rule. Each child is the exact restriction in rescaled coordinates, so acceptance of every leaf proves the comparison. All calculations use rational numbers. The resulting counts and maximal depths are

$$
\begin{array}{c|rrrrrrrrrr}l&3&4&5&6&8&10&15&20&30&80\\\hline\text{leaves}&70&58&49&58&46&46&46&37&40&43\\\text{depth}&8&8&7&8&7&7&7&6&7&7\end{array}
$$
