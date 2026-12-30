# A quantitative imaginary-axis bound near exponent two

Yang-Guang Yang  /  [PC-ESP-01-A007](README.md)  /  [ORCID](https://orcid.org/0000-0001-9236-7544)


## Abstract

For $1.99\le p<2$ we give a quantitative bound at every height for point evaluation in the Paley-Wiener space of type $\pi$. The normalized evaluation norm has a strict deficit from its value on the real axis at every positive height. The proof uses a dual kernel that is exact at the origin, separates real and imaginary perturbations, and reduces the numerical part to four weighted sinc integrals. An appendix gives two interval computations of those integrals.

## 1. Statement and scope

Write $S(u)=\sinh(u)/u$ and $\operatorname{sinc}u=\sin(u)/u$, both continued at zero. For $y\ge0$ put $a=\pi y$ and define

$$
 K_p(y)=\frac{1}{S(pa)}
 \sup_{0\ne f\in PW_\pi^p}\frac{|f(iy)|^p}{\int_{\mathbb R}|f(x)|^p\,dx},
 \qquad C_p=K_p(0).
$$

Here $PW_\pi^p$ consists of entire functions of exponential type at most $\pi$ whose restrictions to the real line belong to $L^p$.

**Theorem.** If $1.99\le p<2$, then

$$
 \log(C_p/K_p(y))\ge 0.02(2-p)\min(a^2,1).
 \tag{1}
$$

At $p=2$ the normalized evaluation norm is constant. For $p<2$ the result compares any height with zero. It leaves the comparison between positive heights undecided.

This concerns the revised conjecture of Brevig, Chirre, Ortega-Cerdà and Seip [1, Conjecture 9.3]. Ortega-Cerdà, Radchenko and Seip [2, p. 4] report verification for $p>2$ and some other values. The announcement leaves those other exponents unspecified, so overlap is possible. We make no claim of priority. All decimal bounds below are rational.

## 2. Dual kernels

Put $q=p/(p-1)=2+\tau$, $s=q-1$ and $\epsilon=2-p=\tau/s$. Thus $0<\tau\le1/99$ and $\epsilon\le0.01$. Use

$$
 G_a(x)=\operatorname{sinc}(\pi x+ia),\qquad k=G_0,\qquad L=-\log|k|.
$$

All unmarked integrals use $dx$ on the real line. Boundedness of bandlimited functions gives the inclusion in $PW_\pi^2$. The Fourier representation gives $f(iy)=\int f\overline{G_a}$ and $m=\int|G_a|^2=S(2a)$.

Take a real minimizer $F$ with $F(0)=1$, as in [1]. Write $J_0=\int|F|^p=1/C_p$. Reflection and averaging allow the real choice. Translation gives $|F|\le1$, hence $J_0\ge\int|F|^2\ge1$. Set

$$
 A=|F|^{p-2}F/J_0,\qquad H=A-k .
$$

Set $A=0$ at zeros. First variation along $f-f(0)F$ and its multiple by $i$ gives $\int f\overline A=f(0)$. Thus $G_a+H$ also represents evaluation at $iy$, and $\int|A|^q=C_p^s$.

Define

$$
 I(p)=\int|k|^p,\quad N=I(p)^{-s},\quad B=S(pa)^s,\quad M(q,a)=\int|G_a|^q.
$$

The trial function $k$ gives $N\le C_p^s$. Any representing kernel $g$ gives, by Hölder's inequality,

$$
 \log(C_p/K_p(y))\ge s^{-1}\log\left(\frac{C_p^s B}{\int|g|^q}\right).
 \tag{2}
$$

For $a\ge0.4$ we will use $G_a$. For smaller $a$ we will use $G_a+H$ and retain the exact norm of $A$ in the constant term.

## 3. First variation

Differentiate in $q$ with $p=q/(q-1)$. Put $T=\sinh(pa)/(2a)$, with value $p/2$ at zero, and let

$$
 \mathcal L=\log N+s\log(2/p),\qquad \mathcal R=\log M-s\log T.
$$

Their difference is $\log(NB/M)$. We claim that

$$
 \mathcal R'(2,a)=\gamma-\tfrac12-D(4a),\qquad
 D(h)=\int_0^h\frac{e^{h-v}-1}{e^h-1}
   \left(\frac1{1-e^{-v}}-\frac1v-\frac12\right)\,dv .
 \tag{3}
$$

Take $D(0)=0$ and let $\gamma$ denote Euler's constant. For $a>0$ set $h=4a$, $r=e^{-2a}$, $\theta=e^{2\pi ix}$, $b=2iy/(x+iy)$ and $dP_y=y\,dx/(\pi(x^2+y^2))$. Direct calculation gives

$$
 |G_a|=\frac{e^a}{4a}|b|\,|1-r\theta|,\qquad
 d\mu_2=\frac{|G_a|^2\,dx}{m}=\frac{|1-r\theta|^2}{1-r^2}\,dP_y .
$$

The $\theta^j$ moments under $P_y$ are $r^{|j|}$. The density above therefore makes $\theta$ uniform under $\mu_2$. Under $P_y$ the variable $\zeta=1-b$ is uniform on the circle. The boundary values of $\Theta(\zeta)=r\exp(-h\zeta/(1-\zeta))$ equal $\theta$. Pairing its Taylor coefficients with the Fourier series of $\log|1-\zeta|$ gives

$$
 \int\theta\log|b|\,dP_y
 =-\tfrac12\int_0^1\frac{\Theta(v)-r}{v}\,dv
 =\frac r2\int_0^\infty\frac{1-e^{-hu}}{u(1+u)}\,du
 =\frac r2 Q(h),
$$

where $Q(h)=\int_0^\infty e^{-t}\log(1+h/t)\,dt$. The coefficient pairing converges absolutely by Cauchy-Schwarz. The integral substitution is $u=v/(1-v)$, and the last identity follows by integrating $(1-e^{-hu})e^{-tu}/u$ first in $u$. Both $\int\log|b|\,dP_y$ and $\int\log|1-r\theta|\,d\mu_2$ vanish.

Consequently $\partial_q\log M(2,a)=a-\log(4a)-Q(h)/(e^h-1)$. Differentiation of $s\log T$ yields

$$
 \mathcal R'(2,a)=-\log(1-e^{-h})+\frac{h/2-Q(h)}{e^h-1}.
$$

Let $Y$ be the right side multiplied by $e^h-1$. Integration by parts gives $Q=\gamma+\log h+Q'$. Differentiate to get $Y''-Y'=-g(h)$ where $g$ is the parenthesis in (3). Since $Q(0+)=0$, one obtains $Y(0+)=0$ and $Y'(0+)=\gamma-1/2$. Solving this equation gives (3). At zero height dominated convergence applies, for example by bounding small values of $u^2|\log u|$ by a multiple of $u^{3/2}$ and using uniform sinc decay. It follows that $I'(2)=\gamma-1$ and $\mathcal L'(2)=\gamma-1/2$.

The first kernel in (3) increases with $h$ at fixed $v$. After substituting $v=hu$, the ratio $(e^{h(1-u)}-1)/(e^h-1)$ decreases with $h$, by monotonicity of $x/(1-e^{-x})$. From the product for $\sinh$,

$$
 \frac{g(v)}v=2\sum_{j\ge1}\frac1{v^2+4\pi^2j^2}
 \ge \frac1{12}-\frac{v^2}{720}.
$$

Thus $D$ increases while $D(h)/h^2$ decreases. With $E_j(h)=\sum_{i\ge j} h^i/i!$, integrating the lower bound gives $D(1.6)\ge (E_3/12-E_5/120)/E_1>0.0223$ at that argument. Hence $D(4a)\ge0.139375a^2$ up to $a=0.4$ and $D(4a)\ge0.0223$ thereafter.

The first integral of Appendix A gives $0\le I''(u)<0.88$ on $[1.98,2]$. Using $\gamma>\sum_{j=1}^{100}1/j-\log101>0.57$ gives $|I'(p)|\le0.44$ and $1\le I(p)\le1.0044$. Thus

$$
 |(\log N)'|\le0.45,\qquad
 (\log N)''=-(\log I)''(p)/s^3\ge-0.88.
$$

In particular $|N'|\le0.45$ and $N''\ge-0.88$.

## 4. Heights with a at least 0.4

Set $d\mu_q=|G_a|^q dx/M(q,a)$. Differentiation gives

$$
 \mathcal R''=\operatorname{Var}_{\mu_q}\log|G_a|
          +\frac{a^2}{s^3\sinh^2(pa)},\qquad
 \mathcal L''=(\log N)''+\frac1{q^2s}.
$$

The last positive term dominates the fraction in $\mathcal R''$. For fixed positive height, $|G_a|$ is comparable to $(1+|x|)^{-1}$, justifying differentiation.

Now $r<0.45$. Put $Z=\log|b|+\log|1-r\theta|$. The mean square of the first term under $P_y$ is $\pi^2/12$, and that of the second under $\mu_2$ is $\sum_{j\ge1}r^{2j}/(2j^2)$ by the logarithmic Fourier series. Since $d\mu_2/dP_y\le29/11$,

$$
 \|Z\|_{L^2(\mu_2)}
 \le\sqrt{(29/11)\pi^2/12}+\sqrt{0.45^2/(2(1-0.45^2))}<1.83.
$$

Also $Z\le\log(2.9)<1.07$. The measure $\mu_q$ is proportional to $e^{\tau Z}\mu_2$. Jensen's inequality for its normalizing factor bounds the variance by $e^{(1.07+1.83)/99}(1.83)^2<1.031\cdot3.36$. Taylor expansion at $q=2$ now gives

$$
 \log(NB/M)\ge\tau\left(0.0223-\frac{0.88+1.031\cdot3.36}{198}\right)>0.00035\tau.
 \tag{4}
$$

We sharpen the second moment for $0.4\le a\le0.7$. The oscillatory term in the change of measure is useful here. Set $t=x/y$ and

$$
 f_0(t)=\frac{\log^2(2/\sqrt{1+t^2})}{1+t^2},\qquad
 J_0^*(a)=\int_{\mathbb R}\cos(2\pi x)\log^2|b|\,dP_y
 =\frac2\pi\int_0^\infty f_0(t)\cos(2at)\,dt .
$$

On $[0,\sqrt3]$ the weight decreases to zero. The primitive $\sin(2at)/(2a)$ is nonnegative there since $1.4\sqrt3<\pi$, so integration by parts gives a nonnegative contribution. On the rest of the ray write $w=\log(\sqrt{1+t^2}/2)$. The weight $w^2 e^{-2w}/4$ increases from zero to $1/(4e^2)$ at $w=1$ and then decreases to zero. Its total variation is $1/(2e^2)$. A second integration by parts now gives

$$
 J_0^*(a)\ge-\frac{1}{2\pi a e^2}>-0.055 .
$$

Expanding $|1-r\theta|^2$ gives

$$
 \int\log^2|b|\,d\mu_2
 =\frac{(1+r^2)\pi^2/12-2rJ_0^*(a)}{1-r^2}
 <1.304<(1.142)^2 .
$$

The other summand of $Z$ has norm below $0.357$. Thus $\|Z\|_{L^2(\mu_2)}<1.5$, and the same exponential tilt gives a variance bound $1.031\cdot 2.25$. It follows that $\log(NB/M)\ge\tau(D(4a)-c_*)$ with

$$
 c_*=\begin{cases}
 (0.88+1.031\cdot2.25)/198<0.0162,&0.4\le a\le0.7,\\
 (0.88+1.031\cdot3.36)/198<0.021941,&a>0.7 .
 \end{cases}
$$

For the endpoint comparisons rewrite the lower bound in Section 3 as

$$
 D(h)\ge \frac{3}{40}
 -\frac{(3/40)(h+h^2/2)-(h^3/6+h^4/24)/120}{e^h-1}.
$$

At $h=1.6,2,2.8$ the numerator in the fraction is positive. Replacing the denominator by $\sum_{j=1}^{12}h^j/j!$ gives lower bounds exceeding $0.02237$, $0.0306$ and $0.0457$, respectively. By monotonicity the values of $D(4a)-c_*$ on $[0.4,0.5]$, $[0.5,0.7]$ and $[0.7,\infty)$ exceed $0.00617$, $0.0144$ and $0.023759$. These exceed $0.02$ times $0.5^2$, $0.7^2$ and $1$, respectively. Thus throughout $a\ge0.4$,

$$
 \log(NB/M)\ge 0.02\tau\min(a^2,1).
$$

## 5. The uncorrected gap at small heights

Suppose $0<a\le0.4$. Define

$$
 W=N(B-1)-M(q,a)+M(q,0).
$$

At $q=2$ the value is zero and the derivative is $mD(4a)$ by (3). The subtracted term $N-M(q,0)$ also has derivative zero there.

Since $\log S$ is a log moment generating function, $(\log B)''=a^2(\log S)''(pa)/s^3\ge0$. Also, for $z=(pa/(\pi j))^2$, the derivative of each term $s\log(1+z)$ in the product expansion is $\log(1+z)-2z/(q(1+z))\ge0$. Thus $B''\ge0$ and $0\le B'\le B\log S(pa)$. Using $\log S(v)\le v^2/6$ gives

$$
 B\le1.12,\qquad B-1\le0.76a^2,\qquad B'\le0.75a^2 .
$$

For $u=|G_a|^2-k^2$ we have $0\le u\le a^2U$ by Appendix A and $\int u=m-1\le0.70a^2$ by the positive series at $2a=0.8$. Write

$$
 M(q,a)-M(q,0)=\int\int_0^{u(x)}\frac q2 w^\tau\,dv\,dx,
 \qquad w=\sqrt{k^2+v}.
$$

The second derivative of the integrand in $q$ is $w^\tau(\log w+(q/2)\log^2 w)$. Since $|k|\le w\le S(a)<1.027$, this is at most $1.006L^2$ for $w\le1$ and at most $0.03$ otherwise. Its absolute value is bounded by a constant times $1+L^2$. The second integral in Appendix A and the bound on $\int u$ justify differentiation. Hence

$$
 W''\ge-a^2(0.88\cdot0.76+2\cdot0.45\cdot0.75+1.006\cdot2.7+0.03\cdot0.70)\ge-4.1a^2.
$$

In particular

$$
 W\ge \tau a^2(0.139375-2.05\tau). \tag{5}
$$

## 6. Distance to the minimizing kernel

We prove $H\in L^2$, $H\perp PW_\pi^2$ and $\|H\|_2\le0.97\epsilon$. Set $P=|F|^p$ and $X=-\log P$. For $R_0\ge2$ the function $F((1-1/R_0)x)\operatorname{sinc}(\pi x/R_0)$ is admissible in the minimization at zero. Change variables in its integral to obtain

$$
 \int P(x)\big(1-|\operatorname{sinc}(\pi x/(R_0-1))|^p\big)\,dx\le J_0/R_0.
$$

This bounds the mass outside $[-R_0,R_0]$ by $J_0/(R_0(1-\pi^{-p}))$. For $v\ge10p$ put $R_0=e^{v/2}$. On the remaining interval use $P<e^{-v}$ wherever $X>v$. Since $J_0\le1.0044$ and $1-\pi^{-p}>0.88$, we get $\int_{X>v}P\,dx\le3.2e^{-v/2}$.

Let $\delta=\epsilon/p$ and $\rho=1/2-\delta\ge0.4949$. Integrate the derivative of $e^{\delta X}(X-10p)_+^2$ against these tail masses. Using $10p\rho\ge9.85$ gives

$$
 \big\||F|^{1-\epsilon}(-\log|F|-10)_+\big\|_2^2
 \le \frac{3.2}{p^2}e^{-10p\rho}
     \left(\frac2{\rho^2}+\frac{2\delta}{\rho^3}\right)<0.0004 .
$$

For $0<z\le1$ put $u=-\log z$, $m=\min(u,10)$ and $g(z)=ze^{\epsilon m}m$, with $g(0)=0$. Below $e^{-10}$ this is linear. Elsewhere its derivative has modulus $e^{\epsilon u}|(1-\epsilon)u-1|$. Thus the Lipschitz constant is at most $10e^{0.1}<11.1$. Since $g(z)\le z^{1-\epsilon}u$ and $2-2\epsilon\ge1.98$, its squared norm at $|k|$ is at most $0.88$. Set $D(z)=z^{1-\epsilon}(u-10)_+$ with $D(0)=0$. For $d=\|F-k\|_2$ we obtain

$$
 \|g(|F|)\|_2+\|D(|F|)\|_2
 \le\sqrt{0.88}+0.02+11.1d\le0.96+11.1d .
$$

Split $z(e^{\epsilon u}-1)$ at $ze^{\epsilon m}$. The two increments are at most $\epsilon D(z)$ and $\epsilon g(z)$ by the mean value theorem. Thus $\|J_0A-F\|_2\le\epsilon(0.96+11.1d)$. In particular $H\in L^2$. Inverse Fourier transforms of smooth functions supported compactly inside the frequency band are admissible tests and dense in $PW_\pi^2$. Since $A$ and $k$ represent the same evaluation on these tests, $H\perp PW_\pi^2$. Also $F-k\perp k$ by evaluation at zero. Orthogonal decomposition now yields

$$
 d^2+J_0^2\|H\|_2^2+(J_0-1)^2\le\epsilon^2(0.96+11.1d)^2.
$$

Completing the square in $d$ gives

$$
 \|H\|_2\le\frac{0.96\epsilon}{\sqrt{1-0.111^2}}<0.97\epsilon.
 \tag{6}
$$

## 7. Correcting the kernel

Write $R=\Re G_a-k$ and $I=\Im G_a$, reserving $I(p)$ for the earlier integral. We need an upper bound for

$$
 E=\int(|G_a+H|^q-|A|^q-|G_a|^q+|k|^q).
$$

Add $iI$ to $A$ and $k$ first, then add $R$. The imaginary increment gives

$$
 E_1=\frac q2\int\int_0^{I^2}
 \big((A^2+v)^{\tau/2}-(k^2+v)^{\tau/2}\big)\,dv\,dx .
$$

Where the difference is positive, use the mean value theorem for the exponential and $\sqrt{A^2+v}\le\sqrt{k^2+v}+|H|$. The larger power is at most $1.001$ since $|A|\le1$ and $|I|\le1.027a/2$. Hence

$$
 E_1\le\frac q2\,1.001\tau\int I^2\log(1+|H|/|k|).
$$

Use $\log(1+z)\le0.82\sqrt z$ for $z\ge0$. Indeed $0.82t-\log(1+t^2)$ needs checking only at zero and the larger root of $0.82(1+t^2)=2t$. This root lies between $1.91$ and $1.92$, and $\log(1+1.92^2)<0.82\cdot1.91$. Hölder's inequality with exponents $4/3,4$, the bound $|I|\le aJ$ and Appendix A give

$$
 E_1\le1.006\cdot1.001\cdot0.82\,\tau a^2 I_4^{3/4}\|H\|_2^{1/2}
 \le0.70\tau a^2\sqrt{0.97\tau}.
$$

For the real increment put $\Psi(z)=|z|^{2+\tau}-|z|^2$. The quadratic contribution vanishes because $2\int RH=0$ by (6) and $R\in PW_\pi^2$. Two integrations along the real direction give

$$
 E-E_1=\int RH\int_0^1\int_0^1
 \partial_{11}\Psi(k+wR+iI+vH)\,dv\,dw\,dx .
$$

The modulus of the argument is below $1.24$ because $k+vH$ is between $k$ and $A$, $|R|\le0.169a^2$ and $|I|\le1.027a/2$. The Hessian eigenvalues at $z\ne0$ are $q|z|^\tau-2$ and $q(q-1)|z|^\tau-2$. Thus

$$
 |\partial_{11}\Psi(z)|\le\tau(3.6+2\log^-|z|),\qquad
 \log^- t=\max(0,-\log t).
$$

For $|z|\le1$ use $1-|z|^\tau\le\tau\log^-|z|$. Otherwise use $(3+\tau+2\log1.24)1.24^\tau<3.6$.

For $z_0=k+wR+iI$ we have $|z_0|\ge e^{-0.04}|k|$. When $\pi|x|\le\pi/2$ the cosine integral gives $R\ge0$ and $k\ge0$. Otherwise

$$
 \Re z_0-\frac{wa}{\pi x}\Im z_0=(1-w+w\cosh a)k
$$

by taking the real part of $(\pi x+ia)G_a=\sin(\pi x+ia)$. Apply Cauchy-Schwarz and $\sqrt{1+(0.8/\pi)^2}\le e^{0.04}$. For almost all $x$, setting $b_0=|H/z_0|$ therefore gives

$$
 \int_0^1\log^-|z_0+vH|\,dv\le L+0.04+\int_0^1\log^-|1-b_0v|\,dv\le L+0.04+1.4 .
$$

The last integral is at most one for $b_0\le1$ and equals $2/b_0$ for $b_0\ge2$. In between it equals $1-u\log u/(1+u)$ with $u=b_0-1$, at most $1+1/e$. The averaged absolute Hessian entry is thus at most $\tau(6.7+2L)$. Since $|R|\le a^2 V$, Cauchy-Schwarz and Appendix A give

$$
 |E-E_1|\le\tau a^2\sqrt{6.5}\|H\|_2\le2.5\tau^2a^2 .
$$

These absolute estimates justify the integrations. Combining them with (5) gives

$$
 W-E\ge\tau a^2\big(0.139375-0.70\sqrt{0.97/99}-4.55/99\big)>0.023\tau a^2.
$$

As $B\ge1$ and $N\le C_p^s$, the difference $C_p^s B-\int|G_a+H|^q$ is at least $W-E$. Use $C_p^s B\le1.12$ in (2) to get a lower bound $(0.023/1.12)(2-p)a^2$ for the logarithmic deficit. In the other range use the oscillatory estimate and subdivision following (4) and the identity $\tau/s=2-p$. This proves (1), including equality of both sides at the origin.

## Appendix A. Four integral certificates

Use $t=\pi|x|$, $k(t)=\sin t/t$, $L=-\log|k|$. Primes on $k$ are derivatives in $t$. With continuous values for removable singularities define

$$
 U=\frac{1.055-k^2}{t^2+0.16},\qquad
 J=|k'|+\min(0.0068,0.054/t),\qquad
 V=|k/2+k'/t|+\min(0.00135,0.0135/t).
$$

The four bounds required in the argument are

$$
\begin{aligned}
 I_1&=\int |k|^{1.98}L^2\,dx<0.88,&
 I_2&=\int U L^2\,dx<2.7,\\
 I_3&=\int V^2(6.7+2L)^2\,dx<6.5,&
 I_4&=\int J^{8/3}|k|^{-2/3}\,dx<0.8 .
\end{aligned}
$$

**Pointwise estimates.** For $0<a\le0.4$,

$$
 \frac{|G_a|^2-k^2}{a^2}=\frac{S(a)^2-k^2}{t^2+a^2}.
$$

This is nonnegative and increasing in $a^2$ by the bound $1-k^2\le t^2/3$, the first two terms $1+a^2/3$ of $S(a)^2$ and positivity of the remaining coefficients. The bound on $1-k^2$ follows from $k\ge1-t^2/6$ for $t\le\sqrt3$ and is automatic otherwise. Evaluate at $0.4$ to get the majorant $U$.

Use $k=\int_0^1\cos(tv)\,dv$. The imaginary part divided by $a$ differs from the appropriately signed derivative by a sine integral with increasing weight $\sinh(av)/a-v\le0.027v^3$. Integration directly or by parts gives the two bounds on the error in $J$. For the real part, $R/a^2$ has leading term $-k''/2=k/2+k'/t$ and the increasing error weight $(\cosh(av)-1)/a^2-v^2/2\le0.00675v^4$. This proves $|I|\le aJ$ and $|R|\le a^2V$. The same integrals directly give $|I|\le1.027a/2$ and $|R|\le0.169a^2$.

**Cells at the singularities.** Work on the positive half-line and double. On each half of $[n,n+1]$ substitute $x=n+r^d/2$ or $x=n+1-r^d/2$ with $0\le r\le1$. Use $d=3$ or $6$ and split the resulting interval uniformly. Including the symmetry factor, the measure on each half is $d(r^d)$. Put $S_0(r)=\sin(\pi r^d/2)$, so that $|k|=S_0(r)/t$. For a cell $[l,h]$ let $T$ bound $t$ above and $J_+$ bound $J$ above. Since $S_0(r)/r^d$ decreases, the contribution to $I_4$ is at most

$$
 3(h^{d/3}-l^{d/3})\sqrt[3]{J_+^8\big(T h^d/S_0(h)\big)^2}.
$$

This holds also at $l=0$. For $l>0$ use $L\le\log T-\log S_0(l)$ except in the first half-period where direct monotonicity is better. When $l=0$ away from the origin, put $B_0=\log T-d\log h$. Since $S_0(r)\ge r^d$, change variables to $u=(r/h)^d$ to obtain, for $c,e\ge0$,

$$
 \int_0^h(c+eL)^2\,d(r^d)\le h^d\big((c+eB_0)^2+2e(c+eB_0)+2e^2\big)
 \le h^d(c+e(B_0+2))^2 .
$$

For $I_1$ take an upper bound $K\le1$ for $|k|$ and use $K^{1.98}=K^2\exp(\log(1/K)/50)$. The value at $r=h$ gives $\log(1/K)\le B_0$ in these cells.

**Directed bounds.** Use the sine and cosine ranges on $[0,\pi/2]$, reversing the cosine sign on the second half. The common sign $(-1)^n$ can be removed before using $k'=(\cos t-k)/t$. On the initial half-period use monotonicity of $|k'|$ and the bound $|k''|\le1/3$. The Python implementation estimates the derivative at the right endpoint by a quotient. The JavaScript implementation bounds it by $t/3-t^3/30+t^5/840$, increasing on this interval, from the sine series.

Both programs enclose $\pi$ by Machin's formula with alternating sums. Python uses 15 terms per trigonometric series and bounds the first omitted term and the argument error. JavaScript uses terms through degree 43, with 28 units allowed for argument, truncation and the separate integer divisions. Logarithms use powers of two to reduce to $1\le x\le2$ and the expansion for $v=(x-1)/(x+1)$,

$$
 0\le\log x-2\sum_{i=0}^{j-1}\frac{v^{2i+1}}{2i+1}\le3v^{2j+1}.
$$

From $n=8$ onwards tangent bounds for $\log(\pi x)$ are taken at $n$ or $n+1/2$. Upper bounds on the exponential use $1+u+u^2/2+u^3/3$ for $0\le u\le0.6$ or $1+u+3u^2/4$ for $0\le u\le1$, by bounding positive series tails. Integer cube roots are checked by cubing adjacent integers.

**Infinite tail.** For $n\ge N$ with $N=1024$ or $1280$, the bounds on $|k|,J,V,U$ are respectively $1/(\pi n),1.055/(\pi n),0.514/(\pi n),1.055/(\pi n)^2$. Write $B_n=\log(\pi(n+1))$. Since $|\sin\pi x|\ge2\operatorname{dist}(x,\mathbb Z)$, the period integral of $(c+eL)^2$ is bounded by $H(B_n)$ with $H(b)=(c+eb)^2+2e(c+eb)+2e^2$. Take $(c,e)=(0,1)$ or $(6.7,2)$. Use $\alpha=1.98$ for the first bound and $2$ for the others. Replace $B_n$ by $\log(\pi(1+1/N)n)$ and integrate the decreasing majorant starting at $N-1$. Substitution $x=(N-1)e^u$ gives, with $B_*=\log(\pi N)$ and $v=\alpha-1$,

$$
 \sum_{n\ge N}\frac{H(B_n)}{(\pi n)^\alpha}\le
 \frac{(\pi(N-1))^{2-\alpha}}{\pi^2(N-1)v}
 \left(H(B_*)+\frac{2e(c+eB_*+e)}v+\frac{2e^2}{v^2}\right).
$$

Apply the relevant weight and symmetry factors. Python takes $B_*\le8.1$ and uses $1/(1-8.1/50)$ for the extra power. JavaScript uses $B_*\le8.31$, $v\ge0.98$, replaces $H(b)$ by $(c+e(b+2))^2$ and bounds the extra power by $1.2$. For $I_4$ the analogous doubled tail bound is $8/(\pi^2(N-1))$ since $6(1.055)^{8/3}(1+1/N)^{2/3}<8$.

**Reproduction.** The two outward sums use different partitions and scalings. Each row gives four upper bounds in the order above.

| Program | Cells | Scale | First | Second | Third | Fourth |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 215-integrals.py | 393216 | $10^{21}$ | 0.8592543 | 2.6244495 | 6.2683631 | 0.7850826 |
| 215-check.cjs | 983040 | $10^{32}$ | 0.8597627 | 2.6206369 | 6.2549218 | 0.7819398 |

The script height.py verifies the variation bound, the refined second moment and the subdivision in Section 4 by rational arithmetic. The program 216-check.cjs reads the two archived records and checks 47 rational comparisons. It bounds exponential series after degree 44 by a geometric tail. Its uniform coefficient uses only the coarse estimate (4). The stronger coefficient in (1) uses the separate height calculation. The two integral programs share the main analytic inequalities. Agreement of their bounds does not exclude an error common to those inequalities.

## References

1. O. F. Brevig, A. Chirre, J. Ortega-Cerdà and K. Seip, [Point evaluation in Paley-Wiener spaces](https://arxiv.org/pdf/2210.13922#page=57), Section 9.2, Conjecture 9.3.
2. J. Ortega-Cerdà, D. Radchenko and K. Seip, [Paley-Wiener extremals via conformal maps](https://arxiv.org/pdf/2612.21879#page=4), p. 4.
