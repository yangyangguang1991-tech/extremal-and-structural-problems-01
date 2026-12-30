# Shifted trial zeros and symmetry near exponent one

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Article](paper.md) · [Stationarity](stationary.md) · [Green costs](midpoints.md) · [Moving projections](moving.md) · [Curvature](curvature.md)

## Claim and scope

For entire functions of type at most $\pi$ with finite nonzero real $p$-power integral put
$$
 S(x)=\sinh(x)/x,\quad S(0)=1,\qquad
 K_p(y)=\sup_f\frac{|f(iy)|^p}{S(\pi p y)\int_{\mathbb R}|f|^p},
 \qquad \mathcal C_p=K_p(0).
$$
We propose the following partial result on [Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57).
$$
 K_p(y)<\mathcal C_p\qquad(y>0,\quad 47/50\le p\le 53/50).
$$
The [announcement following (1.9)](https://arxiv.org/pdf/2612.21879#page=4) leaves some exponents unspecified. No priority claim is made. This argument requires the analytic profile, comparison and extremal identities in the accompanying article. The range estimates of the four earlier notes are unnecessary. We reuse their explicitly identified inequalities and justify changes to the parameters below.

## 1. A trial with a displaced zero

In the scaled coordinates of the article put $Y=\pi p y$, $J=\pi p/\mathcal C_p$ and $J_*=2\pi/c_0$ with $1.1419<c_0<1.14191$. In the original coordinates, for $1<b<3/2$ set
$$
 T_b(x)=\frac{\cos(\pi x)(1-x^2/b^2)}{(1-4x^2)(1-4x^2/9)}.
$$
The poles are removable, the type is at most $\pi$, $T_b(0)=1$ and the real decay is $O(|x|^{-2})$. In particular
$$
 \log(J/J_*)\le \log\left(1.14191p\int_0^\infty |T_b(x)|^p\,dx\right).
$$
The following are strict upper bounds for the right side at the endpoints and for the whole interval.

| $b$ | $l$ | $P$ | At $l$ | At $P$ | Uniform $\Delta$ |
|---:|---:|---:|---:|---:|---:|
| 1.44 | .94 | 1 | .05220 | .05450 | .0551 |
| 1.40 | 1 | 1.04 | .05550 | .05910 | .0594 |
| 1.40 | 1.04 | 1.06 | .05910 | .06200 | .0622 |

The logarithm of the integral lies below its chord by Hölder. The logarithm of $p$ lies above its chord by at most $(P-l)^2/(8l^2)$ by its second derivative. Both endpoints in each row use the same trial.

Here is a specification of the directed integration in [trial-integral.py](trial-integral.py). On $[0,1]$ the absolute value equals
$$
 \frac{\pi\operatorname{sinc}(\pi(x-1/2))}{4(x+1/2)}
 \frac{1-x^2/b^2}{1-4x^2/9},
$$
where $\operatorname{sinc}(v)=\sin(v)/v$ by continuity. The rational factors decrease. On $[1,2]$ it equals
$$
 \frac{9\pi\operatorname{sinc}(\pi(x-3/2))|1-x^2/b^2|}
 {4(4x^2-1)(x+3/2)}.
$$
Use the nearer endpoint for the sinc, the larger absolute numerator and the smaller positive denominators on $32768$ cells in each interval. On $[2,\infty)$ the envelope
$$
 R(x)=\frac{9(x^2/b^2-1)}{(4x^2-1)(4x^2-9)}
$$
and $x^2R(x)$ decrease, since $(x^2-b^2)/(x^2-9/4)$ and $x^2/(4x^2-1)$ decrease. Up to $N=64$ use $2048$ cells per period of the absolute cosine. Beyond $N$, separate the mean of the cosine power in each period and its left envelope. Jensen for $p\le1$ and $|\cos|^p\le|\cos|$ for $p\ge1$ bound the tail by
$$
 (2/\pi)^{\min(p,1)} R(N)^p(1+N/(2p-1)).
$$
Machin's formula with alternating remainders encloses $\pi$. Both trigonometric series use the upper polynomial through degree twenty at the smaller argument in $[0,\pi/2]$. Terms are individually rounded up on a grid of $10^{-15}$. A real power uses a floating initial proposal only. Raising the resulting integer to the denominator power certifies its direction.

## 2. Reduction to a symmetric case when available

Failure of strictness gives a positive maximizing height and a function $F$ of type at most $1/p$ with integral $J$ in the scaled coordinate. Indeed $e^\Delta<c_0$, so the Hardy estimate excludes the tail. Real translation, three lines, normal families and Fatou give the assertion as in the stationary-height argument. For $p\ge1$, first rotate so $F(iY)>0$, then average $F(z)$ with $\overline{F(-\bar z)}$. The value at $iY$ is preserved, and convexity prevents any increase of the integral. Maximality forces equality. This works also for $p=1$, with no uniqueness assumption. Below one no such symmetry is used.

Write $u=p\log|F|$, $k=u_t(0)$ for the vertical derivative once zero has been excluded, $d=k/Y$ and $\ell=\coth Y-1/Y$. At the maximum $u(iY)\ge\log S(Y)$, $u_t(iY)=\ell$ and $u_x(iY)=0$. Upper zeros would allow reflection. The disk estimate of Section 2 of the midpoint note uses only the Hardy norm of $e^{iz/2}F^{p/2}$ in the upper half-plane and these derivative identities. Its bound at $2Y=1.70$ exceeds $e^\Delta$ and is increasing thereafter. Thus $Y<.85$. The profile comparison holds up to $1.07$, its quartic $Q$ is increasing up to $.85$, and
$$
 \log S(Y)-Y\ell/2\ge(1/180-.85^2/945)Y^4>.00478Y^4.
$$

On a cell $L\le Y\le H$ put $e=H^2$. Use $d_R$ for the lower bound on the real interval $[-R,R]$ in Section 2 of the moving projection note. This estimate follows from the radial comparison through $1.07$ and the same polynomial integration, independent of $p$. First check $Q(L)+l d_{1.30}/2>\Delta$ for a **single** zero by harmonic measure. Now $F(0)\ne0$. Make it positive, which in the symmetric case needs at most a change of sign. Then $u_x(0)=0$ in this case.

The variation with $(F'-F'(0)F/F(0))/z$ in the article remains valid. For $1\le p\le1.06$ both $F$ and the variation lie in $L^p$ by the local derivative bound in that argument. For real perturbation size at most one the difference quotient is bounded by $p(|F|+|\Psi|)^{p-1}|\Psi|$ for variation $\Psi$. This is integrable by Hölder, including the direct $|\Psi|$ bound at one. Isolated real zeros have zero measure. The same reasoning applies to both real variations of $F^*(z)=\overline{F(\bar z)}$. Integration by parts only requires local absolute continuity of $|F|^p$, which holds here. Consequently Section 2 of the curvature note supplies its lower test $d>K$, with the last horizontal derivative cost removed in the symmetric case. Its preliminary lower bound on $u(0)$ only uses the nonnegative Euler product remainder.

## 3. Paired zeros and the vertical derivative

Write $w=a_w-ib_w$ for a zero, $\rho=|w|^{-2}$, $\beta=b_w\rho$, $x=Y^2\rho$, $m=Y\beta$ and $B=kY/p$. Then
$$
 B=B_0+\sum m,\quad B_0\ge0,\qquad
 Y\ell=pB_0+p\sum\frac{x+m}{1+x+2m}.
$$
Since $x\ge m^2$, a summand is at least $m/(1+m)$. Thus $k/p\le H/(3l-e)$. In particular a purely imaginary zero of modulus at most $R'$ is impossible when $HR'<3l-e$.

Use the discrete Green cost $\Phi$, constant $C$, upper bound $M$ on $k/p$ and weighted bound $W$ from Section 3 of the curvature note. On symmetric rows every zero off the imaginary axis has its reflected partner. For an enlargement with $HR'<3l-e$, the necessity test becomes
$$
 Q(L)+KL(C-2R'd_{R'}/\pi)+l d_{R'}\le\Delta .
$$
Indeed remove the step for both zeros. The loss in the coefficient is multiplied by their combined slope mass, at most $k$. Their two harmonic measures sum to at least one. For a real pair both boundary values are available. Require a nonnegative remaining coefficient. The first enlargement uses the two charges alone. Below one keep the original single charge.

For a surviving cell retain $K\le d\le D$ from the curvature note, $U=De/l$, $\ell_*=1/3-L^2/45+2e^2/945$ and initially $T=e/R^2$. The following refinements apply only to symmetric rows. Denote $p\sum_{\rm off}\rho$ by $\mu_o$, summing off the imaginary axis. Each such zero has $2m\le B$, so multiplication of the derivative identity by $1+T+B$ gives
$$
 (1+T+B)\ell/Y\ge\mu_o+d+
 \sum_{\rm axis}\frac{pm}{Y^2}\frac{T+B-m}{1+m}.
$$
Here an axial summand in the original identity is exactly $m/(1+m)$. Each off-axis pair contributes at least $2p\rho$ to $\mu_o$. Since $e\ell_*/l<1$, a valid update for the uniform bound on $x$ is
$$
 T\gets\min\{T,\max(eM^2,\ e((1+T+Ke/l)\ell_*-K)/(2l))\}.
$$
For an axial zero $x=m^2\le eM^2$. Make four updates, then replace $W$ by $\min(W,T)$. Including axial zeros gives
$$
 p\sum\rho\le b(d)=(1+T+de/l)\ell_*-d+d\max(0,U-T/(1+U)).
$$
Indeed each axial weight $pm/Y^2$ must pay $m$ in this sum, and has already contributed at least $T/(1+U)$ beyond its slope. This denominator is essential.

For an axial zero the logarithmic difference in Section 4 of the curvature note equals $2\log(1+m)-m-m/(1+m)\le0$ since its derivative is $-m^2/(1+m)^2$. Drop it. For off-axis zeros $x+2m\le T+U$. In the derivative identity subtract the axial terms intact, the exponential and the off-axis terms in $m$. With weights $m/B,B_0/B$ each denominator is at most $1+x+U$, including $1+m$ on the axis. Jensen therefore yields
$$
 p\sum_{\rm off}\frac{x}{1+x+2m}
 \le Y^2\left(\ell_*-\frac d{1+W+U}\right).
$$
The mixed term is nonnegative in the upper bound and may be estimated using all weights. Thus in the final right side of the curvature note use $U$ in place of $2U$ in both denominators, and $.00478$ in place of $.00487$. Below one change only the latter constant.

## 4. Projection constants

For the paired rows take $c=.43$, otherwise $c=.35$. Use the moving projection with $m_t=\min(t,2)$, $h_t=\min(t,5)$, $\lambda=m_t^2/4$ and displacement $cm_tY$. Let $r$ be the upper rounding of $2c\sqrt T$ used in the program. Every squared relative displacement is at most $\lambda r^2$. The phase bounds, including the two choices for $\sigma$, in Section 5 of the curvature note still hold. Under symmetry the two angles coincide. In the chord argument of the moving projection note, the **mean** of the two upper factors after integration is $1/(1-s^2)$ with $s$ the displacement divided by the zero radius. Thus for the mean square one can replace $1+r^2$ in the numerator of the angular cost by one. Retain the old numerator below one. Use the refined affine $b(d)$ in the modulus cost under symmetry.

For clarity the lower bounds on the three required moments under the probability density proportional to $(1+t^2)^{-2-p/2}$ on $[0,\infty)$ are given here.

| Range | $m_t^2$ | $m_t(h_t-m_t)$ | $m_t^2(1-\lambda)$ |
|---|---:|---:|---:|
| $p\le1$ | .422 | .0229 | .20 |
| $1\le p\le1.06$ | $1/(1+P)-.078$ | .016 | .21 |

The first row was proved in the two projection notes. For the second row, the full second moment equals $1/(1+p)$ by integration by parts. The excess $(t^2-4)_+$ increases with $t$, so its expectation decreases with $p$ by the likelihood ratio. At one the excess is below $.5-.422$. On $[0,5]$ the density for the second row is at least $.9$ times the density at one because $26^{-.03}>.9$ and the normalizer decreases. Beyond five the second moment function in the table's middle column is six, with lost integral at most $9/(4\cdot5^4)$ under the exponent-one law. For the last column use $v=t/\sqrt{1+t^2}$. The density at one becomes $3(1-v^2)/2$. On the retained range $0\le v\le.894$ the required lower bound is
$$
 1.35\left(5v^3/12+v/4-\operatorname{arctanh}(v)/4\right)\bigg|_{v=.894}>.21 .
$$

Use $P_0,P_1,N$ from the curvature note with the changes just specified. Concavity of the main gain in $d$ follows from the negative quadratic cost and the concavity of $d/(a+bd)$ for positive constants $a,b$. The other two gains are affine. The code tests $P_0\ge0$ at both endpoints before multiplying by the moment bounds. The odd logarithmic term is concave by the negative logarithm of a sum of a positive constant and a positive exponential. More precisely this is the negative of a log-sum-exp function, minus a linear term. Its secant from zero is decreasing, including at negative values of the secant. Thus the rational substitution at $de/l$ in the moving projection argument is still valid. The other side of the comparison is affine. The two strict endpoint tests rule out every remaining cell. All divisions by $Y$ refer to a strictly positive height, even in the first cell.

## Reproduction

Run the following commands in the article directory with Python 3.10 or later and assertions enabled.

~~~sh
python -B trial-integral.py
python -B paired-check.py
~~~

The [first transcript](trial-integral.txt) supplies the endpoint bounds for interpolation. The [second](paired-check.txt) covers three exponent rows and 340 height intervals per row. [The second program](paired-check.py) imports the arithmetic primitives of the moving projection and midpoint certificates. Its directed inequalities depend on the analytic hypotheses above. No general conclusion for all $p<2$ follows from these calculations.
