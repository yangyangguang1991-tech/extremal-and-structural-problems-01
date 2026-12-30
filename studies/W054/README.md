# Off-diagonal spectral moments and long Schmidt tails

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W054 · First edition

The fractional estimate controls the moments in the stated range of powers. The positive semidefinite case has a separate formulation without a distinguished entry.

## Scope of the combined argument

For powers above $4/3$ the implication depends on uniformity as the register size grows. A bound on the Euclidean norm does not control the sum of the amplitudes uniformly in that size. Estimates normalized by a distinguished weight need to be reformulated when that weight is absent.

## Articles and computations

The notation and programs in the main text follow A054. Each article below links to its complete argument, sources and reproduction instructions.

- [A054 · Long Schmidt tails and the critical norm exponent four thirds](../../articles/PC-ESP-01-A054/README.md) · [Full text](../../articles/PC-ESP-01-A054/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A054/code/README.md)
- [A053 · A fractional spectral moment bound for off-diagonal cube contributions](../../articles/PC-ESP-01-A053/README.md) · [Full text](../../articles/PC-ESP-01-A053/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A053/code/README.md)

## Main text

**Abstract.** We give a sufficient condition for the sorted Schmidt matching to maximize order-two stabilizer purity. The condition depends on the Euclidean and $4/3$ norms of the relative tail and permits unbounded sums of amplitudes over increasing finite registers. For each $p>4/3$, a uniform neighborhood in the tail $p$-norm would imply the entire conjecture. If the conjecture fails, we bound how fast the smallest such norm for a strict counterexample decays at every large rank.

## The tail condition

Scale the largest Schmidt amplitude to one. Write $\lambda=(1,\beta)$ in nonincreasing order and $t=\|\beta\|_2$. In arbitrary finite qubit registers the sorted computational matching is globally optimal under the conditions

$$
 t\le1/5,\qquad \|\beta\|_{4/3}^2+1.16t\le1.451 .
$$

The same conclusion holds for all sufficiently small $t$ if $\|\beta\|_{4/3}^2\le1.458$. We give a stability statement and describe the maximizers for the first range. Here $\|\beta\|_{4/3}^2=(\sum_i\beta_i^{4/3})^{3/2}$. For a constant positive tail this is $t\|\beta\|_1$. In that case the alternative condition $t(2+\|\beta\|_1)\le1.936$ at $t\le1/5$ covers more spectra. For nonconstant tails the two criteria are complementary.

[Liu and Cui](https://arxiv.org/abs/2607.10714) discuss the Schmidt reference conjecture. Their [local result](https://arxiv.org/abs/2609.01993) concerns a local entropy minimum at integer orders at least two. We use global comparisons only at order two. For the unrestricted question see [E27](https://openquantumproblems.com/p/E27). We reproduce the one-frame arguments from [companion note PC-ESP-01-A052](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A052/paper.md), the interpolation estimates from [companion note PC-ESP-01-A053](../../articles/PC-ESP-01-A053/paper.md) and the flag calculation from [companion note PC-ESP-01-A049](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A049/paper.md). To distinguish the tail vector from the eigenvalues of a principal block we write it as $\lambda_{>0}$ during the proof.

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

## A pair of spectral moment inequalities

In the notation of the fourth-power loss for $B$ write

$$
 M=\operatorname{Tr}(B^{4/3}),\qquad m=\sum_i a_i^{4/3} .
$$

Then

$$
 U_B^8\le M^3(D-6L_B),\qquad
 U_B^8\le\tfrac{243}{16}(M-m)^3 D .
$$

For the first bound put $r_i=R_i$, $q_i=(B^2)_{ii}=a_i^2+r_i$ and $p_i=(B^{4/3})_{ii}$. Retain positive diagonal entries only. Hölder in each spectral measure gives $q_i^4\le p_i^3(B^4)_{ii}$ and $p_i^3\le a_i^2q_i$. Consequently

$$
 \begin{aligned}
 (B^4)_{ii}-a_i^4-r_i^4/p_i^3
 &\ge(q_i^4-r_i^4)/(a_i^2q_i)-a_i^4\\
 &=3a_i^2r_i+3r_i^2+r_i^3/q_i .
 \end{aligned}
$$

Sum and use $X,Z\ge L_B$ from the fourth-power argument and $(\sum r_i)^4\le M^3\sum r_i^4/p_i^3$.

For $x,y\ge0$ set $d_p(x,y)=x^p-y^p-py^{p-1}(x-y)$. We claim

$$
 |x-y|^8\le\tfrac{243}{16}\,d_{4/3}(x,y)^3d_4(x,y).
$$

For positive arguments, Taylor's integral formula writes $d_p$ as $p(p-1)(x-y)^2$ times the integral of $(y+s(x-y))^{p-2}$ against $(1-s)\,ds$ on $[0,1]$. By Hölder the cube of the integral with exponent $-2/3$ times that with exponent two is at least $(1/2)^4$. The prefactors give $(4/9)^3\cdot12/16=16/243$. Continuity covers the endpoints. The constant is sharp by letting $x\to y>0$.

Use the eigenvalues for $x$ and $a_i$ for $y$ with weights given by the squared moduli of eigenvector coordinates in row $i$. The linear terms cancel in each row. The sums of $d_{4/3}$ and $d_4$ are $M-m$ and $D$, while the sum of $(x-y)^2$ is $U_B^2$. Take fourth roots in the scalar inequality and sum by Hölder. For the two-by-two matrix with diagonal one and real off-diagonal $\eta\to0$, $U_B^2=2\eta^2$, $M-m\sim4\eta^2/9$ and $D\sim12\eta^2$. Hence the matrix constant $243/16$ is sharp as well.

## Four off-diagonal counts

Let $N$ be a positive semidefinite matrix indexed by binary labels. Write $G(N)=\pi(\operatorname{vec} N)$, $a_i=N_{ii}$, $h=\sum_i a_i$, and extend $a$ to the product group by zero outside the diagonal $K$. Set $e_{ij}=|N_{ij}|\mathbf1_{i\ne j}$, $U^2=\sum e_{ij}^2$ and $L=\sum e_{ij}^4$. Taking magnitudes gives $G(N)\le F(a+e)$.

For any such nonnegative arrays supported on and off the diagonal, the preimage of $K$ under an affine cube map is empty or an affine subspace. Hence

$$
 F(a+\tau e)-F(a)=\tau^4 C_4+\tau^6 C_6+\tau^7 C_7+\tau^8 C_8 .
$$

The index counts domain vertices, even when some images coincide. With $E(a)=\sum_{x,u,v}a_x a_{x+u}a_{x+v}a_{x+u+v}$, we have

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

## Interpolation at the diagonal vertices

Use the four off-diagonal counts with any nonnegative diagonal array $a$ and off-diagonal array $e$. Put $b=\|a\|_{4/3}$. We have

$$
 C_4\le14 b^4 L,\quad C_6\le28 b^2 U^4\sqrt L,\quad
 C_7\le8 b U^6 L^{1/4},\quad C_8\le U^8 .
$$

For the first inequality use unnormalized binary convolution. Cauchy–Schwarz gives

$$
 (a*a)(z)^2\le\left(\sum_i a_i^{4/3}a_{i+z}^{4/3}\right)
                   \left(\sum_i a_i^{2/3}a_{i+z}^{2/3}\right).
$$

Bound the second factor by $\sum_i a_i^{4/3}$ and sum over $z$. Thus $E(a)=\|a*a\|_2^2\le b^4$ and $\sum_{i,j}a_i a_j a_{i+j}\le b^2\|a\|_2$.

For six off-diagonal positions fix the two remaining vertices. Denote the cube sum with factors $f,g$ there and $e$ elsewhere by $S(f,g)$. The count above gives $S(f,f)\le\|f\|_1^2 U^2 L$. Splitting into complementary affine bases gives $S(f,f)\le\|f\|_2^2 U^6$. Taking square roots of the products map by map gives

$$
 S(a,a)^2\le S(a^{4/3},a^{4/3})S(a^{2/3},a^{2/3})\le b^4U^8L .
$$

For seven off-diagonal positions the corresponding two bounds for the remaining factor are $\|f\|_1U^5\sqrt L$ and $\|f\|_2 U^7$. Using the same powers and taking the geometric mean gives $bU^6L^{1/4}$. The multiplicities are 28 and eight respectively.

We also need $S(\mathbf1_{\{0\}},a)\le bU^3L^{3/4}$. The first endpoint is $\|a\|_1 U^2L$ by fixing the two images. For the second, sum

$$
 \sum_{y,u,v}a_y e_u e_v e_{u+y} e_{v+y} e_{u+v}e_{u+v+y}.
$$

Apply Cauchy–Schwarz to the first three and last four factors. The latter squared sum is at most $U^4L$ by the seven-position change of variables. This gives $\|a\|_2 U^4\sqrt L$. Substitution of $a^{4/3}$ and $a^{2/3}$ in the respective endpoints proves the stated bound.

## Combining a principal block with its border

Consider a positive semidefinite matrix

$$
 N=\begin{pmatrix}s&v^\dagger\\v&B\end{pmatrix},
 \qquad 0\le s\le1,\qquad \delta\ge\|v\|_2^2 .
$$

In this section let $a$ denote just the diagonal of $B$, extended by zero at the origin. Use $M,m,D$ for $B$, $b=\|a\|_{4/3}$ and $U,L$ for the full off-diagonal array of $N$. Define

$$
 Q=D+20\delta^2,\quad P=M+(2\delta^2)^{1/3},\quad
 W^2=\|a\|_2^2+U^2 .
$$

We have $L\le L_B+2\delta^2$, $U^2\le U_B^2+2\delta$, $Q\ge7L$ and $Q-6L\ge D-6L_B+8\delta^2$. Combine each spectral estimate with $(2\delta)^4=((2\delta^2)^{1/3})^3\cdot8\delta^2$ by Hölder. Since $243/16<3.9^2$, we obtain

$$
 U^8\le P^3(Q-6L),\qquad U^8\le3.9^2(P-m)^3Q .
$$

When $L>0$ use the variables

$$
 h=\sqrt{L/Q},\quad u=U^4/(P^{3/2}\sqrt Q),\quad x=(m/P)^{3/4}.
$$

They are nonnegative, $b=xP^{3/4}$ and

$$
 u\le1,\quad h\le\min\{1/\sqrt7,\sqrt{(1-u^2)/6}\},\qquad
 x\le\left(1-(u/3.9)^{2/3}\right)^{3/4}.
$$

In the nonnegative cube sum for the full array of absolute values subtract the sum on its diagonal. Denote the remaining contributions hitting and missing the origin by $J,J'$ respectively. Apply interpolation to the latter with the origin removed. For $w\ge W$ and $z\ge P^{3/2}$ this gives

$$
 J'/Q\le z^2g,\qquad g=14x^4h^2+28x^2hu+8xu\sqrt{hu}+u^2.
$$

In $J$, when four vertices are off the diagonal, the remaining plane has four, two or one images at zero, counting multiplicity. Bounding $s$ by one, the first two cases cost $14(1+6\|a\|_2^2)L$. For a single zero use the triple convolution estimate at the other points. For six off the diagonal the two zeros cost at most $28U^2L$, and for exactly one zero use the estimate for $S(\mathbf1_{\{0\}},a)$ in both orders. With seven off the diagonal the diagonal vertex has to hit zero. Thus

$$
 \begin{aligned}
 J&\le14(1+6W^2)L+56(b^2\|a\|_2 L+bU^3L^{3/4})+8U^5\sqrt L,\\
 J/Q&\le14(1+6w^2)h^2+wz f,\\
 f&=56h\sqrt{h(x^4h+x^2u)}+8hu .
 \end{aligned}
$$

For the second line use Cauchy–Schwarz on $(\|a\|_2,U)$ and $(x^2h^2,x\sqrt u\,h^{3/2})$ after removing $P^{3/2}$ from the parenthesis divided by $Q$. For the last term use $U\le W$. If $L=0$, both contributions vanish.

## Continuous bounds by two interval calculations

All finite decimals in these estimates are exact. On the full region for $u,h,x$, let

$$
 H(w,z)=14(1+6w^2)h^2+wz f+z^2g.
$$

We use the bounds

$$
 \begin{aligned}
 g&<5.985,\qquad H(0,1.458)<13.999,\\
 H(1.0002t,1.453-1.16t)&<14-28.2t^2-1/12\qquad (0\le t\le1/5).
 \end{aligned}
$$

The last difference, right side minus left, is concave in $t$. Indeed $h<0.38$ and $x,u\le1$ give $h\sqrt{h(x^4h+x^2u)}<0.28$, hence $f<19$. The quadratic coefficient is at most $-28.2+1.0002\cdot1.16 f<0$. Thus only $t=0,1/5$ need checking. Each expression being bounded above is nondecreasing in each of $h,x,u$. The four checks below are ordered as $g$, the two endpoints, then $H(0,1.458)$.

**Integer grid.** Subdivide $0\le u\le1$ into 8,192 equal pieces. Use the right endpoint for $u$ and the left endpoint in both decreasing bounds for $h$ and $x$. Round positive products and roots upward on a grid of step $10^{-10}$, except for the cube root subtracted from one in the bound for $x$, which rounds down. Integer powers bracket every root. The largest upper bounds in the four comparisons are

$$
 5.9836518839,\quad13.9066503612,\quad12.7691482653,\quad13.9931573939.
$$

**Adaptive rational subdivision.** Use $v'=(u/3.9)^{2/3}$ on $[0,1]$. For a subinterval $[a',b']$ discard it if $3.9^2a'^3>1$. Otherwise take

$$
 \begin{aligned}
 u&\le\min(1,3.9\sqrt{b'^3}),\qquad x\le\sqrt{\sqrt{(1-a')^3}},\\
 h&\le\sqrt{\min(1/7,(1-3.9^2a'^3)/6)} .
 \end{aligned}
$$

Round square roots upward to multiples of $2^{-48}$, using rational arithmetic otherwise. Bisect until each enclosure suffices or its interval is empty. The 440 accepted and three empty leaves have total length one and maximum depth 14. Rounding the four maxima up to millionths gives

$$
 5.984997,\quad13.912488,\quad12.788653,\quad13.998982.
$$

In particular both endpoint bounds beat $14-1/12$ and $12.872-1/12$, respectively. The extra check at $1.458$ gives a margin for a limiting argument.

## Closing the comparison for a long tail

Restore $a=\operatorname{diag}N$ including its first entry. Assume $0<t\le1/5$, $\|\lambda_{>0}\|_{4/3}^2\le1.458$ and $G(N)\ge F(\lambda)-2t^8$. Interpolation gives

$$
 t\le\|\lambda_{>0}\|_{4/3}^{1/2}\|\lambda_{>0}\|_4^{1/2},
 \qquad F(\lambda)\ge1+\frac{14t^8}{1.458^2}>1+2t^8 .
$$

The last estimate retains just the singleton at zero and its two-point images. Hence $G(N)>1$, as required in the localization proof. We have $D+\zeta\le3t^8$, $W\le w=1.0002t$ and $F(\lambda)-F(a)\ge5.5\zeta+dD$ for $d=14-28.2t^2$.

Set $\delta=\zeta$ in the border estimates. The eigenvalues of $B$ dominate $\lambda_{>0}$ coordinatewise with total excess $\zeta$. By the triangle inequality,

$$
 P\le(\|\lambda_{>0}\|_{4/3}+\zeta)^{4/3}+(2\zeta^2)^{1/3}.
$$

Suppose first that $\|\lambda_{>0}\|_{4/3}^2\le1.451-1.16t$. We have $\zeta\le3/5^8<1/125000$ and $(2\zeta^2)^{1/3}<1/2000$. The derivative of the power $4/3$ is less than two on $[0,2]$. The increase in $P$ over $(1.451-1.16t)^{2/3}$ is thus at most $2/125000+1/2000$. The resulting upper endpoint is still below two, where the derivative of the power $3/2$ is less than three. Multiplying this increase by three gives less than $0.002$. Therefore $P^{3/2}\le1.453-1.16t$. The continuous bound for $H$ yields

$$
 G(N)-F(a)\le J+J'\le(d-1/12)Q.
$$

For the second assertion assume just $\|\lambda_{>0}\|_{4/3}^2\le1.458$. The same derivative bounds give $P^{3/2}\le1.458+O(t^{16/3})$ uniformly since $\zeta\le3t^8$. On the closed bounded region of the three scalar variables $H$ is uniformly continuous for $0\le w\le1$ and $0\le z\le2$. The estimate $H(0,1.458)<13.999$ therefore gives $H(w,P^{3/2})\le d-1/2000$ for all sufficiently small $t$, by monotonicity and $d\to14$. Subtracting the resulting bound $(d-1/2000)Q$ from the diagonal loss gives at least $5\zeta+D/2000$. This is nonnegative. Frames below the threshold already lose. By the two-frame comparison this proves the second assertion. Return now to the first range.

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

## Two families with long tails

For $\beta_i=1/(8i)$, $1\le i\le n$, integral comparison gives $t^2\le2/64$ and $\|\beta\|_{4/3}^2\le4^{3/2}/64=1/8$. All finite truncations satisfy the theorem. Yet $\|\beta\|_1$ diverges and $t\ge1/8$, so the tail-sum condition eventually fails.

For an integer $j\ge3$ consider

$$
 \left(1,\tfrac18,\underbrace{8^{-j},\ldots,8^{-j}}_{16^j\ \mathrm{terms}}\right).
$$

Here $t^2=1/64+4^{-j}\le1/32$ and $\|\beta\|_{4/3}^2=(17/16)^{3/2}<1.1$. Again the theorem applies. Since $\|\beta\|_1=1/8+2^j$, we have $t(2+\|\beta\|_1)>1.936$ for $j\ge4$. Each minimal register has $4j+1$ qubits. Its last dyadic shell contains two positive entries and zeros, outside the staircase hypothesis in [Sierant's Theorem 1](https://arxiv.org/pdf/2609.13106). In the dimension of that register the list also lacks the $d-2$ identical entries in the [two-exception theorem](https://research.shunyaekam.com/papers/schmidt-rank-seven/).

Multiply by $8^j$. With top bit zero, labels other than zero and one carry weight one. With top bit one, only the two labels whose middle $4j-1$ bits all vanish carry weight one, and all others carry zero. Each bit gives an independent affine Boolean function on the cube. For each subset $S$ of the eight vertices let $k(S)$ count the affine Boolean functions zero throughout $S$. There are $k(S)^{4j-1}$ middle-bit assignments whose common zero set contains $S$. Subset inversion on 256 masks gives the number having exactly this set. Sum over the top and bottom bits and divide by $(8^{2j}+(8^j/8)^2+16^j)^4$.

At rank 65,538 the normalized optimum is

$$
 \frac{207028559724278493875032747}{222920766396067484987817984}.
$$

The supplied exact comparisons range from rank 4,098 to 4,294,967,298. A second computation uses the following recursion.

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

## The border at exponent four thirds

First suppose $1\le p\le4/3$. The condition $\|\beta\|_p\le1/5$ on the relative tail implies $t\le\|\beta\|_{4/3}\le1/5$, hence global optimality. Now fix $4/3<p\le\infty$, using $1/\infty=0$. If global optimality holds uniformly at every finite rank for some $\epsilon>0$ under

$$
 \|\beta\|_p\le\epsilon,\qquad \|\beta\|_2\le\epsilon ,
$$

then the full order-two conjecture holds. The reverse implication is immediate.

Indeed, let a normalized source have $\Delta(\psi)>0$ and use the flags with $t=(c/R)^{1/4}$ for fixed $c>0$. Here $\lambda$ is the normalized source spectrum and $\beta$ the new tail relative to its leading amplitude. The two error terms of negative sign are bounded in magnitude by constants times $R^{-1/2}$ and $R^{-1/4}$, respectively. Therefore

$$
 R^2 g_R\longrightarrow c^2\Delta(\psi)-c\chi,\qquad
 \|\beta\|_p=c^{1/4}R^{1/p-3/4}\|\lambda\|_p .
$$

Choose $c>\chi/\Delta(\psi)$. The limit is strictly positive, yet both norms tend to zero. This is a conditional transfer argument. Existence of a strict source remains open. More generally, for any nonnegative $\phi$ with $\phi(0)=0$ and $\phi(x)=o(x^{4/3})$ at zero, a uniform theorem assuming $\sum_i\phi(\beta_i)\le\epsilon$ would suffice. The maximum tail entry tends to zero and $\sum_i\beta_i^{4/3}$ is fixed along the sequence.

For every normalized physical representative we obtain

$$
 \Delta(\psi)\le\frac{\|\lambda\|_{4/3}^4}{1.458^2}
 \left(14\sum_i\lambda_i^4-12\sum_{ij}|A_{ij}|^4-2\left|\sum_{ij}A_{ij}^4\right|\right).
$$

Choose a global phase maximizing the real part in $C(A)$, so the parenthesis is $\chi\ge0$. A strict violation would allow $\chi/\Delta(\psi)<c<1.458^2/\|\lambda\|_{4/3}^4$. The transferred relative tail has $\|\beta\|_{4/3}^2=\sqrt c\,\|\lambda\|_{4/3}^2<1.458$. The small-$t$ result then forbids its positive gap for all large $R$.

## Exact ranks under the counterexample hypothesis

Let $\gamma=3/4-1/p$ for $p>4/3$. Define $e_p(m)$ as the infimum of the relative tail $p$-norm of strict counterexamples of exact rank $m$, with empty infimum $+\infty$. If any strict counterexample exists, then

$$
 \sqrt{1.458}\le\liminf_{m\to\infty}(m-1)^\gamma e_p(m)
 \le\limsup_{m\to\infty}(m-1)^\gamma e_p(m)<\infty .
$$

The same assertion holds when both registers must be minimal and all positive Schmidt amplitudes distinct. The finite upper constant can depend on the source.

For the lower bound use $\|\beta\|_{4/3}\le(m-1)^\gamma\|\beta\|_p$ and $t\le(m-1)^{\max(0,1/2-1/p)}\|\beta\|_p$. The latter exponent is strictly smaller than $\gamma$. Thus any unbounded rank sequence with scaled norm below $\sqrt{1.458}$ by a fixed positive amount has $t\to0$ and eventually satisfies the second sufficient condition. Approximate the infima along a subsequence to exclude a smaller lower limit.

For the upper bound pad both registers of a source to the same power-of-two dimension $r$. A sufficiently small perturbation of the Schmidt amplitudes in fixed bases yields full rank while retaining a strict gap, by continuity. Fix this source and $c>\chi/\Delta(\psi)$. For large $m$ take the largest power of two $R$ with $rR+1\le m$. Then $m\le2rR$, and $2rR$ is the smallest qubit dimension accommodating $m$. The flagged state at rank $rR+1$ has gap at least $c_0/R^2$ for a fixed $c_0>0$. Activate exactly $m-rR-1$ unused coordinates of its Schmidt decomposition and separate ties among the positive amplitudes. One can keep the leading amplitude fixed and rescale the tail to its previous Euclidean norm. Choose each perturbation small enough that the gap retains at least half its value and the tail $p$-norm at most doubles. Sorting a finite list and evaluating the purity are continuous, so these choices are available separately at each $m$. The resulting scaled norm is at most

$$
 2(2r)^\gamma c^{1/4}\|\lambda\|_p .
$$

The gap is still bounded below by a fixed positive multiple of $m^{-2}$. This construction does not prescribe the leading probability independently of the rank.

## Reproduction

Run the following from the code directory with assertions enabled.

```
node fractional.cjs
python -B fractional.py
python -B 213-matrices.py
node 206-check.cjs
node 209-check.cjs
node 214-check.cjs
python -B 214-cross.py
```

The first two programs verify the scalar bounds and the third checks finite matrices. The next two check the affine and flag identities in low dimensions. The mask calculation tests 24 small Walsh sums and gives the six fractions for $j=3,\ldots,8$. The last command uses **212-digits.py** and compares reduced fractions against **214-check.json**. These computations check the estimates and reference values. The global comparisons and conditional implications use the analytic arguments above.

## Additional arguments and certificates

### [A053](../../articles/PC-ESP-01-A053/paper.md)

### An estimate without a distinguished entry

Take any positive semidefinite $B$ indexed by a qubit register. Apply the interpolated counts to its entire diagonal and off-diagonal arrays. If $L_B>0$ set $h=\sqrt{L_B/D}$, $u=U_B^4/(M^{3/2}\sqrt D)$ and $x=(m/M)^{3/4}$. These satisfy the same restrictions by the spectral inequalities. The estimate for $J'$ applies to the entire excess here because no extra border is present. Hence

$$
 G(B)-F(\operatorname{diag} B)
 \le5.985\,(\operatorname{Tr}B^{4/3})^3
            \left(\operatorname{Tr}B^4-\sum_i B_{ii}^4\right).
$$

Both sides vanish when $L_B=0$. The estimate by itself compares two arrays in one basis.

## Attribution within the study

**A053 and A054.** Both articles use the fractional moment argument. A053 also gives an inequality without a distinguished amplitude. The estimate $5.985$ and the sharp moment constant $243/16$ bound different quantities.

## Related material

These articles in the same volume share arguments or background with this study.

- [A046 · Sorting an affine cube sum and comparing its derivatives](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A046/paper.md)
