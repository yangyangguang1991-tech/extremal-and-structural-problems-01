# Output majorization for three depolarizing channels in arbitrary local dimension

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A097

We prove output majorization for three sites of dimension $d$ throughout $d/(d+1)\le p\le d^2/(d^2-1)$. If a pure input has all one-site ranks at most two, the comparison holds for every allowed $p$. We also give individual three-qubit eigenvalue bounds, an alternative two-site proof and a prefix estimate for arbitrary blocklength. These results leave the general blocklength conjecture undecided.

## Formulation and background

Write $\mathcal D_{p,d}(X)=(1-p)X+(p/d)\operatorname{Tr}(X)I$ for $d\ge2$ and $0\le p\le d^2/(d^2-1)$. For the state $\rho$ of $n$ sites let $X=\mathcal D_{p,d}^{\otimes n}(\rho)$ and let a star denote the same construction for $|0^n\rangle\langle0^n|$. The question of [Song, Wang, Tomamichel and Fang, equations (1) and (2)](https://arxiv.org/pdf/2609.37240#page=2) asks whether $\lambda(X)\prec\lambda(X_*)$. Their approximate comparison and exact shifted log-determinant inequality concern different tests. [Song and Chen, Proposition 3](https://arxiv.org/pdf/2603.25410#page=3) prove weighted two-body alignment for marginals of a common three-qubit state. Their counterexample allows incompatible states. [Eriksson, Sections 3 and 4](https://airr.science/papers/ARR-2026-154SP63TGV9F7VES/) also reports the full two-copy and three-qubit channel comparisons. We assign no priority to those cases.

For Hermitian $A$, write $K_k(A)$ for the sum of its $k$ largest eigenvalues and $T(A)=\operatorname{Tr}A_+$. Diagonalization gives
$$
 K_k(A)=\max_{\operatorname{rank}Q=k}\operatorname{Tr}(QA),\qquad
 T(A)=\max_Q\operatorname{Tr}(QA)
$$
over orthogonal projections. Both functions are convex and subadditive. In particular it suffices to prove the channel assertion for pure inputs. At equal trace, majorization means $K_k(X)\le K_k(X_*)$ for all $k$. It suffices to check $T(X-uI)\le T(X_*-uI)$ at each distinct eigenvalue $u$ of $X_*$. Choose $u=\lambda_k(X_*)$ in $K_k(X)\le ku+T(X-uI)$. A common real affine transformation preserves majorization, since sums at the bottom follow by subtraction from the trace.

On two copies write $F_i$ for the swap at site $i$. These involutions commute. Define the positive linear compression $C$ by $\operatorname{Tr}(Q C(Z))=\operatorname{Tr}((\rho\otimes Q)Z)$. Positivity follows by testing positive $Q$. The swap trace identity gives $C(\prod_{i\in J}F_i)=\rho_J\otimes I_{J^c}$. We suppress the extra identities in sums of marginals. Purities and largest local eigenvalues refer to the original reduced states.

## Two sites

Now $S=\rho_1+\rho_2\le I+\rho$ by compression of $(I-F_1)(I-F_2)$. For $0\le p\le1$ the output is $q^2 I+q(1-p)S+(1-p)^2\rho$, where $q=p/d$. Independent pure decompositions of the marginals give $S\prec S_*$ in spectral notation, and the reference terms have a common decreasing order. Subadditivity gives the claim.

For $p>1$ let $c=(p-1)/q\le1/d$. Then $X=q^2[I-c(S-c\rho)]$. By the Schmidt inequality proved below,
$$
 0\le S-c\rho\le I+(1-c)\rho.
$$
Each prefix is bounded by both $k+1-c$ and the total trace $2d-c$. Their minimum is the reference prefix, from one eigenvalue $2-c$, then $2(d-1)$ ones and the remaining zeros.

## Three sites and the breakpoints

For $p>0$ set $q=p/d$, $b=(1-p)/q$ and
$$
 S=\sum_i\rho_i,\quad M=\sum_i\rho_{\widehat i},\quad
 Y=S+bM+b^2\rho,\quad X=q^3(I+bY).
$$
Here $\widehat i$ omits site $i$. The four levels of $Y_*$, in order of increasing count $m$ of zero coordinates, are $0,1,2+b,3+3b+b^2$, with multiplicities $\binom3m(d-1)^{3-m}$. They are increasing for $b\ge-1/d$. The identity channel $p=0$ needs no calculation.

First let $b\ge0$. The spectrum of $S$ is majorized by that of $S_*$, by taking independent pure decompositions of the three one-site marginals. All pure local choices give the same spectrum. Positivity handles the breakpoint zero. At one we have
$$
 T(Y-I)\le T(S-I)+b\operatorname{Tr}M+b^2
 \le 3d-1+3db+b^2=T(Y_*-I).
$$
Also $\|Y\|\le3+3b+b^2$. Thus for every $b\ge0$ the first prefix and all prefixes with $k\ge3d-2$ are settled. A sufficient condition for the remaining prefixes is $T(M-I)\le2$. Indeed $M\ge0$ and $\operatorname{Tr}M=3d$ then give $K_k(M)\le\min(k+2,3d)=K_k(M_*)$. The reference terms $S_*,M_*,\rho_*$ are simultaneously ordered by $m$, so their Ky Fan sums add with nonnegative coefficients.

Let $W_j$ be the compression of the projection onto the sectors with exactly $j$ negative swaps. They sum to $I$. On each sector the sums of single swaps, pair products and the triple product have values $3-2j,3-2j(3-j),(-1)^j$. Consequently
$$
 (2+b)I+(1+b)^2\rho-Y=4(1+b)W_2+4(1-b)W_3.
$$
For $0\le b\le1$ this gives $T(Y-(2+b)I)\le(1+b)^2$, precisely the missing comparison.

## Negative contraction

Set $b=-c$, $0<c\le1/d$. For every bipartite state $\tau$ with second dimension $d$, $\tau\le d\,\tau_1\otimes I$. For a pure state this is Cauchy-Schwarz applied to its at most $d$ Schmidt terms, and mixing preserves the inequality. Summing cyclically yields $M\le d S$, hence $Y\ge0$. The swap formula gives $Y\le(2-c)I+(1-c)^2\rho$, settling the two upper breakpoints. Also $I-S+M-\rho=8W_3\ge0$, so
$$
 Y-I\le(1-c)(S-I-c\rho).
$$
For $d\ge3$ we prove $T(S-I-c\rho)\le3d-1-c$. Multiplication by $1-c$ then gives precisely $T(Y_*-I)$.

Take $\rho=|\psi\rangle\langle\psi|$. Order the three one-site spectra $x_i,y_j,z_l$ decreasingly from index zero. Relabel sites so that $A=1-x_0\ge E=1-y_0\ge C_0=1-z_0$ and write $D=A+E+C_0$. The joint probability of the two leading local vectors at sites two and three is at least $1-E-C_0$ and at most $\|\rho_{23}\|=x_0$. Thus $A\le E+C_0$ and $D\le4E$.

For $x,y,z\in[0,1]$,
$$
 xy+yz+zx-xyz-(x+y+z-1)_+\ge(1-z)\min(xy,(1-x)(1-y)).
$$
Above the threshold the left side equals $(1-x)(1-y)(1-z)$, and below it the bound follows by dropping $z(x+y)$. For $j\ne0$ we have $y_j\le E\le A$, hence $x_i+y_j\le1$. Summing over all triples and retaining only these $j$ on the right gives
$$
 T(S-I)\le3d-1-(d-1)E.
$$
This suffices if $(d-1)E\ge c$. Otherwise $D\le4c/(d-1)\le2/3$. The leading product vector $v$ has eigenvalue $H=2-D\ge4/3$ in $S-I$, and $|\langle v,\psi\rangle|^2\ge1-D$ by the union bound. For a projection $Q$ put $h=1-\langle v,Qv\rangle$. The trace against $Q$ loses at least $Hh$ from the positive part. Resolving $\psi$ along $v$ and its orthogonal complement gives $\|(I-Q)\psi\|\le\sqrt h+\sqrt D$. Therefore
$$
\begin{aligned}
 \operatorname{Tr}Q(S-I-c\rho)-(3d-1-c)
 &\le c(\sqrt h+\sqrt D)^2-Hh-(d-1)E\\
 &\le cDH/(H-c)-(d-1)E\le(16/9-2)E.
\end{aligned}
$$
The last line completes the square and uses $H/(H-c)\le4/3$ and $c\le1/3$. Maximizing proves the claim.

For $d=2$ and $p=1+t$, the map $R(A)=\operatorname{Tr}(A)I-A=\sigma_y A^{\mathsf T}\sigma_y$ satisfies $\mathcal D_{1+t,2}=R\circ\mathcal D_{1-t,2}$. Acting on all sites gives a global transpose followed by unitary conjugation. Thus the positive-contraction qubit result, from Song and Chen and the common ordering above, covers this case too. See also [Song and coauthors, equation (114)](https://arxiv.org/pdf/2609.37240#page=18) for the general transpose-reduction identity.

## A refinement for pure qubits

For a pure three-qubit state let $a_i$ denote the smaller eigenvalue of its $i$th marginal and set $D=\sum_i a_i$. We claim
$$
 \lambda_1(M)\le3-D,\qquad
 \lambda_2(M)\le1+\min(D,1/2),\qquad \lambda_3(M)\le1.
$$
The first follows by summing the norms $1-a_i$ of the pair marginals. Let $\widetilde\rho=R^{\otimes3}(\rho)$. Its vector is orthogonal to $\psi$ since $\sigma_y^{\otimes3}$ is antisymmetric. Expanding the reduction and the swap sectors gives
$$
 M-I=\rho+\widetilde\rho+S-2I,\qquad
 \widetilde\rho=8W_3,\qquad 2I+\rho-S=4(W_2+W_3).
$$
Thus $M-I\le2\rho+\widetilde\rho/2$, giving the last bound and $\lambda_2(M)\le3/2$.

Suppose $D<1/2$. Use local eigenbases with the small eigenvalue indexed by one. Let $p_J$ be the probability that precisely the positions in $J$ are one. Put $p_0=p_\varnothing$, $p_t=p_{123}$ and $P_2=p_{12}+p_{13}+p_{23}$. From $2P_2\le D$ we obtain $p_0=1-D+P_2+2p_t>3P_2$. The vanishing one-site off-diagonal entries imply
$$
 \sqrt{p_0p_i}\le\sqrt{p_jp_{ij}}+\sqrt{p_kp_{ik}}+\sqrt{p_{jk}p_t}
$$
for complementary indices. If the largest $p_i$ exceeded $p_t$, division by $\sqrt{p_i}$ and Cauchy-Schwarz would give $p_0\le3P_2$. Thus $p_i\le p_t$ for each $i$.

Compress $L=DI-(S-2I)$ to $|000\rangle^\perp$. Set $s_i=p_i+p_{jk}$ and $s=\sum_i s_i$. Its diagonal entries on the complementary rows $i,jk$ are
$$
 2(D-a_i)=2(s+s_i-2p_i+2p_t)\ge2(s+s_i),\qquad 1+2a_i>2D,
$$
respectively, and the entry on $111$ equals two. Let $U$ have the compressed state and flipped vector as columns. The Gram matrix on each row pair is $s_i I_2$, since spin flip interchanges the conjugate entries with opposite signs up to a common phase. The last row contributes a matrix of norm $p_0+p_t$. For $s>0$,
$$
 \|U^*L^{-1}U\|\le(p_0+p_t)/2+\sum_i s_i/[2(s+s_i)]
 \le1/2+3/8<1,
$$
by concavity of $x/(1+x)$ at the three numbers $s_i/s$. If $s=0$ only the last row contributes. Any zero row of $L$ has a zero row of $U$, so the inverse may be taken on the support. Hence $UU^*\le L$ and the compression of $M-I$ is at most $DI$. The min-max principle proves the second eigenvalue bound.

The top two eigenvalues now sum to at most four. All others are at most one, giving $T(M-I)\le2$. For larger $d$ with one-site ranks at most two, extend the local supports to dimension two and split each factor into that plane and its complement. The all-inside block gives the qubit result. With exactly one site outside, only the opposite marginal remains, of norm at most one. All other blocks vanish. This proves the claimed extension, including mixtures of eligible pure inputs by convexity.

## The first layer at arbitrary blocklength

Let $0\le t=1-p\le q=p/d$ and $a=q+t$. We have
$$
 \operatorname{Tr}(QX)=\operatorname{Tr}\left[(\rho\otimes Q)\prod_{i=1}^n(qI+tF_i)\right].
$$
The largest product on the even and odd global swap sectors is $a^n$ and $a^{n-1}(q-t)$, respectively. The weight of the odd sector for a rank $k$ projection is $(k-\operatorname{Tr}(\rho Q))/2\ge(k-1)/2$. Consequently
$$
 K_k(X)\le a^n+(k-1)qa^{n-1}=K_k(X_*)\quad(1\le k\le1+n(d-1)).
$$
For $n=3$ the [Gram matrix argument in PC-ESP-01-A098](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A098/paper.md) extends the full comparison toward lower noise. The [marginal analysis in PC-ESP-01-A099](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A099/paper.md) covers additional pure inputs. Run **python swap-test.py** to verify the polynomial identities and finite prefix sums. These checks cover scalar steps of the proof.
