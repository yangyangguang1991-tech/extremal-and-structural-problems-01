# Five-site permutation symmetries and strong resistance on eight qubits

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A191

Let a genuinely multipartite entangled pure state of eight qubits have fully separable marginals on all four-site sets. Suppose that in a single choice of local orthonormal bases the vector is invariant under every permutation of some five sites. At least one of its five-site marginals is separable across a fixed nontrivial cut. Consequently such a state cannot be strongly resistant to three losses. No symmetry is required on the other three sites.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## A restriction on the external rank

Local unitary changes preserve the hypotheses. Denote the symmetric set by $A$, any $k$ sites of it by $kA$ and the remaining sites by $B,C,D$. The one-site states have rank two since a pure one-site marginal gives a product cut. Write $W=\operatorname{ran}\rho_{BCD}$ and $t=\dim W$.

The matrix $M$ of per-string amplitudes has six rows indexed by weight in $A$ and eight columns indexed by the external string. Multiplication by positive square roots of binomial coefficients on the rows gives the Schmidt coefficient matrix in normalized weight coordinates. Thus $\operatorname{rank} M=t$.

Transpose the first site of $\rho_{1A+BCD}$ and then transpose the whole matrix. Separability implies positivity. For independent test inputs $x,y\in\mathbb C^8$ write $p=Mx,q=My$. Summing over the four discarded sites gives the quadratic form
$$
\sum_{k=0}^4 w_k\big(|p_k|^2+2\operatorname{Re}(\overline{p_{k+1}}q_k)+|q_{k+1}|^2\big),\qquad w_k=\binom4k.
$$
On the ambient space of twelve components the endpoints $p_0,q_5$ contribute positive squares. Each pair $(p_{k+1},q_k)$ contributes a block with diagonal $w_{k+1},w_{k-1}$ and off-diagonal $w_k$, with out-of-range weights zero. Its determinant is strictly negative by the binomial ratios, including the endpoint cases. The positive and negative indices are seven and five. A nonnegative subspace projects injectively onto the positive eigenspace, so $2t\le7$. The product case $t=1$ is excluded. This adapts the calculation in [companion note PC-ESP-01-A187](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A187/paper.md) to partial symmetry.

The external state is fully separable by partial trace. Its range is spanned by the product vectors in any finite positive product decomposition. Select a basis $p_i=b_i c_i d_i$ from these vectors, suppressing tensor signs. The basis need not be orthogonal and the decomposition may have more than $t$ terms. Write
$$
\psi=\sum_{i=1}^{t}X_i\otimes p_i,\qquad
\Omega_{ij}^{(k)}=\operatorname{tr}_{(5-k)A}|X_i\rangle\langle X_j|.
$$
The $X_i$ are independent symmetric vectors by the Schmidt rank. We use dual bases for coefficient blocks and $[x]=|x\rangle\langle x|$ without a normalization convention.

Every positive-weight vector in an ensemble lies in the range, by testing against the kernel. In particular its exterior factor, if present as a separate product, lies in the exterior marginal range. We will use the fact that the span of two two-site products differing in both rays contains just those two product rays. In the corresponding local bases a diagonal matrix has rank one only when a single diagonal entry is nonzero.

## Rank two and product lines

For $t=2$ the two basis elements differ at every site, since no one-site state is pure. If $b_1\perp b_2$, discarding $B$ and two sites of $A$ gives $\sum_i\|b_i\|^2\Omega_{ii}^{(3)}\otimes[c_i d_i]$, separable across $3A\mid CD$. Otherwise full separability on $2A+CD$ allows only the exterior rays $c_i d_i$. The off-diagonal coefficient block $\langle b_2,b_1\rangle\Omega_{12}^{(2)}$ must vanish. Hence $\rho_{2A+BCD}$ is separable across $2A\mid BCD$.

Now let $t=3$. If two distinct product rays in $W$ agree at two sites, extend them to a product basis. Relabeling and using full one-site rank gives
$$
W=b_0 c_0\otimes\mathbb C^2+\operatorname{span}\{b_1 c_1 d\}
$$
with both local pairs independent. For unit $d$ and an orthogonal unit vector $d^\perp$ expand
$$
\psi=X\otimes b_0c_0d+Y\otimes b_0c_0d^\perp+Z\otimes b_1c_1d.
$$
If $b_0\perp b_1$, discarding $B$ separates $C$ from the rest, also on $3A+CD$. Otherwise full separability on $2A+BC$ gives $\Omega_{XZ}^{(2)}=0$ by the two-ray fact and orthogonality on $D$. In the span of $c_0d,c_0d^\perp,c_1d$, a product with nonzero $c_1d$ coordinate must have its $D$ factor along $d$. Its $c_0d^\perp$ coordinate vanishes. Full separability on $2A+CD$ now gives $\langle b_1,b_0\rangle\Omega_{YZ}^{(2)}=0$. Thus on $2A+BCD$ the two groups with fixed $BC$ factors have no cross terms. Each diagonal group is positive by partial trace of its own projector, giving separability across $BC\mid 2A+D$.

## Rank three without product lines

Every pair of product rays now differs at least twice. For any exterior site $L$ write $p_i=l_i\otimes q_i$ in the appropriate order. The three $q_i$ are independent. They are distinct as rays, and if they lay in a two-dimensional space then two differing at both sites would preclude the third. Two sharing a factor would fix that factor throughout their span, making a site pure.

For any product $\sum_i z_i p_i$ the independence of the $q_i$ forces the $l_i$ with $z_i\ne0$ to be collinear. Applying this at all three sites leaves one nonzero coordinate. Thus the only product rays in $W$ are the basis rays. Full separability on $1A+BCD$ gives
$$
\Omega_{ij}^{(1)}=0\qquad(i\ne j).
$$
Write $H_i^{(s)}=\operatorname{ran}\Omega_{ii}^{(s)}$, the span of contractions of $X_i$ on the other $5-s$ sites. The entries of each cross block are inner products of contractions, so
$$
\Omega_{ij}^{(k)}=0\quad\Longleftrightarrow\quad H_i^{(5-k)}\perp H_j^{(5-k)}.
$$
Three nonzero mutually orthogonal ranges fit inside the five-dimensional symmetric space of four sites. One has dimension one. The corresponding $X_1$ has one-site rank one, hence by symmetry is proportional to a power $u^{\otimes5}$ with $\|u\|=1$.

Each $\Omega_{ii}^{(2)}$ is separable. Indeed contract the four-site marginal on $2A$ and the two exterior sites other than $L$ against the dual vector of $q_i$ on both sides. One gets $\|l_i\|^2\Omega_{ii}^{(2)}$. Even a joint contraction on the two exterior sites multiplies the remaining product projectors in a fully separable decomposition by nonnegative scalars.

### How many second-order cross blocks can survive?

If $\Omega_{ij}^{(2)}\ne0$ for $i\ne j$, we claim that $p_i,p_j$ must be orthogonal at each exterior site separately. Otherwise remove a site $L$ with $\langle l_j,l_i\rangle\ne0$ such that $q_i,q_j$ differ in both rays. Remove the common site if there is one, and any nonorthogonal site otherwise.

The support of the four-site marginal on $2A$ and the two remaining exterior sites lies in
$$
\operatorname{span}\{u^{\otimes2}\otimes q_1\}
+\operatorname{Sym}^2(\mathbb C^2)\otimes\operatorname{span}\{q_2,q_3\}.
$$
Write a product in a fully separable decomposition as $v\otimes\sum_h z_h q_h$. To contribute to the cross block it needs $z_i z_j\ne0$. Then $z_1\ne0$ even for the pair $2,3$, by the two-ray fact on the exterior product. The support inclusion gives $v$ proportional to $u^{\otimes2}$. The whole block $\langle l_j,l_i\rangle\Omega_{ij}^{(2)}$ is therefore a scalar multiple of $[u^{\otimes2}]$. Its one-site trace vanishes by the first-order equation, so the block vanishes, a contradiction.

Each qubit ray has a unique orthogonal ray. Hence among three labels at most one unordered pair can have a nonzero cross block. With none, $2A+BCD$ is separable across $2A\mid BCD$.

### Excluding a single pair

First the isolated label must carry a pure power. If the known power is in the pair, label that pair $1,2$ and use a common basis with $X_1$ proportional to $|0\rangle^{\otimes5}$. The per-string amplitudes $a_j$ of $X_2$ satisfy $a_0=a_1=0$ and $a_2\ne0$ by the first- and second-order cross blocks. The three contractions onto three sites beginning at offsets $j=0,1,2$ have amplitudes $(a_j,\ldots,a_{j+3})$ with first nonzero weights $2,1,0$. They span dimension three. Orthogonality in dimension four leaves $H_3^{(3)}$ of dimension one. Thus $X_3$ is a product on a three versus two cut. In a normalized symmetric product across a cut, the swap of sites on opposite sides has expectation one and also the purity of their common single-site state. It follows that $X_3$ is a power.

Relabel the isolated power as $X_1$ and again choose it along the all-zero string. The vanishing second-order blocks force weights zero through two to be absent in $X_2,X_3$. Their orthogonal four-site ranges lie in the three-dimensional space of symmetric weights two through four. One range has dimension one. Its vector on five sites is a power, necessarily along the all-one string. First-order orthogonality to that power excludes weights four and five in the remaining vector. It must be the weight-three Dicke vector.

With unit amplitude per occupied string its two-site reduction is
$$
[|00\rangle]+3[|01\rangle+|10\rangle]+3[|11\rangle].
$$
Partial transpose gives a principal minor $3-9=-6$ at $00,11$. This contradicts the separate two-site separability proved above and completes the argument.

## Permutations moving at most four sites

In one common choice of local bases take permutations preserving the ray and moving at most four sites each. Connect sites in each nontrivial cycle. A connected component of size at least five suffices for the theorem. Indeed the marginal on the moved sites is supported in the corresponding permutation eigenspace, by contracting the global vector on the fixed sites. Its product decomposition can use only eigenvectors. Each such product has identical local rays throughout a cycle, so all swaps inside the cycle fix it. They therefore fix the entire range and the global vector. Edge transpositions generate the symmetric group on each connected component.

For instance, label the sites by $\mathbb F_2^3$. For $v\ne0$, a nonzero linear functional $f$ with $f(v)=0$ and $c\in\mathbb F_2$, the map $x\mapsto x+(f(x)+c)v$ moves four sites. Given two distinct points, take $v$ to be their difference and choose $c$ to exchange them. Invariance of the ray under the affine group thus suffices. Bases chosen independently for different permutations need not give the common basis required here.
