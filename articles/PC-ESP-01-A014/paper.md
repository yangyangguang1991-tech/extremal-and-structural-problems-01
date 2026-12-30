# The sharp all-height evaluation bound for Paley-Wiener exponents at least two

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A014

**Abstract.** We give a computer-assisted proof of the upper branch of the modified Korevaar conjecture, a result also announced by Ortega-Cerda, Radchenko and Seip. For every $p>2$ the scaled evaluation constant at each finite height is strictly below $p/2$, and its supremum is $p/2$. A family of 117 rational dual kernels closes the intermediate range. Two calculations certify the resulting 234 endpoint bounds. We include the near-two and large-height estimates from [companion note PC-ESP-01-A013](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A013/paper.md) needed to make the proof independent of that paper. The branch below two requires other methods.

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

For two annihilators the following rows give the left endpoints $X$ for $x\ge X$. The column $s$ pertains to an additional small-height test in the supplied program. Only the one-term test is needed in the proof here.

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

## Rational dual kernels at intermediate exponents

We now prove the bound in the remaining rectangle cut out by $2.1\le p\le4.2$, $y\ge0$ and $2\pi p y\le3$. In this section rescale to $u=2\pi x$, $Y=2\pi y$, $E(u)=e^{iu/2}F(u/(2\pi))$. With measure $du/(2\pi)$ this has norm $\|F\|_{L^p(dx)}$ and frequency support in $[0,1]$. Put $T(p,Y)=(1-e^{-pY})/(2Y)$ with $T(p,0)=p/2$. The goal is $|E(iY)|<T(p,Y)^{1/p}\|E\|_p$ for $E\ne0$.

Use $c_j=1,3,8,25,80,300,1500,9000$ in order. For real coefficients satisfying $\sum a_j=\sum b_j=1$, put

$$
 K(u)=\frac{1-e^{-Y-iu}}{Y+iu}
 +\sum_j\frac{a_j}{c_j-iu}
 +e^{-Y-iu}\sum_j\frac{b_j}{c_j+iu}.
$$

The first term has value one at $Y=u=0$. For every horizontal shift $v$ we have

$$
 E(v+iY)=\int_{\mathbb R} E(v+u)K(u)\,\frac{du}{2\pi}.
$$

Indeed the first term is $\int_0^1 e^{-Ys-ius}\,ds$. The other two are Fourier integrals with exponential tails on $s\le0$ and $s\ge1$. These vanish in the pairing for smooth spectra supported inside $(0,1)$. For general $F$ approximate by $F((1-\epsilon)x)\psi(\epsilon x)$ with $\psi$ a Schwartz function of smooth spectrum supported in $(-\pi/2,\pi/2)$ and $\psi(0)=1$. The compact spectral support of $F$ in the distributional sense follows from the Paley–Wiener theorem. The approximants have the required interior support after modulation, and converge in $L^p$ on the line and locally uniformly in the plane. Pass to the limit by Hölder.

The file **149B-kernels.json** gives 117 choices of coefficients. Each row contains the first seven $a_j$ and first seven $b_j$ multiplied by $10^6$. Complete each sum to one. The sum of absolute values in each group is below ten. Only the resulting inequalities matter, so the generation of these rational witnesses involves no optimization assumption.

## From endpoint checks to the full parameter region

At $Y=i/16$, starting at zero, use one kernel per node for both endpoints of each indicated exponent interval.

$$
 \begin{array}{c|r|r}
 p&\text{nodes}&\text{endpoint tests}\\\hline
 {[2.10,2.20]}&24&48\\
 {[2.20,2.40]}&23&46\\
 {[2.40,2.75]}&21&42\\
 {[2.75,3.25]}&19&38\\
 {[3.25,3.75]}&16&32\\
 {[3.75,4.20]}&14&28
 \end{array}
$$

For $q=p/(p-1)$ the endpoint bound is

$$
 \|K\|_q<\frac{3997}{4000}\,T(p,Y)^{1/p}.
$$

For fixed $Y$, $\log\|K\|_q$ is convex in $s=1/p=1-1/q$ by interpolation. The logarithm on the right is concave since $s\log(1-e^{-Y/s})$ is the perspective of a concave function and the remaining terms are affine. At $Y=0$ use $-s\log(2s)$. Thus each bound extends across its exponent interval.

Now fix $p$. Reproduction bounds $\sup_v|E(v+iY)|$ at every grid height. Its logarithm is convex in $Y$ by the three-lines theorem applied to the fixed function $E$, bounded on each finite horizontal strip. On the other hand

$$
 \frac1p\log T(p,Y)=\frac1p\log\left(\frac p2\int_0^1e^{-pYt}\,dt\right)
$$

has second derivative $p$ times the variance of $t$ under density proportional to $e^{-pYt}$, hence at most $p/4$. The chord error is at most $4.2/(32\cdot16^2)$. Since $\log(3997/4000)\le-3/4000$, the result throughout the region is

$$
 |E(iY)|\le e^{-0.000237}\,T(p,Y)^{1/p}\|E\|_p.
$$

The final node in each row satisfies $Y_{\max}p_{\min}\ge3$.

## Bounding the integrals on the real line

By conjugate symmetry the $q$th power of the norm is $\pi^{-1}\int_0^\infty|K(u)|^q\,du$. Split at $0,8,32,128,512,2048,8192$ using steps $h=2^k/64$ for $k=0,\ldots,5$. On the interval starting at $l$ take $t_j=\max(l,c_j)$. An upper bound on $|K''|$ is

$$
 M=M_0+\sum_j\left(\frac{2|a_j|}{t_j^3}
     +e^{-Y}|b_j|(t_j^{-1}+2t_j^{-2}+2t_j^{-3})\right).
$$

Use $M_0=1/3$ in the first interval by the integral formula, and $M_0=l^{-1}+2l^{-2}+4l^{-3}$ otherwise by differentiation. The complex chord error is at most $h^2M/8$ by projection onto every real direction. The triangle inequality and convexity of the $q$th power bound each cell integral by the trapezoidal sum of $(|K(u_i)|+h^2M/8)^q$. Treat the two sides of a subdivision point separately.

For $u\ge U=8192$ use the sums of the coefficients to write

$$
 \begin{aligned}
 K(u)={}&\sum_j a_j\left(\frac1{Y+iu}+\frac1{c_j-iu}\right)\\
 &+e^{-Y-iu}\sum_j b_j\left(\frac1{c_j+iu}-\frac1{Y+iu}\right).
 \end{aligned}
$$

Hence $|K(u)|\le V(U/u)^2$ with

$$
 V=U^{-2}\sum_j\left(|a_j|(Y+c_j)+e^{-Y}|b_j||c_j-Y|\right).
$$

Add $UV^q/(2q-1)$ before dividing by $\pi$.

## Two arithmetic implementations

The integer program uses internal scale $D=10^{24}$ and upper-bound scale $A=10^{16}$. The following error estimates refer to numbers after division by their respective scales.

**Exponential and rotation.** The routine **decay** uses the Taylor polynomial of degree 76 in Horner form on $[0,8]$. All inputs are exact since the denominators divide 1,600. The sum of the propagation factors of arithmetic errors is at most $e^8$, so the error is below $8^{77}/77!+e^8/D<10^{-18}$. The program adds $10^6$ internal units for the upper bound. For $\cos(1/64),\sin(1/64)$ use degrees 24 and 25. Propagation factors in the nested sums are at most $1/4096$ and the remainders below $1/D$, giving component errors below $5/D$. Iterated complex multiplication adds less than $2/D$ of vector rounding per step, so at $n\le524288$ the total error is at most $12n(1+10/D)^n/D<10^{-16}$.

**Kernel evaluation.** Both components approximating $e^{-Y-iu}$ in **node** have errors below $10^{-15}$. Apart from the separately handled origin the first denominator has modulus at least $1/64$. Reciprocal pole components have errors below $1/D$. With the coefficient bounds, the total complex error is below

$$
 64\cdot2\cdot10^{-15}+10\cdot2\cdot10^{-15}+100/D<10^{-11}.
$$

The routine **normUp** verifies a candidate modulus by squaring and adds $10^{-11}$. The chord correction and tail constant round upward. Write $q=r/s$ in lowest terms. The routine **powerUp** checks a proposed upper bound $u/A$ for $(b/A)^q$ by $u^s A^{r-s}\ge b^r$. The floating-point proposals are used only after the integer inequalities succeed.

**Endpoint inequality.** The trapezoidal weights have unit $1/128$. The lower bound $3141592653589793238/10^{18}$ for $\pi$ follows by the alternating series for $16\arctan(1/5)-4\arctan(1/239)$, also checked in **edge-scalars.py**. With $\|K\|_q^q\le I/A$ and $T(p,Y)\ge B/A$ the program first tests

$$
 I^s\,1600^r<B^{r-s}A^{2s-r}\,1599^r .
$$

It also computes one minus the ratio of left to right, rounded down in millionths by integer division. Every reported minimum exceeds $0.0032$. This extra margin is in the powered comparison. Since $r\le25$, the actual norm divided by $T^{1/p}$ has logarithm below $-1/1600-0.0032/25=-0.000753$. This proves the stated factor $3997/4000$ by $\log(1-v)\ge-v/(1-v)$ at $v=3/4000$.

**Ball calculation.** A second implementation evaluates each complex exponential and pole directly in 96-bit Arb arithmetic. It halves the step on $[0,8]$, retaining the other steps and the same analytic chord and tail bounds. This computation compares the norm to the factor $3997/4000$ directly. All 234 comparisons are strict in both implementations. They share the rational witnesses and integral estimates.

## All exponents at least two

The estimates now give a strict bound for every $2<p\le4.2$ at every finite height. The strict constants in the projection and three-lines arguments are uniform over functions for fixed parameters. Given $p\ge4.2$ the interval $[p/4.2,p/2.1]$ has length at least one. Choose an integer $m$ in it. For $r=p/m$ apply the result at exponent $r$ and height $my$ to $H(z)=F(z/m)^m$. This has type at most $\pi$ and $\int|H|^r=m\int|F|^p$. Thus $K_p(y)<p/2$ again.

For completeness, sharpness at infinity follows by the cutoff argument in [Brevig, Chirre, Ortega-Cerda and Seip, equation (9.2)](https://arxiv.org/pdf/2210.13922#page=57). Write

$$
 g(z)=(1-iz)^{-2/p}
 =\frac1{\Gamma(2/p)}\int_0^\infty t^{2/p-1}e^{-t}e^{izt}\,dt.
$$

Use a smooth cutoff $\eta(t/R)$ equal to one up to one and zero from two onward, giving $g_R$. The removed frequency tail and its first two derivatives tend to zero in $L^1$. Thus on the line the error is $o(1)/(1+x^2)$ by integration by parts, and $g_R(i)\to g(i)$ by dominated convergence. For $R=\pi y$ use $F(z)=e^{-i\pi z}g_R(z/y)$ with frequencies in $[-\pi,\pi]$. Since $\int|g|^p=\pi$ and $|g(i)|^p=1/4$,

$$
 \frac{e^{\pi p y}|g_R(i)|^p}
 {y S(\pi p y)\int |g_R|^p}\longrightarrow\frac p2 .
$$

This gives $\sup_{y\ge0}K_p(y)=p/2$ for $2\le p<\infty$. The strict inequality for $p>2$ concerns finite heights, including height zero.

## Reproduction

Run the following commands in the code directory. The integer proof uses the first four commands and needs no third-party modules. For the last two commands use a fresh Python 3.11 environment.

```
node 149A-projection.cjs
node 149A-sinc.cjs
python -B edge-scalars.py
node 149B-verify.cjs
python -m pip install -r requirements.txt
python -B kernel-arb.py
```

Both kernel programs read **149B-kernels.json**. Compare the six group sizes and all endpoint counts. The ball calculation uses python-flint 0.9.0. The computations certify the stated numerical inequalities. The interpolation argument extends them to the full parameter region.
