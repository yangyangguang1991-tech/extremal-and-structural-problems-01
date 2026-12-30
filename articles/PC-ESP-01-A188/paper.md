# An alternative marginal obstruction for eight qubits

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A188

For a permutation-symmetric eight-qubit pure state, full separability of the four-site marginal forces a superposition of two orthogonal tensor powers, with one coefficient allowed to vanish. A rank test proves the general statement. Separate arguments check the scalar, Dicke-diagonal and time-reversal cases. The scalar obstruction does not assume separability.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## Entanglement on symmetric support

Every term of positive weight in a pure-state ensemble belongs to the support, as follows by taking the trace against the orthogonal projection onto its kernel. If a permutation-invariant pure vector is a product across a nontrivial cut, take one site on each side. The two-site marginal is $\sigma\otimes\sigma$ with $\sigma$ the common one-site marginal. The swap has expectation one by symmetry and also expectation $\operatorname{tr}(\sigma^2)$. Thus $\sigma$ is pure and the vector is a tensor power. Consequently any biseparable state supported on the symmetric subspace is a mixture of tensor powers. On this support, failure of full separability implies genuine multipartite entanglement.

## The two rank possibilities

Write $\rho_4=\sum_j p_j[v_j^{\otimes4}]$ for a fully separable marginal, merging equal rays, with $[u]=|u\rangle\langle u|$. At most $d+1$ distinct qubit rays have linearly independent $d$th powers, in the sense that any set of that size or smaller is independent. Indeed a common change of basis puts all first components away from zero and affine coordinates give a Vandermonde determinant. Thus if the rank is $r<5$, there are exactly $r$ rays. Their third powers are independent as well.

Expand $\psi=\sum_j v_j^{\otimes4}\otimes w_j$ using the marginal support. Antisymmetrize the first site and one from the last four. The result vanishes, and independence of the other three factors forces vanishing term by term. Varying the last site gives $w_j=c_jv_j^{\otimes4}$. Comparing the marginal on the dual basis of the fourth powers gives $|c_j|^2=p_j$ and $c_i\overline{c_j}\langle v_j,v_i\rangle^4=0$ for distinct indices. Hence there are at most two distinct rays, mutually orthogonal. Tracing out one site removes every coherence.

For full rank the three-site marginal has symmetric rank four, since the decomposition contains at least five distinct rays. Take the full transpose of the partial transpose on the first retained site. In the normalized weight basis on the other three sites remove the positive square roots of the multiplicities by congruence. For per-string amplitudes $A_j$ put $M_{ij}=A_{i+j}$, $0\le i\le5$, $0\le j\le3$. This flattening has rank four by the three-site rank. Writing $p=Mx,q=My$ for independent $x,y$, summation over the four discarded sites gives the quadratic form
$$
\sum_{k=0}^4 w_k\left(|p_k|^2+2\operatorname{Re}(\overline{p_{k+1}}q_k)+|q_{k+1}|^2\right),\qquad w_k=\binom4k.
$$
In the twelve unconstrained coordinates, $p_0,q_5$ give positive terms and the five blocks on $(p_{k+1},q_k)$ have determinants $w_{k+1}w_{k-1}-w_k^2<0$, using zero outside the range. The positive index is seven and there are no zero eigenvalues. The image has dimension eight, so it contains a strictly negative direction. This contradicts positivity under partial transpose, necessary for separability. This is the eight-site case of the [inertia calculation in PC-ESP-01-A187](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A187/paper.md).

## A scalar marginal is impossible even without separability

Suppose $\rho_4=I_5/5$ on the symmetric space. This is also the marginal of $I_9/9$ on the full symmetric space, by rotational invariance and irreducibility of spin two. Every polynomial of degree at most four in collective spin components has the same expectation in $\psi$ and $I_9/9$, since expanding a monomial uses at most four sites. In the spin-four basis $J_z|m\rangle=m|m\rangle$ and $J_\pm|m\rangle=\sqrt{20-m(m\pm1)}|m\pm1\rangle$.

Normalize the following nine operators individually in Hilbert-Schmidt norm, calling the results $B_a$.
$$
I,\ J_z,\ 3J_z^2-20I,\ J_\pm,\ J_zJ_\pm+J_\pm J_z,\ J_\pm^2 .
$$
Different shifts are orthogonal. The diagonal operators are orthogonal by $\sum m=\sum m^3=0$ and $\sum m^2=60$ and have squared norms $9,60,2772$. At shift one the cross inner product is $\sum_{m=-4}^3(2m+1)(20-m(m+1))=0$ by pairing $m$ with $-1-m$. The other shift follows by adjoints. Thus $\langle B_a\psi,B_b\psi\rangle=\delta_{ab}/9$. These nine vectors fill dimension nine, so $\sum_a B_a[\psi]B_a^\dagger=I_9/9$.

Only zero shifts can contribute to the entry $(4,-4)$. It gives
$$
0=\left(1/9-16/60+28^2/2772\right)\psi_4\overline{\psi_{-4}}
=\frac7{55}\psi_4\overline{\psi_{-4}} .
$$
The argument is unchanged under a common rotation. But the overlap with an eighth tensor power is a nonzero binary homogeneous polynomial or its conjugate and has only finitely many zero rays. Choose an orthogonal pair avoiding them at both ends. This contradicts the displayed identity. For the spin terminology see [Giraud and coauthors](https://arxiv.org/abs/1409.1106).

## An alternative finite check for Dicke-diagonal marginals

Here we give a check independent of the full-rank inertia step. In a common basis let $C_{ij}=\sqrt{\binom4i\binom4j}A_{i+j}$ and $D=CC^\dagger=\operatorname{diag}(D_0,\ldots,D_4)$. In the remaining case $D$ is invertible and nonscalar. Symmetry of $C$ gives $C^\dagger C=\overline D=D$, hence $CD=DC$. The scaled diagonals $q_i=D_i/\binom4i$ satisfy $q_i^2\le q_{i-1}q_{i+1}$ by Cauchy-Schwarz on the tensor-power mixture.

Let $\Omega=\{k:A_k\ne0\}$. It meets every interval $[i,i+4]$, $0\le i\le4$, since no row is zero. For $i+j\in\Omega$, the relation $D_i=D_j$ holds. These equalities cannot connect all five indices. Further, for each $d=1,\ldots,4$ the number of pairs $k,k+d\in\Omega$ is zero or at least $6-d$. Indeed the off-diagonal equations are
$$
\sum_{k=0}^{8-d}\binom4{k-i} A_k\overline{A_{k+d}}=0,\qquad 0\le i\le4-d.
$$
Every $5-d$ columns are independent. Scaling column $k$ by $k!(8-d-k)!/4!$ gives evaluations of the polynomials $(k)_i(8-d-k)_{4-d-i}$ with falling factorials. These form a basis in degree at most $4-d$, by triangular evaluation at $0,\ldots,4-d$ with nonzero diagonal. Evaluation on any $5-d$ distinct points is invertible.

Run **node dicke-eight.cjs**. Among 511 nonempty masks the three tests leave $4,05,16,27,38,048,02468$, writing each mask as its list of occupied weights. For $4$ and $048$ the three middle entries are proportional to $(4,6,4)$, violating log-convexity. For $05$ the entries at one through three, and for $16$ those at two through four, are proportional to $(1,4,6)$. Reflecting the weights handles $38,27$.

For $02468$ call the five amplitudes $a,b,c,d,e$ and make $b,c>0$ by overall and one-site phases. The odd and even blocks are
$$
4\begin{pmatrix}b&c\\c&d\end{pmatrix},\qquad
\begin{pmatrix}a&\sqrt6 b&c\\\sqrt6 b&6c&\sqrt6 d\\c&\sqrt6 d&e\end{pmatrix}.
$$
Orthogonal rows in the first block give $d=-b$. Orthogonality with the middle row in the second gives $a=e=-5c$, making the remaining cross inner product $-10c^2-6b^2$, impossible.

## A separate time-reversal check

Assume symmetry, full separability at four and invariance of the initial ray under $(i\sigma_y)^{\otimes8}$ followed by complex conjugation. Let $a_j$ be the sum of squared expectations of the $3^j$ Pauli products nonidentity at every one of $j$ specified sites, with $a_0=1$. Odd orders vanish since time reversal reverses each Pauli operator. The purity is $2^{-s}\sum_{j=0}^s\binom sj a_j$. Equating complementary sizes three and five gives $5a_4=3+2a_2$. For independent Bloch vectors $n,n'$ drawn from the tensor-power mixture, $a_j=\mathbf E (n\cdot n')^j$ through order four. Thus $a_4\le a_2\le1$, forcing $a_2=1$. All rays lie on one Bloch axis, reducing the rank to at most two.

These tests rule out symmetric strong resistance to three losses on eight qubits. They impose no constraint on general nonsymmetric states.
