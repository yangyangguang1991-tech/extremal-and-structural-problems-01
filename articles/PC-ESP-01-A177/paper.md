# Six surviving qubits and restrictions on symmetric pure states

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A177

For every $N\ge12$ there is a symmetric pure state of $N$ qubits whose six-site marginals are genuinely multipartite entangled and whose five-site marginals are fully separable. Twelve is the smallest possible size among symmetric pure qubit states with at least one loss. We prove necessity by a partial-transpose argument and give separate exact constructions at small and large sizes.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## Entanglement on symmetric support

Every term of positive weight in a pure-state ensemble belongs to the support, as follows by taking the trace against the orthogonal projection onto its kernel. If a permutation-invariant pure vector is a product across a nontrivial cut, take one site on each side. The two-site marginal is $\sigma\otimes\sigma$ with $\sigma$ the common one-site marginal. The swap has expectation one by symmetry and also expectation $\operatorname{tr}(\sigma^2)$. Thus $\sigma$ is pure and the vector is a tensor power. Consequently any biseparable state supported on the symmetric subspace is a mixture of tensor powers. On this support, failure of full separability implies genuine multipartite entanglement.

## A restriction in arbitrary local dimension

Suppose a symmetric pure state has a fully separable marginal on $t$ sites with $N/2<t<N$. Put $b=N-t$. Merge duplicate rays in a tensor-power decomposition with weights $p_i>0$ and unit factors $v_i$. Symmetry gives the corresponding decomposition on $b$ sites by further partial trace. Complementary purities are equal, so
$$
\sum_{i,j}p_ip_j\left(|\langle v_i,v_j\rangle|^{2b}-|\langle v_i,v_j\rangle|^{2t}\right)=0 .
$$
Each term is nonnegative, hence distinct rays are orthogonal. The full vector lies in the span of $v_i^{\otimes t}\otimes v_j^{\otimes b}$. When $i\ne j$, exchanging sites across the cut sends this basis vector to a vector orthogonal to that span, since $t\ge2$. The exchanged vectors remain orthonormal, so symmetry forces all such coefficients to vanish. A superposition of orthogonal tensor powers is fully separable after a single loss. With $t=N-m-1$ and $m\ge1$ we conclude $N\le2m+2$. For qubits the next argument gives a sharper restriction.

## A bound from the partial transpose

Write $\rho_r$ for the marginal on $r$ sites of a symmetric pure state on $N$ sites of dimension $d$, with $2\le r<N$. Let $\Gamma$ transpose just the first retained site. Put $m=N-r$ in this calculation and let $n_-$ count strictly negative eigenvalues with multiplicity. We claim
$$
n_-(\rho_r^\Gamma)\ge d\,\operatorname{rank}\rho_{r-1}-\binom{m+d+1}{d-1}.
$$
For an occupation vector $\lambda$ with nonnegative entries summing to $m$, put $w_\lambda=m!/\prod_i\lambda_i!$, zero for a negative entry. Let $A_\mu$ be the amplitude per computational string of occupation $\mu$, and $e_i$ the $i$th coordinate vector.

Take an ordinary full transpose after $\Gamma$, which preserves eigenvalues. On the space of the first site times the symmetric subspace of the other $r-1$ sites, remove the positive square roots of the occupation multiplicities by congruence. The remaining orthogonal complement contributes only zeros. For variables $a_{i,\nu}$, direct summation over discarded strings gives
$$
p_{i,\gamma}=\sum_{|\nu|=r-1}a_{i,\nu} A_{\gamma+\nu},\qquad
Q=\sum_{\substack{|\lambda|=m\\1\le i,j\le d}}
w_\lambda\overline{p_{i,\lambda+e_j}}\,p_{j,\lambda+e_i}.
$$
The interchange of $i,j$ inside the occupations comes from the partial transpose. Each copy of the matrix $(A_{\gamma+\nu})$ differs from the Schmidt coefficient matrix only by invertible diagonal scalings. Hence the image of $a\mapsto p$ has dimension $d\,\operatorname{rank}\rho_{r-1}$.

Temporarily free the variables $p$. Group $p_{i,\gamma}$ by $\eta=\gamma+e_i$ of size $m+2$. Each block on coordinates with $\eta_i>0$ is
$$
(w_{\eta-e_i-e_j})_{ij}=\frac{m!}{\prod_i\eta_i!}
\bigl(\eta\eta^{\mathsf T}-\operatorname{diag}\eta\bigr).
$$
Divide rows and columns by $\sqrt{\eta_i}$ and discard the positive scalar. The result $vv^{\mathsf T}-I$, with $v_i=\sqrt{\eta_i}$, has one positive and all other eigenvalues negative, since $\|v\|^2=m+2$. Thus the negative subspace has codimension exactly the number of blocks. Its intersection with the image loses at most this codimension. Lift the intersection along a linear right inverse on the image to obtain the asserted lower bound.

## Rigidity for symmetric qubits

Suppose $d=2$, $N\le3r-4$ and $\rho_r^\Gamma$ is positive semidefinite (PPT). Full symmetric rank $r$ of $\rho_{r-1}$ would give at least $3r-N-3>0$ negative eigenvalues. Let $s$ be the first positive index with $\operatorname{rank}\rho_s<s+1$. A pure single site gives a tensor power at once. Otherwise $2\le s\le r-1$, and
$$
\operatorname{rank}\rho_{s-1}=s,\qquad h=\operatorname{rank}\rho_s\le s,\qquad
\rho_s^\Gamma\succeq0.
$$
The last property survives tracing out sites other than the first.

The low-rank PPT step is related to the separability theorem of [Kraus and coauthors](https://arxiv.org/abs/quant-ph/9912010) and to [Augusiak and coauthors on symmetric PPT states](https://arxiv.org/abs/1206.3088). We give the argument for this case. On the first qubit times the symmetric space of $s-1$ sites write
$$
\rho_s=\begin{pmatrix}F^\dagger F&F^\dagger G\\G^\dagger F&G^\dagger G\end{pmatrix},
\qquad F,G\colon\mathbf C^s\longrightarrow\mathbf C^h .
$$
Choose an orthonormal basis at the first site making $F$ of maximum rank among all linear combinations of the two maps. Then $G\ker F\subseteq\operatorname{ran}F$. Indeed if $Fz=0$ and $Gz$ were outside that range, adjoining $(F+\epsilon G)z=\epsilon Gz$ to perturbed images of a basis of the range would increase rank for small nonzero $\epsilon$. The PPT block inequality gives
$$
|\langle Ga,Fb\rangle|\le\|Fa\|\,\|Gb\|.
$$
It implies $G\ker F\perp\operatorname{ran}F$, so $G\ker F=0$. As $F^\dagger F+G^\dagger G$ is invertible, $F$ is injective, $h=s$ and $F$ is invertible.

Set $U=GF^{-1}$. Taking the supremum over unit $x$ in $|\langle Ux,y\rangle|\le\|x\|\,\|Uy\|$ gives $\|U^\dagger y\|\le\|Uy\|$. The positive semidefinite difference $U^\dagger U-UU^\dagger$ has trace zero. Thus $U$ has an orthonormal eigenbasis $v_j$ with eigenvalues $\lambda_j$. Using $[v]=|v\rangle\langle v|$, substitution yields
$$
\rho_s=\sum_j [\,|0\rangle+\overline{\lambda_j}|1\rangle\,]\otimes[F^\dagger v_j].
$$
Return to the common physical basis. Each summand is a product across the cut in the symmetric support, hence a tensor power. Combining equal rays gives $\rho_s=\sum_{j=1}^t p_j[u_j^{\otimes s}]$ with $t\le s$ and all weights positive.

The $(s-1)$st powers of these distinct rays are linearly independent by the Vandermonde determinant after choosing a common basis with all first components nonzero. The same holds at degree $s$. Write the full state as $\sum_j u_j^{\otimes s}\otimes w_j$. Antisymmetrizing the first site with any outside site gives zero. Independence on the remaining $s-1$ sites forces each term to vanish under this projection separately. Thus $w_j=c_j u_j^{\otimes(N-s)}$. Compare matrix elements using the dual basis on the span of the $s$th powers. We obtain $|c_j|^2=p_j$ and
$$
c_i\overline{c_j}\langle u_j,u_i\rangle^{N-s}=0\quad(i\ne j).
$$
The rays are pairwise orthogonal. In a common basis the state has form $\alpha|0\rangle^{\otimes N}+\beta|1\rangle^{\otimes N}$, allowing a zero coefficient. Conversely every proper marginal of this form is fully separable. This proves the rigidity statement.

With $r=5$, separability implies PPT and $N\le11$ would force the rigid form. This is incompatible with entanglement after $N-6\ge1$ losses.

## A test for six survivors

Let $A_j$ denote the real amplitude assigned to each string of weight $j$ before normalization. Put $Z=\sum_j\binom Nj A_j^2$. The entries of $Z\rho_k$ for weights $i,j$ are
$$
Q^{(k)}_{ij}=\sum_{t=0}^{N-k}\binom{N-k}t A_{i+t}A_{j+t}.
$$
Set $q_j=Q^{(5)}_{jj}$ and $u_j=Q^{(6)}_{jj}$. Binomial coefficients outside their natural range are zero. In our examples the different-weight blocks vanish for five survivors. A representation $q_j=\sum_\ell c_\ell t_\ell^j$ with nonnegative coefficients and nodes then proves separability. Average the projectors on $(|0\rangle+\sqrt{t_\ell}\,\omega^a|1\rangle)^{\otimes5}$ over $a=0,\ldots,5$ for a primitive sixth root $\omega$, multiply by $c_\ell$ and sum. This gives exactly $Z\rho_5$.

If the six-site marginal were separable, the tensor-power description would imply, for weights $p_\ell>0$ summing to $Z$ and nonnegative $z_\ell+w_\ell=1$,
$$
u_j=\sum_\ell p_\ell z_\ell^{6-j}w_\ell^j,\qquad
q_j=\sum_\ell p_\ell z_\ell^{5-j}w_\ell^j .
$$
These identities require no diagonality assumption on the six-site marginal.

## A uniform family for at least sixteen sites

Put $h=N-5\ge11$ and
$$
B=\binom h4+h,\quad C=\binom h3+\binom h2,\quad
R=\frac BC=\frac{h^2-7h+18}{4(h-1)},\quad A=\frac{B^2}C+B-C.
$$
Take the four amplitudes at weights $0,5,h,N$ to be $-a,1,1,a$ respectively, where $a^2=A-\binom h5-1$. All other amplitudes vanish. We have $B-C>1$ directly from the ratio at $h\ge11$, and
$$
\frac{\binom h4^2}{C\binom h5}=\frac{5(h-3)(h-2)}{4(h-4)(h+1)}>1
$$
because the numerator minus denominator is $h^2-13h+46>0$. Hence $a$ is real and positive.

The only possible off-diagonal weight block for five sites, apart from its transpose, has $Q^{(5)}_{05}=-a+a=0$. The diagonal sequence is $(A,B,C,C,B,A)$. Choose $x>1$ with $x+x^{-1}=R+1$. The sequence equals
$$
q_j=\frac C{1+x}(x^{j-2}+x^{3-j}),
$$
so the two positive nodes $x,x^{-1}$ suffice. For $F(z,w)=z^2-(R+1)zw+w^2$, evaluation of the degree-five form $(z+w)F^2$ on these two nodes, at $(1,x)$ and $(1,x^{-1})$, gives zero. Any six-site representation above must give the same value by its five-site moments. Hence every positive term has $F(z_\ell,w_\ell)=0$. Multiplying by $z_\ell^2 w_\ell^2$ and summing with the weights forces $u_2-(R+1)u_3+u_4=0$.

Directly $u_2=u_4=\binom{h-1}3+h-1$ and $u_3=2\binom{h-1}2$. But
$$
\frac{2u_2}{u_3}-(R+1)=\frac{h^3-9h^2+8h+36}{12(h-2)(h-1)}>0,
$$
a contradiction.

## The four remaining sizes

Use weights $1,6,11$ with amplitudes $-\sqrt a,\sqrt b,\sqrt c$. The data are
$$
\begin{array}{c|rrr|r|l}
N&a&b&c&Z&q_0,\ldots,q_5\\\hline
12&15&1&15&1284&112,36,35,35,36,112\\
13&147&4&12&9711&1288,371,280,236,208,368\\
14&784&9&9&41279&7812,1918,1143,837,648,837\\
15&441&1&1&12985&4620,694,220,165,165,220
\end{array}
$$
Again $h=N-5$. Since $h\sqrt a=\binom h6\sqrt c$, the possible cross block $Q^{(5)}_{05}$ cancels. For indices from zero through two form $H_i=(q_{j+l+i})_{j,l}$ for $i=0,1$ and $G=(u_{j+l})_{j,l}$. Writing $\Delta$ for the leading minor of size two, the exact checks are
$$
\begin{array}{r|rr|rr|r}
N&\Delta H_0&\det H_0&\Delta H_1&\det H_1&\det G\\\hline
12&2624&2589&35&2589&-13315\\
13&222999&1726704&9156&1663488&-5322576\\
14&5250392&106004457&298917&98312940&-340243092\\
15&534764&2192960&66110&3136925&-9795682
\end{array}
$$
Both $H_i$ are positive definite. In the $H_0$ inner product, $T=H_0^{-1}H_1$ is positive and self-adjoint, with $Te_0=e_1$ and $Te_1=e_2$. Splitting an exponent into two parts each at most two shows $\langle e_0,T^j e_0\rangle_{H_0}=q_j$ through order four. At five use $\langle e_2,Te_2\rangle_{H_0}=(H_1)_{22}$. The eigenvalues and squared projection norms of $e_0$ give the required positive moment representation.

Six-site separability would express $G$ as a sum of $p_\ell z_\ell^2 v_\ell v_\ell^{\mathsf T}$ with $v_\ell=(z_\ell^2,z_\ell w_\ell,w_\ell^2)^{\mathsf T}$. Its negative determinant forbids this. In both constructions the six-site marginals and the initial pure state are genuinely multipartite entangled by symmetric support.

## Checks and attribution

Run **python symmetric-marginals.py** to recompute the determinants, cancellations and sample identities by exact arithmetic. The infinite range is justified by the symbolic inequalities above. [Neven, Martin and Bastin](https://arxiv.org/abs/1809.00622) study robustness under particle loss, and [Quinta and Andre](https://arxiv.org/pdf/2610.33160#page=7) discuss existence with variable local dimension.

The [partial-transpose argument in PC-ESP-01-A187](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A187/paper.md) is reproduced here to settle the two sizes left by the majority bound. The lower bound under symmetry does not exclude other qubit states.
