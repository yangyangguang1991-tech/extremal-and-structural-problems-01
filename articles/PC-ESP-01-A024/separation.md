# Separating the real and imaginary losses at a point of evaluation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Integer check](separation.py) · [Output](separation.txt) · [Ball check](separation-cross.py) · [Output](separation-cross.txt)

## Statement

For entire functions of exponential type at most $\pi$, set
$$
 S(t)=\sinh(t)/t,\quad S(0)=1,\qquad
 K_p(y)=\sup_{0<\Vert f\Vert_p<\infty}
 \frac{|f(iy)|^p}{S(\pi p y)\int_{\mathbb R}|f|^p}.
$$
We propose the strict comparison $K_p(y)<K_p(0)$ throughout
$$
 1.06\le p\le1.963,\qquad 0<y\le0.017.
$$
Individual bounds below reach $0.045$. This extends the [central difference estimate](difference.md). The [upper thresholds](matrix.md) still leave intermediate heights open in this treatment of [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57).

The proof assumes the real minimizer results and curvature bound from the [axis](axis.md) and [strip](strip.md) arguments. In particular it uses the conformal maps in [Ortega-Cerdà, Radchenko and Seip, Sections 3 and 6](https://arxiv.org/pdf/2612.21879#page=11). Their [announcement](https://arxiv.org/pdf/2612.21879#page=4) does not list the full range of additional cases. No priority claim is made.

## 1. Two parts of the norm deficit

Fix $1<p<2$ in the stated range. Let $\phi$ be the even real minimizer with $\phi(0)=1$ and write
$$
 M=\int|\phi|^p,\qquad H=-\phi''(0),\qquad h=p-1.
$$
Thus $K_p(0)=1/M$. The variational equation, with the dual density set to zero at a zero of $\phi$, reads
$$
 \int |\phi(x-s)|^{p-2}\phi(x-s)g(x)\,dx=M g(s).
$$
It follows also by varying $\phi$ in directions vanishing at zero and then translating. In particular $\Vert g\Vert_\infty\le M^{-1/p}\Vert g\Vert_p$ on the real line.

Rotate $f$ so that $f(iy)\ge0$, average it with $\overline{f(-\bar z)}$ and normalize the result to norm $M^{1/p}$. Averaging preserves the value and cannot increase the norm. A zero value needs no estimate. We obtain $F=U+iV$, with $U,V$ real on the real line and respectively even and odd. Put
$$
 g=U-\phi,\quad w=\Vert g\Vert_p/M^{1/p},\quad e=1-U(0),\quad
 \Delta=\frac{M-\int |U|^p}{pM},\quad E=e-\Delta,\quad
 D^2=\frac1M\int |F|^{p-2}V^2 .
$$
Use zero in the last integrand when $F=0$. Then
$$
 E\ge hw^2/2,\qquad \Delta\ge D^2/2,\qquad \Vert V\Vert_p\le M^{1/p}D.
$$
Indeed the second variation of $\int |\phi+\theta g|^p/(pM)$ along $0\le\theta\le1$ is at least $hw^2$ by Hölder and the norm bound on the segment. Integrating the first-order remainder gives the first estimate. At scalar zeros this uses the integral remainder with locally integrable power $p-2$ and Tonelli's theorem. Concavity of the power $p/2$ at $|F|^2$ gives the second estimate. Hölder with exponents $2/p,2/(2-p)$ gives the third.

## 2. Real translates and the imaginary value

The positive zeros of $\phi$ satisfy $\tau_n\ge n$. Use its even product and the sine product. For $|s|\le1$, $0<y\le0.045$,
$$
 1-\phi(s)\le Hs^2/2,\qquad \phi(iy)\le 1+Hy^2/2+0.84y^4 .
$$
For the real estimate bound the loss in a product by the sum of the losses. For the imaginary estimate compare all coefficients of degree at least four with those of $S(\pi y)$. The tail is at most $\pi^4y^4\cosh(\pi y)/120$. Use the curvature input $H<\pi^2/3-(51/50)(2-p)$.

The test function $(\sin(\pi x/2)/(\pi x/2))^2$ gives $M\le2$ by integration and the real bound one. For $p\ge1+864/1024$ use the ordinary sinc instead. Its squared integral is one, and its integral at exponent $3/2$ is at most $6/\pi$ by splitting at $|x|=1/\pi$. Hölder gives $M\le 2^{2(2-p)}\le2^{5/16}<5/4$.

Use constants $(B,A,T)=(2.09,2.11,2.83)$ with the bound two, and $(1.65,1.67,2.23)$ when using $5/4$. We claim
$$
 \begin{aligned}
 1-U(s)&\le e+(H/2+Bw)s^2,\\
 U(iy)&\le 1-e+(H/2+Aw)y^2+0.84y^4,\\
 |V(s)-sV'(0)|&\le TD|s|^3,\qquad
 |iV(iy)+yV'(0)|\le TDy^3 .
 \end{aligned}
$$

The real evaluation bound and interpolation give $\Vert g\Vert_2\le\sqrt M\,w$ and $\Vert V\Vert_2\le\sqrt M\,D$. By the classical $L^2$ Paley–Wiener theorem and Plancherel use the transform convention
$$
 g(z)=\int_{-\pi}^{\pi} \widehat g(\xi)e^{i z\xi}\frac{d\xi}{2\pi},
 \qquad \int_{-\pi}^{\pi}|\widehat g(\xi)|^2\frac{d\xi}{2\pi}=\Vert g\Vert_2^2.
$$
Write $\mathbb E$ for this uniform frequency average. The multipliers for $g(0)-g(s)$ and $g(iy)-g(0)$ are $1-\cos(s\xi)$ and $\cosh(y\xi)-1$ by parity. Their means can be subtracted in upper bounds, because $\mathbb E\widehat g=g(0)=-e\le0$ and both means are nonnegative. As functions of $\xi^2$ the two multipliers have Lipschitz constants at most $s^2/2$ and $y^2 S(\pi y)/2$. Since $\operatorname{Var}(\xi^2)=4\pi^4/45$, their standard deviations are at most $\pi^2s^2/\sqrt{45}$ and $\pi^2y^2 S(\pi y)/\sqrt{45}$. This follows by comparing differences on two independent copies. Cauchy–Schwarz gives the asserted constants $B,A$.

For $V$ the remaining multipliers after the linear term are bounded in absolute value by $|\xi s|^3/6$ and $|\xi y|^3\cosh(\pi y)/6$. Use $\mathbb E\xi^6=\pi^6/7$ to obtain $T$. The rounded bounds here follow from $3.1415926<\pi<3.1415927$ and $\cosh(0.045\pi)<1.011$ by the even series. The bounds on $\pi$ follow for example from the alternating arctangent expansions in Machin's identity.

## 3. A scalar comparison with the actual loss

Choose two shifts indexed by $j=1,k$ with $k>1$, positive weights $a_j$ and positive slopes $m_j$. Use
$$
 \sum j^2a_j=1,\qquad \sum j a_j m_j=2u,\qquad
 A_0=\sum a_j,\qquad M_2=\frac1{2u}\sum j^3 a_j m_j.
$$
Suppose $C>A_0$ satisfies, for every $r\ge0$,
$$
 N_p(r)=\sum_j a_j\left(\frac{|1+m_jr|^p+|1-m_jr|^p}{2}-1\right)
 \le C f_p(r),\qquad f_p(r)=(1+r^2)^{p/2}-1 .
$$
This compares the increment of a pair of real powers directly with the imaginary contribution to the $p$th power of the norm.

Apply the translated dual identity and Young's inequality at $s=jt$ to $U-m_jV$ and at $s=-jt$ to $U+m_jV$. Parity makes the two left sides identical. Averaging and summing gives
$$
 \sum_j a_j\big(U(jt)-m_jV(jt)\big)\le A_0(1-\Delta)+C\Delta .
$$
In fact the dual terms have integral $M$ before division by the conjugate exponent. At a point with $U\ne0$ use the scalar comparison at $r=|V/U|$ and multiply by $|U|^p$. At a zero of $U$ use continuity. Thus the extra integral beyond $A_0\int |U|^p$ is at most $C pM\Delta$.

For $0<y\le Y\le0.045$ choose $0<z<1$ and set
$$
 L=\frac{C}{2u(1-z)},\qquad t=Ly,\qquad
 d=1-\frac{A_0}{2uL},\qquad R=T Y^2(1+M_2L^2).
$$
Require $kLY\le1$. By Section 2 the sum on the left of the preceding estimate is at least
$$
 A_0(1-e)-(H/2+Bw)t^2-2ut V'(0)-2u M_2 TDt^3 .
$$
Solve for $-yV'(0)$ by dividing the resulting inequality by $2uL$. In the estimate of $F(iy)$ the combined constant loss becomes $-dE-z\Delta$. Consequently
$$
 F(iy)\le 1-dE-z\Delta + y^2\left((H/2)(1+L/(2u))+(A+BL/(2u))w\right)+0.84y^4+yDR.
$$
Completing two squares in $w,D$ shows that it suffices to verify
$$
 \mathcal G=\frac{p\pi^2}3-H(1+L/(2u))-
 Y^2\left(1.68+\frac{(A+BL/(2u))^2}{dh}\right)-\frac{R^2}{z}>0.
$$
Then $F(iy)\le1+(\pi^2p/3-\mathcal G)y^2/2$. For $b\ge0$ the second derivative bound gives $(1+b)^p\le1+pb+p(p-1)b^2/2$. With $b=\pi^2p y^2/6$ the right side is bounded by $S(\pi p y)$, since $5(p-1)\le3p$. The gap is independent of the function and positive at each fixed $y>0$, so taking the supremum preserves strictness.

## 4. Uniform comparison over exponent intervals

On a cell $p_0\le p\le P$ it suffices to prove $N_P\le C f_P$. To see this, use the probability weights $a_j/(2A_0)$ for the two signs and put $X=|1\pm m_jr|$, $b=(1+r^2)^{p/2}$, $\eta=C/A_0>1$. A violation would imply
$$
 \mathbb E X^P\ge(\mathbb E X^p)^{P/p}>(1+\eta(b-1))^{P/p}
 \ge 1+\eta(b^{P/p}-1).
$$
The last inequality extends a chord of a convex power past its right endpoint. This contradicts the estimate at $P$. Use $3.28987-1.02(2-P)$ as the upper bound for $H$, $p_0-1$ for the lower bound on $h$ and $3.28986p_0$ as the lower bound on the first term of $\mathcal G$.

The rows use the following choices of $(k,a_1,a_k,m_1/u,m_k/u)$ in order, starting at zero.
$$
 (3,5/8,1/24,8/5,8),\quad (3,13/16,1/48,24/13,8),\quad
 (2,4/5,1/20,2,4).
$$
The endpoints and step refer to $1024(p-1)$. Truncate the last step at the right endpoint. The radius is in thousandths of the original imaginary coordinate. Use the larger radius at a shared endpoint. The last three rows use $M\le5/4$.

| Left | Right | Step | Choice | $100u$ | $10000z$ | $1000Y$ |
|---:|---:|---:|---:|---:|---:|---:|
| 61 | 100 | 4 | 0 | 200 | 300 | 30 |
| 100 | 160 | 5 | 0 | 155 | 300 | 36 |
| 160 | 256 | 6 | 0 | 125 | 300 | 40 |
| 256 | 400 | 6 | 0 | 100 | 300 | 45 |
| 400 | 512 | 6 | 0 | 85 | 330 | 45 |
| 512 | 640 | 5 | 1 | 120 | 280 | 36 |
| 640 | 768 | 4 | 1 | 100 | 250 | 33 |
| 768 | 864 | 3 | 2 | 118 | 140 | 28 |
| 864 | 928 | 2 | 2 | 116 | 80 | 26 |
| 928 | 960 | 2 | 2 | 110 | 50 | 21 |
| 960 | 987 | 1 | 2 | 105 | 25 | 17 |

## 5. Two checks on the full half-line

All the slopes are between one and sixteen. On $0<r\le1/16$ the even binomial expansion of $N_P$ has nonnegative coefficients beginning at degree two. Thus $N_P(r)/r^2$ is nondecreasing by continuity through the endpoint. Concavity in $r^2$ makes $f_P(r)/r^2$ nonincreasing. It suffices to bound the quotient at the right endpoint.

For the other tail Jensen gives $N_P(r)\le\sum a_j f_P(m_jr)$. Each ratio $f_P(m_jr)/f_P(r)$ is nonincreasing for $r>0$. With $b=P/2$ and $g(t)=(1+t)^b-1$ its logarithmic derivative in $t=r^2$ has sign determined by the difference of two elasticities. Indeed
$$
 \frac{t g'(t)}{g(t)}=\frac{b(1-x)}{1-x^b},\qquad x=(1+t)^{-1}.
$$
This is increasing in $x$ since $(1-b)x^b+b x^{b-1}\ge1$ by weighted arithmetic and geometric means. As $m_j^2t\ge t$ the difference is nonpositive.

Run **python -B separation.py** with standard Python 3.10 or later. From $1/16$ to eight divide each dyadic interval into 64 equal pieces. On one piece $[v,w]$ the numerator is below its chord by convexity. If $N_P/f_P\le C_0$ at the endpoints, that chord is bounded at $r$ by
$$
 C_0 g((v+w)r-vw)\le C_0\frac{(v+w)^2}{4vw}\,g(r^2)
 \le C_0\left(1+\frac1{4\cdot64\cdot65}\right) f_P(r).
$$
The first bound uses concavity in the square variable. For the second, the chord of the square lies above $r^2$ and its ratio to $r^2$ is maximal at $2vw/(v+w)$. Take the maximum of the inflated sample bound and the Jensen bound at eight.

Powers have denominator 2048. Round the base in units of $2^{-64}$, take eleven successive integer square roots in these units and multiply selected factors. Round upward throughout in the numerator and downward throughout in the denominator. All later operations are rational. The last three output columns are lower bounds for $\mathcal G,d,1-kLY$ in billionths. The smallest bounds across the 246 cells are $1084299,629765464,799568167$ respectively.

Run **python -B separation-cross.py** with Python 3.11 and python-flint 0.9.0. This check uses 192-bit real balls, 300 exponent cells and a different constant $C$ chosen for each cell. Search over multiples of $1/32$, then refine to a dyadic value with denominator $2^{28}$. The chosen value must directly pass $C>A_0$, $d>1/2$, $kLY<1$ and $\mathcal G>1/1000$. This search needs no monotonicity assumption.

The two tails now begin at $1/17$ and ten. On an interval $[v,w]$ inside this range, use the chord of $g$ on $[v^2,w^2]$ as a lower bound at $r^2$ and the chord of $N_P$ on $[v,w]$ as an upper bound at $r$. After multiplication of the former by $C$, their difference is quadratic in $r$. Its first and last Bernstein coefficients are $Cf_P-N_P$ at the endpoints. The middle coefficient is
$$
 C\,\frac{w f_P(v)+v f_P(w)}{v+w}-\frac{N_P(v)+N_P(w)}2 .
$$
Positivity of all three coefficients suffices. Otherwise bisect the interval for a new comparison. The 7,364 accepted pieces cover the whole middle range for the 300 cells together. The computations verify the finite inequalities under the analytic inputs specified above.
