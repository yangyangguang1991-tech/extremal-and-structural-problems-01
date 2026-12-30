# Straight deformations, phase tables and endpoint entanglement for four qubits

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A250

Through the basic four-qubit elegant joint measurement the straight regular paths are exactly the lines in two planes of phases. A third-order test suffices. The local analytic manifold has dimension four and spans a nine-dimensional space, which is first recovered from derivatives through order four. We compute all two-site purities at the two cosine zeros. The even family and the numerical count of four free parameters are due to [Pauwels and Gisin, Sections IV and V](https://arxiv.org/pdf/2607.16020v2#page=5).

## The measurement model

Use the circuit of [Pauwels and Gisin, equations (2) and (3)](https://arxiv.org/pdf/2607.16020v2#page=2). A real phase table $f$ on $\{0,1\}^n$ acts diagonally by $D_f|z\rangle=i^{f(z)}|z\rangle$, with $i^u=\exp(i\pi u/2)$. Form the seed

$$
 |\psi_f\rangle=S H_n D_f |+\rangle^{\otimes n},
 \qquad S=\operatorname{CNOT}_{2\to1}\cdots\operatorname{CNOT}_{n\to n-1}.
$$

The rightmost factor acts first, $H_n$ is a Hadamard on the last site and $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. The measurement is the orbit under

$$
 \mathcal G_n=\langle Z_j Z_{j+1}\ (1\le j<n),\ X^{\otimes n}\rangle .
$$

Conjugation back through $SH_n$ gives the individual $Z_j$, since $S$ replaces the bits by their suffix parities. Equal input moduli make the orbit orthonormal by character orthogonality. Each site sees all four Pauli actions modulo scalar phase, so the three Bloch coordinates admit all even sign flips. The condition that all $3n$ coordinates have the same absolute value gives regular tetrahedra of common radius when nonzero. We also allow the limiting case when every one-site marginal is $I/2$. All site labels and Pauli axes are fixed. Overall phase is removed by setting $f(0)=0$.

## Signed flip formula

The specified base point is $f_0(z)=\operatorname{wt}(z)-1+\mathbf1_{\{0\}}(z)$, where weight counts ones. Expanding $\prod_j(1-z_j)$ gives the elementary symmetric expression in the original theorem. Write $f=f_0+2\phi/\pi$ with $\phi_0=0$. After removing a scalar, absorb $P=\operatorname{diag}(1,i)$ on every site into $W=SH_nP^{\otimes n}$. The equal-modulus input to $W$ has phases $R_0=i$, $R_z=e^{i\phi_z}$ for $z\ne0$.

Use binary unit vectors $e_j$, $r_j=e_j+\cdots+e_n$ and $\chi_h(z)=(-1)^{h\cdot z}$. Mask addition is over $\mathbb F_2$. For an observable $A$, let $W^\dagger A W|z\rangle=\kappa\chi_h(z)|z+m\rangle$. Then

$$
 \langle A\rangle=2^{-n}\kappa\sum_z\chi_h(z)\overline{R_{z+m}}R_z .
$$

The masks and phases are

$$
 \begin{array}{c|ccc}
 A&m&h&\kappa\\ \hline
 Z_j&e_n&r_j&-i\\
 X_1&e_1&e_1&-i\\
 Y_1&e_1+e_n&r_2&-i\\
 X_j&e_{j-1}+e_j&e_{j-1}+e_j&-1\\
 Y_j&e_{j-1}+e_j+e_n&e_{j-1}+r_{j+1}&-1\\
 X_n&e_{n-1}&e_{n-1}+e_n&-i\\
 Y_n&e_{n-1}+e_n&e_{n-1}&i
 \end{array}
$$

The unqualified $X_j,Y_j$ rows are for $2\le j<n$. Indeed $S^\dagger Z_j S=\prod_{k\ge j}Z_k$ and $S^\dagger X_j S=X_{j-1}X_j$ with $X_0=I$. Now use $H_n$, $P^\dagger XP=-Y$, $P^\dagger ZP=Z$ and $Y=iXZ$. At the base point all expectations are $2^{1-n}$ except $Y_n$, whose sign is reversed.

## An involution in four dimensions

For $n=4$ read bit strings in lexicographic order with the first bit most significant. Let $B_A$ be $8\langle A\rangle$ with the sign reversed for $Y_4$. The values are one at the origin, so near the origin the squared equalities are equivalent to the equalities of $B_A$. If the squared equalities hold along an open interval on a line through the origin they hold on the full line by analyticity. Hence the signed equalities also hold on the full line by their validity near zero.

Define $\iota(z)=(z_3,z_2,z_1,z_1\oplus z_2\oplus z_3\oplus z_4)$. This is an involution. Change variables in the flip formula. The masks and characters transform by $\iota$ and $\iota^{\mathsf T}$, and the signed observables are paired as

$$
 (X_1,Y_4),\ (Y_1,X_4),\ (Z_1,Z_4),\
 (X_2,X_3),\ (Y_2,Y_3),\ (Z_2,Z_3).
$$

The paired values agree on the nine-dimensional fixed space $V$ of tables

$$
 \phi=(0,h,a,t,u,u,v,c,t,a,w,b,v,c,e,e).
$$

For later use divide each expectation by its signed value at the base point. Its derivative there in a phase direction $v$ with $v_0=0$ is

$$
 \begin{cases}
 \sum_z\chi_h(z)v_z+v_m & h\cdot m=1,\\
 -v_m & h\cdot m=0 .
 \end{cases}
$$

Indeed the pair $\{0,m\}$ has zero derivative in the first case, leaving the character sum with $\chi_h(m)v_m=-v_m$ removed. Only this pair contributes in the second case.

Use $p=(a,b,c,e)=(\phi_9,\phi_{11},\phi_{13},\phi_{15})$. In the full space take the signed observables in site order, then $X,Y,Z$, and subtract $B_{X_1}$ from each subsequent one. The derivative on columns $1,2,3,4,5,6,7,8,10,12,14$ has determinant $32$. In $V$ only the first five differences remain. Their derivative on $(h,t,u,v,w)$ is

$$
 J=\begin{pmatrix}
 -2&1&-2&0&0\\
 -1&-1&-2&2&2\\
 -1&-1&-2&-1&1\\
 -1&-1&-2&0&1\\
 -1&1&-2&0&0
 \end{pmatrix},\qquad \det J=-4 .
$$

The analytic implicit function theorem in $V$ supplies a solution at each small $p$. It solves the full problem, where the other determinant makes it locally unique for the same $p$. This proves necessity of the fixed space. Its linear equations persist on any connected analytic solution curve through the origin by continuation in lifted phases.

The linear terms are $(h,t,u,v,w)=(a,a-c,b+e-a-c/2,c,b-c)$ to first order. Inserting these into the fixed table defines the tangent table $T(p)$. The common signed value is $1-c$ to first order, so one can replace $c$ by that value as a local coordinate. Fixing the original radius gives a three-dimensional manifold.

## The third-order test and the planes

On $\phi=\lambda T(p)$ put $C(x)=\cos(\lambda x)$, $S(x)=\sin(\lambda x)$ and $d=a-b$. Pairing opposite terms in the flip sum gives

$$
 \begin{aligned}
 B_{Y_1}=B_{Z_1}=B_{Z_2}&=C(a)-S(c),\\
 B_{X_1}&=C(a-c)+S(d+c)+S(d-c)\\
 &\quad+2S(c-e)-2S(d+3c/2-e),\\
 B_{X_2}&=-S(c)-C(a-c)-C(a-e)-C(a-c-e)\\
 &\quad+C(b-2c)+C(b-c)+C(2a-b-c/2-e)+C(2a-b+c/2-e),\\
 B_{Y_2}&=-S(c)+C(a-c)+C(a-e)-C(a-c-e)\\
 &\quad-C(b-2c)+C(b-c)+C(2a-b-c/2-e)-C(2a-b+c/2-e).
 \end{aligned}
$$

Relative to $B_{Y_1}$ the quadratic coefficients for $X_1,X_2,Y_2$ are

$$
 q_1=c(a-c/2),\quad
 q_2=-2d(d-e)+c(-2a+3b+e)-7c^2/4,\quad
 q_3=c(2d+3c/2).
$$

They must all vanish. If $c\ne0$ the first and last impose $a=c/2,b=5c/4$ and the middle one gives $e=-c/4$. Rescale to $p=(1,5/2,2,-1/2)$. Then $B_{X_1}-B_{Y_1}$ is $S(1/2)-S(7/2)+2S(5/2)-S(2)=13\lambda^3/4+O(\lambda^5)$. Thus second order is insufficient.

At $c=0$ one needs $d=0$ or $d=e$. In both cases $S(d)-S(e)-S(d-e)=0$ and $C(b)+C(2a-b-e)=C(a)+C(a-e)$. Substitution proves sufficiency to every order. Hence all straight solutions through the origin lie on the two planes

$$
 \begin{aligned}
 \phi&=(0,a,a,a,u,u,0,0,a,a,b,b,0,0,e,e),\\
 \mathcal A&:\quad b=a,\quad u=e,\\
 \mathcal B&:\quad b=a-e,\quad u=0 .
 \end{aligned}
$$

Both entire planes work, with common multiplier $\cos a$. They project to tori with common circle $e=0$, containing the published even path. Constant-radius lines through zero have $a=0$. The changing positive binary directions have $(a,b,e)$ equal to $(1,1,0),(1,1,1),(1,0,1)$, in accord with the support enumeration of [companion note PC-ESP-01-A246](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A246/paper.md).

## Why the local linear span is exactly nine

Write $O_j$ for analytic terms of total degree at least $j$ in $p$. The second-order correction to $(h,t,u,v,w)$ is

$$
 (0,-q_2+2q_3,-q_1/2-q_2/2+q_3,q_2-q_3,-2q_2+3q_3).
$$

This is $J^{-1}(q_1,q_1,q_1-q_2,q_1-q_3,q_1)^{\mathsf T}$. The common multiplier becomes $1-c-a^2/2+2dc+3c^2/2+O_3$. The $q_i$ are independent and their correction map has rank three. Thus first and second derivatives span the seven-dimensional subspace of $V$ given by

$$
 H=h-a=0,\qquad D=w-t+v-b+a-c=0 .
$$

Set $L=a-t=c+O_2$ and $N=c-v=N_2+O_3$ with $N_2=q_3-q_2$. The flip formula in $V$ gives $B_{Z_1}=\cos h-\sin(b-w)-2\sin N$ and $B_{Z_2}=\cos h+\sin(b-w)-2\sin L$. Since $b-w=L-N-D$, their equality gives $\sin(L-N-D)=\sin L-\sin N$. Expanding yields $D=c^2N_2/2+O_5$, as $\sin(L-N)-\sin L+\sin N=L^2N/2+O_5$.

Using $\sin(b-w)=\sin L-\sin N$ from the preceding equality, we can write $B_{Y_1}=B_{Z_2}$ as

$$
 \begin{aligned}
 0={}&\cos a-\cos(a+H)+\sin(c-u)+\sin(u-v)-\sin(c-e)-\sin(e-v)\\
 &+\sin(d-N-D)-\sin d+\sin N-\sin(L+H)+\sin L .
 \end{aligned}
$$

The change due to $H$ is $(-1+O_1)H$. At $H=0$ expand the paired sines, using $v=c-N$ and the linear term of $u$. This gives $-D+N_2(d^2+(c-e)^2-(d+3c/2-e)^2)/2+O_5$. Thus both missing coordinates vanish through order three, and

$$
 (H_4,D_4)=\frac{N_2}2\left(d^2+(c-e)^2-(d+3c/2-e)^2-c^2,\ c^2\right).
$$

At $p=(1,0,0,2),(0,0,1,0)$ these give $(-4,0)$ and $(-117/32,13/8)$. They are independent, and every linear space containing the graph contains its Taylor coefficients. This proves the span assertion.

## Endpoint amplitudes and purities

First take $a=\pi/2$ modulo $2\pi$. For output bits $(r,s,t,l)$ put $x=r\oplus s$, $y=s\oplus t$, $z=t\oplus l$, $U=\exp(ie)$. The input phases $R$ are now independent of the last bit and, in the first three bits, are $(i,i,U,1,i,i,1,U)$ and $(i,i,1,1,i,i/U,1,U)$ respectively. Using $HP|+\rangle$ proportional to $|0\rangle-i|1\rangle$, the output amplitudes up to a scalar phase are

$$
 \psi_{rstl}=\tfrac14 i^{x+z-l}U^k,\qquad
 k_{\mathcal A}=y(1-(x\oplus z)),\qquad k_{\mathcal B}=xz(2y-1).
$$

Write $P_{ij}=\operatorname{Tr}\rho_{ij}^2$ and $u_0=\cos e$. For brevity denote $u_0$ by $u$ in the purity tables. Then

$$
 \begin{array}{c|ccc}
 &16P_{12}&16P_{13}&16P_{14}\\ \hline
 \mathcal A&7+6u+3u^2&7-6u+3u^2&4\\
 \mathcal B&8+4u+2u^2+2u^4&5-2u+u^2&5-2u+u^2
 \end{array}
$$

For each bipartition reshape $4\psi$ into a $4\times4$ matrix $M$. Its rows and columns index the two sides of the split. Sum $M_{jk}\bar M_{j'k}M_{j'k'}\bar M_{jk'}$ over all four indices for $256P$. The coefficients of $U^0$ through $U^4$ are

$$
 \begin{array}{c|ccc}
 &12&13&14\\ \hline
 \mathcal A&(136,48,12,0,0)&(136,-48,12,0,0)&(64,0,0,0,0)\\
 \mathcal B&(156,32,16,0,2)&(88,-16,4,0,0)&(88,-16,4,0,0)
 \end{array}
$$

Opposite powers have equal coefficients. Complementary purities agree and all one-site purities are $1/2$. Every orbit vector differs by local Paulis.

At $u=1,-1$, plane $\mathcal A$ gives products of Bell pairs on $(12)(34)$ and $(13)(24)$ respectively, by the pure pair and maximally mixed singles. Plane $\mathcal B$ gives the first pairing at $u=1$ and a state locally Clifford equivalent to the four-qubit GHZ state at $u=-1$. Indeed $(-1)^{xz}$ gives the four cross edges, and $i^{x+z-l}$ supplies the two internal edges up to single-site phases. The complete graph becomes a star by [local complementation at one vertex](https://arxiv.org/abs/quant-ph/0308151), and Hadamards on its leaves give the GHZ state.

For $|u|<1$ the smaller of $P_{12},P_{13}$ on $\mathcal A$, and $P_{13}$ on $\mathcal B$, lie strictly between $1/4$ and $1/2$. A stabilizer state can have only $1/4,1/2,1$ as pair purities, since the partial trace retains precisely the stabilizer subgroup supported on that pair and the purity is its order divided by four. Thus none of these interior endpoints is locally unitarily equivalent to a stabilizer state. The smaller purity on $\mathcal A$ varies strictly with $|u|$, and the repeated purity on $\mathcal B$ varies strictly with $u$. The two families are distinguished in this interval by whether any pair has purity $1/4$.

Using the pure-state definition of [Ma et al., Definition 1](https://arxiv.org/pdf/1101.2001#page=2), as in [Appendix E of Pauwels and Gisin](https://arxiv.org/pdf/2607.16020v2#page=10), we obtain the genuine multipartite concurrence

$$
 C_{\rm GME}=\sqrt{2(1-\max\{1/2,P_{12},P_{13},P_{14}\})}.
$$

It equals one precisely for $|u|\le2/\sqrt3-1$ on $\mathcal A$ or $u\le0$ on $\mathcal B$, by the displayed polynomials. Of the three positive binary paths the common circle gives Bell pairs and the other two reach concurrence one.

## The other cosine zero

At $a=-\pi/2$ modulo $2\pi$, on nonzero first triples the input $R$ differs by $-(-1)^y$, removable by a global phase and local $Z$ gates. The exceptional triple changes the last Hadamard output by the relative factor $-(1-i(-1)^l)/(1+i(-1)^l)=i(-1)^l$ after this adjustment. Thus multiply the amplitude formula by $i^{(1+2l)\mathbf1_{\{x=y=z=0\}}}$. The same matrix sum gives

$$
 \begin{array}{c|ccc}
 &16P_{12}&16P_{13}&16P_{14}\\ \hline
 \mathcal A&6+3u+3u^2&6-3u+3u^2&6\\
 \mathcal B&6+2u+2u^2+2u^4&6-u+u^2&6-u+u^2
 \end{array}
$$

Concurrence one now means $|u|\le(\sqrt{33}-3)/6$ on $\mathcal A$, and $u+u^2+u^4\le1$ on $\mathcal B$. No negative endpoint is locally unitarily equivalent to a stabilizer state. The purity of pair 14 excludes $\mathcal A$, and that of pair 13 excludes $\mathcal B$ except at $u=-1$. In this last case the matrix $M$ for $12|34$ has two equal rows, while its minor on rows and columns $00,01,11$ is

$$
 \det\begin{pmatrix}i&1&-i\\ i&-i&1\\1&1&-1\end{pmatrix}=2 .
$$

The Schmidt rank is three, whereas a stabilizer reduction is a scalar multiple of a projection of power-of-two rank.

## Reproduction and scope

Run **node 150D-verify.cjs** in the code directory for the circuit, involution, determinants, tangent and cubic test, plane identities and all twelve endpoint purity polynomials. Run **python -B four-jet.py** for a separate rational solution of the implicit series through degree four. It obtains the exponential coefficients by logarithmic differentiation along each of the 35 nonnegative integer directions summing to four. This is an exact interpolation set. On the affine simplex use products of the first three coordinate binomial polynomials of total degree at most four. Their evaluation matrix on the lower set is triangular with diagonal one when ordered by degree. Homogeneity extends the identities from the simplex. Both programs use standard libraries. The line classification concerns only lines through the prescribed base point.
