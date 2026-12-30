# Exact moment checks on eight spherical designs and Sobolev applications

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A274

We verify the moment and polynomial conditions for eight classical tight spherical designs. These give sharp leading coefficients, a classification of admissible powers and a comparison of best Sobolev remainders. The configurations are known. The finite certificates and the analytic argument are presented separately so both parts can be checked within this article.

## The eight inputs

Let $d=n+1$ be the linear ambient dimension. For each row define the polynomial

$$
 Q(t)=\frac{P(t)^2}{P(1)^2}
 \begin{cases}1,&\ell\text{ even},\\(1+t)/2,&\ell\text{ odd}.\end{cases}
$$

We verify an equal-weight cubature formula of strength $\ell$ on $S^n$ with $N$ nodes, and $\int Q(x\cdot y)d\sigma(x)=1/N$ for uniform probability $\sigma$ and any unit $y$. The table records the **sphere** dimension. See [Bilyk, Glazyrin, Matzke, Park and Vlasiuk, Table 1](https://ems.press/content/serial-article-files/39046#page=12) for known configurations and [Putterman](https://arxiv.org/pdf/2012.08109#page=7) for the cubature setting.

$$
 \begin{array}{r|r|r|l|l}
 n&\ell&N&P(t)&\text{construction}\\\hline
 5&4&27&8t^2+2t-1&\text{section of the 56 points}\\
 21&4&275&24t^2+2t-1&\text{section of the 552 points}\\
 2&5&12&5t^2-1&\text{icosahedron}\\
 6&5&56&9t^2-1&E_8\text{ section}\\
 22&5&552&25t^2-1&\text{Leech section}\\
 7&7&240&t(4t^2-1)&E_8\text{ roots}\\
 22&7&4600&t(9t^2-1)&\text{Leech section}\\
 23&11&196560&t(4t^2-1)(16t^2-1)&\text{Leech minimal vectors}
 \end{array}
$$

For each row and $1<p<n$ the infimum of the leading coefficient at power $\theta$ is $(N^{-1/n}K)^\theta$ with $K$ the Euclidean Sobolev constant. The power and remainder statements below apply with these same values. A formula of higher strength does not automatically give a sharp coefficient at a lower order, since the degree of $Q$ must meet the actual constraint. No tightness assertion for the 600-cell is used.

## Inner products certify all mixed moments

For unit points $x_i$ the uniform coordinate moment $\mu_j$ vanishes for odd $j$, and $\mu_{2k}=\prod_{i=0}^{k-1}(1+2i)/(d+2i)$ by beta integration. The tensor inner product gives

$$
 \left\|\frac1N\sum_i x_i^{\otimes j}-\int x^{\otimes j}d\sigma\right\|^2
 =\frac1{N^2}\sum_{i,h}(x_i\cdot x_h)^j-\mu_j .
$$

Indeed the mixed and continuous squared terms each integrate to $\mu_j$ by invariance. Thus one scalar equality for every $1\le j\le\ell$ suffices. For the icosahedron take cyclic shifts of $(0,\pm1,\pm\tau)$ with $\tau=(1+\sqrt5)/2$ and normalize. Arithmetic in $1,\tau$ with $\tau^2=\tau+1$ checks row multiplicities one each at $1,-1$ and five each at $\pm1/\sqrt5$. In the other direct pair checks use integer coordinates of common length before division. At size 4600 the program visits $10577700$ unordered distinct pairs.

The $E_8$ coordinates are two entries $\pm2$ and zeros elsewhere, together with all sign vectors of length eight having an even number of negative signs. The squared length is eight. For a section choose normal $v$ and integer $h$ and retain $x$ with $x\cdot v=|v|^2/h$. Replace $x$ by $hx-v$ in $v^\perp$. The squared length becomes $h^2|x|^2-|v|^2$. Using the first generated point at each step and $h=2,3$ gives lengths squared $24,192$ for 56 and 27 points. The Leech sections use $v=(4,4,0,\ldots,0)$ for 4600 and $v=(5,1,\ldots,1)$ for 552 with $h=2$. The 275 points use the first vector of the latter section and $h=5$. The three squared lengths are $96,80,1920$. Each step reduces the ambient dimension by one.

## The 196560-point calculation

Use the integer model of [the Leech lattice minimal vectors](https://mathworld.wolfram.com/LeechLattice.html), of squared length 32. Type A has two nonzero coordinates $\pm4$, giving 1104 points. Type B has entries $\pm2$ on an octad with an even number of negative signs, giving $759\cdot128=97152$ points. Type C starts with one entry $-3$ and the remaining entries one, then flips signs according to a binary codeword, giving $24\cdot4096=98304$ points. Positions of the special entry and the sign mask are recoverable, so the count has no repetitions.

Generate the extended binary Golay code by multiplying $1+X+X^5+X^6+X^7+X^9+X^{11}$ by each binary polynomial of degree below twelve and adding a parity bit. The program checks 4096 distinct words and pairwise orthogonality of the twelve generators including self-products. Dimension twelve in length 24 gives self-duality. The nonzero weights are confined to $8,12,16,24$ and the 759 weight-eight supports are octads. Each of the 42504 five-subsets occurs in exactly one octad by a direct count. These properties ensure invariance under codeword sign flips, including preservation of octad parity by orthogonality.

For a monomial of degree at most eleven let $J$ be its odd support. If the characteristic vector of $J$ is outside the code, self-duality gives a sign flip negating the monomial, so its sum vanishes. A nonempty odd support inside the code must be an octad. Only its coordinate product and that product times one squared coordinate inside or outside the octad can occur. Type A contributes zero. Type B contributes $128\cdot256$ times $1,4,0$. Type C contributes $4096$ times $-8,-32,0$ in the respective cases, by summing over the special position. These sums cancel.

For the remaining even monomials write the nonzero exponents as $2a_j$ for $1\le j\le l$ with $\sum a_j=k\le5$. The sums before normalization for the three types are

$$
 4\binom{24-l}{2-l}4^{2k},\qquad
 128\cdot2^{2k}\frac{\binom{24-l}{5-l}}{\binom{8-l}{5-l}},\qquad
 4096\left(24-l+\sum_j9^{a_j}\right).
$$

A negative lower binomial index gives zero. The middle ratio counts octads through the given positions by counting five-subsets containing them. For the 19 partitions over $k=0,\ldots,5$ including the empty partition, the sum equals

$$
 196560\cdot32^k\frac{\prod_j(2a_j-1)!!}{\prod_{i=0}^{k-1}(24+2i)}.
$$

The uniform mixed moment on the right follows by dividing the independent Gaussian even moments by the radial moment, using independence of radius and direction. This verifies the full strength without enumerating pairs of Leech minimal vectors.

## Reproduction and analytic application

In the code directory run **node 154D-verify.cjs**. A second implementation can be run here with **python -B independent-274.py** and NumPy, with assertions enabled. The Node program generates the coordinates and sections, checks the tensor identities or monomial sums and evaluates the eight polynomial means using rational arithmetic. Small vector coordinates, dot products and multiplicities stay within exact integer range. Powers and rational comparisons use arbitrary precision integers. The output ends with eight designs and eight kernels passing. From the article directory, run **python -B local-tests.py** to verify positivity of the zonal coefficients of the eight normalized mass tests. These programs verify finite identities only.

For completeness the analytic transfer from [companion note PC-ESP-01-A270](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A270/paper.md) follows with full hypotheses and proof. It is shared material, included here for independent use.

## Sobolev parameters

Use the ordinary volume $dV$ on the unit sphere $S^n$, $n\ge2$. Set

$$
 1<p<n,\qquad s=\frac{np}{n-p},\quad\alpha=\frac ps,\quad
 a=\frac{n-p}{p-1},\quad \kappa=K^p ,
$$

where $K$ is the sharp Euclidean constant in $\|f\|_s\le K\|\nabla f\|_p$. Write $E(v)=\int|\nabla v|^p\,dV$.

For a positive integer $\ell$ impose on $u\in W^{1,p}(S^n)$ the moment equations

$$
 \int_{S^n} H(x)|u(x)|^s dV=0
$$

for every polynomial of degree at most $\ell$ and spherical mean zero. Assume the following two design conditions.

**Exact formula.** There are $N$ unit vectors $\xi_i$ whose uniform probability integrates every such polynomial, including the constants after adding back the mean, as uniform spherical probability does.

**Mass test.** There is a polynomial $Q$ of degree at most $\ell$, nonnegative on $[-1,1]$, with $Q(1)=1$ and spherical mean of $Q(x\cdot y)$ equal to $1/N$ for each unit $y$.

For $\ell=1,2,3$ take respectively the antipodal pair, the regular simplex and the cross-polytope, with $N=2,n+2,2(n+1)$. The respective tests are

$$
 \frac{1+t}2,\qquad \frac{(1+(n+1)t)^2}{(n+2)^2},
 \qquad \frac{t^2(1+t)}2 .
$$

These follow from the coordinate second moment $1/(n+1)$, simplex isotropy and the vanishing of odd moments for antipodal sets.

## Main results

For a fixed $\theta>0$ consider the inequality with finite $B_0$,

$$
 \|u\|_s^\theta\le A\|\nabla u\|_p^\theta+B_0\|u\|_p^\theta .
$$

**Power classification.** The infimum of $A$ under the moment equations is $(N^{-1/n}K)^\theta$. This infimum is attained exactly for

$$
 \theta\in\begin{cases}
 (0,p],&1<p\le2,\ n\le p^2,\\
 (0,\min\{2,s,n/p\}],&1<p\le2,\ n>p^2,\\
 (0,2],&p>2,\ n\ge p^2,\\
 (0,2p/(p+2-2p/a)],&p>2,\ 3p-2<n<p^2,\\
 (0,p),&p>2,\ n=3p-2,\\
 (0,p],&p>2,\ n<3p-2 .
 \end{cases}
$$

**Remainder comparison.** Put $T=N^{p/n}$. Let $B_\varepsilon^{(N)}$ be the least coefficient of $\|u\|_p^p$ with leading term $(\kappa+\varepsilon)E(u)/T$ and left side $\|u\|_s^p$. Let $b_\varepsilon=B_\varepsilon^{(1)}$ refer to the unconstrained problem. For $p>2$, $n\ge3p-2$ and sufficiently small $\varepsilon>0$,

$$
 0\le T B_\varepsilon^{(N)}-b_\varepsilon
 \le C(1+\varepsilon b_\varepsilon),\qquad
 \lim_{\varepsilon\downarrow0}\frac{T B_\varepsilon^{(N)}}{b_\varepsilon}=1 .
$$

In fact the upper difference is bounded by a constant when $2<p\le4$. The same bounded difference holds at $n=3p-2$ or when $2<a<p$ and $4p/(p+2-2p/a)\ge p$. In particular $B_\varepsilon^{(N)}\asymp b_\varepsilon\asymp F(\varepsilon)$, where

$$
 F(\varepsilon)=
 \begin{cases}
 \varepsilon^{-(p-2)/2},&n>p^2,\\
 \varepsilon^{-p(n-3p+2)/(2(n-p))},&3p-2<n<p^2,\\
 \varepsilon^{-(p-2)/2}/\log(1/\varepsilon),&n=p^2,\\
 (\log(1/\varepsilon))^{p/2},&n=3p-2 .
 \end{cases}
$$

The ratio compares two best coefficients. It does not identify a leading constant for $b_\varepsilon$ relative to $F$.

## Earlier results and dependencies

[Hang and Wang, Theorem 1.1](https://arxiv.org/pdf/2010.10654#page=2) give the almost sharp inequality at power $p$ under polynomial moment constraints. The improvement factor in the denominator is the infimum of $\sum_i b_i^\alpha$ over positive atomic cubature probabilities of the required strength. [Putterman, pp. 3-4](https://arxiv.org/pdf/2012.08109#page=3) explains sharpness of that factor. Here the mass test gives $b_i\le 1/N$, so $b_i^\alpha\ge N^{1-\alpha}b_i$ and the design attains the lower bound $T$. For tight formulas see also the weight bound of [Putterman, Theorem 4.1](https://arxiv.org/pdf/2012.08109#page=10). Thus the infimum of the leading coefficient at power $p$ follows from earlier work. We address attainment at general powers and a quantitative comparison of the best remainders.

The **unconstrained** power table and the growth $b_\varepsilon\asymp F(\varepsilon)$ are inputs from [Zhou and Zou, Theorem 1.1](https://arxiv.org/pdf/2611.41329#page=5) and [Theorem 1.2](https://arxiv.org/pdf/2611.41329#page=6). [Frank, Jin, Wang and Xiong, Theorem 1.1](https://arxiv.org/pdf/2610.20001#page=2) already characterize power $p$ under first moments and give power two for $p\ge2$. [Wei, Yan and Ye](https://arxiv.org/abs/2610.23069v2) obtain both sharp coefficients and equality for first moments with $p=2$.

[Zhou and Zou, Theorem 1.1](https://arxiv.org/pdf/2610.26691#page=6), [Theorem 1.2](https://arxiv.org/pdf/2610.26691#page=7) and [Theorem 1.6](https://arxiv.org/pdf/2610.26691#page=8) treat the sharp leading coefficient for $p=2$ and the first three moment orders, the transfer of failure at power $p$ and quantitative remainder estimates. [Yimei Li's trace theorem](https://arxiv.org/pdf/2612.16167#page=3) concerns the gradient inside the ball and a boundary norm with a different critical exponent. Here both norms and the gradient are on the sphere. We use the above unconstrained results, local Euclidean stability and the two design inputs to transfer the whole power range and compare the two best remainders.

## Transferring lower bounds

For any nonnegative radial spherical function $w$, center copies $w_i$ at $\xi_i$ and set $U=(\sum_i w_i^s)^{1/s}$. The moment equations hold for $U$. Indeed $\int H(x)w_i^s\,dV$ is the restriction of a polynomial in $\xi_i$ of degree at most $\ell$, with zero mean. To see the degree bound, condition on $x\cdot\xi_i=t$ and integrate first over $x=t\xi_i+\sqrt{1-t^2}\omega$ with $\omega$ uniform in the perpendicular unit sphere. Odd transverse moments vanish and even ones are linear combinations of products of the projection matrix $I-\xi_i\xi_i^\top$ by rotational invariance or polarization. Each pair contributes degree at most two. Averaging over the center gives zero by rotation and the assumption on $H$. The exact formula finishes the argument.

The Sobolev chain rule for the finite $\ell^s$ norm and $s>p$ give

$$
 \|U\|_s=N^{1/s}\|w\|_s,\quad
 |\nabla U|\le\left(\sum_i|\nabla w_i|^s\right)^{1/s},
 \qquad E(U)\le NE(w),\quad\|U\|_p^p\le N\|w\|_p^p.
$$

Thus a constrained inequality implies the radial unconstrained one with both coefficients multiplied by $N^{\theta/n}$. Any valid lower-order coefficient is nonnegative by testing constants. Spherical decreasing rearrangement preserves the norms and decreases energy, as used in [Zhou and Zou, Section 2.1](https://arxiv.org/pdf/2611.41329#page=9). Hence the unconstrained inequality holds for all functions. This gives the lower bound on $A$, all necessary power restrictions and $TB_\varepsilon^{(N)}\ge b_\varepsilon$.

## Concentration at the leading coefficient

Suppose $u\ge0$, $\|u\|_s=1$, $z=\|u\|_p\to0$ and $E(u)$ stays bounded. Pass to weak measure limits $u^s dV\rightharpoonup\mu$ and $|\nabla u|^p dV\rightharpoonup\nu$. Applying the sharp unconstrained inequality at power $\min(p,2)$ to $\chi u$ and taking limits for each smooth multiplier $\chi$ gives

$$
 \left(\int|\chi|^s d\mu\right)^\alpha\le\kappa\int|\chi|^p d\nu .
$$

The gradient error is bounded in $L^p$ by $z\|\nabla\chi\|_\infty$. By approximation for the joint finite measure $\mu+\nu$ the same holds for indicator functions. Thus $\mu$ is purely atomic. A nonatomic part of fixed positive mass could be divided into arbitrarily many sets of equal mass, forcing $\nu(S^n)$ to be infinite. For $\mu=\sum b_i\delta_{\xi_i}$ on distinct points we have $\nu(\{\xi_i\})\ge b_i^\alpha/\kappa$ and $\sum b_i^\alpha<\infty$.

For constrained functions the mass test at $\xi_i$ gives $b_i\le1/N$. Thus if $\limsup\kappa E(u)\le T$ we must have

$$
 T=N^{1-\alpha}\le\sum b_i^\alpha\le\kappa\nu(S^n)\le T.
$$

Indeed each $b_i^\alpha\ge N^{1-\alpha}b_i$ and equality requires all positive masses to equal $1/N$. There are exactly $N$ limiting points, each with gradient mass $N^{-\alpha}/\kappa$ and none elsewhere. They may differ from the initially chosen design. This already proves sufficiency for any $A>(N^{-1/n}K)^\theta$, since a normalized counterexample sequence with unbounded required lower coefficient would have $z\to0$ and $\limsup\kappa E(u)<T$.

For the endpoint proof and the comparison of remainders we need a squared moment estimate. We give the local proof here so the global argument can be read independently.

## Local quantities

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

## Localization at equal masses

Return to normalized constrained sequences with $z=\|u\|_p\to0$, $\limsup\kappa E(u)\le T$, taking absolute values throughout. Use the limiting points above. Choose fixed $R$ so small that their $3R$ caps are disjoint and the local estimates apply on $2R$ caps. Let $0\le\psi\le1$ be Lipschitz, zero on the $R$ caps and one outside the $2R$ caps. It may vary with the sequence. In each $2R$ cap set $\eta_i=1-\psi^p$ and extend by zero. Let

$$
 \begin{aligned}
 v&=(u-k)_+,\qquad w_i=\eta_i v,\quad m_i=\int w_i^s\,dV,\qquad
 h=\int(u^s-v^s)\,dV,\\
 H&=\int\psi^p|\nabla v|^p\,dV,\qquad J=\int v^p|\nabla\psi|^p\,dV.
 \end{aligned}
$$

Usually $k=0$. For $\theta>p$ in the power table allow $0\le k\le A_0 z$ for fixed $A_0$. Then $h\le C_{A_0}z^{\min(s,n/p)}$. Indeed $h\le sk\int u^{s-1}dV$. If $s-1\le p$ bound the integral by $Cz^{s-1}$. Otherwise interpolate between $p$ and $s$ to obtain $z^{p/(s-p)}$, and $1+p/(s-p)=n/p$.

Convexity with weights $1-\psi^p,\psi^p$ gives

$$
 |\nabla((1-\psi^p)v)|^p\le(1-\psi^p)|\nabla v|^p+p^p v^p|\nabla\psi|^p .
$$

Indeed use vectors $\nabla v$ and $-p v\nabla\psi/\psi$ where $\psi>0$. Therefore

$$
 \sum_i E(w_i)+H\le E(u)+p^pJ,\qquad
 \|\psi v\|_s^p\le C(H+J)
$$

by Poincaré and Sobolev since $\psi v$ vanishes on fixed open caps. Put $b=1-\sum m_i$. The inequality $1-(1-\psi^p)^s\le s\psi^p$ gives

$$
 0\le b\le h+s\|\psi v\|_s^p
 \left(\int_{\operatorname{supp}\psi}u^s\,dV\right)^{1-\alpha}
 \le h+o(1)(H+J).
$$

The error is uniform since the support stays away from all atoms. Consider any such family with $J=o(1)$ uniformly. Then $m_i\to1/N$ by concentration in the inner caps and the height loss estimate. Each $D_i=\kappa E(w_i)-m_i^\alpha\to0$ by the individual lower bounds from unconstrained Sobolev and the summed energy estimate. Also $w_i^s dV$ concentrates at the indicated point. Thus the squared moment bound applies with $z$ in place of $\|w_i\|_p$ by eventual monotonicity. Constants in the bound are uniform in the fixed mass limit and cap. Eventual validity over the family follows by selecting a violating subsequence if necessary.

Choose $y_i$ minimizing the local moment $V_i$. The mass test, $0\le w_i\le u$ and $|1-Q(t)|\le C(1-t)$ give

$$
 m_i-CV_i\le\int Q(x\cdot y_i)w_i^s dV\le\int Q(x\cdot y_i)u^s dV=1/N.
$$

Since $\sum(m_i-1/N)=-b$, all absolute deviations are at most $b+C\sum V_i$. The linear terms in Taylor expansion of $m_i^\alpha$ about $1/N$ depend only on $b$. Thus

$$
 \sum_i m_i^\alpha\ge T-C b-C\sum_i V_i^2.
$$

This cancellation is the reason to estimate the square of the moment.

## The sharp coefficient for all listed powers

Suppose a listed power fails at the stated leading coefficient. After normalization we get $z\to0$ and

$$
 T-\kappa E(u)\ge L_j z^\theta,\qquad L_j\to\infty.
$$

This uses comparability of $1-t^{\theta/p}$ with $1-t$ on $0\le t\le1$. All the concentration and localization conclusions apply. By the unconstrained inequality at this same power, $D_i\ge-C z^\theta$. Indeed the masses and energies converge to positive values, so changing between power $\theta$ and power $p$ has bounded derivative there. The local estimate gives

$$
 \sum V_i^2\le o(1)\sum (D_i)_++C_R z^\theta .
$$

Here the exponent $\rho$ in the weaker squared estimate is at least every listed $\theta$ in its case. Substituting $m_i^\alpha+D_i=\kappa E(w_i)$ and absorbing the small multiples of $\sum(D_i)_+$ and $H$ gives

$$
 \kappa E(u)\ge T+\tfrac12\sum (D_i)_++cH-CJ-C_R z^\theta-C h .
$$

Since $h=0$ for $k=0$ and $h\le C_{A_0} z^\theta$ otherwise, the counterexample inequality implies eventually

$$
 H+\|\psi v\|_s^p+L_j z^\theta\le C J .
$$

The coefficient $C$ is independent of the fixed height parameter $A_0$ since only the starting index must absorb $C_{A_0}z^\theta$ into $L_j z^\theta$. If $\theta\le p$ use $k=0$ and any fixed cutoff, giving $J=O_R(z^p)=O_R(z^\theta)$, a contradiction.

## Powers above the gradient exponent

Now $p<2$ and $\theta>p$. Put $R_q=R(2-2^{-q})$, let $\Omega_q$ be the complement of the union of radius $R_q$ caps, set $k_q=A_0 z(1-2^{-q})$, $v_q=(u-k_q)_+$. Take $\psi_q$ vanishing inside the $R_q$ caps and equal to one on $\Omega_{q+1}$ with $|\nabla\psi_q|\le C_R2^q$. Stop at $q_*=\lfloor\tfrac12\log_2(1/z)\rfloor$, so $J_q\le C_R 2^{pq} z^p\le C_R z^{p/2}$ uniformly.

For $Y_q=\|v_q\|_{L^s(\Omega_{q+1})}^p$ the preceding estimate gives $Y_0\le C_0z^p$. Since $\nabla\psi_q$ is supported in $\Omega_q$ and $v_q>0$ requires $v_{q-1}>A_0 z 2^{-q}$, for $q\ge1$ we have

$$
 Y_q+L_j z^\theta\le C2^{pq}\int_{\Omega_q}v_q^p\,dV
 \le C2^{sq}(A_0 z)^{p-s} Y_{q-1}^{s/p}.
$$

Divide by $z^p$ and put $W_q=Y_q/z^p$, $\beta=s/p>1$, $D_0=C A_0^{p-s}$ and $b_0=2^s$. Then $W_q+L_j z^{\theta-p}\le D_0 b_0^q W_{q-1}^\beta$. Enlarge $C_0$ to at least one. Choose $A_0$ large, independently of $j$, so that

$$
 \log C_0+\sum_{i=1}^\infty\beta^{-i}(\log D_0+i\log b_0)<-2 .
$$

Iteration, retaining the positive term at the last step, now gives

$$
 L_j z^{\theta-p}\le
 \exp\left(\beta^{q_*}\left[\log C_0+
 \sum_{i=1}^{q_*}\beta^{-i}(\log D_0+i\log b_0)\right]\right)
 \le\exp(-\beta^{q_*}).
$$

If any earlier $W_q=0$ the next step already contradicts positivity. The last display is impossible since $\beta^{q_*}$ grows at least as a positive power of $1/z$. This proves sufficiency.

## Comparing the best remainders

Take $p>2$, $n\ge3p-2$ and denote $b=b_\varepsilon$ in this section only. Recall $b\asymp F(\varepsilon)$ from the unconstrained theorem. The key quantitative consequence of the squared moment estimate is

$$
 B(z)^2\le C\big(\varepsilon^2+(1+\varepsilon b)z^p\big)
$$

for small $z,\varepsilon$, where $B(z)$ is the local scale above. Whenever $B(z)^2=O(z^p)$ the term $\varepsilon^2$ can be removed and $1+\varepsilon b$ replaced by one. This includes $a=2$, $2<p\le4$, and the indicated part of $2<a<p$.

To check the other cases put $z_*=(\varepsilon/b)^{1/p}$. Then $B(z_*)=O(\varepsilon)$. For $n>p^2$ this uses $z_*\asymp\sqrt{\varepsilon}$. At $n=p^2$, $z_*\asymp\sqrt\varepsilon(\log(1/\varepsilon))^{1/p}$ and the inverse logarithm in $B$ cancels the extra factor. For $2<a<p$, writing $\rho=2p/(p+2-2p/a)$ gives $F=\varepsilon^{-(p-\rho)/\rho}$, so $z_*\asymp\varepsilon^{1/\rho}$. Below $z_*$ use monotonicity. Above it $B(z)^2/z^p$ is decreasing near zero in the remaining cases because its power of $z$ is strictly negative. Its value at $z_*$ is at most $C\varepsilon b$, proving the claim.

Suppose the asserted difference bound fails along $\varepsilon\downarrow0$. Then normalized examples with $z=\|u\|_p$ satisfy

$$
 T-(\kappa+\varepsilon)E(u)>
 \big[b_\varepsilon+L_j(1+\varepsilon b_\varepsilon)\big]z^p,\qquad L_j\to\infty.
$$

We have $z\to0$, and the localization argument applies with $k=0$ and a fixed cutoff. Here $J=O_R(z^p)$ and the total lost mass is $o(1)(H+J)$. For any $\varepsilon'\in[\varepsilon/2,\varepsilon]$ put

$$
 G_i=(\kappa+\varepsilon')E(w_i)+b_{\varepsilon'}\|w_i\|_p^p-m_i^\alpha .
$$

By definition $G_i\ge0$ and $G_i\ge(D_i)_+$. The sum of the local lower norm powers is at most $z^p$. Since $D_i\to0$, $\sum(D_i)_+^2\le o(1)\sum G_i$ uniformly in $\varepsilon'$. Using the mass estimate, the energy splitting and the squared moment bound gives

$$
 \begin{aligned}
 (\kappa+\varepsilon') E(u)
 &\ge T+\tfrac12\sum_i G_i+c H-b_{\varepsilon'}z^p\\
 &\quad-C_R\big(\varepsilon^2+(1+\varepsilon b_\varepsilon)z^p\big).
 \end{aligned}
$$

Choose $\varepsilon'=\varepsilon-M\varepsilon^2$ with $M$ fixed sufficiently large to absorb $C_R\varepsilon^2$ upon increasing the coefficient back to $\kappa+\varepsilon$. This is possible since $E(u)\to T/\kappa>0$. The function $\varepsilon\mapsto b_\varepsilon$ is convex and nonincreasing, being a supremum of affine functions of nonpositive slope, obtained by solving the inequality for the lower coefficient. Interpolating at $\varepsilon/2,\varepsilon$ therefore gives

$$
 0\le b_{\varepsilon'}-b_\varepsilon
 \le2M\varepsilon(b_{\varepsilon/2}-b_\varepsilon)
 \le C_M\varepsilon b_\varepsilon,
$$

using $F(\varepsilon/2)\asymp F(\varepsilon)$. The resulting estimate contradicts $L_j\to\infty$. In the bounded-difference cases start instead with $b_\varepsilon+L_j$ on the right, omit the $\varepsilon^2$ term and use $\varepsilon'=\varepsilon$ throughout. This proves both comparison statements. Finally $b_\varepsilon\to\infty$, so division gives the ratio limit.
