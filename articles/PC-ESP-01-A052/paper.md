# A tail-sum criterion and optimal matchings through rank 1475 near product states

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A052

**Abstract.** Scale the largest Schmidt amplitude to one and let $t,\sigma$ be the Euclidean norm and the sum of the remaining amplitudes. If $t\le1/5$ and $t(2+\sigma)\le1.936$, the sorted matching maximizes order-two stabilizer purity in arbitrary finite qubit registers. For largest normalized probability at least $25/26$ this covers every rank through 1475. We classify equality, give a stability estimate and compute two endpoint examples with distinct positive amplitudes.

## Scope of the rank statement

For rank $r$ we have $\sigma\le\sqrt{r-1}\,t$. Thus $t\le1/5$ and $(r-1)t^4\le(1.936-2t)^2$ suffice. At $t=1/5$ the bound on $r-1$ is $1474.56$. Higher ranks can still satisfy the tail condition. For example every finite list $(1,1/8,1/16,\ldots,2^{-j})$, $j\ge3$, has $t^2\le1/48$ and $\sigma\le1/4$. The tail sum can be arbitrarily large at fixed $t$ over unrestricted ranks, so the fixed-probability reduction of [companion note PC-ESP-01-A049](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A049/paper.md) does not settle the general case from this theorem.

We include the derivative and one-frame arguments of [companion note PC-ESP-01-A046](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A046/paper.md) and [companion note PC-ESP-01-A047](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A047/paper.md), and the count by diagonal preimages from [companion note PC-ESP-01-A051](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A051/paper.md).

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

## A sharp fourth-power loss

Let $B$ be any finite positive semidefinite matrix. Put $a_i=B_{ii}$, $R_i=\sum_{j\ne i}|B_{ij}|^2$, $D=\operatorname{Tr}B^4-\sum a_i^4$, $L_B=\sum_{i\ne j}|B_{ij}|^4$, $U_B^2=\sum R_i$ and $h_B=\operatorname{Tr}B$. We claim

$$
 D\ge7L_B,\qquad U_B^6\le h_B^2(D-6L_B).
$$

Set $X=\sum a_i^2R_i$, $Z=\sum R_i^2$ and $Y=\sum_{a_i>0}R_i^3/a_i^2$. Zero diagonal entries force zero rows. In the spectral measure of coordinate $i$, Hölder gives $(B^2)_{ii}^3\le a_i^2(B^4)_{ii}$ by writing $\lambda^2=\lambda^{2/3}(\lambda^4)^{1/3}$. Expand $(a_i^2+R_i)^3$ to get $D\ge3X+3Z+Y$.

By positivity $|B_{ij}|^2\le(a_i^2+a_j^2)/2$, giving $X\ge L_B$. Also $Z\ge L_B$ and $Z^2\le XY$. If $L_B>0$ we obtain $D\ge3X+3L_B+L_B^2/X\ge7L_B$. Finally $U_B^6\le h_B^2Y$ by Hölder and $Y\le D-6L_B$. Both statements are immediate for $L_B=0$. A direct sum of equal positive multiples of the all-ones two-by-two matrix attains both bounds. Thus seven is sharp, and with the prefactor one the subtraction coefficient six cannot be increased.

## A tighter localization for competitors

Assume $0<t\le1/5$ and $G(N)\ge F(\lambda)-2t^8$. At this step also assume $G(N)\ge1$, verified below for the spectra in question. The origin estimate from the affine maps improves as follows. Let $H'=D+14\zeta^2$, so $L\le H'/7$. The off-diagonal contribution hitting zero is bounded by

$$
 (14+84W^2)L+56W^3U_*^2\sqrt L
 \le2.64H'+44t^5\sqrt{H'}\le7H'+121t^{10}
$$

using $U_*\le W\le2t/\sqrt3$. For maps missing the origin just bound the full nonnegative sum by $W^8\le(4/3)^4t^8$ using the complementary affine bases. Together with the diagonal comparison this gives

$$
 G(N)-F(\lambda)\le9t^8-4(D+\zeta),\qquad D+\zeta\le3t^8.
$$

Indeed $(4/3)^4+121/25<9$, $61/5-7>4$ and $5.5-98\zeta\ge4$ from $\zeta\le4/625$.

Set $w=1.0002t$ and $d=14-28.2t^2$. Then $W^2\le t^2+6t^8\le w^2$. At each end of the majorization segment the leading amplitude is at least $1-3t^8$ and the tail has norm at most $w$. For the ordered diagonal this follows from $W$ and for the eigenvalue list from its definition. Thus the full segment satisfies the same bounds. We have

$$
 14(1-3t^8)^4-\tfrac{14}{12}w^4-28w^2\ge d
$$

by $(1-3t^8)^4\ge1-12t^8$ and $t\le1/5$. Interlacing gives $\sum(\beta_i^4-\lambda_i^4)\le4w^3\zeta$ again since $\|B\|_{\rm F}\le W$. Applying the derivative comparison at coefficient $d$ gives

$$
 F(\lambda)-F(a)\ge (6-4dw^3)\zeta+dD\ge5.5\zeta+dD.
$$

## Four off-diagonal counts

Let $N$ be a positive semidefinite matrix indexed by binary labels. Write $G(N)=\pi(\operatorname{vec} N)$, $a_i=N_{ii}$, $h=\sum_i a_i$, and extend $a$ to the product group by zero outside the diagonal $K$. Set $e_{ij}=|N_{ij}|\mathbf1_{i\ne j}$, $U^2=\sum e_{ij}^2$ and $L=\sum e_{ij}^4$. Taking magnitudes gives $G(N)\le F(a+e)$.

For any such nonnegative arrays supported on and off the diagonal, the preimage of $K$ under an affine cube map is empty or an affine subspace. Hence

$$
 F(a+\tau e)-F(a)=\tau^4 C_4+\tau^6 C_6+\tau^7 C_7+\tau^8 C_8 .
$$

Count domain vertices with multiplicity in the image. To state the resulting bound, set $E(a)=\sum_{x,u,v}a_x a_{x+u}a_{x+v}a_{x+u+v}$. Then

$$
 \begin{aligned}
 C_4&\le14 E(a)L,\qquad E(a)\le h^2\|a\|_2^2,\\
 C_6&\le28h^2 U^2L,\qquad C_7\le8h U^5\sqrt L,\qquad C_8\le U^8.
 \end{aligned}
$$

For four off-diagonal positions, choose the diagonal plane in fourteen ways. Given the four images $x,x+u,x+v,x+u+v$, the other plane uses $y,y+u,y+v,y+u+v$. Hölder bounds the sum over $y$ by $L$. Fixing two vertices in the first plane and using Cauchy–Schwarz on the other two proves the bound on $E(a)$.

For six, the two diagonal vertices have 28 choices. Give them images $x,y$ with $z=x+y$. Along this direction the other six positions form three pairs with starting images $u,v,x+u+v$ and difference $z$. Write $f_z(u)=e_u e_{u+z}$. The sum for those pairs is at most

$$
 \sum_{u,v}f_z(u)f_z(v)f_z(x+u+v)\le\|f_z\|_1\|f_z\|_2^2\le U^2 L
$$

by Cauchy–Schwarz, including $x=y$. Sum with weights $a_xa_y$.

For seven, fix the single diagonal vertex and its image $x$. Put $b_z=e_{x+z}$. The sum over the remaining images obeys

$$
 \sum_{u,v,w}b_u b_v b_w b_{u+v} b_{u+w} b_{v+w} b_{u+v+w}
 \le U^5\sqrt L .
$$

Split off the first three factors for Cauchy–Schwarz. Their squared sum is $U^6$. In the other sum substitute independent coordinates $p=u+w,q=v+w,l=u+v+w$. It gives $U^2\sum_{p,q}b_{p+q}^2b_p^2b_q^2\le U^4 L$. There are eight choices of the designated vertex.

For eight, the four vectors of Hamming weight at most one and their complement form two affine bases. Images on either basis can be prescribed independently within that basis. Cauchy–Schwarz gives $C_8=F(e)\le U^8$. In the same way $F(a+e)\le(\|a\|_2^2+U^2)^4$.

## Separating the origin

Write

$$
 N=\begin{pmatrix}s&v^\dagger\\v&B\end{pmatrix},\quad
 T=\operatorname{Tr}B,\quad A^2=\sum_{i>0}a_i^2,\quad W^2=A^2+U^2 .
$$

Put $D=\operatorname{Tr}B^4-\sum_{i>0}a_i^4$, choose $\delta\ge\|v\|_2^2$ and put $Q=D+20\delta^2$. Since $L\le L_B+2\delta^2$ and $D\ge7L_B$ we have $Q\ge7L$ and $Q-6L\ge D-6L_B+8\delta^2$. Moreover

$$
 \begin{aligned}
 U^2&\le T^{2/3}(D-6L_B)^{1/3}
       +(\sqrt\delta)^{2/3}(8\delta^2)^{1/3},\\
 U^6&\le(T+\sqrt\delta)^2(Q-6L)
 \end{aligned}
$$

by the previous fourth-power inequality and Hölder.

Let $J,J'$ be the parts of $F(a+e)-F(a)$ hitting and missing the origin respectively. The four counts give

$$
 \begin{aligned}
 J\le{}&14(s^4+6s^2A^2+4sTA^2)L+
            28(s^2+2sT)U^2L+8sU^5\sqrt L,\\
 J'\le{}&\min\{14T^2 A^2L+28T^2U^2L+8TU^5\sqrt L+U^8,\ W^8\}.
 \end{aligned}
$$

For four off-diagonal positions the remaining plane has four zeros, two zeros with two equal nonzero images, or one zero with three nonzero images if it hits zero. In the last case fix a nonzero image and apply Cauchy–Schwarz. This gives the three terms with coefficients $1,6,4$. With six off-diagonal positions at least one of the two diagonal images must be zero in $J$, and with seven the sole diagonal image must be zero. Setting $a_0=0$ in the four counts bounds $J'$.

For $s\le1$ and $L>0$ take $p=U^2/W^2$, $y=\sqrt{Q/L-6}\ge1$ and any $w\ge W$, $z\ge W(T+\sqrt\delta)$. Then

$$
 \begin{aligned}
 (G(N)-F(a))/L\le{}&14(1+6w^2+4wz)+8wz\,y\\
 &+z^2\min\{14+(14+8y+y^2)p,\,y^2/p^3\}.
 \end{aligned}
$$

Indeed $84A^2+28U^2\le84W^2$, the terms linear in $T$ here combine to $56TW^2$ and $U^3\le(T+\sqrt\delta)y\sqrt L$. For the alternate bound use $W^8=W^2U^6/p^3$. The ratio $p$ in this calculation measures the off-diagonal share of the squared norm after the origin has been removed.

## Applying the tail-sum hypothesis

The hypothesis is $t\le1/5$, $t(2+\sigma)\le1.936$, where $\sigma=\sum_{i>0}\lambda_i$. For $t>0$ interpolation gives $\sum_{i>0}\lambda_i^4\ge t^6/\sigma^2$. The two-point terms in $F$ therefore give

$$
 F(\lambda)\ge1+14t^6/\sigma^2\ge1+(14/1.936^2)t^8>1+2t^8 .
$$

Thus every competitor to which we apply the localization bound has $G(N)>1$. Use the separated-origin estimate with $\delta=\zeta$, $U=U_*$, $T=\sigma+\zeta$, $Q=D+20\zeta^2$ and

$$
 z=1.937-2t,\qquad W(T+\sqrt\zeta)\le1.0002(1.936-2t+3t^9+\sqrt3\,t^5)\le z.
$$

The last comparison follows by bounding the positive errors at $1/5$ and $\sqrt3\le7/4$. For $L>0$ it remains to prove, with $p=U^2/W^2$, $y=\sqrt{Q/L-6}$,

$$
 z^2\min\{14+(14+8y+y^2)p,\ y^2/p^3\}
 \le(d-1/12)(6+y^2)-14(1+6w^2+4wz)-8wzy .
$$

For fixed $p,y$ the right minus left is concave in $t$. Its quadratic coefficient is at most

$$
 -28.2(6+y^2)-84(1.0002)^2+112(1.0002)+16(1.0002)y<0
$$

for $y\ge1$, after dropping a nonpositive term. It suffices to check $t=0,1/5$.

## A polynomial sign test

Let $V$ be a quadratic polynomial in $y$ and $Z>0$ a constant. Put $b=14+8y+y^2$. To show $Z\min(14+bp,y^2/p^3)<V$ it suffices that for $y\ge1$

$$
 V-14Z>0,\qquad V(V-14Z)^3-y^2 b^3 Z^4>0 .
$$

For $p<(V-14Z)/(bZ)$ use the increasing term, and otherwise use the decreasing term. Each polynomial has degree at most eight. To verify signs, put $x=y-1$ and recover power coefficients from the values at $x=0,\ldots,8$ by Newton interpolation. Specifically, multiply the initial forward difference of order $j$ by $\binom{x}{j}$ and sum. The coefficients of $V-14Z$ are nonnegative with positive constant. The second polynomial has positive coefficients after substituting $x=1+u$ for $u\ge0$.

For $0\le x\le1$ replace each $x^k$ by Bernstein coefficients $\binom jk/\binom8k$ at positions $j=0,\ldots,8$. If all coefficients are positive, positivity follows from the nonnegative basis with sum one. Otherwise bisect. Replacing each adjacent pair by its arithmetic mean repeatedly gives a triangle of rows. The left edge from top to bottom and the right edge from bottom to top give the two new coefficient lists. This follows by substituting $x=u/2$ and $x=(1+u)/2$ in the Bernstein basis. The standard-library program **trace-bounds.py** performs all these operations with rational numbers and stops with an error on an unresolved interval.

Take $V$ equal to the right side of the comparison and $Z=z^2$ at each endpoint. The check requires three terminal intervals at $t=0$ with maximum depth two, and one interval at $t=1/5$. This proves the estimate on the full continuous range.

## Stability and the optimal states

We have $G(N)-F(a)\le(d-1/12)Q$, including the trivial case $L=0$. Since $Q=D+20\zeta^2$ and $20d\zeta\le280\cdot3/5^8<1/2$, subtraction gives

$$
 G(N)\ge F(\lambda)-2t^8
 \quad\Longrightarrow\quad
 F(\lambda)-G(N)\ge5\zeta+D/12
$$

in the Clifford coordinates just chosen. Below this threshold the frame is already strictly suboptimal. Equality forces $\zeta=0$, hence $v=0$, and $D=0$, hence $B$ is diagonal. The diagonal arrangement must maximize $F$. The case $t=0$ is rank one. Here $G(N)=1$ requires a stabilizer product by the localization proof with zero deficit and gives the same conclusion.

The normalized maximum is $F(\lambda)/(1+t^2)^4$. For an unnormalized two-sided purity at least $F(\lambda)-\epsilon$ with $0\le\epsilon\le t^8$, each one-frame value is at least $(F(\lambda)-\epsilon)^2/F(\lambda)\ge F(\lambda)-2\epsilon$. Consequently separate Clifford choices give $5\zeta+D/12\le2\epsilon$ on both sides. This statement measures the individual positive matrices. It provides no distance estimate for the joint phases or matching permutation. At exact equality the following argument from [companion note PC-ESP-01-A048](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A048/paper.md) handles those choices.

## When a compression can be undone by an affine map

Put $I_r=\{0,\ldots,r-1\}$, using zero high bits. A maximizing arrangement is equivalent to equality at every step of any compression sequence ending in sorted order. One such sequence suffices. If the exchange bits on $E$ extend to an affine function $s$ on $H$, the invertible affine map

$$
 y+\tau h\longmapsto y+(\tau+s(y))h
$$

performs the step. Pairs of equal weights can be swapped freely. For support alone we only need agreement on the pairs with just one positive member, called split pairs below.

Here are two extension facts for scalar or vector values over the binary field, assuming preservation of zero sums of four labels.

- On $I_r$ and its affine copies every such function extends affinely. For nonempty support subtract the value at zero and prescribe the images of the coordinate unit vectors present. Any other point $x$ of weight at least two has a set bit $e$ with $0,e,x+e,x$ in the segment. Induct on the weight. A bijection between two affine copies therefore extends to an affine isomorphism of their spans since its image spans the target and the dimensions agree.
- On a set of affine dimension at most three all minimal affine dependencies have even size at most five, hence size four. Every dependency is a sum of minimal ones by removing their supports successively. The condition therefore respects every dependency and prescribing images on an affine basis gives an extension. One further point outside the span can be assigned arbitrarily. A full four-space minus one point is also covered by the first fact after translating the missing point to the last position.

## Optimal supports and low ranks

Reverse a sorting sequence from $I_r$. Suppose the current support is an affine copy of $I_r$. Use coordinates in which it is the initial segment. Changing coordinates induces an affine bijection of the quotient along the exchange direction. Exchange bits are functions of the unordered pairs, so this change preserves the four-point test even if it changes which endpoint has the smaller integer label.

If the direction is outside the difference span, projection is injective on the segment and the split pairs project onto an affine copy of the segment. Otherwise let $2^k$ be the highest set bit of the direction. In blocks of length $2^{k+1}$ only the single partially filled block can have split pairs. If it holds $m\le2^k$ labels the lower representatives are its first $m$ positions. If $m>2^k$ they are the $y$ in the low $k$ bits with

$$
 y+(h\bmod 2^k)\ge m-2^k ,
$$

using binary addition on the left. This is a translate of a final segment, hence of an initial segment after adding the all-ones vector. Extend the exchange bits on the split pairs to an affine function and use the displayed shear. This completes the support induction.

When all positive values are distinct the unequal pairs project onto the projection of the entire support. Deleting the splitting bit leaves full blocks followed by at most one initial segment in the next block. Thus the same argument recovers every weight. The injective case is unchanged.

Allow now repetitions and assume inductively that the current weighted arrangement is an affine copy of the sorted one. For $r\le16$ and a direction within the difference span the quotient support has affine dimension at most three. For $r=17$ the support consists of a four-space and one additional point. A direction within the four-space gives a quotient of dimension three there with at most one further point. A direction outside that four-space but inside the full difference span projects the four-space onto a full four-space. Only the pair containing the extra point can have two positive weights, so $E$ misses at most one point. These cases allow extension on all unequal pairs. In particular for any multiset with at most seventeen positive entries every optimal arrangement is an affine copy of the sorted arrangement.

## Turning two-sided equality into a matching

The next argument needs only a unique largest positive amplitude, diagonal marginals in local Clifford coordinates, optimality of the two nonnegative diagonal arrangements for $F$ and equality $T_U=T_V$. It applies in particular to the leading-amplitude criterion. Ignore overall phase.

The supports $S,S'$ are affine copies of the initial segment by the support argument. Change Schmidt frames simultaneously within equal-amplitude blocks so that $U$ consists of coordinate columns. This does not alter the state under our conjugation convention and conjugates both tensors by the same matrix. Translate the unique leading coordinates to zero on both sides. Adjust the global phase so the first columns are both $e_0$. Local Cliffords preserve each compressed tensor since they permute the Pauli labels up to sign.

Cancel the positive amplitude factors on the active columns. With $\mathcal P_d=d^{-1}\sum_P P^{\otimes4}$ the remaining equality is

$$
 (U^\dagger)^{\otimes4}\mathcal P_{d_U} U^{\otimes4}
   =(V^\dagger)^{\otimes4}\mathcal P_{d_V} V^{\otimes4}.
$$

By character summation a matrix element of $\mathcal P_d$ is one exactly if the input labels sum to zero and the output is a common translate of the input, and zero otherwise. In row $iiii$ and column $0000$ we therefore have $1=\sum_y\overline{v_i(y)}^4$. The unit norm forces a single nonzero coordinate and its value is a fourth root of unity. The diagonal elements of the tensor identity show that the resulting bijection $S\to S'$ preserves zero sums of four labels. By the extension argument we can align both supports with the same initial segment, extending bases independently in unequal dimensions. Bit flips, swaps and controlled additions implement the required affine maps.

## Removing phases on a partial support

Write $z_x$ for the second column phase at the common label $x$ and absorb a common phase to make $z_0=1$. The tensor identity implies

$$
 \prod_{i=1}^4 z_{x_i+h}\bar z_{x_i}=1,\qquad
 \sum_i x_i=0,\qquad x_i,x_i+h\in I_r .
$$

Use inputs $0,0,y,y$ to obtain $z_{y+h}^2=z_y^2z_h^2$ whenever $y,h,y+h$ are present. Induction on the bits shows that the squares form a restricted linear character. Single-qubit phase gates $\operatorname{diag}(1,i)$ remove it. The remaining signs are $(-1)^{f(x)}$.

In each complete three-space inside $I_r$, use as inputs a plane and translate it to its complement. The sum of the eight values of $f$ is even. Identify each point with its set $J$ of nonzero bits. Since $I_r$ is downward closed, the Boolean expansion on it has coefficients $c_J=\sum_{K\subseteq J} f(K)\pmod2$ by subset inversion. For $|J|\ge3$ partition those subsets into cubes along three bits. Thus $c_J=0$. Set all undetermined coefficients outside $I_r$ to zero. A Boolean polynomial of degree at most two now gives the signs. Pauli $Z$ and controlled $Z$ gates remove them. A global sign is immaterial.

Consequently every optimizer in this regime is a local Clifford image of a nonnegative coordinate matching maximizing $F$. Conversely all such images are optimal. This includes rank one.

## Distinct amplitudes at the endpoint

For a chosen rank $r$ put $S=\sum_{j=100001}^{100000+r-2}j^2$, $H=S+m^2$ and $R=S-m^2$. Take the list

$$
 (5H,\ R,\ 2m(100000+r-2),\ldots,2m(100001)).
$$

Use $m=3674011$ at rank 1407 and $m=3766146$ at rank 1475. Both lists are strictly decreasing and positive by direct comparison. They fit in eleven qubits per side. Since $R^2+4m^2 S=H^2$ we have $p_0=25/26$ exactly. The tail products are

$$
 \begin{array}{cc}
 r&t\sigma\\
 1407&1040404954210564/693670632926900\\
 1475&44737920250249/29132042315365 .
 \end{array}
$$

At the second rank $H=29132042315365$, $R=764330928733$ and $1.535<t\sigma<1.536$. Thus the examples include the part of the theorem beyond $t(2+\sigma)\le1.9$. The code directory contains the full reduced fractions for the normalized optimal purities. Each is computed by both a Walsh transform and a digit recursion.

## Computing a truncated arithmetic progression

On $2^n$ labels let $2\le M<2^n$. Specify $f(0),f(1)$ separately, take $f(i)=A+Bi$ for $2\le i<M$ and set the rest to zero. For each vertex split its label as $2x+b$. The eight low bits form one of the sixteen affine Boolean functions on the domain. The higher bits are independent affine coordinates. Put $M=2q+l$, $l\in\{0,1\}$. On the high bits use four functions

$$
 g_0=\mathbf1_{x<q},\quad g_1=x\mathbf1_{x<q},\quad
 g_2=\mathbf1_{x=q},\quad g_3=\mathbf1_{x=0}.
$$

Then

$$
 f(2x+b)=(A+Bb)g_0+2Bg_1+
 \mathbf1_{b<l}\big(A+B(M-1)\big)g_2+(f(b)-A-Bb)g_3 .
$$

In particular the exceptional last retained coordinate at an odd cutoff is $M-1$. For subsequent splits the truncated indicator becomes $g_0+\mathbf1_{b<l}g_2$, the truncated index becomes $bg_0+2g_1+(M-1)\mathbf1_{b<l}g_2$, the cutoff indicator becomes $\mathbf1_{b=l}g_2$ and the zero indicator becomes $\mathbf1_{b=0}g_3$. Here $M$ is the current cutoff before the split. At each step expand multilinearly, keeping at most $4^8$ tuples and identifying tuples related by the 1,344 affine automorphisms of the cube. With no bits left evaluate at zero. The operation count grows at most linearly with $n$ for fixed domain size. Integer bit costs depend also on the values.

## Reproduction

In the code directory run the following commands with assertions enabled.

```
python -B trace-bounds.py
node 211-check.cjs
python -B 212-check.py
node 212-check.cjs
python -B 212-digits.py
node rank1475.cjs
python -B rank1475.py
```

The first program verifies the strengthened continuous comparison. The next two test the off-diagonal grouping and the alternative, narrower range with constant 1.9. The digit recursion checks 25 small direct sums and uses 2,981 cached states for the rank 1407 example. The last Python program reads the supplied rank 1475 Walsh transcript, recomputes the input from integer square sums and compares the reduced purity from the digit recursion. The finite examples check the values of the reference polynomial. Optimality over all local unitaries follows from the comparison proof.
