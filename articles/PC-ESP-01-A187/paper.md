# A one-third bound for separable marginals and negative partial transposes of symmetric pure states

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A187

We bound the negative index of a one-site partial transpose of a marginal of a symmetric pure state. For qubits the bound implies that when $N\le3r-4$, a positive partial transpose on $r$ retained sites forces the entire state to be a superposition of orthogonal tensor powers. The resulting necessary inequality for resistance is attained at three small values of $r$.

## Entanglement on symmetric support

Every term of positive weight in a pure-state ensemble belongs to the support, as follows by taking the trace against the orthogonal projection onto its kernel. If a permutation-invariant pure vector is a product across a nontrivial cut, take one site on each side. The two-site marginal is $\sigma\otimes\sigma$ with $\sigma$ the common one-site marginal. The swap has expectation one by symmetry and also expectation $\operatorname{tr}(\sigma^2)$. Thus $\sigma$ is pure and the vector is a tensor power. Consequently any biseparable state supported on the symmetric subspace is a mixture of tensor powers. On this support, failure of full separability implies genuine multipartite entanglement.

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

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## Consequences for loss and equality cases

Let $\ell\ge1$ sites be lost and $r=N-\ell-1\ge2$. Full separability at $r$ implies PPT. The rigid form is impossible because even a single loss would destroy entanglement. Consequently
$$
N\ge3r-3,\qquad 3\ell\ge2N-6.
$$
In particular this rules out symmetric states for eight qubits and three losses. At $N=3r-3$ for $r=3,4,5$ we can attain the bound. Assign the following real amplitudes per string at the indicated weights, zero elsewhere, and divide by $\sqrt{\sum_j\binom Nj A_j^2}$.
$$
\begin{array}{c|c|c|c}
(N,r)&\text{weights}&\text{amplitudes}&(q_0,\ldots,q_r)\\ \hline
(6,3)&1,5&1,1&3,1,1,3\\
(9,4)&0,4,8&-5\sqrt5,1,\sqrt5&130,10,10,10,26\\
(12,5)&0,4,8,12&-35,1,1,-35&1260,36,28,28,36,1260
\end{array}
$$
Here $q_i=Q_{ii}$ and the unnormalized entries between strings of weights $i,j$ are
$$
Q_{ij}=\sum_{k=0}^{N-r}\binom{N-r}k A_{i+k}A_{j+k}.
$$
In the first case no distinct weights couple. In the second $Q_{04}=-5\sqrt5+5\sqrt5=0$. In the third $Q_{04}=-35+35=0$ and $Q_{15}=35-35=0$. These and their transposes exhaust the possible off-diagonal weight blocks. Every diagonal block has rank one, so the rank is $r+1$.

A sequence $ct^j$ for $c,t>0$ is realized by averaging the projectors on $(|0\rangle+\sqrt t\,e^{2\pi i a/(r+1)}|1\rangle)^{\otimes r}$ for $a=0,\ldots,r$ and multiplying by $c$. The phases cancel cross terms of different weights. Either endpoint may be increased by a nonnegative multiple of the corresponding constant-string projector. In the first two cases use constant sequences one and ten. In the third choose $x>1$ with $x+x^{-1}=16/7$ and use
$$
\frac{28}{1+x}(x^{j-2}+x^{3-j}).
$$
This sum of positive geometric sequences has entries $380/7,36,28,28,36,380/7$. Increase the endpoints to the required values. Thus the $r$-site states are fully separable.

The rank greater than two excludes the rigid form. Applying rigidity to $r+1$ shows that the next marginal has negative partial transpose. It is genuinely multipartite entangled by symmetric support, and so is the initial pure state. These certificates attain the bound at the stated three parameters only.

## Verification and scope

Run **python symmetric-marginals.py**. In its boundary checks the two terms of a possible cancellation are compared by opposite signs and equal integer squares. The two-node mixture is checked by its second-order recurrence. The general inertia bound and the low-rank argument are analytic. For related questions see [Neven, Martin and Bastin](https://arxiv.org/abs/1809.00622) and [Quinta and Andre](https://arxiv.org/pdf/2610.33160#page=7). The conclusions use full permutation symmetry.
