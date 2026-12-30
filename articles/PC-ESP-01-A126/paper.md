# Attainment by compact operators and normalized spectral blocks

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A126

For $m\ge2$ the unrestricted Lee constant is never attained in a finite dimension by the [strict growth result](https://evidencepress.org/releases/schatten-strict-dimension-growth/). We derive necessary conditions for attainment by a tuple of compact Schatten operators. They exclude finite reducing blocks carrying negative difference spectrum, and force an explicit spectral counting inequality at every scale. For an extremizing tuple the positive difference eigenvalues could not decay supergeometrically. If $m-1>p/(p-1)$ even sufficiently small positive Schatten indices are excluded for this difference. General nonattainment remains open in this argument.

Let $1<p<2$. Over the real or complex field write $|A|=(A^*A)^{1/2}$ and $\|A\|_p^p=\operatorname{Tr}|A|^p$. For $m$ square matrices of order $n$ put
$$
 c_p(m,n)=\max_{\sum |A_i|\ne0}
 \frac{\|\sum_i A_i\|_p}{\|\sum_i |A_i|\|_p},\qquad
 c_p(m)=\sup_n c_p(m,n).
$$
Normalization to denominator one gives a compact set since each modulus is dominated by their sum. The triangle inequality and eigenvalue monotonicity give $c_p(m)\le m$.

For the question of [Tang and Zhang](https://arxiv.org/abs/2510.16846) and its subsequent formulation see [Bourin and Zhang, Problem 5.9](https://arxiv.org/pdf/2610.30538#page=17). See also [Qiu](https://arxiv.org/abs/2608.17565), [Pang](https://arxiv.org/abs/2608.18112) and [Zeng, Liu and Ratnavelu](https://arxiv.org/abs/2608.15558) for the distinction between the regimes above and below exponent two.

We ask whether a nonzero tuple in the Schatten class of index $p$ on a Hilbert space can give the value $c_p(m)$. For related finite-dimensional constructions see the [companion note PC-ESP-01-A124](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A124/paper.md). The reduction to positive pairs is included here.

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

## Positive pairs on a Hilbert space

Consider positive $S,R$ in $\mathcal S_p$ with $S\ne0$. Put $d=c_p(m)^p$, $\nu=p-1$, $q=p/2$, $r=(2-p)/p$. Write
$$
 D=R-S,\quad A=|D|,\quad J=\operatorname{sign}D,\quad
 f(t)=t_+^p-a^\nu t_-^p,\qquad B_f(D)=\operatorname{Tr}f(D).
$$
The inequality $F(S,R)\le d\operatorname{Tr}S^p$ holds whenever $B_f(D)\le0$. Indeed take simultaneous increasing finite-rank compressions converging strongly to the identity on the separable support. They converge in $\mathcal S_p$ by finite-rank approximation. The positive and negative eigenvalues converge individually with tails dominated by those of the original operator by the variational principle. For the square roots we likewise have convergence in $\mathcal S_{2p}$. To see this, truncate above a positive threshold outside the spectrum. The truncated roots converge in operator norm by continuous functional calculus and have bounded rank. The tails in norm power are bounded by the corresponding eigenvalue tails once the number above the threshold stabilizes. Holder now gives convergence of $F$. Correct a positive constraint error $\epsilon$ by adjoining $S=(\epsilon/a^\nu)^{1/p}$ and $R=0$ on one coordinate. The correction tends to zero. Conversely a tuple in $\mathcal S_p$ gives such a pair by the same block-row formulas, since the rows belong to $\mathcal S_{2p}$. The partial-sum argument applies unchanged with finite $k$ and monotone integration.

At attainment the constraint is active. Otherwise adding a small positive rank-one term to $R$ in a direction seen by $S$ preserves feasibility and strictly increases $F$ by eigenvalue monotonicity. More explicitly the positive increment inside the trace has positive trace, and hence some eigenvalue increases. These products are trace class since $p<2$.

There exists a single $\eta>0$ for which all positive pairs satisfy
$$
 F(S,R)-d\operatorname{Tr}S^p-\eta B_f(D)\le0 . \tag{1}
$$
Take the ratio of the first two terms combined to $B_f(D)$. The supremum on the positive side cannot exceed the infimum on the negative side, since scaling and direct summation of two violating examples would balance the constraint and violate the feasible bound. The supremum is positive by taking $R$ a sufficiently large multiple of $S$. The infimum is finite by $R=0$. Choose any intermediate value. We work at a nonzero feasible maximizer, hence an equality point of (1).

## First variations and the common kernel

Set $W=D_+^\nu+a^\nu D_-^\nu$ and $G=2\eta W$. The derivative of $B_f$ in direction $H=H^*$ is $p\operatorname{Tr}WH$. One justification uses
$$
 \operatorname{Tr}X_+^p=\sup_{Y\ge0}
 \left(p\operatorname{Tr}XY-(p-1)\operatorname{Tr}Y^{p/(p-1)}\right).
$$
The unique maximizer in the dual Schatten class is $X_+^\nu$ by Holder and strict convexity. Maximizers for nearby inputs are bounded. Weak subsequential limits maximize at the original point by weak lower semicontinuity of the norm and continuity of the optimal value (the positive-part norm is itself a dual supremum). Sandwiching difference quotients between the two supporting slopes proves the assertion. The same argument on a self-adjoint dilation gives the derivative of the ordinary norm power. These derivatives also apply to smooth paths, since the functionals are locally Lipschitz.

Increasing $S$ in a positive rank-one direction cannot decrease $F$, so $G\le2d S^\nu$. Under $S\mapsto e^{tH}Se^{tH}$ and $R\mapsto e^{-tH}Re^{-tH}$ the numerator is unchanged, by factoring the two congruences and canceling adjacent exponentials. Differentiating (1) for arbitrary finite-rank self-adjoint $H$ and using $DG=GD$ gives
$$
 2d S^p=SG+GS+DG=SG+GR . \tag{2}
$$
The order bound gives $\ker S\subseteq\ker G=\ker D$. Taking the quadratic form in (2) on $\ker G$ gives the reverse inclusion. The common kernel is annihilated by $R$. Remove it so $S,A,G$ are injective. There must be a negative eigenvalue of $D$, since otherwise the active constraint forces $D=0$.

Take $R=VV^*$ with $V\in\mathcal S_{2p}$, $K=V^*SV$, and $S^{1/2}V=U K^{1/2}$ its polar decomposition. Vary $V$ in finite-rank directions in (1). Since $F=\|S^{1/2}V\|_p^p$, pairing with arbitrary directions gives the first identity below. Multiplying on the left by $V^*$ and on the right by $K^{1-q}$ respectively gives the others.
$$
 GV=S^{1/2}U K^{\nu/2},\qquad V^*G V=K^q,\qquad G V K^{1-q}=SV.
$$

### A range identity

We have $\operatorname{ran} S^{1/2}\cap\ker R=\{0\}$. Otherwise choose $z$ with $S^{1/2}z\ne0$ and $R S^{1/2}z=0$. Choose $u$ with $\langle z,S^{1/2}u\rangle\ne0$ and add $tuu^*$ to $R$. The new numerator is the norm power of the row $[S^{1/2}V,\sqrt t S^{1/2}u]$. Split the output into the closed range span of the old row and its orthogonal complement. Retaining only the two diagonal blocks is contractive by averaging simultaneous input and output reflections. The second column has nonzero projection on the complement because $z$ lies there. Thus the gain is at least a positive multiple of $t^q$, while the constraint cost is $O(t)$, impossible for $q<1$.

Put $P=G^{1/2}R G^{1/2}$. Then
$$
 S=G^{1/2}P^r G^{1/2}. \tag{3}
$$
Call the right side $X$. Polar decomposition gives $X V=G V(V^*G V)^r=SV$. Moreover $\operatorname{ran}X^{1/2}=\operatorname{ran}(G^{1/2}P^{r/2})$ by polar decomposition, and $R G^{1/2}P^{r/2}h=0$ implies $P^{1+r/2}h=0$. Thus the same range intersection vanishes for $X$. For either $Y=S,X$ the set $Y^{1/2}\operatorname{ran}V$ is dense in its support, by orthogonal complementation. Consequently
$$
 \langle w,Yw\rangle=\sup_z\{2\operatorname{Re}\langle w,YVz\rangle-\langle Vz,YVz\rangle\}.
$$
Equality of the actions on $V$ proves (3). In particular $RGw=0$ implies $PG^{1/2}w=0$, hence $Sw=0$ and $w=0$.

## Normalization by the difference

Use spectral bands $P_i={\bf1}_{(\lambda_i/2,\lambda_i]}(A)$, $\lambda_i=\|A\|2^{-i}$, $i\ge0$. Each has finite rank. Put $h_i=\|P_i S^p P_i\|$. On the band the compression of $S$ has norm at most $h_i^{1/p}$ by the scalar power mean, and $\|GP_i\|=O(\lambda_i^\nu)$. Compressing (2) gives
$$
 h_i\le C_0(\lambda_i^\nu h_i^{1/p}+\lambda_i^p),\qquad h_i\le C_1\lambda_i^p
$$
by division by $\lambda_i^p$. For $\lambda_i\le\lambda_j$, factor $S=S^{p/2}S^{1-p/2}$. The first factor on band $i$ costs $h_i^{1/2}$, the second on band $j$ at most $h_j^{(2-p)/(2p)}$ by the power mean. Thus
$$
 \|P_i S P_j\|\le C_2\lambda_i^{p/2}\lambda_j^{1-p/2}.
$$
The formal blocks of $A^{-1/2}SA^{-1/2}$ have norms bounded by $C_3 2^{-|i-j|\nu/2}$. The summable band estimate defines a bounded positive operator $B$ by the Schur test. Put $C=B+J$. Then
$$
 S=A^{1/2}BA^{1/2},\qquad R=A^{1/2}CA^{1/2}.
$$
In particular $C\ge0$ by density, with the same type of block estimate. All inverse powers in this construction act initially on finite spectral sums.

## A variation through an extra zero coordinate

Extend $S$ by zero and replace $R$ by
$$
 R_t=\begin{pmatrix}R&t v\\t v^*&t^2 b\end{pmatrix},\quad
 v=Rz,\qquad b=\langle z,Rz\rangle .
$$
This positive congruence extension leaves $F$ unchanged. Write $D_t=R_t-(S\oplus0)$. We need
$$
 \lim_{t\to0}\frac{\operatorname{Tr} f(D_t)-\operatorname{Tr} f(D)}{t^2}
 =p\langle v,W D^{-1}v\rangle .
$$
The form on the right converges absolutely since $v=A^{1/2}w$ for some $w$. A gap at zero cannot be assumed.

The even and odd functions $|x|^p$ and $x|x|^{p-1}$ span $f$. Up to positive factors fixed by $x=1$, they equal respectively
$$
 \int_0^\infty s^{p-1}\log(1+x^2/s^2)\,ds,\qquad
 \int_0^\infty s^{p-1}(x/s-\arctan(x/s))\,ds
$$
by substitution, with convergence for $1<p<2$. First compress to finitely many spectral bands, retaining the added coordinate. By the Schur complement the ratio of determinants of $I+\mathrm i D_t/s$ and $I+\mathrm i D/s$ is
$$
 h_t=1+\mathrm i t^2 b/s+t^2 s^{-2}\langle v,(I+\mathrm i D/s)^{-1}v\rangle ,
$$
using the compressed $v,D$. Its real part is at least one. The even trace difference uses $2\operatorname{Re}\log h_t$ and the odd one uses $t^2 b/s-\operatorname{Im}\log h_t$, with the continuous branch from $t=0$. Since the resolvent pairing is bounded by $s\|w\|^2$, the difference $\log h_t-\mathrm i t^2b/s$ is $O(t^2/s)$ for $s\le1$ by integration along the segment from one. For $s\ge1$ it is $O(t^2/s^2)$ by the resolvent bound $\|v\|^2$ and the quadratic remainder of the logarithm, uniformly for $|t|\le1$. Both envelopes after division by $t^2$ are integrable against $s^{p-1}\,ds$.

The finite traces converge by Schatten continuity. Dominated convergence permits removal of the cutoff and passage to the second coefficient in either order. That coefficient is linear in the squared moduli of the spectral coordinates of $v$ by the determinant formula. For a single eigenvalue $d_j\ne0$ the two-dimensional calculation shifts it by $t^2|v_j|^2/d_j+O(t^4)$, while the new eigenvalue contributes $O(|t|^{2p})$. This proves the claimed coefficient.

By (1) the coefficient is nonnegative. Substituting the normalization and using density of $\operatorname{ran} A^{1/2}$ gives $C J G C\ge0$. Split into positive and negative spectral subspaces of $D$, with $A_\pm,G_\pm$ the corresponding restrictions of $A,G$. Since $L=C_{++}\ge I$, any input can have its positive output canceled by adjusting its positive input. A purely negative nonzero output is impossible by the inequality just proved. Therefore the negative Schur complement vanishes. With $T=C_{-+}L^{-1}$ we obtain
$$
 U_0=\binom I T,\qquad C=U_0 L U_0^*,\qquad
 T^*G_- T\le G_+,\qquad \ker C=\{(-T^*y,y)\}.
$$
The negative block of $B=C-J$ is $I+T L T^*$. Its Schur complement yields $(L^{-1}+T^*T)^{-1}\ge I$, so $\|T\|<1$.

## A quantitative obstruction at every spectral cutoff

The kernel obstruction can be strengthened without inverting an unbounded operator on arbitrary vectors. Use $E_\epsilon={\bf1}_{[\epsilon,\infty)}(A)$ and $Q_0=(AG)^{1/2}$. For $u=E_\epsilon u$ put $h=Q_0^{-1}u$ and $w=G^{-1/2}h$. All these vectors have finite spectral support. From $G\le 2d S^\nu$ and the power-mean inequality,
$$
 \|h\|^2\le 2d\|w\|^{2(1-\nu)}\langle w,S w\rangle^\nu,\qquad
 \|w\|\le (2\eta\epsilon^\nu)^{-1/2}\|h\|.
$$
As $\langle w,S w\rangle=\langle h,P^r h\rangle$, this gives
$$
 c_0\epsilon^{1-\nu}\|h\|^2
 \le\langle h,P^r h\rangle
 \le\|h\|^{2(1-r)}\langle h,P h\rangle^r,\qquad
 c_0=((2\eta)^{1-\nu}/(2d))^{1/\nu}.
$$
Here $P=Q_0 C Q_0$ and $r=(1-\nu)/p$. Consequently
$$
 \langle u,C u\rangle\ge c_1\epsilon^p\|A^{-p/2}u\|^2,\qquad
 c_1=c_0^{1/r}/(2\eta a^\nu)>0 .
$$
For $z\in\ker C$ take $u=E_\epsilon z$. The left side equals the form on the discarded tail. Hence, with $\kappa=c_1/\|C\|$,
$$
 \|(I-E_\epsilon)z\|^2\ge
 \kappa\epsilon^p\|A^{-p/2}E_\epsilon z\|^2. \tag{4}
$$
If $z=A^{p/2}v$ the left side is $o(\epsilon^p)$ by the norm convergence of the tail of $v$. Thus $\ker C\cap\operatorname{ran} A^{p/2}=\{0\}$ and $P$ is injective. This is stronger than the exclusion at exponent $p-1/2$ from $\ker R\cap\operatorname{ran}G=\{0\}$.

In fact fix $0<\sigma<p$. If $z\in\ker C\cap\operatorname{ran} A^{\sigma/2}$, integrate (4) against $\epsilon^{-\sigma-1}\,d\epsilon$ from zero to infinity. The nonnegative sums give
$$
 \frac{\|A^{-\sigma/2}z\|^2}{\sigma}
 \ge\frac{\kappa\|A^{-\sigma/2}z\|^2}{p-\sigma}.
$$
So even $\sigma>p/(1+\kappa)$ suffices for exclusion. The constant depends on the putative extremizer.

### Counting the spectral directions forced below a cutoff

Take $y$ in the spectral subspace of $A_-$ for $[\epsilon,t\epsilon]$ on the negative spectral subspace of $D$, $t\ge1$, and $z=(-T^*y,y)$. Equation (4) gives
$$
 \|{\bf1}_{(0,\epsilon)}(A_+)T^*y\|^2\ge\kappa t^{-p}\|y\|^2.
$$
On the other hand $T^*G_- T\le G_+$ implies
$$
 \|{\bf1}_{(0,b\epsilon)}(A_+)T^*y\|^2\le a^{-\nu}b^\nu\|y\|^2 .
$$
Indeed $G_-^{1/2}T$ factors through a contraction after $G_+^{1/2}$, and the adjoint factorization applies to $G_-^{-1/2}y$. Choose $0<c<1$ with $a^{-\nu}c^\nu<\kappa/2$. Taking $b=c t^{-p/\nu}$ leaves an injective projection of $T^*$ onto the intervening positive band. Thus
$$
 \operatorname{rank}{\bf1}_{[ct^{-p/\nu}\epsilon,\epsilon)}(A_+)
 \ge\operatorname{rank}{\bf1}_{[\epsilon,t\epsilon]}(A_-). \tag{5}
$$
In particular $T^*$ cannot be compact if the negative spectrum is infinite, by taking orthonormal eigenvectors one at a time with $t=1$.

For an extremizing family of summands, list equality in the first section says that each positive eigenvalue $\lambda$ produces $a$ negative magnitudes $\lambda/a$, with multiplicity. Equation (5) at $\epsilon=\lambda/a$ and $t=1$ forces another positive eigenvalue in $[c\lambda/a,\lambda/a)$. Iteration forces the decreasing positive list to satisfy $\alpha_j\ge\alpha_1(c/a)^{j-1}$. This excludes finite lists and supergeometric decay.

There is also a summability obstruction when $a>p/\nu$. If $\operatorname{Tr}A_+^s$ is finite for $s>0$, multiply (5) by $s\epsilon^{s-1}$ and integrate. Each positive eigenvalue contributes $((ct^{-p/\nu})^{-s}-1)\lambda^s$. Each negative magnitude contributes $(1-t^{-s})$ times its $s$th power. Cancellation gives
$$
 c^{-s}t^{ps/\nu}-1\ge a^{1-s}(1-t^{-s}).
$$
Choose $t>1$ so large that $-\log c+(p/\nu)\log t<a\log t$. The inequality then fails for every sufficiently small positive $s$, by comparison of the derivatives at zero. In particular a maximizing family in this range cannot consist entirely of operators whose singular values decay faster than every inverse power. Indeed for such summands their moduli and square roots have the same rapid decay, as do finite sums and products by finite-rank approximation. The two Gram matrices and their difference would then belong to every positive Schatten class.

## Additional restrictions on coupling

For $V=A^{1/2} U_0 L^{1/2}$ use $K=V^*S V$ and set $N=L^{1/2}K^{1-q}L^{-1/2}$. From $V^*G V=K^q$ it follows that
$$
 N=[L(A_+ G_+ +T^* A_-G_- T)]^r
$$
where the power is defined by bounded similarity to a positive operator. The equation $G V K^{1-q}=S V$ gives $B A U_0=G U_0 N$. Subtracting $T$ times its upper row from the lower row yields
$$
 (G_- T-T G_+)N=A_- T+T A_+ .
$$

There is also a compact operator forced by stationarity. Commuting (2) with $S$ gives $[S^2,G]+[S,DG]=0$. In a joint eigenbasis of $D,G$ with eigenvalues $d_i,g_i$ substitute $S=R-D$ to get
$$
 (g_j-g_i)(R^2)_{ij}=(d_i g_j-d_j g_i)R_{ij}.
$$
Thus distinct $d_i,d_j$ at equal $g$ have $R_{ij}=0$. Canceling the outer factors of $A^{1/2}$ gives the same identity for $CAC,C$ in place of $R^2,R$. Now return to band indices. For $\lambda_i$ sufficiently small relative to $\lambda_j$, put $X=P_i C A C P_j$, $Y=P_i C P_j$. The identity reads
$$
 X-G_i X G_j^{-1}=D_i Y-G_i Y D_j G_j^{-1}.
$$
Choose separation such that $\|G_i\|\|G_j^{-1}\|<1/2$. Inverting by geometric series gives $\|X\|\le C_5\lambda_i^\nu\lambda_j^{1-\nu}\|Y\|$.

We claim $\|A^{1/2} C P_i\|^2=o(\lambda_i^\nu)$. Otherwise take band unit vectors $z_i$ on a subsequence such that $v_i=A^{1/2} C z_i/\lambda_i^{\nu/2}$ has norm bounded below. For $j<i$ the geometric block bound gives $\|P_j v_i\|\le C_6\lambda_j^{(1-\nu)/2}$. The aggregate tail $j\ge i$ has norm at most $\|C\|\lambda_i^{(1-\nu)/2}$. This bounds the sequence with uniformly small tails, so finite rank of each band gives a nonzero norm limit along a subsequence. For every fixed $j$ the separated-band estimate and its adjoint give $P_j C A^{1/2}v_i\to0$. The limit is therefore in $\ker(C A^{1/2})$, but all the $v_i$ are orthogonal to that kernel, a contradiction.

Consequently $G^{-1}CAC$ initially specified by its blocks extends to a compact operator. At bounded band distance use $\|P_i C A C P_j\|\le\|A^{1/2}C P_i\|\|A^{1/2}C P_j\|$ and the little-oh estimate. Each fixed block diagonal has norms tending to zero after left multiplication by $G_i^{-1}$. Farther away the separated-band estimate bounds the normalized blocks by a constant times $\max(\lambda_i,\lambda_j)^{1-\nu}2^{-|i-j|\nu/2}$. The sum over band distances converges in norm.

## Consequences and the remaining obstruction

A common reducing finite-dimensional subspace on which $D$ has negative spectrum is impossible. Indeed all the normalized operators respect the reduction, so a nonzero negative vector there yields a graph-kernel vector with finite spectral support, contrary to (4). This also excludes direct sums of finite blocks even if their signed eigenvalues are paired across blocks.

Compactness above does not imply the needed regularity of the graph kernel. For instance the product $(AG)^{1/2}P^r(G/A)^{1/2}$ on finite spectral sums equals $A^{1/2} S A^{-1/2}=AB$ by (3). Adding $JA$ simply yields $AC$, which annihilates that kernel. To exclude general attainment it would suffice to exhibit a nonzero graph-kernel vector in $\operatorname{ran}A^{\sigma/2}$ for some $\sigma>p/(1+\kappa)$ with $\sigma<p$. The weighted contraction alone maps $\operatorname{ran}A_-^{\nu/2}$ into $\operatorname{ran}A_+^{\nu/2}$ under $T^*$. Neither density of these ranges nor the obstruction to rapid spectral decay settles the general case. No numerical evidence is assumed.
