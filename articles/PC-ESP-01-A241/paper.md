# A linear lower bound for spectral decrease by rotation about a shifted point

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A241

Let $F(0)=1$ minimize $J=\int |x|^\alpha|F(x)|^p\,dx$ among entire functions of type at most $\pi$. Let $B=\widehat F$ for the Fourier kernel $e^{-ix\xi}$. We prove a lower bound for the strict decrease of the spectrum under
$$
 m=1+\alpha>0,\qquad p\ge1,\qquad 1<s=(m+1)/p\le2 .
$$
Writing $d=(s-1)/2$, we obtain $-B'(\xi)\ge(4\xi/\pi)\int_0^d x^2 F(x)\,dx>0$ on $0<\xi<\pi$. In particular this applies to $\alpha=0$, $1\le p<2$. The rotation starts at the shifted point $d$. The proof uses the geometry of [companion note PC-ESP-01-A245](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A245/paper.md) and the inverse coordinate of [companion note PC-ESP-01-A239](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A239/paper.md), included below. Compare [companion note PC-ESP-01-A240](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A240/paper.md) for a different range with signs of higher derivatives.

[Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.14](https://arxiv.org/pdf/2210.13922#page=60) ask about positivity and monotonicity on the full band. [Bondarenko, Ortega-Cerda and Seip](https://arxiv.org/pdf/2610.19132#page=2) announce positivity in their range. [Ortega-Cerda, Radchenko and Seip, Theorem 1.3 and the discussion that follows](https://arxiv.org/pdf/2612.21879#page=3) prove analytic continuation after removal of the edge powers, give a positive hyperbolic cosine representation with absolute monotonicity for unweighted $p>2$, and announce positivity and monotonicity below 2. We do not claim priority for any of these statements.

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

## A line on which the inverse is controlled

Let $T=X^{-1}$. By the graph description $T$ exists on and to the right of $\Re z=d$. Also $\Re X(t)\ge\Re t$ on the right half-plane. Indeed the positive harmonic representation there consists of a positive Poisson integral and a nonnegative linear term. Along the positive real axis the Poisson part divided by the coordinate tends to zero by dominated convergence against harmonic measure at one. The linear coefficient is therefore one. Hence
$$
 z=d+iy,\qquad y>0,\qquad t=T(z)
 \quad\Longrightarrow\quad 0<\Re t\le d\le1/2 .
$$
For the shifted model write
$$
 U_0(t)=\int_0^1\pi\cot(\pi(x-t))|\sin\pi x|^p\,dx .
$$
The identities $w_p(X(t))=w_0(t)$, $w_p'=imJ/U$ and $w_0'=ip\pi^2 I_p/U_0$ give $U(X)=mJX'U_0/(p\pi^2 I_p)$. Comparing the exponentials of $i$ times the two maps now gives
$$
 F(X(t))=\rho\sin(\pi t)X'(t)^{1/p} X(t)^{-s},\qquad
 \rho^p=mJ/(p\pi^2 I_p).
$$
Indeed on $0<t<1$ the positive real factors fix the powers and one continues from there. In this identity $s=(m+1)/p$.

Set $\theta=\arg z$ and $\delta=-\arg X'(t)$. We claim $0\le\delta\le\pi/2-\theta$. The lower bound is the argument estimate in the appendix. For the other bound, $\arg U(z)>\theta$ as proved for the graph, using the same formula throughout the quadrant. For $t=u+iv$ with $0<u\le1/2$, $\Re U_0(t)\ge0$. Pair $u+h$ and $u-h$ in the periodic integral. For $0<h<1/2$ the cotangent has positive real part at the first point and the opposite real part at the second. The difference of the squared sine weights before raising to $p/2$ is $\sin(2\pi u)\sin(2\pi h)\ge0$. Thus $\arg U_0\le\pi/2$. The formula $\arg X'=\arg U-\arg U_0$ gives the result, with no multiple of $2\pi$ since the difference lies in $(-\pi,\pi)$.

## Rotation with a positive remainder

For large $z$ in the closed first quadrant with $\Re z\ge d$, the inverse estimate below gives $T(z)=g(z)-d=z-d+O(1/|z|)$. The derivative of $g$ is $1+O(1/|z|)$ by Cauchy estimates since the analytic estimate extends across the imaginary tails. Thus $X'(T(z))=1+O(1/|z|)$ there. For $0<\xi<\pi$ rotate the integral from the real half-line starting at $d$ to the vertical half-line with the same endpoint. We obtain
$$
 \begin{aligned}
 \int_d^\infty xF(x)\sin(\xi x)\,dx
 &=\rho\Im\int_d^\infty e^{i\pi T(x)}x^{1-s} X'(T(x))^{1/p}\sin(\xi x)\,dx\\
 &=\rho\int_0^\infty
 \Re\left(e^{i\pi t}z^{1-s}X'(t)^{1/p}\sin(\xi z)\right)\,dy .
 \end{aligned}
$$
Here the quarter circle of radius $R$ centered at $d$ costs at most $C R^{2-s}\int_0^{\pi/2} e^{-(\pi-\xi)R\sin v}\,dv=O_\xi(R^{1-s})$, tending to zero locally uniformly in the band. The Gamma bound gives $F\in L^1$. Uniform convergence of the differentiated truncated integrals therefore proves
$$
 -B'(\xi)/2=\int_0^\infty x F(x)\sin(\xi x)\,dx.
$$
As $0<\xi d<\pi/2$, the argument $\arctan(\cot(\xi d)\tanh(\xi y))$ of $\sin(\xi z)$ lies between 0 and $\theta$ by the elementary tangent inequalities. The rotated expression inside the real part has argument
$$
 \Phi=\pi\Re t-(s-1)\theta-\delta/p+\arg\sin(\xi z).
$$
The two estimates are
$$
 \Phi\le\pi d+(2-s)\theta\le\pi/2,\qquad
 \Phi>-(s-1)\theta-(\pi/2-\theta)/p\ge-\pi/2 ,
$$
since $1<s\le2$ and $p\ge1$. The rotated contribution is nonnegative. On the remaining interval $0<x<d$ we have $F(x)>0$ since $\tau_1=X(1)\ge1$, and $\sin(\xi x)>0$. More precisely,
$$
 -B'(\xi)\ge 2\int_0^d xF(x)\sin(\xi x)\,dx
 \ge\frac{4\xi}{\pi}\int_0^d x^2 F(x)\,dx>0 .
$$
The last inequality uses $\sin u\ge2u/\pi$ up to $\pi/2$. Continuity and compact support give $B(\pi)=0$, so evenness gives positivity throughout the open band. This argument does not extend the sign assertion to all higher derivatives.

## The inverse zero coordinate near infinity

The appendix constructs $Y(z)=X_p(z-c)$ with $Y(c_n)=\tau_n$. We need the inverse $g=Y^{-1}$ on the distant closed right half-plane. The construction extends $Y$ across the imaginary tails to a fixed strip $\Re z>-3$ at large height in modulus by using the full inverse of the actual map. There the derivative tends to 1 on bounded real-coordinate ranges. In the notation of the appendix $r(y)=\Re Y(iy)$ and its first derivative are exponentially small. For the derivative, at $w_p^0(-c+iy)$ subtract the point on the axis $u=l$ at the same height. The horizontal difference and its derivative are $O(e^{-2\pi y})$ by the periodic series. The inverse has bounded first two derivatives there by the derivative limit and interior estimates. Its real part on the axis is zero.

We have $Y(z)=z+O(1/|z|)$ uniformly on this right half-plane near infinity. Indeed the Laurent remainder in the appendix is $O(1/|z|)$. For the Cauchy integral $C_0$ the same estimate follows immediately when $\Re z\ge|z|/2$. Otherwise put $y=\Im z$. On $|t|\le|y|/2$ the kernel is $O(1/|y|)$. On $|t-y|\le1$ subtract $r(y)$, using the derivative estimate and the uniformly bounded integral of the constant kernel over the symmetric interval. The rest is exponentially small. The bound extends to $-2\le\Re z\le0$ at large height by reflection of the Laurent remainder and continuation of the integral. More explicitly, $Y(z)-z$ on the left equals $-\overline{Y(-\bar z)+\bar z}$ plus the analytic extension of $2r(\Im z)$ from the axis. The latter means the function $2r(-iz)$, which is exponentially small in this fixed strip. To verify that extension use $Y(z)+\overline{Y(-\bar z)}$ and the periodic expansion for both arguments. Their two model images are reflections in $u=l$ up to $O(e^{-2\pi|\Im z|})$ and the full inverse respects this reflection.

Rouche's theorem on the unit circle about each distant point gives a unique nearby inverse $g(z)=z+O(1/|z|)$, with the local inverses agreeing since the solutions are within $o(1)$ of their centers. We have $g(\tau_n)=c_n$. Write $g(iy)=\delta(y)+iV(y)$, so $V(y)=y+O(1/y)$. The equation $\Re Y(\delta+iV)=0$ and the derivative limit on the horizontal segment give, with $\beta=2p/(p+2)$,
$$
 \delta(y)=-\frac{\beta}{2\pi}e^{-2\pi y}\big(\sin(\pi s)+o(1)\big),\qquad y\to+\infty .
$$
For integral $s$ it vanishes identically on the far ray since $r$ does. The sign here corresponds to the inverse map.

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
