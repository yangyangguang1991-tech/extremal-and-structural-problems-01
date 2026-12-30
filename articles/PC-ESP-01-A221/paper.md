# A counterexample to alternating Taylor coefficients of extremal trigonometric polynomials

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A221

Let $\mathcal T_n$ be the trigonometric polynomials of degree at most $n$, with $L^p$ taken for circle probability measure. Set
$$
 C(n,p,r)=\sup_{0\ne T\in\mathcal T_n}|T^{(r)}(0)|/\|T\|_p.
$$
By translation this is also the best ratio with the uniform norm of the derivative in the numerator. Normalize by moving the point of maximum to zero and taking the derivative there positive. For $n=2$, $r=3$ and $0<p\le1/640$ every normalized extremizer satisfies
$$
 T'(0)<0,\qquad T''(0)\ne0,\qquad T'''(0)>0.
$$
The three consecutive nonzero coefficients cannot alternate, regardless of whether the constant term is included.

The question is [Gorbachev, Problem 8](https://arxiv.org/pdf/2609.32072#page=37). See the [survey discussion after equation (29)](https://arxiv.org/pdf/2609.32072#page=16), the [original article by Gorbachev and Martyanov](https://www.mathnet.ru/eng/cheb804) and their [letter to the editor](https://www.mathnet.ru/eng/cheb946). We distinguish alternation in the list of all nonzero Taylor coefficients from alternation restricted to orders of one parity. The latter is the sign property involved in the two estimates discussed in the survey.

## A strict comparison

Write $M(T)=\exp\int\log|T|$. Jensen gives $M(T)\le\|T\|_p$. Choose the acute angle with $\cos\alpha=13/20$ and set
$$
 T_0(x)=(2\cos((x-\alpha)/2))^4=6+8\cos(x-\alpha)+2\cos(2x-2\alpha).
$$
Then $|T_0'''(0)|=8\sin\alpha+16\sin(2\alpha)=36\sqrt{231}/25$. The beta integral and duplication formula give
$$
 \int |2\cos(x/2)|^s=\Gamma(1+s)/\Gamma(1+s/2)^2\quad (s\ge0).
$$
Equivalently the log of the integral is $\sum_{k\ge1}[2\log(1+s/(2k))-\log(1+s/k)]$ by the Euler product. Each term is $\log(1+s^2/(4k(k+s)))\le s^2/(4k^2)$. Taking $s=4p$ gives $\log\|T_0\|_p\le(2\pi^2/3)p$. Hence
$$
 C(2,p,3)\ge(36\sqrt{231}/25)e^{-2\pi^2p/3}>16+4\sqrt2.
$$
For an exact check use $\pi<22/7$, $\sqrt{231}>15198/1000$, $\sqrt2<14143/10000$ and $e^{-u}\ge1-u$. The rational comparison is included in **python taylor-test.py**.

## Real zeros in the nonconvex range

The extremum exists by compactness of a coefficient sphere. Fix the phase so that the designated derivative is positive at zero. Taking the real part preserves it and strictly decreases the integral of the $p$th power unless the polynomial is already real on the line.

In fact for every $0<p<1$ and any nontrivial derivative functional of the indicated kind, every such extremizer has degree exactly $n$ and $z^nT(x)$, $z=e^{ix}$, has all $2n$ roots on the unit circle, counted with multiplicity. Otherwise write $T=QS$ with $Q$ real of degree at most $n-1$ and $S$ strictly positive of degree at most one. For a degree drop take $S=1$. For full degree and an off-circle root $z_0$, reality pairs it with $1/\overline{z_0}$. The factor $S(x)=|e^{ix}-z_0|^2$ divides the Laurent polynomial and has the required properties. In the real span of $1,\cos x,\sin x$ choose a nonzero $V$ with $(QV)^{(r)}(0)=0$. Both $S\pm\eta V$ remain positive for small $\eta>0$. Strict concavity of $s^p$ on positive arguments gives
$$
 \tfrac12\int|Q|^p[(S+\eta V)^p+(S-\eta V)^p]<\int|Q|^p S^p,
$$
since $Q,V$ vanish only on null sets. One perturbation contradicts optimality.

## Four phases

Rescale the extremizer to $M(T)=1$. The factorization above gives
$$
 T(x)=\sigma\prod_{j=1}^4 2\cos((x-a_j)/2),\qquad \sigma=\pm1,
$$
because each factor has logarithmic mean zero, also obtained by differentiating the beta integral at zero. Put $\beta=\sum a_j/2$, $s_j=\beta-a_j$. Expanding in the form $A+B\cos x+C\sin x+D\cos2x+E\sin2x$ gives
$$
 D=2\sigma\cos\beta,\quad E=2\sigma\sin\beta,\quad C=2\sigma\sum_j\sin s_j,\quad\sum_j s_j=2\beta.
$$
Since $\|T\|_p\ge1$, the strict comparison yields $-C-8E>16+4\sqrt2$. As $|C|\le8$ and $|E|\le2$, both are negative, proving $T'(0)=C+2E<0$.

By translation $T'''$ has a maximum at zero, so $T^{(4)}(0)=B+16D=0$ and $T''(0)=12D$. If $D=0$, then $\beta=\pi/2$ modulo $\pi$. Taking $v=(s_1+s_2)/2$ gives
$$
 \left|\sum_{j=1}^4\sin s_j\right|
 \le2|\sin v|+2|\sin(\beta-v)|\le2\sqrt2.
$$
This forces $|C|\le4\sqrt2$, a contradiction. Thus the middle coefficient is nonzero. The first and third derivatives have opposite signs, so this example leaves the same-parity assertion intact. The convex range is treated in [companion note PC-ESP-01-A222](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A222/paper.md).

## Appendix. Taylor signs for trigonometric extremizers of degree two

**Abstract.** For every odd differentiation order at least three we give an explicit interval of positive exponents on which the first three derivatives of every normalized extremizer in degree two are nonzero and do not alternate in sign. The derivatives of odd order do alternate, including those beyond the designated order. At order three the interval extends through $1/71$. A count of critical points gives the key strict comparison.

### 1. Statement and scope

Use probability measure on the circle and the space of complex trigonometric polynomials of degree at most two. Fix odd $r\ge3$. Let
$$
C_r(p)=\max_{T\ne0}\frac{|T^{(r)}(0)|}{\|T\|_p},
\qquad \|T\|_p=\left(\int_0^{2\pi}|T(x)|^p\,\frac{dx}{2\pi}\right)^{1/p}.
$$
Translation permits the equivalent numerator $\|T^{(r)}\|_\infty$. Place the maximum at zero, rotate the phase so that $T^{(r)}(0)>0$, and set $M=2^{r+1}$.

**Theorem.** Suppose that
$$
0<p\le
\begin{cases}
1/71 & r=3,\\
1/(4(M+6)) & r\ge5\text{ odd}.
\end{cases}
$$
Every such extremizer has $T'(0)T'''(0)<0$ and $T''(0)\ne0$. More precisely, $(-1)^{(r-j)/2}T^{(j)}(0)>0$ for every positive odd $j$. For positive even $j$ the derivative vanishes exactly at $j=r+1$.

Consequently the list of all nonzero Taylor coefficients fails to alternate, since the first and third derivatives have opposite signs despite a nonzero intervening derivative. This concerns the literal all-coefficient formulation of [Gorbachev, Problem 8](https://arxiv.org/pdf/2609.32072#page=37). See also [the discussion after (29)](https://arxiv.org/pdf/2609.32072#page=16), the [article by Gorbachev and Martyanov](https://www.mathnet.ru/eng/cheb804) and their [letter](https://www.mathnet.ru/eng/cheb946). The signs at odd orders in the theorem satisfy the parity-restricted condition. The argument does not address the extremal problem on the line.

### 2. Four real zeros and a bound from Rolle's theorem

Existence follows by maximizing the continuous quotient on the unit sphere for the Euclidean coefficient norm. Taking the real part preserves the normalized derivative. It reduces the denominator strictly if the imaginary part is nonzero on a set of positive measure. Thus $T$ is real on the circle.

We claim that $T$ has exactly four zeros per period, counting multiplicities. If the degree drops, write $T=QS$ with $Q=T$ and $S=1$. In full degree let $z=e^{ix}$ and consider the quartic $z^2T(x)$, whose constant term is nonzero. An off-circle root $w$ is paired with $1/\bar w$ by reality. In that case take $S=|z-w|^2$ on the circle. Indeed $zS=(z-w)(1-\bar w z)$ divides the quartic, so $Q=T/S$ is real of degree at most one. In both cases $S$ is strictly positive and has degree at most one.

Choose a nonzero real $V$ of degree at most one in the kernel of the linear functional $V\mapsto(QV)^{(r)}(0)$. Such a $V$ exists in dimension three. For small $\eta>0$ both $S\pm\eta V$ are positive. The two products with $Q$ have the same designated derivative as $T$, but strict concavity of $s^p$ on the positive axis gives
$$
\frac12\int |Q|^p\left((S+\eta V)^p+(S-\eta V)^p\right)<\int |Q|^p S^p .
$$
Strictness holds off the finite zero sets of $Q$ and $V$. One product improves the quotient, a contradiction. Thus the quartic has all roots on the unit circle.

Rescale by a positive constant so that the leading coefficient of the quartic has modulus one. Jensen's formula, or direct integration of $\log|e^{ix}-w|$ for each root, gives $\int\log|T|=0$ and $\|T\|_p\ge1$. Write
$$
T(x)=A+B\cos x+C\sin x+D\cos(2x)+E\sin(2x).
$$
The leading coefficient gives $D^2+E^2=4$. The cubic coefficient has modulus at most four by the sum of the four roots, so $B^2+C^2\le64$. At the derivative maximum,
$$
T^{(r+1)}(0)=0,\qquad B+MD=0 .
$$

If $D=0$, then $B=0$ and $|E|=2$. The first derivative is the quadratic $4Et^2+Ct-2E$ at $t=\cos x$. If $|C|>2|E|$, its values at $t=-1,1$ have opposite signs, so the quadratic has exactly one simple root in $(-1,1)$ and neither endpoint is a root. This gives just two simple zeros of $T'$ per period. But if $T$ has $s$ distinct zeros, their multiplicities account for $4-s$ zeros of $T'$ and the $s$ intervening open arcs supply at least $s$ more by Rolle's theorem, including the arc crossing the period boundary. Hence $|C|\le4$ when $D=0$.

It now suffices to show $C_r(p)>M+4$. Indeed $|C+2^rE|=T^{(r)}(0)\ge C_r(p)$. This excludes $D=0$ and forces $C,E$ to have the same strict sign, since otherwise the modulus is at most $\max(8,M)=M$. For odd $j$ the derivative is $(-1)^{(j-1)/2}(C+2^jE)$. For even positive $j$ it is $(-1)^{j/2}(2^j-M)D$. The stated conclusions follow.

### 3. A comparison without numerical integration

For acute $\alpha$ use $T_\alpha(x)=(2\cos((x-\alpha)/2))^4$. Its expansion is $6+8\cos(x-\alpha)+2\cos(2x-2\alpha)$, so the magnitude of the designated derivative is $8\sin\alpha+M\sin(2\alpha)$. The beta integral gives
$$
\int |2\cos(x/2)|^s=\frac{\Gamma(1+s)}{\Gamma(1+s/2)^2}\qquad(s\ge0).
$$
For example substitute $t=\sin^2(x/2)$ on a half-period and apply the duplication formula. Euler's product for the gamma function then gives
$$
\log\|T_\alpha\|_p=\frac1p\sum_{k=1}^\infty\log\left(1+\frac{4p^2}{k(k+4p)}\right)
\le4p\sum_{k=1}^\infty\frac1{k(k+4p)} .
$$
The series on the right including its prefactor increases with $p$ term by term.

For $r\ge5$ take $\alpha=\pi/4$ and use the upper bound $2\pi^2p/3$. The inequality $e^{-v}\ge1-v$ yields
$$
C_r(p)\ge(M+4\sqrt2)(1-2\pi^2p/3)>M+4 .
$$
Indeed the subtracted quantity is at most $(M+4\sqrt2)\pi^2/(6(M+6))<\pi^2/6<4\sqrt2-4$, using $\pi<22/7$ and $\sqrt2>1.414$.

For $r=3$ take $\cos\alpha=13/20$, giving $36\sqrt{231}/25$ in the numerator. Use the increasing upper bound at $p=1/71$, keep the first summand exactly, and bound the rest by the sum of the reciprocal squares from two onward. Thus
$$
\log\|T_\alpha\|_p<u=\frac4{71}\left(\frac{(22/7)^2}6-\frac4{75}\right).
$$
Taylor's formula with positive fourth-order remainder gives
$$
C_3(p)>\frac{36}{25}\,\frac{15198}{1000}\left(1-u+\frac{u^2}2-\frac{u^3}6\right)>20.006 .
$$
Here $(15198/1000)^2<231$. The last two rational comparisons and the bounds used for the higher orders are checked by the accompanying program. This proves the theorem.

Run **python -B sign-bounds.py** from this article directory with Python 3.11 or later and assertions enabled. Compare the [rational checks](sign-bounds.py) with their [output](sign-bounds.txt).
