# Two equal-length spectral blocks under arbitrary local embeddings

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A036

**Result.** Two inequalities for sums of positive parts suffice to prove the optimality of the matched computational basis. This gives a direct test at two thresholds even if the local Hilbert spaces strictly contain the Schmidt supports.

Let the two registers contain $N$ qubits altogether, with $D=2^N$. Take a pure state with Schmidt probabilities consisting of $L=2^j$ copies each of $\lambda/L$ and $\mu/L$, followed by zeros, where $\lambda\ge\mu\ge0$, $\lambda+\mu=1$. Both local dimensions are at least $2L$ and may be larger. Put

$$
u=(\lambda-\mu)^2,\quad v=4\lambda\mu,\quad s=\max(u,v),\qquad u+v=1.
$$

Use the $D^2$ Hermitian strings $P$ with factors $I,X,Y,Z$ and no additional phase. Write $y_P=|\langle P\rangle|^2$. By purity and orthogonality of the Pauli basis, $0\le y_P\le1$ and $\sum_P y_P=D$. Let $b(t)$ have $D/2$ copies each of $1,t,1-t$ and zeros elsewhere, for $1/2\le t\le1$.

The matched computational representative places the Schmidt amplitudes on corresponding binary labels in descending order. It factors into $j$ Bell pairs, the pair $\sqrt\lambda|00\rangle+\sqrt\mu|11\rangle$ and unused zero qubits. For the pair, only $II,ZZ,IZ,ZI,XX,YY$ can contribute, giving $1,1,u,u,v,v$. The stabilizer factors replicate each value $D/4$ times before padding with zeros. The sorted vector is therefore $b(s)$.

## The overlap restriction

A pure stabilizer state has nonzero Schmidt amplitudes all equal to $1/\sqrt R$ for some power of two $R$. Indeed, taking a partial trace of the stabilizer group average keeps only the terms acting trivially on the traced system. The remaining average is proportional to the projector fixed by the local subgroup, of rank the local dimension divided by the subgroup size. Applying the von Neumann trace inequality to the two coefficient matrices bounds the squared overlap by the square of the sum of the largest $R$ Schmidt amplitudes divided by $R$.

For $R\le L$ this gives $R\lambda/L\le\lambda$. For $R\ge2L$ it gives $L(\sqrt\lambda+\sqrt\mu)^2/R\le(1+2\sqrt{\lambda\mu})/2$. There is no other power of two between the two cases. The maximum squared stabilizer overlap $F$ therefore satisfies

$$
F\le \max\{\lambda,(1+2\sqrt{\lambda\mu})/2\}=(1+\sqrt{s})/2 .
$$

## A commuting family

Two anticommuting strings satisfy $y_P+y_Q\le1$. Indeed, use $a=\langle P\rangle$, $b=\langle Q\rangle$ and nonnegative variance for $aP+bQ$, whose square is $(a^2+b^2)I$. Thus all terms strictly above $1/2$ commute. Extend their labels to a maximal commuting family $G$ modulo phases. Pauli labels form the binary symplectic space of dimension $2N$, in which commutation is orthogonality. A maximal isotropic subspace equals its orthogonal complement, has dimension $N$ and gives $D$ strings. Joint eigenprojectors of independent commuting generators are products of $(I\pm P_i)/2$. Only the identity has nonzero trace in the expansion, so each projector has rank one. These eigenvectors are stabilizer states.

Write $p_i$ for the probabilities in the joint basis, $f=\max_i p_i$ and $a=(2f-1)_+^2$, with $x_+=\max(0,x)$. Within $G$ the expectations are signed sums of these probabilities. The largest mass gives the lower bound below and orthogonality of binary characters gives the identity.

$$
y_P\ge a\quad(P\in G),\qquad
\sum_{P\in G}y_P=D\sum_i p_i^2\le D(1+a)/2 .
$$

For $f\le1/2$ use $\sum_i p_i^2\le f$. Otherwise use $f^2+(1-f)^2$. Every outside string anticommutes with some member of $G$. Its squared expectation is at most $\min(1/2,1-a)$.

In particular $a\le s$, since $f\le F$. We will compare with the potentially sharper vector $b(t)$ where $t=\max(1/2,a)$.

## Comparison at the two thresholds

For a finite vector $z$ let $C_z(r)=\sum_i(z_i-r)_+$. This function is convex. Its value plus $kr$, minimized over real $r$, equals the sum of the largest $k$ coordinates. Indeed any threshold between the $k$th and $(k+1)$st largest entries gives equality, and every other threshold gives an upper bound. It suffices to prove $C_y\le C_{b(t)}$ at $0,1-t,t,1$. The right side is affine between consecutive breakpoints. Outside the interval $[0,1]$ the two functions agree by the total and the coordinate bounds.

Suppose $a\ge1/2$. All members of $G$ have value at least $t=a$ and the rest at most $1-t$. At both $r=t$ and $r=1-t$ the positive-part sum is consequently the sum on $G$ minus $Dr$. We obtain

$$
C_y(r)\le D(1+t)/2-Dr=C_{b(t)}(r).
$$

If $a<1/2$, the only interior breakpoint is $1/2$. Let $m$ terms exceed it. For $m\le D/2$ each contributes at most $1/2$ to $C_y(1/2)$, giving at most $D/4$. Otherwise all $m$ terms belong to $G$. The other $D-m$ members cost at least $a$ each in its sum. Therefore

$$
C_y(1/2)\le D(1+a)/2-(D-m)a-m/2
=D/4-(m-D/2)(1/2-a)\le D/4.
$$

This proves $y\prec b(t)$. Increasing $t$ from $1/2$ toward one transfers weight from the smaller to the larger member of each pair $(t,1-t)$. Thus $b(t)\prec b(s)$.

## Entropy and scope

Majorization means comparison of all decreasing prefix sums with equality at the total. The stabilizer entropy $M_\alpha$ is the Renyi entropy of $y/D$ minus $\log_2D$. By Schur concavity, $y\prec b(s)$ makes the matched representative minimizing for every real $\alpha>0$. Its minimum value for $\alpha\ne1$ is

$$
\frac{1}{1-\alpha}\log_2\left(\frac{1+u^\alpha+v^\alpha}{2}\right).
$$

At one the limit is $\tfrac12 H_2(v)$, where $H_2$ denotes binary Shannon entropy in bits. This includes $\mu=0$ and $\lambda=\mu$ by continuity.

## Prior work and overlap

[Leone, Oliviero and Hamma](https://arxiv.org/pdf/2106.12587#page=1) introduced stabilizer Rényi entropy. At order two, [Qian and Wang](https://arxiv.org/pdf/2502.06393#page=3) obtained the minimum for two qubits, and [Franchini and Giampaolo, Eq. (57)](https://arxiv.org/pdf/2608.02745#page=6) proved optimality when one party holds a single qubit. [Sierant, Theorem 1](https://arxiv.org/pdf/2609.13106#page=3) covers the present spectra at order two because the block boundary and the end of the support fall at dyadic cutoffs.

[Sierant, Theorem 1 on stabilizer fidelity](https://arxiv.org/pdf/2608.28563#page=3) and [Viscardi, Leone and Hamma, Theorem 1](https://arxiv.org/pdf/2609.04119#page=5) give the exact overlap optimized over local unitaries by comparing flat spectra of dyadic rank. We derive the bound needed for each fixed representative.

[Donahue](https://github.com/0thernes/nonlocal-magic-spectral-frontier) reports majorization of all sixteen squared Pauli expectations for one qubit per party. [Liu and Cui](https://arxiv.org/pdf/2609.01993#page=1) prove local minimality for integer orders at least two. For paired basis permutations, [Nistal, Theorem 1](https://conjectures.nist.al/papers/schmidt-reference-renyi/paper.pdf#page=2) gives a universal comparison exactly at those integer orders and counterexamples at every other positive order. The unrestricted order-two question is [E27](https://openquantumproblems.com/p/E27).

The two thresholds give a second proof of the entropy optimum in [PC-ESP-01-A034](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A034/paper.md). The equality criterion is given in [PC-ESP-01-A037](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A037/paper.md).

## Finite checks

For a nonzero complex vector $c$ the map $x\mapsto (c^*c)x-2c(c^*x)$ is a scalar multiple of a unitary reflection. Starting with integral Schmidt amplitudes, the program uses Gaussian integer vectors on the two sides and retains the common scale throughout. The squared norm of the state gives the denominator of each expectation. Its square gives the denominator of the squared expectations.

The complex test compares 122,864 prefixes on 98 examples. A separate real test uses dimensions 8 and 32 with 24 frames each. It checks 26,112 prefixes and 96 positive-part inequalities at $u$ and $v$. These finite tests supplement the proof for arbitrary local unitaries.
