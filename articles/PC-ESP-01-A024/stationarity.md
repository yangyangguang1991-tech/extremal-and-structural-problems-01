# Excluding a stationary maximum just above exponent one

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Rational calculation](stationarity.py) · [Results](stationarity.txt) · [Ball calculation](stationarity-cross.py) · [Results](stationarity-cross.txt)

## Statement

In the notation of [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57) put
$$
 S(v)=\sinh(v)/v,\quad S(0)=1,\quad K_p(y)=\sup_f
 \frac{|f(iy)|^p}{S(\pi p y)\int_{\mathbb R}|f|^p},\qquad C_p=K_p(0).
$$
Here $f$ ranges over nonzero entire functions of exponential type at most $\pi$ in $L^p(\mathbb R)$. The following is a proposed exclusion. In each closed exponent interval **no positive global maximizing height** can lie at or below the listed bound. This is a statement about maxima. The [integral comparison](bridge.md) and the [large-height argument](matrix.md) are needed to infer the strict pointwise comparison.

| Exponents | Upper bound on the original height $y$ |
|---|---:|
| 1.060 to 1.100 | 0.145 |
| 1.100 to 1.150 | 0.130 |
| 1.150 to 1.200 | 0.109 |

This uses the variation and projection ideas in [A023](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A023/paper.md) and the paired zeros of its [supplement](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A023/paired.md). The argument below derives the radius directly from stationarity. It uses neither the numerical limiting profile nor the Green function calculation of A023. For context see the [announcement by Ortega-Cerdà, Radchenko and Seip](https://arxiv.org/pdf/2612.21879#page=4). No claim of priority is made.

## 1. A zero-free neighborhood from stationarity

Suppose such a maximum exists. Scale the coordinate by $\pi p$, so $Y=\pi p y$, the allowed type is $1/p$ and the normalizing integral is $J=\pi p/C_p$. In these coordinates the supremum of $|F(iY)|^p/S(Y)$ at integral $J$ is $K_p(y)/C_p$. Real evaluation bounds each such function by one on the line. The Bernstein growth bound and compactness on compact sets give an extremizer by Fatou's lemma and normalization. The value is nonzero. Rotate and average with $\overline{F(-\bar z)}$ to preserve that value without increasing the norm. Extremality forces equality. We now have a function symmetric about the imaginary axis. Write
$$
 u=p\log|F|,\qquad \ell=\coth Y-1/Y,\qquad
 u(iY)\ge\log S(Y),\quad u_t(iY)=\ell .
$$
The subscript $t$ denotes vertical differentiation. Indeed the quotient of this single function attains a maximum there. Throughout $0<Y\le0.55$.

There are no upper half-plane zeros, since replacing an upper zero by its conjugate would improve the value with unchanged boundary norm. The quotient $\Theta=F^*/F$ with $F^*(z)=\overline{F(\bar z)}$ has modulus at most one above the line. Here are details. By Bernstein, $t-u(x+it)$ is positive harmonic, or identically zero, for $t>0$. Its half-plane representation gives $u(x+it)=\delta t+P_t*u(x)$ with $\delta\le1$ and the normalized Poisson kernel $P_t$. The boundary measure has no singular part. It has smooth density away from the isolated real zeros, and logarithmic growth there excludes point masses. If $\delta<1$, multiplication by $e^{-i\eta z/p}$ for $0<\eta<\min(1,1-\delta)$ preserves the type bound in both half-planes and improves evaluation. Thus $\delta=1$. The logarithmic Poisson majorant for the bounded analytic function $e^{iz/p}F^*(z)$ gives the quotient bound.

Factor $F(z)=z^\nu G(z)$ with $G(0)\ne0$. The same quotient, up to a unimodular factor, is $G^*/G$. For each nonzero zero $w=a-ib$ counted with multiplicity let
$$
 x=Y^2/|w|^2,\qquad m=bY/|w|^2,\qquad z_w=x+2m,\qquad
 B=Y\,\partial_t\log|G|(0),\qquad B_0=B-\sum_w m .
$$
Here $b\ge0$ and $m^2\le x$. For any finite selection of lower zeros, divide the bounded quotient by the corresponding Blaschke factors at $\bar w$. The result is still contractive. Differentiation at zero in the inward direction gives $B\ge\sum m$ over the selection, since the logarithmic modulus derivatives are $-2B/Y$ and $-2b/|w|^2$ respectively. Thus $B_0\ge0$. The genus-one product for $G$ gives
$$
 Y\ell=p\nu+pB_0+p\sum_w\frac{x+m}{1+z_w}.
$$
Indeed each linear factor contributes the fraction and its compensating exponential contributes $-m$. The sums converge by the preceding bound and summability of the reciprocal squares. Since $Y\ell\le Y^2/3<p$, we have $\nu=0$. Change sign if necessary to arrange $F(0)>0$. From now on set $k=u_t(0)$, $d=k/Y$, so $B=dY^2/p$.

Each fraction is at least $m/(1+m)$ by $x\ge m^2$. Summing gives $pB/(1+B)\le Y\ell$. Also $(x+m)/(1+x+2m)\le Y^2/(3p)<1/2$ forces $x\le Y^2/(3p-Y^2)$ by clearing denominators. In particular every zero has modulus greater than $Y$.

## 2. A lower bound on the slope

Write $W=|F|^p$ on the line and $W_0=W(0)$. Symmetry gives $u_x(0)=0$. Use the variation $\Psi=(F'-F'(0)F/F(0))/z$, entire by removal and in the same space by Bernstein's derivative inequality outside the unit interval. Stationarity for this real variation gives
$$
 J(\ell-k)/Y=-\int_{\mathbb R}W'(s)/s\,ds
              =\int_{\mathbb R}(W_0-W(s))/s^2\,ds .
$$
In fact the logarithmic variation of the evaluation is $-(\ell-k)/Y$, and that of the integral is $J^{-1}\int W'(s)/s\,ds$. Hölder justifies differentiation for $p>1$. Integration by parts uses evenness and local smoothness at zero, local absolute continuity elsewhere and boundedness at infinity.

For $b>0$ insert $(1+b^2s^2)W(s)$ in the last integral and use $1-v\le-\log v$. The Poisson representation gives $\int(\log W_0-\log W(s))/s^2\,ds=\pi(1-k)$ by the boundary derivative. The integrand is bounded at zero and integrable at infinity by the logarithmic representation. Also $\int\log(1+b^2s^2)/s^2\,ds=2\pi b$ by integration by parts. Taking $b=\pi W_0/J$ gives
$$
 \ell/Y-d\le b(1-k)-b^2\le (1-dY)^2/4.
$$

Take $l\le p\le P$ from the table and $L\le Y\le H$, with $e=H^2$. The Euler product for $S$ gives
$$
 1/3-e/45\le\ell/Y\le g=1/3-L^2/45+2e^2/945,\quad
 \log S(Y)-Y\ell/2\ge .0051Y^4 .
$$
The first two estimates expand $2/(\pi^2n^2+Y^2)$ through the negative linear and positive quadratic terms in $Y^2$. The last uses $\log(1+t)-t/(1+t)\ge t^2/2-2t^3/3$ at $t=Y^2/(\pi n)^2$, giving $1/180-e/945>.0051$ after division by $Y^4$.

Set $D=l/(3l-e)$ and $V=De/l$. Then $d\le D$ by the bound on $B$ and $B\le V$. Since $DH<1$, a lower bound $K$ for $d$ starts at zero and can be updated by
$$
 K\gets 1/3-e/45-(1-KL)^2/4 .
$$
The first program uses five updates, including the initial value $1/12-e/45$.

## 3. Reflection pairs and the logarithmic remainder

Start $T=V$, so $x\le T$ at every zero. A zero off the imaginary axis has a partner $-\bar w$, so $2m\le B$. For axial zeros $x=m^2$. Multiplying the stationary identity by $1+T+B$ gives
$$
 (1+T+B)Y\ell\ \ge\ pB+p\sum_{\rm off}x+
 p\sum_{\rm axis}m\,\frac{T+B-m}{1+m}.
$$
Consequently one can repeatedly replace
$$
 T\gets\min\left\{T,\max\left(V^2,\frac e{2l}\big((1+T+Ke/l)g-K\big)\right)\right\}.
$$
Indeed the paired cost is at least $2px$ and the expression bounding it decreases with $d$ because $eg<l$. Also $m\le B\le V$. Including axial zeros now gives
$$
 p\sum_w |w|^{-2}\le b(d)=(1+T+de/l)g-d+d\max\{0,V-T/(1+V)\}.
$$
An axial term costs at least $pmT/(1+V)$ beyond its slope and contributes $pm^2$ to the sum before division by $Y^2$.

Define $J_0=T-T^2/(3(1+T+V))$. The product and the stationary identity give
$$
 u(iY)-u(0)-Y(\ell+k)/2
 =\frac p2\sum_w\left(\log(1+z_w)-m-\frac{x+m}{1+z_w}\right)
 \le Y^2 R(d),
$$
where
$$
 R(d)=\frac14\left[J_0\left(g-\frac d{1+T+V}\right)+\frac{2dT}{(1+T)^2}\right].
$$
For an axial zero the summand is $2\log(1+m)-m-m/(1+m)\le0$ by differentiation. For other zeros write $z=z_w$. The bound
$$
 \log(1+z)\le \frac{z(2+z)}{2(1+z)}-\frac{z^3}{6(1+z)^2}
$$
follows by differentiating the upper bound minus the logarithm, with derivative $z^3/(3(1+z)^3)$. Using $z^3=x^3+6xmz+8m^3$ bounds the summand by $J_0x/(2(1+z))+xm/(1+z)^2$. Here $z\le T+V$ off the axis and $x-x^2/(3(1+T+V))$ increases up to $T$. The sum of $px/(1+z)$ off the axis is at most $Y^2(g-d/(1+T+V))$ by reserving the slope terms, including $pm/(1+m)$ on the axis. For the mixed term use $x/(1+x)^2\le T/(1+T)^2$ and $p\sum m\le dY^2$.

## 4. A real projection at a displaced point

Write $F=F_1+iF_2$ with real entire components on the line and $\epsilon=J^{-1}\int|F|^{p-2}F_2^2$. Variation in the direction $F^*$ gives $1-2\epsilon=\Re(F^*(iY)/F(iY))$. The odd part of the same product gives
$$
 -\tfrac12\log|\Theta(iY)|
 =B_0+\tfrac12\sum_w\operatorname{arctanh}(2m/(1+x))\ge B/(1+T).
$$
All factors are finite since $Y<|w|$. Hence $\epsilon\ge E(B)=(1-e^{-2B/(1+T)})/2$.

Let $t\ge0$ have probability density proportional to $(1+t^2)^{-2-p/2}$, and put $m_t=\min(t,2)$. Then
$$
 \mathbb E\left[J^{-1}\int|F_1-tF_2|^p\right]=1-\frac{p\epsilon}{1+p},
 \qquad \mathbb E m_t^2\ge \frac1{1+P}-.078 .
$$
Symmetry gives equal integrals for both signs. Set $t=\tan\theta$ and average both signs. For $a^2+b^2=1$ the cosine density proportional to $\cos^{p+2}\theta$ gives mean $a^2+b^2/(1+p)$ for $|a+b\tan\theta|^p$ by a shift through a period of the absolute cosine and integration by parts. Apply this pointwise. The uncapped second moment is $1/(1+p)$. The excess over four decreases in expectation with $p$ by the decreasing density ratio. At one substitute $v=t/\sqrt{1+t^2}$ to get density $3(1-v^2)/2$, giving excess $8/\sqrt5-7/2<.078$.

Fix $c=.37$, let $s=cm_tY$, $r\ge2c\sqrt T$, $A=2cV/(1-r)$, with $r,A<1$. On the real segment to $s$ let $\alpha=-\arg F(s)$ starting with argument zero. We have
$$
 \frac{ks}{p(1+r^2/3)}\le\alpha\le\frac{ks}{p(1-r^2)},\quad
 \alpha\le A,\qquad u(s)\ge u(0)-\frac{s^2 b(d)}{2(1-r^2)} .
$$
Indeed the negative argument derivative at $v$ is $B_0/Y+\sum b/|v-w|^2$. The two factors $|w|^2/|v-w|^2$ for a reflection pair have mean at least $1/(1+v^2/|w|^2)$ by convexity. Their mean is at most the mean of $(1\pm v/|w|)^{-2}$ by maximizing the absolute real part. These bounds include the axial case. Average in $v$ using Jensen for the lower bound and integration for the upper one. The modulus estimate follows by pairing $s,-s$ in the product, using $|1-s^2/w^2|\ge1-s^2/|w|^2$ and symmetry.

Real evaluation of $F_1-tF_2$ at $s$ and $\log(\cos\alpha+t\sin\alpha)\ge -\alpha^2/(2-A^2)+\log(1+m_t\alpha)$ give
$$
 \log\left(1-\frac{p\epsilon}{1+p}\right)
 \ge u(0)+Y^2\left(\frac1{1+P}-.078\right)G(d),
$$
where the nonnegative gain is
$$
 G(d)=\frac{cd}{1+r^2/3+2cde/l}
 -\frac{c^2}2\left(\frac{b(d)}{1-r^2}
 +\frac{d^2}{l(1-r^2)^2(1-A^2/2)}\right).
$$
For the angular cost use $\cos\alpha\ge1-\alpha^2/2$ and $\tan\alpha\ge\alpha$. For the gain use $\log(1+v)\ge v/(1+v/2)$ and $m_t^2\le4$. This bounds the logarithm of each normalized integral below by $u(0)+m_t^2Y^2G(d)$. Apply Jensen to the logarithm of the mean. Nonnegativity follows from concavity and the two endpoint tests below.

## 5. The contradiction and its finite check

Combining the preceding bounds and the value at the maximum forces
$$
 \frac{f(B)}{Y^2}+\left(\frac1{1+P}-.078\right)G(d)-R(d)+.0051L^2\le0,
 \quad f(B)=-\log(1-pE(B)/(1+p))-pB/2.
$$
At fixed $Y,p$ this left side is concave in $d$. The logarithm acts on a sum of a positive constant and a positive exponential. Its negative is concave, and subtracting a linear term preserves concavity. The gain is concave and $R$ affine. At either endpoint $d=K,D$ put $t=de/l$, $v=(1+T+t+t^2/3)^{-1}$. We have
$$
 \frac{f(B)}{Y^2}\ge d\left(\frac v{1+P}-\frac12+\frac{lv^2t}{2(1+P)^2}\right).
$$
Indeed $f(0)=0$ and concavity make the secant slope $f(B)/B$ nonincreasing, so replace $B$ by $t\ge B$ in this secant. The equality $B/Y^2=d/p$ holds at the endpoint. Use $-\log(1-a)\ge a+a^2/2$ and $E(t)\ge tv$, the latter by $1/E(t)=1+\coth(t/(1+T))$ and $\coth z\le1/z+z/3$. No sign assumption on the secant is needed.

Run **python -B stationarity.py** with Python 3.10 or later and assertions enabled. The mesh is $1/400$ in $Y$, continuing to the first grid point above $(22/7)Py_{\max}$. Use four radius updates and round $\sqrt T$ up by taking the integer square root of $\lfloor10^{18}T\rfloor$ plus one, divided by $10^9$. The 554 cells have positive gain at both endpoints and a combined margin greater than $0.0002483$. This contradicts the necessary inequality, including for positive heights in the first cell.

Run **python -B stationarity-cross.py** with Python 3.11 and python-flint 0.9.0. This variant takes $c=3/8$, a grid of step $1/512$, six slope updates and five radius updates. It evaluates $E(t)$ directly with 160-bit balls, using $E(t)/t$ in place of $v$ in the endpoint bound. All 709 cells have margin greater than $0.0002613$. In either output the columns give the exponent endpoints and original upper height in thousandths, cell count, minimizing cell starting at zero and lower margin in billionths.

## 6. A direct radius bound

One can avoid the radius iteration. Let $X$ be the supremum of $Y^2/|w|^2$ over the zeros, taking $X=0$ if there are none. Section 1 ensures $X\le V$. In the reflection argument of Section 3 take the initial upper bound to be $X$ itself. Every axial contribution has $x\le V^2$. Each off-axis pair costs at least $2px$ after reserving the slope. Taking suprema gives
$$
 X\le\max\{V^2,\,e((1+X+Ke/l)g-K)/(2l)\}.
$$
If $X>V^2$, subtract the term in $X$ on the right. Since $eg<l$, both cases give the admissible bound
$$
 T=\max\left\{V^2,\frac{e((1+Ke/l)g-K)}{2l-eg}\right\}.
$$
The rest of the argument permits upward rounding of this bound. In the secant estimate the inequality for the hyperbolic cotangent gives the slightly larger admissible value
$$
 v=\left(1+T+t+\frac{t^2}{3(1+T)}\right)^{-1}.
$$

The [rational certificate](stationary_fixed.py) uses $c=93/250$ and divides $[0,(355/113)P y_{\max}]$ into 257, 251 and 211 equal parts in the three rows, respectively. It rounds seven slope updates down and the direct radius bound up to multiples of $10^{-10}$. It rounds the bound on $2c\sqrt T$ up to a multiple of $10^{-8}$. The [output](stationary_fixed.txt) gives the exponent endpoints and height in thousandths, the number of cells, a minimizing cell numbered from zero and lower bounds for the margin and gain in units of $10^{-10}$. The three lower bounds on the margin are $0.0011709799$, $0.0005821505$ and $0.0002740839$. Use Python 3.10 or later with assertions enabled.

~~~sh
python -B stationary_fixed.py
~~~
