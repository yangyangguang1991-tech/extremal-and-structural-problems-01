# A nine-qubit state with strong resistance to four losses

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A172

For each $N=9,10,11,12$ we give a symmetric pure qubit state whose five-site marginals are genuinely multipartite entangled and whose four-site marginals are fully separable. The example at nine sites has a direct five-phase decomposition. The other three use two small moment matrices. Together with [Zhang, Han, Shi and Zhang, Appendix A](https://arxiv.org/pdf/2505.06567#page=8) for $N\ge13$, this covers every $N\ge9$ with five survivors.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## Entanglement on symmetric support

Every term of positive weight in a pure-state ensemble belongs to the support, as follows by taking the trace against the orthogonal projection onto its kernel. If a permutation-invariant pure vector is a product across a nontrivial cut, take one site on each side. The two-site marginal is $\sigma\otimes\sigma$ with $\sigma$ the common one-site marginal. The swap has expectation one by symmetry and also expectation $\operatorname{tr}(\sigma^2)$. Thus $\sigma$ is pure and the vector is a tensor power. Consequently any biseparable state supported on the symmetric subspace is a mixture of tensor powers. On this support, failure of full separability implies genuine multipartite entanglement.

## Amplitudes and the four-site test

For $h=N-4$ put
$$
A_0=-\binom h4\sqrt c,\qquad A_4=\sqrt b,\qquad A_8=\sqrt c .
$$
Set all other amplitudes to zero. Give each computational string of weight $j$ amplitude $A_j/\sqrt Z$ with $Z=\binom h4^2c+\binom N4 b+\binom N8 c$. For $r$ survivors the scaled entry between strings of weights $i,j$ is
$$
Q^{(r)}_{ij}=\sum_t\binom{N-r}t A_{i+t} A_{j+t},\qquad q^{(r)}_i=Q^{(r)}_{ii}.
$$
Thus $q_i^{(r)}$ is a scaled per-string value, without the multiplicity of the weight. For four sites the only potentially nonzero cross-weight block, up to transpose, is $Q^{(4)}_{04}=A_4(A_0+\binom h4 A_8)=0$. The following table gives all input parameters and the resulting five-site obstruction.
$$
\begin{array}{c|rrr|l|ccc}
N&b&c&Z&q^{(4)}_0,\ldots,q^{(4)}_4&q^{(5)}_1&q^{(5)}_2&q^{(5)}_3\\\hline
9&1&5&296&130,10,10,10,26&4&6&4\\
10&1&2&750&465,20,17,18,31&10&10&7\\
11&1&1&1720&1260,36,28,28,36&20&16&12\\
12&3&1&6880&5111,176,112,80,73&106&70&42
\end{array}
$$
A tensor-power projection has diagonal entries $|\alpha|^{2(r-i)}|\beta|^{2i}$. Hence for every fully separable symmetric marginal Cauchy-Schwarz gives $q_1 q_3-q_2^2\ge0$. At five sites these differences are $-20,-30,-16,-448$, even without using any cross-weight entries. Thus all five-site marginals are genuinely multipartite entangled, as is the full state since it cannot be a tensor power.

At nine sites the state has amplitudes $-5\sqrt5,1,\sqrt5$ at weights $0,4,8$ before division by $\sqrt{296}$. Put $v_l=(|0\rangle+e^{2\pi i l/5}|1\rangle)/\sqrt2$ and write $[v]$ for the outer product of $v$ with itself. Then
$$
296\rho_4=120[0]^{\otimes4}+16[1]^{\otimes4}
+\frac{160}5\sum_{l=0}^4[v_l]^{\otimes4}.
$$
Indeed the fifth roots of unity cancel cross-weight terms and the last term contributes ten to every within-weight entry.

## A positive moment representation for the other sizes

Write $q_j=q_j^{(4)}$. Form $H=(q_{i+j})_{0\le i,j\le2}$, $B=(q_{i+j+1})_{0\le i,j\le1}$ and $C=(q_{i+j+2})_{0\le i,j\le1}$. The triples consisting of the leading two-by-two minor of $H$, its determinant and the determinant of $B$ are
$$
\begin{array}{c|rrr}
10&7505&89322&71\\
11&33984&270080&224\\
12&541456&8564880&1536
\end{array}
$$
Together with $q_0,q_1>0$ this proves positivity of $H,B$ and their indicated principal submatrix $C$. With inner product matrix $B$, the operator $T=B^{-1}C$ is positive and self-adjoint. Because $Te_0=e_1$, the moments $\langle e_0,T^j e_0\rangle_B$ for $0\le j\le3$ are $q_1,q_2,q_3,q_4$. Let $t_i>0$ be the eigenvalues and $w_i$ the squared norms of the projections of $e_0$. Then $d_i=w_i/t_i$ gives $q_j=\sum_i d_i t_i^j$ for $1\le j\le4$. At zero the missing mass is
$$
q_0-\sum_i d_i=q_0-(q_1,q_2)C^{-1}(q_1,q_2)^{\mathsf T}>0
$$
by the Schur complement of $H$. Add that mass at zero. Each node $t$ with mass $d$ is realized by averaging the unnormalized outer products of $(|0\rangle+\sqrt t\,e^{2\pi i l/5}|1\rangle)^{\otimes4}$ over the five phases and multiplying by $d$. This reconstructs $Z\rho_4$ entry by entry.

## Verification and scope

Run **node verify-87.cjs** for all 126 four-site and all 126 five-site marginals at nine qubits, using arithmetic in $\mathbf Z[\sqrt5]$. Run **python five-survivors.py** for all scaled diagonal entries and minors in the tables. The common local dimension is minimal since dimension one precludes entanglement.

The [symmetric lower bound in PC-ESP-01-A187](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A187/paper.md) explains why fewer than nine sites are impossible under permutation symmetry. The constructions here alone impose no restriction on nonsymmetric states.
