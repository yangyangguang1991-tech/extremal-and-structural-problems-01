# Imaginary-axis point evaluation and the first correction at large height

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A013

**Abstract.** We obtain the first correction to the Hardy asymptotic for imaginary-axis point evaluation at every fixed positive exponent. The coefficient in the squared relative edge amplitude is $p^2/4$. We also prove the proposed upper bound at every height for $2\le p\le2.1$ and $p\ge6$, and at $2\pi p y\ge3$ for $2\le p\le6$. These latter estimates use integer certificates for the continuous parameter ranges. The intermediate low heights are treated separately in [companion note PC-ESP-01-A014](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A014/paper.md).

## The point evaluation problem

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ whose restrictions to the real line are in $L^p$. Write $S(a)=\sinh(a)/a$ with $S(0)=1$, and put

$$
 K_p(y)=\frac1{S(\pi p y)}\sup_{0\ne F\in PW_\pi^p}
             \frac{|F(iy)|^p}{\int_{\mathbb R}|F|^p},
 \qquad \mathcal C_p=K_p(0).
$$

[Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57) asks whether $\sup_{y\ge0}K_p(y)$ is $\mathcal C_p$ for $0<p<2$ and $p/2$ for $p\ge2$. Their equation (9.2) gives $K_p(y)\to p/2$ at infinity. Their formulation corrects the earlier conjecture attributed to Korevaar. [Ortega-Cerda, Radchenko and Seip, p. 4](https://arxiv.org/pdf/2612.21879#page=4) report verifying Conjecture 9.3 for $p>2$ and some additional exponents. They do not list those additional exponents there. We make no claim of priority for the cases they report. At $p=2$ the Paley–Wiener reproducing kernel gives $K_2(y)=1$ identically.

We use the classical half-plane estimates also used in the proof of (9.2). In particular $e^{\pm i\pi z}F(z)$ belongs to $H^p$ in the corresponding upper or lower half-plane. To see the boundedness needed below, apply the Hardy power-mean bound on each horizontal line. Integration over a disk of radius one and subharmonicity give $\sup_{\mathbb R}|F|^p\le C_p'\int|F|^p$. The Bernstein inequality for complex translates, or the half-plane Poisson estimate with these boundary values, gives $|F(x+iv)|\le e^{\pi|v|}\sup_{\mathbb R}|F|$.

## A projection onto annihilating functions

For $p>2$ and $y>0$ write

$$
 \begin{aligned}
 \alpha&=2/p,\qquad\beta=1-\alpha,\qquad q=p/(p-1)=2/(1+\beta),\\
 x&=2\pi p y,\quad h=4\pi y=\alpha x,\quad E(t)=e^{i\pi t}F(t),\\
 b(t)&=\frac{2iy}{t+iy},\quad \zeta(t)=\frac{t-iy}{t+iy},\quad
 dP_y(t)=\frac{y\,dt}{\pi(t^2+y^2)},\quad G=E/b^\alpha .
 \end{aligned}
$$

The desired inequality for $p\ge2$ is $|F(iy)|^p\le(\sinh(\pi p y)/(2\pi y))\int|F|^p$ with limiting multiplier $p/2$ at zero. Equivalently for positive height,

$$
 D=\frac{4\pi y|E(iy)|^p}{\int|F|^p}
   =\frac{|\int G\,dP_y|^p}{\int|G|^p\,dP_y}\le1-e^{-x}.
$$

The branch of $b^\alpha$ has value one at $iy$. Closing the Poisson integral above gives the asserted mean since $G=O(|z|^\alpha)$ there and $\alpha<1$.

Set $M=e^{-2\pi it}\bar b^\beta/b^\beta$. For $j=0,1,\ldots$ we have $\int G M\bar\zeta^j\,dP_y=0$. Indeed the integrand against $dt$ is $F(t)e^{-i\pi t}\bar b^{1+\beta}\bar\zeta^j/(4\pi y)$. Close below using $1+\beta>1$ and the lower half-plane bound. As $\zeta$ sends $P_y$ to uniform circle measure, the functions $M\bar\zeta^j$ are orthonormal. Their means are

$$
 a_j=\frac{\sin(\pi\alpha)}{\pi}
    \int_0^1 t^{j-\alpha}\exp\!\left(-\frac h2\frac{1+t}{1-t}\right)\,dt .
$$

For a derivation, conjugate the mean and use circle variable $\xi$. Integrate $\xi^j(-\xi)^\beta\exp(-h(1+\xi)/(2(1-\xi)))$ against $d\xi/(2\pi i\xi)$ with $\arg(-e^{i\theta})=\theta-\pi$ for $0<\theta<2\pi$. The two sides of the slit $(0,1)$ give the sine factor. The small circle at zero has vanishing contribution and the exponential has modulus at most one inside the disk, so an indentation at one is harmless. The result is real. For $M^n$ replace $\beta,h$ by $n\beta,nh$ in this calculation with $j=0$. Integration by parts and $v=nh\,t/(1-t)$ give

$$
 \int M^n\,dP_y=e^{-nh/2}\operatorname{sinc}(\pi n\beta)
             \int_0^\infty\left(\frac{v}{v+nh}\right)^{n\beta}e^{-v}\,dv ,
 \quad \operatorname{sinc}(z)=\sin(z)/z.
$$

For integral $n\beta$ the slit jump is zero.

Subtract the projection of one on the first $k$ annihilators before applying Hölder. The $q$-norm of the remainder is bounded by its Euclidean norm on the probability space. Hence $D\le(1-\sum_{j<k}a_j^2)^{1/\alpha}$. It suffices that

$$
 \sum_{j<k}a_j^2\ge1-(1-e^{-x})^\alpha .
$$

Multiply both sides by $e^x$. The right side decreases by the binomial series. On the left use

$$
 a_j=\frac{\sin(\pi\alpha)e^{-h/2}}{\pi(j+\beta)}
     \int_0^\infty\left(\frac{v}{v+h}\right)^{j+\beta}e^{-v}\,dv,
 \qquad \frac{d\log a_j}{dx}\ge-\frac\alpha2-\frac{j+\beta}{x}.
$$

The first formula follows from the same integration by parts. Also $a_1/a_0\le\beta/(1+\beta)\le1/2$, since multiplying $t^{\beta-1}\,dt$ by a decreasing weight reduces its mean. Thus $e^xa_0^2$ is nondecreasing for $x\ge2$, with logarithmic derivative at least $\beta(1-2/x)$. For $k=2$ the logarithmic derivative is at least $\beta-2(\beta+1/5)/x$, positive for $\alpha\le1/3$ and $x\ge2.9$. In each range one endpoint suffices.

## Exponents just above two at positive heights

Suppose $0<\beta\le1/21$ and $h\ge9/5$. Put

$$
 L(h)=\int_0^\infty e^{-v}\log(1+h/v)\,dv
 =\gamma+\log h+L'(h),\qquad
 L'(h)=\int_0^\infty\frac{e^{-v}}{h+v}\,dv\le\frac{h+1}{h(h+2)} .
$$

The identity follows by parts and the logarithmic derivative of Gamma at one. For the inequality write $1/(h+v)=1/h-v/(h(h+v))$ and use Jensen under $ve^{-v}\,dv$.

For $h\ge7/2$, Jensen gives $a_0\ge e^{-h/2}\operatorname{sinc}(\pi\beta)e^{-\beta L(h)}$. Use $1-(1-e^{-x})^\alpha\le\alpha e^{-x}(1-e^{-x})^{-\beta}$, $-\log\alpha\ge\beta$, $x-h=\beta x$ and $\log\operatorname{sinc}(\pi\beta)\ge-1.66\beta^2$. The last bound follows from $\operatorname{sinc}(\pi\beta)\ge1-1.65\beta^2$ and $\log(1-u)\ge-u/(1-u)$. The sufficient inequality is

$$
 h+1+\log(1-e^{-h})-2(\gamma+\log h+1/h)\ge3.32\beta .
$$

The left side increases and starts above $0.23$ by $\gamma<0.578$, $\log(7/2)<1.253$ and $\log(1-e^{-7/2})>-0.031$. The right side is below $0.16$.

For $9/5\le h\le7/2$ use the full dual norm. Write $d=e^{-h/2}$, $z=d^2$ and $\nu=q/2=1/(1+\beta)$. Using the annihilator with coefficient $d$, it suffices that

$$
 V=\int|1-dM|^{2\nu}\,dP_y\le(1-e^{-x})^{2\nu-1}.
$$

Write $(1-w)^\nu=1-\sum_{n\ge1}b_n w^n$. The $b_n$ decrease, are positive and sum to one. The cosine coefficient of order $n\ge1$ in $|1-de^{it}|^{2\nu}$ equals $-2d^n(b_n-\sum_{j\ge1}b_jb_{j+n}d^{2j})$, between $-2d^nb_n$ and zero. First average against the circle Poisson measure at $d$, whose moments are $d^n$. This gives

$$
 (1-z)\int_0^{2\pi}|1-de^{it}|^{-2(1-\nu)}\frac{dt}{2\pi}
 \le(1-z)+(1-\nu)^2z
$$

because every positive-order coefficient of $(1-w)^{-(1-\nu)}$ is at most $1-\nu$. The moment formula above and $1-\operatorname{sinc}(u)\le u^2/6$ give

$$
 0\le1-d^{-n}\int M^n\,dP_y\le n\beta L(nh)+1.65n^2\beta^2 .
$$

Using $b_1=\nu$ and $nb_n\le\nu(1-\nu)$ for $n\ge2$ yields

$$
 \begin{aligned}
 \frac{V-(1-z)}{2\nu\beta z}
 &\le L(h)+2.15\beta+
  (1-\nu)\sum_{n\ge2}z^{n-1}(L(nh)+1.65n\beta)\\
 &\le L(h)+2.67\beta .
 \end{aligned}
$$

Indeed $L(nh)\le L(h)+\log n$ and $e^{-(n-1)h}L(h)$ decreases for $n\ge2$ here since $L'(h)\le1/h<L(h)$. Use $L(9/5)<1.576$ by the rational estimate above, $e^{-9/5}<1/6$ and $\log n\le0.7+(n-2)/2$. The resulting geometric sum is below $0.52$.

For the reverse comparison put $A(h)=(e^h-1)(-\log(1-e^{-h}))$. The series $1-\sum_{k\ge1}e^{-kh}/(k(k+1))$ shows it increases to one. With $\delta=x-h=h\beta/(1-\beta)$,

$$
 \begin{aligned}
 \frac{(1-e^{-x})^{2\nu-1}-(1-z)}{2\nu\beta z}
 &\ge\frac{1-e^{-\delta}}{2\nu\beta}+e^{-\delta}A(x)\\
 &\ge h/2+A(h)-h/20 .
 \end{aligned}
$$

Use $2\nu-1=1-2\nu\beta$ and the exponential tangent for the first line. In the second use $1-e^{-\delta}\ge\delta-\delta^2/2$, $h\le7/2<4(1-\beta)/(1+\beta)$ and $\delta\le h/20$. Subtracting $L(h)$ from the last expression leaves an increasing function since $L'(h)<0.41$. At $9/5$ it exceeds $0.143$ by $A(9/5)>0.91$, whereas $2.67\beta<0.128$. This proves strict inequality.

## Interval calculation for large heights

First take $1/3\le\alpha\le0.953$ and $x=3$. The calculation below with one annihilator covers this interval. Since $20/21<0.953$, monotonicity extends the conclusion to $2.1\le p\le6$ and $x\ge3$. If $2<p\le2.1$ and $x\ge3$, then $h\ge(20/21)3>9/5$ and the preceding analytic estimate applies.

For two annihilators the following rows give the left endpoints $X$ for $x\ge X$. The parameter $s$ will be used in a separate small-height calculation.

$$
 \begin{array}{c|c|c|c}
 \alpha_{\min}&\alpha_{\max}&X&s\\\hline
 1/6&1/4&3.30&0.420\\
 1/4&3/10&3.10&0.375\\
 3/10&8/25&2.94&0.355\\
 8/25&1/3&2.90&0.340
 \end{array}
$$

Set $Z(u)=(X/2)\coth(u/2)$. Substitution of $t=e^{-u}$ gives

$$
 a_j=\frac{\sin(\pi\alpha)}{\pi}\int_0^\infty
       \exp(-(j+1-\alpha)u-\alpha Z(u))\,du.
$$

For each subinterval $[l,r]$ of width at most $3/6000$ in $\alpha$, take $u_i=i/30$. Put $t_i=(u_i+u_{i+1})/2$ and $Z_i=(Z(u_i)+Z(u_{i+1}))/2$. Since $Z$ is convex, replace it by its upper chord and apply Jensen. Each cell contributes at least

$$
 \frac1{30}\exp\left(-\max_{a\in\{l,r\}}\big((j+1-a)t_i+a Z_i\big)\right)
$$

to the integral before the sine factor. The routine **large** uses cells $i=1,\ldots,720$, omitting both tails. For $\alpha\le1/3$ evaluate the sine factor from below at $l$ by $l$ times the alternating Taylor lower bound through degree six for $\operatorname{sinc}(l\sqrt{9.87})$, using $\pi^2<9.87$.

For one annihilator the routine **other** uses instead

$$
 a_0=\operatorname{sinc}(\pi\beta)\,\mathbb E e^{-\alpha Z(U)},
 \qquad U\text{ exponential of rate }\beta .
$$

The sinc is smallest at $\beta=1-l$. In the expectation increase $\alpha$ to $r$ and increase the rate to $1-l$, using that $Z$ decreases. Bound the sine at $\pi\min(l,1-l)$ by the corresponding degree-fourteen lower bound for sinc times the argument, retaining the full denominator $\pi(1-l)$. Use cells $i=1,\ldots,480$ with these separate rate and exponent bounds. Add $\exp(-(1-l)T_0-r Z(T_0))$ for the tail starting at $T_0=481/30$.

In both calculations, with $z=e^{-X}$ the right side is bounded by

$$
 1-(1-z)^\alpha\le r z\left(1+\frac{(1-l)z}{2(1-z)}\right)
$$

by bounding all coefficients from degree two onward by $\alpha(1-\alpha)/2$. The script uses scale $10^{28}$ and 32 squarings with outward rounding from the bounds

$$
 \max(0,1-u/B)^B\le e^{-u}\le(1+u/B)^{-B},\qquad B=2^{32},\quad u\ge0 .
$$

There are 334 two-term and 1,240 one-term subintervals. The last one-term subinterval extends slightly beyond the required right endpoint. Every comparison is strict.

## Small heights next to the Hilbert space exponent

For $2\le p\le2.1$ and $0\le h\le9/5$ put $a=\pi y$ and

$$
 M(q,a)=\frac2\pi\int_0^\infty
 \left(\frac{\sin^2t+\sinh^2 a}{t^2+a^2}\right)^{q/2}dt,\qquad
 T(p,a)=\frac{\sinh(pa)}{2a}.
$$

Use continuous values at zero. The translated sinc kernel and Hölder reduce the problem to

$$
 \log M(q,a)\le(q-1)\log T(q/(q-1),a).
$$

For $F$ outside $L^2$ first reproduce $F((1-\delta)t)\operatorname{sinc}(\pi\delta t)$ in $PW_\pi^2$. This function is square integrable by boundedness of $F$. Pass to the limit by $L^p$ convergence and $L^q$ integrability of the kernel. The left side is convex in $q$ and the right side concave as the perspective of $\log T(p,a)$, concave in $p$. Equality holds at $q=2$. It suffices to prove strict inequality for $q=21/11$ and $p=21/10$.

With $q$ fixed, $\log M(q,a)$ is convex in $a$. Pair the translated sinc with compactly supported functions of unit dual norm, apply the three-lines theorem and take the supremum. The second derivative of the other side is at most

$$
 (q-1)(a^{-2}-p^2/\sinh^2(pa))\le(q-1)p^2/3 .
$$

Indeed $(\sinh z/z)^2\le(1-z^2/3)^{-1}$ for $0\le z<\sqrt3$ by the power series. At $a=i/40$ for $i=0,\ldots,18$ the integer calculation gives $M(21/11,a)<(1-1/4000)T(21/10,a)^{10/11}$. The chord error in the logarithm is at most $(q-1)p^2/(24\cdot40^2)<1/4000$, so the full interval $0\le a\le9/20$ is covered.

**Integral enclosures.** Use $R=192$, $K=48$, $\Delta=\pi/R$ and $f(t)=(\sin^2 t+\sinh^2 a)/(t^2+a^2)$. On $[k\pi,(k+1)\pi]$,

$$
 |f''(t)|\le6/\max(1,k\pi)^2 .
$$

For $k=0$ differentiate $|\int_0^1\cos((t+ia)v)\,dv|^2$, bounding the two trigonometric functions by $\cosh a$. For $k\ge1$ the numerator and its first two derivatives are bounded by $1.3,1,2$ and the corresponding reciprocal denominator bounds are $t^{-2},2t^{-3},6t^{-4}$. For a cell of length $\Delta$ centered at $t_0$, the midpoint estimate and concavity give

$$
 \operatorname{avg} f^{21/22}\le
 \left(f(t_0)+\frac{\Delta^2}{4\max(1,k\pi)^2}\right)^{21/22}.
$$

Beyond $K\pi$ use $t^{-q}$ for the denominator factor. For $0\le v\le\pi$, convexity gives

$$
 \sum_{k\ge K}(k\pi+v)^{-q}\le
 \frac{((K-1/2)\pi+v)^{1-q}}{\pi(q-1)}
$$

by integrating over the intervals centered at the summation points. Pair $v$ and $\pi-v$, whose numerators coincide. The sum of the two upper bounds is largest at the endpoints by convexity. Jensen then bounds the tail before multiplication by $2/\pi$ by

$$
 (\tfrac12+\sinh^2 a)^{q/2}
 \frac{((K-1/2)\pi)^{1-q}+((K+1/2)\pi)^{1-q}}{2(q-1)} .
$$

The script uses scale $10^{15}$ and $3.141592653589793<\pi<3.141592653589794$. These bounds follow from 24 terms and the next term for each arctangent in Machin's formula. Reflect the sine midpoint to the first quadrant and use the Taylor upper bound through degree 21. For hyperbolic sine on $[0,1]$ truncate at degree 25 with remainder less than one scale unit. Floating point proposes fractional powers, which are checked by integer powers. The final comparison uses eleventh powers.

## A separate calculation for exponents from six to twelve

This part gives an independent upper range without fitted kernels. Assume $1/6\le\alpha\le1/3$. Given $c>0$, put $s=y/c$, $B_c(t)=(t-ic)/(t+ic)$ and $d=e^{-h/2}(y-c)/(y+c)$. Then

$$
 E(iy)=\int_{\mathbb R}E(t)K(t)\,dt,\qquad
 K(t)=\frac{y+c}{2\pi}
 \frac{1-d e^{-2\pi i t}\overline{B_c(t)}}{(t+ic)(t-iy)}.
$$

Close the first integral above. In the second cancel $t+ic$ before closing below. Boundedness of the corresponding exponential translates and quadratic decay justify both operations. Since $e^{2\pi it}B_c(t)$ has Poisson mean $d$,

$$
 B_*=\int|K(t)|^2(t^2+c^2)\,dt=\frac{(y+c)^2}{4\pi y}(1-d^2).
$$

Weighted Cauchy–Schwarz followed by Hölder on $\int|F|^2/(t^2+c^2)$ gives

$$
 D^\alpha\le R(\alpha,x,s)=
 \left((1+s)^2-e^{-\alpha x}(1-s)^2\right)
 \left(\frac{\mathrm B(1/2,1/(1-\alpha)-1/2)}{4\pi s}\right)^{1-\alpha}.
$$

Here $\mathrm B$ is the beta function. The unique positive minimizer in $s$ solves

$$
 (1+\alpha)s_*^2+2\alpha\coth(\alpha x/2)s_*-(1-\alpha)=0.
$$

Indeed the sign of the derivative is that of the displayed quadratic, which is strictly increasing for positive $s$. At $s=\tanh((1-\alpha)x/4)$ the polynomial is nonnegative by $\alpha\sinh(x/2)\ge\sinh(\alpha x/2)$, as follows by multiplying by $\cosh^2((1-\alpha)x/4)\sinh(\alpha x/2)$. Thus $s_*$ is at most that hyperbolic tangent. The logarithmic derivative of $\min_{s>0}R^{1/\alpha}/(1-e^{-x})$ with respect to $x$ is

$$
 \frac1{\exp(\alpha x+4\operatorname{arctanh}s_*)-1}
 -\frac1{e^x-1}\ge0 .
$$

It suffices in the first three rows of the table to check $R(\alpha,X,s)<(1-e^{-X})^\alpha$ with the indicated $X,s$. In the last row do this first with $X=2.70$, $s=0.340$. For $2.70\le x\le2.90$ keep $s=0.340$ fixed. The same derivative calculation works since $4\operatorname{arctanh}s<(1-\alpha)x$. At $X=2.90$ allow $R<1.002(1-e^{-X})^\alpha$. We recover the loss below.

**Endpoint comparison.** For each of these five choices set $\ell(\alpha)=\log R(\alpha,X,s)-\alpha\log(1-e^{-X})$. Put $u=1/(1-\alpha)$ and $v=e^{-\alpha X}((1-s)/(1+s))^2$. By the [trigamma series](https://dlmf.nist.gov/5.15),

$$
 \begin{aligned}
 \ell''(\alpha)
 &=u^3(\psi_1(u-1/2)-\psi_1(u))-\frac{X^2v}{(1-v)^2}\\
 &\ge\frac{u(u-1/4)}{(u-1/2)^2}-\frac{X^2v}{(1-v)^2}>0 .
 \end{aligned}
$$

Keeping the first difference in the series gives the indicated bound of at least $15/8$ for the positive part since $1<u\le3/2$. The subtracted part is below $1.4$ in every row by $e^{-\alpha X}\le(1+\alpha_{\min}X+(\alpha_{\min}X)^2/2)^{-1}$. Thus only the ten endpoints need testing. With $\delta=\alpha/(1-\alpha)$ the Gamma product gives

$$
 \frac{\mathrm B(1/2,u-1/2)}\pi
 =\frac{\Gamma(1/2+\delta)}{\sqrt\pi\,\Gamma(1+\delta)}
 =\prod_{j\ge0}\frac{(j+1+\delta)(2j+1)}{(j+1)(2j+1+2\delta)} .
$$

Every factor is below one. The routine **small** uses the first 4,096 factors rounded up and raises the final comparison to the denominator of $\alpha$. All ten tests are strict.

## Removing the slack in the last row

Take $8/25\le\alpha\le1/3$, $2.70\le x\le2.90$, $s=0.340$. Define probability densities

$$
 \mu(t)=|K(t)|^2(t^2+c^2)/B_*,
 \qquad \nu(t)=\frac{(t^2+c^2)^{-u}}{\int_{\mathbb R}(t^2+c^2)^{-u}\,dt}.
$$

Apply Hölder directly to the kernel representation. Since $\lambda=q/2=1/(2-\alpha)$ satisfies $u(1-\lambda)=\lambda$, the improved estimate is

$$
 D\le R^{1/\alpha}\left(\int\mu^\lambda\nu^{1-\lambda}\right)^{p-1}.
$$

On $A=\{|t|>6c\}$ we have $\nu(A)\le6^{1-2u}/(2u-1)\le6^{-33/17}/(33/17)<0.016$, using $\mathrm B(1/2,u-1/2)\ge2$. Write $v=t/c$, $\rho=2\pi c=\alpha x/(2s)\ge1.25$ and $D_0=-d=e^{-\alpha x/2}(1-s)/(1+s)\in[0.30,0.33]$. The density of the first measure in this variable is

$$
 \frac{s}{\pi(v^2+s^2)}
 \frac{|1+D_0e^{-i\rho v}(v+i)/(v-i)|^2}{1-D_0^2}.
$$

The quotient of modulus one has derivative of modulus $2/(1+v^2)$. Integration by parts therefore yields

$$
 \left|\int_6^\infty\frac{e^{-i\rho v}(v+i)}{(v-i)(v^2+s^2)}\,dv\right|
 \le\frac1\rho\left(\frac2{36+s^2}+\frac2{3\cdot6^3}\right).
$$

Integrating the nonoscillatory term and bounding the arctangent gives

$$
 \begin{aligned}
 \mu(A)\ge\frac2\pi\bigg[&
 \frac{1+0.30^2}{1-0.30^2}\left(\frac s6-\frac{(s/6)^3}3\right)\\
 &-\frac{2s\cdot0.33}{1.25(1-0.33^2)}
       \left(\frac2{36}+\frac2{3\cdot6^3}\right)\bigg]>0.035 .
 \end{aligned}
$$

Apply Hölder separately on $A$ and its complement. The resulting two-point expression decreases with the larger mass and increases with the smaller by differentiation. It is bounded by

$$
 0.035^\lambda 0.016^{1-\lambda}+0.965^\lambda 0.984^{1-\lambda}<0.9985 .
$$

Check the endpoints of $[1/2,3/5]$ by convexity in $\lambda$. Upper bounds for the two terms are $0.02367,0.97446$ at one end and $0.02560,0.97256$ at the other, verified by integer powers. Finally

$$
 1.002^{1/\alpha}\cdot0.9985^{p-1}
 \le\exp(0.002\cdot25/8-0.0015\cdot5)<1 .
$$

This completes the range $6\le p\le12$ for positive heights. To retain strictness at zero, the small-height bound comes from a strict endpoint comparison of $R^{1/\alpha}/(1-e^{-x})$ at a fixed positive $X$ for each $\alpha$. The resulting factor strictly below one persists in the limit $y\downarrow0$. For an integer $k\ge1$ use $F(z/k)^k$ at height $ky$ and exponent $p$ to obtain the result at exponent $kp$. The intervals $[6k,12k]$ cover $[6,\infty)$.

The remaining sections are independent of the finite calculations. We reset notation and use $y\to\infty$ with $p$ fixed.

## The first correction at large height

For each fixed $p>0$ set

$$
 \alpha=2/p,\qquad \beta=1-\alpha,\qquad T=2\pi y,\qquad
 A=\frac{e^{-T}(2T)^{-\beta}}{\Gamma(\alpha)} .
$$

We claim the asymptotic formula

$$
 1-(1-e^{-pT})\,\frac{2K_p(y)}p
   \ \sim\  \frac{p^2}4 A^2\qquad(T\to\infty).
$$

For $p>2$ the same equivalent holds for $1-2K_p(y)/p$. For $0<p<2$ one instead has $2K_p(y)/p-1\sim e^{-pT}$. These statements specify the side of approach. They do not address monotonicity between arbitrary heights.

Change variable to $z$ on the scale of $y$. Put

$$
 E(z)=e^{iTz/2}F(yz),\quad g(z)=(1-iz)^{-\alpha},\quad
 G=E/g,\quad dP(u)=\frac{du}{\pi(1+u^2)},\quad
 \xi=\frac{z-i}{z+i}.
$$

All complex powers here use the branch positive at a positive real argument. The Cayley map sends $i$ to zero and $P$ to normalized arc length. We write $\mathbb E$ for integration against $P$. Then

$$
 (1-e^{-pT})\,\frac{2K_p(y)}p
   =\sup_E\frac{|G(i)|^p}{\mathbb E|G|^p} .
$$

In fact $|g(u)|^p=(1+u^2)^{-1}$ and $g(i)^p=1/4$. In disk coordinates $G$ is a bounded analytic numerator divided by a constant times $(1-\xi)^\alpha$. Its logarithmic modulus is majorized by the Poisson integral of its boundary logarithm. For the numerator this follows by subharmonicity applied with boundary regularization $\log(|E|+\epsilon)$ and then a decreasing limit. For the denominator the logarithm is its own Poisson integral. In particular the boundary logarithm is integrable for nonzero $E$. By Jensen, whenever the boundary $s$-moment is finite for $s>0$, the function is in disk $H^s$. In the $H^2$ case its mean equals $G(i)$.

Use the oscillatory boundary function and a rational cutoff

$$
 M(u)=e^{-iTu}\left(\frac{1-iu}{1+iu}\right)^\beta,\qquad
 \phi_R(u)=(1+iu/R)^{-k},\qquad R\ge1 .
$$

In the quotient the two powers are taken separately. Fix an integer $k>\alpha+2$. Every admissible $E$ satisfies $\mathbb E(G M\phi_R)=0$. The integrand against $du$ is $E(u)e^{-iTu}(1+iu)^{\alpha-2}\phi_R(u)/\pi$. It closes in the lower half-plane since the first two factors together are bounded there. The cutoff makes the integral absolutely convergent for all $p$.

## A trial with a corrected upper frequency edge

We construct $E_T$ of frequencies in $[0,T]$ such that, uniformly for real $u$,

$$
 G_T(u)=E_T(u)/g(u)=1-A\overline{M(u)}+O_p(A/T).
$$

The idea is to remove $A g\overline M$ from $g$ and then remove the remaining two frequency tails smoothly. The frequency convention is $e^{isu}$ with integration against $ds$. The density of $g$ is $s^{\alpha-1}e^{-s}/\Gamma(\alpha)$ for $s>0$ and zero otherwise. Directly,

$$
 g\overline M=e^{iTu}\left(\frac{2^\beta}{1-iu}+H(u)\right),\qquad
 H(u)=\frac{(1+iu)^\beta-2^\beta}{1-iu}
     =-\beta\int_0^1(2-v+ivu)^{-\alpha}\,dv .
$$

The first summand inside parentheses has density $2^\beta e^{-s}$ on the positive half-line. The other has density at $-s$, $s>0$, equal to

$$
 k_-(s)=-\frac{\beta e^s}{\Gamma(\alpha)}\int_s^\infty r^{\alpha-2}e^{-2r}\,dr .
$$

This follows from the Gamma integral by substituting $s=rv$ in the average over $v$. Its absolute integral is finite by the same representation. For $s\ge1$ the density and any fixed finite number of derivatives are $O_p(e^{-s}(1+s)^{|\alpha-2|+1})$, with constants also depending on derivative order.

Fix a smooth function $\theta$ vanishing on $(-\infty,-1]$ and equal to one on $[0,\infty)$. For $T>2$ subtract from the density of $g-A g\overline M$ the following two corrections, each extended by zero off the indicated half-line.

$$
 \begin{array}{ll}
 T+s,\ s>-1:&
 \displaystyle \theta(s)\frac{e^{-T-s}}{\Gamma(\alpha)}
                  \left((T+s)^{\alpha-1}-T^{\alpha-1}\right),\\[3pt]
 -s,\ s>-1:&\displaystyle -A\theta(s)k_-(T+s).
 \end{array}
$$

Here the left column is the frequency. Outside $[0,T]$ these corrections equal the full remaining density. At the upper edge this uses $A2^\beta=e^{-T}T^{\alpha-1}/\Gamma(\alpha)$. Each correction and its derivatives through any fixed integer $m>\alpha$ have $L^1$ norm $O_p(A/T)$. For the first, divide by $e^{-T}T^{\alpha-1}$ and bound $(1+s/T)^{\alpha-1}-1$ by $C_p|s|(1+|s|)^{|\alpha-2|}/T$ for $s>-1$. Derivatives falling on the power supply at least one factor $1/T$. The second estimate follows from exponential decay. Integration by parts gives a total change $O_p((A/T)(1+|u|)^{-m})$ in physical space. Dividing by $g$ proves the trial estimate. The remaining compactly supported density gives an entire function. Undoing the modulation and scaling gives type at most $\pi$ and finite $p$-integral by the uniform estimate.

Since $G_T$ has bounded boundary values, its mean equals its value at $i$. The Riemann–Lebesgue lemma gives $\mathbb E M,\mathbb E M^2=o(1)$. Normalize the trial by its mean. Its difference $Z$ from one then has mean zero and is $-A\overline M+o(A)$ uniformly. In particular $\mathbb E|Z|^2\sim A^2$ and $\mathbb E Z^2=o(A^2)$. Taylor expansion of $|1+Z|^p$ at one gives

$$
 \mathbb E|1+Z|^p=1+\tfrac{p^2}4 A^2+o(A^2).
$$

The other quadratic term has coefficient $p(p-2)/4$ multiplying $\operatorname{Re}\mathbb E Z^2$. Also the annihilation identity applied to the unnormalized trial gives $\mathbb E(M\phi_R)=A\mathbb E\phi_R+O_p(A/T)$ for each fixed $R$.

## Matching lower bound for all positive exponents

It suffices to consider competitors normalized by $G(i)=1$ and satisfying $\mathbb E|G|^p\le1+C A^2$ for a fixed $C>p^2/4$. Competitors outside this class cannot improve on the trial for large $T$. All norms and inner products in this section use $P$.

Choose the analytic disk function $L$ with real part the Poisson integral of $\log|G|$ and zero imaginary part at the center. The logarithmic majorization above gives $G=I\exp L$ with $|I|\le1$ and $|I|=1$ almost everywhere on the boundary. Set

$$
 J=\exp(L/\alpha),\qquad B=\exp(L/n),
 \qquad n\ \text{an integer with}\ n>\max\{1,\alpha\}.
$$

Then $G=IB^n$ and $|J|^2=|G|^p$ on the boundary. We use $B^n$ so that the expansion of the product has only integer powers. At the center $L(i)\ge0$ in upper half-plane notation. Jensen gives $L(i)\le p^{-1}\log\mathbb E|G|^p=O(A^2)$. Both $J$ and $B$ belong to disk $H^2$ by Jensen and their boundary means are real and at least one. Consequently

$$
 \begin{aligned}
 \|J-1\|_2^2&\le\mathbb E|G|^p-1,\quad
 \|B-1\|_2^2\le(\mathbb E|G|^p)^{\alpha/n}-1,\\
 \|I-1\|_2^2&=2(1-e^{-L(i)})=O(A^2).
 \end{aligned}
$$

For either $Z=B$ or $Z=J$ we have

$$
 2(\operatorname{Re}(Z-1)-\log|Z|)
 =(|Z|^2-1-\log|Z|^2)-|Z-1|^2 .
$$

Both terms on the right are nonnegative before subtraction and both have integral $O(A^2)$, using $\mathbb E\log|Z|\ge0$. As $n\log|B|=\alpha\log|J|$, this controls the real part of $n(B-1)-\alpha(J-1)$ in $L^1$. The real part of $I-1$ has $L^1$ norm $1-e^{-L(i)}$. Hence

$$
 V=I-1+n(B-1)-\alpha(J-1)
 \quad\text{satisfies}\quad
 \|V\|_2=O(A),\quad \|\operatorname{Re}V\|_1=O(A^2).
$$

In fact $\mathbb E(V M\phi_R)=o(A)$ for each fixed $R$. Replace $V$ by $-\overline V$ at cost $O(A^2)$. In the resulting inner product only the projection of $M\phi_R$ onto disk $H^2$ matters. Its norm tends to zero. To see this, approximate the fixed factor multiplying $e^{-iTu}$ in $L^2(P)$ by a trigonometric polynomial in $\xi$. On the circle $e^{-iTu}$ is the conjugate of the bounded analytic function

$$
 \exp\!\left(-T\frac{1+\xi}{1-\xi}\right).
$$

After multiplication by a fixed Laurent monomial only finitely many Taylor coefficients can enter the nonnegative modes, and each is $e^{-T}$ times a polynomial in $T$. Approximation gives the assertion uniformly over $V$ of the indicated size.

We still need to control the nonlinear terms of $IB^n$ when $p$ is small. The real-axis estimate at bandwidth $\pi$ and the change of scale imply $\sup_{\mathbb R}|E|^p\le C_p'' T$ because $\int|E|^p=\pi\mathbb E|G|^p$. Thus

$$
 |B|^n=|G|\le C_p''' T^{1/p}(1+|u|)^\alpha
$$

almost everywhere. Expand $IB^n$ at $I=B=1$. The deviation from $1+(I-1)+n(B-1)$ is bounded by a constant depending on $n$ times

$$
 |I-1|\,|B-1|+|B-1|^2(1+|B|^n).
$$

For example expand $B^n$ to first order, multiply the remainder by $I$ and use $|I|\le1$. After multiplication by $\phi_R$ the integral of the error in absolute value is $O_{p,R}(A^2(1+T^{1/p}))=o(A)$, since $k>\alpha+2$. This step avoids an assumption of uniform boundary closeness for arbitrary competitors.

Combining the linear and nonlinear estimates with annihilation yields

$$
 \begin{aligned}
 A|\mathbb E\phi_R|+o(A)
 &=|\mathbb E((G-1) M\phi_R)|\\
 &\le\alpha\|J-1\|_2+o(A).
 \end{aligned}
$$

The errors are uniform in the competitors with the chosen norm bound. Divide by $A$ and take the lower limit before letting $R\to\infty$. Dominated convergence gives $\mathbb E\phi_R\to1$. Thus the least possible value of $\mathbb E|G|^p-1$ is at least $(1/\alpha^2+o(1))A^2$ in the sense of a lower limit after division by $A^2$. The trial gives the matching upper bound. Taking the reciprocal proves the claim, including $0<p<1$ without a convexity assumption on the $p$-power.

## Reproduction

Run these commands from the code directory.

```
node 149A-projection.cjs
node 149A-sinc.cjs
python -B edge-scalars.py
```

The first program checks the ten beta-function endpoints and the two families of projection intervals. The second checks the nineteen translated sinc integrals. The third uses rational arithmetic for the auxiliary numerical constants, including the two probability masses. The expansion at infinity has no computational dependency. For context on real-axis extremals see [Ortega-Cerda, Radchenko and Seip](https://arxiv.org/abs/2612.21879). The weighted evaluation in this paper varies the location of the evaluation point.
