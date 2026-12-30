# A weighted six-projection inequality and a purity ratio bound

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W045 · First edition

A three-function rearrangement controls one contraction in the mixed coefficient. The estimate for the sizes of the rank fibers supplies a separate part of the bound $46/25$.

## Scope of the combined argument

For fixed nonbasis thresholds, the normalized count $N/B$ is nonincreasing in each basis rank. Evaluating it at the upper basis endpoints therefore gives a lower bound throughout the box. All counts are exact integers. The reported improvement over $46/25$ is $14484593/10^{15}$. An upper bound alone does not imply a positive entropy loss.

## Articles and computations

The notation and programs in the main text follow A045. Each article below links to its complete argument, sources and reproduction instructions.

- [A045 · Concavity on rank fibers and a proposed ratio bound of 46/25](../../articles/PC-ESP-01-A045/README.md) · [Full text](../../articles/PC-ESP-01-A045/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A045/code/README.md)
- [A044 · A weighted zero-sum triple bound from six projections](../../articles/PC-ESP-01-A044/README.md) · [Full text](../../articles/PC-ESP-01-A044/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A044/code/README.md)

## Main text

**Result.** The mixed coefficient method gives $\pi_*/\pi_{\rm CB}\le46/25$ for every pair of finite qubit registers. Exact comparison of the same certificate permits the slightly smaller upper bound $1839999985515407/10^{15}$. In particular the entropy loss is at most the base-two logarithm of this last fraction. This only bounds the gap from above. The argument neither exhibits a loss nor proves that the optimal universal constant exceeds one.

## Common setting and earlier work

[Open Quantum Problems E27](https://openquantumproblems.com/p/E27) asks whether nonincreasing Schmidt amplitudes paired in the computational basis minimize the second stabilizer entropy on a local unitary orbit. We use the four-copy representation of [Piotr Sierant, Appendix A](https://arxiv.org/pdf/2609.13106#page=20) and the affine counting approach of [Donahue](https://github.com/0thernes/nonlocal-magic-spectral-frontier). Our bound concerns the approximation problem. A ratio greater than one in an upper estimate supplies no example of strict improvement. The related bounds obtained from the same expansion should be compared on a single scale.

[Nie, Theorem 1.1](https://github.com/GhoulRabbit/schmidt-ordering-one-bit/blob/284f78d364387c9c07a0856637855abe99e6cb96/paper.pdf) gives $160/81$ at order two. His Lemma 4.1 and Proposition 4.2 supply the five-position estimate and the first fourth-moment argument. We include those steps to specify the normalization. The final comparison uses additional planes, six projections and concavity in one threshold.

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
Use Hölder's inequality on the four factors of $K$. Writing $\mathcal R$ for the multiset of all eight ranks and $\phi_r=X_r/\sqrt r$ gives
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

## Retaining a plane and one further position

Keep an affine plane $F$ of four positions and a position of rank $s$ outside the plane. Relabel affinely so the plane comes first and the extra position is fifth. Tracing out the last three positions forces the two copies of $y,u,v$ in the inner product to agree, since their three labels determine these variables. Summing over $y$ gives $s$, and the remaining operator is $qW_q$. Consequently
$$
\mathcal L\le \frac{s}{q}\sum_T\prod_{j\in F}\operatorname{Tr}(P_jT)
\le s\prod_{j\in F}\left(q^{-1}\sum_T|\operatorname{Tr}(P_jT)|^4\right)^{1/4}.
$$
The last step uses Hölder's inequality. There is no commutation assumption on the projections, which may come from conjugate frames.

## Projection moments on a commuting family

For a rank $r$ orthogonal projection $P_0$ set $\rho=P_0/r$, $y_T=|\operatorname{Tr}(\rho T)|^2$, $H=\sum_Ty_T=q/r$ by Pauli orthogonality. For $L\le r\le2L$ with $L$ a power of two define
$$
E_k(r)=\frac{r}{2L}\left(1+\left(\frac{2L-r}r\right)^{k-1}\right),\qquad k=4,6.
$$
On any maximal commuting family $\mathcal G$,
$$
H^{-1}\sum_{T\in\mathcal G}y_T^{k/2}\le E_k(r).
$$

Indeed the probabilities in a simultaneous eigenbasis satisfy $0\le p_i\le1/r$ and sum to one. The expectations, up to signs, are their unnormalized Walsh transform. The sum of even powers of this transform is convex and therefore bounded by its largest value at the vertices of the probability polytope. Those vertices are uniform on sets of size $r$. Two coordinates strictly between the bounds would allow opposite perturbations, while a single such coordinate is incompatible with the sum.

At a vertex the normalized sum is the number of ordered zero-sum $k$-tuples from the set divided by $r^{k-1}$ by character orthogonality. The initial interval maximizes this count by [Huczynska, Rakhmonov and Yip, Theorem 1.5](https://arxiv.org/pdf/2609.07855#page=3). For this special case, compress along any nonzero direction by moving each singly occupied coset to its smaller representative. Fix $k$ quotient labels summing to zero. An empty coset gives zero. If a full coset occurs, half of the choices sum to zero by toggling one occurrence. If every coset is a singleton, compression ensures that the only choice sums to zero, since the smaller representatives have zero at the highest bit of the direction and form a linear section. A hole preceding an occupied label gives a direction strictly decreasing the sum of occupied labels. Iteration therefore ends at the initial interval.

For powers of two the claimed bound is immediate from $0\le y_T\le1$. Otherwise the prefix lies in the group of size $2L\le q$. Write $b_\chi$ for the Walsh transform of the uniform law on it and $u=(2L-r)/r$. For nontrivial characters the complement gives $|b_\chi|\le u$ and Parseval gives $\sum_{\chi\ne1}|b_\chi|^2=u$. Hence the normalized moment is at most $(r/(2L))(1+u^{k-1})$, as asserted.

## A first projection bound

Any two anticommuting Pauli representatives have squared expectations summing to at most one by squaring real linear combinations. The strings with $y_T>1/2$ are therefore contained in a maximal commuting family, obtained by extending an isotropic space in the binary symplectic vector space. Outside that family use $y^2\le y/2$ and inside use $2y^2\le y+y^3$, equivalent to $y(1-y)^2\ge0$. It follows that
$$
q^{-1}\sum_T|\operatorname{Tr}(P_0T)|^4\le r^3G(r),\qquad
G(r)=\tfrac12+\tfrac12 E_6(r).
$$
Define $\Gamma(x)=x^3G(x)$ and $\lambda(x)=G(x)/x$. The latter decreases directly from the formula on each dyadic interval. The former increases. Indeed for $1\le s\le2$,
$$
\frac{4\Gamma(Ls)}{L^3}=2s^3+s^4+\frac{(2-s)^5}{s},
\qquad
\frac{d}{ds}\frac{4\Gamma(Ls)}{L^3}
=6s^2+4s^3-\frac{5(2-s)^4}{s}-\frac{(2-s)^5}{s^2}\ge4 .
$$
Both functions agree at adjacent interval endpoints. The inequality below is invariant under common scaling by a power of two.

## A stronger projection bound

For any density operator first suppose two anticommuting strings $P,Q$ satisfy $y_P,y_Q>2/5$. Set $\alpha=\sqrt{y_P+y_Q}$ and $A=(\langle P\rangle P+\langle Q\rangle Q)/\alpha$. Then $A$ is a Hermitian involution with expectation $\alpha>\sqrt{4/5}$. Each $R$ with $y_R>3/5$ commutes with both strings. Choose its sign to make the expectation positive. Positivity of $(I-A)(I-R)$ and Cauchy-Schwarz imply
$$
y_{PR}+y_{QR}\ge\langle AR\rangle^2\ge(\alpha+\sqrt{y_R}-1)^2
\ge y_R-1/5.
$$
The difference of the middle square from $\alpha^2+y_R-1$ is $2(1-\alpha)(1-\sqrt{y_R})\ge0$. The high set $\mathcal T$ and its translates by $P,Q$ are pairwise disjoint modulo phase, since their pairs of commutation signs are distinct. On $3/5<y\le1$ the inequality $y(y-3/5)\le(2/9)(2y-1/5)$ follows from $(y-1)(45y-2)\le0$. Thus
$$
\sum_R y_R^2-\tfrac35 H\le\tfrac29\sum_{R\in\mathcal T}(y_R+y_{PR}+y_{QR})\le\tfrac29 H.
$$
In this branch the normalized second moment is at most $37/45$.

Otherwise all strings with $y_T>2/5$ belong to one commuting family. Outside use $y^2\le2y/5$, and inside use $y^2\le2y/5+y^2/5+2y^3/5$. For a normalized projection the preceding commuting estimates then allow us to replace $G$ by
$$
G_*(x)=\max\{37/45,\ 2/5+E_4(x)/5+2E_6(x)/5\}.
$$
The second branch is $(4G+E_4)/5$. Here $E_4(x)/x$ is nonincreasing, and the derivative of $2Lx^3E_4(x)=x^4+x(2L-x)^3$ is at least $x^3$, since $0\le2L-x\le x$. Taking a maximum with the constant branch preserves the required two monotonicities. From here on set $\Gamma(x)=x^3G_*(x)$ and $\lambda(x)=G_*(x)/x$.

## Plane inequalities

Index basis ranks by $r=(a,b,c,d)$ and put $t=(h,g,f,e)$. Thus $t_i$ is the rank on the triple sum omitting basis label $i$. For each $i$, the other three basis positions and this triple sum form an affine plane. Keep that plane and the basis position of rank $r_i$ outside it. Applying the five-projection inequality on both registers and dividing by $B^4$ gives
$$
(|K|/B)^4\le\Gamma(t_i)\prod_{j\ne i}\lambda(r_j). \tag{1}
$$

There is a second choice. Each complementary pair $(r_i,t_i)$ has mask sum $15$. Two such pairs indexed by $i,j$ with $\{i,j,k\}=\{2,3,4\}$ form a plane. Keep $a$ outside it to obtain
$$
(|K|/B)^4\le\Gamma(t_i)\Gamma(t_j)\lambda(r_i)\lambda(r_j)/r_k^4. \tag{2}
$$
This expression does not use the smallest rank.

## Six projections and three pairs

In a local contraction replace two projections by identities. Pair the six remaining positions along the difference of the deleted points. For each pair send one rank to a triple $X$ and the other to $Y$, independently. Let $P$ be a power of two and put
$$
D_P(a,b,c)=P+\frac{(a-P)(b-P)(c-P)}{P^2},\qquad
F_P(a,b,c)=abcD_P(a,b,c)
$$
when all three ranks belong to $[P,2P]$. For an arbitrary triple one may instead use $D_P(a,b,c)=\min(a,b,c)$. We claim
$$
\mathcal L^2\le F_P(X)F_P(Y).
$$
This holds for each of the four groupings up to exchange. If $q=P$ and the interval formula is needed, first embed every original projection by tensoring with a fixed computational zero projector. The tensor factors into those for dimensions $q$ and two after grouping corresponding bits. The all-zero coefficient is one, so the contraction is unchanged. We can now replace two projections by identities in the enlarged space.

By affine relabeling take the deleted positions to be the first and fifth. Write $A_i$ for the three retained row projections and $B_i$ for the transposes of the three retained column projections, which are still orthogonal projections. In the matrix representation of the tensor, the trace on the dropped pair gives $q\delta_{R,S}$ on expanding the two Pauli sums, as in the derivation in [Sierant, Appendix A](https://arxiv.org/pdf/2609.13106#page=19). Thus
$$
\mathcal L\le q^{-1}\sum_R\prod_{i=1}^3\operatorname{Tr}(A_i R B_i R).
$$
Set $h_U(T)=\operatorname{Tr}(UT)$ and let $[R,T]$ be the anticommutation bit. Each trace is $q^{-1}\sum_T(-1)^{[R,T]}h_{A_i}(T)h_{B_i}(T)$. Character orthogonality on the binary group of phase-free labels gives
$$
\mathcal L\le q^{-2}\sum_{T_1+T_2+T_3=0}\prod_{i=1}^3 h_{A_i}(T_i)h_{B_i}(T_i).
$$
The labels add in the binary group, independently of operator phases. Each pair shares its argument $T_i$, so Cauchy-Schwarz permits independent choices of which factor enters which group. The chosen legs need not form one plane. It suffices for one group of projections $U_i$ with ranks $x_i$ to prove
$$
q^{-2}\sum_{T_1+T_2+T_3=0}\prod_{i=1}^3 h_{U_i}(T_i)^2\le F_P(x_1,x_2,x_3).
$$
The functions $f_i=h_{U_i}^2/x_i^2$ take values in $[0,1]$ and have masses $m_i=q/x_i$ by Pauli orthogonality. Replacing any one $f_i$ by one leaves two free summations. Taking the best of the three bounds gives the minimum-rank alternative.

## Rearrangement with fractional masses

Among three functions on a binary vector group with values in $[0,1]$ and prescribed masses, the zero-sum triple expression is maximized by filling initial intervals in binary integer order, allowing one last fractional value. To prove this start at a maximum and replace one function at a time by an extreme point without decreasing the objective, which is separately linear. Each extreme point has at most one fractional value, since two could be perturbed in opposite directions. It is a convex combination of indicators of two nested sets whose sizes are the floor and ceiling of its mass. Expand the three combinations. By [Huczynska, Rakhmonov and Yip, Theorem 1.5](https://arxiv.org/pdf/2609.07855#page=3), each indicator triple can be replaced by initial intervals of the same sizes. Recombination proves the assertion, including integral masses.

Suppose $P\le x_i\le2P$ with $q\ge2P$. Set $s=q/(2P)$, a power of two. The masses lie in $[s,2s]$. Each fractional prefix equals one on a subgroup of size $s$ and has remaining mass $m_i-s$ on the other coset inside the subgroup of size $2s$. A zero-sum triple has either zero or two entries in that other coset. The first case contributes $s^2$. In the second case the two entries determine the third, of weight one. Thus the maximum is
$$
s^2+\sum_{i<j}(m_i-s)(m_j-s).
$$
Multiplying by $(x_1x_2x_3)^2/q^2$ gives
$$
\frac{(x_1x_2x_3)^2}{4P^2}
\left(1+\sum_{i<j}\frac{(2P-x_i)(2P-x_j)}{x_i x_j}\right)
=x_1x_2x_3\left(P+\frac{\prod_i(x_i-P)}{P^2}\right),
$$
as required. A fractional prefix in this relaxation need not come from an actual projection.

## Unequal basis ranks

Write $r=(a,b,c,d)$ and $t=(h,g,f,e)$, so the position of rank $t_i$ is opposite that of rank $r_i$, with masks differing by 15. Keep the basis and two other positions $t_i,t_j$, deleting $t_k,t_\ell$ with all four indices distinct. The three pairs are $(r_i,t_j),(r_j,t_i),(r_k,r_\ell)$. Using the same grouping on both registers gives
$$
(|K|/B)^2\le t_i t_jD_P(X)D_P(Y)/B . \tag{3}
$$
When $r_1<P$ and every other retained rank is in $[P,2P]$, use the minimum-rank alternative for the triple containing $r_1$. This cancels $r_1$ in the denominator and gives exactly the value obtained by replacing that rank by $P$. In the common interval $D_P$ increases weakly in each coordinate, while $D_P(a,b,c)/a=w+(P/a)(1-w)$ with $w=(b-P)(c-P)/P^2\in[0,1]$ is nonincreasing in $a$. Thus the right side of (3) is bounded above by taking lower endpoints for basis ranks and upper endpoints for the two others. It is invariant under common scaling of ranks and $P$.

For equal ranks $r$ the bound reads $|K|/r^4\le(r/P)^2-3r/P+3$. In unequal ranks its usefulness is that the two discarded positions are unconstrained.

## Concavity in one fixed position

Consider any collection of binary linear forms on equal-length bit strings. Fix all prefix bounds except the bound at one position. Let $A(j)$ count solutions where that label is exactly $j$. Then $A(j)$ is nonincreasing in $j$.

For $j<k$ let $w=j\oplus k$ and let $m$ be its highest set bit. In each variable choose the representative of its coset modulo the span of $w$ having bit $m$ zero. This is a linear section. Fix all representatives. The remaining choices are binary coefficients of $w$, and every label is its fixed representative plus a linear combination of these coefficients times $w$. A prefix restriction either rules out the entire coset, permits both points or requires the bit $m$ to vanish. After discarding impossible cosets all these equations are homogeneous. If the designated label has a representative different from $j$, neither fiber contributes. Otherwise the choices giving bit one there form either an empty set or a translate of the kernel giving bit zero. Summing over representatives proves the comparison.

The prefix count starts at zero and has nonincreasing increments in each coordinate separately. Thus for fixed nonbasis thresholds $t$, the ratio $N(r,t)/B$ is nonincreasing in each basis rank, by averaging these increments. No joint concavity is required. Common dyadic scaling extends the comparison to dyadic arguments.

Fix basis bounds $u$ and nonbasis lower bounds $v$, using four coordinates for each. Choose $z_i>v_i$ and write $v^{(i)}$ for the vector with only coordinate $i$ increased to $z_i$. For $t\ge v$ we have
$$
N(u,t)-N(u,v)\ge\sum_i\min\left(1,\frac{t_i-v_i}{z_i-v_i}\right)
\left(N(u,v^{(i)})-N(u,v)\right).
$$
Indeed the points added by raising just one coordinate violate exactly one of the old constraints. Those classes are disjoint, and the single-coordinate bound on each follows by concavity up to $z_i$ and monotonicity beyond it.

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

## Tree using upper basis endpoints

First use $C_*=46/25$. If $c\le L/8$ the first block estimate with $J=8$ gives $N/B\ge(13/20)(8/9)>25/46$. If $b\le C/16$ the second estimate with $J=16$ gives $N/B\ge(13/20)(16/17)^2>25/46$. Otherwise put $P=1024$ and scale by $P/L$. Use $\max(a,A)$ as the first coordinate solely for locating the point in the tree. The twenty initial boxes are
$$
[V,2V]^2\times[U,2U]\times[P,2P],
\qquad U\in\{1024,512,256,128\},\quad V\in\{U,U/2,U/4,U/8,U/16\}.
$$
The bounds follow from $U=PC/L$ and $V=PA/L$. Replace lower and upper endpoints by prefix maxima $l$ and suffix minima $u$, respectively, preserving every ordered point. A split at an indicated coordinate uses the integer floor of the midpoint, strictly inside the interval and included in both closed children.

Let $B_+=\prod u_j$ and $B_-=\prod l_j$. Start with nonbasis lower bounds $v=(l_4,l_4,l_4,l_3)$ in $t$ order and count $n=N(u,v)$. The use of upper basis endpoints is justified by concavity, since the actual $r$ still satisfies $r\le u$ even when its first component was raised for locating the box. We maintain
$$
t\ge v,\qquad N(u,t)\ge n,\qquad
N(r,t)/B\ge N(u,t)/B_+\ge n/B_+ .
$$
Whenever $C_*n\ge B_+$ the basis bound finishes the proof. Direct leaves R check this initially. Otherwise put $T=C_*n/B_+$. Any case with $|K|/B\le T$ has already been bounded as required. The following updates keep only the remaining cases. Each new count is combined with the existing lower bound by taking their maximum.

## Three kinds of update

All leaves invoking physical bounds have $l_1\ge P$. If the actual first basis rank is below $l_1$, necessarily $A=L$ and $l_1=P$ in the normalized coordinates.

**Plane update P.** For each proposed new lower bound $z_i>v_i$ verify
$$
\Gamma(z_i)\prod_{j\ne i}\lambda(l_j)\le T^4 .
$$
By (1), $t_i\le z_i$ is covered. When $l_1=P$ only the update $i=1$ is used, so no artificially raised rank enters the product. Test each proposed change against the same old $T$, update $v$, then use $N(u,v)$ as a new lower bound.

**Pair update C.** Select a set $S$ of at least two nonbasis indices and one $P\le z\le2P$. For every pair $i,j\in S$ check that $t_i,t_j\le z$ implies $|K|/B\le T$. One option is (3) using basis lower endpoints and $z$ for both nonbasis ranks. The pairing is reconstructed from the discarded masks. Any one of the four assignments suffices. If the true first rank is below $P$, its cancellation in (3) permits the endpoint $P$. Alternatively for $i,j\ne1$ use (2) with $\Gamma(z)^2\lambda(l_i)\lambda(l_j)\le(Tl_k)^4$ for the remaining $k\in\{2,3,4\}$.

At most one selected rank can therefore be at most $z$. For each possible exceptional index increase the other selected lower bounds temporarily to $\max(v_j,z)$ and count at $u$. The minimum over exceptions is a valid lower bound, including the case of no exception. The permanent vector $v$ is unchanged.

**Overlap update H.** Require $17l_1\ge20P$, $10u_4\le17P$ and $v_i<z_i\le17P/10$. Let $\Delta=\max_i(z_i-v_i)/v_i$. Check
$$
\frac9{16}(1+\Delta/4)^4\prod_i v_i\le T^2B_- .
$$
If the four coefficients in the concavity estimate sum to at least one then $\min_i N(u,v^{(i)})$ is a lower bound. Otherwise all $t_i<z_i$ and $\sum_i(t_i-v_i)/v_i\le\Delta$. The arithmetic-geometric mean inequality now gives $\prod_i t_i\le(1+\Delta/4)^4\prod_i v_i$. Every rank lies in the overlap interval and the first rank could not have been raised. Therefore $(|K|/B)^2\le(9/16)\prod_i t_i/B\le T^2$. This justifies using the minimum of the four counts on all remaining cases. The denominator here must use $B_-$, since an upper bound for the normalized coefficient is required.

## Finite arithmetic

The verifier reads one preorder tree per box. For every lower bound count, subtract one from each strict integer threshold and read the bits from high to low. Keep the set of masks whose labels still equal their allowed upper prefixes. Each of the sixteen assignments to the next four bits determines all eight label bits. Reject an excess at an active mask, remove any mask that becomes strictly smaller, and add multiplicities at identical states. Induction over bits proves that summing final multiplicities gives exactly $N$. The verifier checks the splits, terminal inequalities and consumption of the tree. Its comparisons use integer arithmetic. The certificate establishes those finite comparisons. The analytic reduction explains why they suffice at all register sizes.

There are eleven bits per label. The total multiplicity never exceeds $2^{44}$, so the integer additions used for counting are exact in binary64. Products and comparisons use arbitrary precision integers. The recorded tree has $3746$ splits, $683$ direct leaves and $3083$ mixed leaves. The $25369$ steps include $18393$ P, $5948$ C and $1028$ H updates. The pair tests use six projections $9746$ times and two complementary pairs $3456$ times. No order-enumeration step is used. The longest leaf has fifty steps. These checks give the coefficient bound for every box, and the nonnegative prefix expansion yields the stated ratio.

A separate small-group check covers $65792$ threshold tuples at group sizes two and four, including $394240$ fiber comparisons and $1033984$ two-coordinate increments. The complex tensor test checks signs and conjugations in the six-position identity. These diagnostics supplement the general arguments.

## Precision of the finite certificate

The fixed tree also permits a strict improvement over $C_0=46/25$. Let $C$ be a proposed smaller constant. For a comparison $X\le Y$ evaluated at $C_0$, write it in the form $X\le (C/C_0)^pY$. The power $p$ is one for the direct and final count tests, two for the six-projection and overlap tests, and four for the single-plane and complementary-plane tests. These exponents follow by substitution of $T=Cn/B_+$ in the respective formulas. The chosen grouping in each six-projection test can be held fixed. For the overlap step the implementation tests each of the four relative increments separately, equivalent to using the maximum.

The program refine-185.cjs retains a largest fraction $X/Y$ in each of these six classes by integer cross multiplication. No count depends on $C$ once the tree and proof choices are fixed. With $d=10^{15}$, $m_0=46d/25$ and $m=1839999985515407$, the six checks $m_0^p X\le m^pY$ all pass. The two remote-scale estimates also exceed $d/m$ by direct cross multiplication. Thus every comparison used by the certificate remains valid with $C=m/d$. Replacing $m$ by $m-1$ fails a retained comparison. This last observation concerns one set of proof choices on one grid. It gives no lower bound for the mathematical optimum.

## Attribution within the study

**A044 and A045.** The weighted zero-sum estimate enters the rank-fiber argument. The fractional relaxation gives no realization theorem for projections. The six-leg calculation supports the bound $46/25$.
