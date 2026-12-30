# Projection inequalities for the stabilizer purity ratio

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W042 · First edition

Two families of planes give a proposed upper bound of $191/100$ for the ratio. A separate certificate with a smaller subdivision yields $63/32$.

## Scope of the combined argument

The first bound is smaller because $191\cdot32=6112<6300=63\cdot100$. In the anticommuting case the high-expectation set and its two translates are pairwise disjoint. In the final plane test both ranks must lie below or at the cutoff for the two-rank bound to apply. If either rank exceeds the cutoff, a separate count for that rank suffices.

## Articles and computations

The notation and programs in the main text follow A042. Each article below links to its complete argument, sources and reproduction instructions.

- [A042 · Anticommuting branches and a proposed ratio bound of 191/100](../../articles/PC-ESP-01-A042/README.md) · [Full text](../../articles/PC-ESP-01-A042/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A042/code/README.md)
- [A040 · Five projections and an error bound below one bit](../../articles/PC-ESP-01-A040/README.md) · [Full text](../../articles/PC-ESP-01-A040/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A040/code/README.md)

## Main text

**Result.** A division into commuting and anticommuting cases gives $\pi_*/\pi_{\rm CB}\le191/100$. The corresponding loss is at most $\log_2(191/100)$ bits. This bound uses two kinds of affine planes and a finite tree whose integer tests are included.

## Common setting and earlier work

[Open Quantum Problems E27](https://openquantumproblems.com/p/E27) asks whether nonincreasing Schmidt amplitudes paired in the computational basis minimize the second stabilizer entropy on a local unitary orbit. We use the four-copy representation of [Piotr Sierant, Appendix A](https://arxiv.org/pdf/2609.13106#page=20) and the affine counting approach of [Donahue](https://github.com/0thernes/nonlocal-magic-spectral-frontier). Our bound concerns the approximation problem. A ratio greater than one in an upper estimate supplies no example of strict improvement. The related bounds obtained from the same expansion should be compared on a single scale.

[Nie, Theorem 1.1](https://github.com/GhoulRabbit/schmidt-ordering-one-bit/blob/284f78d364387c9c07a0856637855abe99e6cb96/paper.pdf) gives the factor $160/81$ at order two. We give the plane estimate of his Lemma 4.1 and the commuting-family argument of his Proposition 4.2, then sharpen the projection estimate by separating the anticommuting case. We also test planes containing two nonbasis positions.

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

There is also a version for varying other thresholds. If $a\le L$ and all seven others are in $[L,2L]$, then $N(v)/a$ is independent of $a$. Fix the one high bit of each variable at scale $L$. The first bit is zero. A constraint requiring a low-bit test has high label one. Adding the high-bit vector to the all-ones vector gives a direction with first coordinate one and value zero on all such masks, since they have odd weight. A bound $2L$ is automatic and a bound $L$ with high label one is impossible. The same translation proves the assertion.

## Certificate with two kinds of planes

Use $C_*=191/100$. For $c\le L/8$ use the first scale test with $J=8$. For $b\le C/16$ use the second with $J=16$. Both lower bounds exceed $100/191$. Otherwise set $P=1024$ and use $U=1024,512,256,128$ with $V=U,U/2,U/4,U/8,U/16$ at each $U$.

Normalize all thresholds by $P/L$. The remaining ranges for $U=PC/L$ and $V=PA/L$ give the boxes
$$
[V,2V]^2\times[U,2U]\times[P,2P].
$$
We retain nondecreasing points. At each node replace lower endpoints by their prefix maxima $l$ and upper endpoints by their suffix minima $u$. This loses no such point. A split label from zero through three specifies a coordinate. Split at the integer floor of the midpoint, checking that it is interior and retaining the shared boundary in both children. Put
$$
B_+=\prod_{j=1}^4u_j,\qquad v_0=(l_1,l_2,l_3,l_3,l_4,l_4,l_4,l_4).
$$
The initial comparison is $N/B\ge N(v_0)/B_+$ by monotonicity and the first-coordinate identity. A leaf marked R checks $C_*N(v_0)\ge B_+$ and finishes by the basis bound.

## Updating nonbasis thresholds

At a P leaf allow several rounds of increases to the four nonbasis lower bounds, initially $(l_4,l_4,l_4,l_3)$ in $t$ order. A zero in a round leaves that component unchanged. Let $v$ denote the current eight bounds in mask order. Every surviving point satisfies $N/B\ge N(v)/B_+$. For the first count we proved this above. For later counts we require $l_1\ge P$. If a first-coordinate replacement took place, this forces $A=L$ and $a'=l_1=P$ in normalized units. First lower the remaining seven bounds to the certificate values, all in $[P,2P]$. The second translation identity then justifies replacing the first rank in numerator and denominator. Enlarging the denominator to $B_+$ is safe. These reductions never require an upper bound on the actual nonbasis ranks.

Put $T=C_*N(v)/B_+$. If $T\ge1$ the basis bound finishes the proof. Otherwise, for each proposed increase to $z_i$ with $z_i\le2P$, check
$$
\Gamma(z_i)\prod_{j\ne i}\lambda(l_j)\le T^4.
$$
If the actual $t_i$ is at most $z_i$, monotonicity in (1) proves $|K|/B\le T$ and that point is covered. Other points have $t_i>z_i$, so using $z_i$ as a lower bound is conservative. When $l_1=P$ the verifier permits only $i=1$, avoiding use of a possibly enlarged first basis rank in the product. Every change within one round is tested against the same old count. After each round recompute $N(v)$ before continuing.

An ordinary terminal must pass $C_*N(v)\ge B_+$. An optional final X step instead designates two distinct indices $i,j$ among $2,3,4$ and a common cutoff $z\le2P$ above both current lower bounds. Indices in the file start at zero. Let $k$ be the unused index among $2,3,4$. With $T$ recomputed from the current $v$, require
$$
\Gamma(z)^2\lambda(l_i)\lambda(l_j)\le(Tl_k)^4,\qquad
C_*N(v^{(t_i\to z)})\ge B_+,\quad C_*N(v^{(t_j\to z)})\ge B_+.
$$
If both actual ranks are at most $z$, (2) finishes the proof. If either is larger, the corresponding one-coordinate count alone suffices. This step never assumes both can be raised.

The verifier reads one preorder tree per box. For every lower bound count, subtract one from each strict integer threshold and read the bits from high to low. Keep the set of masks whose labels still equal their allowed upper prefixes. Each of the sixteen assignments to the next four bits determines all eight label bits. Reject an excess at an active mask, remove any mask that becomes strictly smaller, and add multiplicities at identical states. Induction over bits proves that summing final multiplicities gives exactly $N$. The verifier checks the splits, terminal inequalities and consumption of the tree. Its comparisons use integer arithmetic. The certificate establishes those finite comparisons. The analytic reduction explains why they suffice at all register sizes.

The twenty trees contain $50607$ splits and $50627$ leaves. Of these, $31029$ use only the basis, $16734$ close with the first plane rule and $2864$ use the final pair rule. There are $79685$ rounds and $201280$ nonzero updates. The maximum depth is 28. The supplemental tests examine the $65535$ nonempty subsets of a sixteen-element binary group, $12614$ parameter choices for single-qubit examples and $80440$ translation tests. Among the parameter choices $1260$ enter the anticommuting branch. These checks support the finite calculation without replacing the analytic reduction.

## Additional arguments and certificates

### [A040](../../articles/PC-ESP-01-A040/paper.md)

### Certificate for the ratio below two

Use $C_*=63/32$. For $c\le L/4$ and $b\le C/8$ the two scale tests with $J=4,8$, respectively, give lower bounds exceeding $32/63$. Either condition suffices. Otherwise set $P=512$ and use $U=512,256,128$ with $V=U,U/2,U/4,U/8$ at each $U$.

Normalize all thresholds by $P/L$. The remaining ranges for $U=PC/L$ and $V=PA/L$ give the boxes
$$
[V,2V]^2\times[U,2U]\times[P,2P].
$$
We retain nondecreasing points. At each node replace lower endpoints by their prefix maxima $l$ and upper endpoints by their suffix minima $u$. This loses no such point. A split label from zero through three specifies a coordinate. Split at the integer floor of the midpoint, checking that it is interior and retaining the shared boundary in both children. Put
$$
B_+=\prod_{j=1}^4u_j,\qquad v_0=(l_1,l_2,l_3,l_3,l_4,l_4,l_4,l_4).
$$
The initial comparison is $N/B\ge N(v_0)/B_+$ by monotonicity and the first-coordinate identity. A leaf marked R checks $C_*N(v_0)\ge B_+$ and finishes by the basis bound.

### Updating nonbasis thresholds

At a P leaf allow several rounds of increases to the four nonbasis lower bounds, initially $(l_4,l_4,l_4,l_3)$ in $t$ order. A zero in a round leaves that component unchanged. Let $v$ denote the current eight bounds in mask order. Every surviving point satisfies $N/B\ge N(v)/B_+$. For the first count we proved this above. For later counts we require $l_1\ge P$. If a first-coordinate replacement took place, this forces $A=L$ and $a'=l_1=P$ in normalized units. First lower the remaining seven bounds to the certificate values, all in $[P,2P]$. The second translation identity then justifies replacing the first rank in numerator and denominator. Enlarging the denominator to $B_+$ is safe. These reductions never require an upper bound on the actual nonbasis ranks.

Put $T=C_*N(v)/B_+$. If $T\ge1$ the basis bound finishes the proof. Otherwise, for each proposed increase to $z_i$ with $z_i\le2P$, check
$$
\Gamma(z_i)\prod_{j\ne i}\lambda(l_j)\le T^4.
$$
If the actual $t_i$ is at most $z_i$, monotonicity in (1) proves $|K|/B\le T$ and that point is covered. Other points have $t_i>z_i$, so using $z_i$ as a lower bound is conservative. When $l_1=P$ the verifier permits only $i=1$, avoiding use of a possibly enlarged first basis rank in the product. Every change within one round is tested against the same old count. After each round recompute $N(v)$ before continuing.

After the last round the verifier requires $C_*N(v)\ge B_+$. All leaves therefore establish $|K|\le C_*N$.

The verifier reads one preorder tree per box. For every lower bound count, subtract one from each strict integer threshold and read the bits from high to low. Keep the set of masks whose labels still equal their allowed upper prefixes. Each of the sixteen assignments to the next four bits determines all eight label bits. Reject an excess at an active mask, remove any mask that becomes strictly smaller, and add multiplicities at identical states. Induction over bits proves that summing final multiplicities gives exactly $N$. The verifier checks the splits, terminal inequalities and consumption of the tree. Its comparisons use integer arithmetic. The certificate establishes those finite comparisons. The analytic reduction explains why they suffice at all register sizes.

Here $29271$ splits give $29283$ leaves, including $17250$ R and $12033$ P leaves. The $32331$ rounds use $85022$ nonzero updates. Of the P leaves, $2021$ have first lower endpoint 512. There are at most seven rounds per leaf. A separate Gaussian-integer test checks $116480$ plane identities and $66048$ ordered tuples, including $59476$ nonreal coefficients. Of $1267$ direct Pauli evaluations, $512$ use unequal registers. These examples check phases and normalization. The argument for arbitrary dimensions uses the tensor identity and tree coverage.

## Attribution within the study

**A040 and A042.** The commuting and anticommuting cases give $191/100$. The separate subdivision yields $63/32$. The entropy loss is the logarithm of the ratio.
