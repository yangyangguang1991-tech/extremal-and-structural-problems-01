# Taylor signs for trigonometric extremizers of degree two

**Abstract.** For every odd differentiation order at least three we give an explicit interval of positive exponents on which the first three derivatives of every normalized extremizer in degree two are nonzero and do not alternate in sign. The derivatives of odd order do alternate, including those beyond the designated order. At order three the interval extends through $1/71$. A count of critical points gives the key strict comparison.

## 1. Statement and scope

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

## 2. Four real zeros and a bound from Rolle's theorem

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

## 3. A comparison without numerical integration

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
