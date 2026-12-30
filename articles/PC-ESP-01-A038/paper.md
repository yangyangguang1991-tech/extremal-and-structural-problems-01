# A general error estimate from mixed Pauli moments

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A038

**Result.** We give a certificate for $1\le\pi_*/\pi_{\rm CB}\le11/5$ and hence an entropy loss at most $\log_2(11/5)$ bits. The unrestricted ratio-one question remains outside the conclusion.

## Common setting and earlier work

[Open Quantum Problems E27](https://openquantumproblems.com/p/E27) asks whether nonincreasing Schmidt amplitudes paired in the computational basis minimize the second stabilizer entropy on a local unitary orbit. We use the four-copy representation of [Piotr Sierant, Appendix A](https://arxiv.org/pdf/2609.13106#page=20) and the affine counting approach of [Donahue](https://github.com/0thernes/nonlocal-magic-spectral-frontier). Our bound concerns the approximation problem. A ratio greater than one in an upper estimate supplies no example of strict improvement. The related bounds obtained from the same expansion should be compared on a single scale.

[Nie, Theorem 1.1](https://github.com/GhoulRabbit/schmidt-ordering-one-bit/blob/284f78d364387c9c07a0856637855abe99e6cb96/paper.pdf) gives the smaller factor $160/81$ at order two and further bounds at higher integer orders. The purpose of the $11/5$ estimate is to isolate the contribution of flat spectra.

Let the registers have dimensions $d_A,d_B$ that are powers of two and need not agree. Put $D=d_A d_B$. Choose a Hermitian representative for each Pauli class modulo phase. For a unit vector $\psi$ set
$$
\pi(\psi)=D^{-1}\sum_R|\langle\psi|R|\psi\rangle|^4,\qquad M_2(\psi)=-\log_2\pi(\psi).
$$
The amplitudes $\mu_0\ge\cdots\ge\mu_{m-1}\ge0$ have sum of squares one, where $m=\min(d_A,d_B)$. Write $\mu_m=0$. Let $\pi_*$ denote the largest purity over Schmidt frames and $\pi_{\rm CB}$ the value for matching computational labels in the indicated order. The entropy loss is $\log_2(\pi_*/\pi_{\rm CB})$.

## Expansion into eight ranks

For orthonormal frames on the two sides put $X_r=\sum_{j<r}|u_j\rangle|v_j\rangle$ and $\delta_r=\mu_{r-1}-\mu_r$. Then $\psi=\sum_{r=1}^m\delta_r X_r$. Each Pauli expectation is real. Expanding its fourth power gives terms with nonnegative weights $\prod_{i=1}^4\delta_{r_i}\delta_{s_i}$ and coefficients
$$
K=D^{-1}\sum_R\prod_{i=1}^4\langle X_{r_i}|R|X_{s_i}\rangle .
$$
An individual $K$ can be complex. Write $N$ for its computational-basis value. A coefficient bound $|K|\le C_*N$ implies $\pi_*\le C_*\pi_{\rm CB}$ by the triangle inequality.

For local dimension $q$ write labels as binary strings with addition by bitwise exclusive or, denoted by $\oplus$. Introduce
$$
|\Gamma_q\rangle=\sum_{x,y,u,v}
|x,x\oplus u,x\oplus v,x\oplus u\oplus v,y,y\oplus u,y\oplus v,y\oplus u\oplus v\rangle.
$$
Viewed as a matrix with the first four positions as rows, this tensor is $qW_q=q^{-1}\sum_T T^{\otimes4}$. Indeed a Pauli translates all four labels by the same string, while averaging the signs forces their sum to vanish. The fourth tensor power removes the phase. Equivalently the eight labels run over every affine map from $\mathbb F_2^3$ to the binary label space. Invertible affine changes of the domain permute its summands.

At each position take the orthogonal projection onto the first indicated number of frame vectors, using conjugate vectors at the last four positions. For one register put
$$
\mathcal L=\langle\Gamma_q|\bigotimes_{j=1}^8P_j|\Gamma_q\rangle .
$$
Expanding the Schmidt sums expresses $K$ as a sum over the same eight frame indices on both registers. The two local matrix factors are entries of $qW_q$ in their respective frames, since the product of the two local scales is $D$. The local sums of squared absolute entries are precisely $\mathcal L_A,\mathcal L_B$. Thus $|K|^2\le\mathcal L_A\mathcal L_B$. In computational frames both factors are zero or one, so $N$ counts the affine maps with the eight labels strictly below their respective ranks. Padding common indices by leading zeros works also for unequal dimensions.

Replacing any projections by identities can only increase $\mathcal L$. Retain four affinely independent positions. Their complement is also independent, because dependence of four distinct points in this cube is equivalent to their sum being zero and the entire cube sums to zero. The four complementary labels determine the map, and the four retained labels also range freely. Tracing out the complement therefore gives the identity on the retained positions. Hence $|K|$ is bounded by the product of the four retained ranks.

Choose an affine basis greedily by scanning the positions in order of increasing rank and adding a position whenever it increases the affine span. Denote its ranks by $r=(a,b,c,d)$ in order and put $B=abcd$. In its four independent label coordinates the eight forms have masks
$$
1,2,4,7,8,11,13,14,\qquad v=(a,b,c,e,d,f,g,h).
$$
A mask selects the coordinates in its binary expansion and takes their exclusive or. The other positions are triple sums. Any skipped position was spanned by earlier choices, so $e\ge c$ and $f,g,h\ge d$. The change of coordinates preserves the count $N(v)$ and gives $|K|\le B$. No invariance of a fixed mixed matrix element under arbitrary permutations is needed.

## A second estimate from flat spectra

For unit vectors $\xi,\eta$ define $y_\xi(Q)=|\langle\xi|Q|\xi\rangle|^2$. The Pauli expansion of a rank-one projector gives
$$
|\langle\xi|R|\eta\rangle|^2
=D^{-1}\sum_Q(-1)^{[R,Q]}\langle Q\rangle_\xi\langle Q\rangle_\eta ,
$$
where $[R,Q]$ is zero for commuting representatives and one otherwise. Orthogonality of the binary characters and Cauchy-Schwarz give
$$
D^{-1}\sum_R|\langle\xi|R|\eta\rangle|^4
=D^{-1}\sum_Q y_\xi(Q)y_\eta(Q)\le\sqrt{\pi(\xi)\pi(\eta)}.
$$
Use Holder's inequality on the four factors of $K$. Writing $\mathcal R$ for the multiset of all eight ranks and $\phi_r=X_r/\sqrt r$ gives
$$
|K|\le\sqrt{\prod_{r\in\mathcal R}r}\prod_{r\in\mathcal R}\pi(\phi_r)^{1/8}.
$$

Suppose $20L/17\le r\le17L/10$ for a power of two $L$. The reduced density matrix of a pure stabilizer state is a normalized projection of rank $R$ a power of two. Indeed, the group average for the pure projector leaves only the local subgroup after partial trace, and its normalized average is the projection onto its fixed space of dimension equal to the local dimension divided by the subgroup order. The singular value trace inequality bounds the squared overlap with $\phi_r$ by $\min(r,R)^2/(rR)$. Maximizing over powers of two gives a bound $\max(L/r,r/(2L))\le17/20$.

Put $y_P=y_{\phi_r}(P)$, so $\sum y_P=D$ by the Pauli expansion. Anticommuting observables have squared expectations summing to at most one, since a real linear combination squares to the sum of squared coefficients times the identity. The strings with $y_P>1/2$ thus commute. Extend them to a maximal commuting family $\mathcal G$ of size $D$ by extending the isotropic span in the binary symplectic space. In its common stabilizer eigenbasis let $p_j$ be the measurement probabilities, $p=\max p_j\le17/20$ and $w=(2p-1)_+^2\le49/100$. Then $y_P\ge w$ in the family by the triangle inequality and
$$
\sum_{P\in\mathcal G}y_P=D\sum_jp_j^2\le D(1+w)/2.
$$
Here character orthogonality gives equality. The bound uses $\sum p_j^2\le p$ if $p\le1/2$ and $\sum p_j^2\le p^2+(1-p)^2$ otherwise. On $[w,1]$ the positive part $(y-1/2)_+$ lies below the chord $(y-w)/(2(1-w))$. Therefore
$$
D\pi(\phi_r)-D/2=\sum_P y_P(y_P-1/2)
\le\sum_{P\in\mathcal G}(y_P-1/2)_+\le D/4 .
$$
When all eight ranks lie in this interval the second estimate is $|K|\le(3/4)\sqrt{Befgh}$.

## Reduction to comparable scales

Let $N_0=N(a,b,c,c,d,d,d,d)\le N(v)$. All thresholds are strict. For positive integers $z$ let $Q(z)$ be the greatest power of two at most $z$. Put $A=Q(b)$, $C=Q(c)$ and $L=Q(d)$. The count scales by sixteen when all thresholds double, since each of four variables has a new free low bit. We extend the count to dyadic rational thresholds by clearing powers of two and dividing by the fourth power of the same scale. This is well defined and preserves coordinatewise monotonicity.

For $m=q(1+t)$, $q=Q(m)$ and $0\le t<1$, put $I_m(v)=|\{x<m:x\oplus v<m,\ x\ge0\}|$ for integer labels. If $v<q$, the full lower block survives and inclusion-exclusion on the upper block gives $I_m(v)\ge q\max(1,2t)$. If $q\le v<2q$ the blocks exchange and $I_m(v)=2qt$. Suppose $v$ is the sum by exclusive or of two independent integers uniform on initial intervals of lengths at most $m$, allowing a constant zero. Each upper-block probability is at most $t/(1+t)\le1/2$. The probability of exactly one upper block is at most $2t/(1+t)^2$ by monotonicity in the two probabilities. For $t\ge1/2$ we obtain $\mathbb E I_m/m\ge2/3$. Otherwise the ratio is at least $(1+5t^2)/(1+t)^3\ge13/20$, because
$$
20(1+5t^2)-13(1+t)^3\ge7-39t+(109/2)t^2>0.
$$
The quadratic has discriminant $-5$.

For an integer power of two $J$, if $c\le L/J$, apply this bound with $m=c$ and the first two variables. There are at least $13abc/20$ ways to meet the first four masks. Take the fourth variable in complete blocks of length the least power of two at least $c$. Adding the earlier labels cannot leave a block. There are at least $J$ full blocks, so
$$
N_0/B\ge (13/20)J/(J+1).
$$
If $b\le C/J$, round $c,d$ down to multiples $c',d'$ of the least power of two at least $b$. Each retains fraction at least $J/(J+1)$. Choose $x_1,x_2$ freely below $a,b$, $x_3<c'$ and require $x_4,x_4\oplus x_3<d'$. The low shifts by $x_1,x_2$ preserve those complete blocks. Apply the pair estimate at $m=d'$ with $v=x_3$. This gives
$$
N_0/B\ge(13/20)(J/(J+1))^2.
$$

## Small first coordinate

For $a\le A$ the ratio $N_0/a$ is independent of $a$. Fix the high parts of all four variables in blocks of length $A$, so the first high part is zero. Discard an impossible assignment. Among the other seven constraints only those whose high part equals the threshold quotient can require a low-bit check. Their binary forms cannot span the first coordinate. A minimal representation would be independent and have at most four terms, and its length would be odd because all masks have odd weight. No other singleton is that coordinate. Three terms without the fourth coordinate have thresholds $b,c,c$. If the fourth coordinate occurs, exactly two terms contain it and both have threshold $d$, while the remaining threshold is $b$ or $c$. In either case the exclusive or of the three high threshold quotients is nonzero, contradicting the zero first high part.

Linear algebra now gives a direction with first coordinate one annihilated by every active mask. Translating individual low bits in this direction pairs the solutions for any two first labels below $A$. Thus in the ratio $N_0/B$ we may use $a'=\max(a,A)$ and replace the corresponding factor of $B$ as well.

## Finite certificate for the factor eleven fifths

Set $C_*=11/5$. For $c\le L/4$ use $J=4$ in the first scale estimate. For $b\le C/8$ use $J=8$ in the second. Both give $N_0/B>5/11$. Otherwise use $P=512$, $U$ ranging over $512,256,128$ and $V=U,U/2,U/4,U/8$.

Normalize all thresholds by $P/L$. The remaining ranges for $U=PC/L$ and $V=PA/L$ give the boxes
$$
[V,2V]^2\times[U,2U]\times[P,2P].
$$
We retain nondecreasing points. At each node replace lower endpoints by their prefix maxima $l$ and upper endpoints by their suffix minima $u$. This loses no such point. A split label from zero through three specifies a coordinate. Split at the integer floor of the midpoint, checking that it is interior and retaining the shared boundary in both children. Put
$$
B_+=\prod_{j=1}^4u_j,\qquad v_0=(l_1,l_2,l_3,l_3,l_4,l_4,l_4,l_4).
$$
The initial comparison is $N/B\ge N(v_0)/B_+$ by monotonicity and the first-coordinate identity. A leaf marked R checks $C_*N(v_0)\ge B_+$ and finishes by the basis bound.

A leaf H with integer $z$ uses $n=N(v_0)$ and checks
$$
17l_1\ge20P,\quad u_4\le z,\quad 10z\le17P,\quad
225z^4 B_+\le(44n)^2,\quad 5B_+\le11N(v_0^{(j\to z)})
$$
for each of the four separate replacements $j=4,6,7,8$ in one-based order. The first inequality shows that the replacement of the first rank by $A$ cannot have occurred, since $A\le L$. If any nonbasis threshold reaches $z$, monotonicity gives the conclusion from the corresponding count alone. Otherwise all eight ranks are inside the flat-spectrum interval in the original scale. The physical inequality gives $5|K|\le(15/4)\sqrt{B_+z^4}\le11n$ in normalized degree-four units. This uses no initial upper bound on the nonbasis ranks.

The verifier reads one preorder tree per box. For every lower bound count, subtract one from each strict integer threshold and read the bits from high to low. Keep the set of masks whose labels still equal their allowed upper prefixes. Each of the sixteen assignments to the next four bits determines all eight label bits. Reject an excess at an active mask, remove any mask that becomes strictly smaller, and add multiplicities at identical states. Induction over bits proves that summing final multiplicities gives exactly $N$. The verifier checks the splits, terminal inequalities and consumption of the tree. Its comparisons use integer arithmetic. The certificate establishes those finite comparisons. The analytic reduction explains why they suffice at all register sizes.

The accompanying tree has twelve roots, $11305$ splits, $8502$ R leaves and $2815$ H leaves. The maximum depth is 27. The smallest first lower endpoint at an H leaf is 604 and the largest cutoff is 870. The program also compares $330$ small ordered quadruples with direct enumeration. The leaf alternatives prove the coefficient bound, and summing with the nonnegative weights gives the purity ratio.
