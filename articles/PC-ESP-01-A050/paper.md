# The worst purity excess near product states and a power bound on convergence

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A050

**Abstract.** For pure bipartite qubit states let $D_*$ be the supremum of the actual order-two stabilizer purity minus that of the sorted matching with the same Schmidt spectrum. If the largest Schmidt probability is fixed at $p$, the corresponding supremum divided by $(1-p)^4$ tends to $D_*$ as $p$ tends to one. We give a logarithmic rate with absolute constants and a power estimate whose exponent depends on $D_*$ in the positive case. The analysis allows unbounded rank and does not decide whether $D_*$ vanishes.

## Strategy and conventions

The two-flag construction from [companion note PC-ESP-01-A049](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A049/paper.md) supplies the lower bound. For the upper bound we include the sorting and localization arguments of [companion note PC-ESP-01-A046](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A046/paper.md) and [companion note PC-ESP-01-A047](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A047/paper.md). We separate affine cubes through the origin from the other terms. On the remaining spectrum a cut into two parts must account for the change from label zero to label one. The proof uses the one-norm of one part together with the maximum entry of the other. All asymptotic estimates concern $t\downarrow0$, where $p=(1+t^2)^{-1}$. The letters used in the flag construction are local to that argument.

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

## A derivative comparison on ordered amplitudes

Suppose $a=a^\downarrow\ge0$ and $i<j$. For $k=2,3$ and a positive integer $p$ let

$$
 D_i(k,p)=\sum_{\substack{\dim A=k\\i\in A,\ j\notin A}}
       \prod_{x\in A\setminus\{i\}}a_x^p ,
$$

over affine subspaces. Then $D_i(k,p)\ge D_j(k,p)$, where the second sum interchanges the points. Project along $h=i+j$. Each eligible subspace keeps its dimension since a fiber through $i$ cannot contain $j$. In the complement $H$ above the common image contains $i$. With $i$ as origin its lifts use linear Boolean functions for the first sum and these functions plus one for the second. Expand the other factors into half-sums and half-differences of the paired $p$th powers. Character summation retains only terms whose difference labels add to zero in the translated coordinates. The differences are nonnegative and the second sum reverses the signs of the odd-degree terms.

Write $D_i=D_i(2,2)$ and similarly for $j$. Without requiring order we also have

$$
 D_i+D_j\ge8\sum_{\substack{C\in\mathcal C\\i,j\in C}}
                   \prod_{x\in C\setminus\{i,j\}}a_x.
$$

A plane through $i$ missing $j$ spans a unique three-space with $j$. In each such space four planes contain $i$ and miss $j$, one for each linear functional taking value one at $h$. Pair them with their complements and apply the arithmetic and geometric mean inequality to the two squared products of three amplitudes.

Let $A=a_i$, $B=a_j$. Planes containing exactly one of these labels give a derivative difference $336(AD_i-BD_j)\ge168(A-B)(D_i+D_j)$. This covers the entire negative contribution from three-spaces containing both. Three-spaces containing just one have nonnegative total difference by the preceding comparison. Define

$$
 K_{ij}=\sum_{\substack{k<l,\ k+l=i+j\\k,l\notin\{i,j\}}}a_k^2a_l^2 .
$$

The other terms give

$$
 \begin{aligned}
 \partial_i F-\partial_j F\ge{}&
 8(A^7-B^7)+56(A^3-B^3)\sum_{k\ne i,j}a_k^4\\
 &-56(A-B)A^3 B^3-336(A-B)ABK_{ij}.
 \end{aligned}
$$

## Quantitative majorization

Assume $\rho\le a_0\le1$, $\sum_{i>0}a_i^2\le w^2$ with $\rho\ge99/100$, $0<w\le21/100$. For $i>0$ we have $K_{ij}\le w^2$ by disjointness of the pairs and the presence of a tail index in each. When $A>B$ divide by $4(A^3-B^3)$ and use $A^2+AB+B^2\ge3AB$ and $AB\le w^2/2$. The result is bounded below by

$$
 d(\rho,w)=14\rho^4-\tfrac{14}{12}w^4-28w^2\ge12.211275195>61/5 .
$$

If $A=B$ the lower bound for the unscaled difference is zero. When $i=0$, all pairs lie in the tail and $K_{ij}\le w^4/2$. The derivative difference is at least $8(\rho^7-w^7)-56w^3-168w^5>6$. Thus $F(a)-6a_0-d'\sum_{i>0}a_i^4$ has decreasing partial derivatives in index for any $0\le d'\le d(\rho,w)$.

If $\lambda$ is also ordered, obeys the same bounds, and majorizes $a$, the segment between the two remains in this region. The prefix sums of $\lambda-a$ are nonnegative with total zero. Summing by parts against the decreasing derivatives and integrating along the segment gives

$$
 F(\lambda)-F(a)\ge6(\lambda_0-a_0)+d'\sum_{i>0}(\lambda_i^4-a_i^4).
$$

For an unordered $a$ with $a_0$ largest one can first sort its tail, using the compression inequality. The comparison uses amplitudes themselves and imposes no positive lower bound on the smallest nonzero entry.

## Local unitaries and one positive matrix

Consider the order-two problem in [Sierant's Conjecture 1 and Lemma 1](https://arxiv.org/pdf/2609.13106). The state is pure, both registers consist of qubits and the local unitaries are unrestricted. The registers can have different dimensions and any number of extra zero Schmidt coefficients. Scale the largest amplitude to one. Let $\lambda=(1,\lambda_1,\ldots,\lambda_{r-1})$ list the positive amplitudes in decreasing order, allowing ties. Set $t^2=x=\sum_{i>0}\lambda_i^2$. With $M=\operatorname{diag}\lambda$, write the unnormalized state as $\sum_i\lambda_i u_i\otimes\bar v_i$ using orthonormal frames $U,V$ with respective row counts $d_U,d_V$. Define

$$
 T_U=d_U^{-1}\sum_P(M^{1/2}U^\dagger P U M^{1/2})^{\otimes4},\qquad
 N=UMU^\dagger,\qquad G(N)=\pi(\operatorname{vec}N)
$$

and define $T_V$ likewise. Transposing a Pauli changes at most its sign. Expand the fourth powers of the two-register expectations as traces on four copies. This gives the rectangular version of the one-frame reduction,

$$
 \pi=\operatorname{Tr}T_U T_V\le\sqrt{\operatorname{Tr}T_U^2\,\operatorname{Tr}T_V^2}
          =\sqrt{G(UMU^\dagger)G(VMV^\dagger)}.
$$

If both factors are bounded by $F(\lambda)$ then the normalized maximum is $F(\lambda)/(1+x)^4$, attained by the sorted matching. Equality forces both bounds tight and $T_U=T_V$. For the order-two nonlocal stabilizer entropy take the negative base-two logarithm of the normalized maximum.

## Locating a large diagonal entry

Suppose $t\le1/5$ and $G(N)\ge1$. The normalized vector $\psi=\operatorname{vec}N/\sqrt{1+x}$ has purity deficit $\epsilon=1-\pi(\psi)\le1-(1+x)^{-4}<1/6$. We first prove the existence of a stabilizer state $\Omega$ with

$$
 m=1-|\langle\psi,\Omega\rangle|^2<1/10,\qquad
 f(m)=4m(1-m)(1-2m)^2\le\epsilon .
$$

This step also appears in [companion note PC-ESP-01-A070](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A070/paper.md). In total dimension $D_{\rm all}$ put $h_P=\langle\psi,P\psi\rangle^2$. Pauli orthogonality gives $\sum h_P=D_{\rm all}$ and $\sum h_P(1-h_P)=D_{\rm all}\epsilon$. Labels with $h_P>1/2$ commute pairwise since anticommuting expectations have sum of squares at most one. Extend them to a maximal commuting label group of size $D_{\rm all}$. The internal sum of $h_P$ divided by $D_{\rm all}$ equals the sum of squared probabilities in its joint eigenbasis by character orthogonality. This sum is at least $1-2\epsilon$ since each external $h_P\le2h_P(1-h_P)$. Choose $\Omega$ with the largest probability $1-m$. Thus $m\le2\epsilon<1/3$.

Let $b=4m(1-m)$. Internally $h_P\ge1-b$. Outside, $h_P\le\min(1/2,b)$ by anticommutation with some internal label. The internal sum of $1-h_P$ and external sum of $h_P$ are equal, each at least $D_{\rm all}b/2$ because the remaining probabilities have sum of squares at most $m^2$. It follows that $\epsilon\ge b(3/2-b)/2$ and $\epsilon\ge b(1-b)$. The first right side exceeds $1/6$ throughout $[3/10,1]$ by concavity. Hence $m<1/10$ and the second estimate proves the claim.

The function $f$ is increasing on $[0,1/10]$, with $f(1/20)=1539/10000>1-(25/26)^4$, so $m<1/20$. A stabilizer state has equal nonzero Schmidt amplitudes because partial trace of its stabilizer projector retains only elements trivial on the traced register and leaves a scalar multiple of a projection. But

$$
 |\langle\Omega,u_0\otimes\bar u_0\rangle|
 \ge\frac{\sqrt{1-m}-\sqrt{mx}}{\sqrt{1+x}}>1/\sqrt2 ,
$$

by decomposing along $\psi$. Thus $\Omega$ is a product $y\otimes\bar z$ with stabilizer factors. Since $N\succeq0$,

$$
 \max(\langle y,Ny\rangle,\langle z,Nz\rangle)
 \ge|\langle y,Nz\rangle|=\sqrt{(1+x)(1-m)} .
$$

A Clifford sends the better factor to the origin by diagonalizing its commuting generators. Conjugate $N$ accordingly, preserving $G$. Write $s=N_{00}$, $\zeta=1-s\ge0$. With $m_*=x/(1+x)$ we have $m_*\le m$ since $s\le1$. Moreover

$$
 1-(1+x)^{-4}-f(m_*)=(14x^2+x^4)/(1+x)^4 .
$$

On $[0,1/20]$, $f'(u)=4(1-2u)[1-8u(1-u)]\ge2$. Consequently $1-s^2\le(1+x)(m-m_*)\le(14x^2+x^4)/(2(1+x)^3)$. As $s\ge\sqrt{19/20}$, we obtain

$$
 0\le\zeta\le4x^2,\qquad s\ge99/100.
$$

## From a diagonal to the spectrum

In these coordinates put

$$
 N=\begin{pmatrix}s&v^\dagger\\v&B\end{pmatrix},\qquad
 a_i=N_{ii},\quad D=\operatorname{Tr}B^4-\sum_{i>0}a_i^4 .
$$

Interlacing gives $\beta_i\ge\lambda_i$ for the ordered eigenvalues $\beta_i$ of $B$ indexed from one with zeros included. Their total excess is $\zeta$. Hence $\|\beta\|_2\le t+\zeta\le w=21/100$ and $\sum_{i>0}(\beta_i^4-\lambda_i^4)\le4w^3\zeta$. The diagonal $a$ is a doubly stochastic image of $\lambda$ after padding. Its first entry is the largest, and its tail Euclidean norm is at most $\|\beta\|_2$. Apply quantitative majorization with $d'=61/5$ to get

$$
 F(\lambda)-F(a)\ge (6-4d'w^3)\zeta+d'D
                    \ge\tfrac{11}2\zeta+\tfrac{61}5 D .
$$

Since $N^2\preceq N$, $\|v\|^2\le s-s^2\le\zeta$. On the product of the two label spaces of $N$, let $b$ be the array of entry magnitudes with the origin set to zero and $e$ its part off the diagonal. Put $W=\|b\|_2$, $U_*=\|e\|_2$ and $L=\sum_z e_z^4$. Then $W^2=1+x-s^2\le x+8x^2\le4x/3$.

Within $B$ put $R_i=(B^2)_{ii}-a_i^2$ and $L_B=\sum_{i\ne j}|B_{ij}|^4$. Positivity gives $|B_{ij}|^2\le(a_i^2+a_j^2)/2$, hence $L_B\le\sum a_i^2 R_i$. Also $L_B\le\sum R_i^2$ by row expansion. Thus

$$
 D\ge\sum_i\big((B^2)_{ii}^2-a_i^4\big)
 =\sum_i(2a_i^2R_i+R_i^2)\ge3L_B .
$$

In particular $D\ge0$ with equality only for diagonal $B$, and $L\le D/3+2\zeta^2$.

## Grouping the remaining affine maps

To bound $G(N)-F(a)$, take entry magnitudes and consider affine maps whose images are not contained in the diagonal subspace $K$. Group them by the number of preimages of the origin.

**Four.** The two-point image contributes $14s^4 L$ after summation.

**Two.** A plane through zero has at least two nonzero points outside $K$ if it is not contained there. Order such a pair. Each plane is counted at least twice, giving at most

$$
 84s^2\sum_z b_z^2\sum_u e_u^2e_{u+z}^2\le84s^2W^2 L
$$

by Cauchy–Schwarz in the inner sum.

**One.** Choose the preimage of zero in eight ways and translate it to zero in the domain. Some linear functional vanishing on $K$ is nonzero on the image. Its pullback is one of seven nonzero functionals, forcing four positions off the diagonal. For each pullback adapt a basis and drop injectivity. The remaining sum is at most

$$
 \sum_{u,v,w}b_u b_v b_{u+v} e_w e_{u+w}e_{v+w}e_{u+v+w}
 \le W^3U_*^2\sqrt L .
$$

Split off $b_u b_v e_w$ for Cauchy–Schwarz. Its squared sum is $W^4 U_*^2$. In the other sum use independent coordinates $p=u+w$, $q=v+w$, $l=u+v+w$. The result is $U_*^2\sum_{p,q} b_{p+q}^2 e_p^2 e_q^2\le U_*^2 W^2L$.

**Zero.** The pullback of a separating functional is now a nonzero affine Boolean function. Its one-set contains a plane even for the constant one. Choose one of the fourteen planes and use $e$ on it and $b$ elsewhere. Split the domain into complementary affine bases, for example the four vectors of Hamming weight at most one and the remaining four. A map can take arbitrary images on either basis. Cauchy–Schwarz between the two products gives at most $W^4 U_*^4$ for each chosen plane, counting all maps. Since $b_0=e_0=0$, maps hitting zero add nothing to this estimate.

The total bound is

$$
 G(N)-F(a)\le(14s^4+84s^2W^2)L+56sW^3 U_*^2\sqrt L+14W^4 U_*^4 .
$$

## A bound independent of the rank

Still assume $0<t\le1/5$ and $G(N)\ge1$. Put $H=D+6\zeta^2$. Use $U_*\le W\le2t/\sqrt3$ and $L\le H/3$. The off-diagonal terms hitting the origin contribute at most

$$
 (14+84W^2)L+56W^3U_*^2\sqrt L
 \le6.16H+67t^5\sqrt H\le7.16H+1123t^{10}.
$$

Indeed $56(2/\sqrt3)^5/\sqrt3<67$ and $67^2/4<1123$. Those missing the origin contribute at most $14W^4U_*^4\le45t^8$. Subtract the diagonal gain with the coefficient weakened to twelve. Since $1123t^2+45\le90$ and $\zeta\le4/625$, we get

$$
 G(N)-F(\lambda)\le90t^8-4(D+\zeta).
$$

Thus whenever $G(N)\ge F(\lambda)-2t^8$ as well as $G(N)\ge1$, we have $\zeta+D\le23t^8$.

## Keeping only the maps through the origin

For an array $a$ let $\widetilde a$ set its zeroth entry to zero and put $A(a)=F(a)-F(\widetilde a)$. Suppose $s=a_0$ is largest. Form $a^{[\tau]}$ by leaving $s$ fixed and replacing each other entry by $(a_i-\tau)_+$ for $\tau\ge0$. Write $\mathcal S(a)=A(a^\downarrow)-A(a)$. We will use

$$
 \begin{aligned}
 \mathcal S(a)&\ge\mathcal S(a^{[\tau]})\ge0,\\
 \mathcal S(a^{[\tau]})&\ge
 F(\widetilde{a^{[\tau]}})-F(\widetilde{(a^{[\tau]})^\downarrow}).
 \end{aligned}
$$

In a compression along $h$, each subspace through zero containing $h$ contributes the same product before and after. Group the others by their projections. Lifts are linear Boolean functions on each projected subspace. For image multiplicity $e$ the origin contributes $s^e$. Expand each nonzero quotient position with the half-sum and signed half-difference of $a_y^e,a_{y+h}^e$. Summation leaves terms whose selected difference labels sum to zero. Their multipliers are nonnegative. Compression adds zero or twice the absolute term. Clipping the two values weakly reduces both the mean and absolute difference, since $u^e-(u-\tau)_+^e$ increases with $u\ge0$. The order of a pair is preserved up to ties. The same sequence sorts both arrays, proving the first line. Apply sorting to the full clipped polynomial and rearrange to get the second.

## The derivative estimate for this restricted polynomial

We must check the derivative comparison anew for $A$. Suppose $a$ is ordered with $s\in[0.99,1]$ and $\|\widetilde a\|_2\le w=0.21$. For $0<i<j$ put $h=i+j$, $u=a_i$ and $v=a_j$. For planes and three-spaces through zero containing exactly one of $i,j$, project along $h$. The lifts are linear functions taking the value zero or one at the common nonzero representative $i$. After removing the designated factor, the half-difference labels have to sum to zero or to $i$. Terms of the first kind have equal signs, those of the second favor $i$ because all differences in the chosen complement are nonnegative.

Let $P_i,P_j$ be the plane sums of squared products after removing the designated factor. The single-point plane contribution to the derivative difference is at least $168(u-v)(P_i+P_j)$. Put $Q=\{0,i,j,h\}$. In each three-space $C$ containing $Q$, two planes through $0,i$ missing $j$ use the two pairs in $C\setminus Q$ separated by $i$. There are also two through $0,j$ missing $i$. No such plane belongs to another $C$ after adjoining the missing label. Arithmetic and geometric means give

$$
 P_i+P_j\ge4s^2\sum_{C\supset Q}\prod_{x\in C\setminus Q}a_x.
$$

Since $s\ge2a_h$ this offsets the joint three-space cost with coefficient $1344(u-v)s a_h$. Only $Q$ is a joint plane. Thus

$$
 \partial_i A-\partial_j A\ge56s^4(u^3-v^3)-336(u-v)uvs^2a_h^2
 \ge4(u^3-v^3)(14s^4-28w^2).
$$

The last coefficient in parentheses exceeds twelve. For $i=0$ keep only $8s^7$ from $\partial_0 A$. Planes through $0,j$ correspond to disjoint pairs with difference $j$, with squared products summing to at most $w^4/2$. Each three-space through these labels uses three such pairs. Different spaces give different triples of pairs and the sum of their six-point products is at most the cube of the sum of pair products, hence at most $w^6$. Therefore

$$
 \partial_0 A-\partial_j A\ge8s^7-56w^3-168w^5-1344w^6>6 .
$$

Summation by parts on the majorization segment now gives the same ordered bound for $A$ with coefficient twelve. Interlacing and the estimate $4w^3\zeta$ for the change of tail fourth moment yield

$$
 A(\lambda)-A(a)\ge5.5\zeta+12D+\mathcal S(a).
$$

## Removing the leading coordinate

Here $\lambda=(1,t\alpha_1,t\alpha_2,\ldots)$ is unnormalized, with $\alpha$ decreasing and of norm one. Use $(0,\alpha)$ to indicate that the tail starts at label one. Pad dimensions freely with fixed zero ancillary bits so the local label space has more than $2/t+2$ positions. Only frames with $G(N)\ge F(\lambda)$ need an upper bound. All previous near-product estimates apply.

Identify $T=B/t$ with its extension by a zero row and column at the original origin. Other principal matrices will also keep their original labels unless explicitly sorted. By splitting the eight vertices into two affine bases and telescoping,

$$
 |\pi(f)-\pi(g)|\le8\max(\|f\|_2,\|g\|_2)^7\|f-g\|_2 .
$$

Indeed the product sum for eight different absolute arrays is bounded by the product of their Euclidean norms by Cauchy–Schwarz on the bases. This holds also for $F$ on nonnegative arrays. The vectorization norm is the Frobenius norm.

Keep all terms missing the origin exactly and bound only the off-diagonal terms hitting it. We obtain

$$
 G(N)\le A(a)+7.16H+1123t^{10}+G(N-sE_{00}).
$$

Now $\|T\|_{\rm F}\le1+\zeta/t=1+O(t^7)$ by interlacing, and $(N-sE_{00})/t$ lies within $\sqrt2\|v\|/t=O(t^3)$ of $T$. Subtract $F(\lambda)=A(\lambda)+t^8F(0,\alpha)$ and use the origin gain, which absorbs $7.16H$. Hence

$$
 \frac{G(N)-F(\lambda)}{t^8}\le
 G(T)-F(0,\alpha)-\frac{\mathcal S(a)}{t^8}+O(t^2).
$$

All constants are independent of dimensions and spectra.

## A comparison at an arbitrary cut

Omit the zero coordinate when listing spectra. Let $c=\operatorname{diag}T$, $d=c^\downarrow$ and $q=\beta/t$ be the decreasing eigenvalues of $T$ on these coordinates. We have

$$
 q_i\ge\alpha_i,\quad \|q-\alpha\|_1=\zeta/t=O(t^7),\qquad
 \|d-\alpha\|_4=O(t).
$$

Indeed for $u,v\ge0$,

$$
 u^4-v^4-4v^3(u-v)-(u-v)^4=2v(u-v)^2(2u+v)\ge0 .
$$

Since $q$ majorizes $d$, summation by parts gives $\sum_i d_i^3(q_i-d_i)\ge0$. Consequently $\sum(q_i-d_i)^4\le D/t^4=O(t^4)$ and the displayed claim follows.

For any integer $0\le k\le1/t$ put

$$
 H_k=\sum_{i\le k}\alpha_i^2,\quad A_k=\sum_{i\le k}\alpha_i,\quad
 B_k=\alpha_{k+1},\qquad i\ge1\text{ in the sums}.
$$

Retain the largest $k$ diagonal entries of $T$ in their original positions $I$, breaking ties arbitrarily. Let $c_I$ set its other entries to zero. Write $R$ for the complementary principal submatrix. In $T_0$ retain the diagonal on $I$ and the entire block $R$, setting all other entries to zero. For row sums of off-diagonal squares $r_i'=\sum_{j\ne i}|T_{ij}|^2$ we have $\sum_i(r_i')^2\le D/t^4$. Thus

$$
 \|T-T_0\|_{\rm F}^2\le2\sum_{i\in I}r_i'\le2\sqrt{kD}/t^2,
 \qquad \|d_{1:k}-\alpha_{1:k}\|_2=O(k^{1/4}t).
$$

The Frobenius error is also $O(k^{1/4}t)$. Write $M_k=\sum_{i\le k}d_i$. Then

$$
 d_{k+1}\le B_k+O(t),\qquad M_k\le A_k+O(k^{3/4}t),\qquad
 M_kd_{k+1}\le A_k B_k+O(\sqrt t).
$$

For the last estimate use $A_k\le\sqrt k$, $B_k\le1/\sqrt{k+1}$ and $k\le1/t$.

## Retaining the product of two size bounds

All arrays from $T$ or $T_0$ have Euclidean norm at most $1+23t^7$, whose sixth power is below two. In mixed terms of $G(T_0)$ designate one vertex on $I$ and another in $R$ in at most 56 ways. On the others retain the full absolute array. The first chosen factor has one-norm $M_k$, the second has supremum norm at most $d_{k+1}$ by positivity. The six-form estimate in the shift proof gives

$$
 G(T)\le F(c_I)+G(R)+112 A_k B_k+O(\sqrt t).
$$

For the head use the clipping inequality with $\tau=t d_{k+1}$. After deleting the leading entry and dividing by $t$, the clipped array is $(c-d_{k+1})_+$, supported on $I$. In going from this array to $c_I$, telescope the eight factors. The difference factor has supremum norm at most $d_{k+1}$. Choose any other factor for its one-norm, at most $M_k$. The cost is at most $16M_kd_{k+1}$. The sorted clipped tail from label one is bounded pointwise by the first $k$ entries of $d$ in those positions. This array lies within $O(k^{1/4}t)$ of the analogous head $\alpha^{\rm head}$. Consequently

$$
 F(c_I)-\mathcal S(a)/t^8
 \le F(\alpha^{\rm head})+16 A_k B_k+O(\sqrt t).
$$

Using a supremum norm and a one-norm together here keeps the cut error quadratic in amplitude size.

## Moving the remaining spectrum

Let $\rho$ be the ordered spectrum of $R$. Interlacing gives $\rho_i\ge q_{i+k}\ge\alpha_{i+k}$. Discarding nonnegative squares in the matrix norm gives

$$
 \begin{aligned}
 \|\rho-\alpha_{>k}\|_2^2&\le\|\rho\|_2^2-\|\alpha_{>k}\|_2^2\\
 &\le\|q\|_2^2-1+H_k-\|d_{1:k}\|_2^2
 =O(t^7+k^{1/4}t).
 \end{aligned}
$$

Thus the distance is $O(t^{3/8})$. Apply the definition of $D_*$ to the normalized vectorization of $R$ in the original registers. Since $R$ is positive semidefinite its Schmidt amplitudes before normalization are $\rho$. Using the sorted spectrum starting at zero gives

$$
 G(R)\le F(\rho)+\|R\|_{\rm F}^8D_*
 \le F(\rho)+(1-H_k)D_*+O(t^{3/4}).
$$

This holds also for $R=0$, and uses $(1-H_k)^4\le1-H_k$. Replacing $\rho$ by $\alpha_{>k}$ costs $O(t^{3/8})$. Moving this tail to start at label $k+1$ costs at most $16(k+1)B_k^2$ in $F$, since the one-norm change is at most $2(k+1)B_k$ and all entries are bounded by $B_k$. Again apply the six-form estimate. Call the resulting array $\alpha^{\rm rest}$. By nonnegative coefficients $F(\alpha^{\rm head})+F(\alpha^{\rm rest})\le F(0,\alpha)$. We conclude, with a uniform error, that

$$
 \frac{G(N)-F(\lambda)}{t^8}\le
 D_*-D_*H_k+128A_k B_k+16(k+1)B_k^2+O(t^{3/8}).
$$

Empty heads are allowed. The distinction between the original labels and a list starting at zero enters both the clipping and the last shift.

## A dyadic choice with a uniform error

Let $n=\lfloor\log_2(1/t)\rfloor$ and use $k=2^j$ for $0\le j\le n$. Let $e_0=\alpha_1$ and for $j\ge1$ let $e_j$ be the Euclidean norm on indices $2^{j-1}+1,\ldots,2^j$. Then $\sum e_j^2\le1$. Monotonicity and Cauchy–Schwarz give

$$
 B_{2^j}\le\sqrt2\,2^{-j/2}e_j,\qquad
 A_{2^j}\le\sum_{l\le j}2^{l/2}e_l .
$$

The sum over cuts of $(k+1)B_k^2$ is at most four. The sum of $A_k B_k$ is at most $\sqrt2/(1-2^{-1/2})$ by grouping by $j-l$ and using $\sum_l e_{l+m} e_l\le1$ for each lag $m$. Some cut therefore has total positive cut cost at most $683/(n+1)$. This gives an error $O(1/\log(1/t))$ with no dependence on a lower bound for $D_*$.

## A power estimate by retaining the mass of the head

If $D_*=0$ then $D(t)=0$ identically. Otherwise let

$$
 \epsilon_0=(D_*/512)^2,\qquad \gamma=\log_2(1+\epsilon_0/2)>0 .
$$

Suppose a dyadic cut satisfies $kB_k^2\le\epsilon_0 H_k$. Since $A_k\le\sqrt{k H_k}$, its two positive costs are together at most

$$
 (128\sqrt{\epsilon_0}+32\epsilon_0)H_k\le D_* H_k .
$$

The negative mass term absorbs them. If no cut satisfies the test, at every dyadic $k\ge2$ up to $2^n$ we have

$$
 H_k-H_{k/2}\ge(k/2) B_k^2>\epsilon_0 H_k/2.
$$

Thus $H_1\le(1-\epsilon_0/2)^n\le(1+\epsilon_0/2)^{-n}\le 2^\gamma t^\gamma$. Use the empty cut $k=0$, whose cost is just $16\alpha_1^2=16H_1$. The two cases give an upper bound $D_*+O(t^\gamma)$ since $\gamma<3/8$. All estimates hold before taking suprema over dimensions.

Restore the normalization $(1+t^2)^4$ and bound the two-frame purity by the larger one-frame purity. Together with the flag lower bound this proves

$$
 0\le (1+t^2)^4D(t)/t^8-D_*
 \le O\!\left(\min\{t^\gamma,1/\log(1/t)\}\right).
$$

For $D_*=0$ choose any positive exponent. The power bound is existential without information on $D_*$. The logarithmic estimate provides a bound independent of its value. In particular the normalized worst excess tends to $D_*$, and the unscaled excess is $O(t^8)$. If a strict counterexample exists, the fourth power of the missing leading probability is the exact scale. Proving an upper bound of smaller order even on one sequence of leading probabilities tending to one, uniformly over all ranks, would imply the general conjecture.

## Reproduction and limits

In the code directory run **node 206-check.cjs**, **node 209-check.cjs**, **node 210-check.cjs** and **python -B dyadic-cut.py**. The third program checks seven basis partitions, 7,182 plane pairings, 912 adjacent derivatives, 3,648 compressions, 320 clipped sorts, 360 positive semidefinite examples, 7,920 principal submatrices and 7,560 shift or clipping tests. The Python check tests the dyadic estimates separately. The finite calculations test implementation details. Uniformity in the limiting assertion rests on the dimension-free inequalities.
