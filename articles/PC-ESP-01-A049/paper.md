# A fixed leading Schmidt probability and the exact-rank limit inferior

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A049

**Abstract.** At order two, fixing any single largest Schmidt probability in the open unit interval gives a problem equivalent to computational-basis optimality for every finite register. A two-flag construction transfers a purity excess with a controlled finite error. We show that at fixed leading probability even the asymptotic lower bound over every sufficiently large exact rank survives restriction to simple spectra and minimal registers.

## The affine cube sum

On a qubit register with binary labels $V=\mathbb F_2^n$ let $d=2^n$. Order labels as binary integers and use $+$ for binary vector addition. With one Hermitian Pauli per label, put

$$
 \pi(f)=d^{-1}\sum_P\langle f,Pf\rangle^4,\qquad
 F(a)=\sum_{x,u,v,w\in V}\ \prod_{\epsilon\in\mathbb F_2^3}
 a_{x+\epsilon_1u+\epsilon_2v+\epsilon_3w}.
$$

For complex $f$ and $a_x=|f_x|$ we have $\pi(f)\le F(a)$, with equality for nonnegative real $f$. Indeed a Pauli is a shift $w$ times a character up to a fourth root of unity. In the expansion, summing the characters retains only ordered input labels summing to zero. They have a unique description $x,x+u,x+v,x+u+v$ with corresponding output labels translated by $w$. Take absolute values term by term. Normalization divides by $(\sum a_x^2)^4$.

Let $\mathcal P,\mathcal C$ be the affine subspaces of dimensions two and three. Grouping maps from the three-dimensional binary cube by their images gives

$$
 F(a)=\sum_i a_i^8+14\sum_{i<j}a_i^4 a_j^4+
 168\sum_{P\in\mathcal P}\prod_{i\in P}a_i^2+
 1344\sum_{C\in\mathcal C}\prod_{i\in C}a_i .
$$

A fixed image of dimension $k$ has $2^k\prod_{j=0}^{k-1}(8-2^j)$ surjections onto it, by choosing independent coordinate forms and an origin. Each point is hit $2^{3-k}$ times. Embedding linearly into a larger register and setting all other coordinates to zero preserves $F$. In particular it gives the purity of the nonnegative matching with coefficients $a_i$ on $|i\rangle|i\rangle$.

## Sorting along binary directions

[Cao et al., Theorem 4 and Appendix D.1](https://arxiv.org/pdf/2403.07056v4#page=10) state the order-two sorting result for paired computational labels. [Nistal's rearrangement theorem for integer orders at least two](https://raw.githubusercontent.com/n1stal/conjecture-lab/7dca1f9cd67dd76c19b86631da162b494a3bd705/research/schmidt-reference-renyi/README.md) gives optimal sorting for simultaneous computational relabelings. We give the order-two proof used here, with its equality condition. For $h\ne0$ use the highest set bit of $h$ to split the pairs $y,y+h$, taking representatives in the linear complement $H$ with that bit zero. Move the larger amplitude to $y$. Set

$$
 m_y=(a_y+a_{y+h})/2,\qquad d_y=(a_y-a_{y+h})/2 .
$$

Each affine map $L$ from the binary three-cube to $H$ has lifts indexed by affine Boolean functions $\alpha$ on the domain. Sum

$$
 \prod_\epsilon\big(m_{L\epsilon}+(-1)^{\alpha(\epsilon)}d_{L\epsilon}\big)
$$

over these functions. Only terms whose chosen difference positions have even cardinality and binary sum zero remain, all with positive multipliers. Replacing $d_y$ by $|d_y|$ can only increase the sum. If $i<j$ is an inversion, choosing $h=i+j$ strictly decreases $\sum_i i a_i$ in ordinary arithmetic. There are finitely many permutations, so repeated compressions yield $F(a)\le F(a^\downarrow)$.

Write $E=\{y:d_y\ne0\}$ and $s(y)=\mathbf1_{\{d_y<0\}}$. The compression preserves $F$ exactly when

$$
 y_i\in E,\quad y_1+y_2+y_3+y_4=0
 \quad\Longrightarrow\quad \sum_{i=1}^4s(y_i)=0\pmod2.
$$

For necessity, repeated labels cancel. For four distinct labels choose $L$ onto their plane, with each image hit twice. On a two-dimensional complement to the kernel of its linear part choose the difference at each point. Choose means at the other four points. All means are positive there. A negative product would strictly increase. Conversely the possible surviving sets of differences have size zero, four or eight, since two distinct points cannot sum to zero and six is complementary to two. Four form a plane and eight split into two planes. The sum condition on each plane, allowing repeated images, fixes the sign of every nonzero term.

## Which supremum is being taken

For a normalized bipartite pure state $\psi$ write $\lambda$ for its ordered Schmidt amplitudes, padding with zeros. The physical and reference purities use the same order-two Pauli convention. Define

$$
 \Delta(\psi)=\pi(\psi)-F(\lambda),\qquad D_*=\sup_\psi\Delta(\psi),\qquad
 D(t)=\sup_{\lambda_0^2=1/(1+t^2)}\Delta(\psi),\quad t>0 .
$$

Both suprema range over all finite qubit registers, with no rank bound. The prescribed leading probability is feasible by spreading the remainder over enough labels. The sorted representative realizes zero gap. Pauli orthogonality and the bound one on normalized expectations give $\pi\le1$, so $0\le D(t)\le D_*\le1$. Attainment of a supremum is unnecessary. The general [E27 problem](https://openquantumproblems.com/p/E27), in [Sierant's Conjecture 1](https://arxiv.org/pdf/2609.13106#page=3), asks whether $D_*=0$.

## An exact identity with two flags

Let $A$ be the coefficient matrix of $\psi$. For $R=2^k$ put $\Phi_R=R^{-1/2}\sum_{l=0}^{R-1}|l,l\rangle$. Give each party a flag qubit and use

$$
 w_R=|0\cdots0\rangle+t|1,1\rangle_{\rm flags}\otimes\psi\otimes\Phi_R.
$$

The two summands are orthogonal on each side. The squared norm is $1+t^2$. When $R>t^2\lambda_0^2$ the largest amplitude is one before normalization, and each $t\lambda_i/\sqrt R$ appears $R$ times. Source rank $r$ becomes $rR+1$. Define

$$
 C(A)=12\sum_{ij}|A_{ij}|^4+2\operatorname{Re}\sum_{ij}A_{ij}^4,\qquad
 \chi=14\sum_i\lambda_i^4-C(A).
$$

The unnormalized purity is exactly

$$
 \pi(w_R)=1+\frac{t^4}{R}C(A)+t^8\pi(\psi).
$$

Indeed in the complex affine expansion one face uses the amplitudes and its opposite uses their conjugates. An image hitting zero and two distinct nonzero support points also contains their sum, a nonzero point with zero flags, where the amplitude vanishes. Thus mixed terms use just $\{0,y\}$. Of the fourteen affine surjections onto this pair, twelve hit $y$ twice on each face and two use it on an entire face. This gives $12|z_y|^4+2\operatorname{Re}z_y^4$ for amplitude $z_y$. Each $tA_{ij}/\sqrt R$ occurs $R$ times. The second summand alone contributes $t^8\pi(\psi)$ by multiplicativity on tensor products and $\pi(\Phi_R)=1$. This calculation uses the displayed physical state without optimizing a tensor product.

Furthermore

$$
 C(A)\le14\sum_{ij}|A_{ij}|^4\le14\sum_i\left(\sum_j|A_{ij}|^2\right)^2
 \le14\operatorname{Tr}[(AA^\dagger)^2]=14\sum_i\lambda_i^4 .
$$

Thus $\chi\ge0$. Equality requires at most one nonzero per row and pairwise orthogonal rows. The entry magnitudes then comprise the singular values and zeros. Taking absolute values and sorting the full coordinate vector gives $\Delta(\psi)\le0$. Any strict counterexample has $\chi>0$.

## Shifting the reference list

Let $d$ be the larger local dimension. On $2dR$ labels put $\nu(z)=\lambda_{\lfloor z/R\rfloor}/\sqrt R$, extending by zero. Put $b(0)=0$ and $b(z)=\nu(z-1)$ for $z\ge1$ in ordinary integer indexing. There is enough padding, so both Euclidean norms are one. The constant low-bit factor gives $F(\nu)=F(\lambda)$. Monotonicity gives $\|\nu-b\|_1=2M$ for $M=\lambda_0/\sqrt R$.

Define

$$
 L(b)=\sum_{u,v}b_u^2 b_v^2 b_{u+v}^2,\qquad
 S(b)=\sum_{u,v,w}\prod_{0\ne\epsilon\in\mathbb F_2^3}
 b_{\epsilon_1u+\epsilon_2v+\epsilon_3w}.
$$

We have $L(b)\le M^2$ by bounding the last factor. Also $S(b)\le M$. Bound one factor by $M$ and split the other six linear forms into two bases. For the omitted form $111$ take $\{100,010,101\}$ and $\{001,110,011\}$. An invertible change of basis supplies all other choices. Cauchy–Schwarz gives one since each basis has independently variable images.

More generally in any affine cube sum with eight possibly different factors, fix the image of one vertex and bound another factor in supremum norm. The six remaining factors are evaluated on translates of two linear bases. Hence the sum of absolute products is bounded by the first factor's one-norm, the second factor's supremum norm and the product of the other six Euclidean norms. This also applies with conjugates. Sorting and then telescoping over all eight factors therefore give

$$
 0\le F(\nu)-F(b)\le8M\|\nu-b\|_1=16M^2 .
$$

Grouping the terms of the sorted reference through zero gives

$$
 F(e_0+tb)=1+\frac{14t^4}{R}\sum_i\lambda_i^4+
           28t^6L(b)+8t^7S(b)+t^8F(b).
$$

Each plane through zero has six ordered bases and each three-space through zero has 168. Degenerate terms in $L,S$ vanish because $b_0=0$.

## The finite error bound

Write $g_R=\Delta(w_R/\sqrt{1+t^2})$. Subtracting yields

$$
 \begin{aligned}
 (1+t^2)^4g_R/t^8&=\Delta(\psi)-\chi/(Rt^4)+E_R,\\
 E_R&=F(\nu)-F(b)-28L(b)/t^2-8S(b)/t,\\
 -28\lambda_0^2/(Rt^2)-8\lambda_0/(\sqrt R\,t)
 &\le E_R\le16\lambda_0^2/R .
 \end{aligned}
$$

For fixed $t>0$, let $R$ tend to infinity through powers of two. Since $g_R\le D(t)$, taking the supremum over the source gives

$$
 D(t)\ge\frac{t^8}{(1+t^2)^4}D_* .
$$

Thus for any one prescribed leading probability $p\in(0,1)$, optimality at every rank for that probability is equivalent to the full conjecture. The multiplier is $(1-p)^4$. A finite upper bound on rank would invalidate this inference.

## Critical ranks

Let $m=rR+1$ and take $t_R=(c/m)^{1/4}$ for a fixed $c>0$. Now $Rt_R^4\to c/r$, while $Rt_R^2$ and $\sqrt R\,t_R$ diverge. Therefore

$$
 \lim_{R\to\infty}m^2g_R=c^2\Delta(\psi)-cr\chi .
$$

If a strict counterexample exists, choose an integer $c>r\chi/\Delta(\psi)$. The limit is positive. To obtain a source of full rank on equal registers, first pad the smaller side with pure zero ancillary qubits. Adjust all Schmidt amplitudes, including zeros, to a positive strictly decreasing list in fixed Schmidt bases and renormalize. By finite-dimensional continuity a strict violation persists for a sufficiently small adjustment. Use this adjusted source to choose $c$.

Now $r=d$ is a power of two. For every sufficiently large $n$ choose $dR=2^n$. The resulting rank, dimensions, leading probability and gap satisfy

$$
 m=2^n+1,\quad d_A=d_B=2^{n+1},\quad
 p_0=(1+\sqrt{c/m})^{-1},\quad \Delta\ge\delta/m^2
$$

for a constant $\delta>0$. The dimensions are minimal for the rank. Split the repeated positive tail entries by an arbitrarily small perturbation at fixed tail Euclidean norm. The first amplitude stays largest and the gap remains at least half the bound. These perturbations may depend on $n$.

Consequently it suffices for each positive integer $c$ to prove an $o(m^{-2})$ upper bound on the supremum of the positive gap on the displayed simple spectra. Also, any sufficient condition of the form $mt^4\le g(m)$ valid for all sufficiently small $t$ and with $g(m)\to\infty$ would imply the full conjecture. These are implications, with no assumption that the strict source exists.

## An exact-rank lower limit at fixed probability

Fix $t>0$. Let $D_m^{\rm simple}(t)$ be the supremum restricted to exactly $m$ distinct positive amplitudes and to registers of the smallest admissible size on both sides. Then

$$
 \liminf_{m\to\infty}D_m^{\rm simple}(t)\ge(1-p)^4D_*,
 \qquad p=1/(1+t^2).
$$

Indeed approximate the unrestricted supremum by a fixed source, made full rank on equal registers of dimension $r$ by the continuity argument above. For each large $m$ take the largest power of two $R$ with $rR+1\le m$. Thus $rR+1\le m\le2rR$ and both local dimensions $2rR$ are minimal. The flagged construction has leading probability $p$ and rank $rR+1$. Extend the tail in fixed bases by turning exactly $m-rR-1$ additional zeros into small positive values and separating ties. Rescale the tail to its previous norm. This can be done with all positive values distinct and the change in gap less than $1/m$. The finite error bound now proves the claim, first for this fixed source and then by approximation. In particular an upper bound tending to zero on even one unbounded sequence of such ranks suffices.

## Reproduction

Run **node 206-check.cjs** and **node 209-check.cjs** in the code directory. The latter tests real and complex cases for $R=1,2,4,8$ with 2,236,960 Pauli terms in total. The leading coefficient is scaled to 100 and the repeated blocks have integer coordinates, so $t$ can vary with $R$ in these tests. The finite examples check the identities. The proof of the limit keeps the specified parameter fixed. See [companion note PC-ESP-01-A050](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A050/paper.md) for the limit as the leading probability tends to one and [companion note PC-ESP-01-A054](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A054/paper.md) for a related exact-rank argument when the leading probability varies.
