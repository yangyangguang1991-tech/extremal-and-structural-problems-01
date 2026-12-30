# All heights in a left neighborhood of exponent two

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A016

**Abstract.** We prove the real-axis bound at every height for $0\le p/(p-1)-2\le1.6\cdot10^{-8}$ with $p>1$. The normalized constant is strictly smaller at every positive height when $p<2$. The proof uses no fitted kernel or numerical quadrature. Its main inputs are a Fourier formula for the first variation at two and a dual correction with an error of order $a^2\tau^{8/5}$, where $a=\pi y$ and $\tau$ is the excess of the dual exponent over two.

## The point evaluation problem

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ whose restrictions to the real line are in $L^p$. Write $S(a)=\sinh(a)/a$ with $S(0)=1$, and put

$$
 K_p(y)=\frac1{S(\pi p y)}\sup_{0\ne F\in PW_\pi^p}
             \frac{|F(iy)|^p}{\int_{\mathbb R}|F|^p},
 \qquad \mathcal C_p=K_p(0).
$$

[Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57) asks whether $\sup_{y\ge0}K_p(y)$ is $\mathcal C_p$ for $0<p<2$ and $p/2$ for $p\ge2$. Their equation (9.2) gives $K_p(y)\to p/2$ at infinity. Their formulation corrects the earlier conjecture attributed to Korevaar. [Ortega-Cerda, Radchenko and Seip, p. 4](https://arxiv.org/pdf/2612.21879#page=4) report verifying Conjecture 9.3 for $p>2$ and some additional exponents. They do not list those additional exponents there. We make no claim of priority for the cases they report. At $p=2$ the Paley–Wiener reproducing kernel gives $K_2(y)=1$ identically.

## The two dual kernels

Write $a=\pi y$, $q=p/(p-1)=2+\tau$, $s=q-1$ and $\epsilon=2-p=\tau/s$. Assume $1<p\le2$. Put

$$
 G_a(x)=\operatorname{sinc}(\pi x+ia),\quad
 \operatorname{sinc}(z)=\sin(z)/z,\quad k=G_0,\quad
 M(q,a)=\int_{\mathbb R}|G_a|^q,\qquad m=M(2,a)=S(2a).
$$

Unmarked integrals on the line use $dx$. Boundedness implies $PW_\pi^p\subset PW_\pi^2$, so $\int f\overline{G_a}=f(iy)$ by band-limited reproduction. Let $F(0)=1$ minimize $J_0=\int|F|^p=1/\mathcal C_p$ in $PW_\pi^p$. A normal family argument and Fatou give existence, and taking the real part on the line by reflection gives a real minimizer. Translation gives $|F|\le1$ on the line. Define

$$
 A=|F|^{p-2}F/J_0,\qquad H=A-k .
$$

Take $A=0$ at zeros. Variations along $f-f(0)F$ and $i(f-f(0)F)$ give $\int f\overline A=f(0)$. Thus $G_a+H$ also represents evaluation at $iy$ and $\int|A|^q=\mathcal C_p^s$. Set

$$
 I(p)=\int|k|^p,\quad N(q)=I(p)^{-s},\quad
 B(q,a)=S(pa)^s,\qquad T(p,a)=\frac{\sinh(pa)}{2a}.
$$

Use $T(p,0)=p/2$. The test function $k$ gives $N\le\mathcal C_p^s$ and the Hilbert space bound gives $J_0\ge\int|F|^2\ge1$. For any representing kernel $g$ Hölder yields

$$
 \log\frac{\mathcal C_p}{K_p(y)}
 \ge\frac1s\log\frac{\mathcal C_p^s B(q,a)}{\int|g|^q}.
$$

We use $G_a$ at large heights. At small heights we use $G_a+H$ to obtain equality in the dual bound at zero.

## Exact derivative at the Hilbert exponent

Derivatives below are with respect to $q$ along $p=q/(q-1)$ unless indicated otherwise. Put

$$
 \mathcal R=\log M(q,a)-s\log T(p,a),\qquad
 \mathcal L=\log N+s\log(2/p).
$$

Thus $\mathcal L-\mathcal R=\log(NB/M)$ and both vanish at $q=2$. We show

$$
 \begin{aligned}
 \partial_q\mathcal R(2,a)&=\gamma-\tfrac12-D(4a),\\
 D(h)&=\int_0^h\frac{e^{h-v}-1}{e^h-1}g(v)\,dv,\qquad
 g(v)=\frac1{1-e^{-v}}-\frac1v-\frac12 ,
 \end{aligned}
$$

where $D(0)=0$ and $\gamma$ is Euler's constant.

For $a>0$ let $h=4a$, $r=e^{-2a}$, $\theta=e^{2\pi ix}$, $b=2iy/(x+iy)$ and $dP_y=y\,dx/(\pi(x^2+y^2))$. Then

$$
 |G_a|=\frac{e^a}{4a}|b|\,|1-r\theta|,\qquad
 \frac{|G_a|^2\,dx}{m}=\frac{|1-r\theta|^2}{1-r^2}\,dP_y .
$$

The measure on the right pushes forward by $\theta$ to normalized arc length. Indeed its moments follow from $\int\theta^n\,dP_y=r^{|n|}$. Therefore $\log|1-r\theta|$ has mean zero for the displayed measure. The map $\zeta=(x-iy)/(x+iy)$ sends $P_y$ to uniform circle measure, and $b=1-\zeta$. In particular $\int\log|b|\,dP_y=0$. The bounded analytic function $\Theta(\zeta)=r\exp(-h\zeta/(1-\zeta))=\sum c_j\zeta^j$ has boundary values $\theta$. Fourier pairing gives

$$
 \begin{aligned}
 \int\theta\log|b|\,dP_y
 &=-\tfrac12\sum_{j\ge1}c_j/j
   =-\tfrac12\int_0^1\frac{\Theta(u)-r}{u}\,du\\
 &=\frac r2\int_0^\infty\frac{1-e^{-hv}}{v(1+v)}\,dv
   =\frac r2 L(h),\\
 L(h)&=\int_0^\infty e^{-t}\log(1+h/t)\,dt .
 \end{aligned}
$$

The series converges absolutely by square summability. Substitute $v=u/(1-u)$ and use Tonelli on the Laplace difference formula for the logarithm. We obtain

$$
 \begin{aligned}
 \partial_q\log M(2,a)&=a-\log(4a)-L(h)/(e^h-1),\\
 \partial_q\mathcal R(2,a)&=-\log(1-e^{-h})+(h/2-L(h))/(e^h-1).
 \end{aligned}
$$

Multiply the second expression by $e^h-1$ and denote the result by $P(h)$. By parts $L(h)=\gamma+\log h+L'(h)$ with $L'(h)=\int_0^\infty e^{-t}/(t+h)\,dt$. Hence $P(0+)=0$, $P'(0+)=\gamma-1/2$ and $P''-P'=-g$. Solving this equation gives the asserted formula. Dominated convergence extends it to $a=0$, since the kernel is uniformly $O((1+|x|)^{-1})$ on bounded height ranges and the logarithmic derivative integrand is bounded by a constant times $|G_a|^{3/2}$ there. At zero it gives $I'(2)=\gamma-1$, so $N'(2)=\gamma-1$ and $\mathcal L'(2)=\gamma-1/2$.

## A uniform lower bound for the derivative gap

We have $D(h)\ge\min(h^2,1)/105$. For fixed $v>0$ the kernel increases in $h\ge v$ and $g(v)>0$, so it suffices to take $0<h\le1$. Write $u=v/2$. Since $\sinh t\le1.043t$ for $0\le t\le1/2$ by the series, and $u\cosh u-\sinh u\ge u^3/3$,

$$
 g(v)=\tfrac12(\coth u-1/u)\ge\frac{v}{12\cdot1.043}.
$$

Moreover

$$
 \frac{e^{h-v}-1}{e^h-1}
 =e^{-v/2}\frac{\sinh((h-v)/2)}{\sinh(h/2)}
 \ge\frac{(1-v/2)(1-v/h)}{1.043}.
$$

The integral of $v(1-v/2)(1-v/h)$ is $h^2/6-h^3/24\ge h^2/8$. Since $96(1.043)^2<105$ this proves the bound.

## Large heights and crude second derivative bounds

For estimates allow $0\le\tau\le1/100$, so $1.99\le p\le2$. From $|k(x)|\le\min(1,1/(\pi|x|))$ we have $1\le I(p)\le2$ and $\int|k|^{3/2}\le6/\pi$. The inequality $v^p|\log v|^j\le4v^{3/2}$ for $0<v\le1$, $j=1,2$, gives $|I'|,|I''|\le10$ in the argument $p$. Since $(\log N)''=-(\log I)''(p)/s^3$, we obtain

$$
 |(\log N)'|\le11,\quad |(\log N)''|\le110,\quad
 |N'|\le11,\quad |N''|\le231,\quad|\mathcal L''|\le120 .
$$

At $a\ge1/4$ substitute $t=\pi x/a$ to write

$$
 M(q,a)=\frac a\pi\left(\frac{e^a}{2a}\right)^q\int Z_a(t)^q\,dt,
 \qquad Z_a(t)=\frac{|1-e^{-2a}e^{2iat}|}{\sqrt{1+t^2}} .
$$

The numerator lies between $1/3$ and two. Thus $\int Z_a^q\ge1/100$ from $[-1,1]$. Also $\int Z_a^q\log^2 Z_a<150$ by $v^q\log^2v\le8v^{3/2}$ for $0<v\le2$ and $\int(1+t^2)^{-3/4}\,dt\le6$. The second derivative of $\log M$ is the variance of $\log Z_a$ under the normalized $q$th power, hence at most 15,000. The second derivative of $s\log T$ has magnitude $a^2/(s^3\sinh^2(pa))\le1$. For $0<\tau\le1.6\cdot10^{-8}$ Taylor's formula yields

$$
 \mathcal L-\mathcal R\ge\tau/105-2\cdot10^4\tau^2>0.
$$

This proves the large-height assertion.

## An error vanishing quadratically at zero height

Assume $0\le a\le1/4$. Write $w=(1+|x|)^{-1}$ and $b_*=\log(4/(w|\sin\pi x|))$. The integral formula $G_a=\tfrac12\int_{-1}^1e^{iu(\pi x+ia)}\,du$ on $|x|\le1$ and differentiation of the sine quotient elsewhere give

$$
 |\partial_a^jG_a|\le3w\quad(j=0,1,2),\qquad
 |G_a|\ge w|\sin\pi x|/4 .
$$

Thus $|\log|G_a||\le b_*$ almost everywhere. We have

$$
 \int w^2=2,\quad\int w^2 b_*^2<50,\qquad
 \int w^2|\sin\pi x|^{-6/7}<24 .
$$

Split into unit intervals, use $\sin\pi t\ge2\min(t,1-t)$ on $[0,1]$ and sum the majorants with $\sum n^{-2}=\pi^2/6$. For the middle estimate bound the square by three times the sum of squares. The respective integrals of these squares are bounded by $2\log^2 4$, $4$ and $4\pi^2/6$.

Set $U=N(B-1)-(M(q,a)-M(q,0))$. At $q=2$ it vanishes and its derivative is $mD(4a)\ge16a^2/105$, since $N-M(q,0)$ has zero derivative there. We claim $|\partial_q^2 U|\le2\cdot10^4 a^2$.

For $B$ allow $q$ in a complex disk of radius $1/4$ about the real argument. Then $|p|\le7/3$, $|pa|<0.584$ and $|S(pa)-1|\le|pa|^2/5$ by the series. The logarithm near one and $|s|\le1.26$ give $|B-1|\le2a^2$. Cauchy's estimates bound the first two derivatives by $8a^2,64a^2$. This gives $|\partial_q^2(N(B-1))|\le702a^2$.

For the remaining difference let $\phi_q(z)=|z|^q\log^2|z|$ on the complex plane viewed as a real vector space. On $0<|z|\le4$, direct radial differentiation yields

$$
 |\nabla\phi_q|\le20|z|(1+\log^2|z|),\qquad
 \|\nabla^2\phi_q\|\le50(1+\log^2|z|).
$$

The two eigenvalues are the second radial derivative and the first divided by radius. Thus $|\partial_a^2\phi_q(G_a)|\le630 w^2(1+b_*^2)$ away from integer $x$. Evenness of the modulus eliminates the first derivative at zero height. Integrating the Taylor bound gives $|\partial_q^2(M(q,a)-M(q,0))|\le315\cdot52a^2$, proving the claim.

## The size of the dual correction

For $R\ge2$ test the real extremal inequality with $F((1-\delta)x)k(\delta x)$, $\delta=1/R$. Changing variables shows that the integral of $|F|^p(1-|k(\delta x/(1-\delta))|^p)$ is at most $\delta J_0$. Therefore

$$
 \int_{|x|>R}|F|^p\le\frac{J_0}{R(1-\pi^{-p})}\le3/R .
$$

It follows that $\int|F|^{3p/4}<12$. Use four on $[-2,2]$ and sum $(2R)^{1/4}(3/R)^{3/4}$ on the dyadic shells beginning at $R=2$. Thus $A\in L^2$. The correction $H$ annihilates $PW_\pi^p$, which contains the dense subset of $PW_\pi^2$ with smooth spectra supported in the open band. Hence $H\perp PW_\pi^2$ and

$$
 \begin{aligned}
 \|H\|_2^2&\le\|A-F/J_0\|_2^2\\
 &\le(2-p)^2\int |F|^{2p-2}\log^2|F|
 \le 3(2-p)^2\int |F|^{3p/4}\le36\tau^2.
 \end{aligned}
$$

Here $5p/4-2>0.48$ and $v^{0.48}\log^2v<3$ on $0<v\le1$. Also $|H|\le2$. Orthogonality implies that adding $H$ to $G_a$ and to $k$ leaves the difference of their squared norms unchanged.

## A fractional power in the correction error

Use $\Psi_\tau(z)=|z|^{2+\tau}-|z|^2$ with $0<\tau\le1/100$. For $0<|z|\le3$, $|h|\le2$, $|z+h|\le4$ we have

$$
 \begin{aligned}
 \nabla^2\Psi_\tau(z+h)-\nabla^2\Psi_\tau(z)
 &\preceq20\tau(|h|/|z|)^{3/5}I_2,\\
 |\nabla\Psi_\tau(z+h)-\nabla\Psi_\tau(z)|
 &\le50\tau |h|^{3/5}.
 \end{aligned}
$$

The first comparison is one-sided in the order on real quadratic forms. For nonzero $z$ and the orthogonal projection $P_z$ onto its real span the Hessian is $(2+\tau)|z|^\tau(I_2+\tau P_z)-2I_2$. Put $r=|h|/|z|$. The positive part of $|z+h|^\tau-|z|^\tau$ is at most $2\tau\log(1+r)\le2\tau r^{3/5}$. For $r\ge1$ use $\log(1+r)\le\sqrt r$ by differentiation. Since $\|P_{z+h}-P_z\|\le2\min(1,r)$, substitution proves the first bound. At $z+h=0$ use the Hessian $-2I_2$ directly.

For the second bound the Hessian norm at $0<|v|\le4$ is at most $10\tau(1+\log^-|v|)$, where $\log^-t=\max(0,-\log t)$. Integrate along the segment. If $h\ne0$, projection onto its direction gives $|z+u h|\ge|h||u-u_0|$ for some real $u_0$. Hence $\int_0^1\log^-|z+u h|\,du\le\log^-|h|+2$. Use $|h|(3+\log^-|h|)\le5|h|^{3/5}$ up to radius two.

The increment beyond the uncorrected difference is

$$
 \mathcal E=\int (|G_a+H|^q-|k+H|^q)-(M(q,a)-M(q,0)).
$$

By orthogonality all four powers can be replaced by $\Psi_\tau$. At almost every fixed $x$ expand $\Psi_\tau(G_a+H)-\Psi_\tau(G_a)$ in $a$ about zero. The first derivative vanishes by conjugation and reality of $H$. The second derivative is bounded above by

$$
 180\tau w^2(|H|/|G_a|)^{3/5}+150\tau w|H|^{3/5}.
$$

The bounds apply since $|G_a|\le e^{1/4}$. By Hölder with exponents $10/3$ and $10/7$,

$$
 \begin{aligned}
 \int w^2 (|H|/|G_a|)^{3/5}
 &\le4^{3/5}\|H\|_2^{3/5}
    \left(\int w^2|\sin\pi x|^{-6/7}\right)^{7/10}
 \le22\|H\|_2^{3/5},\\
 \int w|H|^{3/5}&\le(14/3)^{7/10}\|H\|_2^{3/5}\le3\|H\|_2^{3/5}.
 \end{aligned}
$$

Integrate the pointwise upper bound in Taylor's formula. We obtain

$$
 \mathcal E\le\tfrac12 a^2\tau (180\cdot22+150\cdot3)(6\tau)^{3/5}
             \le6500 a^2\tau^{8/5}.
$$

Together with the uncorrected estimate this gives, for $0<a\le1/4$ and $0<\tau\le1.6\cdot10^{-8}$,

$$
 U-\mathcal E\ge a^2\tau(16/105-10^4\tau-6500\tau^{3/5})>0 .
$$

The endpoint sign follows by raising the positive terms to fifth powers. Thus $\|G_a+H\|_q^q-\|A\|_q^q<N(B-1)\le\|A\|_q^q(B-1)$. The dual bound completes the proof, with equality at zero height or at exponent two.

## Relation to the certified integral estimates

The theorem gives $K_p(y)<\mathcal C_p$ for $y>0$ and $2-1/(62500001)\le p<2$. It supplies an analytic argument in a narrow interval and the derivative identity used in [companion note PC-ESP-01-A007](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A007/paper.md). That study gives a wider interval by using four integral enclosures and a more precise correction estimate. The separate enclosure argument is in [companion note PC-ESP-01-A024](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A024/paper.md). Neither result treats all exponents below two.
