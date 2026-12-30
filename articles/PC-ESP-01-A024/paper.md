# Four weighted sinc integrals and an all-height bound from exponent 1.985

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A024

**Abstract.** We enclose four weighted sinc integrals by directed integer arithmetic and use refined weights to extend a quantitative all-height comparison to $1.985\le p\le2$. For every $y\ge0$ the result is

$$
 K_p(y)\le\mathcal C_p\exp\left(-0.003(2-p)\min\{(\pi y)^2,1\}\right).
$$

The proof combines a centered bound for the correction to a dual kernel, an averaged Hessian estimate and a variance estimate using part of an oscillatory integral. We include the Fourier identity from [companion note PC-ESP-01-A016](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A016/paper.md) and develop the comparison used for $1.99\le p\le2$ in [companion note PC-ESP-01-A007](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A007/paper.md). These manuscripts share arguments and two of the numerical programs.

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

## Four real-line enclosures

Use $k$ as a function of its argument $t$ when differentiating. Write $R=\operatorname{Re}G_a-k$, $I=\operatorname{Im}G_a$ and reserve $I(p)$ for the integral defined above. We first give the two original enclosures used also in [companion note PC-ESP-01-A007](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A007/paper.md). A third calculation below changes the exponent in the first integral and the offset in the third.

Use $t=\pi|x|$, $k(t)=\sin t/t$, $L=-\log|k|$. Primes on $k$ are derivatives in $t$. With continuous values for removable singularities define

$$
 U=\frac{1.055-k^2}{t^2+0.16},\qquad
 J=|k'|+\min(0.0068,0.054/t),\qquad
 V=|k/2+k'/t|+\min(0.00135,0.0135/t).
$$

The two initial calculations give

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

## Cells at the singularities

Work on the positive half-line and double. On each half of $[n,n+1]$ substitute $x=n+r^d/2$ or $x=n+1-r^d/2$ with $0\le r\le1$. Use $d=3$ or $6$ and split the resulting interval uniformly. Including the symmetry factor, the measure on each half is $d(r^d)$. Put $S_0(r)=\sin(\pi r^d/2)$, so that $|k|=S_0(r)/t$. For a cell $[l,h]$ let $T$ bound $t$ above and $J_+$ bound $J$ above. Since $S_0(r)/r^d$ decreases, the contribution to $I_4$ is at most

$$
 3(h^{d/3}-l^{d/3})\sqrt[3]{J_+^8\big(T h^d/S_0(h)\big)^2}.
$$

This holds also at $l=0$. For $l>0$ use $L\le\log T-\log S_0(l)$ except in the first half-period where direct monotonicity is better. When $l=0$ away from the origin, put $B_0=\log T-d\log h$. Since $S_0(r)\ge r^d$, change variables to $u=(r/h)^d$ to obtain, for $c,e\ge0$,

$$
 \int_0^h(c+eL)^2\,d(r^d)\le h^d\big((c+eB_0)^2+2e(c+eB_0)+2e^2\big)
 \le h^d(c+e(B_0+2))^2 .
$$

For $I_1$ take an upper bound $K\le1$ for $|k|$ and use $K^{1.98}=K^2\exp(\log(1/K)/50)$. The value at $r=h$ gives $\log(1/K)\le B_0$ in these cells.

## Directed arithmetic

Use the sine and cosine ranges on $[0,\pi/2]$, reversing the cosine sign on the second half. The common sign $(-1)^n$ can be removed before using $k'=(\cos t-k)/t$. On the initial half-period use monotonicity of $|k'|$ and the bound $|k''|\le1/3$. The Python implementation estimates the derivative at the right endpoint by a quotient. The JavaScript implementation bounds it by $t/3-t^3/30+t^5/840$, increasing on this interval, from the sine series.

Both programs enclose $\pi$ by Machin's formula with alternating sums. Python uses 15 terms per trigonometric series and bounds the first omitted term and the argument error. JavaScript uses terms through degree 43, with 28 units allowed for argument, truncation and the separate integer divisions. Logarithms use powers of two to reduce to $1\le x\le2$ and the expansion for $v=(x-1)/(x+1)$,

$$
 0\le\log x-2\sum_{i=0}^{j-1}\frac{v^{2i+1}}{2i+1}\le3v^{2j+1}.
$$

From $n=8$ onwards tangent bounds for $\log(\pi x)$ are taken at $n$ or $n+1/2$. Upper bounds on the exponential use $1+u+u^2/2+u^3/3$ for $0\le u\le0.6$ or $1+u+3u^2/4$ for $0\le u\le1$, by bounding positive series tails. Integer cube roots are checked by cubing adjacent integers.

## Infinite tails

For $n\ge N$ with $N=1024$ or $1280$, the bounds on $|k|,J,V,U$ are respectively $1/(\pi n),1.055/(\pi n),0.514/(\pi n),1.055/(\pi n)^2$. Write $B_n=\log(\pi(n+1))$. Since $|\sin\pi x|\ge2\operatorname{dist}(x,\mathbb Z)$, the period integral of $(c+eL)^2$ is bounded by $H(B_n)$ with $H(b)=(c+eb)^2+2e(c+eb)+2e^2$. Take $(c,e)=(0,1)$ or $(6.7,2)$. Use $\alpha=1.98$ for the first bound and $2$ for the others. Replace $B_n$ by $\log(\pi(1+1/N)n)$ and integrate the decreasing majorant starting at $N-1$. Substitution $x=(N-1)e^u$ gives, with $B_*=\log(\pi N)$ and $v=\alpha-1$,

$$
 \sum_{n\ge N}\frac{H(B_n)}{(\pi n)^\alpha}\le
 \frac{(\pi(N-1))^{2-\alpha}}{\pi^2(N-1)v}
 \left(H(B_*)+\frac{2e(c+eB_*+e)}v+\frac{2e^2}{v^2}\right).
$$

Apply the relevant weight and symmetry factors. Python takes $B_*\le8.1$ and uses $1/(1-8.1/50)$ for the extra power. JavaScript uses $B_*\le8.31$, $v\ge0.98$, replaces $H(b)$ by $(c+e(b+2))^2$ and bounds the extra power by $1.2$. For $I_4$ the analogous doubled tail bound is $8/(\pi^2(N-1))$ since $6(1.055)^{8/3}(1+1/N)^{2/3}<8$.

## Refining the bounds

The cubic substitution uses 192 cells per half-period through $N=1024$ at scale $10^{21}$. The sixth-power substitution uses 384 cells per half-period through $N=1280$ at scale $10^{32}$. Here the cutoff $N$ excludes the interval starting at $N$. After adding the infinite tails their upper bounds, rounded up, are

$$
 \begin{array}{r|rrrr}
 \text{cells}&I_1&I_2&I_3&I_4\\\hline
 393216&0.8592543&2.6244495&6.2683631&0.7850826\\
 983040&0.8597627&2.6206369&6.2549218&0.7819398
 \end{array}
$$

In particular $I_1<0.86$. We also need

$$
 \widehat I_1=\int |k|^{1.97}L^2\,dx,\qquad
 \widehat I_3=\int V^2(4.45+2L)^2\,dx.
$$

Use the cubic substitution at scale $10^{21}$ with 576 cells per half-period and $N=1536$. In the first integral use $K^2\exp(3\log(1/K)/100)$ for $K^{1.97}$ and the upper polynomial $1+u+3u^2/4$ for the exponential. The code bounds the argument by one before using this inequality. In the first tail take $B_*\le8.5$, $v=0.97$ and bound the extra power by $1/(1-3\cdot8.5/100)$. For the third integral change $c$ to $4.45$ in the quadratic logarithmic weight throughout. Use $8.5$ for all three tail logarithms. The resulting 1,769,472 cells and the tail estimate give

$$
 \begin{array}{c|rrrr}
 &\widehat I_1&I_2&\widehat I_3&I_4\\\hline
 \text{finite}&0.8528940&2.5900630&3.7916697&0.7753393\\
 \text{tail}&0.0206573&0.0156496&0.0228927&0.0005286\\
 \text{total}&0.8735512&2.6057125&3.8145623&0.7758679
 \end{array}
$$

The separate and total bounds are rounded upward independently. We use $0.874,2.606,3.815,0.776$, respectively. The finer calculation shares the cubic implementation's interval logic. The sixth-power calculation tests the original weights independently with respect to discretization and arithmetic.

## Uniform estimates in the exponent

The kernel in $D(h)$ increases with $h$ at fixed $v$. After substituting $v=hu$, the ratio $(e^{h(1-u)}-1)/(e^h-1)$ decreases with $h$ by monotonicity of $x/(1-e^{-x})$. The product for $\sinh$ gives

$$
 \frac{g(v)}v=2\sum_{j\ge1}\frac1{v^2+4\pi^2j^2}
 \ge\frac1{12}-\frac{v^2}{720}.
$$

Thus $D$ increases while $D(h)/h^2$ decreases. With $E_j(h)=\sum_{i\ge j}h^i/i!$ integration of the lower bound gives

$$
 D(h)\ge\frac{E_3(h)/12-E_5(h)/120}{E_1(h)}
 =\frac3{40}-\frac{(3/40)(h+h^2/2)-(h^3/6+h^4/24)/120}{e^h-1}.
$$

This is greater than $0.02237$ at $h=1.6$ and $0.0306$ at $h=2$. In particular $D(4a)\ge0.1398a^2$ for $0\le a\le0.4$.

On $1.985\le p\le2$ we have $0\le\tau\le3/197$ and $0\le\epsilon\le0.015$. The integral $I_1$ gives $I''(u)<0.86$ on $[1.98,2]$ and $\widehat I_1$ gives $I''(u)<0.874$ on $[1.97,2]$. From $I'(2)=\gamma-1$ with $0.577<\gamma<0.578$ we obtain

$$
 |I'(p)|<0.436,\quad 1\le I(p)<1.007,\qquad I(1.97)<1.014 .
$$

Therefore $|(\log N)'|\le0.45$ and

$$
 (\log N)''=-(\log I)''(p)/s^3
 \ge-0.86+(0.422/1.007)^2>-0.69 .
$$

Here $\log I$ is convex by Hölder. We retain the subtracted square in its second derivative. In particular $|N'|\le0.45$ and $N''\ge-0.69$.

## Controlling the variance for heights at least 0.4

Let $d\mu_q=|G_a|^q\,dx/M(q,a)$. At positive $a$ the kernel magnitude is comparable to $(1+|x|)^{-1}$ with constants depending on $a$. Thus differentiation gives

$$
 \mathcal R''=\operatorname{Var}_{\mu_q}\log|G_a|
             +\frac{a^2}{s^3\sinh^2(pa)},\qquad
 \mathcal L''=(\log N)''+\frac1{q^2s}.
$$

The last positive term dominates the fraction on the left. Put $Z=\log|b|+\log|1-r\theta|$ with $r=e^{-2a}<0.45$, as in the derivative calculation. The constant in $\log|G_a|$ drops out of the variance. Fourier series give

$$
 \mathbb E_{P_y}\log^2|b|=\pi^2/12<0.823,\qquad
 \mathbb E_{\mu_2}\log^2|1-r\theta|
 =\sum_{j\ge1}\frac{r^{2j}}{2j^2}\le\frac{r^2}{2(1-r^2)}.
$$

Write $B_0=\log|b|$. To control the first square under $\mu_2$ we use

$$
 \mathbb E_{\mu_2}B_0^2
 \le\frac{(1+r^2)0.823-2r C(a)}{1-r^2},\quad
 C(a)=\frac2\pi\int_0^\infty f(t)\cos(2at)\,dt,
 \quad f(t)=\frac{\log^2(2/\sqrt{1+t^2})}{1+t^2}.
$$

The formula follows by setting $t=x/y$ in the Poisson integral. Up to $\sqrt3$, $f$ decreases to zero. Beyond that point its maximum is $1/(4e^2)$ and its total variation $1/(2e^2)<0.068$. Integrate by parts, replacing the integral by $-(2a)^{-1}\int f'(t)\sin(2at)\,dt$.

For $0.4\le a\le0.5$ the sine is nonnegative through $\sqrt3$ and at least $0.31$ on $[0.4,0.8]$, $0.59$ on $[0.8,1.4]$. The decreases of $f$ there exceed $0.208,0.113$. Thus $C(a)>(2/\pi)(0.31\cdot0.208+0.59\cdot0.113-0.068)>0.038$. In this range $\mathbb E_{\mu_2}B_0=-L(4a)/(e^{4a}-1)$ has magnitude above $0.22$. Indeed $L(1.6)\ge\gamma+\log(1.6)+1/2.6$ by Jensen in the formula for $L'$. Here $L(h)$ with argument denotes the Laplace integral, distinct from the real-line logarithm $L$.

For $0.5\le a\le0.9$ the sine is still nonnegative up to $\sqrt3$, so $C(a)>-0.044$ and $r<0.368$. For $a\ge0.9$ use $C(a)>-0.823$ and $r<0.166$. In the three ranges use the respective triples $(r_0,c,m_0)$

$$
 (0.45,0.038,0.22),\quad(0.368,-0.044,0),\quad(0.166,-0.823,0).
$$

The centered triangle inequality gives

$$
 \sqrt{\operatorname{Var}_{\mu_2} Z}\le
 \sqrt{\frac{(1+r_0^2)0.823-2r_0 c}{1-r_0^2}-m_0^2}
       +\sqrt{\frac{r_0^2}{2(1-r_0^2)}}<1.432 .
$$

The uncentered bound, dropping $m_0$, is below $1.5$. In the first range the rational first moment bound for the square increases with $r$ since $r\ge e^{-1}$ and $2r\cdot0.823>0.038(1+r^2)$. In the other two ranges monotonicity is immediate.

Now $\mu_q$ is proportional to $e^{\tau Z}\mu_2$ and $Z\le\log(2.9)<1.07$. Center at the $\mu_2$ mean and use Jensen on the normalizing factor to get $\operatorname{Var}_{\mu_q}Z\le e^{2.57\tau}1.432^2<2.14$. Taylor's formula gives

$$
 \log(NB/M)\ge\tau\big(D(4a)-(2.14+0.69)\tau/2\big)
       \ge0.003\tau\min(a^2,1).
$$

For the final step use $D(1.6)$ and $a^2\le1/4$ up to $a=0.5$, then $D(2)$ thereafter.

## The gap at small heights before correction

Suppose $0<a\le0.4$. Define

$$
 W=N(B-1)-M(q,a)+M(q,0).
$$

At $q=2$ the value is zero and the derivative is $mD(4a)$ by the exponent derivative formula. The subtracted term $N-M(q,0)$ also has derivative zero there.

Since $\log S$ is a log moment generating function, $(\log B)''=a^2(\log S)''(pa)/s^3\ge0$. Also, for $z=(pa/(\pi j))^2$, the derivative of each term $s\log(1+z)$ in the product expansion is $\log(1+z)-2z/(q(1+z))\ge0$. Thus $B''\ge0$ and $0\le B'\le B\log S(pa)$. Using $\log S(v)\le v^2/6$ gives

$$
 B\le1.12,\qquad B-1\le0.76a^2,\qquad B'\le0.75a^2 .
$$

For $u=|G_a|^2-k^2$ we have $0\le u\le a^2U$ by the integral calculation and $\int u=m-1\le0.70a^2$ by the positive series at $2a=0.8$. Write

$$
 M(q,a)-M(q,0)=\int\int_0^{u(x)}\frac q2 w^\tau\,dv\,dx,
 \qquad w=\sqrt{k^2+v}.
$$

The second derivative of the integrand in $q$ is $w^\tau(\log w+(q/2)\log^2 w)$. Since $|k|\le w\le S(a)<1.027$, this is at most $1.008L^2$ for $w\le1$ and at most $0.03$ otherwise. Its absolute value is bounded by a constant times $1+L^2$. The second integral in the integral calculation and the bound on $\int u$ justify differentiation. Hence

$$
 W''\ge-a^2(0.69\cdot0.76+2\cdot0.45\cdot0.75+1.008\cdot2.606+0.03\cdot0.70)\ge-3.85a^2.
$$

In particular

$$
 W\ge \tau a^2(0.1398-1.925\tau).
$$

## A centered estimate for the correcting kernel

Put $P=|F|^p$ and $X=-\log P$. For $R_0\ge2$ the function $F((1-1/R_0)x)\operatorname{sinc}(\pi x/R_0)$ is admissible in the minimization at zero. Changing variables gives

$$
 \int P(x)\big(1-|\operatorname{sinc}(\pi x/(R_0-1))|^p\big)\,dx\le J_0/R_0.
$$

This bounds the mass beyond radius $R_0$ by $J_0/(R_0(1-\pi^{-p}))$. For $v\ge10p$ take $R_0=e^{v/2}$ and use $P<e^{-v}$ where $X>v$ inside this radius. Since $J_0\le1.007$ and $1-\pi^{-p}>0.88$, we have $\int_{X>v}P\le3.2e^{-v/2}$.

Write $\delta=\epsilon/p$ and $\rho=1/2-\delta$. Integrate the derivative of $e^{\delta X}(X-10p)_+^2$ against these tail masses. Since $10p\rho\ge9.775$,

$$
 \big\||F|^{1-\epsilon}(-\log|F|-10)_+\big\|_2^2
 \le\frac{3.2}{p^2}e^{-10p\rho}
 \left(\frac2{\rho^2}+\frac{2\delta}{\rho^3}\right)<0.02^2.
$$

Take $c=.42$. For $0<z\le1$ let $u=-\log z$, $m=\min(u,10)$ and $g(z)=ze^{\epsilon m}|m-c|$, with $g(0)=0$. Below $e^{-10}$ the slope is $(10-c)e^{10\epsilon}$. Above it the derivative away from the corner has modulus $e^{\epsilon u}|(1-\epsilon)(u-c)-1|$. Hence $g$ is Lipschitz with constant at most $10e^{.15}<12$. Since $g(z)\le z^{1-\epsilon}|u-c|$, its squared norm at $|k|$ is at most

$$
 \int |k|^{1.97}(L-c)^2
 \le 0.874-2c\cdot0.422+c^2\cdot1.014 .
$$

Here $2-2\epsilon\ge1.97$ and $\int|k|^{1.97}L\ge-I'(2)>.422$. Put $D(z)=z^{1-\epsilon}(u-10)_+$ with $D(0)=0$. With $d=\|F-k\|_2$ the two estimates give

$$
 \|g(|F|)\|_2+\|D(|F|)\|_2\le0.856+12d .
$$

Split $z(e^{\epsilon u}-e^{c\epsilon})$ at $ze^{\epsilon m}$. By the mean value theorem the absolute increments are at most $\epsilon D(z)$ and $\epsilon e^{c\epsilon}g(z)$, respectively. Thus $\|J_0A-e^{c\epsilon}F\|_2\le1.007\epsilon(0.856+12d)$. In particular $A\in L^2$. Since inverse transforms of smooth functions with support compactly inside the frequency band are dense in $PW_\pi^2$, the correction $H$ annihilates $PW_\pi^2$ by continuity. Moreover $F-k\perp k$ by evaluation at zero. The orthogonal decomposition into $J_0 H$, $-e^{c\epsilon}(F-k)$ and $(J_0-e^{c\epsilon})k$ implies

$$
 d^2+J_0^2\|H\|_2^2\le (1.007\epsilon)^2(0.856+12d)^2 .
$$

Maximizing the resulting quadratic in $d$ yields

$$
 \|H\|_2\le\frac{1.007\cdot0.856\epsilon}
 {\sqrt{1-(1.007\cdot12\cdot0.015)^2}}<0.88\epsilon
$$

when $\epsilon>0$. The scalar $e^{c\epsilon}$ is chosen to reduce the squared logarithmic moment before projecting.

## Imaginary and real increments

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

Use $\log(1+z)\le0.82\sqrt z$ for $z\ge0$. Indeed $0.82t-\log(1+t^2)$ needs checking only at zero and the larger root of $0.82(1+t^2)=2t$. This root lies between $1.91$ and $1.92$, and $\log(1+1.92^2)<0.82\cdot1.91$. Hölder's inequality with exponents $4/3,4$, the bound $|I|\le aJ$ and the refined enclosure give

$$
 E_1\le1.008\cdot1.001\cdot0.82\,\tau a^2 I_4^{3/4}\|H\|_2^{1/2}
 \le0.685\tau a^2\sqrt{0.88\epsilon}.
$$

For the real increment put $\Psi(z)=|z|^{2+\tau}-|z|^2$. The quadratic contribution vanishes because $2\int RH=0$ by orthogonality and $R\in PW_\pi^2$. Two integrations along the real direction give

$$
 E-E_1=\int RH\int_0^1\int_0^1
 \partial_{11}\Psi(k+wR+iI+vH)\,dv\,dw\,dx .
$$

The modulus of the argument is below $1.24$ because $k+vH$ is between $k$ and $A$, $|R|\le0.169a^2$ and $|I|\le1.027a/2$. The Hessian eigenvalues at $z\ne0$ are $q|z|^\tau-2$ and $q(q-1)|z|^\tau-2$.

Therefore for $z\ne0$ in this range,

$$
 |\partial_{11}\Psi(z)|\le\tau\max(3.5,2\log^-|z|),
 \qquad \log^- t=\max(0,-\log t).
$$

For $|z|\le1$ use $1-|z|^\tau\le\tau\log^-|z|$ to control the negative part, and $3+\tau<3.5$ for the positive part. Otherwise use $(3+\tau+2\log1.24)1.24^\tau<3.5$.

Put $z_0=k+wR+iI$. We have $|z_0|\ge e^{-0.04}|k|$. If $\pi|x|\le\pi/2$, the cosine integral gives $R\ge0$ and $k\ge0$. Otherwise

$$
 \operatorname{Re}z_0-\frac{wa}{\pi x}\operatorname{Im}z_0
 =(1-w+w\cosh a)k
$$

by taking the real part of $(\pi x+ia)G_a=\sin(\pi x+ia)$. Apply Cauchy–Schwarz and $\sqrt{1+(0.8/\pi)^2}\le e^{0.04}$.

For almost every $x$ take $b_0=|H/z_0|$. Since $|z_0+vH|\ge|z_0||1-b_0v|$, the Hessian bound divided by $\tau$ is at most

$$
 3.5+2(L+0.04)+2\big(\log^-|1-b_0v|-1.75\big)_+ .
$$

The last positive part vanishes for $b_0\le1-e^{-1.75}$. Otherwise its integral in $v$ over $[0,1]$ is at most $2e^{-1.75}/b_0$ by integrating the logarithm over the full interval where it is positive after subtraction. Thus the averaged absolute Hessian entry is at most $\tau(4.45+2L)$ since $3.58+4/(e^{1.75}-1)<4.45$. The possible zero of the segment affects a set of measure zero. Cauchy–Schwarz now gives

$$
 |E-E_1|\le\tau a^2\sqrt{\widehat I_3}\|H\|_2
 \le1.954\cdot0.88\epsilon\tau a^2 .
$$

These absolute estimates justify the integrations.

## Combining the ranges

For $0<a\le0.4$ and $1.985\le p<2$ we have

$$
 \begin{aligned}
 W-E&\ge\tau a^2\left(0.1398-1.925\tau
           -0.685\sqrt{0.88\epsilon}-1.954\cdot0.88\epsilon\right)\\
 &>0.0059\tau a^2 .
 \end{aligned}
$$

As $B\ge1$ and $N\le\mathcal C_p^s$, the difference $\mathcal C_p^s B-\int|G_a+H|^q$ is at least $W-E$. Using $\mathcal C_p^s B\le1.12$, the dual estimate gives a lower bound $(0.0059/1.12)(2-p)a^2$ for $\log(\mathcal C_p/K_p(y))$. In the range $a\ge0.4$ use the variance estimate with $G_a$ and $\tau/s=2-p$. This proves the stated bound, with equality at the origin and at $p=2$.

## Reproduction

In the code directory run the following commands with assertions enabled.

```
python -B 215-integrals.py
node 215-check.cjs
python -B sinc-refined.py
python -B dual-extra.py
```

The first two programs use different substitutions. Each prints a JSON record and checks bounds on the four integrals. The third changes the cutoff, subdivision, first power, third offset and exponential bound. Its supplied output is an additional input to the last program. Compare each output with its recorded counterpart. The last program uses fractions, integer square roots, geometric remainder bounds and the estimates $H_n-\log n-1/n<\gamma<H_n-\log n$ at $n=8192$ for the harmonic sum $H_n$. The calculations verify the numerical comparisons in the proof. The representations and passages from cell bounds to the integrals still require the analytic arguments given here.

## Appendix. Two orthogonal functions for point evaluation in Paley-Wiener spaces

**Abstract.** A stationary point of the normalized evaluation norm gives two orthogonal functions in the Hardy space of the disk. Their first four Taylor coefficients exclude positive maximizing heights away from zero for exponents between one and five quarters. Near zero a translated real projection gives a separate contradiction. We give the details and finite rational checks, including the endpoint at exponent one.

### 1. The comparison

For a nonzero entire function $f$ of exponential type at most $\pi$ in $L^p(\mathbb R)$, let
$$
S(v)=\sinh(v)/v,\quad S(0)=1,\qquad
K_p(y)=\sup_f\frac{|f(iy)|^p}{S(\pi p y)\int_{\mathbb R}|f|^p},\qquad C_p=K_p(0).
$$

**Theorem.** If $1\le p\le5/4$, then $K_p(y)<C_p$ for every $y>0$.

The comparison is with the real axis. It implies the assertion about the supremum over heights in [Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57) on this interval. The [announcement by Ortega-Cerda, Radchenko and Seip following (1.9)](https://arxiv.org/pdf/2612.21879#page=4) mentions $p>2$ and unspecified additional exponents. We make no assertion of priority. The trial and local argument develop the paired-zero and real-projection calculations in [A023](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A023/paired.md) and [the stationarity argument in A024](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A024/stationarity.md). We prove all estimates used here. Two programs using integer and rational arithmetic accompany the proof.

Set $Y=\pi p y$ and normalize $F(z)$, a multiple of $f(z/(\pi p))$, by
$$
J=\int_{\mathbb R}|F|^p=\pi p/C_p .
$$
Then $|F|\le1$ on the line by translation. The usual Paley-Wiener bounds give $0<C_p<\infty$ and $|F(x+it)|^p\le e^{|t|}$ by Bernstein's inequality. For the corresponding Hardy space bound see the argument preceding (9.3) in the first reference. In fact $e^{iz/p}F(z)$ is bounded analytic above the line with boundary values in $L^p$, hence belongs to $H^p$ by the subharmonic Poisson majorant. Evaluation there yields $4\pi Y e^{-Y}|F(iY)|^p\le J$.

We will verify $2C_p/p>1.037$ in Section 7. Thus $K_p(y)\le p/(2(1-e^{-2Y}))$ excludes all sufficiently large heights. If strict comparison fails, there is a positive global maximizing height. Indeed, a sequence approaching a supremum larger than one for $|F(iY)|^p/S(Y)$ has bounded heights and a locally uniformly convergent subsequence by the growth bound. Fatou's lemma gives an integral at most $J$. Equality follows by rescaling and the limiting height cannot be zero. For a supremum of one, failure supplies a fixed positive height and the same compactness argument applies there.

Rotate an extremizer so that $F(iY)>0$ and average it with $\overline{F(-\bar z)}$. Convexity and rescaling show the average is also extremal. We use this symmetric function throughout. With $u=p\log|F|$ and subscripts for partial derivatives in $x,t$, we obtain
$$
u(iY)\ge\log S(Y),\quad u_t(iY)=\ell=\coth Y-1/Y,\quad u_x(iY)=0,\quad u_{tt}(iY)\ge0.
$$
The last inequality uses the horizontal maximum given by real translations and harmonicity at the evaluation point.

### 2. The two columns

An upper half-plane zero could be reflected below the line by a rational factor preserving type and boundary norm and increasing the evaluation. Thus $F$ has no such zero. Put $F^*(z)=\overline{F(\bar z)}$ and $\Theta=F^*/F$. We record why $|\Theta|\le1$ above the line. The positive harmonic representation of $t-u(x+it)$ gives
$$
u(x+it)=\delta t+P_t*u(x),\qquad P_t(x)=t/(\pi(x^2+t^2)),\qquad\delta\le1 .
$$
The boundary density follows by continuous extension away from isolated real zeros. At these zeros logarithmic growth rules out atoms, which exhaust the possible remaining singular measure. If $\delta<1$, multiplication by $e^{-i\eta z/p}$ for $0<\eta<\min(1,1-\delta)$ preserves the growth bound in both half-planes and improves evaluation. Thus $\delta=1$. The logarithmic Poisson majorant for the bounded analytic function $e^{iz/p}F^*$ gives the assertion. Real zeros cancel in the quotient.

For every admissible variation $G$ with bounded quotient $G/F$ on the real line except at removable points, differentiation with real and imaginary increments gives
$$
J^{-1}\int_{\mathbb R}|F|^p G/F=G(iY)/F(iY).
$$
Indeed the quotient in the boundary integral is bounded, so differentiation is dominated even for $p=1$. Write $\zeta=(z-iY)/(z+iY)$ and $\alpha=\Theta(iY)$. Use first $G=F^*$, then
$$
G(z)=\zeta\big(F(z)-\bar\alpha F^*(z)\big).
$$
The simple pole at $-iY$ cancels by the definition of $\alpha$, and $G(iY)=0$. Both variations preserve the allowed type and are in $L^p$. In the disk, with $z=iY(1+\zeta)/(1-\zeta)$, define
$$
h(\zeta)=\sqrt{4\pi Y/J}\,\frac{e^{iz/2}F(z)^{p/2}}{1-\zeta},
\qquad g(\zeta)=\zeta(1-\bar\alpha\Theta(z))h(\zeta).
$$
Choose the branch positive at $iY$ for the power of $F$. The half-plane Hardy function $(e^{iz/p}F)^{p/2}$ is in $H^2$. The Cayley isometry gives $\|h\|_2=1$, with boundary measure $|h|^2d\theta/(2\pi)=|F(x)|^p dx/J$. The second choice of direction gives $\langle g,h\rangle=0$. The first gives the average of $\Theta$ against this probability measure as $\alpha$. Since $|\Theta|=1$ on the line, $\|g\|_2^2=b=1-|\alpha|^2$.

Write $c_0=h(0)^2$ and $\tau=2Y/(e^{2Y}-1)$. Then
$$
c_0\ge1.037(1-e^{-2Y}),\qquad h'(0)/h(0)=1+Y(\ell-1)=\tau .
$$
The first assertion follows by substituting $S(Y)$ and $J$ and the second by logarithmic differentiation. Immediately $c_0(1+\tau^2)\le1$. This already suffices for the largest heights. When $b>0$, the two coefficient columns of $h,g/\sqrt b$ are orthonormal. Keeping any initial rows gives a contraction, a stronger condition that we use in Section 5.

### 3. A stationary zero calculation

For the remaining heights put $a=Y\ell/p$. We use the following calculations only when $a<1/2$. Write $F=z^\nu H$ with $H(0)\ne0$. For every nonzero zero $w=A-iB_w$ with multiplicity put
$$
x_w=Y^2/|w|^2,\quad m_w=B_wY/|w|^2,\quad z_w=x_w+2m_w,\quad r_w=(x_w+m_w)/(1+z_w).
$$
Here $B_w\ge0$ and $m_w^2\le x_w$. Set $B=Y\partial_t\log|H|(0)$ and $B_0=B-\sum m_w$. To see $B_0\ge0$, remove any finite collection of Blaschke factors for zeros $\bar w$ of $\Theta$ above the line. The quotient remains contractive by the disk Schwarz lemma and has modulus one at zero. Its inward logarithmic derivative is $(-2B+2\sum m_w)/Y$ for that collection. This proves convergence and the bound.

The genus-one Hadamard product of $H$ gives
$$
a=\nu+B_0+\sum r_w .
$$
Indeed $Y$ times the derivative of $\log|1-it/w|$ at $Y$ is $r_w$, and the compensating exponential contributes $-m_w$. The reciprocal squares are summable. Thus $\nu=0$ and we may take $F(0)>0$ by the symmetry and absence of zeros above the origin. Put $k=u_t(0)$ and $d=k/Y$, so $B=dY^2/p$. Since $r_w\ge m_w/(1+m_w)$ we have $a\ge B/(1+B)$, by bounding the individual denominators by $1+B$. Clearing $r_w\le a$ also gives $x_w\le a/(1-a)$, so $|w|>Y$.

The additional variation $\Psi=(F'-F'(0)F/F(0))/z$ is entire and admissible by Bernstein's $L^p$ derivative bound. Its quotient need not be bounded. For $p>1$ differentiation follows by the Holder inequality and for $p=1$ the absolute difference quotient is dominated by $|\Psi|$ off the null set of zeros. With $W=|F|^p$ on the line and $W_0=W(0)$, the real logarithmic variation at $iY$ is $-(\ell-k)/Y$, while the integral variation divided by $J$ is $J^{-1}\int W'(s)/s\,ds$. Hence
$$
J(\ell-k)/Y=\int_{\mathbb R}(W_0-W(s))/s^2\,ds.
$$
Integration by parts uses evenness, smoothness near zero, local absolute continuity and boundedness at infinity. In the numerator insert and subtract $(1+q^2s^2)W(s)$ for $q>0$ and use $1-v\le-\log v$ with $v=(1+q^2s^2)W(s)/W_0$. The Poisson representation differentiated at zero gives $\int(\log W_0-\log W(s))/s^2\,ds=\pi(1-k)$ by dominated convergence. The integrand is bounded near zero and has integrable logarithmic singularities, with integrability at infinity from the same representation. Integration by parts gives $\int\log(1+q^2s^2)/s^2\,ds=2\pi q$. Choosing $q=\pi W_0/J$ yields
$$
\ell/Y-d\le q(1-k)-q^2\le(1-dY)^2/4 .
$$

### 4. Uniform bounds on a parameter rectangle

Use $l\le p\le P$ and $L\le Y\le H_1$ with $Y>0$, and abbreviate $e=H_1^2$. The Euler product for $S$ gives
$$
g_0=1/3-e/45\ \le\ \ell/Y\ \le\ g_1=1/3-L^2/45+2e^2/945 .
$$
Indeed expand $2/(\pi^2 j^2+Y^2)$ through the first negative and then the next positive term and sum. Define
$$
a_*=eg_1/l,\quad D=g_1/(1-a_*),\quad V=De/l .
$$
In all applications here $a_*<1/2$ and $DH_1<1$. Thus $d\le D$, $B\le V$ and $x_w\le V$. Starting at zero the lower bound $K$ for $d$ can be updated by $K\gets g_0-(1-KL)^2/4$ using Section 3.

Reflection about the imaginary axis pairs off-axis zeros of equal $x_w,m_w$. Hence $2m_w\le B$ for such a zero. On the axis $x_w=m_w^2$. Starting at $T=V$ for the upper bound on $x_w$, multiply the stationary identity by $1+T+B$ to obtain
$$
(1+T+B)a\ge B+\sum_{\rm off}x_w+\sum_{\rm axis}m_w(T+B-m_w)/(1+m_w).
$$
Each off-axis pair contributes twice its $x_w$ to the first sum. The bound on that sum decreases with $d$ after using $eg_1<l$. We can therefore update
$$
T\gets\min\{T,\max(V^2,e((1+T+Ke/l)g_1-K)/(2l))\}.
$$
Also the axial terms cost at least $m_wT/(1+V)$ beyond their contribution to $B$ and $m_w^2\le V m_w$. This gives
$$
p\sum |w|^{-2}\le A(d)=(1+T+de/l)g_1-d+d\max(0,V-T/(1+V)).
$$

For the fixed function $F$, define $M(t)=-\log|\Theta(it)|/2$ near $Y$ and abbreviate $M=M(Y)$. There are no zeros of $F$ on the imaginary segment from $-Y$ to $Y$. Thus $\alpha=e^{-2M}$ is real and positive. Subtracting the two product formulas at opposite heights gives
$$
M=B_0+\tfrac12\sum\operatorname{arctanh}(q_w),\qquad q_w=\frac{2m_w}{1+x_w},\qquad M\ge B/(1+T).
$$
In particular $M>0$ and $b=1-e^{-4M}>0$ since $K>0$. In differentiating these formulas replace $Y$ in $x_w,m_w$ by $t$ and $B_0$ by $tB_0/Y$. Ordinary differentiation is justified locally by summability of $m_w$ and $x_w$ and separation from the zeros. Let $M_1=YM'(Y)$, $M_2=Y^2M''(Y)$. We have
$$
M_1\ge \rho M,\qquad \rho=(1-T)/(1+T).
$$
Indeed $Yq_w'=q_w(1-x_w)/(1+x_w)$ and $q/(1-q^2)\ge\operatorname{arctanh} q$. When $2V<1$, put $R_0=1/(1-4V^2)$. Then
$$
M_1\le R_0M,\qquad M_2\ge-6TR_0M.
$$
Use $q_w\le2V$, $\operatorname{arctanh}q\ge q$ and $Y^2q_w''=-2x_w(3-x_w)q_w/(1+x_w)^2$. The second derivative of the outer inverse hyperbolic tangent contributes a nonnegative term.

### 5. Four rows at intermediate heights

Let $U=Y^2u_{tt}(iY)$, $U_3=Y^3u_{ttt}(iY)$. Differentiating the quadratic $1+2m_w t/Y+x_w(t/Y)^2$ inside the logarithm gives
$$
U=p\sum\left(\frac{x_w}{1+z_w}-2r_w^2\right),\qquad
U_3=p\sum\left(8r_w^3-\frac{6r_w x_w}{1+z_w}\right).
$$
The off-axis sum of squares of the $r_w$ is at most $a^2/2$ by pairing. On the axis $\sum r_w\le\sum m_w/(1+x_w)\le M$ since $m_w<1$. Also $B_0+\sum m_w/(1+z_w)\le M$. Consequently
$$
U\ge\max(0,p(a-M-a^2-2M^2)),\qquad \tfrac23 U_3\ge-2p(a^2+2M^2).
$$

Divide the two coefficient columns of Section 2 by $h(0)$. Their first four rows are
$$
\begin{pmatrix}
1 & 0\\
\tau&\sqrt b\\
X&\sqrt b\,Z\\
X_3&\sqrt b\,Z_3
\end{pmatrix},
\quad
\begin{aligned}
X&=\tau-1/2+\tau^2/2+U,\\
X_3&=\tau-2/3+\tau(\tau-1/2)+\tau^3/6+(2+\tau)U+2U_3/3,\\
Z&=\tau+4\alpha^2M_1/b,\\
Z_3&=X+(4\alpha^2/b)((1+\tau)M_1+M_2-2M_1^2).
\end{aligned}
$$
For verification take real $\zeta$ near zero. Then $t=Y(1+\zeta)/(1-\zeta)$ and $\log h$ differs from $(u(it)-t)/2-\log(1-\zeta)$ by a constant. Its coefficients of degrees one through three are $\tau,\tau-1/2+U,\tau-2/3+2U+2U_3/3$. Exponentiation gives the first column. The coefficients of degrees one and two of $\Theta(it)/\alpha$ are $-4M_1$ and $-4M_1-4M_2+8M_1^2$, giving the second.

Here are precise rules for bounding the rows. A subinterval $m\le M\le n$ gives
$$
C=1.037(1-e^{-2L})\le c_0,\quad t_0=2H_1/(e^{2H_1}-1)\le\tau,\quad b_0=1-e^{-4m}\le b.
$$
The middle inequality uses monotonicity. Put
$$
E=2P(a_*^2+2n^2),\quad U_0=\max(0,L^2g_0-Pn-E/2),\quad N=e^{-4n}(1+2m).
$$
Then $U\ge U_0$ and $4\alpha^2M/b\ge N$ since $4M/b=2M(1+\coth(2M))$. Lower bounds for $X,X_3$ are given by $t_0,U_0,-E$ in place of $\tau,U,2U_3/3$. The combined polynomial $\tau-2/3+\tau(\tau-1/2)+\tau^3/6$ is increasing on the positive line. Write $X_0$ for the lower bound on $X$. Lower bounds for $Z,Z_3$ are
$$
t_0+N\rho,\qquad X_0+N((1+t_0)\rho-6TR_0-2nR_0^2).
$$
Use the last expression only if $2V<1$ and the expression in parentheses is nonnegative. Retain an initial set of rows with all lower bounds nonnegative.

Write the two lower columns as $u_1,\sqrt{b_0}\,u_2$, with $r=\|u_1\|^2$, $s=\|u_2\|^2$, $v=u_1\cdot u_2$. Then necessarily
$$
1-Cr\ge0,\quad 1-Cb_0s\ge0,\quad (1-Cr)(1-Cb_0s)\ge C^2 b_0v^2.
$$
Indeed the actual squared norm on nonnegative input vectors dominates that of the lower matrix multiplied by $\sqrt C$. The latter matrix has nonnegative entries so its norm is attained on a nonnegative vector. The three inequalities say exactly that the identity minus its Gram matrix is positive semidefinite.

For $Y\ge9/5$ use $C>1$ at $L=9/5$. For $0.46\le Y\le9/5$ begin with the two entries of the first column alone, testing $C(1+t_0^2)>1$. Where necessary, use Section 4 and subdivide $M$ from $KL^2/(P(1+T))$ to $1/2$. The two-row inequality at $m=1/2$ excludes the whole remaining ray by monotonicity in $b_0$. Section 7 details the finite check. No upper bound on $M$ is assumed.

### 6. Heights up to 0.46

We now exploit translation on the real axis. For the logarithmic remainder set
$$
J_0=T-\frac{T^2}{3(1+T+V)},\qquad R(d)=\frac14\left[J_0\left(g_1-\frac d{1+T+V}\right)+\frac{2dT}{(1+T)^2}\right].
$$
The product and the stationary identity give
$$
u(iY)-u(0)-Y(\ell+k)/2
=\tfrac p2\sum(\log(1+z_w)-m_w-r_w)\le Y^2R(d).
$$
An axial term is $2\log(1+m_w)-m_w-m_w/(1+m_w)\le0$ by differentiation. For an off-axis term abbreviate $z=z_w$, $x=x_w$, $m=m_w$. Then
$$
\log(1+z)\le\frac{z(2+z)}{2(1+z)}-\frac{z^3}{6(1+z)^2}.
$$
The derivative of the difference of the right and left sides is $z^3/(3(1+z)^3)$. Expand $z^3=x^3+6xmz+8m^3$. Subtracting $m+r_w$ leaves at most $J_0x/(2(1+z))+xm/(1+z)^2$ since $z\le T+V$ and $x-x^2/(3(1+T+V))$ increases up to $T$. In the stationary identity reserve at least $B/(1+T+V)$ for the slope, using $r_w=m_w/(1+m_w)$ on the axis. The sum of the remaining off-axis $x/(1+z)$ is at most $a-B/(1+T+V)$. Also $x/(1+z)^2\le T/(1+T)^2$. This proves the claimed estimate.

Write $F=F_1+iF_2$ using the real entire components, even and odd respectively. For $\epsilon=J^{-1}\int |F|^{p-2}F_2^2$ the variation in the direction $F^*$ gives $1-2\epsilon=\alpha$. Thus $\epsilon\ge E(B)=(1-e^{-2B/(1+T)})/2$. Let $t\ge0$ have probability density proportional to $(1+t^2)^{-2-p/2}$ and put $m=\min(t,2)$. Then
$$
\mathbb E\left[J^{-1}\int |F_1-tF_2|^p\right]=1-\frac{p\epsilon}{1+p},\qquad
\mathbb E m^2>.389,\quad\mathbb E[m(t-m)]>.018 .
$$
The integrals with opposite signs of $t$ coincide. After averaging both signs and setting $t=\tan\theta$, the mean of $|A_1+t A_2|^p$ for $A_1^2+A_2^2=1$ is the integral of $|\cos(\theta-\phi)|^p\cos^2\theta$ over a period divided by the integral of $|\cos\theta|^{p+2}$, with $(A_1,A_2)=(\cos\phi,\sin\phi)$. A shift and integration by parts give $A_1^2+A_2^2/(1+p)$. Apply this at each point after division by $|F|$. For the two moment bounds the integrands increase with $t$ and the ratio of the densities at larger and smaller $p$ decreases with $t$. The densities cross once, so the smallest moments occur at $5/4$.

Use $c=19/50$, $s=cmY$, $r=4c^2T$ and $A_0=2cV/(1-r)$. Here $r$ bounds $s^2/|w|^2$ and $r,A_0<1$. For $\gamma=-\arg F(s)$ continued from zero we have
$$
\frac{ks}{p(1+r/3)}\le\gamma\le\frac{ks}{p(1-r)}\le A_0,\qquad
\frac{|F(s)|}{|F(0)|}\ge 1-\frac{s^2 A(d)}{2p(1-r)} .
$$
Indeed the negative argument derivative at real $v$ is $B_0/Y+\sum B_w/|v-w|^2$. Average the factors $|w|^2/|v-w|^2$ over each reflection pair. Their mean is at least $1/(1+v^2/|w|^2)$ by convexity and at most the mean of $(1\pm v/|w|)^{-2}$ by maximizing the absolute real part of the zero. Both bounds hold on the axis. Integrate over $[0,s]$, using convexity for the lower bound and the exact average $1/(1-s^2/|w|^2)$ for the upper one. For the modulus multiply the products at $s,-s$, use symmetry and $|1-s^2/w^2|\ge1-s^2/|w|^2$, then use $\log(1-x)\ge-x/(1-r)$ for $0\le x\le r$ and $e^{-x}\ge1-x$.

Define
$$
D_0=\frac{c^2 A(K)}{2l(1-r)},\qquad
P_d=\frac{cd(1-A_0^2/6)(1-4D_0e)}{1+r/3},\qquad
N_d=\frac{c^2}2\left(\frac{A(d)}{1-r}+\frac{d^2}{l(1-r)^2}\right).
$$
On each rectangle $A$ decreases, $A(D)\ge0$ and $4D_0e<1$. The previous lower bound for the modulus ratio is at least $1-4D_0e$. Use $\cos\gamma\ge1-\gamma^2/2$ and $\sin\gamma\ge\gamma(1-A_0^2/6)$ in $|F(s)|(\cos\gamma+t\sin\gamma)$. For the cosine contribution keep both losses and discard their nonnegative product. For the sine contribution keep the uniform lower bound for the modulus ratio. The tangent inequality $x^p\ge1+p(x-1)$ for $x\ge0$ now gives
$$
\frac{|F_1(s)-tF_2(s)|^p}{W_0}\ge1+Y^2(P_dtm-N_dm^2).
$$
Real point evaluation bounds the numerator by $J^{-1}\int|F_1-tF_2|^p$. The function $P_d-N_d$ is concave and positive at $K,D$ in every cell. Taking expectations and using the two moment bounds gives
$$
1-\frac{p\epsilon}{1+p}\ge W_0(1+Y^2 G(d)),\qquad G(d)=.389(P_d-N_d)+.018P_d .
$$
This retains the positive contribution from $t>2$ even though the evaluation point is capped.

For $0<Y\le .46$ the Euler product gives $\log S(Y)-Y\ell/2\ge .0051 Y^4$. Apply $\log(1+z)-z/(1+z)\ge z^2/2-2z^3/3$ to $z=Y^2/(\pi j)^2$, obtaining the coefficient $1/180-e/945$. Combining the last display with the remainder bound, $u(iY)\ge\log S(Y)$ and $\log(1+x)\ge x/(1+x/2)$ for $x\ge0$ forces
$$
\frac{f(B)}{Y^2}+\frac{G(d)}{1+eG(d)/2}-R(d)+.0051 L^2\le0,
\qquad f(B)=-\log(1-pE(B)/(1+p))-pB/2.
$$
At fixed $Y,p$ the left side is concave in $d$. In fact $f$ is the negative of a log-sum-exp function minus a linear term. The function $x/(1+ex/2)$ is increasing and concave for $x\ge0$ and $R$ is affine. It suffices to contradict the inequality at $d=K,D$. For either endpoint put $w=de/l$ and $v=(1+T+w+w^2/3)^{-1}$. Since $f(0)=0$, the quotient $f(x)/x$ decreases for $x>0$. Here $0<B=dY^2/p\le w$, so
$$
\frac{f(B)}{Y^2}=\frac{d}{p}\frac{f(B)}{B}\ge\frac{d}{p}\frac{f(w)}{w}\ge d\left(\frac{v}{1+P}-\frac12+\frac{lv^2w}{2(1+P)^2}\right).
$$
Use $-\log(1-x)\ge x+x^2/2$ and $E(w)\ge wv$, which follows from $1/E(w)=1+\coth(w/(1+T))$ and $\coth t\le1/t+t/3$ for $t>0$. This last bound follows from the Euler product. The estimate works down to arbitrarily small positive heights.

### 7. Reproducible finite inequalities

#### The real trial and the projection moments

Use the even function
$$
T_*(x)=\frac{\cos(\pi x)(1-x^2/\beta)}{(1-4x^2)(1-4x^2/9)},\qquad \beta=(13/10)^2 .
$$
Its singularities are removable, the type is at most $\pi$, the real decay is quadratic and its value at zero is one. Thus $2C_p/p\ge 1/(p I_p)$ for $I_p=\int_0^\infty |T_*|^p$. The program trial.py gives upper bounds $.936623742,.838428588,.770149932$ for $I_p$ at $1,9/8,5/4$. Convexity of the integrand in $p$ permits straight-line interpolation of these upper estimates. Maximizing the resulting quadratic for $p I_p$ on each segment gives $2C_p/p>1.037$.

For clarity, write $\operatorname{sinc} x=\sin(x)/x$ by continuity. On $[0,1]$ and $[1,2]$ respectively the absolute values after cancellation are
$$
\frac{\pi\operatorname{sinc}(\pi(x-1/2))(1-x^2/\beta)}{4(x+1/2)(1-4x^2/9)},\qquad
\frac{9\pi\operatorname{sinc}(\pi(x-3/2))|1-x^2/\beta|}{4(4x^2-1)(x+3/2)}.
$$
Use 8192 equal cells per interval. Take the sinc at the nearer endpoint to the center. The first rational factor decreases. In the second take the larger absolute numerator and smaller denominator. On $[2,64]$ take 512 cells per unit interval. Both the positive envelope $R_*(x)=9(x^2/\beta-1)/((4x^2-1)(4x^2-9))$ and $x^2R_*(x)$ decrease by factoring into decreasing positive ratios. Use the left envelope and maximum absolute cosine. Beyond $N=64$ each period has mean cosine power at most $2/\pi$. Comparing a decreasing sum to the first term plus its integral gives the tail bound $(2/\pi)R_*(N)^p(1+N/(2p-1))$.

The program encloses $\pi$ by the alternating series in Machin's identity. It bounds sinc and cosine on $[0,\pi/2]$ by their polynomials through degree sixteen at a lower argument. Integer eighth roots bound all powers on a scale of $10^{14}$. For the projection moments integrate $(1+t^2)^{-21/8}$ on $[0,16]$ with step $1/8192$. Take the right density and left moment in the numerator and the left density in the denominator. Omit the numerator tail and bound the denominator tail by integrating $t^{-5}$. The resulting lower bounds are $.389132$ and $.018287$.

#### Parameter coverage

The program bounds.py uses closed rectangles. It rounds selected upper and lower bounds outward to multiples of $10^{-10}$. It performs nine slope updates and six radius updates. For the local test use scaled height steps of $1/500$ from zero through $.46$ and exponent breakpoints $1,1.15,1.20,1.23,1.24,1.25$. The smallest of the two endpoint margins over 1150 cells exceeds $.00003947$.

For the disk test start with height steps of $.01$ from $.46$ to $1.80$ and the full exponent interval. Bisect whenever the sufficient tests do not yet succeed, including a preliminary refinement when $H_1>1.25$ and the first column is insufficient. Failed cells must be covered by both children. For $0\le x\le4$ the exponential lies between its polynomial through degree 25 and that polynomial plus its last term times $x/(26-x)$ by geometric summation. The first column alone suffices on 90 rectangles. The other accepted subintervals of $M$ use two, three and four rows in 448, 583 and 309 cases, respectively. Each such rectangle also has a separate two-row check for $M\ge1/2$. All tests give strict contradictions, completing the proof.

### Reproduction of the appendix

Run the following commands from this article directory using Python 3.11 or later with assertions enabled.

    python -B trial.py
    python -B bounds.py

[trial.py](trial.py) and [expected output](trial.txt) | [bounds.py](bounds.py) and [expected output](bounds.txt)
