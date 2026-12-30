# Lower odd Taylor signs for trigonometric extremizers of degree at most forty

**Abstract.** For fixed degree at most forty and any fixed odd order, the derivatives of all lower odd orders have the prescribed strict signs when the exponent is sufficiently small. We prove a bound valid at every degree by comparing the loss of phase at two adjacent frequencies with the second moment of the entire frequency sum. The remaining cases reduce to 1928 finite cases with integer certificates.

## 1. Statement and scope

For a trigonometric polynomial $T$ of degree at most $n$, consider the quotient $\|T^{(r)}\|_\infty/\|T\|_p$ on a period, using probability measure. Translate and choose its phase so that $T^{(r)}(0)=\|T^{(r)}\|_\infty>0$.

**Theorem.** Fix integers $n\ge2$ and odd $r\ge1$. Suppose either $n\le40$ or
$$
 5n(n-1)^r\le n^r.
$$
There is a $p_0(n,r)>0$ such that for $0<p<p_0(n,r)$ every extremizer satisfies
$$
 (-1)^{(r-k)/2}T^{(k)}(0)>0\qquad(1\le k\le r,\quad k\ \text{odd}).
$$
For $n=1$ the signs hold for every $p>0$, since the constant is killed by differentiation and each pair of further derivatives multiplies the first harmonic by $-1$.

The same-parity test arises in the discussion of [Gorbachev, Problem 8](https://arxiv.org/pdf/2609.32072#page=37). It places no condition on intervening derivatives of even order. The threshold in $p$ can depend on both integer parameters. We use the limiting method of [A224](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A224/paper.md) and give its reduction here. The [degree-24 estimate](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A224/odd-signs.md) uses a different bound for large orders.

## 2. From small powers to a cosine power

The extremum exists by compactness of a coefficient sphere. Fix the derivative at zero and minimize the power integral. A nonzero imaginary part would strictly increase it over the real part. For $0<p<1$ all $2n$ zeros of the ordinary polynomial $z^nT$ in $z=e^{ix}$ are on the unit circle, and the trigonometric degree is $n$.

Indeed, a degree drop gives $T=Q$ with degree at most $n-1$. Otherwise an off-circle root $a$ pairs with $1/\overline a$ by reality. Dividing by $S(x)=|e^{ix}-a|^2$ gives a real trigonometric polynomial $Q$ of degree at most $n-1$. In the degree-drop case set $S=1$. Some nonzero real $V$ of degree at most one satisfies $(QV)^{(r)}(0)=0$. Both $S+\eta V$ and $S-\eta V$ stay positive for small $\eta$. Strict concavity on the positive axis makes the mean power integral of the two perturbations of $QS$ strictly smaller, a contradiction.

Factor the zeros into half-angle sines and absorb shifts and an overall sign to write the extremizer, up to a positive scalar, as
$$
 P_\theta(x)=\prod_{j=1}^{2n}\cos(x/2-\theta_j).
$$
The function $Y=-\log|P_\theta|$ has mean $2n\log2$ and a second moment bounded at fixed $n$ by the triangle inequality in $L^2$. These facts follow from the integrable square of the logarithm near a simple zero and the double-angle formula for the mean. Since $0\le e^{-s}-1+s\le s^2/2$ for $s\ge0$, one has $\log\|P_\theta\|_p=-2n\log2+O_n(p)$ uniformly. Every limiting tuple as $p$ decreases to zero therefore maximizes $P_\theta^{(r)}(0)$ over all angles.

This last function is a symmetric multilinear form on the planar unit vectors with angles $\theta_j$. For the planar equality criterion see [Waterhouse, Theorem 2 and Lemma 6](https://doi.org/10.1016/0024-3795%2890%2990284-J). Here is a direct verification for this form. Its positive maximum $M$ is also its maximum in absolute value by a sign change. Freeze all but two coordinates. The resulting symmetric matrix has norm at most $M$. At a maximizing tuple it sends each of the two unit vectors to $M$ times the other by equality in Cauchy-Schwarz. Nonparallel vectors therefore give eigenvalues $M,-M$ on their sum and difference. A traceless symmetric matrix gives a bilinear expression depending only on the sum of the two angles.

If the vectors are not all parallel, join nonparallel pairs by edges. This graph is connected since vectors in one parallel class are joined to every vector outside it. Fix a spanning tree. Make small opposite angle changes along its edges in sequence, keeping those edges nonparallel. Each change preserves the maximum. The tree differences form a basis of the hyperplane of zero sum, so analyticity would make the expression constant on the entire hyperplane of fixed angle sum. Yet the Fourier expansion contains frequencies $\epsilon\in\{-1,1\}^{2n}$ with coefficients
$$
 2^{-2n}\left(-\frac{i}{2}\sum_j\epsilon_j\right)^r.
$$
Only the two constant sign vectors have the same restriction as one another, up to a constant phase. A vector with exactly one minus sign gives a nonzero nonconstant term since $n\ge2$. This contradiction leaves parallel vectors only.

The limiting products consequently equal translates of $\pm f_n(t)$ with $f_n(t)=\cos^{2n}(t/2)$. For odd $k$ write
$$
 S_k(t)=\sum_{j=1}^n\binom{2n}{n-j} j^k\sin(jt),\qquad
 f_n^{(k)}(t)=2^{1-2n}(-1)^{(k+1)/2}S_k(t).
$$
By reflection we need only consider positive maximizers of $|S_r|$ in $(0,\pi)$. Both endpoints give zero. If $S_k$ is positive at these points for every odd $k\le r$, division by the designated derivative gives all required signs in the limit. A violating sequence with $p$ tending to zero would have a converging tuple and a fixed failed order along a subsequence, contradicting strictness. It remains to prove these sine inequalities.

## 3. Two adjacent frequencies

Put $A=2n(1-1/n)^r$, $w_h=\binom{2n}{h}(1-h/n)^r$ for $0\le h<n$, and $B=\sum_h w_h$. The analytic hypothesis gives $A\le2/5$. The weights satisfy $w_0=1$, $w_1=A$ and $w_h\le A^h/h!$ by Bernoulli's inequality. At $s=\pi/(2n)$ we obtain
$$
 n^{-r}S_r(s)=\sum_h w_h\cos(hs)
 \ge B-\frac{s^2}2 A(1+A)e^A.
$$
For $\pi/n\le t\le\pi$ put $Z(t)=\sum_h w_h e^{-iht}$. The squared modulus identity gives
$$
 B^2-|Z(t)|^2=2\sum_{h<j}w_hw_j(1-\cos((j-h)t))\ge 2A(1-\cos(\pi/n)).
$$
Consequently $n^{-r}|S_r(t)|\le |Z(t)|\le B-A(1-\cos(\pi/n))/B$. This is strictly less than the test value since $B\le e^A$ and
$$
 (1+A)e^{2A}\le(7/5)e^{4/5}<63/20<32/\pi^2
 \le 2(1-\cos(\pi/n))/s^2 .
$$
For the last bound use $\sin s/s\ge 2\sqrt{2}/\pi$ on $(0,\pi/4]$. The inequality $e^{4/5}<9/4$ follows by keeping terms through degree three and bounding the tail from degree four by a geometric series of ratio $4/25$. Use $\pi<22/7$ in the next comparison. Hence each positive maximizing point is in $(0,\pi/n)$, where every sine in every sum is positive.

## 4. The finite inequalities

Set $u=\sin^2(t/2)$ and $P_r(u)=S_r(t)/\sin t$. The identity
$$
 \frac{\sin(jt)}{\sin t}=\sum_{k=0}^{j-1}(-4)^k\binom{j+k}{2k+1}u^k
$$
follows by taking the coefficient of $z^{j-1}$ in $((1-z)^2+4uz)^{-1}$, first by the sine recurrence and then by geometric expansion. The objective to maximize is $H(u)=u(1-u)P_r(u)^2$, up to a positive factor.

At each fixed degree process the odd orders upwards until the analytic hypothesis first holds. Starting with cutoff one, choose a positive dyadic cutoff $b_r$ no greater than the preceding cutoff and prove that $P_r>0$ on $[0,b_r]$. All lower odd polynomials are then positive there by induction. If $b_r<1$, take a dyadic witness $w$ and prove $H(w)>H(u)$ for $b_r<u\le1$. This forces all maxima into the required range. No numerical estimate of the location of a true maximum is needed.

Write $m=n-1$ and $P_r(u)=\sum a_j u^j$. Multiplication of each term by $(u+(1-u))^{m-j}$ gives coefficients $b_i'=\sum_{j\le i}\binom{m-j}{i-j}a_j$ of $u^i(1-u)^{m-i}$. Thus the normalized Bernstein coefficients multiplied by $m!$ are $i!(m-i)!\,b_i'$. The coefficients in the unnormalized basis for $H$ of degree $2n$ come from convolution of $b'$ with itself followed by an index shift of one. If $H(w)=v/d$, the controls of the difference multiplied by $d(2n)!$ are
$$
 v(2n)!-d\,i!(2n-i)!\sum_{j+k=i-1} b'_j b'_k .
$$

Strictly positive controls suffice by the partition of unity. For a vector of degree $l$ the two half-interval vectors are obtained by de Casteljau subdivision. After $j$ levels of adjacent sums the first and last entries are multiplied by $2^{l-j}$. This gives the two child vectors with a common positive factor $2^l$ relative to exact midpoint averaging. One can also obtain the formula by substituting $u=x/2$ and $u=(1+x)/2$ into the Bernstein basis.

The program accepts successive left pieces whose controls are all positive, using at most sixteen bisections and clipping to the preceding cutoff. The witness is chosen with denominator $2^{32}$ using the sign of $(1-2u)P_r+2u(1-u)P_r'$ only as a search aid. The comparison uses its actual squared value. For the difference, a subdivision node with right endpoint at or below the cutoff needs no test. Every other node must either have strictly positive controls or be split. An unresolved node at the depth limit aborts the proof.

For degrees two through forty this covers 1928 pairs of degree and order. The first analytic order is 113 in degree twenty-four and 211 in degree forty. The finite calculation and the adjacent-frequency argument together prove the theorem.
