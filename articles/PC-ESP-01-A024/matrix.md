# A weighted square root and a second phase moment

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Ball calculation](matrix.py) · [Output](matrix.txt) · [Integer calculation](matrix-cross.py) · [Output](matrix-cross.txt)

## Scope

Write $S(v)=\sinh(v)/v$ with $S(0)=1$. For nonzero entire functions of exponential type at most $\pi$ in $L^p(\mathbb R)$ set
$$
 K_p(y)=\sup_f\frac{|f(iy)|^p}{S(\pi p y)\int_{\mathbb R}|f|^p},
 \qquad M_p=1/K_p(0).
$$
The proposed conclusion in each closed row is $K_p(y)<K_p(0)$ for $y$ at least the stated height, before any scaling. At a shared endpoint take the smaller height. The table gives a partial result on [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The real comparison uses [Ortega-Cerdà, Radchenko and Seip, Theorem 1.2](https://arxiv.org/pdf/2612.21879#page=2). No priority claim is made.

| Exponents | Height | Estimate |
|---|---:|---|
| 1.060 to 1.100 | 0.274 | Matrix |
| 1.100 to 1.150 | 0.272 | Matrix |
| 1.150 to 1.200 | 0.268 | Matrix |
| 1.200 to 1.325 | 0.254 | Matrix |
| 1.325 to 1.400 | 0.258 | Matrix |
| 1.400 to 1.450 | 0.251 | Matrix |
| 1.450 to 1.500 | 0.248 | Matrix |
| 1.500 to 1.600 | 0.246 | Second moment |
| 1.600 to 1.700 | 0.240 | Second moment |
| 1.700 to 1.850 | 0.228 | Second moment |
| 1.850 to 1.900 | 0.225 | Second moment |
| 1.900 to 1.950 | 0.215 | Second moment |
| 1.950 to 1.960 | 0.193 | Second moment |
| 1.960 to 1.963 | 0.182 | Second moment |

## 1. Moments of the phase

Use the extremizer and the disk variables of [the square-root argument](loss.md). In its notation
$$
 t=2\pi y,\quad d=2/p-1,\quad u=x/y,\quad
 \chi=(1+iu)/(1-iu),\quad W=e^{-itu}\chi^d .
$$
Use $\arg\chi=2\arctan u$. The probability measure is $du/(\pi(1+u^2))$. The variable $\chi$ is the negative of the disk coordinate. The analytic square root $T$ of $X$ has value one at the center. Therefore
$$
 ET=ET^2=1,\quad E(\chi T)=E\chi=E\chi^2=0,\quad E(WT^2)=0,\quad
 N^p=E|T|^{2p},\qquad K_p(y)=\frac{p}{2(1-e^{-pt})N^p}.
$$
Fix a lower exponent $1<P\le p$. Then $N\ge\|T^2\|_P$ on this probability space.

Let $I_b(t)=E(e^{-itu}\chi^b)$ for real $b$. All these moments are real by reflection. For $-1<b<1$,
$$
 I_b(t)=\frac{e^{-t}(2t)^b}{\Gamma(1+b)}\,\mathbb E(1+R/t)^b ,
 \qquad R\sim\operatorname{Gamma}(1-b,\text{ rate }2).
$$
The [frequency integral](band.md) proves this for $0<b<1$. Both sides are holomorphic in $-1<\Re b<1$ after writing out the gamma density. On compact substrips the positive-ray integral is bounded near zero by an integrable power and at infinity by an exponentially decaying function times a polynomial. The left side uses a bounded argument. This extends the formula without requiring absolute integrability of a separated Fourier integral at negative $b$.

Put $m=d(1-d)$ and $G=\exp(m(0.422+0.097(1-d)))$. The reciprocal gamma bound and the weighted Jensen estimate in [the two-point calculation](two-point.md) give
$$
 a=I_d(t)\ge e^{-t}(2t)^d G
 \left(1+\frac{m}{2t+(1-d)(2-d)/2}\right).
$$
For the adjacent moment use convexity of the negative power and the mean $(2-d)/2$ in the formula with $b=d-1$. Since $\Gamma(1+d)=d\Gamma(d)$,
$$
 h=I_{d-1}(t)\ge e^{-t}dG(2t+2-d)^{d-1}.
$$

Two other moments can be eliminated. With $\theta=2\arctan u$, integrate the derivative of $(1+\cos\theta)e^{ib\theta-it\tan(\theta/2)}$ over $(-\pi,\pi)$. The function tends to zero at both ends. The derivative is bounded since $(1+\cos\theta)(\tan(\theta/2))'=1$. Thus
$$
 (b+1)I_{b+1}+(b-1)I_{b-1}=2(t-b)I_b.
$$
In particular
$$
 k=I_{d+1}=\frac{2(t-d)a+(1-d)h}{1+d},\qquad
 I_{d-2}=\frac{da-2(t+1-d)h}{2-d}.
$$

## 2. A matrix estimate using an analytic test function

Take $s,c,r>0$ with $D=1-s^2-c^2>0$. Write
$$
 e=2sc,\quad Y=\Re W,\quad L=\sqrt{1-eY},\quad
 v=sW-c,\quad z=1+r\chi .
$$
The quadratic form $L|T|^2+\Re(vT^2)$ has real symmetric matrix
$$
 A=\begin{pmatrix}L+\Re v&-\Im v\\-\Im v&L-\Re v\end{pmatrix}.
$$
It is positive definite because $L>0$ and its determinant is $L^2-|v|^2=D$. For the vector $b=(\Re z,-\Im z)^{\mathsf T}$ the linear form is $\Re(zT)$ and $Db^{\mathsf T}A^{-1}b=L|z|^2-\Re(v\bar z^2)$. Apply Cauchy–Schwarz to the two vector functions obtained from $A^{1/2}$ and $A^{-1/2}$. Since $E(zT)=1$,
$$
 D\le (E[L|T|^2]-c)(E[L|z|^2]+c-sE[W\bar z^2]).
$$
Both factors are positive. By Cauchy–Schwarz again and the moment identities,
$$
 \begin{aligned}
 E[L|z|^2]&\le J=\sqrt{B(B(1-ea)-er(h+k))},\qquad B=1+r^2,\\
 E[W\bar z^2]&=H=\left(1+\frac{r^2d}{2-d}\right)a
       +2r\left(1-\frac{r(t+1-d)}{2-d}\right)h .
 \end{aligned}
$$
Put $q=P/(P-1)$ and $R=q/2$. Hölder gives $E[L|T|^2]\le N\|L\|_q$. The chord of the convex function $(1-eY)^R$ on $[-1,1]$ bounds $E L^q$ above by $V=((1-e)^R(1+a)+(1+e)^R(1-a))/2$. Consequently
$$
 N^p\ge \left(c+\frac D{J+c-sH}\right)^P V^{1-P}.
$$
Indeed $N\ge1$ and the right side is a bound for $N^P$. This argument needs no independence of $T$ and $W$.

## 3. A quadratic bound for the phase

Write $Y=\Re W$ and $R=P/(2P-2)$ as above. For $P\ge3/2$ we have $1<R\le3/2$ and $j=2d<1$. Now $E Y^2=(1+I_j(2t))/2$. The gamma formula, the tangent bound for the concave power $j$ and $n=j(1-j)$ give
$$
 I_j(2t)\le U=e^{-2t}(4t)^j e^{0.58 n}\left(1+\frac n{4t}\right).
$$
Indeed the divided differences $g_i$ of [Section 2 of the two-point argument](two-point.md) decrease, and their values at zero are $1/i-\log(1+1/i)$. The first 1024 terms plus the tail bound $1/2048$ sum to less than $0.58$. For the tail use $g_i(0)\le1/(2i^2)$ and integrate.

For $0<s<1$ set $F=1+s^2$, $w=2s/F$, $K=(1-w)^R-1+Rw$. The binomial series gives
$$
 (1-wY)^R\le1-RwY+K Y^2 .
$$
Every coefficient of $Y^i$ for $i\ge2$ is nonnegative and $Y^i\le Y^2$. Since $E[X(1-sW)]=1$, Hölder at exponent $P$ yields
$$
 N^p\ge N^P\ge\left[F^R\left(1-Rwa+K(1+U)/2\right)\right]^{1-P}.
$$

## 4. Closed rectangles and numerical verification

Use the 30 upper bounds for $pM_p/2$ in [the real cost table](loss.txt), proved using the real-axis monotonicity theorem and [the trial integrals](loss-trials.py). Subdivide each row and the closed height interval from its threshold through $0.300$. The [disk estimate](loss.md) covers larger heights. Write $P$ for the lower endpoint in $p$, $d_0,d_1$ for the ordered endpoints in $d$ and $t_0,t_1$ for those in $t$. Throughout, $t_0>1$.

For a lower bound $a_0$ on $a$, use $e^{-t_1}(2t_0)^{d_0}$. In $G$ take the smaller endpoint value of $m$ and use $1-d_1$. The correction uses that minimum of $m$ and the denominator at $t_1,d_0$. For a lower bound $h_0$ on $h$ use the same lower $G$, the factors $e^{-t_1}d_0$ and the power $(2t_1+2-d_0)^{d_0-1}$. In $k$ use $t_0,d_1,a_0,h_0$. All coefficients used here are nonnegative.

In the matrix estimate take $c=P-1$, $s=0.601a_0$, $r=0.052$. The lower bounds on $a,h,k$ give an upper bound on $J$. For a lower bound on $H$, use $d_0/(2-d_0)$ and replace $(t+1-d)/(2-d)$ by $(t_1+1-d_0)/(2-d_1)$. Check that the resulting coefficient of $h$ is positive. Use $a_0$ in the decreasing chord expression $V$. In Section 3 take $s=a_0(2-2/P-(2-P)a_0/10)$. Use $a_0$ in the linear term, $2d_1(1-2d_0)$ for an upper bound on $n$ and $e^{-2t_0}(4t_1)^{2d_1}$ for the exponential times power in $U$. The last denominator uses $t_0$.

Both tests multiply the resulting lower bound by $1-e^{-Pt_0}$. A leaf is accepted only if the product exceeds the upper real cost by more than $10^{-9}$. Otherwise two closed children are tested. The input rows share endpoints and every split retains its midpoint.

Run **python -B matrix.py** with Python 3.11 and python-flint 0.9.0 for ball arithmetic at 112 bits. Run **python -B matrix-cross.py** with Python 3.10 or later for independent integer arithmetic. The second calculation reads the costs from the table, uses $s=0.6a_0$ and $r=0.05$ for the matrix test, and changes the subdivision. Each line gives the exponent endpoints and threshold in thousandths, upper cost in billionths, number of accepted leaves and a lower bound on the smallest surplus in trillionths.

The second calculation encloses arithmetic in units of $10^{-21}$. It bounds $\pi$ by Machin's identity with alternating remainders. For logarithms reduce by reciprocals and powers of two to $1\le x\le2$. Use the series for $2\operatorname{arctanh}((x-1)/(x+1))$ through degree 47. The tail is at most $2(1/3)^{49}/(49(1-1/9))<10^{-21}$. For either sign of $v$, repeated downward squaring from $1+v/2^{35}>0$ gives a lower bound on $\exp v$. Use the reciprocal at $-v$ for an upper bound. Integer square roots are rounded outwards.

The ball and integer calculations accept 5,991 and 5,905 leaves respectively. The smallest recorded lower bounds on the surplus are 69,150 and 9,732 trillionths. The computations check the finite comparisons. The analytic estimates, gamma representation and real-axis inputs require their own review. Smaller heights outside [the uniform local interval](radius.md) remain open here.
