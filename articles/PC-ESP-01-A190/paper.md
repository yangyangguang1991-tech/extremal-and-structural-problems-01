# The partial transpose across general cuts and the Kneser spectrum

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A190

We factor a partial transpose of a symmetric marginal through an operator whose spectrum is determined by disjoint subsets. The factorization bounds both the number and the size of negative eigenvalues. The auxiliary spectrum is independent of the state. The marginal depends on a compression and a congruence, so its spectrum generally differs.

## Statement

Let a permutation-symmetric pure state have $N=r+m$ sites of dimension $d\ge2$. Write $\rho_j$ for its $j$-site marginal. Transpose the first $k$ sites of $\rho_r$, with $1\le k<r$, obtaining $P$. Put $n=m+2k$, $D_j=\binom{j+d-1}{d-1}$ for $j\ge0$, $D_{-1}=0$, and define
$$
h_j=D_jD_{n-j}-D_{j-1}D_{n-j+1},\qquad
b_j=\frac{\binom{m+k-j}{k-j}}{\binom{m+k}k},\qquad 0\le j\le k .
$$
Let $s$ and $\gamma$ be the rank and the least positive eigenvalue of $\rho_{r-k}$, and $\delta=D_k(D_{m+k}-s)$. Write $[z]_+=\max(0,z)$.

On the two symmetric factors there is a factorization $P=Y^\dagger B Y$ with $Y^\dagger Y=I_{D_k}\otimes\rho_{r-k}$. The real symmetric operator $B$ has eigenvalues $(-1)^j b_j$ with multiplicities $h_j$, added when eigenvalues coincide. For odd $t\le k$ at least
$$
\left[\sum_{\substack{1\le j\le t\\ j\ \mathrm{odd}}}h_j-\delta\right]_+
$$
eigenvalues of $P$ are at most $-\gamma b_t$. In particular the negative index is bounded below by
$$
\left[D_k s-\sum_{\substack{0\le j\le k\\ j\ \mathrm{even}}} h_j\right]_+ .
$$
Multiplying this last bound by $\gamma b_t$ for the largest odd $t\le k$ bounds the sum of absolute negative eigenvalues from below.

## Occupation blocks

For a nonnegative occupation vector $a$ put $|a|=\sum_i a_i$, $a!=\prod_i a_i!$ and $C(a)=|a|!/a!$. Set $C(a)=0$ if any coordinate is negative. The normalized occupation vector is the equal positive sum of its $C(a)$ computational strings divided by $\sqrt{C(a)}$. Let $A_z$ be the amplitude per string in the full state. The normalization reads $\sum_z C(z)|A_z|^2=1$.

Use $|a|=|b|=k$, $|u|=|v|=r-k$ and $|c|=m$. The normalized occupation bases are real, so transposing in the first system preserves the two symmetric spaces and leaves zero on their orthogonal complement. Directly,
$$
P_{au,bv}=\sqrt{C(a)C(b)C(u)C(v)}
\sum_c C(c) A_{b+u+c}\overline{A_{a+v+c}} .
$$
For $|z|=m+k$ define
$$
(Yx)_{a,z}=\sqrt{C(z)}\sum_u\sqrt{C(u)}\,\overline{A_{z+u}}x_{a,u}.
$$
Summing over $z$ gives the stated $Y^\dagger Y$. Group these coordinates by $\eta=a+z$, so $|\eta|=n$. In the block indexed by $\eta$, take $a,b\le\eta$ componentwise and set
$$
B^\eta_{ab}=\frac{C(\eta-a-b)\sqrt{C(a)C(b)}}{\sqrt{C(\eta-a)C(\eta-b)}} .
$$
Substitution with $c=\eta-a-b$ recovers each summand of $P$.

## Why the Kneser spectrum enters

Color $n$ labeled points with color counts $\eta$. Let $K$ be the matrix on $k$-subsets whose entries indicate disjointness. Permutations within each color form a group $\Gamma$. Its orbits have occupancies $a$ and sizes $u_a=\prod_i\binom{\eta_i}{a_i}$. The number of ordered disjoint pairs from orbits $a,b$ is $\eta!/(a!b!(\eta-a-b)!)$ when the remaining occupancy is nonnegative and zero otherwise. Divide by $\sqrt{u_a u_b}$ to use normalized orbit indicators and then by the row sum $\binom{m+k}k$. This gives exactly $B^\eta$, the restriction of normalized $K$ to the invariant subspace.

The ordinary Kneser eigenvalues are classical. See Godsil and Royle, *Algebraic Graph Theory*, Section 9.4. Here we prove the spectral calculation including the effect of taking invariants. On $k$-sets put $f_J(S)=\mathbf1_{\{J\subseteq S\}}$. Let $W_j$ be the span for $|J|=j$ and $W_{-1}=0$. Summing over one-element extensions gives the inclusion $W_{j-1}\subset W_j$. The map from the space on $j$-sets sending a basis vector to $f_J$ is injective. Indeed let $U_l$ take an $l$-set to the sum of its immediate supersets. Counting common neighbors gives
$$
U_l^\dagger U_l-U_{l-1}U_{l-1}^\dagger=(n-2l)I.
$$
The second term is zero at $l=0$. Off-diagonal contributions cancel because distinct sets differing by one element have one common upper and one common lower neighbor, and all others have neither. Thus $U_l$ is injective for $l<k\le n/2$. Compose the up maps and divide by $(k-j)!$ to obtain the required equivariant injection.

By counting disjoint extensions and using inclusion-exclusion,
$$
Kf_J=\binom{n-k-j}{k-j}\sum_{L\subseteq J}(-1)^{|L|} f_L.
$$
Self-adjointness makes $W_j\ominus W_{j-1}$ an eigenspace with scalar $(-1)^j\binom{n-k-j}{k-j}$. Its invariant dimension equals $H_j(\eta)-H_{j-1}(\eta)$, where $H_j$ counts feasible $j$-set occupancies, $H_{-1}=0$. Indeed invariant functions on $j$-sets are constant on the color orbits and the injection is equivariant. Even for repeated eigenvalues these layers give an orthogonal decomposition. A choice of $\eta$ and a feasible occupancy $e$ of size $j$ amounts to choosing the vectors $e,\eta-e$ independently at sizes $j,n-j$. Hence $\sum_\eta H_j(\eta)=D_jD_{n-j}$. Differences give $h_j$, and normalization gives $b_j$.

## Compression and applications

The image of $Y$ has codimension $\delta$. Intersect it with the sum of odd layers through $t$. The dimension drops by at most $\delta$. On this intersection the quadratic form of $B$ is at most $-b_t$ times squared norm since $b_j$ is nonincreasing. Pull back through $Y$ on $(\ker Y)^\perp$, where $\|Yx\|^2\ge\gamma\|x\|^2$. The min-max principle gives the stated threshold. Taking the largest odd layer proves the negative-index estimate since $\sum_j h_j=D_kD_{m+k}$. Restricting first to eigenvalues of $Y^\dagger Y$ at least $\lambda>0$ gives the same formula with $\gamma$ replaced by $\lambda$ and $s$ by the number of eigenvalues of $\rho_{r-k}$ at least $\lambda$.

For $k=1$ at least $[ds-D_{m+2}]_+$ eigenvalues are at most $-\gamma/(m+1)$. When $m=r$ and $\rho_{r-1}$ has full symmetric rank, PPT requires $dD_{r-1}\le D_{r+2}$. For qubits at $r\ge4$ there are at least $r-3$ negative eigenvalues. The [one-site analysis in PC-ESP-01-A187](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A187/paper.md) treats deficient rank.

For qubits $h_j=m+2k+1-2j$. If $k$ is odd and $\rho_{r-k}$ has full symmetric rank, summing the even layers gives the lower bound $[(k+1)(2r-3k-m)/2]_+$. At $r=9,m=6,k=3$ this gives at least six eigenvalues at most $-\gamma/84$.

One can retain an ancillary system $\mathcal A$ and trace out another system $\mathcal C$ of dimension $c$. Add retained labels to $u,v$ and sum over the common discarded label in the amplitude product. Then $B$ becomes $B\otimes I_c$, the multiplicities become $ch_j$, and the second factor of $Y^\dagger Y$ becomes $\rho_{r-k,\mathcal A}$. The codimension is $D_k(cD_{m+k}-\operatorname{rank}\rho_{r-k,\mathcal A})$. Here $k=r$ is allowed. With one retained qubit, four lost qubits and all ancillary systems retained, PPT forces $2\operatorname{rank}\rho_{\mathcal A}\le7$.

## Finite verification

Run **node verify-117.cjs**. For $2\le d\le4$, $0\le m\le4$ and $1\le k\le3$, the integer orbit matrix with entries $\prod_i\binom{\eta_i-a_i}{b_i}$ counts disjoint neighbors from a fixed vertex. It is diagonally similar to the unnormalized restriction on normalized orbit indicators. The check recomputes row sums and layer dimensions and verifies 9,240 traces of powers across 2,100 blocks. This checks the finite indexing. The general argument uses the equivariant filtration and min-max principle. See [Zhang and coauthors](https://arxiv.org/abs/2505.06567) for the loss setting. A zero lower bound does not imply PPT or separability.
