# A weighted zero-sum triple bound from six projections

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A044

**Result.** Dropping any two of eight rank constraints on an affine cube leads to four bounds from weighted zero-sum triples. This is an analytic lemma for estimating mixed Pauli moments. The finite matrix checks below are diagnostics.

## Common setting and earlier work

[Open Quantum Problems E27](https://openquantumproblems.com/p/E27) asks whether nonincreasing Schmidt amplitudes paired in the computational basis minimize the second stabilizer entropy on a local unitary orbit. We use the four-copy representation of [Piotr Sierant, Appendix A](https://arxiv.org/pdf/2609.13106#page=20) and the affine counting approach of [Donahue](https://github.com/0thernes/nonlocal-magic-spectral-frontier). Our bound concerns the approximation problem. A ratio greater than one in an upper estimate supplies no example of strict improvement. The related bounds obtained from the same expansion should be compared on a single scale.

[Nie, Theorem 1.1](https://github.com/GhoulRabbit/schmidt-ordering-one-bit/blob/284f78d364387c9c07a0856637855abe99e6cb96/paper.pdf) gives the factor $160/81$ at order two. His Lemma 4.1 retains five projections. The six retained positions here lead to a weighted three-variable count. The comparison with initial intervals is also related to his Lemma 3.1.

Let the registers have dimensions $d_A,d_B$ that are powers of two and need not agree. Put $D=d_A d_B$. Choose a Hermitian representative for each Pauli class modulo phase. For a unit vector $\psi$ set
$$
\pi(\psi)=D^{-1}\sum_R|\langle\psi|R|\psi\rangle|^4,\qquad M_2(\psi)=-\log_2\pi(\psi).
$$
The amplitudes $\mu_0\ge\cdots\ge\mu_{m-1}\ge0$ have sum of squares one, where $m=\min(d_A,d_B)$. Write $\mu_m=0$. Let $\pi_*$ denote the largest purity over Schmidt frames and $\pi_{\rm CB}$ the value for matching computational labels in the indicated order. The entropy loss is $\log_2(\pi_*/\pi_{\rm CB})$.

## Expansion into eight ranks

For orthonormal frames on the two sides put $X_r=\sum_{j<r}|u_j\rangle|v_j\rangle$ and $\delta_r=\mu_{r-1}-\mu_r$. Then $\psi=\sum_{r=1}^m\delta_r X_r$. Each Pauli expectation is real. Expanding its fourth power gives terms with nonnegative weights $\prod_{i=1}^4\delta_{r_i}\delta_{s_i}$ and coefficients
$$
K=D^{-1}\sum_R\prod_{i=1}^4\langle X_{r_i}|R|X_{s_i}\rangle .
$$
An individual $K$ can be complex. Write $N$ for its computational-basis value. A coefficient bound $|K|\le C_*N$ implies $\pi_*\le C_*\pi_{\rm CB}$ by the triangle inequality.

For local dimension $q$ write labels as binary strings with addition by bitwise exclusive or, denoted by $\oplus$. Introduce
$$
|\Gamma_q\rangle=\sum_{x,y,u,v}
|x,x\oplus u,x\oplus v,x\oplus u\oplus v,y,y\oplus u,y\oplus v,y\oplus u\oplus v\rangle.
$$
Viewed as a matrix with the first four positions as rows, this tensor is $qW_q=q^{-1}\sum_T T^{\otimes4}$. Indeed a Pauli translates all four labels by the same string, while averaging the signs forces their sum to vanish. The fourth tensor power removes the phase. Equivalently the eight labels run over every affine map from $\mathbb F_2^3$ to the binary label space. Invertible affine changes of the domain permute its summands.

At each position take the orthogonal projection onto the first indicated number of frame vectors, using conjugate vectors at the last four positions. For one register put
$$
\mathcal L=\langle\Gamma_q|\bigotimes_{j=1}^8P_j|\Gamma_q\rangle .
$$
Expanding the Schmidt sums expresses $K$ as a sum over the same eight frame indices on both registers. The two local matrix factors are entries of $qW_q$ in their respective frames, since the product of the two local scales is $D$. The local sums of squared absolute entries are precisely $\mathcal L_A,\mathcal L_B$. Thus $|K|^2\le\mathcal L_A\mathcal L_B$. In computational frames both factors are zero or one, so $N$ counts the affine maps with the eight labels strictly below their respective ranks. Padding common indices by leading zeros works also for unequal dimensions.

Replacing any projections by identities can only increase $\mathcal L$. Retain four affinely independent positions. Their complement is also independent, because dependence of four distinct points in this cube is equivalent to their sum being zero and the entire cube sums to zero. The four complementary labels determine the map, and the four retained labels also range freely. Tracing out the complement therefore gives the identity on the retained positions. Hence $|K|$ is bounded by the product of the four retained ranks.

Choose an affine basis greedily by scanning the positions in order of increasing rank and adding a position whenever it increases the affine span. Denote its ranks by $r=(a,b,c,d)$ in order and put $B=abcd$. In its four independent label coordinates the eight forms have masks
$$
1,2,4,7,8,11,13,14,\qquad v=(a,b,c,e,d,f,g,h).
$$
A mask selects the coordinates in its binary expansion and takes their exclusive or. The other positions are triple sums. Any skipped position was spanned by earlier choices, so $e\ge c$ and $f,g,h\ge d$. The change of coordinates preserves the count $N(v)$ and gives $|K|\le B$. No invariance of a fixed mixed matrix element under arbitrary permutations is needed.

## Six projections and three pairs

In a local contraction replace two projections by identities. Pair the six remaining positions along the difference of the deleted points. For each pair send one rank to a triple $X$ and the other to $Y$, independently. Let $P$ be a power of two and put
$$
D_P(a,b,c)=P+\frac{(a-P)(b-P)(c-P)}{P^2},\qquad
F_P(a,b,c)=abcD_P(a,b,c)
$$
when all three ranks belong to $[P,2P]$. For an arbitrary triple one may instead use $D_P(a,b,c)=\min(a,b,c)$. We claim
$$
\mathcal L^2\le F_P(X)F_P(Y).
$$
This holds for each of the four groupings up to exchange. If $q=P$ and the interval formula is needed, first embed every original projection by tensoring with a fixed computational zero projector. The tensor factors into those for dimensions $q$ and two after grouping corresponding bits. The all-zero coefficient is one, so the contraction is unchanged. We can now replace two projections by identities in the enlarged space.

By affine relabeling take the deleted positions to be the first and fifth. Write $A_i$ for the three retained row projections and $B_i$ for the transposes of the three retained column projections, which are still orthogonal projections. In the matrix representation of the tensor, the trace on the dropped pair gives $q\delta_{R,S}$ on expanding the two Pauli sums, as in the derivation in [Sierant, Appendix A](https://arxiv.org/pdf/2609.13106#page=19). Thus
$$
\mathcal L\le q^{-1}\sum_R\prod_{i=1}^3\operatorname{Tr}(A_i R B_i R).
$$
Set $h_U(T)=\operatorname{Tr}(UT)$ and let $[R,T]$ be the anticommutation bit. Each trace is $q^{-1}\sum_T(-1)^{[R,T]}h_{A_i}(T)h_{B_i}(T)$. Character orthogonality on the binary group of phase-free labels gives
$$
\mathcal L\le q^{-2}\sum_{T_1+T_2+T_3=0}\prod_{i=1}^3 h_{A_i}(T_i)h_{B_i}(T_i).
$$
The labels add in the binary group, independently of operator phases. Each pair shares its argument $T_i$, so Cauchy-Schwarz permits independent choices of which factor enters which group. The chosen legs need not form one plane. It suffices for one group of projections $U_i$ with ranks $x_i$ to prove
$$
q^{-2}\sum_{T_1+T_2+T_3=0}\prod_{i=1}^3 h_{U_i}(T_i)^2\le F_P(x_1,x_2,x_3).
$$
The functions $f_i=h_{U_i}^2/x_i^2$ take values in $[0,1]$ and have masses $m_i=q/x_i$ by Pauli orthogonality. Replacing any one $f_i$ by one leaves two free summations. Taking the best of the three bounds gives the minimum-rank alternative.

## Rearrangement with fractional masses

Among three functions on a binary vector group with values in $[0,1]$ and prescribed masses, the zero-sum triple expression is maximized by filling initial intervals in binary integer order, allowing one last fractional value. To prove this start at a maximum and replace one function at a time by an extreme point without decreasing the objective, which is separately linear. Each extreme point has at most one fractional value, since two could be perturbed in opposite directions. It is a convex combination of indicators of two nested sets whose sizes are the floor and ceiling of its mass. Expand the three combinations. By [Huczynska, Rakhmonov and Yip, Theorem 1.5](https://arxiv.org/pdf/2609.07855#page=3), each indicator triple can be replaced by initial intervals of the same sizes. Recombination proves the assertion, including integral masses.

Suppose $P\le x_i\le2P$ with $q\ge2P$. Set $s=q/(2P)$, a power of two. The masses lie in $[s,2s]$. Each fractional prefix equals one on a subgroup of size $s$ and has remaining mass $m_i-s$ on the other coset inside the subgroup of size $2s$. A zero-sum triple has either zero or two entries in that other coset. The first case contributes $s^2$. In the second case the two entries determine the third, of weight one. Thus the maximum is
$$
s^2+\sum_{i<j}(m_i-s)(m_j-s).
$$
Multiplying by $(x_1x_2x_3)^2/q^2$ gives
$$
\frac{(x_1x_2x_3)^2}{4P^2}
\left(1+\sum_{i<j}\frac{(2P-x_i)(2P-x_j)}{x_i x_j}\right)
=x_1x_2x_3\left(P+\frac{\prod_i(x_i-P)}{P^2}\right),
$$
as required. A fractional prefix in this relaxation need not come from an actual projection.

## Unequal basis ranks

Write $r=(a,b,c,d)$ and $t=(h,g,f,e)$, so the position of rank $t_i$ is opposite that of rank $r_i$, with masks differing by 15. Keep the basis and two other positions $t_i,t_j$, deleting $t_k,t_\ell$ with all four indices distinct. The three pairs are $(r_i,t_j),(r_j,t_i),(r_k,r_\ell)$. Using the same grouping on both registers gives
$$
(|K|/B)^2\le t_i t_jD_P(X)D_P(Y)/B . \tag{3}
$$
When $r_1<P$ and every other retained rank is in $[P,2P]$, use the minimum-rank alternative for the triple containing $r_1$. This cancels $r_1$ in the denominator and gives exactly the value obtained by replacing that rank by $P$. In the common interval $D_P$ increases weakly in each coordinate, while $D_P(a,b,c)/a=w+(P/a)(1-w)$ with $w=(b-P)(c-P)/P^2\in[0,1]$ is nonincreasing in $a$. Thus the right side of (3) is bounded above by taking lower endpoints for basis ranks and upper endpoints for the two others. It is invariant under common scaling of ranks and $P$.

For equal ranks $r$ the bound reads $|K|/r^4\le(r/P)^2-3r/P+3$. In unequal ranks its usefulness is that the two discarded positions are unconstrained.

## Reproduction

The supplied Gaussian-integer computation compares a direct rotation of the tensor with the Pauli zero-sum calculation for three complex unitary frames with common denominator three. A column transpose matters. In particular, transposition reverses the sign on strings containing an odd number of Pauli $Y$ factors. The comparison retains this sign before applying the norm bound. The recorded checks cover $231168$ six-projection identities, $924672$ choices of pair assignments and $44$ diagonal Cauchy-Schwarz tests. This sample checks signs and conventions. The proof uses the group rearrangement and applies beyond those samples.
