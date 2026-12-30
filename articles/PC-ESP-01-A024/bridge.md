# Point evaluation between the local and large-height estimates

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Coefficients](kernels.json) · [First calculation](bridge.py) · [Results](bridge.txt) · [Second calculation](bridge-cross.py) · [Results](bridge-cross.txt)

## Proposed comparison

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ in $L^p(\mathbb R)$. Write
$$
 S(t)=\sinh(t)/t,\quad S(0)=1,\qquad
 K_p(y)=\sup_{0\ne F\in PW_\pi^p}\frac{|F(iy)|^p}{S(\pi p y)\int_{\mathbb R}|F|^p}.
$$
We propose the strict bound
$$
 K_p(y)<K_p(0)\qquad (1.060\le p\le1.963,\ y>0).
$$
The proof uses three other arguments in this article. The [small-height estimate](quadratic.md) supplies a direct inequality from $p=1.2$ upwards, subject to the curvature and real-extremizer results cited there. The [stationary exclusion](stationarity.md) handles small heights below $p=1.2$ by a different argument. The [large-height estimate](matrix.md) applies throughout. Sections 1 to 5 below give the intervening strict bounds using explicit trial functions, independently of these three inputs. Section 6 explains precisely how they combine.

This addresses the indicated interval of [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). Their question concerns the supremum over height. We do not establish monotonicity in height. [Ortega-Cerdà, Radchenko and Seip, p. 4](https://arxiv.org/pdf/2612.21879#page=4) report verifying the conjecture above two and at further unspecified exponents. Their [Theorem 1.2](https://arxiv.org/pdf/2612.21879#page=2) and the conformal maps cited in the [strip estimate](strip.md) enter the companion arguments. No priority claim is made. The conclusion is conditional on the analytic inputs stated here.

## 1. An upper test and a lower test

Use $v=2\pi y$, $u=2\pi x$, $q=p/(p-1)$ and
$$
 A(p,v)=\int_0^1 e^{-pvt}\,dt=\frac{1-e^{-pv}}{pv}=e^{-pv/2}S(pv/2).
$$
All norms below are with respect to $dx=du/(2\pi)$ on the line. For $F\in PW_\pi^p$ set $E(z)=e^{i\pi z}F(z)$. Boundedness on the real line and $p<2$ imply $F\in L^2$. By the Paley–Wiener theorem, using the Fourier factor $e^{2\pi ixt}$ for inversion, $E$ has spectrum in $[0,1]$. Thus
$$
 E(iy)=\int_{\mathbb R}E(x)K_v(2\pi x)\,dx,\qquad
 K_v(u)=\frac{1-e^{-v-iu}}{v+iu}+\text{corrections}.
$$
The leading term is the Fourier integral of $e^{-vt}$ on $[0,1]$ with the negative sign in the phase. The corrections have the same convention and are supported in frequency outside the open unit interval. This is a bilinear pairing by Plancherel. Possible shared endpoints are null sets.

For any real trial $T$ of the same type with $T(0)=1$ write $I_p=\int|T|^p$ and $N_q=\int|K_v(2\pi x)|^q\,dx$. All test integrals will be finite. The real evaluation lower bound $K_p(0)\ge1/I_p$ and Hölder give the desired strict comparison whenever
$$
 \frac{\log A(p,v)-\log I_p-(p-1)\log N_q}{p}>0.
$$
Indeed the upper bound on $K_p(y)$ is $N_q^{p-1}/A(p,v)$. Below we keep an explicit positive margin.

## 2. A continuous rectangle from finitely many norms

In one row let $a\le p\le b$ and set $s=1/p$. Use **the same** $T$ for the entire row and the same correction coefficients for both exponents at each height node. The function $\log\|T\|_p+\log\|K_v\|_q$ is convex in $s$ by Hölder since $1/q=1-s$. For
$$
 B(s,v)=s\log A(1/s,v)
$$
the second derivatives in $s$ and $v$ are $v^2s^{-3}\operatorname{Var}(t)$ and $s^{-1}\operatorname{Var}(t)$, respectively, under the probability density proportional to $e^{-vt/s}$ on $[0,1]$. This variance is at most $1/12$. Indeed at $z=v/(2s)>0$ it equals $(1/z^2-1/\sinh^2 z)/4$. For $z^2<3$, the series $\sinh^2 z$ is bounded above by $z^2/(1-z^2/3)$ since successive coefficient ratios are at most $1/3$. For $z^2\ge3$ drop the subtracted term.

A twice differentiable function whose second derivative is bounded above by $M$ lies at most $M h^2\lambda(1-\lambda)/2$ below its chord on a segment of length $h$ at fraction $\lambda$. Subtract a quadratic of curvature $M$ to see this. Thus from the lesser of the two endpoint margins in Section 1 subtract
$$
 b^3 v^2(1/a-1/b)^2/96.
$$
Any strictly positive lower bound $\rho$ on the difference is a uniform margin at the node. In particular the norm $D_p(v)$ of evaluation $F\mapsto E(iv/(2\pi))$ satisfies
$$
 \log D_p(v)+\log\|T\|_p\le B(1/p,v)-\rho .
$$

For fixed $p$, $\log D_p(v)$ is convex in $v$. Indeed horizontal translations and multiplication by a constant phase preserve the input norm, so the node bounds apply along the two full horizontal lines. Apply the three-lines theorem on the strip to each $E$ of input norm one, bounded there by Bernstein growth, then take the supremum. The kernel is allowed to change between nodes. Two consecutive node bounds with margins $\rho_0,\rho_1$ therefore suffice throughout their interval if
$$
 (\sqrt{\rho_0}+\sqrt{\rho_1})^2>b(v_1-v_0)^2/24 .
$$
For $0<\lambda<1$ divide the interpolated margin by $\lambda(1-\lambda)$. The quotient $\rho_0/\lambda+\rho_1/(1-\lambda)$ has minimum equal to the left side. At the two endpoints use the node bounds themselves.

## 3. Real trials and their integrals

The data in [kernels.json](kernels.json) contain one array per exponent row. The first three fields are $1000a,1000b,H$ as integers, where $H$ is a harmonic cutoff. The last field lists arrays starting with $1000y$ followed by integer correction coefficients in units of $10^{-11}$. Define
$$
 d=(1/a+1/b-1)/2,\qquad
 P_d(x)=\frac{\Gamma(1+d)^2}{\Gamma(1+d+x)\Gamma(1+d-x)}
       =\prod_{j\ge1}(1-x^2/(j+d)^2).
$$
The product follows from Euler's gamma limit. Since $d>0$, comparing absolute values with $\sinh(\pi|x|)/(\pi|x|)$ shows that $P_d$ is entire of type at most $\pi$. When $a\ge1.4$ use $T=P_d$. Otherwise move the first five positive zeros and their negatives, setting $\tau_j=j+d-dw_j/500$ and
$$
 T(x)=P_{d+5}(x)\prod_{j=1}^5(1-x^2/\tau_j^2).
$$
Use $w=(53,31,22,17,14)$ for $a<1.2$, $(48,27,19,15,12)$ for $1.2\le a<1.3$ and $(43,24,17,13,10)$ for $1.3\le a<1.4$. The type bound persists and $T(0)=1$.

For integer $L\ge 60$ let $Q$ be the product of $(L^2/\tau_j^2-1)/(L^2/(j+d)^2-1)$ over the moved roots, or one for an empty product. These ratios decrease beyond $L$. Reflection of the second gamma factor gives
$$
 |T(x)|\le Q\,\frac{\Gamma(1+d)^2}{\pi}
 |\sin(\pi(x-d))|\,(x-d)^{-1-2d}\qquad(x\ge L).
$$
Indeed $\Gamma(x+1+d)/\Gamma(x-d)$ is the $(1+2d)$th moment of a unit-rate gamma variable of mean $x-d$. Jensen gives the required lower bound. Put $w=p(1+2d)>1$. An upper bound on the integral of $|T|^p$ on the positive tail is
$$
 \left(Q\Gamma(1+d)^2/\pi\right)^p 2^{-p/2}
 (L-d)^{-w}\left(1+\frac{L-d}{w-1}\right).
$$
Use the left envelope on each period of the absolute sine and Jensen on its squared magnitude. Sum by the first term and the integral of the decreasing envelope.

On $[0,L]$ the first calculation uses trapezoids of width $h=1/n$. The derivative of $|T|^p$ is locally absolutely continuous for $p>1$, including across zeros. Its second derivative is at least $-p|T|^{p-1}|T''|$ almost everywhere. The integral minus the trapezoidal estimate on $[c,c+h]$ integrates this derivative against $-(x-c)(c+h-x)/2$. The upper error is therefore at most $p\pi^2 h^2 I_p/16$ on the positive half by Hölder, evenness and Bernstein's derivative inequality. Add the positive tail, double and divide by $1-p\pi^2h^2/8$. For $a<1.906$ use $(n,L)=(256,224)$, otherwise $(384,256)$. For $P_e$ the recurrence from $x$ to $x+1$ multiplies by $(e-x)/(1+e+x)$.

The second calculation at $(n,L)=(320,216)$ or $(448,288)$ uses the same split in $a$. It evaluates $P_d$ at positive and negative half-mesh points through $L+h/2$ in absolute value, replacing the first five factors directly when applicable. Their denominators are checked away from zero. Between nodes interpolate $T$ linearly, keeping $T$ beyond the last node. The interpolation error has $L^p$ norm at most $h^2\|T''\|_p/8$. Indeed on each segment the absolute Dirichlet Green kernel has row and column integrals at most $h^2/8$, so the estimate follows by Hölder and integration. By convexity the integrated interpolant power is bounded by the staggered trapezoids plus both tails from $L$. Divide by $(1-\pi^2h^2/8)^p$ by the triangle inequality.

## 4. The dual functions

The following order specifies every column after the height in [the coefficient table](kernels.json). For each integer $j=0,\ldots,H$, use the ordered pair of functions
$$
 e^{iju}\frac{c}{c-iu},\qquad e^{-i(1+j)u}\frac{c}{c+iu}
$$
for each $c$ in the ordered list $(.25,.65,1.6,3.8,9,24,65,200,700)$ at $j=0$ and $(1,6,40,250)$ at $j>0$. Immediately after these pairs for each $j>0$, use
$$
 e^{iju}\frac{c(1-e^{-c-iu})}{c+iu},\qquad
 e^{-i(1+j)u}\frac{c(1-e^{-c+iu})}{c-iu}
$$
for $c=2,8,70,500$ in that order. Multiply each column by its signed coefficient and add all $18+16H$ terms to the leading kernel. All coefficients are real. Each kernel satisfies $K_v(-u)=\overline{K_v(u)}$ and has decay $O(1/|u|)$.

For the first pair, integrating $c e^{-ct}$ on $t\ge0$ with the corresponding oscillations gives frequencies in $(-\infty,-j]$ and $[1+j,\infty)$ in the negative phase convention. For the second pair integrate over $0\le t\le1$, giving $[-j,1-j]$ and $[j,1+j]$. Thus every correction is admissible. The coefficients are fixed rational witnesses. They were selected by minimizing sampled powers with damped Newton steps and then rounding. Neither minimization nor accuracy of the sampling enters the proof.

### Interpolation in the central part

Multiply the kernel by $e^{iu/2}$ without changing its absolute value. In the uncentered sum write each term after expanding the numerators as $w e^{-iju}/(c+\sigma iu)$, where $\sigma=\pm1$ and $w$ includes its coefficient. At positive $u$ and to its right the absolute second derivative of the centered term is bounded by
$$
 |w|D(\lambda^2+2\lambda D+2D^2),
 \qquad D=(c^2+u^2)^{-1/2},\qquad \lambda=|j-1/2|.
$$
This follows by the product rule. For the two leading terms together also use $1/12$, the integral of $(t-1/2)^2$ over $[0,1]$, by the leading Fourier representation. Take the smaller of these two bounds for that part. Add the remaining absolute bounds.

Write $M$ for this upper bound on a cell of width $h$ in $u$. If the endpoint magnitudes are $U,V$ then linear interpolation at fraction $s$ gives an absolute upper bound
$$
 (1-s)U+sV+4s(1-s)\eta,\qquad \eta=Mh^2/8 .
$$
The complex remainder follows by integration against the nonnegative Dirichlet kernel for the second derivative. Replacing $4s(1-s)$ by one and using convexity gives the mean power bound $((U+\eta)^q+(V+\eta)^q)/2$. Alternatively apply convexity also to the last summand with weight $4s(1-s)$ between errors zero and $\eta$. Integration gives
$$
 \frac{U^q+V^q+2(U+\eta)^q+2(V+\eta)^q}{6}.
$$
The two programs use the first and second formula respectively. Multiply each mean by $h/\pi$ to include both signs and convert to $dx$.

Let $m=H$ except that $m=2$ for $a\ge1.906$. In the following rows the endpoints refer to $x$. A row $(L,R,n,k)$ uses $mn$ segments per unit and recomputes $M$ at the left end of every block of length $1/k$. The bound remains valid until the next block since the bounds decrease to the right.
$$
 \begin{aligned}
 \text{First run } & (0,1,512,32),\ (1,4,160,8),\ (4,16,80,2),\ (16,64,32,1),\\
 \text{Second run } & (0,1,576,48),\ (1,3,192,16),\ (3,12,96,4),\ (12,60,40,2).
 \end{aligned}
$$

### Oscillatory tails

Starting at integer $L$ use an integer block length $h$, this time in $x$. Freeze all denominators at the midpoint $u_*=\pi(2L+h)$ and leave the oscillations untouched. This gives a trigonometric polynomial $Z$ with frequencies from $-H$ to $H+1$ in the negative phase convention. With $u_0=2\pi L$ the absolute error is bounded by
$$
 B_0=\pi h\sum\frac{|w|}{\sqrt{c^2+u_0^2}\sqrt{c^2+u_*^2}}.
$$
Use the difference of reciprocals. The first calculation enlarges this bound by replacing $u_*$ with $u_0$ in the denominator. For any upper bound $U$ on the mean of $|Z|^q$ over a full period, the two reflected blocks contribute at most $2h(U^{1/q}+B_0)^q$ by Minkowski.

For $2<q<4$ interpolate the second and fourth moments by Hölder with weights $(4-q)/2$ and $(q-2)/2$. Parseval gives the second moment as the sum of squared moduli of the coefficients. The fourth moment is the square of that sum plus twice the sum of squared moduli of all positive-lag autocorrelations. For $q\ge4$ take an integer $D$ with $2D\ge q$ and use the $2D$th moment raised to $q/(2D)$. The moment of order $2D$ is the exact mean on $D(2H+1)+1$ equally spaced phases since no nonzero harmonic in $|Z|^{2D}$ has that many cycles. The first program uses these formulas with $h=\max(1,\lfloor L/(48\min(2,m))\rfloor)$, starting at 64 and continuing to the first endpoint at least 131072.

The second program forms the coefficients of $Z^k$ by ordinary polynomial convolution after a frequency shift. The sum of their squared moduli is the moment of order $2k$. Interpolate between orders $2k$ and $2k+2$ at $k=\lfloor q/2\rfloor$, with weight $q/2-k$ on the higher order. It uses $h=\max(1,\lfloor L/87\rfloor)$ from 60 through the first endpoint at least 150000. For either calculation, from the final endpoint $L$ to infinity on both sides use
$$
 \frac{2L}{q-1}\left(\frac{\sum |w|}{2\pi L}\right)^q ,
$$
which follows by dropping $c^2$ in all denominator moduli squared.

## 5. Reproduction

Use CPython 3.11 with python-flint 0.9.0, assertions enabled, and [the unmodified coefficient table](kernels.json) next to both scripts. Run
~~~sh
python -B bridge.py
python -B bridge-cross.py
~~~
The first and second programs use 112-bit and 144-bit Arb arithmetic. The outputs list $1000a$, $1000b$, $H$, first and last $1000y$, node count, minimum lower bound on $\rho$ in billionths and minimum lower bound on the strict height inequality difference in billionths. The first program floors a lower endpoint and subtracts another unit. The second uses a floating-point proposal and proves its lower direction in ball arithmetic. Rounding choices for moment indices are checked against the actual exponents.

The 38 exponent intervals contain 230 height nodes and 192 height intervals. In [the first output](bridge.txt) the smallest node and interval bounds in billionths are 67928 and 248134. In [the second output](bridge-cross.txt) they are 71829 and 263788. Both computations use the same rational coefficients and analytic criterion. They test different integration grids, representations of the trial and tail moments.

## 6. Coverage and conclusion

The table below combines adjacent rows with identical height endpoints. All intervals are closed. The lower and upper heights in each row are the boundaries of the comparison just proved. They refer to the original $y$.

| Exponents | Lower height | Upper height |
|---|---:|---:|
| 1.060 to 1.100 | 0.145 | 0.274 |
| 1.100 to 1.150 | 0.130 | 0.272 |
| 1.150 to 1.200 | 0.109 | 0.268 |
| 1.200 to 1.250 | 0.058 | 0.254 |
| 1.250 to 1.320 | 0.066 | 0.254 |
| 1.320 to 1.400 | 0.075 | 0.258 |
| 1.400 to 1.440 | 0.080 | 0.258 |
| 1.440 to 1.500 | 0.080 | 0.251 |
| 1.500 to 1.660 | 0.085 | 0.246 |
| 1.660 to 1.740 | 0.085 | 0.240 |
| 1.740 to 1.810 | 0.076 | 0.228 |
| 1.810 to 1.860 | 0.071 | 0.228 |
| 1.860 to 1.906 | 0.071 | 0.225 |
| 1.906 to 1.937 | 0.068 | 0.215 |
| 1.937 to 1.963 | 0.061 | 0.215 |

For $1.2\le p\le1.963$, the lower height is at most the radius in [the translated quadratic argument](quadratic.md). Compare using the row coordinate $1024(p-1)$. In every row the upper height reaches at least the required threshold in [the large-height argument](matrix.md). At a shared boundary take the larger small-height radius or the smaller large-height threshold. These comparisons prove the result on this first exponent range.

For $1.06\le p\le1.2$ suppose some positive height has value at least $K_p(0)$. The comparison above and the large-height bound exclude all heights at or above the listed lower endpoint for the given exponent. There must then be a **positive** global maximizing height at or below that endpoint. Indeed $K_p$ is continuous on compact height intervals by uniform derivative bounds on the unit ball from real evaluation, Bernstein growth and Cauchy's estimate. If the maximum equals $K_p(0)$, the hypothesized positive height already attains it. A larger maximum cannot occur at zero. The first three rows are now excluded by [the stationary argument](stationarity.md), with either applicable conclusion at a shared endpoint. This proves the proposed comparison on the entire interval subject to the stated inputs.

At $p=2$ the normalized ratio is identically one by the Hilbert space reproducing kernel. The proof above concerns the range strictly below two indicated at the start. Other exponent ranges in the collection have their own hypotheses and evidence.

## 7. A quantitative bound inside the listed height intervals

For every row of the table in Section 6, including its boundaries, the endpoint enclosures of the first calculation give
$$
\frac{K_p(y)}{K_p(0)} < \exp(-119/10^6).
$$
Here both the exponent and the height must be in that row. The bound does not extend down to height zero. This comparison on the listed rectangles uses the primal and dual tests of Sections 1 to 5. It does not require the stationary exclusion or the two estimates outside these rectangles.

For a single exponent row $[a,b]$ before grouping, let $x,z$ denote certified lower margins at two consecutive nodes of heights $y_0,y_1$ in the original coordinate. The margins already include the exponent interpolation loss of Section 2. Put
$$
C=\frac{b}{24}\left(2\cdot\frac{355}{113}(y_1-y_0)\right)^2,\qquad
Q(t)=(1-t)x+tz-Ct(1-t).
$$
At $y=(1-t)y_0+ty_1$ the height interpolation of Section 2 gives
$$
\log\|T\|_p+\log D_p(2\pi y)
\le B(1/p,2\pi y)-Q(t)
$$
because $\pi<355/113$. The test at zero and the definition of $D_p$ then give $\log(K_p(y)/K_p(0))\le-pQ(t)$. The least value of $Q$ on the unit interval occurs at
$$
t_*=\max\{0,\min\{1,(C+x-z)/(2C)\}\}.
$$
A second test for a proposed lower bound $d\le\min(x,z)$ is
$$
C\le x+z-2d
\quad\text{or}\quad
(C-x-z+2d)^2\le4(x-d)(z-d).
$$
Indeed, for interior $t$ divide $Q(t)-d$ by $t(1-t)$. The infimum of $(x-d)/t+(z-d)/(1-t)$ is the square of the sum of the two square roots. This remains true if a term vanishes, by passage to an endpoint.

All 192 rational minima are positive. The smallest value of $aQ(t_*)$ is
$$
\frac{18560480375006445071}{155514366064000000000000}>\frac{119}{10^6}.
$$
It occurs on the exponent row $[1.950,1.963]$ between $y_0=0.061$ and $y_1=0.065$. This is the minimum of the computed lower bounds. No assertion about the location of an extremizer follows.

In the A024 directory with [margins.py](margins.py) run `python -B margins.py` to check the rational steps, and `python -B margins.py --recompute` to verify all endpoint scores by ball arithmetic. The second command uses the integration functions of the first calculation and requires python-flint 0.9.0. Each line of [margins.txt](margins.txt) gives the two exponent endpoints in thousandths followed by the node lower bounds in billionths, in the order of [kernels.json](kernels.json). The rational check also compares the subdivisions with the adjacent height estimates at their breakpoints and on each complementary interval. That comparison checks coverage given those estimates.
