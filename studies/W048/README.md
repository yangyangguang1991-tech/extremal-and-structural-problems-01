# Compression, leading amplitudes and physical orbits at rank eighteen

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W048 · First edition

This study distinguishes the choice of a support from the assignment of amplitudes to that support and from physical equivalence of the resulting states. The physical classification at rank eighteen assumes a specified spectrum.

## Scope of the combined argument

The criterion through rank seventeen does not cover rank eighteen. The argument at rank eighteen treats directions transverse to the span separately from the finite calculation inside the span.

## The equality criterion for matched states

The appendix classifies all nonnegative matched arrangements at rank eighteen by an exact loss formula. Its four-block criterion concerns matched states. The physical optimization in the main text uses additional hypotheses.

[Equality in binary cube rearrangement at support size eighteen](../../articles/PC-ESP-01-A048/rank-eighteen.md) | [PDF](../../articles/PC-ESP-01-A048/rank-eighteen.pdf) | [TeX](../../articles/PC-ESP-01-A048/rank-eighteen.tex)

## Articles and computations

The notation and programs in the main text follow A048. Each article below links to its complete argument, sources and reproduction instructions.

- [A048 · Optimal Schmidt matchings and exactly two local Clifford orbits at rank eighteen](../../articles/PC-ESP-01-A048/README.md) · [Full text](../../articles/PC-ESP-01-A048/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A048/code/README.md)
- [A046 · Sorting an affine cube sum and comparing its derivatives](../../articles/PC-ESP-01-A046/README.md) · [Full text](../../articles/PC-ESP-01-A046/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A046/code/README.md)
- [A047 · A leading-amplitude test for optimal stabilizer purity at any Schmidt rank](../../articles/PC-ESP-01-A047/README.md) · [Full text](../../articles/PC-ESP-01-A047/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A047/code/README.md)

## Main text

**Abstract.** For an arbitrary nonnegative multiset an optimal arrangement for the binary affine cube sum has support affinely equivalent to an initial segment. All weights can be aligned at ranks at most seventeen or with distinct positive values. In a leading-amplitude region this classifies physical optimizers up to local Clifford operations. A rank-eighteen spectrum has exactly two such orbits. We prove exhaustion by checking 62 binary directions and treating all exterior directions analytically.

## Two kinds of equality

We first analyze permutations alone, with no spectral restriction. The physical statement uses $t\le1/5$ and $(r+2/7)t^4\le1/4$, where $r$ counts positive amplitudes and $t$ is the Euclidean norm of the tail divided by its leading counterpart. We include the comparison from [companion note PC-ESP-01-A046](../../articles/PC-ESP-01-A046/paper.md) and [companion note PC-ESP-01-A047](../../articles/PC-ESP-01-A047/paper.md) before using its equality conditions.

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

[Nistal's rearrangement theorem for integer orders at least two](https://raw.githubusercontent.com/n1stal/conjecture-lab/7dca1f9cd67dd76c19b86631da162b494a3bd705/research/schmidt-reference-renyi/README.md) gives optimal sorting for simultaneous computational relabelings. We give the order-two proof used here, with its equality condition. For $h\ne0$ use the highest set bit of $h$ to split the pairs $y,y+h$, taking representatives in the linear complement $H$ with that bit zero. Move the larger amplitude to $y$. Set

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

This step also appears in [companion note PC-ESP-01-A070](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A070/paper.md). In total dimension $D_*$ put $h_P=\langle\psi,P\psi\rangle^2$. Pauli orthogonality gives $\sum h_P=D_*$ and $\sum h_P(1-h_P)=D_*\epsilon$. Labels with $h_P>1/2$ commute pairwise since anticommuting expectations have sum of squares at most one. Extend them to a maximal commuting label group of size $D_*$. The internal sum of $h_P$ divided by $D_*$ equals the sum of squared probabilities in its joint eigenbasis by character orthogonality. This sum is at least $1-2\epsilon$ since each external $h_P\le2h_P(1-h_P)$. Choose $\Omega$ with the largest probability $1-m$. Thus $m\le2\epsilon<1/3$.

Let $b=4m(1-m)$. Internally $h_P\ge1-b$. Outside, $h_P\le\min(1/2,b)$ by anticommutation with some internal label. The internal sum of $1-h_P$ and external sum of $h_P$ are equal, each at least $D_*b/2$ because the remaining probabilities have sum of squares at most $m^2$. It follows that $\epsilon\ge b(3/2-b)/2$ and $\epsilon\ge b(1-b)$. The first right side exceeds $1/6$ throughout $[3/10,1]$ by concavity. Hence $m<1/10$ and the second estimate proves the claim.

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

## How the rank enters

Let $p_i$ be the diagonal of the support projection of $B$. For $p_i>0$, Cauchy–Schwarz gives $(B^4)_{ii}\ge(B^2)_{ii}^2/p_i$ and hence $(B^4)_{ii}-a_i^4\ge R_i^2/p_i$. Zero $p_i$ give zero rows. As $\sum p_i\le r$, we have $(\sum R_i)^2\le rD$. Therefore

$$
 U_*^2\le\sqrt{rD}+2\zeta,\qquad
 U_*^4\le (r+4/k)(D+k\zeta^2)\quad(k>0).
$$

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

## A rank-dependent sufficient condition

For $t\le1/5$ impose

$$
 (r+2/7)t^4\le1/4 .
$$

The preceding fourth-power argument, also used in [companion note PC-ESP-01-A051](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A051/paper.md), gives $L\le H/7$ with $H=D+14\zeta^2$. Use $U_*^4\le(r+2/7)H$ and let $c=\sqrt{r+2/7}\,t^2\le1/2$. Since $56(4/3)^{3/2}/\sqrt7<163/5$, the off-diagonal excess satisfies

$$
 G(N)-F(a)\le
 \left[\frac{14+112x}{7}+\frac{163}5tc+\frac{224}9c^2\right]H
 \le\frac{1091}{90}H .
$$

Subtract this from the diagonal gain. We have $61/5-1091/90=7/90$ and $\zeta\le4/625$. Therefore whenever $G(N)\ge1$ a Clifford conjugation gives

$$
 F(\lambda)-G(N)\ge\tfrac{22}5\zeta+\tfrac7{90}D .
$$

When $G(N)<1$ the comparison is already strict. Equality forces $s=1$, $v=0$ and $B$ diagonal. Hence after separate Clifford operations both marginals are diagonal, with arrangement maximizing $F$, and the two compressed fourth tensors coincide.

For comparison, the smaller range $rt^4\le1/10$ gives a useful stronger loss. Use $H'=D+6\zeta^2$, $L\le H'/3$ and $c'=\sqrt{r+2/3}\,t^2\le8/25$. The bracket becomes $(14+112x)/3+(448/9)tc'+(224/9)(c')^2\le7434/625$. Even using twelve in place of $61/5$ in the diagonal gain yields $F(\lambda)-G(N)\ge5\zeta+D/10$ in the localized case.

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

## A rank-eighteen spectrum

On five qubits per register, append fourteen zeros to

$$
 A=(200,10,10,10,\ 9,8,8,8,\ 7,6,6,6,\ 5,5,5,4,\ 3,2)
$$

and normalize. Form $B$ by swapping positions 16 and 18. The squared tail before normalization is 834, giving $t^2=834/40000$ and $18t^4\le1/10$. Thus $A$ is globally optimal. In direction two the unequal-pair representatives are

$$
 \{0,4,8,13,16,17\}.
$$

All six sum to zero and no four distinct ones do, since the remaining two would coincide. The parity test is vacuous on distinct quadruples. Any of the 64 subsets of swaps gives an optimizer, including $B$. Their common normalized purity is

$$
 320166152309275163/347534329548848642 .
$$

The six positive amplitudes occurring just once, $200,9,7,4,3,2$, have locations

$$
 (0,4,8,15,16,17)\quad\text{and}\quad(0,4,8,15,18,17)
$$

in the two arrangements. The binary sums are two and zero respectively. If a local Clifford relates the physical states it maps each of these simple marginal eigenvectors to its counterpart up to phase. Pulling back an output bit character gives a signed Pauli with expectation of modulus one on the corresponding input coordinate vectors. That Pauli is diagonal. Hence each output bit is an affine function of the input bits there. This preserves a zero sum of six points, and so does the inverse. The two states are inequivalent even with extra spectator dimensions.

Each of the six possible swaps moves exactly one of these marked locations. Equal swap parity means the difference of the two swap masks respects the unique nonempty affine relation on the six representatives. It therefore extends affinely. This splits the 64 arrangements into two classes of 32.

## Exhaustion beyond the 64 arrangements

We prove that no further orbit can arise, including on larger registers. In reversing a sorting sequence we only have to consider the two weighted representatives $A,B$. This follows by induction if every equality-preserving reverse step from either is affinely equivalent to one of them. Passing to such a representative is legitimate because the pair map and the parity condition are invariant under affine coordinate changes. Outside the support difference span the quotient is injective and the extension is automatic as before.

Within the span take each of its 31 nonzero directions $h$. Form $E$ from the lower member of every unequal pair. In binary arithmetic let $R$ have rows $(1,y)$ for $y\in E$ and $Q$ have incidence rows for every four distinct members of $E$ with zero sum. Then $QR=0$. The dimension of admissible masks modulo affine restrictions is

$$
 |E|-\operatorname{rank}Q-\operatorname{rank}R .
$$

This number is zero in 59 cases. The complete list of remaining cases is

$$
 \begin{array}{ccl}
 \text{representative}&h&E\\
 A&2&0,4,8,13,16,17\\
 B&1&0,4,8,14,16,18\\
 B&2&0,4,8,13,16,17 .
 \end{array}
$$

Here is a reproducible finite proof of the table. For each direction retain $i$ if $i<i+h$ in integer order and its weight differs from that of $i+h$. Encode the row of $R$ by $32+i$ in integer arithmetic. Loop over the four-element subsets and retain their incidence masks only if the four labels sum to zero. For each matrix insert rows by canceling the highest set bit against an existing pivot or recording a new pivot at that bit. The pivot counts give the ranks. The included **all-orbits.py** implements this enumeration, checks the table and checks that all three rows have six representatives, no four-point relation and affine rank five.

Thus the only extra coset is represented by a single swap. In direction two use the pair $16,18$, interchanging $A$ and $B$. In direction one from $B$ swap $16,17$ and call the result $C$. Number bits from zero at the low end. The linear map $\phi$ exchanging bits zero and one and then adding bit four into bit zero gives $C_i=A_{\phi(i)}$ at all 32 labels. This closes the induction. Both orbit types occur and they exhaust all optimizing states. The argument continues to hold with any leading value at least 200, with the normalized purity changing accordingly.

## Reproduction

Run **node 207-check.cjs** for six spectra with equal and unequal register sizes. It checks 4,595,712 Pauli terms and twelve loss comparisons in the smaller range. Run **python -B 207-independent.py** for separate counts by origin multiplicity and direct affine-map purities. Run **python -B rank-constant.py** for the new rational endpoints, including the margin $7/90$. All commands start in the code directory. The tests verify finite cases of the analytic comparisons.

Run **node 208-check.cjs** for the split-pair and initial-segment checks, 3,012,534 low-rank tie-pattern and direction combinations, 1,395 distinct unequal-pair sets and the 64 explicit arrangements. Run **python -B all-orbits.py** for the exhaustive two-orbit test. The standard-library Python code uses assertions, so optimization must be disabled.

## Additional arguments and certificates

### [A047](../../articles/PC-ESP-01-A047/paper.md)

### What the criterion tests

For normalized leading probability $p_0$, one has $t^2=(1-p_0)/p_0$. At $t=1/5$ the largest integer rank allowed by this particular bound is 155. No lower bound on a positive tail amplitude is needed. For example the relative list $(60,7,6,5,4,3,2,2,1)$ has tail sum of squares 144 and $t=1/5$. The normalized maximum purity is $7035375557317/8187138146304$.

The derivative estimate of [companion note PC-ESP-01-A046](../../articles/PC-ESP-01-A046/paper.md) appears above under **A derivative comparison on ordered amplitudes**. For the physical equality cases see [companion note PC-ESP-01-A048](../../articles/PC-ESP-01-A048/paper.md). A stronger rank range via a different estimate involving the tail sum is developed in [companion note PC-ESP-01-A052](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A052/paper.md). This is a sufficient condition for the [E27 problem](https://openquantumproblems.com/p/E27).

## Attribution within the study

**A046 and A047.** Compression and the equality condition on four points enter the leading-amplitude test. The derivative estimate is separate from the earlier sorting result cited in the articles.

**A046 and A048.** Sorting does not count physical orbits. At rank eighteen the proof also enumerates the span and treats exterior directions.

**A047 and A048.** The rank-eighteen application uses a leading-amplitude condition. The test through rank 155 is separate. The two-orbit count concerns only the specified spectrum.

## Related material

These articles in the same volume share arguments or background with this study.

- [A050 · The worst purity excess near product states and a power bound on convergence](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A050/paper.md)
- [A052 · A tail-sum criterion and optimal matchings through rank 1475 near product states](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A052/paper.md)
- [A054 · Long Schmidt tails and the critical norm exponent four thirds](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A054/paper.md)
