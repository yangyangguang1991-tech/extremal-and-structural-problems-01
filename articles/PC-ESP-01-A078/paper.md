# An explicit all-degree estimate for the first variance

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A078

Let $P$ be monic of degree $n$ with complex roots $z_i$ and critical points $w_j$, counted with multiplicity. Put $m=n-1$,
$$
\sigma_1=\min_{c\in\mathbb C}\frac1n\sum_i|z_i-c|,\qquad h=\max_i\min_j|z_i-w_j|.
$$
For $n\ge3$ and $\sigma_1>0$ we give an elementary estimate
$$
\frac{h}{\sigma_1}<\min\left\{\frac32,\frac1{1-1/\sqrt m}\right\}.
$$
At degree two the critical point is the midpoint and $h=\sigma_1$. If $\sigma_1=0$ all roots agree and $h=0$.

[Khavinson, Pereira, Putinar, Saff and Shimorin](https://arxiv.org/abs/1010.5167) formulate the variance conjecture. [Eriksson](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/) gives earlier estimates and cases with restricted support. [Teng Zhang, Theorem 1.4](https://hexagonmath.org/pdf/2612.04066v1#page=2) states $h\le\sigma_1$ in all degrees. Our proof does not rely on that result. For the normalized derivative on a segment see [his equations (1.2) and (1.6)](https://hexagonmath.org/pdf/2612.04066v1#page=3). This note isolates a product estimate yielding $1+O(n^{-1/2})$ without obtaining the exact constant one.

## Normalization

The modulus comparison below is a case of [Malamud, Theorem 4.6](https://arxiv.org/pdf/math/0304158#page=19). For a monic polynomial with zeros $z_i$, the compression of $\operatorname{diag}(z_i)$ to the orthogonal complement of $e=(1,\ldots,1)/\sqrt n$ has characteristic polynomial $P'/n$. Indeed the associated cofactor is $P(z)e^*(zI-\operatorname{diag}(z_i))^{-1}e=P'(z)/n$, first off the zeros and hence identically. In an orthonormal Schur basis $u_j$ of this complement the diagonal entries are the critical points $w_j$ in some order. Thus $w_j=\sum_i|u_{ij}|^2z_i$. The sum over $j$ of the weights for a fixed $i$ is the corresponding diagonal entry of $I-ee^*$, namely $(n-1)/n$. In particular
$$
\sum_j|w_j|\le\frac{n-1}{n}\sum_i|z_i|.
$$

Translate a minimizing center to zero, scale to $\sum|z_i|=n$, and rotate a chosen root to $z_1=t\ge0$. Such a center exists by continuity and divergence at infinity. Assume $|t-w_j|\ge1/a$ for every $j$, with $0<a<1$. The compression bound forces $t>0$, and the root is simple. Define
$$
x_j=-\frac{w_j}{t-w_j},\quad y_j=|x_j|,\quad
u=\frac1m\sum_jx_j,\quad p=\frac1m\sum_jy_j\le a,
$$
$$
R_x(s)=\prod_j(1-s+sx_j)=\frac{P'(t(1-s))}{P'(t)},\qquad J_x=n\int_0^1R_x(s)\,ds.
$$
Integration and the arithmetic-geometric mean inequality give
$$
|J_x|=\frac{n|P(0)|}{t|P'(t)|}\le a^m\prod_{i>1}|z_i|
\le\left(a\frac{n-t}{m}\right)^m\le e a^m.
$$

## A product identity

Use subscripts after a comma to indicate omitted factors. On differentiating $(1-s+su)R_x$ and subtracting $-n(1-u)R_x$, the remainder is $m^{-1}\sum_{i,l}(x_i-x_l)R_{x,i}$, since $(1-s+su)(x_i-1)+(1-u)(1-s+sx_i)=x_i-u$. Pair the two orders and use $R_{x,i}-R_{x,l}=s(x_l-x_i)R_{x,il}$. Integration now gives
$$
1-(1-u)J_x=u\prod_jx_j+\frac1m\int_0^1s\sum_{i<l}(x_i-x_l)^2R_{x,il}(s)\,ds .
$$

Write $b_j=e_j(y)/\binom mj$ for the elementary symmetric means, with $b_0=1$ and $b_1=p$. Expansion and beta integration yield $J_y=\sum_{j=0}^m b_j$. Split
$$
|x_i-x_l|^2=(y_i-y_l)^2+2y_i y_l(1-\cos(\theta_i-\theta_l))
$$
using arbitrary phases for zero entries. The endpoint and radial contributions are bounded together by the right side of the product identity at $y$, hence by
$$
1-(1-p)J_y=p^2-(1-p)\sum_{j=2}^m b_j.
$$
For the angular part, fix a set $U$ of $j$ indices. The sum of $2(1-\cos(\theta_i-\theta_l))$ over unordered pairs in $U$ equals $j^2-|\sum_{i\in U}e^{\mathrm i\theta_i}|^2\le j^2$. The other factors are $\prod_{i\in U}y_i$ and
$$
\frac1m\int_0^1s^{j-1}(1-s)^{m-j}\,ds=\frac1{mj\binom mj}.
$$
Consequently
$$
|1-(1-u)J_x|\le a^2+\sum_{j=2}^m(a-1+j/m)b_j.
$$
Maclaurin's inequalities imply that $b_j/a^j$ decreases weakly from at most one. Write this sequence as a mixture of initial segment indicators, including the empty segment, by using successive differences. Since $a-1+j/m$ changes sign at most once, from negative to positive, the largest weighted prefix sum with weights $a^j$ is either zero or the full sum. Telescoping yields
$$
|1-(1-u)J_x|\le D_m(a)=\max\left\{a^2,a^{m+1}+\frac1m\sum_{j=2}^m ja^j\right\}.
$$

## Two choices of the parameter

First set $v=\sqrt m$ and $a=1-1/v$. In the formula for $D_m$, the omitted tail of $\sum ja^j/m$ from $j=m+1$ on dominates $a^{m+1}$. Thus $D_m\le a/(m(1-a)^2)=a$. The first two terms in the logarithm bound give
$$
v(1+a)e a^m\le(2v-1)e^{1/2-v}\le 2/e<1.
$$
The middle expression has its maximum at $v=3/2$. This contradicts $1\le D_m+(1+a)e a^m$.

For $m\ge9$ this proves the other estimate too. In the remaining cases use $a=2/3$. Simplicity gives
$$
n a^{-m}\le|P'(t)|=\prod_{i>1}|t-z_i|\le\left(\frac{(m-1)t+n}{m}\right)^m .
$$
For $m=2,\ldots,8$ the lower bounds $t_*=2,3/2,5/4,1,1,1,1/2$ follow by substituting in this inequality. Set $r=(a(n-t_*)/m)^m$, so $|J_x|\le r$.

For $m=3,4$ the angular contribution of pairs alone is exactly $(p^2-|u|^2)/(m-1)$ in the radial majorant, by summing $2y_i y_l(1-\cos(\theta_i-\theta_l))$. Thus the coefficient of $b_2$ becomes $a-1$. For $j\ge3$ the coefficients are nonnegative and $b_j\le a^{j-2}b_2$ by Maclaurin. The combined coefficient
$$
K=a-1+\sum_{j=3}^m(a-1+j/m)a^{j-2}
$$
is nonnegative in both cases. Use $b_2\le a^2$ and $|u|r-|u|^2/(m-1)\le(m-1)r^2/4$. We would need
$$
1\le\begin{cases}
a^2(1+K+1/(m-1))+r+(m-1)r^2/4,&m=3,4,\\
D_m(a)+(1+a)r,&m=2,5,6,7,8 .
\end{cases}
$$
For $m=2,\ldots,8$ in order the right sides rounded upward to thousandths are $0.926,0.903,0.870,0.953,0.831,0.732,0.691$. The accompanying integer arithmetic checks the lower thresholds and these ceilings exactly. All are below one, a contradiction.

For $0<p<1$ put $\sigma_p=\min_{c\in\mathbb C}(n^{-1}\sum_i|z_i-c|^p)^{1/p}$. Subadditivity gives $\sigma_1\le n^{1/p-1}\sigma_p$. The example $z(z-1)^{n-1}$ of [Khavinson et al., p. 5](https://arxiv.org/pdf/1010.5167#page=5) has $h=1/n$ and $\sigma_p=n^{-1/p}$, since the distances to zero and one have sum at least one and the center one attains the minimum. See also [Zhang, Remark 1.3](https://hexagonmath.org/pdf/2612.04066v1#page=2). The displayed estimate therefore gives the asymptotic equivalent $n^{1/p-1}$ for the worst ratio at any fixed such $p$.
