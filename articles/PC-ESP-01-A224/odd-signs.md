# Lower odd Taylor signs at small exponent in degrees through 24

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W224 · First edition

[Article](paper.md) · [Integer certificate](odd-orders.py) · [Fourier check](odd-direct.py)

[A second argument through degree forty](odd-intervals.md) uses an adjacent-frequency estimate. The two integer tests below give a separate verification through degree twenty-four.

## Statement

For each fixed trigonometric degree $1\le n\le24$ and fixed odd derivative order $r\ge1$, there exists a number $p_0(n,r)>0$ such that for $0<p<p_0(n,r)$ every maximizing polynomial $T$ of A224, normalized at the origin by a positive maximal derivative of order $r$, satisfies
$$
 (-1)^{(r-k)/2} T^{(k)}(0)>0
 \qquad(1\le k\le r,\quad k\text{ odd}).
$$

This proposition concerns the same-parity tests in [Gorbachev, Problem 8](https://arxiv.org/pdf/2609.32072#page=37). The problem asks about the full sequence of nonzero coefficients. No uniformity in $r$ or $n$ is claimed here and no explicit $p_0$ is obtained. The argument uses the limiting product characterization in the section on the small-exponent limit in A224. Degree one follows from the highest harmonic estimate there.

## Reduction and an explicit threshold

For $n\ge2$ put $f_n(t)=\cos^{2n}(t/2)$. Use the odd trigonometric sums
$$
 S_k(t)=\sum_{j=1}^n \binom{2n}{n-j}j^k\sin(jt).
$$
Then $f_n^{(k)}=2^{1-2n}(-1)^{(k+1)/2}S_k$ for odd $k$. It is enough to have $S_k(t)>0$ for all designated $k$ whenever $0<t<\pi$ maximizes the absolute value of $S_r$ on that interval. Indeed, the endpoints give zero and reflection changes every odd sign simultaneously. At the normalized translates of the limiting product the required signs follow by division by the derivative of order $r$. If they failed for arbitrarily small positive $p$, take an angle subsequence and fix one failed order. The nonzero limiting derivative and the strict inequalities contradict continuity. This is a compactness argument for each finite list.

Write $\rho=(n-1)/n$, $A=2n\rho^r$. For every $n\ge2$ the condition
$$
 4 n^3 (n-1)^r \le n^r
$$
is sufficient. Indeed, after dividing by $n^r$ the top two terms are $\sin(nt)+A\sin((n-1)t)$. The remaining terms have absolute sum at most
$$
 T_*=\sum_{h=2}^{\infty}\frac{A^h}{h!}
 \le \frac{A^2}{2(1-A/3)}.
$$
Here $1-h/n\le\rho^h$ for $h\le n$ and $\binom{2n}{h}\le(2n)^h/h!$. At $t_0=\pi/(2n)$ the normalized sum is at least $1+A\cos(t_0)-T_*$. For $\pi/n\le t\le\pi$ its absolute value is at most
$$
 (1+2A\cos(t)+A^2)^{1/2}+T_*
 \le 1+A\cos(\pi/n)+A^2/2+T_*.
$$
The first bound uses the modulus of the complex sum of the two leading frequencies. The second is the tangent bound for the square root. Now
$$
 \cos(t_0)-\cos(\pi/n)=2\sin(3\pi/(4n))\sin(\pi/(4n))\ge 3/(2n^2).
$$
The lower chord of sine applies to both arguments. Since $A\le1/(2n^2)\le1/8$, one has $A/2+2T_*/A\le A(1/2+24/23)<3/(2n^2)$. Therefore every absolute maximum in the positive half period lies strictly below $\pi/n$, where every sine in the sum is positive. The threshold persists at all greater orders.

## An exact finite test below the threshold

Let $u=(1+\cos t)/2$. Up to a positive scalar, $S_k(t)=\sin t\,P_k(u)$. Differentiating $f_n$ gives $P_1(u)=u^{n-1}$. Since $S_{k+2}=-S_k''$, we may multiply the next polynomial by an extra factor two at each step and use
$$
 P_{k+2}=2 P_k+(6u-3)P_k'-2u(1-u)P_k'' .
$$
For coefficients $a_j$ in ascending order the next vector has entries $2(j+1)^2 a_j-(j+1)(2j+3)a_{j+1}$, with absent entries zero. A positive factor independent of $u$ does not affect the maximizing locations or the sign of a given order.

For each degree process the odd orders in increasing order. Use $D=65536$. At order $r$ choose an integer $b<D$ at least as large as the preceding cutoff, starting with zero, and require strictly positive Bernstein coefficients of $P_r$ on $[b/D,1]$. The exact test of the chosen $b$ suffices. There is no reliance on the search producing a minimal value. By induction all the lower odd polynomials are positive on this interval as well.

Put $H(u)=u(1-u)P_r(u)^2$. A rational sample $w$ gives a strictly positive lower bound $H(w)$ for the maximum. The sample can be chosen by searching for a critical point using the polynomial $(2u-1)P_r-2u(1-u)P_r'$. Its quality affects only the speed or success of the certificate. No root isolation is assumed. On $[0,b/D]$ the calculation subdivides until every Bernstein coefficient of $H$ is strictly less than $H(w)$. Thus all maximizers belong to the part where the signs hold. When $b=0$ the positive test already covers the whole interval.

For a polynomial $\sum_{j=0}^m a_j x^j$ on the unit interval, its degree-$m$ Bernstein coefficient with index $i$, multiplied by $m!$, is
$$
 \sum_{j=0}^i \binom ij j!(m-j)!\,a_j .
$$
This follows by inserting the binomial expansion of $(x+(1-x))^{m-j}$ in each monomial. Bernstein basis functions are nonnegative and sum to one. The program first changes variables from the target interval to the unit interval, clearing the positive denominator. In a midpoint split, the sums of neighboring coefficients replace their averages. Values after $i$ additions are therefore scaled by $2^i$ and need a further factor $2^{m-i}$. Both children have scale $2^m$ times the parent scale, which the comparison with the sample tracks exactly.

## A second calculation

The Fourier check forms the polynomials from the original binomial weights using $\sin(jt)/\sin t=U_{j-1}(2u-1)$. It tests proportionality to the differentiated vector with positive leading coefficients. It accepts the first program's cutoff only after verifying positivity independently. For any polynomial $P$ of degree at most $m$ on $[a/d,b/d]$, the test uses the coefficients of
$$
 d^m(1+v)^m P\left(\frac{a+bv}{d(1+v)}\right).
$$
Strictly positive coefficients imply strict positivity including both endpoints by the constant and leading entries. On the lower interval apply this test to the difference between a separately sampled value and the squared objective. To subdivide the positive parameter ray at one, substitute $1+2v$ and $v/(v+2)$ and clear the denominators. Reversal, translation and a power-of-two rescaling implement the second substitution. Both pieces include the dividing point. A depth limit raises an error and cannot produce a passing record.

Run the following commands with Python 3.10 or later and assertions enabled.

    python -B odd-orders.py 24
    python -B odd-direct.py 24

[First output](odd-orders.csv) · [Second output](odd-direct.csv)

The finite part covers 1,374 degree and order pairs. The first program accepts 27,289 subintervals with maximum depth 11. At degree 24 the analytic threshold begins at odd order 257. The separate calculation recovers the same counts. Both use the same limiting polynomial and analytic reduction. Neither tests a finite mesh of positive exponents.
