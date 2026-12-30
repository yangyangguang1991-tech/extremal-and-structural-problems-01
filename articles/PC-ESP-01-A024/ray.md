# An inverse-map slope bound and a larger interval at real evaluation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Rational calculation](ray.py) · [Output](ray.txt) · [Ball calculation](ray-cross.py) · [Output](ray-cross.txt)

## Statement and dependencies

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ whose restrictions to the real line belong to $L^p$. For $1<p<2$ put
$$
 S(t)=\sinh(t)/t,\quad S(0)=1,\quad
 K_p(y)=\sup_{0\ne f\in PW_\pi^p}
 \frac{|f(iy)|^p}{S(\pi p y)\int_{\mathbb R}|f|^p},\qquad M=1/K_p(0).
$$
Let $\phi$ minimize the real integral at $\phi(0)=1$, with $H=-\phi''(0)$ and $\Lambda=\pi^2/3-H$. Under these hypotheses we obtain the bounds
$$
 \Lambda>\tfrac35(2-p)\quad(1<p<2),\qquad
 K_p(y)<K_p(0)\quad(1.06\le p\le1.963,\quad0<y\le 2\cdot10^{-16}).
$$
The table below gives larger radii at many exponents. Together with the [large-height estimate](matrix.md) this leaves an interval of intermediate heights open. Heights are measured before scaling.

This note concerns [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). We use the conformal maps of [Ortega-Cerdà, Radchenko and Seip](https://arxiv.org/pdf/2612.21879#page=11) in the normalization of [the base proof](axis.md), Sections 1 and 3. In particular we use the zero comparison and the harmonic representation proved there. The [announcement on page 4](https://arxiv.org/pdf/2612.21879#page=4) does not enumerate all additional exponents. No priority claim is made.

## 1. A derivative bound independent of the upper height

Write $x=2-p$, $h=p-1$, and let $\tau_n$ be the increasing positive zeros of $\phi$. Recall that $\tau_n\ge n$ and
$$
 \phi(iY)=\prod_{n\ge1}(1+Y^2/\tau_n^2),\qquad
 A(Y)=\frac1M\int_{\mathbb R}\frac{t^2}{t^2+Y^2}|\phi(t)|^p\,dt .
$$
For $Y>0$, put $w=\Psi(iY)=u+i\pi/2$, $Z=\Psi^{-1}$. The identities in the base proof read
$$
 e^u=\frac{\pi Y\phi(iY)^p}{M A(Y)},\qquad
 \frac{du}{dY}=\frac1{Y A(Y)},\qquad \Im Z'(w)=Y A(Y).
$$
In particular $u$ increases strictly. Logarithmic differentiation of the first identity gives
$$
 \frac1{YA(Y)}
 \le p\pi\coth(\pi Y)+\frac{3-p}{Y}.
$$
Indeed the logarithmic derivative of the product is bounded by that of $S(\pi Y)$ term by term. The series converges locally uniformly by comparison with $\sum n^{-2}$. The derivative of the integrand defining $A$ has magnitude at most $2/Y$ times that integrand. Dominated differentiation on compact subintervals gives $-A'/A\le2/Y$.

The right side decreases in $Y$ and increases in $p$, since $\pi Y\coth(\pi Y)>1$. We therefore need only a lower bound for $Y$ at a prescribed abscissa. The probability density $|\phi|^p/M$ is bounded by one. As the weight in $A$ increases with absolute value, comparison with unit density on $[-1/2,1/2]$ gives
$$
 M A(Y)\ge A(Y)\ge D(Y)=1-2Y\arctan(1/(2Y)).
$$

## 2. A symmetric estimate in the right half-plane

The function $B(u,v)=\Im Z'(u+i\pi/2+iv)$ is positive harmonic for $u>0$ by the image inclusion and $\Psi'=M/G$ with $\Im G>0$. It is even in $v$, since $Z$ takes the center line to the imaginary axis. We claim
$$
 B(u,v)\ge B(u,0)\frac{u^2}{u^2+v^2}.
$$
Use the positive harmonic representation on a half-plane, with a nonnegative linear term in $u$ and Poisson kernels. Average the representation at $v$ and $-v$. For each boundary ordinate $t$ the average of the two reciprocal denominators is at least
$$
 \frac1{u^2+t^2+v^2}\ge\frac{u^2}{u^2+v^2}\frac1{u^2+t^2}.
$$
This is the arithmetic-harmonic mean inequality followed by multiplication of positive denominators. The linear term satisfies the same bound.

Let $P=Z\circ\Upsilon$ on the first quadrant, extended to the right half-plane as in the base proof. For $s\ge0.30$ write $\Upsilon(is)=u+i(p-1)\pi/2$. Here $\sinh(\pi s)>1$. The periodic formula and the upper Poisson kernel bound $\coth(\pi s)$, with unweighted sine-power mean at most $2/\pi$, give
$$
 e^u\ge U(s)\sinh(\pi s)^{p-1},\qquad
 U(s)=\frac\pi2\sinh(\pi s)\tanh(\pi s).
$$
In particular $u>0$. Integrate downwards from the center by $x\pi/2$, using $\partial_v\Re Z=-\Im Z'$. Since the center value is purely imaginary,
$$
 \Re P(is)\ge B(u,0)\,u\arctan(x\pi/(2u))
 \ge x B(u,0)\,u\arctan(\pi/(2u)).
$$
The last step uses concavity of the arctangent on the positive ray. The function $u\arctan(\pi/(2u))$ increases, as seen by writing it as the integral of $u^2/(u^2+v^2)$ on $[0,\pi/2]$.

## 3. From boundary intervals to the first thirty zeros

Use triples $(s_j,Y_j,u_j)$ in the two programs. Every integer in their 34 triples is divided by 1000. The first lower endpoint is $0.30$ and the last upper endpoint is infinity. Check
$$
 \sinh(\pi s_j)>1,\quad U(s_j)>e^{u_j}>1,\quad
 S(\pi Y_j)<\sinh(\pi s_j),\quad
 \sinh(\pi Y_j)<U(s_j)D(Y_j).
$$
For $s\ge s_j$ the previous section gives $u>u_j$. At $Y_j$ the first formula of Section 1 is at most $\sinh(\pi Y_j)S(\pi Y_j)^{p-1}/D(Y_j)$ because $\phi(iY_j)\le S(\pi Y_j)$. This is strictly below the periodic exponential by the four checks. Monotonicity in $Y$ therefore gives $Y>Y_j$ at the periodic abscissa.

Fix $l\le h\le g$ with $0\le l<g\le1$. Define
$$
 B_j=\frac{u_j\arctan(\pi/(2u_j))}
 {(1+g)\pi\coth(\pi Y_j)+(2-g)/Y_j},\qquad
 c_n=\frac2\pi\sum_j B_j\left[\arctan(s_{j+1}/n)-\arctan(s_j/n)\right].
$$
The last angle is $\pi/2$. The preceding estimates give $\Re P(is)\ge x B_j$ on the interval beginning at $s_j$. The base proof gives a positive harmonic representation of $\Re P$ with linear coefficient one, reflection symmetry and boundary density $\Re P(is)$ on the intervals used here. The density applies since the periodic image lies in the interior of the inverse domain there. Integrating the Poisson kernels on both signs and discarding the rest yields $\tau_n\ge n+xc_n$.

Since $H=2\sum_n\tau_n^{-2}$, we have
$$
 \Lambda/x\ge L(l,g)=\frac2{1-l}\sum_{n=1}^{30}
 \left(\frac1{n^2}-\frac1{(n+(1-l)c_n)^2}\right).
$$
Each summand before dividing by $x$ is increasing and concave in $x$ and vanishes at zero. Thus the upper endpoint $1-l$ gives a lower ratio. All discarded summands are nonnegative. The rational calculation gives $L(0,1)>0.603269$.

## 4. A moving cutoff at the new radii

The notation for the extremizer is that of [the local proof](axis.md), Section 4. For $0<y\le10^{-5}$ take $F=U_0+iV$ extremal at $iy$ with $\int |F|^p=M$ and $F(iy)>0$. On the line $U_0,V$ are real and respectively even and odd. Put $e=1-U_0(0)$, $R=F-\phi$, $D_0^2=M^{-1}\int |F|^{-x}V^2$, with zero integrand at zeros. We use
$$
 \Vert V\Vert_p/M^{1/p}\le D_0,\quad D_0^2\le2e,\quad
 \max(\Vert R\Vert_\infty,\Vert R\Vert_p/M^{1/p})\le 12y/\sqrt h .
$$
These follow from the Hessian estimate and $\sqrt e\le6y$ in the base proof, valid for $y\le1/100$. We adapt [the moving cutoff](radius.md), with a kernel of integral one and a different rate of decay. For $m>0$ set
$$
 b=m\,e^{-2|\cdot|}*(|R|+|R'|/2).
$$
If $R=0$ then $V=0$ and the derivative estimate below holds directly. Otherwise $b>0$, $|b'|\le2b$ and $b\ge m|R|$. For the last assertion integrate the derivative of $e^{-2t}R(s\pm t)$ on each positive half-ray and average the two triangle inequalities. Young's inequality and Bernstein give
$$
 \Vert b\Vert_p/M^{1/p}\le C y,\qquad C=12m(1+\pi/2)/\sqrt l .
$$
Here and below the positive lower endpoint $l$ is taken from the table.

For the real representing function $B_0=\operatorname{sgn}(\phi)|\phi|^h$, put $B_1=\operatorname{sgn}(\phi)(|\phi|^h-b^h)_+$ and $B_2=B_0-B_1$. Integrate the $B_1$ part of $M V'(0)=\int B_0 V'$ by parts. On $|\phi|>b$ we have $|F|\le(1+1/m)|\phi|$. Using $h\int|\phi|^{-x}(\phi')^2=MH$ and weighted Cauchy–Schwarz for that part gives
$$
 |V'(0)|\le D_0 L_*,\qquad
 L_*=\sqrt{hH(1+1/m)^x}+(\pi+2g)(Cy)^h .
$$
Indeed the derivative of the cutoff contributes at most $2h b^h$ in absolute value and $|B_2|\le b^h$. Apply Hölder with $q=p/h$, using $\Vert b^h\Vert_q=\Vert b\Vert_p^h$ and $\Vert V'\Vert_p\le\pi\Vert V\Vert_p$. The positive part is locally absolutely continuous since $b$ is positive on each compact set. Smooth cutoffs tending to one are justified by integrability of $B_1 V$ and of both terms of $B_1'V$.

## 5. Scalar certificate

Each row gives $1000l,1000g,1000A,m,n,k,10000\beta$. Here $A$ is a lower bound for $L(l,g)$, distinct from the integral $A(Y)$. The proposed range in a row is $0<y\le Y_*=n\,10^{-k}$. Take the larger radius at common endpoints.

| $1000l$ | $1000g$ | $1000A$ | $m$ | $n$ | $k$ | $10000\beta$ |
|---:|---:|---:|---:|---:|---:|---:|
| 60 | 65 | 831 | 5 | 2 | 16 | 5891 |
| 65 | 70 | 830 | 5 | 1 | 15 | 5671 |
| 70 | 80 | 827 | 5 | 5 | 15 | 5593 |
| 80 | 100 | 822 | 6 | 4 | 14 | 5289 |
| 100 | 125 | 817 | 5 | 2 | 12 | 4870 |
| 125 | 150 | 813 | 5 | 7 | 11 | 4658 |
| 150 | 200 | 801 | 6 | 3 | 10 | 4167 |
| 200 | 250 | 794 | 5 | 9 | 9 | 3845 |
| 250 | 300 | 787 | 5 | 7 | 8 | 3646 |
| 300 | 400 | 766 | 6 | 1 | 7 | 2995 |
| 400 | 500 | 755 | 5 | 8 | 7 | 2720 |
| 500 | 600 | 744 | 5 | 2 | 6 | 2269 |
| 600 | 700 | 733 | 5 | 4 | 6 | 2095 |
| 700 | 800 | 723 | 5 | 6 | 6 | 2022 |
| 800 | 900 | 714 | 6 | 5 | 6 | 2023 |
| 900 | 950 | 717 | 5 | 6 | 6 | 1969 |
| 950 | 963 | 721 | 5 | 6 | 6 | 1843 |

Set $E=g(3.29-A(1-g))$ and $J=\sqrt{E(1+(1-l)/m)}$. Check $L(l,g)>A$, $CY_*<1$ and
$$
 (\pi+2g)(CY_*)^l<\beta(1-g),
$$
$$
 \frac E m+2J\beta+(1-l)\beta^2+
 \frac{(12\pi^2/\sqrt l+12)Y_*+44Y_*^2}{1-g}
 <(1+l)A-0.001 .
$$
Indeed $hH\le E$ since $\pi^2/3<3.29$. Concavity gives $(1+1/m)^x\le1+x/m$. The first term of $L_*$ is at most $J$ and the second is at most $\beta x$. Squaring gives $L_*^2-hH\le x(E/m+2J\beta+(1-l)\beta^2)$.

The real-line bound on $R$ and Bernstein give $|R''(0)|\le12\pi^2 y/\sqrt l$. The Taylor remainder after the second degree is at most $6y^3$ because $\Vert F\Vert_\infty\le1$ on the line. Maximizing $-D_0^2/2+yD_0 L_*$ gives
$$
 F(iy)\le1+\tfrac12 y^2\left(H+L_*^2+(12\pi^2/\sqrt l+12)y\right).
$$
Using $\log S(v)\ge v^2/6-v^4/72$ and $(\pi p)^4/72<22$,
$$
 \log\frac{K_p(y)}{K_p(0)}
 \le\frac{p y^2}2\left(-p\Lambda+L_*^2-hH+(12\pi^2/\sqrt l+12)y+44y^2\right)
 <-\frac{0.001}2 p x y^2 .
$$
The minimum radius among the seventeen closed exponent intervals is $2\cdot10^{-16}$. The last two intervals reach $6\cdot10^{-6}$.

## 6. Independent arithmetic

Run **python -B ray.py** with Python 3.10 or later. It uses rational arithmetic with outward rounding to units of $10^{-32}$ at selected steps. For arctangents it reduces to absolute argument at most one half by reciprocal and angle subtraction. Alternating partial sums of 25 and 26 terms enclose the value. Machin's identity supplies $\pi$. The exponential at $t\ge0$ is enclosed by raising $1+t/2^{62}$ and $1/(1-t/2^{62})$ to the power $2^{62}$ with outward rounding. The residual comparison uses integer powers after clearing the denominator 1000. Integer square roots give outward endpoints.

Run **python -B ray-cross.py** with Python 3.11 and python-flint 0.9.0. This uses 160-bit balls and the telescoping sum of jumps of $B_j$ times $\arctan(n/s_j)$, beginning from zero. It evaluates the residual by logarithm and exponential. Both methods give $L(0,1)>0.603269$. The smallest verified surplus before subtracting 0.001 in the seventeen tests exceeds 0.00295. The first output gives exponent endpoints, downward-rounded curvature and surplus in millionths, then the radius mantissa and decimal exponent. The second gives the corresponding enclosures. Neither calculation establishes the external conformal results or controls the untreated heights.