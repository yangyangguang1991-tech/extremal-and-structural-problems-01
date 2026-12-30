# Translated quadratic remainders in the point evaluation problem

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Rational verification](quadratic.py) · [Results](quadratic.txt) · [Ball verification](quadratic-cross.py) · [Results](quadratic-cross.txt)

## Proposed bound

For entire functions $F$ of exponential type at most $\pi$ write
$$
 S(t)=\sinh(t)/t,\quad S(0)=1,\quad
 K_p(y)=\sup_{0<\Vert F\Vert_p<\infty}
 \frac{|F(iy)|^p}{S(\pi p y)\int_{\mathbb R}|F|^p}.
$$
Under the stated hypotheses we extend the [separated loss estimate](separation.md).
$$
 1.06\le p\le1.963,\quad 0<y\le0.034
 \quad\Longrightarrow\quad K_p(y)<K_p(0).
$$
The table gives larger radii up to $0.087$ for individual ranges. All heights are in the original coordinate. The [upper height bounds](matrix.md) leave intermediate heights open here. The question is [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57).

Use the results on the real minimizer from [Ortega-Cerdà, Radchenko and Seip](https://arxiv.org/pdf/2612.21879#page=2), including monotonicity of $pM_p$ and the map hypotheses used in the [axis](axis.md) and [strip](strip.md) arguments. The comparison of zeros and curvature estimate below depend on those arguments. The authors' [announcement](https://arxiv.org/pdf/2612.21879#page=4) does not specify every additional case. No priority is claimed.

## 1. Quadratic cost of a translated test

Write $M=M_p=1/K_p(0)$ and let $\phi$ be the real even minimizer with $\phi(0)=1$. Take an exponent cell $p_0\le p\le p_1$ inside $(1,2)$ and put $M_0=2/p_0$, $h=p_0-1$. Then $1\le M\le M_0$ since $M_2=1$. The lower bound follows from real evaluation at two and $|\phi|\le1$. As in the separated loss estimate we may assume
$$
 F=U+iV,\quad \|F\|_p^p=M,\qquad F(iy)>0,
$$
with $U,V$ real on the real line, respectively even and odd. Rotation and averaging with $\overline{F(-\bar z)}$ preserve the value after rotation, and subsequent normalization can only improve the ratio. Put $\Delta=(M-\|U\|_p^p)/(pM)$.

For each real function $G$ in the space with $\|G\|_p\le m M^{1/p}$, $m\ge1$, and $\phi_s(x)=\phi(x-s)$ we have
$$
 G(s)\le 1-\frac{M-\|G\|_p^p}{pM}
       -\frac{\kappa}{2M_0}\|G-\phi_s\|_2^2,\qquad 0<\kappa\le h m^{p_0-2}.
$$
Indeed the first variation at $\phi_s$ of the $p$th power integral divided by $pM$ in direction $D=G-\phi_s$ is $D(s)$ by real extremality. Along $W=\phi_s+tD$ the second variation is bounded below by
$$
 \frac{p-1}{M}\int |W|^{p-2}D^2
 \ge(p-1)m^{p-2}\frac{\|D\|_p^2}{M^{2/p}}
 \ge \frac{\kappa}{M_0}\|D\|_2^2.
$$
The first inequality is Hölder applied to $|D|^p$ with factors involving $|W|^{(p-2)p/2}$ and its reciprocal, using $\|W\|_p\le mM^{1/p}$. The second uses $\|D\|_\infty\le M^{-1/p}\|D\|_p$ in the $L^2$ integral. Use the scalar integral remainder and Tonelli at zeros, with zero contribution when $D=0$. Integrating against $1-t$ proves the estimate.

Choose two pairs $(m_j,\ell_j)$ with $m_j\ge1$, $\ell_j>0$ and positive numbers $a_j$. Require $C>\sum a_j$ such that for all $r\ge0$
$$
 \sum_j a_j\left(\frac{|1+m_j r|^p+|1-m_jr|^p}{2}-1\right)
 \le C((1+r^2)^{p/2}-1).
$$
Put $b_j=a_j/C$, $d=1-\sum b_j$, $s_j=\ell_j y$, $G_j=U-m_j V$. Reflection makes the two signs have equal norm. Concavity of the $p/2$ power gives $\|G_j\|_p^p\le\int(U^2+m_j^2V^2)^{p/2}\le m_j^p M$. Applying the scalar inequality with $r=|V/U|$ and using continuity at $U=0$ gives $\sum b_j\|G_j\|_p^p\le(1-d)\|U\|_p^p+pM\Delta$.

Add the translated tests with weights $b_j$ and the test on $U$ at zero with weight $d$. The terms involving $\Delta$ cancel exactly, giving
$$
 d U(0)+\sum b_j G_j(s_j)\le1-\frac{1}{2M_0}
 \left(dh\|U-\phi\|_2^2+\sum b_j\kappa_j\|G_j-\phi_{s_j}\|_2^2\right).
$$

## 2. Completing two squares in frequency

Use $f(z)=\mathbb E[\widehat f(\xi)e^{iz\xi}]$, with $\xi$ uniform on $[-\pi,\pi]$. The functions are in $L^2$ by boundedness on the line. The classical Paley–Wiener theorem and Plancherel give the representation and $\|f\|_2^2=\mathbb E|\widehat f|^2$. Write
$$
 \widehat U=u,\quad \widehat V=iv,\quad \widehat\phi=f,\qquad x=y\xi,\quad w=\pi^2 y^2,\quad T=1-\beta w .
$$
The three frequency functions $u,v,f$ are real, with $v$ odd. In these conventions $G_j(s_j)=\mathbb E[u\cos(\ell_j x)+m_j v\sin(\ell_j x)]$ and $F(iy)=\mathbb E[u\cosh x+v\sinh x]$.

With $c_j=b_j\kappa_j$ define the two diagonal entries and two mixed entries by
$$
 \begin{aligned}
 A&=dh+\sum c_j,& B&=\sum c_jm_j^2,\\
 P&=dh+\sum c_j\cos(\ell_jx),& Q&=\sum c_jm_j\sin(\ell_jx),\\
 R&=T\cosh x-d-\sum b_j\cos(\ell_jx),&
 Z&=T\sinh x-\sum b_jm_j\sin(\ell_jx).
 \end{aligned}
$$
The expression inside the parentheses in the last display of Section 1 has integrand
$$
 Au^2+Bv^2-2(Pu+Qv)f+Af^2.
$$
In particular $J=A-P^2/A-Q^2/B\ge0$ by minimizing this sum of squares with $f=1$. Add $\mathbb E[Ru+Zv]$ to the translated estimate and maximize its right side pointwise over real $u,v$. This gives
$$
 T F(iy)\le1+\mathbb E\left[\frac{M_0}{2}(R^2/A+Z^2/B)
 +I f-\frac{J}{2M_0}f^2\right],\qquad I=PR/A+QZ/B .
$$
Use $f^2\ge2f-1$ and put
$$
 D=I-J/M_0,\qquad
 E=I+\frac{M_0}{2}(R^2/A+Z^2/B)-\frac{J}{2M_0}.
$$
Thus $TF(iy)\le1+\mathbb E E+\mathbb E[D(f-1)]$. This last step does not require nonnegativity of the Fourier transform.

As a check on the signs, take $p_0=p=2$, $\kappa_j=1$ and $C=\sum a_jm_j^2$. Then $A=B=M_0=1$ and $f=1$. The right side becomes $(1+T^2 S(2\pi y))/2$, which gives the exact Hilbert space evaluation bound on choosing $T=S(2\pi y)^{-1/2}$.

## 3. What the real zeros control

Write $\Lambda=\pi^2/3+\phi''(0)$. We use $\Lambda>1.02(2-p)$ from the strip estimate. For every $n\ge1$ set $\delta_n=\mathbb E[\xi^{2n}(1-f)]$. Then
$$
 \delta_1=\Lambda,\qquad 0\le\delta_n\le n\pi^{2n-2}\Lambda.
$$
Indeed the coefficients of $\phi(it)$ are the elementary symmetric functions of $\tau_j^{-2}$, where $\tau_j\ge j$ are the positive zeros. The ordinary sinc gives $j^{-2}$ in place of $\tau_j^{-2}$. Change one coordinate at a time in finite products. The loss of the degree-$n$ elementary symmetric function is at most the sum of the coordinate losses times the degree-$(n-1)$ function at the larger coordinates. Pass to the limit by convergence of the products. The two factors are $\Lambda/2$ and $\pi^{2n-2}/(2n-1)!$. Multiplication by $(2n)!$ gives the claim. The moment identification follows by differentiation on the bounded frequency interval.

Expand in even powers of $x$ treating $w$ as a separate parameter,
$$
 D=\sum_{n\ge0}(D_{n0}+w D_{n1})x^{2n},\qquad
 E=\sum_{n\ge0}(E_{n0}+w E_{n1}+w^2 E_{n2})x^{2n}.
$$
Write $E_n(w)$ for the parenthesized coefficient. We have $E_{00}=0$ and $\mathbb E(f-1)=0$. For a cutoff $N$ put $[a]_-=\min(0,a)$ and
$$
 L(w)=D_{10}+wD_{11}+\sum_{n=2}^N n w^{n-1}([D_{n0}]_-+w[D_{n1}]_-).
$$
The truncated contribution of $D(f-1)$ is at most $-w\Lambda L(w)/\pi^2$. This follows by inserting the exact first moment, dropping positive higher coefficients in $D$ and bounding the loss from negative ones. The truncated expectation of $E$ is $\sum_{n=0}^N E_n(w)w^n/(2n+1)$.

For $0\le w\le2/25$, $1\le p_0\le2$ use
$$
 S(p\sqrt w)^{1/p}\ge S(p_0\sqrt w)^{1/p_0}\ge1+p_0w/6+w^2/125.
$$
The first inequality is power-mean monotonicity for the exponential on a uniform interval. For the second, bound $(1+b)^{p_0}$ by $1+p_0 b+p_0(p_0-1)b^2/2$ at $b=p_0w/6+w^2/125$. After subtracting the quadratic terms in $w$, the available coefficient divided by $p_0$ is $p_0^2(5-2p_0)/360-1/125\ge1/3000$. The two remaining terms divided by $p_0 w^2$ are at most $(2/25)/375+(2/25)^2/(2\cdot125^2)<1/3000$. Compare with the first three terms of $S$.

It therefore suffices to verify on $0\le w\le9.87Y^2$ the polynomial bounds
$$
 L(w)>1/2,\qquad
 \frac{T(1+p_0w/6+w^2/125)-1-\sum_{n=0}^N E_n(w)w^n/(2n+1)}{w}
 +\frac{102}{987}(2-p_1)L(w)>10^{-4}.
$$
At zero use polynomial cancellation before division. Here $9.87>\pi^2$, $T>0$, and $\Lambda/\pi^2>(102/987)(2-p_1)$. The tail bound below consumes less than $10^{-12}$ after division by $w$, leaving a strict margin independent of the test function at every fixed positive height. Taking the supremum proves the stated comparison.

## 4. Truncation and finite verification

The checks use $\ell_j\le9/2$, $\sum b_jm_j^2<8$, $A,B>1/64$, $0<\beta\le1/2$. For each fixed $0\le w\le2/25$, encode the trigonometric and hyperbolic terms by exponentials in $x$. The sums of absolute coefficients are at most one for $P$, eight for $Q$, two for $R$, and nine for $Z$. Thus the coefficient at $x^{2n}$ in either $D$ or $E$ is bounded in modulus by $10^5\,9^{2n}/(2n)!$. Indeed products add the exponents, the inverse diagonal entries cost at most 64 and $1\le M_0\le2$. Since $\Lambda\le\pi^2/3$, both tails together after division by $w$ are bounded by
$$
 10^6\sum_{n>N} n\,9^{2n}(2/25)^{n-1}/(2n)! .
$$
For $N\ge15$ the ratio of successive terms is below $1/2$, and twice the first term at $N=15$ is below $10^{-12}$ by integer comparison.

The table uses $1024(p-1)$ for the endpoints and step. Each row is closed. At a shared endpoint take the larger radius. The two weights, speeds and slopes in shape order are given by
$$
 (k,a_1,a_2,v)=(3,5/8,1/24,5),\ (3,13/16,1/48,13/3),\ (2,4/5,1/20,2),
 \qquad (\ell_1,\ell_2)=(l,kl),\quad(m_1,m_2)=(m,vm).
$$

| Left | Right | Step | Shape | $100m$ | $100l$ | $100\beta$ | $1000Y$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 61 | 80 | 2 | 1 | 310 | 150 | 23 | 34 |
| 80 | 110 | 2 | 1 | 300 | 150 | 24 | 38 |
| 110 | 150 | 2 | 1 | 280 | 148 | 24 | 44 |
| 150 | 200 | 4 | 1 | 250 | 140 | 25 | 51 |
| 200 | 256 | 5 | 1 | 165 | 102 | 25 | 58 |
| 256 | 320 | 5 | 1 | 155 | 103 | 26 | 66 |
| 320 | 400 | 5 | 1 | 140 | 100 | 27 | 75 |
| 400 | 512 | 5 | 1 | 122 | 98 | 28 | 80 |
| 512 | 600 | 5 | 1 | 112 | 99 | 29 | 85 |
| 600 | 700 | 4 | 1 | 103 | 99 | 30 | 87 |
| 700 | 784 | 4 | 1 | 100 | 103 | 31 | 85 |
| 784 | 864 | 3 | 1 | 100 | 110 | 32 | 76 |
| 864 | 928 | 2 | 2 | 155 | 150 | 33 | 71 |
| 928 | 960 | 1 | 3 | 225 | 208 | 33 | 68 |
| 960 | 987 | 1 | 3 | 212 | 190 | 33 | 61 |

Run **python -B quadratic.py** with standard Python 3.10 or later. Truncate the last exponent step at the row endpoint. The scalar bound needs only the upper cell endpoint by the power-mean argument in [Sections 4 and 5 of the separated loss estimate](separation.md). Use its 64 subintervals per octave from $1/16$ to eight, the same chord inflation, the even series at the small end and the Jensen estimate at eight for the other tail. Integer square roots at 64 fractional bits with directed rounding bound all dyadic powers. For $\kappa_j$ divide $h$ by the upper bound on $m_j^{2-p_0}$. All subsequent computations use fractions. Multiply Taylor series to order 30 and take $N=15$. For a polynomial on $[0,W]$ take the constant term plus all negative nonconstant terms evaluated at $W$ as a lower bound. The last two columns give lower bounds for $L$ and the combined margin in billionths. The 304 cells give minima of $684420857$ and $305486$ in those units.

Run **python -B quadratic-cross.py** with Python 3.11 and python-flint 0.9.0. This second computation uses 192-bit balls, 359 equal-step cells across the same bands and the exact formula $\kappa_j=h m_j^{p_0-2}$ evaluated in balls. Floating-point samples merely suggest a dyadic $C$. Certify it on the entire half-line using the tails at $1/17$ and ten and the three Bernstein coefficients in the separated loss proof. Adaptive bisection accepts 17,234 intervals in total. Use power series through degree 36 and recover the coefficients in $w$ by interpolation at zero, one and minus one, with $w$ treated as a formal parameter. The independent expression for $E$ is
$$
 E=\frac{(M_0 R+P)^2/A+(M_0 Z+Q)^2/B-A}{2M_0}.
$$
Use interval Horner evaluation on eight subintervals in $w$. Both runs verify the finite inequalities under the analytic hypotheses above.
