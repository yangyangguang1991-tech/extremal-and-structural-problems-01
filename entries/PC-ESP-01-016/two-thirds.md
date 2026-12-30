# A direct sharp variance inequality through exponent two thirds

**Abstract.** We give an elementary argument for the sharp subunit variance inequality through exponent $2/3$ in every degree. In a telescoping sum of elementary symmetric means we keep both the variance at degree two and the modulus of the first mean at the last degree. In the other case one root is isolated, and a critical point near it leaves too little room for a second exceptional root. The proof includes the equality case and a quantitative concentration estimate.

## 1. Statement

Let $P$ be a monic complex polynomial of degree $n\ge2$ with zeros $z_1,\ldots,z_n$ and critical points $w_1,\ldots,w_{n-1}$, counted with multiplicity. Write
$$
h=\max_i\min_j|z_i-w_j|,\qquad
\sigma_p=\min_{c\in\mathbb C}\left(\frac1n\sum_i |z_i-c|^p\right)^{1/p}.
$$

**Theorem.** For every $c\in\mathbb C$,
$$
nh\le\left(\sum_{i=1}^n |z_i-c|^{2/3}\right)^{3/2}.
$$
The inequality is strict if at least two roots differ from $c$, counting multiplicities. For $0<p\le2/3$ this gives $h\le n^{1/p-1}\sigma_p$. Among polynomials with at least two distinct zeros, equality holds precisely when one zero has multiplicity $n-1$.

See [Khavinson, Pereira, Putinar, Saff and Shimorin](https://arxiv.org/abs/1010.5167) for the variance problem and [Eriksson](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/) for related growth estimates. The first-deviation inequality reported by [Zhang, Theorem 1.4](https://hexagonmath.org/pdf/2612.04066v1#page=2) implies the subunit bound for all $0<p<1$ by subadditivity. For the equality example see [Khavinson et al., p. 5](https://arxiv.org/pdf/1010.5167#page=5) and [Zhang, Remark 1.3](https://hexagonmath.org/pdf/2612.04066v1#page=2). Our purpose is a direct argument independent of that theorem. We develop the product method of [A078](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A078/paper.md) and the separation argument of [the half-exponent supplement](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-016/variance-half.md). All estimates needed here are proved below.

## 2. A product at a root

Translate the prescribed center to zero. The cases of at most one nonzero root are treated in Section 6. With at least two nonzero roots, scale to $\sum |z_i|^{2/3}=1$. Then $T=\sum |z_i|<1$. At degree two, $2h$ is the distance between the roots and is at most $T$. Let $m=n-1\ge2$.

We have $\sum |w_j|\le mT/n$. Indeed, compress the diagonal matrix of roots to the orthogonal complement of the unit constant vector. In a basis starting with the unit constant vector, the first principal cofactor of $zI-\operatorname{diag}(z_i)$ is $P(z)\sum_i(z-z_i)^{-1}/n=P'(z)/n$, initially away from the roots and hence identically. This is the characteristic polynomial of the compression. In an orthonormal Schur basis each diagonal entry $w_j$ is a convex combination of the roots with weights the squared component moduli. For each fixed root index these weights sum to the corresponding diagonal of the orthogonal projection, namely $m/n$.

Suppose some root has all critical points at distance at least $1/n$. It is simple. If it were zero then the sum of the critical moduli would be at least $m/n$, impossible. Rotate it to $z_1=t>0$. Put
$$
x_j=-\frac{w_j}{t-w_j},\quad y_j=|x_j|,\quad b=\frac1m\sum_j y_j\le T,
\qquad J=n\int_0^1\prod_{j=1}^m(1-s+sx_j)\,ds .
$$
The integrand is $P'(t(1-s))/P'(t)$. Using $|P'(t)|=n\prod|t-w_j|\ge n^{1-m}$ and applying the arithmetic-geometric mean inequality to the remaining powers $|z_i|^{2/3}$ gives
$$
|J|=\frac{n|P(0)|}{t|P'(t)|}
\le n^m\prod_{i>1}|z_i|
\le n^m\left(\frac{1-t^{2/3}}m\right)^{3m/2}.\qquad(1)
$$
We also have
$$
n^{1-m}\le|P'(t)|=\prod_{i>1}|t-z_i|
\le\left(\frac{(m-1)t+T}{m}\right)^m .\qquad(2)
$$

## 3. Keeping the second symmetric mean

Suppose first that $T\le A=3/4$. Write $c_j(x)=e_j(x)/\binom mj$ for the symmetric means with $c_0=1$, put $u=c_1(x)$ and write $b_j=c_j(y)$. Beta integration gives $J=\sum_{j=0}^m c_j(x)$. For $2\le j\le m$ use the polynomial identity
$$
mj\binom mj\big(u c_{j-1}(x)-c_j(x)\big)
=\sum_{i<l}(x_i-x_l)^2 e_{j-2}(x_{\widehat i,\widehat l}).
$$
The two marked indices are omitted. On the left the expression is $(m-j+1)e_1e_{j-1}-mj e_j$. On each side a squarefree monomial has coefficient $-j(j-1)$ and one with exactly one repeated index has coefficient $m-j+1$. These exhaust the terms.

Write $x_i=y_i e^{\mathrm i\theta_i}$, with arbitrary phase at zero. Split the squared modulus of each difference into $(y_i-y_l)^2$ and $2y_i y_l(1-\cos(\theta_i-\theta_l))$. The first contribution is bounded by the identity at $y$. For any subset $U$ of size $j$, the sum of twice the cosine deficits over its pairs is $j^2-|\sum_{i\in U}e^{\mathrm i\theta_i}|^2\le j^2$. Thus
$$
|u c_{j-1}(x)-c_j(x)|\le b b_{j-1}-b_j+(j/m)b_j.
$$
Put $s=|u|$ and $B=b_2$. At $j=2$ there is a second estimate. The identity for differences and the variance formula give
$$
 |u^2-c_2(x)|\le
 \frac{m\sum_i y_i^2-m^2s^2}{m^2(m-1)}
 =\frac{m b^2-s^2}{m-1}-B .
$$
The two bounds at degree two differ by $2B/m-(b^2-s^2)/(m-1)$, with the first bound taken minus the second. Use the better one. Telescoping from degree two to $m$ leaves the last term $u c_m(x)$, whose modulus is at most $s b_m$. Since $b\le A$, we obtain
$$
\begin{aligned}
 R&=|1-(1-u)J|,\\
 G&=\max\left(0,\frac{2B}{m}-\frac{A^2-s^2}{m-1}\right),\\
 R&\le A^2+\sum_{j=2}^{m-1}(A-1+j/m)b_j+s b_m-G . \qquad(3)
\end{aligned}
$$
In particular the subtraction of $G$ is valid even after replacing $b$ by $A$, since this replacement can only decrease the guaranteed saving.

## 4. The two endpoints and the change of slope

For $m\ge9$ we may drop $G$ and replace $s$ by $A$. By Maclaurin's inequalities the sequence $b_j/A^j$ is nonincreasing and belongs to $[0,1]$. It is therefore a convex combination of initial-segment indicators, allowing the empty segment. The coefficients $(A-1+j/m)A^j$ change sign at most once from negative to positive. The largest prefix sum is zero or the full sum. Summation gives
$$
R\le\max\left(A^2,A^{m+1}+\frac1m\sum_{j=2}^m j A^j\right)<0.982 .
$$
For $9\le m\le12$ the second expression is largest at nine, where it is below $0.981$. For $m\ge13$ it is at most $A/(m(1-A)^2)=12/m$, since the omitted term at $m+1$ alone pays for $A^{m+1}$. Dropping $t^{2/3}$ in (1) gives $|J|\le ((m+1)/m^{3/2})^m<0.001$ for $m\ge9$ by monotonicity. This contradicts $1\le R+(1+s)|J|$.

For $2\le m\le8$ define
$$
 D=\sum_{j=2}^{m-1}(A-1+j/m)A^j,\qquad Z=D+sA^m .
$$
The empty sum is zero. Every summand in $D$ is nonnegative since $2/m\ge1/4$. For $j\ge2$, Maclaurin's inequalities give $b_j/A^j\le B/A^2$. Hence
$$
 R\le A^2+\frac{B}{A^2} Z-G,\qquad 0\le B\le A^2 .
$$
For a fixed $s$ the right side is piecewise linear in $B$. It is nondecreasing until
$$
 B_*=\frac{m(A^2-s^2)}{2(m-1)}\in[0,A^2] .
$$
It suffices to test $B=A^2$ and $B=B_*$. Let $I$ be an upper bound for $|J|$. At the first endpoint use $-s^2/(m-1)+(A^m+I)s\le (m-1)(A^m+I)^2/4$. At the change of slope use $s(1-s^2/A^2)\le 2A/(3\sqrt3)<0.39 A$. The respective upper bounds for $R+(1+s)|J|$ are
$$
\begin{aligned}
 U&=A^2+D-\frac{2A^2}{m}+\frac{A^2}{m-1}+I+\frac{m-1}{4}(A^m+I)^2,\\
 V&=A^2+\frac{m}{2(m-1)}(D+0.39 A^{m+1})+(1+A)I .
\end{aligned}
$$
Here are rational bounds, with all terminating decimals exact.
$$
\begin{array}{c|rrrrrrr}
m&2&3&4&5&6&7&8\\ \hline
t_0&.40&.22&.14&.11&.08&.07&.05\\
c&.54&.36&.26&.22&.18&.16&.13\\
I&.110&.062&.026&.007&.002&.001&.001
\end{array}
$$
In each column
$$
 \left(\frac{(m-1)t_0+A}{m}\right)^m<n^{1-m},\quad
 c^3<t_0^2,\quad n^{2m}\left(\frac{1-c}{m}\right)^{3m}<I^2 .
$$
Thus (2) gives $t>t_0$, and (1) yields $|J|<I$. Direct substitution gives $U<0.953$ and $V<0.940$ in every column. The two tests contradict $1\le R+(1+s)|J|$. This completes the case $T\le3/4$.

## 5. The isolated root

Suppose $T>3/4$. Pick a root $\alpha$ of largest modulus $L$ and put $a=L^{2/3}$ and $E=T-L$. Writing $T$ as a sum of powers $3/2$ of nonnegative masses of total one gives
$$
 T\le\sqrt a,\qquad T\le a^{3/2}+(1-a)^{3/2}.
$$
Thus $a>1/2$. The latter right side is increasing above $1/2$ and is less than $3/4$ at $a=0.699$, since the two terms there are below $0.5845$ and $0.1653$. Squaring also gives
$$
 a>0.699,\qquad L>0.584,\qquad 0<E<0.166,\qquad E/L<0.285 .
$$
The largest root is unique.

For $n\ge4$ put $r=T/n$. Then $2r<L-E$ since $3E<L$. On $|z-\alpha|\le r$ the other roots and zero are absent. After removal of the pole at $\alpha$,
$$
 z(z-\alpha)\frac{P'(z)}{P(z)}
 =nz-m\alpha+(z-\alpha)\sum_{z_i\ne\alpha}\frac{z_i}{z-z_i}.
$$
On the boundary the linear part has modulus at least $nr-L=E$. The error is at most $rE/(L-r-E)<E$. The linear zero lies at distance $L/n<r$. By Rouché's theorem there is a critical point $w_*$ inside the disk, since the continued expression at $\alpha$ equals $\alpha\ne0$.

For $n=3$ write the other two roots as $v\pm e$, so $|v|,|e|\le E/2$. Set $d=\alpha-v$ and take a square root $b_*$ of $d^2+3e^2$ with $\operatorname{Re}(b_*\overline d)\ge0$. Differentiating $(z-\alpha)((z-v)^2-e^2)$ gives a critical point $w_*=v+(d+b_*)/3$. Now $|b_*+d|\ge|d|$ and
$$
 3|\alpha-w_*|\le |d|+|d-b_*|
 \le L+E/2+\frac{3E^2}{4(L-E/2)}<T ,
$$
where the strict inequality uses $2E<L$. Consequently in all degrees under discussion the exceptional root $t$ cannot be $\alpha$.

We have $t\le E$. The distance from $t$ to $\alpha$ is at most $T<1$ and its distance to each of the other $n-2$ roots is at most $E$ because both moduli are included in the same sum $E$. For $3\le n\le6$ this gives $|P'(t)|<E^{n-2}<n^{2-n}$, contradicting (2).

For $n\ge7$, $|w_*|>L-T/n>0.816L$. Therefore $y_*\le |w_*|/(|w_*|-t)<1.55$. The compression bound gives
$$
 \sum_{j\ne *}|w_j|<mT/n-(L-T/n)=E .
$$
Using $|t-w_j|\ge1/n$ now yields
$$
 b<\frac{1.55+0.166 n}{n-1}<0.46 .
$$
Maclaurin's inequalities give $|J|\ge1-\sum_{j=1}^m b^j>1-0.46/0.54>0.14$. But (1) with $m\ge6$ gives $|J|\le((m+1)/m^{3/2})^m<0.012$. This last contradiction proves strictness.

## 6. Equality and concentration

With all roots at the center both sides vanish. With exactly one root away from the center, translation and scaling give $z^{n-1}(z-1)$. Differentiation gives $h=1/n$, and the minimum of the sum of the $p$th powers of distances is one for $0<p\le2/3$ by subadditivity. This also treats two distinct roots in degree two.

For a nonconstant root list and $0<p<2/3$ take a minimizing center, which exists by continuity and coercivity. Set $S=\sum |z_i-c|^p$ and $v=\max_i |z_i-c|^p/S$. Then
$$
 \frac{nh}{S^{1/p}}\le
 \left(\sum_i (|z_i-c|^p/S)^{2/(3p)}\right)^{3/2}
 \le v^{1/p-3/2}.
$$
Equality at one forces $v=1$. If the left side is at least $1-\epsilon$ with $0\le\epsilon<1$, the fraction of the mass outside a largest term is at most $1-(1-\epsilon)^{2p/(2-3p)}$. At $p=2/3$ the strict result for two or more nonzero distances gives the equality case directly.

## Reproduction

Run [two-thirds.py](two-thirds.py) in this directory using Python 3.11 or later with assertions enabled. The [expected output](two-thirds.txt) gives the rational checks. The coefficient proof of the polynomial identity applies to arbitrary inputs. The numerical examples in the program illustrate that identity.
