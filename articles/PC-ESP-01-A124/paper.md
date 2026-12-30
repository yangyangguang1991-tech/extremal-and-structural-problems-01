# A two-matrix reformulation of Lee's question and a lower bound in dimension eight

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A124

For unrestricted matrix size we reduce the sum-of-moduli problem to two positive semidefinite matrices with a single inequality on their difference. The reverse construction has an explicit error estimate. We also give a chain of real pairs in sizes four, six and eight with rationally certified values.

Let $1<p<2$. Over the real or complex field write $|A|=(A^*A)^{1/2}$ and $\|A\|_p^p=\operatorname{Tr}|A|^p$. For $m$ square matrices of order $n$ put
$$
 c_p(m,n)=\max_{\sum |A_i|\ne0}
 \frac{\|\sum_i A_i\|_p}{\|\sum_i |A_i|\|_p},\qquad
 c_p(m)=\sup_n c_p(m,n).
$$
Normalization to denominator one gives a compact set since each modulus is dominated by their sum. The triangle inequality and eigenvalue monotonicity give $c_p(m)\le m$.

For the question of [Tang and Zhang](https://arxiv.org/abs/2510.16846) and its subsequent formulation see [Bourin and Zhang, Problem 5.9](https://arxiv.org/pdf/2610.30538#page=17). See also [Qiu](https://arxiv.org/abs/2608.17565), [Pang](https://arxiv.org/abs/2608.18112) and [Zeng, Liu and Ratnavelu](https://arxiv.org/abs/2608.15558) for the distinction between the regimes above and below exponent two.

For $a=m-1\ge1$ the result is
$$
 c_p(m)^p=\sup_{S,R\ge0,\ S\ne0}
 \left\{\frac{\operatorname{Tr}(S^{1/2} R S^{1/2})^{p/2}}{\operatorname{Tr}S^p}:
 \operatorname{Tr}(R-S)_+^p\le a^{p-1}\operatorname{Tr}(R-S)_-^p\right\}.
$$
All finite sizes enter the supremum. Equality may be imposed in the constraint. The construction can increase the size and the formula does not give a fixed-size equivalence.

## From summands to a spectral constraint

Write $A_i=U_i X_i$ with $X_i=|A_i|$. Form the block rows $B=[X_i^{1/2}]_i$ and $E=[U_i X_i^{1/2}]_i$. Put $S=B^*B$, $R=E^*E$ and $\Delta=R-S$. The corresponding diagonal blocks coincide. Since $\sum A_i=EB^*$ and $\sum X_i=BB^*$, polar decomposition identifies the $p$th power of the quotient with
$$
 \frac{F(S,R)}{\operatorname{Tr} S^p},\qquad
 F(S,R)=\|R^{1/2}S^{1/2}\|_p^p=\operatorname{Tr}(S^{1/2}R S^{1/2})^{p/2}.
$$
Conversely, given positive semidefinite $S,R$ with orthogonal projections $P_i$ summing to the identity and $P_i\Delta P_i=0$, take $A_i=R^{1/2}P_i S^{1/2}$. Squaring gives $|A_i|=S^{1/2}P_i S^{1/2}$ and the quotient is recovered.

Let $a=m-1\ge1$ and list the positive eigenvalues $\alpha_i$ of $\Delta$ and absolute negative eigenvalues $\beta_j$ in decreasing order. Project each of the first $k$ positive eigenvectors onto every block. The span of all these projections has dimension at most $mk$, contains those $k$ eigenvectors and has compression trace zero. The variational principle on the remaining at most $ak$ directions gives
$$
 \sum_{i\le k}\alpha_i\le\sum_{j\le ak}\beta_j.
$$
Pad by zeros if needed, using monotonicity of the right side once the positive list ends. Replace each $\alpha_i$ by $a$ copies of $\alpha_i/a$, giving a list $u$, and let $v$ denote the list of $\beta_j$. Partial sums of $u$ are linear between multiples of $a$ and those of $v$ are concave, so every partial sum of $u$ is bounded by its counterpart. Taking the maximum of the partial sum minus $kt$ over prefix lengths $k$ gives the same inequality for $\sum(u_i-t)_+$ versus $\sum(v_i-t)_+$. Integration against $p(p-1)t^{p-2}\,dt$ yields
$$
 \operatorname{Tr}\Delta_+^p\le a^{p-1}\operatorname{Tr}\Delta_-^p,
$$
where both parts are positive semidefinite. Equality forces identical lists up to zeros by continuity of the truncated sums for $t>0$ and their one-sided derivatives.

## Recovering the unrestricted supremum

Fix a finite positive semidefinite pair $S,R$ with $S\ne0$ satisfying the spectral inequality. Define $\delta=a^{p-1}\sum_j\beta_j^p-\sum_i\alpha_i^p\ge0$. If $\delta>0$, append the scalar $\delta^{1/p}$ to $R$ and zero to $S$ as direct summands. The quotient is unchanged and $\sum u_i^p=\sum v_i^p$. If both sums vanish, then $R=S$.

Tensor both matrices with $\operatorname{diag}(j^{-1/p})_{j=1}^N$. Sort the two lists $u_i j^{-1/p}$ and $v_i j^{-1/p}$ in decreasing order, padding by zeros, and call the results $U,V$. Let $M$ be the largest original $p$th power and $b$ the total original list length. Then
$$
 \begin{aligned}
 \sum_l |U_l-V_l|^p
 &\le \sum_l |U_l^p-V_l^p|\\
 &=\int_0^M\left|\sum_i\min(N,\lfloor u_i^p/t\rfloor)
 -\sum_i\min(N,\lfloor v_i^p/t\rfloor)\right|dt
 \le 2bM .
 \end{aligned}
$$
The superlevel sets are initial segments. Below $M/N$ bound the integrand by $bN$. Above that threshold the terms before rounding cancel and the rounding cost is at most $b$.

In an eigenbasis of the tensor difference keep the positive eigenvalues and replace the negative list $-V$ by $-U$, adding common zero coordinates as necessary. The self-adjoint correction $E_N$ has $\|E_N\|_p^p\le2bM$. Add its positive part to the tensor of $R$ and its negative part to that of $S$. The new pair is positive semidefinite and its difference splits into groups
$$
 (\gamma,-\gamma/a,\ldots,-\gamma/a).
$$
In each group take a real orthogonal matrix with first row constant $1/\sqrt m$. Each new diagonal entry vanishes. Collect the $i$th column of every group in the $i$th subspace, distributing unused zeros arbitrarily. The compression to every such subspace is zero, since different groups are orthogonal and invariant.

The function $F$ increases weakly in each argument by eigenvalue monotonicity and $F(S,R)=F(R,S)$. With $h_N=\sum_{j=1}^N1/j$ the recovered quotient power is at least
$$
 \frac{h_N F(S,R)}
 {(h_N^{1/p}\|S\|_p+(2bM)^{1/p})^p}.
$$
Letting $N$ increase proves the reverse inequality for the supremum.

## A real chain

Now let $p=3/2$ and $m=2$. Set
$$
 S_0=\begin{pmatrix}1+u&z\\z&y\end{pmatrix},\qquad
 R_0=\begin{pmatrix}u&z\\z&y+b\end{pmatrix},
$$
$$
 (x,u,y,z,b,v)=10^{-8}(462801184,7164997,1004186,3210468,564455,6931700).
$$
Both determinants are positive by substitution. For $k\ge1$ define
$$
 \begin{aligned}
 S&=[x]\oplus\bigoplus_{j=0}^{k-1} b^j S_0\oplus[b^k(1+v)],\\
 R&=[x+1]\oplus\bigoplus_{j=0}^{k-1} b^j R_0\oplus[b^k v].
 \end{aligned}
$$
The diagonal of $R-S$ consists of pairs $(1,-1),(b,-b),\ldots,(b^k,-b^k)$. Take the two projections onto the spans of normalized sums and normalized differences within pairs. They have zero difference compression, so the construction above gives two matrices of order $2k+2$ with ratio $\rho_k=(F(S,R)/\operatorname{Tr} S^{3/2})^{2/3}$. The following integers give open bounds $l<10^{12}\rho_k<u'$.
$$
 \begin{array}{c|r|r|r}
 k&2k+2&l&u'\\ \hline
 1&4&1036437086000&1036437087000\\
 2&6&1036437095868&1036437095869\\
 3&8&1036437095872&1036437095873
 \end{array}
$$
These are intervals for the displayed witnesses only. The [Evidence Press candidate](https://evidencepress.org/releases/schatten-sum-of-moduli-constants/) gives the size-three lower bound $1.036425091174$. The [companion note PC-ESP-01-A125](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A125/paper.md) improves the present chain by using several outgoing weights.

## Reproduction

Run the following from the code directory with Node.js.

```
node lee-chain.cjs
```

The script prints $k$, order and the two bounds for $\rho_k$ in units of $10^{-36}$. It solves the characteristic quadratics for $S_0$ and $R_0 S_0$. The latter has trace $(1+u)u+2z^2+y(y+b)$ and determinant $\det R_0\det S_0$, and is similar to a positive definite matrix. The numerator power $N$ uses the sum of the three-quarter powers of the product eigenvalues, and the denominator power $D$ uses the sum of the three-halves powers of the first spectrum, with scalar contributions and factors $b^{3j/2}$ as above. All endpoints use integer arithmetic with outward rounding. The final tests are $(l/10^{12})^3 D^2<N^2<(u'/10^{12})^3D^2$.
