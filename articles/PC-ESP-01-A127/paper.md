# Two-term asymptotics and strict growth in the number of summands

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A127

For fixed $1<p<2$ we obtain two terms in the many-summand asymptotic of Lee's best constant and a positive lower bound for its increment at each additional summand.

Let $1<p<2$. Over the real or complex field write $|A|=(A^*A)^{1/2}$ and $\|A\|_p^p=\operatorname{Tr}|A|^p$. For $m$ square matrices of order $n$ put
$$
 c_p(m,n)=\max_{\sum |A_i|\ne0}
 \frac{\|\sum_i A_i\|_p}{\|\sum_i |A_i|\|_p},\qquad
 c_p(m)=\sup_n c_p(m,n).
$$
Normalization to denominator one gives a compact set since each modulus is dominated by their sum. The triangle inequality and eigenvalue monotonicity give $c_p(m)\le m$.

Put $L=(m-1)^{(p-1)/2}$. Uniformly in $n\ge m$, both $c_p(m,n)^p$ and $c_p(m)^p$ have expansion
$$
 \frac L2+\frac p4 L^{1-2/p}+O_p(L^{-1}).
$$
In particular $c_p(m)\sim 2^{-1/p}(m-1)^{(p-1)/(2p)}$. The increment estimate below concerns $c_p(m)$, where one must account for a possible loss of strictness on taking suprema. The [companion note PC-ESP-01-A128](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A128/paper.md) gives finer terms and the [companion note PC-ESP-01-A124](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A124/paper.md) develops the two-matrix constraint separately. All steps needed here are included.

For the question of [Tang and Zhang](https://arxiv.org/abs/2510.16846) and its subsequent formulation see [Bourin and Zhang, Problem 5.9](https://arxiv.org/pdf/2610.30538#page=17). See also [Qiu](https://arxiv.org/abs/2608.17565), [Pang](https://arxiv.org/abs/2608.18112) and [Zeng, Liu and Ratnavelu](https://arxiv.org/abs/2608.15558) for the distinction between the regimes above and below exponent two.

The leading asymptotic and uniform endpoint questions have prior treatments in the repository notes of [vv12x](https://github.com/FlareZ123/sniper/blob/de82a76995239d50c0d7290875f3232014169f38/problems/schatten-moduli-rank-gap/im-results/sharp-large-m-asymptotic-agent7.md) and [FlareZ123](https://github.com/FlareZ123/sniper/blob/d3e4ab7786da9a05a93d362143013f80d23a0e34/problems/schatten-modulus-sums/im-results/uniform-many-summand-agent7.md). [Schubr, edition 4](https://research.luminaryoddities.org/LO-2026-0626/v/4) gives a power rate at fixed exponent and a necessary balance condition via spectral projections of Gram matrices. The [Evidence Press benchmark](https://evidencepress.org/releases/schatten-sum-of-moduli-constants/) treats square size and rank-one summands. Here the target is the correction beyond the leading asymptotic, with $p$ fixed. We make no endpoint-uniform estimate.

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

For finite positive semidefinite pairs $S,R$ with $S\ne0$ the single spectral inequality just proved suffices at the level of the supremum over all sizes. First, if there is slack, adjoin to $R$ a scalar equal to its $p$th root and to $S$ a zero. This leaves the quotient unchanged and balances $\sum u_i^p=\sum v_i^p$. If both vanish we already have equal blocks.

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

## A scalar lower bound

Set $\nu=p-1$, $q=p/2$, $a=m-1$, $L=a^{\nu/2}$ and $z=L^{-2/p}$. For $m\ge2$ put
$$
 H=\max_{0\le b\le1}[b^{1/p}(L^{2/p}(1-b)^{1/p}+b^{1/p})]^q
   =\max_{u>0}L\,\frac{u^q(1+zu)^q}{1+u^p}.
$$
The change of variables is $u=(b/(1-b))^{1/p}$. The logarithmic derivative in $u$ has the sign of $1+2zu-u^p$, positive up to its unique positive root and negative thereafter by strict convexity of $u^p-2zu-1$. Also $H\ge L/2$ by $u=1$.

For a given $b$ let $s=((1-b)/a)^{1/p}$. Take
$$
 S=\operatorname{diag}(b^{1/p},s,\ldots,s),\qquad
 R=\operatorname{diag}(b^{1/p}+as,0,\ldots,0)
$$
of order $m$. They have the same trace and $\operatorname{Tr}S^p=1$. The columns of a real orthogonal matrix with constant first row $1/\sqrt m$ give rank-one projections with zero compression of the difference. The preceding construction recovers the stated value at $b$, so $H\le c_p(m,n)^p$ for $n\ge m$ by padding.

## The loss outside the positive spectral subspace

For the upper bound normalize $\operatorname{Tr} S^p=1$. We may add $\epsilon I$ to both Gram matrices and renormalize, passing to the limit after the estimates. We thus use positive definite matrices. With $P$ the positive spectral projection of $\Delta$, $Q=I-P$, write
$$
 R=\begin{pmatrix}A&Z\\ Z^*&E\end{pmatrix},\qquad
 S=\begin{pmatrix}B&Z\\ Z^*&D\end{pmatrix}
$$
so $A\ge B$, $D\ge E$. The case $\Delta=0$ is trivial since $H\ge1$ by $b=1$. Put $b=\operatorname{Tr}B^p$, $n_0=\operatorname{Tr}(D-E)^p$, $\delta=1-b-n_0$. Pinching gives $0\le\delta\le1$. Operator monotonicity of $t^\nu$ implies
$$
 \operatorname{Tr} ED^\nu\le\operatorname{Tr}D^p-\operatorname{Tr}(D-E)^p\le\delta .
$$
Apply the [Ball-Carlen-Lieb convexity inequality](https://doi.org/10.1007/BF01231769) to the diagonal and off-diagonal parts, or use [Ricard and Xu](https://arxiv.org/abs/1405.0431) for block pinching. Switching the sign of $Z$ preserves the norm. Thus
$$
 (b+\operatorname{Tr}D^p)^{2/p}+\nu(2\|Z\|_p^p)^{2/p}\le1.
$$
Since $1-(1-\delta)^{2/p}\le 2\delta/p$, we have
$$
 \|Z\|_p\le C\sqrt\delta,\qquad C=\max(1,2^{-1/p}\sqrt{2/(p\nu)}),\qquad
 \|A\|_p\le b^{1/p}+L^{2/p} n_0^{1/p}
$$
by the positive-part constraint. Identify block operators with their natural inclusions. For $X=R^{1/2}P S^{1/2}$ and $Y=R^{1/2}Q S^{1/2}$, Schatten Holder and homogeneity give
$$
 \begin{aligned}
 \|X\|_p^p&\le[b^{1/p}(b^{1/p}+L^{2/p}n_0^{1/p})]^q\le(1-\delta)H,\\
 \|Y\|_p&\le\|R^{1/2}Q D^{\nu/2}\|_2
             \|D^{(1-\nu)/2}\|_{2p/(1-\nu)}\le\sqrt\delta .
 \end{aligned}
$$
For the second line use the polar factorization of $Q S^{1/2}$ with left modulus $D^{1/2}$. Its partial isometry costs at most one.

For $X=W_X|X|$ set $J_X=W_X|X|^\nu$. Concavity of the trace power $q$ followed by Rotfel'd subadditivity gives
$$
 \|X+Y\|_p^p+\|X-Y\|_p^p
 \le2\operatorname{Tr}(X^*X+Y^*Y)^q\le2\|X\|_p^p+2\|Y\|_p^p.
$$
For completeness, the last trace inequality follows by integrating the derivative of $\operatorname{Tr}(U+tV)^q$ for $U,V>0$. Since $q-1\in(-1,0)$, this derivative is at most $q\operatorname{Tr}V(tV)^{q-1}$. Approximation includes singular matrices. The supporting tangent to the norm power at $X$ applied to $X-Y$ now yields
$$
 F(S,R)\le(1-\delta)H+p|\operatorname{Tr}J_X^*Y|+2\delta^q.
$$

## Controlling the linear term without a factor growing in the size

The interpolation used below can be seen directly. For a bounded analytic matrix family on the unit strip, continuous on its boundary with constant singular value lists on each boundary line, apply the three-lines theorem to matrix elements of each exterior power. Taking the operator norm bounds each leading singular product at $\theta$ by the geometric interpolation of the two boundary products. Hence the logarithms satisfy weak majorization, which bounds sums of increasing convex functions by the corresponding sums on the right (use positive parts and integration). Apply this to the exponential with any positive multiplier, then use scalar Holder. For $1/s=(1-\theta)/s_0+\theta/s_1$ this gives
$$
 \|F(\theta)\|_s\le\|F(0)\|_{s_0}^{1-\theta}\|F(1)\|_{s_1}^{\theta}.
$$
Zero singular values cause no difficulty since a vanishing boundary product forces the corresponding interior product to vanish. The operator norm case follows by taking a limit. The argument allows exponents below one. The same exterior-power argument applied to products proves Schatten Holder for all positive exponents.

Write $R^{1/2}P=U A^{1/2}$ with $U$ an isometry from the first subspace. Put $M=U^*R^{1/2}Q$, $K=A^{1/2}B A^{1/2}$. Then
$$
 A^{1/2}M=Z,\qquad M^*M\le E,\qquad |X^*|^\nu=U K^{\nu/2}U^* .
$$
Using the partial isometries of $X$ and $Q S^{1/2}$ in the trace gives
$$
 |\operatorname{Tr}J_X^*Y|\le\|K^{\nu/2}M D^{1/2}\|_1 .
$$
Because $K\le A^2$, the square-root inequality gives $M^* K^{1/2}M\le M^* A M$, so $\|K^{1/4}M\|_p\le\|Z\|_p\le C\sqrt\delta$.

For $0<\nu\le1/2$ interpolate $K^{w/4}M D^{\nu(1-w)/2}$ at $\theta=2\nu$. Imaginary powers are unitary. At the left boundary the Hilbert-Schmidt norm is at most $\sqrt\delta$ by $\operatorname{Tr}ED^\nu\le\delta$. On the right the preceding bound applies. Thus
$$
 \|K^{\nu/2}M D^{\nu(1-\theta)/2}\|_s\le C\sqrt\delta,\qquad
 \frac1s=\frac{1-\theta}2+\frac{\theta}p .
$$
Multiply by $D^{[1-\nu(1-\theta)]/2}$ and use $\operatorname{Tr}D^p\le1$ and $1/s+[1-\nu(1-\theta)]/(2p)=1$.

For $1/2\le\nu<1$ note that
$$
 \|K^{1/2}M\|_{2p/3}=\|B^{1/2}Z\|_{2p/3}\le C\sqrt\delta
$$
by equality of Gram matrices and Holder. Interpolating $K^{(1+w)/4}M$ between indices $p$ and $2p/3$ at $\theta=2p-3$ bounds $\|K^{\nu/2}M\|_{2p/(2p-1)}$ by $C\sqrt\delta$. Multiply by $D^{1/2}$ in index $2p$.

Thus in both cases
$$
 F(S,R)\le(1-\delta)H+(pC+2)\sqrt\delta\le H+\frac{(pC+2)^2}{4H}.
$$
The maximizing root $u^p=1+2zu$ satisfies $u=1+O_p(z)$ by the implicit function theorem. At $z=0,u=1$ the derivative in $u$ vanishes, so $H=L(1/2+pz/4+O_p(z^2))$. Since $Lz^2\le L^{-1}$ and $H\ge L/2$, this proves the expansion.

## An explicit increment

For $m=1$ the constant is one. For $m=2$ the scalar expression at large $u$ is $(1+1/u)^q/(1+u^{-p})>1$. Hence $d=c_p(m)^p>1$ for every $m\ge2$. Set $t=(m-1)^\nu$, $t'=m^\nu$ and
$$
 v=\left(\frac{t'-t}{t}\right)^{1/p}\frac{d^{2/p}-1}{2d^{2/p}-1}>0 .
$$
We claim
$$
 c_p(m+1)^p\ge d\left(1+\frac{(2^q-1)v^p}{1+v^p}\right).
$$
Choose normalized pairs approaching $d$ in the spectral characterization. For $N=\operatorname{Tr}\Delta_-^p$ we have $F(S,R)^{2/p}\le\|R\|_p\le1+(tN)^{1/p}$ by $R\le S+\Delta_+$. Thus $\liminf N\ge (d^{2/p}-1)^p/t$. Fix $0<w<v$ and set $y=(2d^{2/p}-1)w$. Eventually $y^p\le(t'-t)N$. Adjoining scalars $w,w+y$ to $S,R$ therefore gives a pair feasible for $m+1$, with numerator power increased by $[w(w+y)]^q=2^qdw^p$ and denominator power by $w^p$. Apply the reverse construction, take the sequence limit and let $w\uparrow v$. This establishes strict growth without assuming any finite-size maximizer of the unrestricted quotient. The argument requires no numerical inputs.
