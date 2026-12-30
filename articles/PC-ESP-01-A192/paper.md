# Sparse supports, half-size marginals and antipodal rectangles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A192

For a pure state on $2s$ qubits with $s\ge4$, support distance at least $s$ in one local product basis and positive partial transposes on every half imply that all half-size marginals are diagonal in that basis. At distance exactly $s$ the support is an antipodal rectangle. At larger distances a direct counting bound applies. Neither ordinary nor strong resistance to $s-1$ losses is possible. For eight sites at least 48 of the 56 five-site marginals are fully separable and at most six can be genuinely multipartite entangled.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

Full separability on each half implies the positivity assumption because transposition of any subset preserves positivity of every product projector. No linearity, equal magnitudes or symmetry of the support are assumed.

## A bound on the support

Let $|\psi\rangle=\sum_{x\in C}a_x|x\rangle$ in a local product orthonormal basis, with every listed amplitude nonzero. Assume $2s$ sites, $s\ge4$, minimum distance at least $s$, and positivity under every partial transpose of every $s$-site marginal. Put $M=|C|$. The real unit vectors $v_x$ with entries $(-1)^{x_i}/\sqrt{2s}$ have Gram matrix $G$ of rank at most $2s$ and off-diagonal entries $1-d(x,y)/s\in[-1,0]$. By Cauchy-Schwarz on the eigenvalues and nonnegativity of the squared norm of the vector sum,
$$
\frac{M^2}{2s}\le\operatorname{tr}(G^2)
\le M-\sum_{x\ne y}G_{xy}\le2M .
$$
Thus $M\le4s$. At equality the sum vanishes and every off-diagonal entry is zero or $-1$. Taking the inner product with each vector gives exactly one antipode. Hence the support contains the bitwise complement $\bar x$ of each word $x$.

## Diagonality at half size

Retain a set $S$ of $s$ sites. Set missing amplitudes to zero and write the retained coordinates first. An off-diagonal entry
$$
(\rho_S)_{u,v}=\sum_y a_{uy}\overline{a_{vy}}
$$
can be nonzero only for $v=\bar u$, by the distance assumption. Transposing an arbitrary subset of $S$ moves this entry to the pair obtained by flipping both endpoints on this subset. It leaves the diagonal unchanged. A nonzero entry in a positive semidefinite matrix requires both corresponding diagonal entries to be positive. Including the empty and full transposes, every one of the $2^s$ projections on $S$ must therefore occur.

For $s\ge5$ this contradicts $2^s>4s$. For $s=4$ it forces $M=16$ and each projection occurs once. But a contributing pair $uy,\bar u y$ also brings $u\bar y$ by antipodal closure. This repeats a projection. All half-size marginals are therefore diagonal.

## The rectangle and its phase constraint

Suppose two words differ on exactly $s$ sites. Write them as $x=uy,z=\bar u y$ on that split. Cancellation of their nonzero contribution requires another $y'$ with $uy',\bar u y'\in C$. The distance between $uy$ and $uy'$ forces $y'=\bar y$, uniquely. Thus both antipodes occur. Multiplying the cancellation equation by $a_z a_{\bar x}$ gives
$$
(a_xa_{\bar x})|a_z|^2+(a_z a_{\bar z})|a_{\bar x}|^2=0 .
$$
The products of amplitudes in the two antipodal pairs have opposite phases.

Any fifth word has distances at least $s$ from $x$ and $\bar x$ with sum $2s$, so both equal $s$. The same holds for $z,\bar z$. Its antipode must then be present too, and three nonzero complex numbers would have pairwise opposite phases. Thus up to bit flips and permutations the support consists exactly of
$$
0^s0^s,\quad 0^s1^s,\quad 1^s0^s,\quad 1^s1^s .
$$
Retaining $s+1$ sites while omitting some site in both groups removes every coherence. If one whole group is retained, the single site from the other group is classical because some other copy of its label has been traced out. The marginal is separable across that single-site cut. There are only $2s$ choices of the latter kind.

## Larger distances

If every distance is at least $s+1$, the same vector-sum argument gives
$$
0\le\left\|\sum_x v_x\right\|^2\le M-M(M-1)/s .
$$
Hence $M\le s+1$. Each nondiagonal marginal of size $s+1$ requires a word pair differing on exactly that set. There are at most $\binom{M}{2}$ such sets. For even $s$, appending a parity bit raises the minimum distance to at least $s+2$. With length $2s+1$, off-diagonal inner products are at most $-3/(2s+1)$, giving the sharper $M\le1+(2s+1)/3$.

In both cases at least one marginal of size $s+1$ is diagonal and hence fully separable, since
$$
\binom{2s}{s+1}=\binom{2s}{s-1}\ge\binom{2s}{2}>
\max\left\{2s,\binom{s+1}{2}\right\}.
$$
At $s=4$ the larger-distance case has $M\le4$ and at most six nondiagonal marginals. The rectangle case has at most eight, none genuinely multipartite entangled.
