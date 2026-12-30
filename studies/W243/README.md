# Strip deformations and quantitative bounds for the sinc mixture

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W243 · First edition

A reversible deformation gives a local estimate on the measure. Analyticity in the interior of the band also yields a shorter argument for strict ordering.

## Scope of the combined argument

The identity theorem applies on the connected interior. Vanishing of the constant uses continuity at the endpoint. A positive lower bound on each fixed interior interval may tend to zero as the interval approaches the edge.

## Articles and computations

The notation and programs in the main text follow A243. Each article below links to its complete argument, sources and reproduction instructions.

- [A243 · Strict spectral decrease and a quantitative lower bound for the sinc mixture](../../articles/PC-ESP-01-A243/README.md) · [Full text](../../articles/PC-ESP-01-A243/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A243/code/README.md)
- [A242 · Positive sine coefficients under strip deformations and monotonicity of the spectrum](../../articles/PC-ESP-01-A242/README.md) · [Full text](../../articles/PC-ESP-01-A242/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A242/code/README.md)

## Main text

We give a lower bound on the absolutely continuous part of a sinc mixture by a reversible deformation of its zeros. For the normalized minimizer $F$ of $J=\int |x|^\alpha|F(x)|^p\,dx$ in type at most $\pi$, set $m=1+\alpha>0$ and assume $0<p<m+1$. Use $B=\widehat F$ with kernel $e^{-ix\xi}$. We prove that for every $0<b<\pi$ there exists $C_b>0$ with
$$
 -B'(\xi)\ge\pi C_b\sinh\xi\quad(0<\xi<b),\qquad
 B''(0)\le-\pi C_b .
$$
In particular $B$ is strictly positive inside the band, decreases strictly on the positive half and is zero at $\pi$. The constant is expressed through a local deformation and depends on the extremizer. We do not give a uniform value as $b\uparrow\pi$. The proof includes the criterion of [companion note PC-ESP-01-A242](../../articles/PC-ESP-01-A242/paper.md) and the maps of [companion note PC-ESP-01-A245](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A245/paper.md). For the complementary strict increase above $p=m+1$ see [companion note PC-ESP-01-A240](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A240/paper.md).

[Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.14](https://arxiv.org/pdf/2210.13922#page=60) ask about positivity and monotonicity on the full band. [Bondarenko, Ortega-Cerda and Seip](https://arxiv.org/pdf/2610.19132#page=2) announce positivity in their range. [Ortega-Cerda, Radchenko and Seip, Theorem 1.3 and the discussion that follows](https://arxiv.org/pdf/2612.21879#page=3) prove analytic continuation after removal of the edge powers, give a positive hyperbolic cosine representation with absolute monotonicity for unweighted $p>2$, and announce positivity and monotonicity below 2. We do not claim priority for any of these statements.

## Deformation in both time directions

Let $A$ be even and continuous with $0\le A\le d<\infty$ and let $X$ be an increasing real-symmetric conformal bijection from the right half-plane to $\mathcal D=\{x+iy:x>A(y)\}$, with $X(t)/t\to1$ along the positive ray. The sinc criterion proved below gives a probability mixture for the product with zeros $\pm X(j)$. Assume also
$$
 A(y)>0,\quad A\in C^1((0,\infty)),\qquad
 0\le A'(y)\le d/y\qquad(y>0).
$$
No derivative at zero is assumed. Put $V(z)=z/(1+z^2)$ and let $\partial_h Y_h=V(Y_h)$, $Y_0(z)=z$. The poles at $\pm i$ are a positive distance from $\overline{\mathcal D}$ by continuity and $A(1)>0$. On a fixed neighborhood of this closed domain the field and its derivatives are uniformly bounded. Existence, uniqueness and the variational equations of the analytic flow give, for a uniform interval of small positive and negative times, univalence and
$$
 Y_h(z)-z=O(|h|),\qquad Y_h'(z)-1=O(|h|),\qquad Y_h''(z)=O(|h|).
$$
Conjugation is preserved and $Y_h(z)-z=O(|h|/|z|)$ at infinity.

On $\gamma(y)=A(y)+iy$, for $y>0$,
$$
 \frac d{dy}\Im Y_h(\gamma(y))=
 \Re Y_h'(\gamma(y))+A'(y)\Im Y_h'(\gamma(y))=1+O(|h|).
$$
For small $y$ use $\Im Y_h'(A(y)+iy)=O(|h|y)$ by reality on the real line and the second derivative bound, valid on $|\Im z|\le1/2$ for small times as well. Elsewhere the slope bound suffices. Thus the new boundary remains an even continuous graph. Its real part is at most $d+O(|h|)$ and nonnegative since uniqueness prevents a trajectory from crossing the invariant imaginary axis away from the poles. The flow maps the closed domain including infinity homeomorphically onto its image. The boundary graph together with infinity is a Jordan curve. The images of large positive real points determine the right component as the image of the open domain. Thus $X_h=Y_h\circ X$ satisfies the original criterion for small times of both signs.

## An evolution equation for the measures

Write $\lambda_j(h)=X_h(j)$ and
$$
 P_h(z)=z\prod_{j\ge1}(1-z^2/\lambda_j(h)^2)
       =\int_{[0,\pi]}\frac{\sin(uz)}u\,d\nu_h(u)
$$
with value $z$ at $u=0$. All even moments are determined by the Taylor coefficients. Polynomials in $u^2$ are dense in continuous functions on $[0,\pi]$, so the measure is unique. Uniform $\lambda_j(h)\sim j$ gives local uniform convergence of the products and continuity in $h$, hence weak continuity of $\nu_h$. Put
$$
 L_h=\frac{iP_h'(i)}{P_h(i)}
 =1+2\sum_{j\ge1}\frac1{1+\lambda_j(h)^2}
 =\frac{\int\cosh u\,d\nu_h(u)}{\int(\sinh u/u)\,d\nu_h(u)} .
$$
Since $\partial_h\lambda_j=\lambda_j/(1+\lambda_j^2)$, logarithmic differentiation of the product gives
$$
 \partial_hP_h(z)=\frac{L_hP_h(z)-zP_h'(z)}{1+z^2}-(L_h-1)P_h(z).
$$
Indeed the summands of the time logarithmic derivative are $2z^2/((1+\lambda_j^2)(\lambda_j^2-z^2))$, locally uniformly summable away from zeros. Continue analytically through the apparent singularities. The final term keeps $P_h'(0)=1$.

For $u,v\ge0$ set $G(v,u)=e^{-\max(v,u)}\sinh(\min(v,u))$. Direct integration on the two sides of $v=u$ gives
$$
 \frac{\sin(ux)}{1+x^2}=\int_0^\infty G(v,u)\sin(vx)\,dv\qquad(x\text{ real}).
$$
The continuous kernel has integrably bounded one-sided derivatives for $0\le u\le\pi$ and the boundary terms cancel upon differentiation. Thus the fraction in the evolution equation is the integral of $\sin(vx)/v$ against $K_h(v)\,dv$, where
$$
 K_h(v)=v\int\left(L_h\frac{G(v,u)}u-\partial_u G(v,u)\right)d\nu_h(u).
$$
Use right limits at zero and the branch $u\le v$ on the diagonal. The diagonal convention does not affect the Lebesgue integral in $v$. The kernel after multiplication by $v$ is uniformly bounded on the square and decays exponentially up to a linear factor at infinity, so the exchanges are justified. For $v>0$,
$$
 \begin{aligned}
 K_h(v)/v&=e^{-v}\int_{u\le v}\frac{\sinh u}u(L_h-u\coth u)\,d\nu_h(u)\\
 &\quad+\sinh v\int_{u>v} e^{-u}(L_h/u+1)\,d\nu_h(u).
 \end{aligned}
$$
The first integral is nonnegative because $L_h$ is the average of the increasing function $u\coth u$ with weight $(\sinh u/u)d\nu_h(u)$. It vanishes for $v>\pi$, as does the second. For $0<v<\pi$,
$$
 K_h(v)\ge v\sinh v\,e^{-\pi}\nu_h((v,\pi]).
$$

Set $E(t)=\exp(-\int_t^0(L_h-1)\,dh)$. Solve the scalar equation at real $x$ by an integrating factor from $-\delta$ to zero. Uniqueness of the sine representation by even moments gives
$$
 \nu_0=E(-\delta)\nu_{-\delta}
       +\left(\int_{-\delta}^0 E(t)K_t(v)\,dt\right)dv .
$$
The kernel is jointly measurable since its defining integrand is Borel and $t\mapsto\nu_t$ is weakly continuous. This identity of measures needs no differentiability assumption on a density.

## A lower bound up to the center of the band

Suppose $P_0$ has exact type $\pi$. For each $0<b<\pi$ we have $\nu_0((b,\pi])>0$, since a smaller support gives type at most $b$ by $\sin(uz)/u=\int_0^z\cos(uw)\,dw$. The interval is relatively open. By weak continuity there are $\eta,\delta>0$ with $\nu_t((b,\pi])\ge\eta$ for $-\delta\le t\le0$. Therefore
$$
 \nu_0|_{(0,b]}\ \ge\ C_b\,v\sinh v\,dv|_{(0,b]},\qquad
 C_b=e^{-\pi}\eta\int_{-\delta}^0 E(t)\,dt>0 .
$$
The factor $v\sinh v$ preserves the bound down to zero, and on every compact subinterval of the open band it is bounded below by a positive constant.

## A criterion for a positive mixture

Let $A:\mathbb R\to[0,d]$ be even and continuous with $d<\infty$. Let $X$ map the right half-plane conformally onto $\mathcal D=\{x+iy:x>A(y)\}$, increasing and real on the positive ray with $X(t)/t\to1$ along that ray. We prove that for $\lambda_j=X(j)$ there is a probability measure on $[0,\pi]$ such that
$$
 \prod_{j\ge1}(1-z^2/\lambda_j^2)
 =\int_{[0,\pi]}\operatorname{sinc}(uz)\,d\nu(u),
 \qquad \operatorname{sinc} v=\frac{\sin v}{v},\quad \operatorname{sinc}0=1 .
$$
The hypothesis controls the whole boundary of the image domain. A condition on adjacent real gaps alone would require a separate argument.

## Motion of the roots of a sine polynomial

Take $n\ge2$, $0<\theta_1<\cdots<\theta_{n-1}<\pi$ and
$$
 P(t)=2^{n-1}\sin t\,Q(\cos t)=\sum_{k=1}^n c_k\sin(kt),\qquad
 Q(x)=\prod_{j=1}^{n-1}(x-\cos\theta_j).
$$
The leading coefficient of the Chebyshev polynomial of the second kind gives $c_n=1$. The first $n-1$ coefficients are real analytic local coordinates for the angles, by the simple-root condition and invertibility of the change of basis. The angles $j\pi/n$ give $P(t)=\sin(nt)$.

For $a>0$, $C=\cosh a$ move each angle with velocity $\sin\theta_j/(C-\cos\theta_j)$. If all coefficients are nonnegative and $c_\ell=0$, we claim $\dot c_\ell\ge0$. The roots $x_j=\cos\theta_j$ move with velocity $-f(x_j)$, where
$$
 f(x)=\frac{1-x^2}{C-x}=x+C-\frac{C^2-1}{C-x}.
$$
Differentiate the product and sum the divided differences to obtain
$$
 \dot Q=f Q'-(n-1)Q+\frac{C^2-1}{C-x}\frac{Q'(C)}{Q(C)}Q .
$$
Consequently
$$
 \begin{aligned}
 \dot P+nP&=\frac{LP-\sin t\,P'(t)}{C-\cos t},\\
 L&=C+(C^2-1)\frac{Q'(C)}{Q(C)}
 =\sinh a\frac{\sum k c_k\cosh(ka)}{\sum c_k\sinh(ka)} .
 \end{aligned}
$$
The final expression follows by logarithmic differentiation of $P(ia)/i$. The geometric series for the Poisson kernel gives the sine matrix of multiplication by $1/(C-\cos t)$,
$$
 G_{\ell k}=\frac{2e^{-a\max(\ell,k)}\sinh(a\min(\ell,k))}{\sinh a},\qquad G_{\ell0}=0 .
$$
Since $-\sin t\,(\sin kt)'=k(\sin((k-1)t)-\sin((k+1)t))/2$, when $c_\ell=0$ we get
$$
 \begin{aligned}
 \dot c_\ell&=\sum_{k<\ell}G_{\ell k}c_k(L-k\sinh a\,\coth(ka))\\
 &\quad+\sum_{k>\ell}G_{\ell k}c_k(L+k\sinh a).
 \end{aligned}
$$
The weights in the first group are proportional to $c_k\sinh(ka)$. Under those weights over all indices $L$ is the mean of $k\sinh a\,\coth(ka)$. This sequence increases since $x\coth x$ increases on the positive ray. Truncating the high indices cannot increase the mean. Thus the first sum is nonnegative even if it is empty, and the second is nonnegative term by term.

The same conclusion holds for the normalized directions
$$
 V_a(t)=\frac{\cosh a\,\sin t}{\cosh a-\cos t},\qquad
 0\le a\le\infty,\quad V_\infty(t)=\sin t .
$$
Use continuity at either end. On each compact subinterval of $(0,\pi)$ these fields have uniform positive lower bounds and uniform bounds for every fixed derivative. By linearity the conclusion holds for every probability mixture $V=\int V_a\,d\sigma(a)$.

## Nested domains inside a strip

Take an integer $n>\max(1,2d)$ and put $S_n=\{0<\Re z<n\}$. For $0\le r\le1$ let
$$
 \mathcal D_{n,r}=\{x+iy:r A(y)<x<n\},\qquad
 f_r:S_n\longrightarrow\mathcal D_{n,r}
$$
be the conformal map fixing the two ends and the boundary point $n$. Under $e^{i\pi z/n}$ the left boundary becomes a simple arc from zero to infinity, since its modulus varies strictly with height. Together with the negative real ray it bounds a Jordan domain on the sphere. Riemann mapping and Caratheodory boundary extension with the three marks $0,\infty,-1$ give existence and uniqueness. By conjugation $f_r$ respects the real line, is increasing there and $f_0$ is the identity. Boundary comparison gives
$$
 0\le\Re(f_r(z)-z)\le d.
$$
Indeed the harmonic difference is bounded and the two strip ends correspond to only two points on a disk.

Both maps and inverses depend continuously on $r$ on interior compact sets. To verify this for $r_j\to r$ take $x_0=n/2$. Forward values at $x_0$ stay in $[x_0,x_0+d]\Subset(d,n)$ and inverse values in $[x_0-d,x_0]\Subset(0,n)$. Harnack's inequality for positive real parts and real normalization give normality in each direction, the inverse maps being eventually defined on each compact subset of $\mathcal D_{n,r}$. Subsequence limits are inverse near the base points, hence nonconstant. By the open mapping theorem their images are in the corresponding open domains and the compositions are the identity everywhere. They preserve reality and the upper and lower halves. The estimate on $\Re z=x_0$ places the image away from both side boundaries. Jordan extension now forces preservation of the two ends. Increase along the real line fixes $n$. Uniqueness identifies the limits.

For $r<r'$ normalize the transition to width $\pi$ by
$$
 g(t)=\frac{\pi}{n} f_r^{-1}(f_{r'}(nt/\pi)).
$$
Nesting makes this a self-map of the strip respecting the real interval and the right boundary. The bounded harmonic function $\Re(g(t)-t)$ has zero right boundary values and nonnegative even left data $b(a)=\Re g(ia)$. For real $0<t<\pi$ the strip Poisson formula gives
$$
 g(t)-t=\frac1\pi\int_0^\infty\frac{\sin t}{\cosh a-\cos t}\,b(a)\,da .
$$
Indeed use $e^{it}$ and the half-plane kernel with boundary variable $e^{-a}$, then pair the two signs of $a$. Set $h=g(\pi/2)-\pi/2\ge0$. If $h=0$ then $g$ is the identity. Otherwise $g(t)=t+hV(t)$ with the probability mixture of the preceding section for $d\sigma=b(a)\,da/(\pi h\cosh a)$.

## From tangency to a finite deformation

Partition $0=r_0<\cdots<r_M=1$. Apply the transitions $g_{M-1},\ldots,g_0$ in reverse order to the original angles $j\pi/n$. At level $i$ the vector is
$$
 \theta_j^{(i)}=\frac\pi n f_{r_i}^{-1}(f_1(j)),\qquad 1\le j<n.
$$
For fixed $n$ these vectors lie in a compact subset of the open ordered simplex, since $f_1(j)$ is interior at every level and the inverses depend continuously on $r$. As the mesh tends to zero, $\max h_i\to0$ by continuity. The sum $\sum h_i$ stays bounded by following the total displacement of one angle and using the uniform positive lower bound of the fields on this compact range.

For the coefficient vector without its last entry write $e(c)=\max(0,-\min_j c_j)$. Let $D_i(c)$ be the directional derivative in the angle direction $V_i$ acting on each coordinate. Uniform derivative bounds and the inverse coordinate maps on a compact neighborhood give uniform local Lipschitz bounds on $D_i$. The actual update is
$$
 c_{\rm new}=c+h_i D_i(c)+O(h_i^2).
$$
If $e(c)$ and $c_\ell^+$ are small, truncate all negative coordinates at zero and set coordinate $\ell$ to zero. The result remains in the open set of coefficients of polynomials with distinct roots in $(-1,1)$ by compactness. At this new vector the derivative in coordinate $\ell$ is nonnegative by tangency. Hence $(D_i(c))_\ell\ge-C(e(c)+c_\ell^+)$. If $c_\ell^+$ exceeds the chosen small threshold, sufficiently small steps preserve its positivity by the uniform derivative bound. Thus while $e$ is small,
$$
 e(c_{\rm new})\le(1+C h_i)e(c)+C h_i^2 .
$$
Starting from zero and iterating through the first possible exit step gives $e\le C\exp(C\sum h_i)\sum h_i^2=O(\max h_i)$. For sufficiently fine partitions this precludes exit. The final angle vector $\pi f_1(j)/n$ is independent of the partition, so all its sine coefficients are genuinely nonnegative.

## Passage to the half-plane

Write $f^{(n)}=f_1$. The same forward and inverse normality argument with fixed $x_0>d+1$ gives along subsequences a real increasing conformal bijection $Y$ from the right half-plane onto $\mathcal D$, still with $0\le\Re(Y(z)-z)\le d$. The automorphism $X^{-1}\circ Y$ takes the positive ray increasingly onto itself, hence is a positive dilation. The normalization at infinity forces its factor to be one. Therefore $f^{(n)}\to X$ locally uniformly.

Put $x_{nj}=f^{(n)}(j)$. The normalized sine polynomial is
$$
 \begin{aligned}
 P_n(z)&=\frac n\pi\sin(\pi z/n)
 \prod_{j=1}^{n-1}
 \frac{\cos(\pi z/n)-\cos(\pi x_{nj}/n)}
      {1-\cos(\pi x_{nj}/n)}\\
 &=\sum_{k=1}^n a_{nk}\sin(k\pi z/n),\qquad a_{nk}\ge0 .
 \end{aligned}
$$
The normalizing factor is positive and $P_n'(0)=1$. Consequently $\nu_n=\sum_k a_{nk}(k\pi/n)\delta_{k\pi/n}$ is a probability measure on $[0,\pi]$ and $P_n(z)/z$ is its sinc mixture. Each product factor is $1-\sin^2(\pi z/(2n))/\sin^2(\pi x_{nj}/(2n))$. As $j\le x_{nj}<n$, its difference from one is $O_K(1/j^2)$ uniformly on every compact $K$. Each fixed factor tends to $1-z^2/X(j)^2$. Compact convergence of the products and a weakly convergent subsequence of the measures prove the criterion.

## The boundary graph for the extremal zeros

Assume $0<p<m+1$, $m=1+\alpha>0$. Use the maps proved in the appendix and let
$$
 X(t)=X_p(t-1/2),\qquad w_0(t)=w_p^0(t-1/2),\qquad
 d=(m+1)/(2p)-1/2>0.
$$
By the coincidence of the actual and periodic domains for $u>\beta_p=(\pi-P)/2$, $X$ maps the first quadrant conformally onto the part of the first quadrant where $\Re w_p(z)>\beta_p$. It extends by real reflection with $X'(t)>0$ on the positive ray and $X(j)=\tau_j$. The map $w_0$ takes the positive imaginary axis onto the vertical line $u=\beta_p$ in the model, starting at height $\log\cos(P/2)$ for $p<1$ and at negative infinity otherwise. For $y>0$, $\Re w_p(x+iy)$ increases from $l=-m\pi/2<\beta_p$ to infinity. Therefore the level set is a graph $x=A(y)>0$ traced by $X(iv)$, $v>0$. Its imaginary coordinate is strictly increasing by $\Re Z_p'>0$ and the increasing model height. At $v\downarrow0$ the graph tends to a point of the initial arc for $p<1$ and to zero for $p\ge1$. By the argument estimate on the interface, $\Im X'(iv)<0$, so $\Re X(iv)$ strictly increases to $d$ by the normalization at infinity.

After even extension of $A$ and reflection of $X$, we have a conformal bijection from the right half-plane onto $\{x+iy:x>A(y)\}$ with $0\le A(y)<d$ and $X(t)=t+d+o(1)$ along the positive ray. Moreover $A$ is smooth for $y>0$. On the graph $z=A(y)+iy$, $Z_p'=U/(imJ)$ gives $A'(y)=\cot\arg U(z)$. By evenness,
$$
 U(z)/z=\int_{\mathbb R}\frac{x^2 W(x)}{x^2-z^2}\,dx,
 \qquad W(x)=|x|^{m-1}|F(x)|^p.
$$
The imaginary part is positive in the first quadrant. Since $0<\arg U<\pi$, we obtain $\arg U(z)>\arg z$, hence
$$
 0<A'(y)\le A(y)/y\le d/y .
$$
This argument needs no regularity of the graph at zero.

## From a sinc mixture to a continuous spectrum

The real even product in the appendix identifies the product of the criterion with $F$. Put $s=(m+1)/p>1$. The Gamma estimate gives $F(x)=O((1+|x|)^{-s})$, hence $F\in L^1$ and $B=\widehat F$ is continuous. For $u>0$ the transform of $\operatorname{sinc}(ux)$ is $(\pi/u)\mathbf1_{[-u,u]}$ almost everywhere, and at $u=0$ it is $2\pi\delta_0$. These positive measures all have mass $2\pi$, so distributional Fourier transformation permits integration in $u$. Continuity rules out an atom of $\nu$ at zero and the spectrum vanishes at and beyond $\pm\pi$. On $0<\xi<\pi$ we get
$$
 B(\xi)=\pi\int_{[\xi,\pi]}u^{-1}\,d\nu(u).
$$
First the formula holds almost everywhere. Any atom at positive frequency, including $\pi$, would cause a jump. Continuity excludes these atoms and extends the formula to every interior point. Thus $B$ is even, nonnegative and nonincreasing on the positive half-band.

## Interior differentiability and the derivative bound

For clarity we give the interior analyticity argument needed here without invoking an endpoint continuation theorem. The estimates below give, outside a large disk in the first quadrant,
$$
 q(z)=\frac{F(z)e^{i\theta(z)}}{2\cos\theta(z)},\qquad
 |q(z)|\le C|z|^{-s}e^{-\pi\Im z},\qquad
 2\Re q(x)=F(x)\quad(x\text{ real and large}).
$$
Zeros on the ray are removable and $\theta=\pi g-\pi s/2$ is real there. Starting at a sufficiently large fixed $R$, rotate $\int_R^\infty q(x)\cos(\xi x)\,dx$ to $R+i[0,\infty)$ for real $|\xi|<\pi$. The outer arc costs $O_\xi(L^{-s})$ at radius $L$ by integrating $L^{1-s}\exp(-(\pi-|\xi|)L\sin v)$ over a quarter circle. On the vertical ray the integral is holomorphic for $|\Re\xi|<\pi$ since $\Im\xi$ multiplies the fixed horizontal coordinate and the vertical decay is exponential on compact substrips. Thus the real part on real frequencies is real analytic. Adding the compact interval contribution proves interior real analyticity of $B$.

Here $P_0(z)=zF(z)$ has exact type $\pi$ by optimality and dilation. The graph just proved satisfies all hypotheses of the reversible deformation. Applying the measure inequality in the Fourier formula gives
$$
 B(\xi_1)-B(\xi_2)\ge\pi C_b\int_{\xi_1}^{\xi_2}\sinh v\,dv
 \qquad (0\le\xi_1<\xi_2\le b).
$$
At the origin use continuity. Differentiation gives the advertised first derivative estimate, and division by $\xi$ followed by the limit at zero gives the second derivative estimate by evenness and analyticity. Taking $b$ arbitrarily close to $\pi$ and using $B(\pi)=0$ gives strict positivity in the open band.

## The inverse zero coordinate near infinity

The appendix constructs $Y(z)=X_p(z-c)$ with $Y(c_n)=\tau_n$. We need the inverse $g=Y^{-1}$ on the distant closed right half-plane. The construction extends $Y$ across the imaginary tails to a fixed strip $\Re z>-3$ at large height in modulus by using the full inverse of the actual map. There the derivative tends to 1 on bounded real-coordinate ranges. In the notation of the appendix $r(y)=\Re Y(iy)$ and its first derivative are exponentially small. For the derivative, at $w_p^0(-c+iy)$ subtract the point on the axis $u=l$ at the same height. The horizontal difference and its derivative are $O(e^{-2\pi y})$ by the periodic series. The inverse has bounded first two derivatives there by the derivative limit and interior estimates. Its real part on the axis is zero.

We have $Y(z)=z+O(1/|z|)$ uniformly on this right half-plane near infinity. Indeed the Laurent remainder in the appendix is $O(1/|z|)$. For the Cauchy integral $C_0$ the same estimate follows immediately when $\Re z\ge|z|/2$. Otherwise put $y=\Im z$. On $|t|\le|y|/2$ the kernel is $O(1/|y|)$. On $|t-y|\le1$ subtract $r(y)$, using the derivative estimate and the uniformly bounded integral of the constant kernel over the symmetric interval. The rest is exponentially small. The bound extends to $-2\le\Re z\le0$ at large height by reflection of the Laurent remainder and continuation of the integral. More explicitly, $Y(z)-z$ on the left equals $-\overline{Y(-\bar z)+\bar z}$ plus the analytic extension of $2r(\Im z)$ from the axis. The latter means the function $2r(-iz)$, which is exponentially small in this fixed strip. To verify that extension use $Y(z)+\overline{Y(-\bar z)}$ and the periodic expansion for both arguments. Their two model images are reflections in $u=l$ up to $O(e^{-2\pi|\Im z|})$ and the full inverse respects this reflection.

Rouche's theorem on the unit circle about each distant point gives a unique nearby inverse $g(z)=z+O(1/|z|)$, with the local inverses agreeing since the solutions are within $o(1)$ of their centers. We have $g(\tau_n)=c_n$. Write $g(iy)=\delta(y)+iV(y)$, so $V(y)=y+O(1/y)$. The equation $\Re Y(\delta+iV)=0$ and the derivative limit on the horizontal segment give, with $\beta=2p/(p+2)$,
$$
 \delta(y)=-\frac{\beta}{2\pi}e^{-2\pi y}\big(\sin(\pi s)+o(1)\big),\qquad y\to+\infty .
$$
For integral $s$ it vanishes identically on the far ray since $r$ does. The sign here corresponds to the inverse map.

## Amplitude on the distant half-plane

Set $\theta(z)=\pi g(z)-\pi s/2$. The Gamma comparison in the appendix yields
$$
 \frac{F(z)}{2\cos\theta(z)}=
 \frac{\rho}{2}z^{-s}(1+O(\log|z|/|z|)),\qquad
 \rho=\frac{\Gamma(1+d)^2}{\pi}\prod_{n\ge1}\frac{c_n^2}{\tau_n^2}.
$$
In fact the sum bounding the logarithm there is $O(\log|z|/|z|)$ off the disks. Split at $|z|/2$ and $2|z|$ and sum reciprocal distances in the middle. Since $\sin\pi(z-d)=\cos(\pi z-\pi s/2)$, replacing $z$ in the cosine by $g(z)$ costs relative error $O(1/|z|)$ there. On each distant disk Rouche's theorem gives just one denominator zero, the simple root $\tau_n$. The maximum principle for the normalized quotient minus one completes the claim.

The same comparison gives $(-1)^n c_n^s F(c_n+z)\to\rho\sin\pi z$ locally uniformly. Thus $x^2 W(x)$ is bounded for $W(x)=|x|^{m-1}|F(x)|^p$. In the transform identity of the appendix use dominated convergence against the Poisson kernel to get
$$
 \Im U(c_n+z)\to\pi\rho^p\mathcal P_y\big(|\sin(\pi\cdot)|^p\big)(x),\qquad z=x+iy,\quad y>0 ,
$$
where $\mathcal P_y$ has mass one. At the same time $w_p=w_p^0(g-c)$ there, so $U(c_n+z)\to imJ/(w_p^0)'(z-1/2)$ by periodicity and $g'(c_n+z)\to1$. Letting $y\to\infty$ gives $mJ/P=\pi\rho^p I_p$. This proves the claimed normalization and explains the weight factor $m$.

## Appendix on the weighted and periodic maps

The unweighted results have substantial precedents. [Bondarenko, Ortega-Cerda, Radchenko and Seip](https://arxiv.org/abs/2504.05205) treat $p=1$. [Bondarenko, Ortega-Cerda and Seip](https://arxiv.org/pdf/2610.19132#page=2) treat $p>1$ and discuss the interpolation consequences. [Ortega-Cerda, Radchenko and Seip, Theorem 1.4](https://arxiv.org/pdf/2612.21879#page=3) give all positive exponents apart from the explicit sinc case, including the convergence criterion and more precise information in the convergent cases. The periodic comparison follows the geometry in [their Section 6](https://arxiv.org/pdf/2612.21879#page=15). We use their geometry in a rotated coordinate and compose with the inverse of the actual map.

## The periodic comparison map

Use $m=1+\alpha>0$, $P=\pi p$, $\kappa=\pi/2$, $l=-m\pi/2$, $\beta_p=\kappa-P/2$, $c=(\kappa-l)/P=(m+1)/(2p)$ and $d=c-1/2$. In this comparison translate the extremal map of the appendix to $w_p=\omega-m\pi/2=u+iv$. Let $D_{p,m}$ be the first quadrant image and $Z_p=w_p^{-1}$. The axis is $u=l$. The lower arcs have centers $\kappa+nP$, $n\ge0$, and equation $v=\log\cos r$ with $r=u-\kappa-nP$. With $b=\min(P/2,\pi/2)$ they use $-b<r<b$ except that the first arc begins at $-\pi/2$. Endpoints with finite height are included in the boundary. On open arcs
$$
 \arg Z_p'(u+iv)=r
$$
since the rightward tangent has derivative $1-i\tan r$ and the inverse moves to the right on the real line.

For $t$ in the upper half-plane put
$$
 \begin{aligned}
 I_p&=\int_{-1/2}^{1/2}|\cos\pi s|^p\,ds,\\
 U_p^0(t)&=\int_{-1/2}^{1/2}\pi\cot(\pi(s-t))|\cos\pi s|^p\,ds,\\
 w_p^0(t)&=-i(\log U_p^0(t)-\log\pi-p\log\cos\pi t).
 \end{aligned}
$$
Use $0<\arg U_p^0<\pi$ and the logarithm of cosine real on the imaginary axis. Integrate by parts and use
$$
 (\tan\pi s-\tan\pi t)\cot(\pi(s-t))=1+\tan\pi s\tan\pi t .
$$
The odd integral vanishes, and the endpoint terms vanish because $p>0$. Thus
$$
 (U_p^0)'=-p\pi\tan(\pi t)U_p^0-p\pi^2I_p,\qquad
 (w_p^0)'=ip\pi^2 I_p/U_p^0.
$$
The latter derivative has positive real part. The map is univalent, $w_p^0(0)=\kappa$ and
$$
 w_p^0(t+1)=w_p^0(t)+P,\qquad w_p^0(-\bar t)=2\kappa-\overline{w_p^0(t)}.
$$
The cotangent and cosine expansions at height $y=\Im t\to\infty$ give
$$
 w_p^0(t)=\kappa+Pt+i\gamma_p+O_p(e^{-2\pi y}),\qquad
 (w_p^0)'(t)=P+O_p(e^{-2\pi y})
$$
for real $\gamma_p$, uniformly in the real coordinate.

Let $D_p^0$ denote this map's image. The lower arcs repeat in both directions with period $P$ and $-b<r<b$. Indeed the derivative of $U_p^0/(\pi\cos^p\pi t)$ is $-p\pi I_p/\cos^p\pi t$. At half-integers the integrable, logarithmic and power singularities give precisely the endpoint alternatives detailed for the extremal map in the appendix. Each horizontal line has full real image range by periodic translation. Along a fixed real image coordinate the image height increases to infinity by the derivative and the expansion. On the real boundary, for integers $n$ and $|s|<1/2$,
$$
 \begin{aligned}
 w_p^0(n+s)&=\kappa+nP+r_p(s)+i\log\cos r_p(s),\\
 \tan r_p(s)&=\pi p I_p\int_0^s(\cos\pi v)^{-p}\,dv .
 \end{aligned}
$$
This follows by integrating the quotient derivative starting at zero, where the quotient is $i$. The function $r_p$ is odd and its upper endpoint value is $b$.

## A common argument for the roots

Write $u_p^0=\Re w_p^0$ and
$$
 \mathcal T_p=\{t:\Im t>0,\ u_p^0(t)>l\},\qquad
 X_p(t)=Z_p(w_p^0(t)).
$$
This composition is defined on all of $\mathcal T_p$. To see the inclusion of images, for $p<1$ observe that $\log\sin u\le\log\cos(P/2)$ on $0<u<\beta_p$ along the extra part of the initial arc. For $p\ge1$ the negative adjacent model arc ends at $\pi-P\le0$. The actual domain contains every vertical line between $l$ and zero, including zero. In particular
$$
 \begin{aligned}
 D_p^0\cap\{u>\beta_p\}&=D_{p,m}\cap\{u>\beta_p\} &&(p\le m+1),\\
 D_p^0\cap\{u>l\}&=D_{p,m} &&(p\ge m+1).
 \end{aligned}
$$
For the second identity $\pi-P=2\beta_p\le l$. Every horizontal section of $\mathcal T_p$ is a rightward half-line containing the positive real coordinates, and $u_p^0(-1/2+iy)=\beta_p$. Thus the part $\Re t>-1/2$ of the upper half-plane lies in $\mathcal T_p$ if $p\le m+1$. For $p\ge m+1$ the inclusion reverses.

On $t>-1/2$ the composition extends to real boundary values even at positive half-integers. For $p<1$ corresponding finite corners coincide. For $p\ge1$ the unbounded lower channels over the positive roots coincide, and the inverse has the same limit throughout each channel by the appendix. The open central model arc on this interval also lies on the actual arc, including when $p>m+1$. Schwarz reflection now makes $X_p$ real analytic on $(-1/2,\infty)$ with strictly positive derivative. The first nonzero Taylor term at a real point must be positive linear because the upper half-disk maps into the upper half-plane. Consequently
$$
 X_p(j-1/2)=\tau_j(p,\alpha),\qquad j\ge1 .
$$
At the left endpoint $X_p(-1/2+)$ is positive for $p<1$, corresponding to $u=\beta_p$ on the initial arc, and zero for $p\ge1$.

## Normalization at infinity

The derivative limit in the appendix gives $Z_p'(l+iv)\to1/P$. Every point of the upper half-plane in the image coordinate belongs to the full image. Apply distortion on the disk of radius $v/2$ around $l+iv$, normalizing the univalent inverse at its center. The normalized derivative tends to one at bounded horizontal displacements as their relative size tends to zero. Hence the derivative limit is uniform on bounded $u$ ranges. Integration from the axis gives
$$
 \Re Z_p(u+iv)=(u-l)/P+o(1)\qquad (v\to\infty).
$$
For bounded $\Re t$ and large positive $\Im t$, the periodic expansion gives $\Re X_p(t)=\Re t+c+o(1)$ and $X_p'(t)\to1$.

Reflect $X_p$ to the right half-plane. Its positive real part has the representation for $x>0$
$$
 \Re X_p(x+iy)=a x+\frac1\pi\int_{\mathbb R}
 \frac{x\Re X_p(is)}{x^2+(s-y)^2}\,ds .
$$
There is no singular measure at a finite boundary point because the function extends there. The boundary values are bounded and tend to $c$ at both ends. The Poisson term tends uniformly to $c$ as $|x+iy|\to\infty$, by first discarding the uniformly small boundary error outside a fixed compact set, whose Poisson mass tends to zero. Its gradient tends to zero on $1+iy$ by interior estimates. Thus $X_p'(1+iy)\to1$ yields $a=1$. Since $u_p^0-P\Re t$ is bounded by monotonicity on horizontal lines and translation by one, $\Re t$ is bounded below on $\mathcal T_p$. The remaining approach to infinity therefore has bounded real coordinate. We have proved
$$
 \Re X_p(t)=\Re t+c+o(1)\qquad (|t|\to\infty,\ t\in\mathcal T_p)
$$
uniformly, as well as the Poisson representation with $a=1$.

## Curvature on the periodic symmetry line

Write $W_p^0(s)=|\cos\pi s|^p$ and let $\mathcal P_y$ denote periodic Poisson averaging at height $y$. By the cotangent integral and symmetry, $U_p^0(-1/2+iy)=i\pi\mathcal P_y W_p^0(-1/2)$.

The vertical symmetry line satisfies $w_p^0(-1/2+iy)=\beta_p+iB_p(y)$, with
$$
 (w_p^0)'(-1/2+iy)=B_p'(y)=\frac{\pi p I_p}{\mathcal P_y W_p^0(-1/2)}>0.
$$
The range of $B_p$ starts at $\log\cos(P/2)$ for $p<1$ and at negative infinity otherwise, ending at positive infinity. We also have $B_p''<0$. Indeed the denominator averages $|\sin\pi s|^p$ at zero using the probability kernel
$$
 K_y(s)=\frac{\sinh(2\pi y)}{\cosh(2\pi y)-\cos(2\pi s)}.
$$
Direct differentiation makes $\partial_y\log K_y(s)$ strictly increasing in $|s|$ up to $1/2$. Its mean under $K_y(s)\,ds$ is zero. Its covariance with $|\sin\pi s|^p$ is strictly positive, as seen by integrating the product of differences against two independent copies. This proves the asserted sign.

## Signs of the derivative arguments

Suppose $p<m+1$, equivalently $l<\beta_p$. On $D_{p,m}$ define a continuous function by the following two expressions,
$$
 B(w)=\begin{cases}
 \arg Z_p'(w),&u\le\beta_p,\\
 \arg Z_p'(w)+\arg(w_p^0)'((w_p^0)^{-1}(w)),&u>\beta_p .
 \end{cases}
$$
The right expression is defined by the domain identity and uses the sum of two arguments in $(-\pi/2,\pi/2)$. It is the corresponding continuous argument of $X_p'$ in the model coordinate. The interface inside the domain is the image of $-1/2+iy$ under $w_p^0$. On it the added argument vanishes, and the right horizontal derivative minus the left one is
$$
 -\partial_v\log|(w_p^0)'((w_p^0)^{-1}(w))|
 =-B_p''(y)/B_p'(y)^2>0
$$
by the Cauchy-Riemann equations. Thus the distributional Laplacian is a positive measure on the interface. The function is subharmonic.

On the left boundary $Z_p'>0$. Any finite lower arc to the left of the interface has argument $u-\kappa<0$. On the right the argument is zero by reflection of $X_p$ across $t>-1/2$, including at the finite corners there. Since the chosen sum is in $(-\pi,\pi)$ it tends to zero when the product tends to a positive real number. Only the lower endpoint $w_*$ of the interface for $p<1$ may be exceptional. To control it and infinity choose $w_e$ outside the closure at distance at least one, and add to $B$
$$
 \epsilon\log\frac{|w-w_*|}{C|w-w_e|^2},\qquad C\ge1+|w_e-w_*|.
$$
This is nonpositive and tends to negative infinity at both exceptional ends. In the absence of $w_*$ subtract $\epsilon\log|w-w_e|$. The maximum principle and then $\epsilon\downarrow0$ give $B\le0$. The strict jump excludes constancy. Thus $\arg Z_p'<0$ on the left part, and
$$
 \arg X_p'(t)<0\qquad(\Re t>-1/2,\ \Im t>0).
$$
In particular $\partial_v\Re Z_p>0$ in the left part and along $\kappa+iv$ for $v>0$, the latter by using $t=iy$ where the periodic derivative is positive real.

## The series and its convergence

Let $Y(z)=X_p(z-c)$ for sufficiently large $z$ in the right half-plane, using real reflection below. When $\Re(z-c)$ is bounded and the imaginary part large, the full inverse $Z_p$ extends the definition across the symmetry line because the actual full image contains the high half-plane. The preceding normalization gives bounded real part for $Y-z$ throughout this exterior region. Since $\Re w_p^0(-c+iy)=l+O(e^{-2\pi y})$ and the inverse derivative stays bounded there, $r(y)=\Re Y(iy)$ is even and $O(e^{-2\pi|y|})$ at infinity. For sufficiently large $T$ set
$$
 C_0(z)=\frac1\pi\int_{|y|>T}\frac{r(y)}{z-iy}\,dy
 =\frac{2z}\pi\int_T^\infty\frac{r(y)}{z^2+y^2}\,dy .
$$
Its real part is bounded and has boundary values $r$ for $|y|>T$. Local continuity of the Cauchy boundary values follows by subtracting the density at the point since $r$ is locally analytic there. Now $Y-z-C_0$ is purely imaginary on the exterior part of the imaginary axis and extends by reflection to the exterior of a disk. It is real symmetric and odd with bounded real part, hence removable at infinity. Indeed its exponential and reciprocal exponential have bounded removable singularities, so a local logarithm exists there.

The reflected remainder thus has a convergent odd Laurent expansion. On the positive real axis expand the kernel of $C_0$ in a finite geometric series. The term of order $x^{-2k-1}$ is
$$
 \frac{2(-1)^k}{\pi x^{2k+1}}\int_T^\infty y^{2k}r(y)\,dy.
$$
After order $2M+1$ the remainder is bounded by $2/(\pi x^{2M+3})$ times the absolute moment of order $2M+2$. Since $Y(j+d)=\tau_j$, this gives the all-order expansion in odd inverse powers of $j+d$.

In fact let $\lambda=e^{2\pi i t}$. The first Fourier coefficient of $|\cos\pi s|^p$ on a period equals $I_p p/(p+2)$ by $\cos(2\pi s)=2\cos^2(\pi s)-1$ and the beta integral. Thus
$$
 \begin{aligned}
 U_p^0(t)&=i\pi I_p(1+2p\lambda/(p+2)+O(\lambda^2)),\\
 w_p^0(t)&=\kappa+Pt+i\gamma_p+i\,\frac{p^2}{p+2}\lambda+O(\lambda^2).
 \end{aligned}
$$
The expression after the constant and linear terms is $i$ times an analytic series in $\lambda$ with real coefficients. When $2c$ is an integer, the line $t=-c+iy$ therefore maps to $u=l$ for high $y$. This makes $r$ identically zero there, and the full series converges and gives $Y$ near infinity. Otherwise integrate the derivative of $Z_p$ horizontally from the symmetry line at the image height. We find
$$
 r(y)\sim K e^{-2\pi y},\qquad
 K=\frac{p^2\sin(2\pi c)}{P(p+2)}\ne0.
$$
It follows that the actual coefficient $a_k$ in the zero expansion satisfies
$$
 a_k\sim\frac{2(-1)^k K}{\pi}\frac{(2k)!}{(2\pi)^{2k+1}}.
$$
Indeed the relative error in the exponential equivalent is arbitrarily small beyond a sufficiently large fixed cutoff. Any finite interval contributes at most geometrically to the moments, as do the Laurent coefficients of the reflected remainder. The radius in the inverse variable is zero.

## Gamma comparison

Set $s=(m+1)/p$, $c_n=n+d$ and
$$
 E(z)=\prod_{n\ge1}(1-z^2/c_n^2)
 =\frac{\Gamma(1+d)^2}{\Gamma(1+d+z)\Gamma(1+d-z)} .
$$
By reflection and uniform Stirling estimates, for $\Re z\ge0$ and large $|z|$,
$$
 E(z)=\frac{\Gamma(1+d)^2}{\pi}
       \frac{\Gamma(z-d)}{\Gamma(z+1+d)}\sin\pi(z-d),\qquad
 \frac{\Gamma(z-d)}{\Gamma(z+1+d)}=z^{-s}(1+O(1/|z|)).
$$
The product $C_*=\prod(c_n/\tau_n)^2$ converges to a positive number. Off the disks of radius $1/4$ about $\pm c_n$ the logarithm of $F/(C_*E)$ at large distance is bounded in modulus by a constant times
$$
 \sum_{n\ge1}\frac1n
 \left(\frac1{|z-c_n|}+\frac1{|z+c_n|}\right)=o(1).
$$
Indeed $\tau_n-c_n=O(1/n)$, so every linear factor ratio lies within $1/2$ of one for large $|z|$ and we sum the logarithms near one. The tail tends uniformly to zero by Cauchy-Schwarz and separation, and every fixed term tends to zero. Consequently for $\rho=\Gamma(1+d)^2 C_*/\pi$,
$$
 F(z)=\rho z^{-s}\big(\sin\pi(z-d)+o(e^{\pi|\Im z|})\big)
$$
on this right half-plane region. Apply the maximum principle to the analytic difference $z^s F(z)-\rho\sin\pi(z-d)$ inside the distant disks. The additive estimate extends there. Off the disks the sine has a matching lower bound. On each distant disk apply the maximum principle to $F(z)/(z-\tau_n)$ and its reciprocal using the boundary estimates. Evenness supplies the left half-plane bounds and simplicity handles the remaining compact sets. In particular
$$
 |F(x)|\asymp(1+|x|)^{-s}\min(1,\operatorname{dist}(x,Z(F))) .
$$

## Appendix on the weighted extremal map

The map used above follows from the first variation in [companion note PC-ESP-01-A233](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A233/paper.md). We include the construction, the limiting geometry and the uniqueness argument.

For the unweighted case, [Brevig, Chirre, Ortega-Cerda and Seip](https://arxiv.org/pdf/2210.13922#page=4) establish real zeros and local count bounds. [Ortega-Cerda, Radchenko and Seip, Theorems 1.1 and 1.2](https://arxiv.org/pdf/2612.21879#page=2) prove uniqueness, evenness and the derivative inequality by conformal methods. Their work also proves simplicity for all positive exponents. We make no claim of priority for these conclusions or for use of a conformal map.

## Power weights and type

Fix $m>0$ and $p>0$. Write $\alpha=m-1$ and define
$$
 J=J_m(p)=\inf_{F(0)=1,\ \operatorname{type}(F)\le\pi}
   \int_{\mathbb R}|x|^{m-1}|F(x)|^p\,dx,\qquad
 \mathcal C_{p,m}=1/J .
$$
The competitors are complex entire functions. Write $F$ for a minimizer, $V=|F|^p$ and $W(x)=|x|^\alpha V(x)$. We first establish existence, simplicity of the zeros and the first variation without assuming symmetry or separation.

Choose a positive integer $k$ with $kp>|\alpha|+2$ and $0<\epsilon<1/10$. For any competitor of finite integral $E$, the functions $F(z)\operatorname{sinc}(\epsilon(z-j))^k$, $j\in\mathbb Z$, have finite unweighted power integral and type at most $\pi+k\epsilon$. Here $\operatorname{sinc} z=\sin z/z$. The [fixed-type point bound](https://arxiv.org/pdf/2210.13922#page=1) and Bernstein growth estimate bound their $p$th powers at $x+iy$ by
$$
 C e^{p(\pi+k\epsilon)|y|}
 \int_{\mathbb R}|F(t)|^p(1+|t-j|)^{-kp}\,dt .
$$
On $|z-j|\le4$ the sinc factor is bounded below in modulus. Put $M_j=\max_{|z-j|\le4}|F(z)|$. Comparing polynomial weights and summing gives
$$
 \sum_{j\in\mathbb Z}(1+|j|)^\alpha M_j^p
 \le C_\epsilon\int(1+|t|)^\alpha |F(t)|^p\,dt\le C'_\epsilon E .
$$
For $\alpha\le0$ the last comparison is immediate. For $\alpha>0$ the unweighted integral is finite by continuity and the tail bound from the weight. The unweighted point bound permits absorption of its contribution on a sufficiently short interval about zero, and elsewhere the weight is bounded below. On the whole vertical strip $|\Re z-j|\le1/2$ the sinc factor also has a positive lower bound by compactness and exponential growth. Hence
$$
 |F(z)|^p\le C_\epsilon E(1+|\Re z|)^{-\alpha}e^{p(\pi+k\epsilon)|\Im z|}.
$$
A high power of a narrow sinc is a competitor. Normal families and Fatou now give a minimizer, with type bounded by letting $\epsilon\downarrow0$. Dilation by a factor $s>1$ reduces the objective by the factor $s^{-m}$, so the type is exactly $\pi$. Taking real parts via reflection gives reality on the line. A nonreal conjugate pair would allow us to replace $|1-x/z_0|^2$ in the real factorization by $(1-x\Re(1/z_0))^2$ while preserving type and normalization and strictly decreasing the objective. Thus all zeros are real.

## Simplicity without a separation hypothesis

Suppose $a$ is a root of multiplicity $k\ge2$. Set $\lambda=kp$ and write $W(a+t)=c|t|^\lambda(1+O(t))$ with $c>0$. Compare with
$$
 F_\epsilon(z)=F(z)\frac{1-\epsilon^2/(z-a)^2}{1-\epsilon^2/a^2},\qquad 0<\epsilon<|a|/2.
$$
For $\lambda>1$ the change in the objective divided by $p\epsilon^2$ tends to $J/a^2-\int W(x)/(x-a)^2\,dx$. The inner region $|x-a|\le2\epsilon$ costs $O(\epsilon^{1+\lambda})$ since $\lambda-2p\ge0$, and elsewhere $CW(1+|x-a|^{-2})$ dominates the quotient. Moving one zero by the normalized factor $(1-h/(z-a))/(1+h/a)$ gives $\int W(x)/(x-a)\,dx=-J/a$ by the analogous first derivative estimate. Strict Cauchy-Schwarz makes the limit negative.

For $\lambda=1$ the annulus $2\epsilon<|x-a|<r$ with fixed small $r$ gives $-2cp\epsilon^2\log(1/\epsilon)+O(\epsilon^2)$ by Taylor expansion. Its quadratic remainder is controlled by $\epsilon^4\int_{2\epsilon}^r t^{-3}dt$. The other regions and normalization cost $O(\epsilon^2)$.

For $0<\lambda<1$ rescale by $x-a=\epsilon u$. The change divided by $c\epsilon^{1+\lambda}$ tends to
$$
 \int_{\mathbb R}|u|^\lambda(|1-u^{-2}|^p-1)\,du
 =\mathrm B(\tau-p,p+1)+\mathrm B(-\tau,p+1),\qquad \tau=(1+\lambda)/2 .
$$
Indeed the rescaled integrand is bounded at zero and dominated by $C|u|^{\lambda-2}$ at infinity, while the exterior of a fixed neighborhood and normalization cost $O(\epsilon^2)$. Substitution by $u^2$ inside the unit interval gives the first beta term minus $1/\tau$. Substitution by $u^{-2}$ outside and integration by parts give $1/\tau-(p/\tau)\mathrm B(1-\tau,p)$. The second beta term in the display denotes the Gamma quotient. Its ratio to the first is $-\sin(\pi(\tau-p))/\sin(\pi\tau)<-1$ by reflection and $1/2\le\tau-p<\tau<1$. In each case the objective decreases, proving simplicity.

## A complex first variation

In $I_j=[j-1/2,j+1/2]$ let $N_j$ count zeros. Divide $F$ on the disk $|z-j|<4$ by their finite Blaschke product. Each factor has modulus at most $4/(16-1/4)<1/2$ on $I_j$, so $\max_{I_j}|F|\le2^{-N_j}M_j$. Hadamard factorization gives $(\log|F|)''=-\sum_a(x-a)^{-2}$ between zeros. Hence on each such segment $V$ first increases and then decreases, possibly with one part empty. It is locally absolutely continuous at the zeros. Thus
$$
 \int_{I_j}|V'|\le2(N_j+1)2^{-pN_j}M_j^p\le C_p M_j^p .
$$
The weighted sum bound and Cauchy estimates imply $\int |x|^\alpha(|V'|+|F'|^p)\,dx<\infty$. At zero use $F(0)=1$ and $\alpha>-1$.

For $\Im z>0$ put
$$
 R(z)=F'(z)/F(z),\qquad C(z)=\int\frac{W(x)}{x-z}\,dx,\quad S(z)=J/z+C(z),\quad U(z)=z^2S(z).
$$
Vary $F$ by $h_z(x)=x(F'(x)-R(z)F(x))/(x-z)$ and by $i h_z$. Both have a removable pole, vanish at zero and preserve type. They have finite weighted power integral. For $p\le1$ the estimate $||1+u|^p-1|\le C_p|u|$ follows by splitting at $|u|=1/2$. Thus the difference quotients are dominated by $C_z|x|^\alpha(|V'|+V)$ using real values of $F,F'$ on the line. For $p>1$ one can add $C_p|x|^\alpha |h_z|^p$. The two real variations give
$$
 0=\int\frac{x}{x-z}\left(|x|^\alpha V'(x)-pR(z) W(x)\right)\,dx .
$$
Integrate by parts, using $x|x|^\alpha\to0$ at zero and a smooth cutoff at large radius, where the error tends to zero by integrability of $W$. This gives $z C'-\alpha C=pR z S$, or
$$
 S'-(pR+(m-1)/z)S=-mJ/z^2,\qquad
 \Im U(z)=(\Im z)\int\frac{x^2 W(x)}{|x-z|^2}\,dx>0 .
$$
The second identity follows directly by combining the kernels before taking imaginary parts. Let $g=\log F$ on the upper half-plane, with limit zero at the origin. With arguments of $U,z$ in $(0,\pi)$ put
$$
 \omega=\frac{m\pi}2+i\log\pi-i\big(\log U-(m+1)\log z-pg\big)=\xi+i\eta .
$$
Then $\omega'=imJ/U$ has positive real part. Integrating over segments in the half-plane proves univalence.

## The upper end and both real tails

Let $P=\pi p$. Locally uniformly in the upper half-plane as $Y\to\infty$,
$$
 R(Yz)\to-i\pi,\qquad U(Yz)\to imJ/P,\qquad \omega'(Yz)\to P .
$$
For the first limit choose an integer $l\ge\max(0,-\alpha/p)$. The strip estimate shows that
$$
 A+(\pi+k\epsilon)\Im z-\log|F(z)/(z+i)^l|
$$
is positive harmonic for sufficiently large $A$. In the Herglotz representation, evaluate at $Yz$ and divide by $Y$. The Poisson part tends locally uniformly to zero by domination of the rescaled kernel by $C_K/(1+t^2)$ for $z$ in a compact set $K$. Only the linear term survives. Thus $Y^{-1}\log|F(Yz)|\to\sigma\Im z$ with $\sigma\le\pi$ by arbitrariness of $\epsilon$. Discarding the nonnegative Poisson part gives $|F(z)|\le C|z+i|^l e^{\sigma\Im z}$. Real symmetry and exact type force $\sigma=\pi$. Interior convergence of harmonic derivatives gives the stated limit for $R$. Dominated convergence gives $Y^2S'(Yz)\to0$, since the two leading kernels cancel. The differential identity gives the other two limits. In particular $g(iY)/Y\to\pi$ and $\omega((s+i)Y)=P(s+i)Y+o(Y)$ uniformly for bounded real $s$, by integration of the derivatives.

Both real rays contain infinitely many roots. Indeed
$$
 -\Im R(x+iy)=\sum_a\frac{y}{(x-a)^2+y^2}
$$
by the real Hadamard product. If only finitely many roots were positive, compare $x=Y$ and $x=0$ at $y=Y$. Positive roots contribute $o(1)$. For $a\le0$ the ratio of the first contribution to the second is $(a^2+Y^2)/((Y-a)^2+Y^2)<1$. Jensen's count $O(1+T)$ in radius $T$ bounds the second sum over $|a|>LY$ by $O(1/L)$ by dyadic subdivision. Choose fixed $L$ making it smaller than $\pi/4$. For $-LY\le a\le0$ the ratio is bounded by a fixed number below one. This contradicts the common limit $\pi$. Reflect for the other ray. On every horizontal line integration of $-\Im R$ now makes $-\Im g$ range from negative to positive infinity. Indeed each positive root contributes at least $\pi/2$ on the right ray and each negative root does likewise to the left. The other arguments in $\xi$ are bounded, so $\xi$ has the same range.

## Boundary identification

Write $c_n=(m+1)\pi/2+nP$ for $n\ge0$, and $b=\min(P/2,\pi/2)$. We show that $\omega$ maps the upper half-plane onto a symmetric domain with every vertical section extending to positive infinity. Its finite lower boundary on the positive side is
$$
 \begin{aligned}
 \xi&=c_n+r,\qquad \eta=\log\cos r,\\
 -\pi/2&<r\le b\quad(n=0),\qquad
 -b\le r\le b\quad(n\ge1),
 \end{aligned}
$$
excluding endpoints with zero cosine. Reflect this graph in $\xi=0$ for the negative side. All remaining vertical lines have lower end at negative infinity.

On the positive real interval after $n$ zeros, $\Im g=-n\pi$ and $\Im S=\pi W$ from above by local Holder continuity away from zero. In the open interval this gives
$$
 -\pi/2<r=\xi-c_n<\pi/2,\qquad
 \eta=\log\cos r,\qquad
 \Re S=-\pi W\tan r,\qquad
 \frac{d\xi}{dx}=\frac{mJ\pi x^2 W}{|U|^2}>0 .
$$
On the negative ray the sign of $\Im g$ reverses and $\arg z=\pi$, giving the reflected arcs without any assumption of evenness. To locate their ends put $L=S/(z^{m-1}e^{pg})$, so $L'=-mJ/(z^{m+1}e^{pg})$. At a simple root $a$, $L'$ is a nonzero constant times $(z-a)^{-p}(1+O(z-a))$ on the upper side. If $p<1$ then $L$ has a continuous nonzero limit since $|L|\ge\pi$ on the arcs. A continuous logarithm therefore joins the neighboring arcs. Equal heights and spacing $P$ force $r=P/2$ on the left and $-P/2$ on the right of each positive root. For $p=1$ there is a logarithm and for $p>1$ a nonzero leading multiple of $(z-a)^{1-p}$. In either case $\eta\to-\infty$, so the monotone open arcs terminate at the corresponding angles $\pm\pi/2$.

At zero $z C(z)=o(1)$ uniformly from above. To see this put $r_0=|z|$ and rescale $|x|\le2r_0$ by $x=r_0t$. The result after multiplication by $z$ is $O(r_0^m)$. For a nearly real direction subtract the density at $\Re z/r_0$ locally near $1$ or $-1$ and integrate the constant explicitly. The rescaled remainder there has a uniform derivative bound. The rest contributes $O(r_0\int_{2r_0}^1 t^{m-2}\,dt+r_0)=o(1)$. Hence
$$
 \omega(z)=m\pi/2-m\arg z+i(m\log|z|-\log(J/\pi))+o(1).
$$
The central downward channel thus has width $m\pi$.

For any fixed $\xi$ and $y>0$ there is a unique $x(y)$ with real image coordinate $\xi$ by strict monotonicity and the horizontal range above. Along it $d\eta/dy=|\omega'|^2/\Re\omega'>0$. The scaled limit gives $x(y)=o(y)$ at infinity and $\eta\to+\infty$. As $y\downarrow0$, bracket $x(y)$ by real points on the open arcs with real image coordinates to either side. This forces convergence to the specified arc point, corner, common root of the adjacent intervals or origin. The local expansions then give exactly the claimed lower ends. The same conclusions for bounded varying real image coordinates follow by subsequences and bracketing. In particular bounded $\xi$ at bounded height $y$ requires bounded $x$: integrate the contributions of any fixed finite set of roots in the formula for $-\Im R$ and use bounded $\Im g(iy)$ for bounded $y$. Arbitrarily many such contributions have a uniform positive lower bound once $|x|$ is large.

## Uniqueness and the symmetry axis

For two minimizers the composition $\omega_1^{-1}\circ\omega_2$ is an upper half-plane automorphism. It fixes zero since $iy$ for $y\downarrow0$ maps down the center of the central channel. It fixes infinity since the image of $iY$ for $Y\to\infty$ has height tending to positive infinity and none of the finite boundary limits has that behavior. Thus it is a positive dilation and the common leading derivative $P$ forces the factor to be one. The derivative identity gives $U_1=U_2$, so their boundary imaginary parts give equal moduli of the minimizers on the line. Reality and normalization imply equality near zero and hence everywhere. Reflection $F(-z)$ now gives evenness. The imaginary axis maps to $\xi=0$ and the first quadrant maps to the positive half of the domain. In particular
$$
 F(z)=\prod_{j\ge1}(1-z^2/\tau_j^2)
$$
with positive zeros in increasing order, by Hadamard factorization and evenness.

## Additional arguments and certificates

### [A242](../../articles/PC-ESP-01-A242/paper.md)

### Ruling out a flat interval

For clarity we give the interior analyticity argument needed here without invoking an endpoint continuation theorem. The estimates in the section on amplitude on the distant half-plane give, outside a large disk in the first quadrant,
$$
 q(z)=\frac{F(z)e^{i\theta(z)}}{2\cos\theta(z)},\qquad
 |q(z)|\le C|z|^{-s}e^{-\pi\Im z},\qquad
 2\Re q(x)=F(x)\quad(x\text{ real and large}).
$$
Zeros on the ray are removable and $\theta=\pi g-\pi s/2$ is real there. Starting at a sufficiently large fixed $R$, rotate $\int_R^\infty q(x)\cos(\xi x)\,dx$ to $R+i[0,\infty)$ for real $|\xi|<\pi$. The outer arc costs $O_\xi(L^{-s})$ at radius $L$ by integrating $L^{1-s}\exp(-(\pi-|\xi|)L\sin v)$ over a quarter circle. On the vertical ray the integral is holomorphic for $|\Re\xi|<\pi$ since $\Im\xi$ multiplies the fixed horizontal coordinate and the vertical decay is exponential on compact substrips. Thus the real part on real frequencies is real analytic. Adding the compact interval contribution proves interior real analyticity of $B$.

If $B$ agreed at two distinct points of $[0,\pi]$, monotonicity would make it constant on the intervening interval, then on the whole band by analyticity. Continuity at $\pi$ would make it identically zero, contradicting $F(0)=1$. This proves strict order and positivity.

## Attribution within the study

**A242 and A243.** Both articles deform strips to obtain the sinc mixture. Analyticity rules out a flat interval. Reversibility of the deformation gives a local measure estimate with constants depending on the interval.

## Related material

These articles in the same volume share arguments or background with this study.

- [A233 · A direct first variation and conformal uniqueness for power weights](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A233/paper.md)
