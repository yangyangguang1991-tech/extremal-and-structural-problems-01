# Optimal Schmidt matchings and exactly two local Clifford orbits at rank eighteen

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A048

**Abstract.** For an arbitrary nonnegative multiset an optimal arrangement for the binary affine cube sum has support affinely equivalent to an initial segment. All weights can be aligned at ranks at most seventeen or with distinct positive values. In a leading-amplitude region this classifies physical optimizers up to local Clifford operations. A rank-eighteen spectrum has exactly two such orbits. We prove exhaustion by checking 62 binary directions and treating all exterior directions analytically.

## Two kinds of equality

We first analyze permutations alone, with no spectral restriction. The physical statement uses $t\le1/5$ and $(r+2/7)t^4\le1/4$, where $r$ counts positive amplitudes and $t$ is the Euclidean norm of the tail divided by its leading counterpart. We include the comparison from [companion note PC-ESP-01-A046](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A046/paper.md) and [companion note PC-ESP-01-A047](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A047/paper.md) before using its equality conditions.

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

## Appendix. Equality in binary cube rearrangement at support size eighteen

**Abstract.** We classify all arrangements on a finite binary vector space with exactly eighteen positive weights that maximize the weighted affine cube count. There is one affine orbit except for a specified pattern of equalities in the first sixteen weights. In that case there are exactly two. An exact loss formula reduces the problem to a perfect matching on the first sixteen points. It yields a test on four consecutive blocks of four that allows ties across block boundaries. For nonnegative matched Schmidt states the same count applies to equivalence by local Clifford operations. The classification concerns permutations and does not assume an answer to the unrestricted local unitary optimization problem.

### 1. Statement

Order the vectors of $V=\mathbb F_2^n$, $n\ge5$, as binary integers, with the least significant bit numbered zero. Write $+$ for vector addition, including on integer labels. Ordinary integer indexing is used for consecutive intervals. For $a:V\to[0,\infty)$ put

$$
F(a)=\sum_{L:\mathbb F_2^3\to V\ \mathrm{affine}}\ \prod_{x\in\mathbb F_2^3} a(Lx).
$$

Allow all affine maps in this sum, including ones of deficient rank. We identify two arrangements under an invertible affine change of labels. Fix eighteen positive weights $c_0\ge\cdots\ge c_{17}>0$ and fill the remaining labels with zero. For the sorted arrangement $A$ use $A(i)=c_i$ on the first eighteen labels. Let $B$ exchange the entries of $A$ at labels 16 and 18, counting from zero.

**Theorem.** Divide the first sixteen sorted weights into consecutive blocks of four. Call a block of type I if it is $(a,b,b,b)$ with $a>b$, and of type II if it is $(a,a,a,b)$ with $a>b$. The numbers may differ from block to block. There are exactly two affine orbits of maximizers of $F$ if every block has one of these types and the number of blocks of type II is odd. Representatives are $A$ and $B$. In all other cases $A$ represents the only orbit. The result allows $c_{15}=c_{16}$, $c_{16}=c_{17}$ or both.

For a binary register of size $d$ and a unit vector $f$, the purity for stabilizer entropy of order two is $d^{-1}\sum_P\langle f,Pf\rangle^4$, with one Hermitian representative per Pauli class. A Pauli translates by a vector and multiplies by a binary character up to a fourth root of unity. In a fourth moment, the fourth power of the scalar is one. Summing the characters forces the four input labels to have binary sum zero, so they are $x,x+u,x+v,x+u+v$. Their translates form the other four vertices. For nonnegative amplitudes this gives $F$ divided by the fourth power of the squared norm before normalization. An injective linear embedding preserves $F$ by extension by zero, since only maps with image in the embedded space contribute. In particular this formula applies to the paired state proportional to $\sum_x a(x)|x\rangle|x\rangle$.

[Cao et al., Theorem 4 and Appendix D.1](https://arxiv.org/pdf/2403.07056v4#page=10) give the order-two expression and state the ordering principle for paired labels. [Jaime Nistal, Theorem 1](https://conjectures.nist.al/papers/schmidt-reference-renyi/paper.pdf) treats optimal ordering under simultaneous permutations at integer orders at least two. The main article gives a specific spectrum with two orbits. We give the argument in full, without using its finite direction table or its leading-amplitude hypothesis. The larger optimization problem is [E27](https://openquantumproblems.com/p/E27), discussed by [Piotr Sierant](https://arxiv.org/abs/2609.13106).

### 2. Which pair exchanges preserve the count?

Fix $h\ne0$. Represent pairs modulo $\langle h\rangle$ using the linear section whose bit at the top set bit of $h$ vanishes. For a representative $y$ let $m_y$ and $d_y$ be the half-sum and half-difference of $a(y),a(y+h)$ in that order. Sorting each pair replaces $d_y$ by its absolute value. Let $E$ be the set of pairs with unequal entries, viewed in the quotient.

An affine map to the quotient has exactly sixteen affine lifts, obtained by choosing an affine Boolean function on the three-cube. In the expansion of the sum over these lifts, a product of differences on a subset survives exactly when that subset has even cardinality and zero vector sum. Indeed, summing over the constant bit forces the first condition and the three linear bits force the second. All surviving products have coefficient sixteen. Each remaining factor is a nonnegative mean. Pair sorting cannot lower $F$.

An exchange mask $s:E\to\mathbb F_2$ taking an already pair-sorted list to a previous list preserves $F$ precisely when

$$
s(y_1)+s(y_2)+s(y_3)+s(y_4)=0
\quad\text{whenever}\quad y_i\in E,\quad \sum_{i=1}^4 y_i=0.\qquad (1)
$$

Indeed, a surviving subset has size zero, four or eight. Size four gives an affine plane, and size eight splits into two planes. On each plane the quotient images sum to zero, even with repeated images. Hence (1) suffices. If (1) fails the four labels are distinct. Map the cube onto their plane, twice over, and take differences on a complementary two-dimensional section of this map and means at the other four vertices. This gives a strictly negative term before sorting, since unequal nonnegative entries have positive mean. All changes under sorting are nonnegative, proving necessity.

Whenever two labels are inverted, sorting along their difference strictly decreases the ordinary weighted sum of the label indices. Only finitely many arrangements exist. Every maximizer can therefore be recovered from $A$ by reversing a sequence of equality steps. At each reverse step (1) applies to the mask of pairs actually exchanged. This description is invariant under affine relabeling, even if the relabeled list no longer looks sorted in integer order. We transport the swap mask on unordered pairs, without choosing a new orientation in each pair. A mask that is the restriction of an affine function on the quotient acts by the invertible affine map $x\mapsto x+s([x])h$. Such a step gives no new orbit.

### 3. Reducing to a four-dimensional space

Two elementary observations about (1) will be useful. On a subset of an affine three-space every function satisfying (1) extends affinely. To see this, augment the points by a leading coordinate one. A minimally dependent set has size at most five and even cardinality, so must have size four. Every dependence splits into such relations. On a subset of a four-space missing at most two points, (1) also suffices. The value $s(x)+s(x+u)$ depends only on $u$ whenever both points are present. For every $u,v$ one can choose $x$ with $x,x+u,x+u+v$ present, since at most six points are excluded. These differences are therefore additive, giving an affine extension.

Let $U$ be the four-space on the labels 0 through 15 and let $p=16$. We shall use representatives with the first sixteen weights fixed on $U$ and the other two weights at $p,p+v$, respectively, with $v\in U$ nonzero. Denote this arrangement by $A_v$. Thus $A=A_1$ and $B$ is affinely equivalent to $A_3$. For the latter, translation of the outer coset by 2 while fixing $U$ is a linear shear. Any common shift of the two exterior labels in $U$ can be removed in this way.

If $h$ lies outside the span of the support, projection is injective there and respects its affine relations. The mask on $U$ extends by (1), a value at $p$ can be prescribed freely, and the relation on $0,v,p,p+v$ fixes the remaining value. If $h$ lies in the span but outside $U$, projection maps $U$ bijectively to a four-space. At most two of its points can be missing from $E$ because only two exterior labels carry positive weight. The dense-set observation gives extension again.

It remains to take $h\in U$ nonzero. Restrict the exchange mask to the unequal pairs in $U$. The quotient $U/\langle h\rangle$ has dimension three. By the first observation its restriction extends to an affine function there, and then to the whole quotient by completing a basis. Compose the exchange with the corresponding shear. This restores every interior weight. On the outer coset the residual operation can only move either of the two weights by $h$ within its own pair. If $h=v$ the two exterior labels form a single pair and their difference stays unchanged. In all cases the two locations remain distinct. A common shift in the outer coset puts the first exterior weight back at $p$.

Starting at $A$ and reversing the sorting sequence, this proves by induction that every maximizer is affinely equivalent to some $A_v$. At each step we transport the next direction and its exchange mask through the affine change of labels. The fact that the relabeled weights may no longer be pair-sorted creates no additional equality assumption. We use only the already proved necessity of (1) for the transported mask.

### 4. An exact loss formula

Let $w_x=c_x^2$ for $x\in U$ and let $S(v)$ be the sum of $w_xw_{x+v}$ over the eight unordered pairs in $U$ of difference $v$. For nonzero $v$ we claim
$$
F(A_1)-F(A_v)=168\,c_{16}^2c_{17}^2\bigl(S(1)-S(v)\bigr).\qquad (2)
$$

To see this, group maps by their image. A fixed affine image of dimension $k$ occurs $2^k\prod_{j=0}^{k-1}(8-2^j)$ times. Choose the translation and $k$ independent linear coordinate forms. Each image point occurs $2^{3-k}$ times. Images of dimensions zero and one depend only on the multiset after summing, since every pair is a line. An affine three-space meeting both $U$ and its exterior has at least four points outside $U$, so cannot contribute. One wholly outside cannot contribute either. A contributing plane leaving $U$ must meet it in a line. Its two exterior points must be the marked pair and its interior line must have the same difference $v$. Conversely every such interior pair gives one plane. Each of these planes has coefficient 168 and each weight occurs twice. This proves (2).

For sorted weights the largest sum of pair products is attained by matching consecutive entries. Indeed, if the first two entries $a\ge b$ are paired separately to $c,d$, replacing these two pairs by $(a,b),(c,d)$ gains $(a-d)(b-c)\ge0$. Iterate on the remaining list. We also need a strictness test. If two pairs cross the same strict drop in the ordered list, joining their two upper members and their two lower members gives a strict gain by the same identity.

Write $m$ for the size of the smallest initial binary subspace containing $v$, so $m$ is a power of two and $m/2\le v<m$. The case $m=2$ gives $v=1$. For $m\ge4$, divide $U$ into consecutive blocks of size $m$. Within each block translation by $v$ pairs the lower half with the upper half. At a cut after $j$ entries in that block exactly $\min(j,m-j)$ pairs cross. In consequence a maximizing $v$ requires all entries except possibly the two endpoints of every block to be equal.

This condition has a precise converse. Write a block of squared weights as $(a,b,\ldots,b,c)$ with $a\ge b\ge c$. If the endpoints are not paired together, the sum of products in that block is the same as for consecutive pairs. If they are paired together, the loss from the consecutive value is $(a-b)(b-c)$. The endpoints are paired together exactly when $v=m-1$. Hence equality holds exactly for blocks of this form, with at most one exceptional endpoint per block when $v=m-1$. The argument is unchanged by ties between blocks.

#### Reducing equality to an affine map

Let $e=m-1$ denote the vector of all ones on the low bits in a block. Suppose first that $v\ne e$. The pairs of vectors $(e,v)$ and $(e,1)$ are both linearly independent. Extend them to bases to get an invertible low-bit map fixing $e$ and sending $v$ to 1. It fixes the two endpoints of each block and permutes only equal entries in the middle. Extend it by the identity on high bits. This takes $A_v$ to $A_1$.

Now let $v=e$. Choose a low-bit invertible linear map $L$ sending $e$ to 1. Write a label in $U$ as a block index $j$ and low part $x$. Use a map of the form
$$
(j,x)\longmapsto (j,Lx+b(j)(e+1)),
$$
where $b$ is an affine Boolean function of the high bits. If only the first entry is exceptional require $b(j)=0$. If only the last entry is exceptional require $b(j)=1$. A constant block imposes no constraint. These prescriptions preserve all interior weights. The map is invertible and its linear part takes $v$ to 1. Extend it to the full space and remove any common exterior shift by the shear of Section 3.

For $m=16$ or $8$ there are at most two block indices, so all prescriptions extend. For $m=4$ there are four indices in a binary plane. Any three values can be prescribed. All four can be prescribed exactly when they have even sum, since an affine function on a plane has even parity and three noncollinear points determine it. Failure thus requires four nonconstant blocks and an odd number of exceptional last entries. This is precisely the pattern of the theorem. In that case $v=3$ does give equality by (2). We have obtained at most the two orbits of $A_1$ and $A_3$. It remains to show that these two are distinct.

### 5. Separating the orbits with tied weights

The space $U$ is the unique affine four-space contained in the support. A distinct four-space would meet $U$ in at most eight points and would need at least eight points outside it. Thus any affine equivalence preserves $U$ setwise and carries the difference of the two exterior labels by its linear part.

In each of the four blocks cut the interior list at its unique strict drop. This gives four intrinsic sets in $U$, each consisting of the entries above the corresponding cut. They are odd in size, and their sizes are $4j+1$ or $4j+3$ in block $j$, indexed from zero. Consider the binary sum of the points of all four sets, using multiplicities. The translation part of an affine map cancels because the total size is even. Each completed block sums to zero. A partial block contributes its first point for type I or its last point for type II, since in the latter case the other three points sum to that last point.

The sum of the four block starts is zero. An odd number of type II blocks therefore gives the vector 3. Equality of this intrinsic vector with the exterior displacement is invariant. It holds in $A_3$ and fails in $A_1$. This distinguishes the two orbits even if the weights of the exterior points occur inside $U$.

### 6. Matched states and Clifford equivalence

An affine permutation of binary labels is implemented by a Clifford circuit of bit flips, controlled additions and swaps, by elementary elimination over the binary field. Using it on both registers relates the corresponding matched states. Conversely, if two matched states are related by local Cliffords, one marginal with diagonal equal to the normalized squared weights is carried to the other marginal by a Clifford.

Here is why even a Clifford that mixes a degenerate eigenspace induces an affine equivalence of these two diagonal lists. Expand the first diagonal matrix in the basis of diagonal Paulis $Z^a$. Every nonzero term must go to a signed diagonal Pauli. A nondiagonal term could not cancel, since conjugation permutes distinct Pauli labels. On the linear span of labels with nonzero coefficients, the output label map is injective and linear and the signs form a character. This follows by multiplying the diagonal Paulis, which multiply without phases on both sides. Extend the label map to a linear isomorphism of the two label spaces and extend the character by choosing its values on additional basis elements. On the coordinate labels the resulting change is an affine permutation, by the Walsh expansion of the diagonal. Taking nonnegative square roots recovers equivalence of the weights. Appending zero high bits does not affect the support proof.

Thus the orbit count in the theorem also counts local Clifford classes within the maximizing nonnegative matched states. Statements about all optimizers under arbitrary local unitaries need an additional reduction to matched states. No such hypothesis is used for the binary classification.

### 7. Exact checks and an example

In the list
$$
(200,10,10,10,\ 9,8,8,8,\ 7,6,6,6,\ 5,5,5,4,\ 3,2)
$$
the first three blocks have type I and the fourth has type II. The normalized purity of the two representatives is $320166152309275163/347534329548848642$. The test in Section 5 applies equally when there are ties across block boundaries.

The check in ties.py enumerates all $2^{15}$ patterns of strict drops between successive interior weights. It enumerates functions satisfying (1) and compares them with affine restrictions on the actual quotient sets. Its graph records changes by exchange masks modulo affine functions. Starting at 1, the component is a singleton for 32,704 patterns and contains 1, 2 and 3 for the remaining 64. The graph omits affine moves. It does not enumerate all maximizing displacements. For example, a constant interior permits every nonzero displacement but yields a single orbit. The number of exceptional patterns also follows by choosing an odd subset of four blocks and independently choosing a tie or a drop at each of three boundaries, giving $8\cdot 8=64$.

The separate program values.py computes the example by Walsh moments and by counting images of affine maps. In the latter calculation a fixed image of dimension $k$ has $2^k\prod_{j=0}^{k-1}(8-2^j)$ surjections onto it, by choosing linear coordinate forms and an origin. A three-space is counted by pairs of parallel planes in seven directions. The program also compares displacements 1, 2 and 3 for each of the 64 exceptional interior patterns and the four possible choices of ties at the two remaining boundaries. The proofs in Sections 2 through 6 do not depend on these finite checks.

Finally, matchings.py evaluates all 491,520 pairs of an interior tie pattern and a nonzero displacement. For each pattern the matching at displacement 1 is optimal. Displacement 3 is also optimal for 648 patterns, of which only 64 give a second orbit. The program constructs affine maps or checks the obstruction in Section 5. A direct enumeration by the images of four free vertices checks (2) on 60 arrangements from four different lists. Numerical representatives test the algebra. The strict-drop argument proves the assertions for all real weights with these ties.

### Reproduction of the appendix

Run the following commands from this article directory using Python 3.11 or later with assertions enabled.

    python -B ties.py
    python -B values.py
    python -B matchings.py

[ties.py](ties.py) and [expected output](ties.txt) | [values.py](values.py) and [expected output](values.txt) | [matchings.py](matchings.py) and [expected output](matchings.txt)
