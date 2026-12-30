# Evaluation near the real axis from the inverse map on a strip

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Rational bounds](strip.py) · [Output](strip.txt) · [Ball arithmetic](strip-cross.py) · [Output](strip-cross.txt)

## Scope

For entire functions of type at most $\pi$ with finite real-line $p$-power integral write
$$
 S(t)=\sinh(t)/t,\quad S(0)=1,\quad
 K_p(y)=\sup_{f\ne0}\frac{|f(iy)|^p}{S(\pi p y)\int_{\mathbb R}|f|^p},\quad M=1/K_p(0).
$$
Let $\phi$ be the real even minimizer with $\phi(0)=1$. Write $H=-\phi''(0)$ and $\Lambda=\pi^2/3-H$. We propose
$$
 \Lambda>\frac{2613}{2500}(2-p)\quad(1<p<2),\qquad
 K_p(y)<K_p(0)\quad(1.06\le p\le1.963,\ 0<y\le6\cdot10^{-15}).
$$
The last two rows of the radius table give $0<y\le 0.0002$ for $1.90\le p\le1.963$, with a further improvement to $0.0003$ from $1.95$. Heights here are unscaled. The [upper height table](matrix.md) leaves intermediate heights untreated.

The question is [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The assumptions on the conformal maps and the zero asymptotic are those of [Ortega-Cerdà, Radchenko and Seip](https://arxiv.org/pdf/2612.21879#page=11), with their [periodic map](https://arxiv.org/pdf/2612.21879#page=16). We use the normalizations and arguments of [the local proof](axis.md) and [the inverse-map estimate](ray.md). The [announcement of additional cases](https://arxiv.org/pdf/2612.21879#page=4) does not identify every exponent. No priority is asserted.

## 1. An integral for the inverse slope

Put $h=p-1$, $x=2-p$, $a(Y)=\phi(iY)$ and $T(Y)=S(\pi Y)$. As in Sections 1 and 3 of the local proof, $M\ge1$ and the positive zeros $\tau_n$ satisfy $\tau_n\ge n$. The products give $a(Y)\le T(Y)$ and $a(t)/a(Y)\le T(t)/T(Y)$ whenever $t\ge Y>0$, by comparing the factors in each quotient.

Write $\Psi(iY)=u+i\pi/2$ and $Z=\Psi^{-1}$. With $A(Y)$ from Section 1 of the inverse-map estimate we have $du/dY=1/(YA(Y))$ and $e^{-u}=M A(Y)/(\pi Y a(Y)^p)$. Differentiate the latter exponential as a function of $u(Y)$. Since $u\to+\infty$ as $Y\to+\infty$, integration gives
$$
 I_p(Y)=\int_Y^\infty\frac{dt}{t^2a(t)^p},\qquad
 e^{-u}=\frac M\pi I_p(Y),\qquad
 B(u,0)=\Im Z'(u+i\pi/2)=Y^2 a(Y)^p I_p(Y).
$$
Replacing $a$ by $T$ and taking exponent two gives the explicit integral $I_*(Y)=\pi(\coth(\pi Y)-1)$. Thus $I_p(Y)\ge I_*(Y)T(Y)^x$, so
$$
 Y\ge\frac1{2\pi}\log(1+2e^u T(Y)^x).
$$
The right side is increasing in $Y$ and in $u$. Iteration starting at zero gives successive lower bounds.

On $[Y,\infty)$ take a random variable $t$ of density $1/(I_*(Y)t^2T(t)^2)$. The product comparison gives
$$
 B(u,0)\ge \frac{m}{2\pi}\,\mathbb E\left(\frac{T(t)}{T(Y)}\right)^x,
 \qquad m=1-e^{-2\pi Y}.
$$
The logarithm of $T$ is convex since $(\log T)''=Y^{-2}-\pi^2/\sinh^2(\pi Y)>0$. Set $k=x(\pi\coth(\pi Y)-1/Y)$. Then $0\le k<\pi$ and the power in the expectation is at least $e^{k(t-Y)}$. The survival function of $t-Y$ at $r\ge0$ equals
$$
 \frac{e^{2\pi Y}-1}{e^{2\pi(Y+r)}-1}\ \ge\ m e^{-2\pi r}.
$$
Integrating the derivative of the exponential against this lower bound yields
$$
 B(u,0)\ge b(Y,x)=\frac{m}{2\pi}\left(1+\frac{mk}{2\pi-k}\right).
$$
This lower bound increases with both $Y$ and $x$.

## 2. The strip and its boundary measure

Let $B(u,v)=\Im Z'(u+i\pi/2+iv)$. The image of $\Psi$ contains the full strip $|v|<\pi/2$ in these coordinates. The function $B$ is positive harmonic there, as $Z'=G(Z)/M$ with positive imaginary part. We claim
$$
 B(u,v)\ge \cos(v) B(u,0)\qquad (|v|<\pi/2).
$$
Map the strip to the right half-plane by $\zeta=\exp(u+iv)$. For $d=e^u$ the Poisson kernel at the boundary ordinate $t$ is proportional to $d\cos v/(d^2+t^2-2dt\sin v)$. Average at $v$ and $-v$, using symmetry of $B$ across the center line. Convexity of the reciprocal gives at least $\cos v$ times the center kernel. The nonnegative linear term satisfies equality.

For $s>0$ let $\Upsilon(is)=u+i(p-1)\pi/2$. The periodic formula gives $e^u=\sinh^p(\pi s)/\mathbb E|\sin(\pi t)|^p$, where the average is against the period-one Poisson kernel at $is$. Its second moment of the sine is $(1-e^{-2\pi s})/2$ by the first Fourier coefficient. Jensen's inequality gives
$$
 u\ge\frac p2\log\left(\frac{e^{2\pi s}-1}{2}\right).
$$
These periodic values are interior to the strip. Integrate vertically from the center to obtain, with $P=Z\circ\Upsilon$,
$$
 \Re P(is)=\int_0^{x\pi/2} B(u,-v)\,dv
 \ge b(Y,x)\sin(x\pi/2).
$$
Here $Y$ corresponds to $u$ on the center line. When $u>0$ the right half-plane argument of [Section 2](ray.md) also gives the factor $u\arctan(x\pi/(2u))$ in place of the sine. Use the larger factor. As functions of $x$, both factors are concave in $x$ and vanish at zero. The second increases with $u$ by its integral representation.

## 3. A finite lower estimate for the curvature

Use the 32 closed intervals $p_0=1+i/32\le p\le p_1=p_0+1/32$ for $0\le i<32$, intersected with $1<p<2$. Put $X=2-p_0$ and $x_0=2-p_1$. Partition the positive half-line from $1/32$ onwards using the left endpoints
$$
 j/32\ (1\le j\le32),\quad 1+j/8\ (1\le j\le16),\quad
 3+j/2\ (1\le j\le10),\quad 10,12,14,16 .
$$
Denote these points by $s_j$ in increasing order and append infinity. For each interval use the lower bound $u_j$ in Section 2 at $s_j$, taking $p_0$ for a nonnegative logarithm and $p_1$ otherwise. Use $u_j,x_0$ in three iterations of the inequality of Section 1 starting at zero, obtaining $Y_j$. Multiply $b(Y_j,x_0)$ by the larger available factor of Section 2 at $X,u_j$ to give $v_j$.

The ratio of each concave factor to $x$ is decreasing. Therefore $\Re P(is)\ge (x/X)v_j$ on the whole interval. By the positive harmonic representation in [the local proof](axis.md), the linear coefficient of $\Re P$ is one. The boundary density is $\Re P(is)$ at these interior image points, with the same values at negative ordinates. Dropping the remainder of the measure gives
$$
 d_n=\frac2\pi\sum_j v_j\big[\arctan(s_{j+1}/n)-\arctan(s_j/n)\big],
 \qquad \tau_n\ge n+(x/X)d_n .
$$
The function $t\mapsto n^{-2}-(n+t)^{-2}$ is increasing and concave for $t\ge0$ and vanishes at zero. Thus
$$
 \frac{\Lambda}{x}\ge \frac2X\sum_{n=1}^{24}\left(\frac1{n^2}-\frac1{(n+d_n)^2}\right)>\frac{51}{50}.
$$
The last inequality is checked for every cell in both programs. The positive zeros omitted from the sum have nonnegative contributions.

## 4. Separate estimates for the even and odd errors

Take $0<y\le0.001$ and $0.06\le l\le h\le g\le0.963$. Choose an extremizer $F=U+iV$ with real even $U$, real odd $V$, $F(iy)>0$ and $\int|F|^p=M$. Write
$$
 R=F-\phi,\quad e=1-U(0),\quad D^2=M^{-1}\int |F|^{-x}V^2,\quad
 r=\Vert R\Vert_p/M^{1/p},\qquad w=\Vert U-\phi\Vert_p/M^{1/p}.
$$
In the definition of $D$ set the integrand equal to zero where $F=0$. In the proof of Section 4 of [the local estimate](axis.md), keeping the norm of each segment point instead of the sum of endpoint norms gives
$$
 2e\ge h r^2,\qquad 2e\ge D^2+h w^2,\qquad \Vert V\Vert_p/M^{1/p}\le D.
$$
Indeed for $J=F$ or $U$, put $R_J=J-\phi$ and $f_t=\phi+tR_J$. Pointwise second variation of $|z|^p/p$ and integration give a remainder at least
$$
 h\int_0^1(1-t)\int_{\mathbb R} |f_t(s)|^{-x}|R_J(s)|^2\,ds\,dt
 \ge \tfrac h2 M^{1-2/p}\Vert R_J\Vert_p^2 .
$$
A segment crossing zero has an integrable second derivative since $x<1$. The zero segment contributes zero. The inequality follows from Hölder and $\Vert f_t\Vert_p\le M^{1/p}$. The linear part integrates to $-Me$. For $J=U$, the additional loss $(M-\int|U|^p)/p$ is at least $MD^2/2$ by the tangent inequality at $|F|^2$. This gives the second estimate.

Using real evaluation for each derivative and Bernstein's inequality gives
$$
 0\le F(iy)-\phi(iy)\le -e+D\sinh(\pi y)+w(\cosh(\pi y)-1).
$$
Cauchy–Schwarz yields $\sqrt{2e}\le2\sqrt{\sinh^2(\pi y)+(\cosh(\pi y)-1)^2/h}\le6.3 y$. Here $\sinh(\pi y)\le3.142 y$ and $\cosh(\pi y)-1\le5y^2$ by their series. Hence $r\le6.3y/\sqrt l$.

## 5. Two bounds for the first derivative

Let $c=6.3(1+\pi/2)/\sqrt l$ and $b=e^{-2|\cdot|}*(|R|+|R'|/2)$. The proof of [Section 4 of the slope estimate](ray.md) gives $b\ge |R|$, $|b'|\le2b$ and $\Vert b\Vert_p/M^{1/p}\le cy$. If $R=0$ all first derivative estimates are immediate. Otherwise $b>0$. The aim is to find a bound $|V'(0)|\le D L$.

For the first thirteen rows use the cutoff $m b$ of that proof. It gives
$$
 L=\sqrt{hH(1+1/m)^x}+(\pi+2g)(mcy)^h .
$$
For the final four rows take $1-l\le\alpha<l$. The inequality $(1+z)^x\le1+(x/\alpha)z^\alpha$ for $z\ge0$ follows by subadditivity at exponent $\alpha$ and concavity at $x/\alpha$. Integrating by parts in the reproducing identity for $V'$ and applying Cauchy–Schwarz gives the squared slope bound
$$
 L^2=\frac{h^2}{M}\int |\phi|^{-2x}|F|^x(\phi')^2
 \le hH+\frac{x h^2}{\alpha M}\int b^\alpha |\phi|^{h-1-\alpha}(\phi')^2 .
$$
For the term independent of $b$, use $h\int |\phi|^{-x}(\phi')^2=MH$. The second is finite by the following calculation. Integrate the derivative of $\operatorname{sgn}(\phi)|\phi|^{h-\alpha}$ against $b^\alpha\phi'$. Using $|(b^\alpha)'|\le2\alpha b^\alpha$ gives
$$
 (h-\alpha)\int b^\alpha|\phi|^{h-1-\alpha}(\phi')^2
 \le \int b^\alpha|\phi|^{h-\alpha}(|\phi''|+2\alpha|\phi'|)
 \le M(\pi^2+2\alpha\pi)(cy)^\alpha .
$$
The last estimate is Hölder with exponents $p/\alpha,p/(h-\alpha),p$ corresponding to powers summing to $\alpha+(h-\alpha)+1=p$, followed by Bernstein. Both integrations by parts use compact cutoffs increasing to one. The terms with differentiated cutoffs tend to zero by integrability of $b^\alpha|\phi|^{h-\alpha}|\phi'|$ and $|\phi|^h |V|$. The power functions are locally absolutely continuous at the simple zeros because $h>\alpha$. The nonnegative integral converges by monotone convergence. This first proves the weighted estimate, which in turn justifies the integration against $V$.

## 6. Local certificate

A row specifies $1000l,1000g,m,n,k,v$ with radius $Y_*=n\,10^{-k}$. For $m>0$ use $\beta=v/10^5$. For $m=0$ use $\alpha=v/1000$. At common endpoints either row applies.

| $1000l$ | $1000g$ | $m$ | $n$ | $k$ | $v$ |
|---:|---:|---:|---:|---:|---:|
| 60 | 65 | 4 | 6 | 15 | 68547 |
| 65 | 70 | 3 | 3 | 14 | 65589 |
| 70 | 80 | 3 | 1 | 13 | 63595 |
| 80 | 100 | 4 | 9 | 13 | 62353 |
| 100 | 125 | 3 | 3 | 11 | 56855 |
| 125 | 150 | 3 | 8 | 10 | 54638 |
| 150 | 200 | 3 | 3 | 9 | 48135 |
| 200 | 250 | 3 | 7 | 8 | 45969 |
| 250 | 300 | 3 | 4 | 7 | 42206 |
| 300 | 400 | 3 | 8 | 7 | 37399 |
| 400 | 500 | 3 | 4 | 6 | 32602 |
| 500 | 600 | 3 | 1 | 5 | 28453 |
| 600 | 700 | 3 | 2 | 5 | 27492 |
| 700 | 800 | 0 | 3 | 5 | 550 |
| 800 | 900 | 0 | 9 | 5 | 640 |
| 900 | 950 | 0 | 2 | 4 | 650 |
| 950 | 963 | 0 | 3 | 4 | 680 |

Set $A=51/50$ and $X_0=1-g$. For $m>0$ let $E=g(3.29-AX_0)$ and $J=\sqrt{E(1+(1-l)/m)}$. Check $mcY_*<1$ and $(\pi+2g)(mcY_*)^l<\beta X_0$. The respective error bounds are
$$
 Q=\begin{cases}
 E/m+2J\beta+(1-l)\beta^2,&m>0,\\
 g^2(\pi^2+2\alpha\pi)(cY_*)^\alpha/(\alpha(l-\alpha)),&m=0 .
 \end{cases}
$$
These give $L^2\le hH+xQ$ by Section 5, using $(1+1/m)^x\le1+x/m$. Each row verifies
$$
 Q+\frac{(120+25/l)Y_*^2}{X_0}<(1+l)A-1/200.
$$
In particular $L<4$ since $H\le3.29$ and $Q<2.04$.

Retain the linear term from $V$ in Section 4. The remaining odd terms cost at most $6Dy^3$. For $\phi(iy)$ the remainder after the second degree is at most $5y^4$ by Bernstein and the hyperbolic cosine series. Maximizing over $D,w$ gives
$$
 F(iy)\le1+Hy^2/2+5y^4+\tfrac12 y^2(L+6y^2)^2+25y^4/(2h).
$$
Use $\log S(t)\ge t^2/6-t^4/72$ and $\log F(iy)\le F(iy)-1$. The coefficient of $y^2$ after division by $py^2/2$ from all remainder terms is bounded by $10+12L+36y^2+25/h+\pi^4p^3/36<120+25/l$. It follows that
$$
 \frac2{py^2}\log\frac{K_p(y)}{K_p(0)}
 \le -p\Lambda+xQ+(120+25/l)y^2<-x/200 .
$$

## 7. Arithmetic and limitations

Run **python -B strip.py** with Python 3.10 or later. This calculation uses fractions and integers. Inverse tangents reduce by reciprocation and angle subtraction to arguments of absolute value at most one half. Alternating sums of 19 and 20 terms enclose the result. Machin's identity gives the endpoints for $\pi$. Ten terms of the sine series give a lower bound on $[0,\pi/2]$. The lower and upper exponential bounds use repeated squaring of $1+t/2^{58}$ and $1/(1-t/2^{58})$ respectively, rounding outwards in units of $10^{-32}$.

For the logarithm, extract an integral power of two and use 25 terms of the positive series for $2\operatorname{arctanh}((z-1)/(z+1))$ on $1\le z<2$, rounding down. Use the same series at two for a lower bound on $\log 2$. For negative binary exponents use the upper bound $0.694$, since the exponential series at $0.694$ through degree five exceeds two. Integer square roots enclose the radicals. Raising positive quantities to the power 1000 removes the fractional powers in the radius tests. Lines labeled C give a cell index and a lower bound in millionths. Lines labeled R give the exponent endpoints in thousandths of $h$, then the two radius integers.

Run **python -B strip-cross.py** with Python 3.11 and python-flint 0.9.0. This uses 160-bit balls. It sums the jumps of $v_j$ from an initial zero against $\arctan(n/s_j)$ and evaluates the local powers by exponentiation of logarithms. Its C lines give the coefficient enclosures. Its R lines give the margin before deducting $1/200$. Both programs establish the finite inequalities only. These local estimates alone do not treat intermediate heights.

## 8. A sharper curvature bound

The curvature argument admits a stronger estimate on the full open interval $1<p<2$. Under the conformal mapping hypotheses in Sections 1 and 2,
$$
\frac{\pi^2}{3}+\phi''(0)>\frac{2613}{2500}(2-p).
$$
The radius estimates in Sections 4 to 6 use only the weaker constant $51/50$.

Divide $[1,2]$ into 96 equal closed cells and intersect each with $(1,2)$. Retain the notation $p_0,p_1,X,x_0$ of Section 3. The left endpoints of the boundary intervals are the following 219 numbers in increasing order. The last interval extends to infinity.
$$
\begin{aligned}
&j/96 &&(1\le j\le96),\\
&1+j/24 &&(1\le j\le48),\\
&3+j/6 &&(1\le j\le30),\\
&8+j/2 &&(1\le j\le16),\\
&16+2j &&(1\le j\le24),\\
&80,\ 100,\ 140,\ 200,\ 400. &&
\end{aligned}
$$
For each left endpoint use the lower value $u_j$ in Section 3. Starting at zero, apply the increasing lower bound for $Y$ in Section 1 eight times. Every iterate is a lower bound by induction, even on the last exponent cell where $x_0=0$. Form $v_j$ as in Section 3 using the eighth iterate. The factor from the right half-plane is used only when $u_j>0$. The lower bound $\Re P(is)\ge xv_j/X$ holds on the entire boundary interval by the monotonicity and concavity already proved.

For $1\le n\le48$ let $d_n$ be the sum in Section 3 on this mesh. For a finite boundary interval $[s,t]$ its angle is
$$
\arctan(t/n)-\arctan(s/n)=\arctan\!\left(\frac{n(t-s)}{n^2+st}\right).
$$
The final angle is $\arctan(n/400)$. In particular, the neglected boundary measure on $(0,1/96)$ and its reflection have nonnegative contributions. Retaining the first 48 terms in the zero sum, concavity gives
$$
\frac{\Lambda}{x}\ge\frac{2}{X}\sum_{n=1}^{48}
\left(\frac{1}{n^2}-\frac{1}{(n+d_n)^2}\right)
\ge\frac{1045223}{10^6}>\frac{2613}{2500}.
$$
The penultimate inequality uses the smallest of the 96 rational lower bounds. The rational program computes the individual angles above and rounds the final lower bounds down in millionths. Each F line starts with a zero-based cell index and gives eight successive bounds. The ball program integrates by summing the jumps of the boundary data against $\arctan(n/s_j)$, starting with boundary value zero. It locates the smallest enclosure in the cell $1<p\le1+1/96$ with value $1.04523210979667833$ to the precision shown. The difference between this value and the rational lower bound comes from the outward rounding in the two calculations. Both computations use the commands in Section 7.
