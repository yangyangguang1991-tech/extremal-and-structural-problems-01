# Resistance to three and four losses from Mobius ladder graph states

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A175

Add the opposite-vertex matching to a cycle on $n=2h$ vertices. For $h=4,5$ the resulting Mobius ladder graph states are ordinarily resistant to $h-1$ losses. Every marginal on $h+1$ sites is entangled, yet every such marginal is separable across at least one cut. We count those cuts, including the cases where anticommutation occurs at every retained site.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## Stabilizers and cuts

Consider a pure stabilizer state of $n$ qubits. For retained sites $S$, $|S|=s$, let $V$ be the binary space of stabilizers supported in $S$, of dimension $r$. Multiplication corresponds to addition. Taking the partial trace of the group average gives
$$
\rho_S=2^{-s}\sum_{v\in V}g(v)|_S,\qquad \operatorname{rank}\rho_S=2^{s-r}.
$$
The signs are those in the original stabilizer group. Dividing the sum by $2^r$ instead gives the projector onto the simultaneous positive eigenspace, with only the identity contributing to its trace.

Let $a_i,b_i\in V^*$ be the local Pauli labels, so the factor at $i$ is $X^{a_i(v)}Z^{b_i(v)}$ up to phase. Define
$$
W_i=\operatorname{span}(a_i,b_i),\qquad
\beta_i(u,v)=a_i(u)b_i(v)+b_i(u)a_i(v).
$$
The value one records local anticommutation. Global commutation gives $\sum_{i\in S}\beta_i=0$.

For any nonempty proper $J\subset S$, the relation $\sum_{i\in J}\beta_i=0$ means that the restricted strings commute on each side. Choosing simultaneous eigenbases on the two sides makes the marginal diagonal in a product basis across this cut. Otherwise two restrictions anticommute on one side. A product vector across this cut in the support would require its factor there to be their common eigenvector, which is impossible. Every positive term of any pure ensemble belongs to the support. Thus the marginal is genuinely multipartite entangled exactly when the all-sites relation is the only nonzero binary relation. It is fully separable exactly when every local form vanishes, by the same argument on individual sites. This uses the stabilizer subspace test of [Baccari and coauthors, Supplementary Fact 1](https://arxiv.org/pdf/2003.02285#page=6).

## Applying the test to the ladder

Number vertices modulo $2h$. The graph has neighbors $i-1,i+1,i+h$ at $i$. With binary adjacency matrix $A$, take commuting generators
$$
K_i=X_i Z_{i-1}Z_{i+1}Z_{i+h}.
$$
The product selected by a binary mask $x$ has labels $(x,Ax)$, which identify it uniquely. Only the identity has nonzero trace, so the group average is a rank-one projector. The full state is genuinely multipartite entangled since each cut crosses an edge whose endpoint generators anticommute on each side.

For $S$ retained, take
$$
V_S=\{x:\operatorname{supp}(x)\cup\operatorname{supp}(Ax)\subseteq S\},\qquad
B(x,y)=x\odot Ay+y\odot Ax
$$
over the binary field, with coordinatewise multiplication. Write $D$ for the union of supports of $B(x,y)$ over $V_S$. A cut side $J$ gives separability precisely when its indicator has even dot product with every such mask. Count nonempty proper sides and divide by two for complementary choices. Denote the resulting number of unordered cuts by $c$. The stronger test is needed when $D=S$.

## Exact counts

$$
\begin{array}{r|rrrr|r}
n&|S|&\dim V_S&|D|&c&\text{subsets}\\\hline
8&4&0&0&7&28\\
8&4&1&0&7&42\\
8&5&2&2&7&56\\
10&5&0&0&15&72\\
10&5&1&0&15&180\\
10&6&2&2&15&180\\
10&6&3&6&7&30
\end{array}
$$
Run **python ladder.py** with Python 3.10 or later. The program enumerates all binary masks on eight and ten vertices, computing $Ax$ by three cyclic shifts and exclusive-or. For each of the 126 and 462 retained subsets of the two target sizes it filters the masks by support, forms every pairwise anticommutation mask and tests every proper nonempty submask of $S$. There is no sampling or graph-isomorphism assumption.

At $h$ sites every local form vanishes. At $h+1$ sites at least one local form is nonzero and $c>0$ in every row of the table. In particular even the thirty six-site subsets with all six sites active admit seven separating cuts each. This proves the ordinary minimum local dimension is two in both examples and shows why these states fail the strong requirement.

## Scope

[Han, Zhang and Zhang](https://arxiv.org/pdf/2606.08561#page=7) study cycle graph states. The matching adds a third neighbor at every vertex, so their obstruction for simple cycles does not apply to this family. [Zhang and coauthors, Table III](https://arxiv.org/pdf/2505.06567#page=7) and [Quinta and Andre](https://arxiv.org/pdf/2610.33160#page=7) give the dimension context. These counts concern the specified graph states alone.
