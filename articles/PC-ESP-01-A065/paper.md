# Occupation in the fourth exterior power and distance to a stabilizer code

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A065

For a projection of rank a power of two we give a sharp local bound on the distance to a stabilizer code. We compare a fourth Pauli moment with an antisymmetric occupation and improve the comparison at odd ranks. The distance concerns the support projection. A choice of basis within that support is not controlled.

Let $P$ run over the Hermitian Pauli strings in dimension $d=2^n$, without phases. The average $\Pi=d^{-2}\sum_P P^{\otimes4}|_{\Lambda^4\mathbb C^d}$ is an orthogonal projection since fourth powers cancel the multiplication phases. We normalize wedges of orthonormal vectors to have norm one. For an ordered four-tuple $A$ of columns of an isometry $U$ set $b_A=(d/4)\|\Pi u_A\|^2$, where $u_A$ is their exterior product.

## A Pfaffian formula

Put $Q^T=\epsilon_Q Q$ and $PQP=\chi(P,Q)Q$ for Pauli labels. In the vectorization basis $\operatorname{vec}(Q)/\sqrt d$ of the doubled register, $P\otimes P$ has eigenvalue $\epsilon_P\chi(P,Q)$. Character orthogonality therefore makes the four-copy average the projection onto the vectors $\operatorname{vec}(Q)\otimes\operatorname{vec}(Q)/d$. Only skew $Q$ contribute on the antisymmetric subspace. In a unit four-fold wedge the 24 terms group into three pairings of eight terms, with common factor $8/(d\sqrt{24})$ before the Pfaffian. Complex conjugation of $Q$ changes at most a sign. Thus
$$
 b_A=\frac{2}{3d}\sum_{\epsilon_Q=-1}|\operatorname{Pf}((U^T Q U)_{A,A})|^2,\qquad
 \operatorname{Pf}(M)=M_{12}M_{34}-M_{13}M_{24}+M_{14}M_{23}.
$$
Here $T$ on a matrix denotes ordinary transpose.

## Comparing two quantities

Write $R=UU^\dagger$ with rank $r$. For $r\ge3$ set
$$
 \mathcal B(R)=\frac{4\sum_{|A|=4}b_A}{\binom r3},\qquad
 \mathcal S(R)=\frac{\sum_P|\operatorname{Tr}(RP)|^4}{dr^3}.
$$
The sum is over increasing four-tuples. The first expression is independent of column basis by the trace on $\Lambda^4\operatorname{ran}R$. The second also makes sense at smaller positive ranks. Put $r'=2\lfloor r/2\rfloor$. We claim
$$
 0\le\mathcal B(R)\le \frac{r(r'-2)}{r'(r-2)}\mathcal S(R)\le\mathcal S(R)\le1.
$$
The coefficient is one for even rank and $r(r-3)/((r-1)(r-2))$ for odd rank.

For skew $Q$ let $A_Q=U^TQU$ and $t_Q=\|A_Q\|_F^2$, defining $t_Q$ also for symmetric $Q$. Under unitary congruence the skew matrix splits into two-dimensional skew blocks with parameters $\sigma_j\ge0$ and possibly one zero row and column. This follows by choosing a unit right singular vector $u$ for $\sigma>0$ and pairing it with $\overline{A_Qu}/\sigma$, then repeating on the orthogonal complement. The sum of the squared principal Pfaffians is the squared norm of half the exterior square of the associated two-form. In the block basis this is
$$
 \sum_{j<k}\sigma_j^2\sigma_k^2=\tfrac18t_Q^2-\tfrac14\operatorname{Tr}((A_Q^\dagger A_Q)^2)
 \le\frac{r'-2}{8r'}t_Q^2 .
$$
Cauchy-Schwarz uses at most $r'$ nonzero singular values, including multiplicity. This parity restriction gives the odd-rank gain.

Write $s_P=|\operatorname{Tr}(RP)|^2$, $k_Q=\|U^\dagger Q U\|_F^2$ and $T=\sum_Ps_P^2$. Expanding $R$ and its transpose in the Pauli basis gives
$$
 k_Q=d^{-1}\sum_P\chi(P,Q)s_P,\qquad
 t_Q=d^{-1}\sum_P\chi(P,Q)\epsilon_Ps_P.
$$
In the binary label space $\epsilon_{P+P'}=\epsilon_P\epsilon_{P'}\chi(P,P')$ by transposing a product, and $\sum_Q\epsilon_Q\chi(Z,Q)=d\epsilon_Z$ by translation and $\sum_Q\epsilon_Q=(3-1)^n$. Orthogonality and these identities yield
$$
 \sum_Qt_Q^2=T,\qquad
 \sum_Q\epsilon_Qt_Q^2=d^{-1}\sum_{P,P'}s_Ps_{P'}\chi(P,P')
 =\sum_Ps_Pk_P\ge T/r .
$$
The last step uses $s_P\le rk_P$. Hence the skew contribution is at most $(r-1)T/(2r)$. Combining with the Pfaffian formula proves the claimed bound on $\mathcal B$. Finally $s_P\le r^2$ and $\sum_Ps_P=dr$ prove $\mathcal S\le1$.

## The nearest code

Let $r$ be a power of two with $1\le r\le d$. A rank-$r$ stabilizer code is a simultaneous eigenspace of $\log_2(d/r)$ independent commuting labels with consistent signs. Minimize over their orthogonal projections $D$. If $1-\mathcal S(R)\le\varepsilon<1/16$, we claim
$$
 \eta(R)=\min_D\frac{\|R-D\|_F^2}{2r}=1-\max_D\frac{\operatorname{Tr}(RD)}r
 \le f(\varepsilon)=\frac12\left(1-\sqrt{\frac{1+\sqrt{1-4\varepsilon}}2}\right).
$$
If $r\ge4$ we may also use $\varepsilon=1-\mathcal B(R)$ whenever it meets this threshold.

Set $m=d/r$ and $h_P=s_P/r^2$. Then $0\le h_P\le1$, $\sum h_P=m$, and $\sum h_P(1-h_P)\le m\varepsilon$. Let $A$ consist of labels with $h_P>3/4$ and $H$ those with $h_P>1/2$. The latter commute pairwise, since for an anticommuting pair the squared expectations in $R/r$ sum to at most one by squaring real linear combinations. For labels in $A$ choose each sign to make its expectation positive. In a joint measurement, the probability of opposite signs is at most the sum of the two negative probabilities. The product expectation is therefore at least $2\sqrt{3/4}-1>1/\sqrt2$, so $A+A\subset H$.

We have $|A|\ge\sum_Ah_P\ge m(1-4\varepsilon)$ and $|H|\le m+2m\varepsilon$ by applying the deficit bound to $A^c$ and $H$ respectively. Thus $G=A+A$ has fewer than $3|A|/2$ elements. If $x=a+b\in G$, both translates $a+A,b+A$ lie in $G$, so $|A\cap(x+A)|>|A|/2$. Two such intersections for $x,y$ must overlap, giving $x+y\in G$. The identity lies in $A$, hence $A\subset G$. The subgroup size is a power of two strictly between $m/2$ and $2m$. It equals $m$.

Choose commuting generators of $G$ and write $D_j$ for their joint spectral projections, all of rank $r$. With $p_j=\operatorname{Tr}(RD_j)/r$ we get $\sum_j p_j^2=m^{-1}\sum_{P\in G}h_P\ge1-4\varepsilon$ by character orthogonality. Take $p_0=1-x$ maximal, so $0\le x\le4\varepsilon<1/4$.

### Recovering the sharp constant

For $P\in G$, $h_P\ge(1-2x)^2$. Outside $G$, anticommutation with a group element gives $h_P\le4x(1-x)$. Otherwise $P$ commutes with $D_0$ and $\operatorname{Tr}(D_0P)=0$ by Pauli orthogonality. Both $D_0-D_0RD_0$ and the complementary diagonal block of $R$ are positive with trace $rx$. Consequently $|\operatorname{Tr}(RP)|\le2rx$ and $h_P\le4x^2\le4x(1-x)$.

The sum of $1-h_P$ in $G$ equals the sum of $h_P$ outside it, both equal to $m(1-\sum_jp_j^2)$. Hence
$$
 \varepsilon\ge2(1-2x)^2(1-\sum_jp_j^2)\ge4x(1-x)(1-2x)^2,
$$
using $\sum_{j\ne0}p_j^2\le x^2$. Now $y=(1-2x)^2>1/4$ satisfies $y(1-y)\le\varepsilon$. The smaller root is below $1/4$, so $y\ge(1+\sqrt{1-4\varepsilon})/2$. This proves $\eta(R)\le x\le f(\varepsilon)$.

## Equality and nested supports

For any $r=2^k\ge4$, take $d=2r$ and $R=|\psi\rangle\langle\psi|\otimes I_r$ with $\psi=\cos\theta\,|0\rangle+\sin\theta\,|1\rangle$ and $0\le\theta\le\pi/8$. A code projection here is $(I\pm P)/2$ for a nonidentity label. The largest absolute normalized expectation is $\cos(2\theta)$, so $\eta=\sin^2\theta$. Direct calculation gives
$$
 \mathcal S(R)=(1+\cos^4(2\theta)+\sin^4(2\theta))/2
 =1-4\eta(1-\eta)(1-2\eta)^2 .
$$
The first qubit contributes $\mathcal S/2$ to the four-copy projection average. On the remaining register each computational triple completes to a unique affine plane and a plane has unit normalized occupation, by [Sierant, equation (39)](https://arxiv.org/pdf/2609.13106#page=9). The doubling in $d/4$ cancels the factor $1/2$. Thus $\mathcal B=\mathcal S$. Continuity covers the entire stated deficit interval with equality.

For two codes of ranks $r_1\le r_2$, expanding their signed group averages shows that $\operatorname{Tr}(D_1D_2)/r_1$ vanishes for inconsistent signs on the intersection and otherwise equals $|G_1\cap G_2|/|G_2|$. In particular, overlap above $1/2$ forces inclusion. Since $f(1/16)<1/50$, two nearest codes of one rank would have normalized squared distance at most $4/50$ by the triangle inequality. Hence they agree.

For any nested projections $R_4\preceq R_8$ of the indicated ranks meeting the threshold individually, their nearest codes are nested. Indeed
$$
 \|(I-D_8)D_4\|_F\le\|(I-R_4)D_4\|_F+\|(I-D_8)R_4\|_F
 \le\sqrt{4\eta(R_4)}+\sqrt{8\eta(R_8)} .
$$
Squaring and dividing by four gives an upper bound $(1+\sqrt2)^2/50<1/2$ for one minus the normalized overlap. In applications, bounds $14(1-\mathcal B(R_8))\le q$ and $L_4(1-\mathcal B(R_4))\le q$ with $L_4>0$ suffice when both $q/14$ and $q/L_4$ are below $1/16$. Those hypotheses must be checked for the state under consideration.

## Context and checks

[Cepollaro and coauthors](https://arxiv.org/abs/2512.23013) study stabilizer entropy for subspaces. [Esposito, Viscardi and Hamma](https://arxiv.org/abs/2606.29443) treat a mixed-state measure. Direct comparison requires matching the normalization and the distance. No priority assertion is made. The accompanying integer program checks the Pauli and Pfaffian expansions and examples of equality. A separate rational test compares the odd-rank improvement on each recorded sample.
