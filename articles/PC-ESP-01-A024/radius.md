# A larger uniform interval at real evaluation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Base result](axis.md) · [Arithmetic](radius.cjs) · [Record](radius.txt)

## Claim

Use the notation, zero comparison and conformal inputs of [the local argument](axis.md), in particular the two maps of [Ortega-Cerdà, Radchenko and Seip](https://arxiv.org/pdf/2612.21879). We obtain
$$
 \Lambda=\frac{\pi^2}{3}+\phi''(0)>\frac{2-p}{32}\quad(1<p<2).
$$
For $1.06\le p\le1.963$ this gives the stated comparison for all $0<y\le10^{-39}$ by Section 4 and $0<y\le10^{-80}$ by Section 3 in the original height variable. The radius is a lower bound on the interval covered by this argument. It does not reach the large-height estimate.

## 1. A longer segment for the inverse map

It suffices to consider $\Lambda<1/32$. For all $Y>0$ the product and $\tau_n\ge n$ give
$$
 S(\pi Y)(1-Y^2\Lambda/2)\le\phi(iY)\le S(\pi Y).
$$
Indeed each relative loss in the quotient of the two products is $(n^{-2}-\tau_n^{-2})Y^2/(1+Y^2/n^2)$. The total bounds the loss of their product from above.

For $1/2\le s\le3/2$, write $\Upsilon(is)=u+i(p-1)\pi/2$. As in Section 2 of the base result,
$$
 e^u=\frac{\pi(\sinh\pi s)^p}{|H_p(is)|},\qquad
 \pi/4<|H_p(is)|<2.2 .
$$
For the upper estimate use the unweighted mean at most $2/\pi$ of $|\sin(\pi x)|^p$, the factor $\pi$ in the kernel and $\coth(\pi/2)<1.1$. Thus $u>1$ since $\pi\sinh(\pi/2)/2.2>e$.

With $Z(u+i\pi/2)=iY$ we have
$$
 e^u=\frac{\pi Y\phi(iY)^p}{M A(Y)},\qquad 1/5<Y<5/2 .
$$
For $Y\le1/5$, use $\phi(iY)\le\exp(\pi^2Y^2/6)<1.08$ by the upper product and $M A(Y)\ge1-\pi Y$. This gives $e^u<2$. At $Y=5/2$ the lower product gives $\phi(iY)>0.9 S(5\pi/2)>2\sinh(3\pi/2)$, since $\sinh(5\pi/2)/\sinh(3\pi/2)>e^\pi>21$. The product for $\phi$ increases on this ray. Using $M A(Y)\le2$ therefore excludes every $Y\ge5/2$ by the upper estimate $e^u\le4(\sinh(3\pi/2))^p$.

The probability density $|\phi|^p/M$ is at most one. For the increasing function of absolute value $x^2/(x^2+Y^2)$ its expectation is at least the integral against the indicator of $[-1/2,1/2]$. To see this, subtract the value at $1/2$ and use the sign of the density difference on each side of the interval boundary. It follows that
$$
 \Im Z'(u+i\pi/2)=Y A(Y)
 \ge\frac{Y}{3+12Y^2}>\frac1{32}.
$$
Here the denominator of the integrand on the interval was bounded above by $1/4+Y^2$. The final function has its minimum on the closed range at an endpoint.

## 2. Harnack on the entire right half-plane

The harmonic function $h=\Im Z'$ is positive in the right half-plane of the image coordinate. For $w=u+i\pi/2$ and $v\ge0$, Harnack in that half-plane gives
$$
 \frac{h(w-iv)}{h(w)}\ge
 \frac{\sqrt{4u^2+v^2}-v}{\sqrt{4u^2+v^2}+v}
 =\exp(-2\operatorname{arsinh}(v/(2u)))\ge e^{-v}.
$$
Indeed the disk map sending $w$ to zero sends $w-iv$ to modulus $v/\sqrt{4u^2+v^2}$. Since $\Re Z(w)=0$, integrate down to the periodic ordinate. Concavity of $1-e^{-v}$ gives
$$
 \Re P(is)>\frac{1-e^{-(2-p)\pi/2}}{32}>\frac{0.79(2-p)}{32}.
$$
At the positive real argument one the representation for $\Re P$ now yields
$$
 \tau_1-1>\frac{2(0.79)(2-p)}{32\pi}
       \int_{1/2}^{3/2}\frac{ds}{1+s^2}>\frac{2-p}{125}.
$$
The integral is $\arctan(4/7)>0.515$ and both signs of the segment contribute by reflection. The function $x\mapsto 2(1-(1+x/125)^{-2})$ is concave and vanishes at zero. Its value at one exceeds $1/32$. Apply it to $x=2-p$ and use just the first zero in the curvature gap.

## 3. Separate thresholds in the derivative estimate

Let $x=2-p$, $\eta=1/800$, and set
$$
 b=\begin{cases}x/160,& p\le1.10,\\ x/1300,& p>1.10,\end{cases}
 \qquad \delta=b^{2/(p-1)} .
$$
If $0<y\le10^{-80}$, then $12y/\sqrt{p-1}\le\eta\delta$. To check this, $\sqrt{p-1}/9600>1/40000$. On the intervals ending at $1.10,1.20,1.963$ use respectively $b\ge9/1600,8/13000,37/1300000$ and exponents bounded by $100/3,20,10$. The [integer checks](radius.cjs) cube the first comparison before clearing denominators.

In the notation of Section 4 of the local argument, the real-line bound on $F-\phi$ is $12y/\sqrt{p-1}$. On $|\phi|>\delta$ use $|F|\le(1+\eta)|\phi|$. The clipped and residual terms in the derivative estimate give
$$
 |V'(0)|\le DL,\quad
 L=L_0+\pi 4^{1/q}b,\quad
 L_0=\sqrt{(p-1)H(1+\eta)^x},\qquad q=p/(p-1).
$$
In particular $L^2<(p-1)H+0.028x$. Indeed
$$
 L_0^2-(p-1)H\le (p-1)Hx/800
$$
by concavity. For $p\le1.10$ the upper bounds on $L_0$ and the additive term are $0.575$ and $0.0224x$, using $4^{1/11}<1.14$. For $p>1.10$ they are $1.82$ and $0.00484x$. Expanding the two squares with $H\le\pi^2/3<3.3$ and $x^2\le x$ proves the claim.

The second derivative error is at most $12\pi^2 y/\sqrt{p-1}$ and the cubic remainder is at most $6y^3$. Their total inside the quadratic coefficient after extracting $y^2/2$ is less than $0.001x$ since $x\ge0.037$. Maximize $-D^2/2+yDL$ as before to obtain
$$
 F(iy)\le1+\frac{y^2}{2}(pH+0.029x).
$$
Consequently
$$
 \log(K_p(y)/\mathcal C_p)
 \le -\tfrac12p y^2(p\Lambda-0.029x)+22y^4<0.
$$
In the last step $p\Lambda-0.029x>(1/32-0.029)x$. Run **node radius.cjs** for the scalar comparisons. They do not verify the conformal mapping inputs or the functional inequalities of the base result.

## 4. A moving threshold for the derivative

The following refinement enlarges the common interval to $0<y\le 10^{-39}$. It uses the real identities, the gap of Section 2 and the preliminary bounds from Section 4 of [the base argument](axis.md). It does not require the constant cutoff of Section 3. Write $h=p-1$, $x=1-h$ and $q=p/h$. Keep $B=\operatorname{sgn}(\phi)|\phi|^h$, $F=U+iV$ and $D^2=M^{-1}\int |F|^{-x}V^2$, with zero integrand at zeros. In the following estimates $0<y\le10^{-9}$.

Put $R=F-\phi$. The Hessian bound and the estimate for $1-U(0)$ give
$$
 M^{-1/p}\|R\|_p\le 12y/\sqrt h.
$$
If $R=0$, then $V=0$ and the derivative estimate below is immediate. Otherwise put
$$
 J(t)=\tfrac12 e^{-|t|},\qquad b=160J*(|R|+|R'|).
$$
Then $b>0$, $|b'|\le b$ almost everywhere, and $b\ge160|R|$. For the last inequality integrate the derivative of $e^{-t}R(s+t)$ over $t\ge0$ at each fixed $s$. Repeat for $e^{-t}R(s-t)$ and take the average of the two absolute bounds. The endpoint at infinity vanishes since $R$ is bounded. Young's convolution inequality and the $L^p$ Bernstein inequality give
$$
 M^{-1/p}\|b\|_p\le 160(1+\pi)\,12y/\sqrt h.
$$

Set $B_1=\operatorname{sgn}(\phi)(|\phi|^h-b^h)_+$ and $B_2=B-B_1$. Both lie in $L^q$. On each compact interval $b$ is bounded below by a positive number, so the positive-part rule applies away from the singularity at $\phi=0$ and $B_1$ vanishes near that singularity. Almost everywhere,
$$
 B_1'=\mathbf1_{\{|\phi|>b\}}
 \left(h|\phi|^{-x}\phi'-h\operatorname{sgn}(\phi)b^{h-1}b'\right).
$$
On the indicated set $|F|\le(161/160)|\phi|$. The energy identity and weighted Cauchy–Schwarz therefore give
$$
 \frac hM\int_{|\phi|>b}|\phi|^{-x}|\phi' V|
 \le D\sqrt{hH(161/160)^x}.
$$
Indeed the two squared integrands after splitting are $|\phi|^{-x}(\phi')^2$ and $|\phi|^{-x}V^2$, with integrals bounded by $MH/h$ and $MD^2(161/160)^x$.

The second term of the derivative $B_1'$ has modulus at most $hb^h$ and $|B_2|\le b^h$. Use $M V'(0)=\int B V'$ and integrate the $B_1$ term by parts. Cutoffs tending to one with derivatives bounded by a constant divided by their support radius are legitimate because $B_1V$ is integrable and both terms of $B_1'V$ are absolutely integrable by the bounds above and Hölder. Using $\|V'\|_p\le\pi\|V\|_p$, $\|V\|_p\le M^{1/p}D$ and $\|b^h\|_q=\|b\|_p^h$ gives
$$
 |V'(0)|\le D L,\qquad
 L=\sqrt{hH(161/160)^x}+(\pi+h)(160(1+\pi)\,12y/\sqrt h)^h.
$$
In particular the residual has exponent $p-1$ in $y$. The norm of the error controls the threshold itself. No estimate of the measure of a small-value set of $\phi$ is used.

### Arithmetic and comparison

In the table $l,u$ bound $1000h$. Each row proves comparison up to and including $10^{-k}$ in the original height coordinate. Use the larger interval at a common endpoint. Here $B_*$ is an integer bound, unrelated to the function $B$.

| $l$ | $u$ | $C$ | $B_*$ | $J_*$ | $k$ |
|---:|---:|---:|---:|---:|---:|
| 60 | 65 | 32474 | 465 | 3186 | 39 |
| 65 | 70 | 31200 | 483 | 3064 | 37 |
| 70 | 80 | 30065 | 516 | 2860 | 35 |
| 80 | 100 | 28123 | 577 | 2537 | 32 |
| 100 | 125 | 25154 | 645 | 2240 | 27 |
| 125 | 150 | 22499 | 706 | 2017 | 23 |
| 150 | 200 | 20538 | 815 | 1691 | 21 |
| 200 | 250 | 17787 | 912 | 1459 | 17 |
| 250 | 300 | 15909 | 999 | 1282 | 15 |
| 300 | 400 | 14523 | 1153 | 1024 | 14 |
| 400 | 500 | 12577 | 1289 | 837 | 12 |
| 500 | 600 | 11250 | 1412 | 692 | 11 |
| 600 | 700 | 10269 | 1525 | 573 | 10 |
| 700 | 800 | 9508 | 1630 | 473 | 10 |
| 800 | 900 | 8894 | 1729 | 387 | 9 |
| 900 | 950 | 8385 | 1777 | 347 | 9 |
| 950 | 963 | 8161 | 1789 | 337 | 9 |

Let $\beta=J_*/10^5$. The [integer program](radius.cjs) checks
$$
 \begin{aligned}
 C&\ge 160(1+22/7)\,12/\sqrt{l/1000},\quad C10^{-k}<1,\\
 (B_*/1000)^2&\ge3.3(u/1000)(161/160),\\
 3.3(u/1000)/160+2(B_*/1000)\beta+\beta^2&<0.032,\\
 (22/7+u/1000)(C10^{-k})^{l/1000}&<\beta(1-u/1000).
 \end{aligned}
$$
For the final inequality all factors are positive, so raising to power 1000 clears the fractional power. Thus the first term in $L$ is at most $B_*/1000$ and the second is less than $\beta x$. By concavity $(161/160)^x\le1+x/160$. Expanding the square and using $x^2\le x$ gives $L^2<hH+0.032x$.

The second derivative and the Taylor remainder cost less than $512y<0.001x$ in the quadratic coefficient. Maximizing over $D$ as in Section 3 gives
$$
 \log(K_p(y)/\mathcal C_p)
 \le-\tfrac12 p y^2(p\Lambda-0.033x)+22y^4<0.
$$
Indeed $p\Lambda-0.033x>(1.06/32-0.033)x=x/8000$ and $22y^2<0.037/16000$. All 17 rows overlap at their boundaries. Their smallest guaranteed radius is $10^{-39}$, and the final three reach $10^{-9}$. There is still an interval between these local results and [the estimates at larger heights](matrix.md).
