# Higher-order asymptotics for Lee's constant with a power bound on the remainder

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A128

At fixed Schatten exponent between one and two, the unrestricted constant to the power $p$ differs from a scalar maximum by $o(1/L)$ for $L=(m-1)^{(p-1)/2}$. We give an explicit bound uniform in the matrix size. This determines the third term for $p>3/2$ and the fourth term for $p>11/6$.

Let $1<p<2$. Over the real or complex field write $|A|=(A^*A)^{1/2}$ and $\|A\|_p^p=\operatorname{Tr}|A|^p$. For $m$ square matrices of order $n$ put
$$
 c_p(m,n)=\max_{\sum |A_i|\ne0}
 \frac{\|\sum_i A_i\|_p}{\|\sum_i |A_i|\|_p},\qquad
 c_p(m)=\sup_n c_p(m,n).
$$
Normalization to denominator one gives a compact set since each modulus is dominated by their sum. The triangle inequality and eigenvalue monotonicity give $c_p(m)\le m$.

For the question of [Tang and Zhang](https://arxiv.org/abs/2510.16846) and its subsequent formulation see [Bourin and Zhang, Problem 5.9](https://arxiv.org/pdf/2610.30538#page=17). See also [Qiu](https://arxiv.org/abs/2608.17565), [Pang](https://arxiv.org/abs/2608.18112) and [Zeng, Liu and Ratnavelu](https://arxiv.org/abs/2608.15558) for the distinction between the regimes above and below exponent two.

The leading asymptotic and uniform endpoint questions have prior treatments in the repository notes of [vv12x](https://github.com/FlareZ123/sniper/blob/de82a76995239d50c0d7290875f3232014169f38/problems/schatten-moduli-rank-gap/im-results/sharp-large-m-asymptotic-agent7.md) and [FlareZ123](https://github.com/FlareZ123/sniper/blob/d3e4ab7786da9a05a93d362143013f80d23a0e34/problems/schatten-modulus-sums/im-results/uniform-many-summand-agent7.md). [Schubr, edition 4](https://research.luminaryoddities.org/LO-2026-0626/v/4) gives a power rate at fixed exponent and a necessary balance condition via spectral projections of Gram matrices. The [Evidence Press benchmark](https://evidencepress.org/releases/schatten-sum-of-moduli-constants/) treats square size and rank-one summands. Here the target is the correction beyond the leading asymptotic, with $p$ fixed. We make no endpoint-uniform estimate.

The [companion note PC-ESP-01-A127](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A127/paper.md) treats the two leading terms and strict growth in the summand count. Here we estimate both factors of a trace pairing by interpolation. The argument is analytic throughout.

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

## Statement with a remainder

Define
$$
 x=\max\left(0,\frac{2\nu-1}{1+2\nu}\right),\qquad
 y=\nu-x,\qquad \alpha=(1+y)/2,\qquad
 \gamma=1+\frac{2\nu y}{p(1-y)}>1.
$$
With $C=\max(1,2^{-1/p}\sqrt{2/(p\nu)})$ and $K_0=2+p\,2^{y/2}C^{2x+y}$, for all $n\ge m\ge2$ we have
$$
 0\le c_p(m,n)^p-H\le c_p(m)^p-H\le
 (1-\alpha)K_0(2\alpha K_0)^{\alpha/(1-\alpha)} L^{-\gamma}.
$$
In particular the expansion for either constant to the power $p$ is
$$
 \frac L2\left(1+qz+\frac{q^2-q+1}{2}z^2+
 \frac{q^3-3q^2+5q-6+3/q}{6}z^3\right)
 +O_p(Lz^4+L^{-\gamma}).
$$
A coefficient is resolved only when its term dominates the error.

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

## Splitting the first variation

On the positive subspace take the polar factorizations
$$
 R^{1/2}P=U A^{1/2},\qquad S^{1/2}P=V B^{1/2},\qquad
 A^{1/2}B^{1/2}=K^{1/2}W,\qquad K=A^{1/2}BA^{1/2}.
$$
Here $U,V$ are isometries and $W$ is unitary. Set $M=U^*R^{1/2}Q$, $N=WV^* S^{1/2}Q$. Then
$$
 A^{1/2}M=Z,\qquad K^{1/2}N=A^{1/2}Z,\qquad
 M^*M\le E,\qquad N^*N\le D .
$$
The representation $X=U K^{1/2} W V^*$ gives $\operatorname{Tr}J_X^*Y=\operatorname{Tr}N^*K^{\nu/2}M$.

The interpolation used below can be seen directly. For a bounded analytic matrix family on the unit strip, continuous on its boundary with constant singular value lists on each boundary line, apply the three-lines theorem to matrix elements of each exterior power. Taking the operator norm bounds each leading singular product at $\theta$ by the geometric interpolation of the two boundary products. Hence the logarithms satisfy weak majorization, which bounds sums of increasing convex functions by the corresponding sums on the right (use positive parts and integration). Apply this to the exponential with any positive multiplier, then use scalar Holder. For $1/s=(1-\theta)/s_0+\theta/s_1$ this gives
$$
 \|F(\theta)\|_s\le\|F(0)\|_{s_0}^{1-\theta}\|F(1)\|_{s_1}^{\theta}.
$$
Zero singular values cause no difficulty since a vanishing boundary product forces the corresponding interior product to vanish. The operator norm case follows by taking a limit. The argument allows exponents below one. The same exterior-power argument applied to products proves Schatten Holder for all positive exponents.

For the first factor interpolate
$$
 F_1(w)=K^{w/4}M D^{\nu(1-w)/2}.
$$
Imaginary powers on the boundary are unitary. At zero $\|MD^{\nu/2}\|_2\le\sqrt\delta$. At one, $K\le A^2$ implies $K^{1/2}\le A$, hence $\|K^{1/4}M\|_p\le\|A^{1/2}M\|_p=\|Z\|_p$. At $\theta=2x$ this gives
$$
 \|K^{x/2}M D^{\nu(1-2x)/2}\|_{s_M}\le C^{2x}\sqrt\delta,
 \qquad 1/s_M=(1-2x)/2+2x/p .
$$
For the second use
$$
 F_2(w)=K^{w/2}N D^{-(1-w)/2}.
$$
Here $\|ND^{-1/2}\|_\infty\le1$ and
$$
 \|K^{1/2}N\|_{2p/3}\le\|A\|_p^{1/2}\|Z\|_p\le\sqrt{2}\, C L^{1/p}\sqrt\delta .
$$
At $\theta=y$ we obtain
$$
 \|K^{y/2} N D^{-(1-y)/2}\|_{s_N}\le
 2^{y/2} C^y L^{y/p}\delta^{y/2},\qquad 1/s_N=3y/(2p).
$$
Put $\omega=[1-y-\nu(1-2x)]/2$. It equals $(1-2\nu)/2$ for $\nu\le1/2$ and zero otherwise. Direct substitution gives $1/s_M+1/s_N+\omega/p=1$. The trace of $F_2(y)^* F_1(2x) D^\omega$ is the required pairing by cyclicity and $x+y=\nu$. Since $\|D^\omega\|_{p/\omega}\le1$ with the operator norm convention at zero, we get
$$
 |\operatorname{Tr}J_X^*Y|\le 2^{y/2} C^{2x+y} L^{y/p}\delta^\alpha .
$$
As $\alpha\le q$, $0\le\delta\le1$ and $H\ge L/2$, it follows that
$$
 F(S,R)-H\le -L\delta/2+K_0 L^{y/p}\delta^\alpha.
$$
Maximization on the positive half-line gives the announced constant since $(\alpha-y/p)/(1-\alpha)=\gamma$.

## Expansion and resolution of the terms

At the maximizing $u$ let $w=zu$. Then $w=z(1+2w)^{1/p}$ and
$$
 h(z)=2H/L=(1+2w)^{1/2}(1+w)^{q-1}.
$$
The implicit function theorem gives an analytic solution near zero. Since the objective is stationary in $u$, differentiation before substitution yields
$$
 h'(z)=q(1+2w)^{1/2+1/p}(1+w)^{q-2},\qquad w=z+2z^2/p+O_p(z^3).
$$
For $A_0=1/2+1/p$ and $B_0=q-2$ the linear and quadratic coefficients of $h'/q$ are $2A_0+B_0$ and
$$
 (2A_0+B_0)2/p+2A_0(A_0-1)+2A_0B_0+B_0(B_0-1)/2 .
$$
Integrating with $h(0)=1$ gives the stated expansion. For $p\ge3/2$ the differences between the error exponent and the decay exponents of the third and fourth terms are
$$
 \gamma-(4/p-1)=\frac{4(2\nu-1)}{p(3-2\nu)},\qquad
 \gamma-(6/p-1)=\frac{2(6\nu-5)}{p(3-2\nu)}.
$$
They are positive above the respective thresholds. For $p<3/2$ one has $y=\nu$ and $\gamma<4/p-1$. No coefficient at a coincident error order is claimed. The scalar lower bound need not be exact at any fixed number of summands.
