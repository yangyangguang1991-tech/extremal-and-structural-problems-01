# A direct variance bound through exponent one half

## Result

Let $P$ be a monic complex polynomial of degree $n\ge2$ with zeros $z_i$ and critical points $w_j$, all counted with multiplicity. Put $h=\max_i\min_j|z_i-w_j|$. We give a proof of

$$
 n h\le\left(\sum_{i=1}^n |z_i-c|^{1/2}\right)^2\qquad(c\in\mathbb C).
$$

In particular, for $0<p\le1/2$ and $\sigma_p=\min_c(n^{-1}\sum_i|z_i-c|^p)^{1/p}$, we have $h\le n^{1/p-1}\sigma_p$. The constant is sharp. For a nonconstant list of zeros, equality after minimization holds exactly when $n-1$ zeros coincide. At degree two this includes every pair of distinct zeros.

The argument uses the product identity of [article A078](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A078/paper.md), proved below for completeness. It is independent of the full first-deviation theorem reported in [Zhang, Theorem 1.4](https://hexagonmath.org/pdf/2612.04066v1#page=2). For the sharp example see [Khavinson et al., p. 5](https://arxiv.org/pdf/1010.5167#page=5) and [Zhang, Remark 1.3](https://hexagonmath.org/pdf/2612.04066v1#page=2). [Eriksson](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/) gives a growth bound with an additional harmonic-number factor for $0<p<1$.

## Reduction

Translate $c$ to zero. Unless all zeros are there, scale so $\sum_i\sqrt{|z_i|}=1$. Write $m=n-1$, $T=\sum_i|z_i|\le1$ and $L=\max_i|z_i|$. For $n=2$ the midpoint and the triangle inequality prove the result. For the remainder take $n\ge3$. We prove $h<1/n$ when at least two zeros are nonzero. Under this assumption $T<1$.

The compression of $\operatorname{diag}(z_i)$ to the orthogonal complement of $(1,\ldots,1)/\sqrt n$ has characteristic polynomial $P'/n$. This follows from the diagonal cofactor in a basis beginning with that unit vector, using the resolvent and then polynomial continuation. In an orthonormal Schur basis of the complement each diagonal entry is a weighted average of the $z_i$ with weights the squared component magnitudes. For each $i$ the sum of the weights is the corresponding diagonal entry $m/n$ of the projection. Therefore

$$
 \sum_j |w_j|\le (m/n)T.
$$

If a chosen root has distance at least $1/n$ from every critical point, it is simple. It cannot be zero, by the last inequality. Rotate it to a positive real number $t$. Set

$$
 x_j=-w_j/(t-w_j),\quad y_j=|x_j|,\quad
 b=m^{-1}\sum_j y_j\le T,
 \quad J=n\int_0^1\prod_j(1-s+sx_j)\,ds .
$$

The integrand is $P'(t(1-s))/P'(t)$. Integration and $|P'(t)|\ge n^{1-m}$ give, numbering $t$ first,

$$
 |J|=\frac{n|P(0)|}{t|P'(t)|}
 \le n^m\prod_{i>1}|z_i|
 \le\left(\frac{n}{m^2}\right)^m.
$$

The last step applies the arithmetic-geometric mean inequality to the square roots of the moduli. For $m\ge3$ the upper bound is at most $(4/9)^3$.

## A root dominating the other moduli

Suppose $L$ is attained at the root $\alpha$, let $E=T-L>0$ and suppose $E<L/5$. There is a critical point $w_*$ with $|w_*-\alpha|<(L+E)/n$. To see this, put $r=(L+E)/n$. On the closed disk with center $\alpha$ and radius $r$ no other zero occurs, since $L-r>E$. The function $z(z-\alpha)P'(z)/P(z)$ has a removable singularity at $\alpha$ and equals

$$
 nz-m\alpha+(z-\alpha)\sum_{z_i\ne\alpha}\frac{z_i}{z-z_i}.
$$

On the boundary the linear term has modulus at least $nr-L=E$. The error has modulus at most $rE/(L-r-E)<E$, since $2r<L-E$ follows from $E<L/5$ and $n\ge3$. Rouché's theorem gives the asserted critical point. The apparent pole at $\alpha$ has nonzero limiting value $\alpha$, and the disk avoids zero. Furthermore

$$
 |w_*|>L-(L+E)/n,\qquad
 \sum_{j\ne *}|w_j|\le E
$$

by the compression estimate. In particular $\alpha$ cannot be the chosen root, since $T<1$.

At degree three, if $t>1/2$, then $E\le(1-\sqrt t)^2<t/5$ and the preceding argument applies with $\alpha=t$. If $t\le1/2$ and $T\le16/25$, the product at $t$ satisfies

$$
 1/3\le |P'(t)|\le ((t+T)/2)^2\le(57/100)^2<1/3,
$$

a contradiction. This leaves degree three only when $T>16/25$.

## The range above sixteen twenty-fifths

Suppose $T>16/25$. With $a=\sqrt L$ one has $T\le a$ and $T\le a^2+(1-a)^2$. The latter function is increasing for $a>1/2$ and at $a=19/25$ it is below $16/25$. Thus $a>19/25$, $E<(6/25)^2$ and $E/L<36/361<1/10$. The preceding disk argument applies. Any remaining candidate $t$ has $t\le E$.

If $n=3$, the distance from $t$ to the third root is at most $E$ and its distance to $\alpha$ is at most $T$. Hence $|P'(t)|\le ET<1/3$, impossible. For $n\ge4$ we have $|w_*|>(29/40)L$ and $y_*\le 29/25$. All other $y_j$ sum to at most $nE$. Consequently

$$
 b\le\frac{29}{25m}+\frac{n}{m}E<47/100.
$$

Expansion and beta integration give $J=\sum_{j=0}^m e_j(x)/\binom mj$, where $e_j$ is the elementary symmetric polynomial. Maclaurin's inequalities applied to $y$ give $|J|\ge1-\sum_{j=1}^m b^j>1-47/53>(4/9)^3$. This contradicts the product bound.

## The range up to sixteen twenty-fifths

It remains to consider $m\ge3$ and $b\le T\le A=16/25$. Let $u=m^{-1}\sum_jx_j$ and $R(s)=\prod_j(1-s+sx_j)$. Write $R_{il}$ for the product omitting factors $i,l$. Differentiating $(1-s+su)R(s)$ and collecting the ordered pairs in opposite orders gives

$$
 1-(1-u)J=u\prod_j x_j+
 \frac1m\int_0^1 s\sum_{i<l}(x_i-x_l)^2 R_{il}(s)\,ds .
$$

Indeed, after adding $n(1-u)R$ to the derivative, the remaining sum is $\sum_i(x_i-u)R_i$, where $R_i$ omits the $i$th factor. Pairing uses $R_i-R_l=s(x_l-x_i)R_{il}$.

Set $b_j=e_j(y)/\binom mj$. In absolute value split each squared difference into $(y_i-y_l)^2+2y_i y_l(1-\cos(\theta_i-\theta_l))$, using phases $\theta_i$ of the $x_i$ and arbitrary phases at zero. The endpoint and the first part together are bounded by the same identity at the nonnegative list $y$, namely $1-(1-b)\sum_{j=0}^m b_j$. For the angular part on a fixed set of $j$ indices, the sum of twice the cosine deficits over pairs is $j^2-|\sum e^{\mathrm i\theta_i}|^2\le j^2$. Its integral coefficient is $1/(mj\binom mj)$ by beta integration. It follows that

$$
 |1-(1-u)J|\le A^2+\sum_{j=2}^m(A-1+j/m)b_j.
$$

Maclaurin's inequalities make $b_j/A^j$ a decreasing sequence in $[0,1]$, allowing equality. By successive differences it is a convex combination of initial-segment indicators, including the empty segment. The coefficients $A-1+j/m$ change sign at most once, from negative to positive. Thus the maximum weighted prefix sum occurs at an endpoint. Summing the full geometric difference yields

$$
 |1-(1-u)J|\le\max(A^2,D_m),\qquad
 D_m=A^{m+1}+\frac1m\sum_{j=2}^m jA^j.
$$

The difference $D_{m+1}-D_m$ equals $A^{m+2}-(\sum_{j=2}^m jA^j)/(m(m+1))$. The subtracted quantity is at least $(1/2-1/(m(m+1)))A^m\ge(5/12)A^m$. Since $A^2<5/12$, the sequence decreases. Finally,

$$
 1\le \max(A^2,D_3)+(1+A)(4/9)^3 < 847/1000,
$$

where $D_3=A^4+2A^2/3+A^3$. This contradiction proves strictness when two or more moduli are positive.

## Sharpness and concentration

If exactly one root is nonzero, normalization and rotation give $P(z)=z^{n-1}(z-1)$. Its derivative is $z^{n-2}(nz-(n-1))$ and $h=1/n$. For $0<p\le1/2$ the minimum sum of the $p$th powers of the distances is one by subadditivity, attained at zero. For degree two the midpoint argument is strict in the square-root estimate if both distances to the chosen center are positive.

For $0<p<1/2$, take a minimizing center $c$, which exists by continuity and coercivity. Put $S=\sum_i|z_i-c|^p>0$, $v_i=|z_i-c|^p/S$ and $v=\max_i v_i$. The proved bound gives

$$
 \frac{n h}{S^{1/p}}\le \left(\sum_i v_i^{1/(2p)}\right)^2
 \le v^{1/p-2}\le1 .
$$

In particular equality requires $v=1$. If the left side is at least $1-\epsilon$ for $0\le\epsilon<1$, the sum of the $p$th powers of all distances except a largest one is at most $S(1-(1-\epsilon)^{p/(1-2p)})$. The stronger stability estimate in the companion supplement uses the first-deviation theorem. At the endpoint $p=1/2$, the strict inequality in the direct argument above gives the equality classification without that theorem.
