# Second variation of imaginary-axis point evaluation and motion of the extremizers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A015

**Abstract.** For $0<p<2$ we calculate the second-order change in the normalized imaginary-axis evaluation constant and prove strict decrease on an interval starting at zero. We determine the first variation of the imaginary part of the maximizing functions for every such $p$ and the full $L^p$ variation for $1<p<2$. A Schwarz–Pick comparison of two known conformal maps gives the strict curvature inequality needed near two. We use no uniqueness assertion for extremizers at positive height.

## The point evaluation problem

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ whose restrictions to the real line are in $L^p$. Write $S(a)=\sinh(a)/a$ with $S(0)=1$, and put

$$
 K_p(y)=\frac1{S(\pi p y)}\sup_{0\ne F\in PW_\pi^p}
             \frac{|F(iy)|^p}{\int_{\mathbb R}|F|^p},
 \qquad \mathcal C_p=K_p(0).
$$

[Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57) asks whether $\sup_{y\ge0}K_p(y)$ is $\mathcal C_p$ for $0<p<2$ and $p/2$ for $p\ge2$. Their equation (9.2) gives $K_p(y)\to p/2$ at infinity. Their formulation corrects the earlier conjecture attributed to Korevaar. [Ortega-Cerda, Radchenko and Seip, p. 4](https://arxiv.org/pdf/2612.21879#page=4) report verifying Conjecture 9.3 for $p>2$ and some additional exponents. They do not list those additional exponents there. We make no claim of priority for the cases they report. At $p=2$ the Paley–Wiener reproducing kernel gives $K_2(y)=1$ identically.

We use the classical half-plane estimates also used in the proof of (9.2). In particular $e^{\pm i\pi z}F(z)$ belongs to $H^p$ in the corresponding upper or lower half-plane. To see the boundedness needed below, apply the Hardy power-mean bound on each horizontal line. Integration over a disk of radius one and subharmonicity give $\sup_{\mathbb R}|F|^p\le C_p'\int|F|^p$. The Bernstein inequality for complex translates, or the half-plane Poisson estimate with these boundary values, gives $|F(x+iv)|\le e^{\pi|v|}\sup_{\mathbb R}|F|$.

## Real extremals and the location of each zero

Let $F(0)=1$ minimize the real-axis integral. Write $W=|F|^p$, $J=\int W=1/\mathcal C_p$ and $\chi=-F''(0)$. We use [Ortega-Cerda, Radchenko and Seip, Theorems 1.1 and 1.4](https://arxiv.org/pdf/2612.21879#page=2). In their normalization the minimizer is unique, real and even with simple real zeros, and its positive zeros satisfy

$$
 \tau_j=j+d+O_p(1/j),\qquad d=1/p-1/2 .
$$

At $p=2$ use the normalized sinc function. Reality of the zeros was established in [Brevig, Chirre, Ortega-Cerda and Seip, Theorem 1.4](https://arxiv.org/pdf/2210.13922#page=4). Evenness and Hadamard factorization give $F(z)=\prod_{j\ge1}(1-z^2/\tau_j^2)$, so $\chi=2\sum_j\tau_j^{-2}>0$. Dilation proves that its type is exactly $\pi$ and translation of the extremal inequality gives $\sup_{\mathbb R}|F|=1$.

Here is a short way to obtain the strict inequality $\tau_j>j$ for $p<2$ from the two maps of [Ortega-Cerda, Radchenko and Seip, Theorem 3.6](https://arxiv.org/pdf/2612.21879#page=11) and [Section 6](https://arxiv.org/pdf/2612.21879#page=16). It avoids a comparison of derivatives as the exponent varies. Denote their shifted extremal map and periodic map by $\Psi_p,\Upsilon_p$. In the first quadrant the extremal image lies below the line $\operatorname{Im}w=\pi/2$ and is the part of that half-plane left after removal of the regions

$$
 \{u+iv:u\le\log\sin(v+\pi(1+pn)),\
          -\pi(1+pn)<v<-\pi pn\},\qquad n\ge0 .
$$

Indeed the imaginary axis goes to the line by symmetry, and the positive real boundary reaches the arcs in increasing order of $n$. The periodic image omits the same regions for all integers $n$. The vertical axis in the source of the periodic map goes to $\operatorname{Im}w=\pi(p-1)/2$ by its reflection law and translation by one. Equivalently, at $z=iy$ the sine has argument $\pi/2$ and the periodic Cauchy transform has argument $\pi/2$ in formula (6.2) there. Along horizontal lines the imaginary component strictly decreases to the right since the derivative has negative imaginary part. Thus the periodic first quadrant image lies in the extremal first quadrant image.

It follows that $X=\Psi_p^{-1}\circ\Upsilon_p$ maps the first quadrant into itself. The positive real intervals $(j,j+1)$ of the periodic map go to the same boundary arcs as $(\tau_j,\tau_{j+1})$ of the extremal map for $j\ge1$. For $j=0$ the periodic arc is contained in the initial extremal arc. At each positive integer the boundary values match the corresponding zero. For $p<1$ these endpoints are finite corners. For $p\ge1$ the two domains coincide in the channel leading to that endpoint, with the same two bounding arcs. One can truncate the channel by vertical crosscuts far to the left. Their inverse images approach the corresponding boundary point in both source half-planes by boundary correspondence for prime ends. This also covers $p=1$ where the channel narrows. Hence $X$ extends continuously with real values on the positive axis and $X(j)=\tau_j$. Schwarz reflection extends it to a self-map of the right half-plane.

For $0<x<n$ with $n$ an integer and $\tau_n>X(x)$ the half-plane Schwarz–Pick inequality gives $X(x)/\tau_n\ge x/n$. Send $n$ to infinity to obtain $X(x)\ge x$. In fact $\operatorname{Re}X(z)\ge\operatorname{Re}z$ throughout the half-plane by the same Schwarz–Pick inequality

$$
 \frac{\tau_n\operatorname{Re}X(z)}{|X(z)+\tau_n|^2}
 \ge\frac{n\operatorname{Re}z}{|z+n|^2}.
$$

Multiply by $n$ and pass to the limit. Equality anywhere would make $X(z)-z$ an imaginary constant by the minimum principle and zero by reflection, contradicting $\tau_j-j\to d>0$. Thus $\chi<\pi^2/3$ for $p<2$.

## A second curvature bound

For every $p>0$ we claim

$$
 0<\chi<\pi^2\mathcal C_p(1-\mathcal C_p/p)\le\pi^2p/4.
$$

To prove it write $C(z)=\int W(x)/(x-z)\,dx$ in the upper half-plane. The [Cauchy transform equation of Ortega-Cerda, Radchenko and Seip](https://arxiv.org/pdf/2612.21879#page=7) in this notation reads

$$
 C'=p(F'/F)(J/z+C).
$$

Indeed their transform of $x^2W$ with symmetric truncation is $Jz+z^2 C$ by evenness. At $z=it$ subtract the integral of $(x-it)^{-2}$, which is zero, from $C'(it)$. As $t\downarrow0$, dominated convergence applies since $W-1=O(x^2)$ near zero and $itC(it)\to0$. Hence

$$
 p\chi J=\int_{\mathbb R}(1-W(x))\,\frac{dx}{x^2}.
$$

The positive harmonic function $\pi\operatorname{Im}z-\log|F(z)|$ has no linear term at infinity in its half-plane representation. In fact the product gives $\max_{|z|=R}|F(z)|=F(iR)$ and the type is exactly $\pi$. A positive linear term would reduce that type. On the finite axis the singular part can only be supported at the discrete zeros since the function extends harmonically elsewhere. Their growth is logarithmic, excluding atoms. Thus

$$
 \pi t-\log F(it)=\frac t\pi\int_{\mathbb R}
                    \frac{-\log|F(x)|}{x^2+t^2}\,dx .
$$

Divide by $t$ and use $F(it)=1+O(t^2)$ and monotone convergence to get $\int(-\log W(x))x^{-2}\,dx=\pi^2p$.

Set $W_0(x)=(1+(\pi x/J)^2)^{-1}$, also of integral $J$. For $D(u)=u-1-\log u$ take the tangent inequality

$$
 D(W)\ge D(W_0)-(\pi x/J)^2(W-W_0).
$$

Divide by $x^2$ and integrate. The linear term vanishes, and strictness holds since $W$ has zeros and $W_0$ is positive with both continuous. Direct integration gives $\int D(W_0)x^{-2}\,dx=\pi^2/J$. Thus $\pi^2p-p\chi J>\pi^2/J$, proving the bound.

## Control away from the real roots

The zero estimate above yields, outside disks of fixed sufficiently small radius about the roots,

$$
 |F(z)|\asymp_p e^{\pi|\operatorname{Im}z|}(1+|z|)^{-2/p}.
$$

For details compare the product with $\Gamma(1+d)^2/(\Gamma(1+d+z)\Gamma(1+d-z))$, whose zeros are at $\pm(j+d)$. Reflection and Stirling's formula give the stated bounds for this model off its root disks, using the right half-plane and evenness. In the quotient of products the normalizing constants have summable logarithms. For large $j$ away from the disks the changes in the logarithms of the moduli are bounded in sum by a constant times

$$
 \sum_{j\ge1} j^{-1}\big(|z-j-d|^{-1}+|z+j+d|^{-1}\big),
$$

uniformly bounded by Cauchy–Schwarz and the spacing of the model roots. Finitely many factors cause no issue outside a compact set. On a fixed circle containing just one large root use the same estimate and then the maximum principle for $F(z)/(z-\tau_j)$ and its reciprocal, with the analogous argument at negative roots. Handle the bounded region by simplicity. Cauchy's estimate now gives

$$
 \begin{aligned}
 |F(x)|&\asymp_p(1+|x|)^{-2/p}\min(1,\operatorname{dist}(x,Z(F))),\\
 |F'(x)|&\le C_p'(1+|x|)^{-2/p}.
 \end{aligned}
$$

## Extremizers at a nearby evaluation point

Fix $0<p<2$. Choose $f_y$ attaining the supremum at $iy$, with $\int|f_y|^p=J$. Such functions exist by the point estimate, the growth bound, normal families and Fatou's lemma. A limit along $y\downarrow0$ has modulus at least one at zero by testing $F$. Its integral is at most $J$ and hence equals $J$ by real extremality. By uniqueness fix phase so that $f_y(0)>0$ for small $y$ and $f_y\to F$ locally uniformly, with all fixed derivatives. This holds for every choice of maximizers, by the same subsequence argument. In particular their real-axis $p$-power masses are tight because total integrals agree with that of the limit.

For $f^*(z)=\overline{f(\bar z)}$ put

$$
 A_y=(f_y+f_y^*)/2,\quad B_y=(f_y-f_y^*)/(2i),\quad
 d_y=-B_y'(0)/f_y(0),\quad
 \epsilon_y=J^{-1}\int |f_y|^{p-2}B_y^2 .
$$

Use zero for the integrand at a zero of $f_y$. The variations $f_y+h f_y^*$ in the two real parameter directions are legitimate even for $p<1$ because $|f_y^*/f_y|=1$ almost everywhere on the line. Difference quotients are dominated by a constant times $|f_y|^p$. Differentiating the evaluation quotient gives

$$
 J^{-1}\int |f_y|^p\,\frac{f_y^*}{f_y}
 =\frac{f_y^*(iy)}{f_y(iy)},\qquad
 \epsilon_y=\frac{1-\operatorname{Re}(f_y^*(iy)/f_y(iy))}{2}.
$$

By Taylor expansion, using $f_y'(0),B_y''(0)\to0$ and $B_y(0)=0$,

$$
 \epsilon_y=y d_y+o(y^2),\qquad
 |f_y(iy)|^2/f_y(0)^2=1+2y d_y+\chi y^2+o(y^2).
$$

Indeed $\epsilon_y=\operatorname{Re}(iB_y(iy)/f_y(iy))$. Apply concavity of $u^{p/2}$ to the two squared component ratios under probability $|f_y|^p\,dx/J$. This yields

$$
 \int|A_y|^p\le J(1-\epsilon_y)^{p/2},
 \qquad\int|B_y|^p\le J\epsilon_y^{p/2}.
$$

Thus $f_y(0)^2\le1-\epsilon_y$ and $|B_y'(0)|\le\pi\sqrt{\epsilon_y}$ by real evaluation, translations and Bernstein's inequality. Substituting in the formula for $\epsilon_y$ gives $\epsilon_y=O(y^2)$ and $d_y=O(y)$.

## Identification of the imaginary component

Take a convergent subsequence of $d_y/y$ with limit $D=\lim\epsilon_y/y^2\ge0$. Extract a further subsequence with $B_y/y\to b$ locally uniformly. The preceding bounds and Fatou give a real $b\in PW_\pi^p$ with

$$
 b(0)=0,\qquad b'(0)=-D,\qquad
 J^{-1}\int |F|^{p-2}b^2\le D .
$$

For the last inequality omit the discrete zeros of $F$ when taking the limit. If $p\le1$, nonintegrability of $|x-\tau_j|^{p-2}$ at each simple zero and the analogous negative-root estimate force $b$ to vanish at all the zeros. Hence $b/F$ is entire and has polynomial growth by the off-disk estimate and the maximum principle inside the disks. It is a polynomial $Q$. But $\int WQ^2$ is finite. On a fixed-length subinterval of every large gap between roots we have $W(x)\gtrsim_p|x|^{-2}$, excluding every nonconstant polynomial. Thus $b=0$ and $D=0$.

For $1<p<2$ write $\langle h,k\rangle=J^{-1}\int |F|^{p-2}hk$ on the real weighted space. The growth estimates put $F'$ in this space since $p-2>-1$ and the weighted squared derivative integrates to $O_p(j^{-2})$ on the $j$th unit interval at infinity. The real first variation gives $\langle F,h\rangle=h(0)$ for real $h\in PW_\pi^p$ by varying in the direction $h-h(0)F$. Apply this to $b'$ and $F''$ and integrate by parts to obtain

$$
 b'(0)=-(p-1)\langle F',b\rangle,\qquad
 \langle F',F'\rangle=\chi/(p-1).
$$

These derivatives are in $PW_\pi^p$ by Bernstein's inequality in $L^p$, or by convolution with derivatives of a Schwartz kernel whose Fourier transform is one near the spectral interval. The factor $|F|^{p-2}F$ is locally absolutely continuous through its zeros. Boundary terms vanish and the weighted derivative integrals converge by Cauchy–Schwarz. Hence $D^2\le(p-1)\chi D$ and $D\le(p-1)\chi$.

## Matching the second-order terms

The preceding bounds imply

$$
 |f_y(iy)|^p\le1+\frac p2(\chi y^2+y d_y)+o(y^2).
$$

For $p\le1$ the fixed function $F$ gives the matching lower bound since $D=0$. For $1<p<2$ take $G_y=F+i(p-1)yF'$. Then

$$
 \begin{aligned}
 |G_y(iy)|^p&=1+p(p-1/2)\chi y^2+o(y^2),\\
 J^{-1}\int |G_y|^p&=1+\tfrac p2(p-1)\chi y^2+o(y^2).
 \end{aligned}
$$

For the second line the difference quotient in $y^2$ for $(F^2+(p-1)^2 y^2(F')^2)^{p/2}$ is dominated by a constant times $|F|^{p-2}(F')^2$ by concavity. This gives coefficient $p^2\chi/2$ in the ratio, attaining the upper bound. It follows for all choices of $f_y$ that $d_y/y\to(p-1)_+\chi$ and

$$
 \log\frac{K_p(y)}{\mathcal C_p}
 =-\frac12\left(\frac{\pi^2p^2}{3}-p\max(1,p)\chi\right)y^2+o_p(y^2).
$$

The coefficient in parentheses is strictly positive. For $p\le1$ the second curvature bound even gives a lower bound $\pi^2p^2/12$. For $1<p<2$ use the strict zero comparison.

## A first-order limit for the functions

Equality in the limiting Cauchy–Schwarz inequality for $1<p<2$ forces $b=(p-1)F'$ identically. For $p\le1$ the only limit was zero. Thus $B_y/y\to(p-1)_+F'$ locally uniformly along the whole family. This also holds in the real-line $L^p$ sense, meaning that the integral of the $p$th power of the difference tends to zero. Indeed on any measurable tail $S$,

$$
 \int_S |B_y/y|^p\le
 (J\epsilon_y/y^2)^{p/2}\left(\int_S|f_y|^p\right)^{1-p/2}.
$$

The first factor stays bounded and the second is uniformly small far out by tightness. Local convergence suffices on the complementary compact set.

For $1<p<2$ we have the stronger expansion

$$
 \|f_y-F-i(p-1)yF'\|_p=o(y).
$$

To see this, matching of the second-order bounds forces $f_y(0)^2=1-\epsilon_y+o(y^2)$. For $H=A_y/f_y(0)$ we obtain $0\le\int|H|^p-J=o(y^2)$ by the component estimate. The linear variation at $F$ along $H-F$ is zero. Taylor's integral formula for real arguments gives a pointwise remainder at least

$$
 \tfrac12 p(p-1)|H-F|^2(|H|+|F|)^{p-2}
$$

with zero interpreted at simultaneous zeros. The second derivative is locally integrable even across a change of sign. Integrate and apply Hölder to get

$$
 \|H-F\|_p^2
 \le\left(\int|H-F|^2(|H|+|F|)^{p-2}\right)
      \left(\int(|H|+|F|)^p\right)^{(2-p)/p}=o(y^2).
$$

Since $f_y(0)=1+O(y^2)$, the real component follows. This proof uses $p>1$ only for the full expansion of the real component and the corresponding weighted first variation.

## Strict decrease on an interval

A quadratic expansion at one point alone does not imply monotonicity. Keep each maximizing function fixed while varying the evaluation height $t$. At $t=y$ its logarithmic derivative is

$$
 p\operatorname{Re}\frac{i f_y'(iy)}{f_y(iy)}
 =p(d_y+\chi y)+o(y)=p\max(1,p)\chi y+o(y).
$$

After subtracting the logarithmic derivative of $S(\pi p y)$ this is at most $-c_p y$ for some $c_p>0$ and every maximizing choice at sufficiently small positive $y$.

The envelope $\log K_p$ is locally Lipschitz near zero. The functions normalized to integral $J$ have uniformly bounded derivatives on compact sets. For small heights restrict to $|f(0)|\ge1/2$ without changing the supremum, since all others fall short of the test function $F$. On a smaller interval the retained functions are bounded away from zero in modulus at the evaluation points, giving uniformly bounded logarithmic derivatives. Wherever the envelope is differentiable it has the derivative of any active function by tangency. Integration of the almost-everywhere derivative bound proves strict decrease on $[0,\eta_p]$ for some $\eta_p>0$. No uniform interval in $p$ or conclusion about intermediate heights is needed here.

## Context

A stronger comparison for individual roots in power weights is developed in [companion note PC-ESP-01-A245](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A245/paper.md). A weighted version of the Cauchy transform identity is discussed in [companion note PC-ESP-01-A233](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A233/paper.md). The local result proved here does not require those weighted statements. For a separate estimate at the other end of the height range see [companion note PC-ESP-01-A013](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A013/paper.md).
