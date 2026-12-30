# Extremal entropy and purity gains for three qubit pairs

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A073

**Abstract.** We compute the largest possible entropy reduction and absolute purity increase when three qubit pairs are optimized jointly. Both extrema require three equal single-pair spectra, but the two maximizing probabilities differ. We quantify the loss caused by unequal spectra. One proof uses a rotation giving the exact joint optimum. A second comparison determines the extrema directly with a weaker bound at individual spectra.

## The optimization and the benchmark

On a pure state of total dimension $D$ put $\pi=D^{-1}\sum_P\langle P\rangle^4$, using one Hermitian Pauli string per label. We minimize $-\log_2\pi$ over independent local unitaries on the two qubit registers. Their dimensions can differ. Let $\mu_0\ge\cdots\ge\mu_7>0$ be the positive Schmidt amplitudes, with all remaining entries zero. Write $p_i=\mu_i^2$, $\Delta=\prod_i\mu_i$ and $x_A=\prod_{i\in A}\mu_i$. We allow unnormalized amplitudes and divide degree-eight expressions by $(\sum_i p_i)^4$ at the end.

Identify $V=\{0,\ldots,7\}$ with $\mathbb F_2^3$. Of its seventy four-subsets, the fourteen with zero binary sum are affine planes. Denote this collection by $\mathcal A$. For the sorted representative with coefficients $\mu_i$ on $|i\rangle|i\rangle$ and all extra bits fixed at zero, the unnormalized purity is

$$
 \pi_0=7\left(\sum_i p_i^2\right)^2-6\sum_i p_i^4+
      168\sum_{F\in\mathcal A}x_F^2+1344\Delta.
$$

[Kang](https://github.com/d3741141-arch/e27-stabilizer-entropy) treats two three-qubit registers. The [E27 catalog](https://openquantumproblems.com/p/E27) lists an unrefereed [manuscript by Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf) claiming optimality through rank eight for arbitrary qubit registers. We allow arbitrary embeddings and do not rely on that claim. See [Sierant's Conjecture 1](https://arxiv.org/pdf/2609.13106#page=3).

## Operation class and previous results

Each pair contributes one qubit to each party. The parties may rotate all their local qubits jointly, including additional zero Schmidt directions. The optimization is over arbitrary complex unitaries. [Jha, Luo, Kemper and Bakalov](https://arxiv.org/pdf/2611.07003#page=7) explicitly note that unrestricted qubit operations can improve the answer with three pairs. Their [Proposition S4](https://arxiv.org/pdf/2611.07003#page=17) concerns parity-preserving operations. The transposition of binary labels 011 and 100 changes parity. [Wu, (VIII.31)](https://arxiv.org/pdf/2611.21490#page=20) gives a finite-copy interval and separates the sorted value from unrestricted optimality beyond two copies. [Cao et al., Theorem 4 and Appendix D.1](https://arxiv.org/pdf/2403.07056v4#page=10) state the order-two sorting result for paired computational labels. [Nistal](https://raw.githubusercontent.com/n1stal/conjecture-lab/7dca1f9cd67dd76c19b86631da162b494a3bd705/research/schmidt-reference-renyi/README.md) proves optimality of sorted Schmidt labels under simultaneous computational-basis permutations at integer orders at least two. Our upper bounds below also address changes of basis in larger local registers.

## A single pair

For the normalized pair proportional to $|00\rangle+u|11\rangle$ put

$$
 J(u)=\tfrac12\left(1+\left(\frac{1-u^2}{1+u^2}\right)^4+
                         \left(\frac{2u}{1+u^2}\right)^4\right).
$$

Only $II,ZZ,ZI,IZ,XX,YY$ can have nonzero expectation. The first two give one, the next two give $(1-u^2)/(1+u^2)$ and the last two have opposite signs and magnitude $2u/(1+u^2)$. Hence $J$ is the purity. Pauli sums multiply on tensor products. Optimality for one pair also follows from [Sierant's rank bound](https://arxiv.org/pdf/2609.13106#page=4).

## What the middle transposition achieves

Take three rank-two pairs with larger-to-smaller amplitude ratios $x\ge y\ge z\ge1$. Let $P$ be the product of the separately optimized purities, $S_*$ the purity of the sorted matching and $U_*$ the joint maximum. Put

$$
 \begin{aligned}
 f(r)&=r^8+14r^4+1,\qquad R=f(x)f(y)f(z),\\
 N_*&=(1+x^2)^4(1+y^2)^4(1+z^2)^4,\\
 B_*&=(y^2z^2-x^2)(x^2z^2-y^2)(x^2y^2-z^2)(x^2y^2z^2-1).
 \end{aligned}
$$

The pair calculation gives $P=R/N_*$. The binary product order is

$$
 (xyz,xy,xz,x,yz,y,z,1).
$$

It needs only a swap of positions three and four when $x<yz$. Write $a=(x^2+x^{-2})/2$ and similarly $b,c$ for $y,z$. Then

$$
 \Delta=(xyz)^4,\quad D_*=1+2abc-a^2-b^2-c^2,\quad B_*=4\Delta D_* .
$$

To check the change, put $A'=\log x,B'=\log y,C'=\log z$. The products for each complementary pair are $\sqrt\Delta e^{\pm w}$. Before the swap the seven $w$ up to sign are $2A',2B',2C',0,0,0,0$. After the swap they are

$$
 A'+B'+C',\ A'+B'-C',\ A'-B'+C',\ -A'+B'+C',\ 0,0,0 .
$$

These follow by listing the planes containing zero. In the sum of $\cosh(2w)$ the first four terms change from $2(a^2+b^2+c^2)-2$ to $4abc$. Hence the plane sum of squared products changes by $4\Delta D_*$, which factors as $B_*$ by direct expansion. The invariant terms do not change. The last three factors of $B_*$ are positive for $x<yz$ and nonnegative throughout the ordered domain. We have proved

$$
 S_*=\frac{R+168\max(B_*,0)}{N_*},\qquad U_*\ge S_* .
$$

If one pair is a product state, the remaining rank is at most four. The two remaining pairs can be ordered by exchanging whole pairs so their tensor order is sorted. [Sierant's Theorem 2](https://arxiv.org/pdf/2609.13106#page=4) gives $U_*=S_*=P$ in that case. No rank-eight orbit assertion is needed there.

## Reduction to one frame

Write the state using orthonormal columns as $\sum_i\mu_i u_i\otimes\overline{v_i}$ with frames $U,V'$ in dimensions $d_A,d_B$. For $M=\operatorname{diag}(\mu_i)$ put

$$
 T_U=d_A^{-1}\sum_P (M^{1/2}U^\dagger P U M^{1/2})^{\otimes4},\qquad
 G(U)=\operatorname{Tr}T_U^2 .
$$

Define $T_{V'}$ likewise. Expanding a joint Pauli expectation gives a trace of the product of the two compressed matrices, up to a sign from transposition. The fourth power removes the sign. Thus the unnormalized purity is $\operatorname{Tr}(T_U T_{V'})\le\sqrt{G(U)G(V')}$, the rectangular form of [Sierant's Lemma 1](https://arxiv.org/pdf/2609.13106). For the identical frames the trace equals $G(U)$. If $G\le\pi_0$ on both sides, equality requires $T_U=T_{V'}$ and both squared norms equal to $\pi_0$.

In one dimension $d=2^n\ge8$, let $\Pi=d^{-2}\sum_P P^{\otimes4}$ restricted to $\Lambda^4\mathbb C^d$. This is an orthogonal projection since fourth powers remove Pauli multiplication phases. For increasing index sets let $u_A$ be the unit wedge of those columns. Put $q=4/d$, $N=UMU^\dagger$ and

$$
 \begin{aligned}
 C_A&=q^{-1}|\Pi u_A\rangle\langle\Pi u_A|,\quad b_A=\operatorname{Tr}C_A,\\
 C&=\sum_A C_A,\qquad X=\sum_A x_A C_A,\qquad Y=\sum_A x_A^2 C_A .
 \end{aligned}
$$

Matrices here act on the range of $\Pi$. Complete the frame and pad the spectrum with zeros. [Sierant's Proposition 2 and (B85)](https://arxiv.org/pdf/2609.13106#page=9) give

$$
 G(U)=7\left(\sum_i p_i^2\right)^2-6\sum_i p_i^4
 +96\operatorname{Tr}X^2+72\operatorname{Tr}Y-\mathcal D(N),\qquad
 \mathcal D(N)\ge0 .
$$

Indeed the compressed fourth exterior power of $N$ is $qX$, and the trace for $N^2$ is $q\operatorname{Tr}Y$. The coefficients are $6d^2q^2$ and $18dq$. At a computational diagonal the defect vanishes. By the parallel-plane expansion in Sierant's (39), a nonplane gives zero, each plane gives a rank-one projection, and the two complementary planes of each direction give the same projection. Distinct directions give orthogonal projections. Extra planes outside the eight positions have weight zero. Thus $X_0$ has the seven eigenvalues $x_F+x_{F^c}$, one per complementary pair, apart from zeros. Subscript zero denotes the sorted representative. Consequently

$$
 b_A^0=\mathbf1_{\{A\in\mathcal A\}},\qquad
 \operatorname{Tr}X_0^2=\operatorname{Tr}Y_0+14\Delta .
$$

## Occupation inequalities

On the chosen eight columns, for every $i$,

$$
 \sum_{A\ni i}C_A\preceq I,\qquad
 \sum_{A\not\ni i}C_A\preceq I,\qquad C\preceq2I .
$$

For the first, complete to a basis. The number operator of one vector on the exterior power is the sum of its one-particle projections in the four slots. Between copies of $\Pi$ one can average over simultaneous Paulis, replacing each one-particle projection by $I/d$. The complete occupation compresses to $qI$ and dropping columns preserves the inequality. For the second, on the span $T$ of the other seven vectors [Sierant's Theorem 22](https://arxiv.org/pdf/2609.13106#page=34) gives $P\Pi P\preceq qP$ with $P$ projecting onto $\Lambda^4T$. Taking the squared norm of $P\Pi$ in the opposite order gives $\Pi P\Pi\preceq q\Pi$.

The scalar constraints on $b_A\ge0$ are

$$
 \begin{array}{lll}
 T_R&\sum_{A\supset R} b_A\le1& |R|=3,\\
 F_R&\sum_{A\subset R} b_A\le1& |R|=5,\\
 H_{R,i}&\sum_{i\in A\subset R} b_A\le2& |R|=6,\ i\in R .
 \end{array}
$$

These follow from [Sierant's (C40), Corollary 4 and Proposition 10](https://arxiv.org/pdf/2609.13106#page=34). For the triple, sum over an entire basis of fourth vectors before dropping the external terms. The five-dimensional estimate uses the volume form, while the last bound is the five-vertex inequality on complementary pairs in six dimensions. See also the [rank-seven note directed by Singh](https://research.shunyaekam.com/papers/schmidt-rank-seven/). The 280 inequalities are tight for $b^0$. Each triple determines one plane, and in a six-set the planes containing a specified point correspond by complementation to planes through the excluded pair avoiding that point, of which there are two. Summing the triple bounds gives $\delta=14-\operatorname{Tr}C\ge0$.

## Secants and shared occupation bounds

We give the precise finite test used below. Set

$$
 Z=4\operatorname{Tr} X^2+3\operatorname{Tr}Y,\qquad
 Z_0=7\sum_{F\in\mathcal A}x_F^2+56\Delta .
$$

Thus the one-frame loss relative to the sorted matching is $24(Z_0-Z)+\mathcal D(N)$. We use a scale $m>0$ and nonnegative knots starting at zero and ending at $m(x_{0123}+x_{4567})$. Four-digit strings denote index sets. Consecutive knots span closed intervals, allowing reversed endpoints and ties.

These intervals cover all eigenvalues of $mX$. Indeed put $\ell_A=\log(x_A/\sqrt\Delta)$ and $L=\tfrac12\log(x_{0123}/x_{4567})$. For $L>0$, $\ell_A/L$ is a convex combination of signed single-site variables $\pm(2\mathbf1_{\{i\in A\}}-1)$. To see this, use each prefix of length $k=1,\ldots,7$ with weight

$$
 \frac{\min(k,8-k)}{2L}\log(\mu_{k-1}/\mu_k)
$$

and take the mean of the signs on the prefix for $k\le4$, or the mean of the reversed signs on its complement for $k>4$. Telescoping gives the identity and evaluation at $0123$ gives total weight one. Thus $\sum_A(1\pm\ell_A/L) C_A\preceq2I$. Bounding the exponential by its secant on $[-L,L]$ yields $X\preceq\sqrt\Delta(e^L+e^{-L})I$. At $L=0$ use $C\preceq2I$. In either case the continuous path along the knots reaches the upper bound.

Assign each positive eigenvalue of $mX$ to one covering interval. Write $E_j$ for the assigned spectral projections, $n_j=\operatorname{Tr} E_j$ and $z_{jA}=\operatorname{Tr}(E_j C_A)$. Let $M_{\rm row} b\le c$ denote the 280 scalar inequalities and $S$ the sixteen indicator rows for inclusion and exclusion at each site. Then

$$
 z_{jA}\ge0,\qquad \sum_j z_{jA}=b_A,\qquad
 M_{\rm row}\sum_j z_j\le c,\qquad S z_j\le n_j\mathbf1.
$$

The sum identity uses positivity of every $x_A$, so every $C_A$ vanishes on $\ker X$. For interval endpoints $l,r$, the inequality $\lambda^2\le(l+r)\lambda-lr$ gives, with any positive factor $H$,

$$
 \begin{aligned}
 m^2 H Z&\le\sum_{j,A}W_{jA}z_{jA}-\sum_j q_j n_j,\\
 W_{jA}&=H(4m(l+r)x_A+3m^2 x_A^2),\qquad q_j=4Hlr,\qquad B=m^2 H Z_0 .
 \end{aligned}
$$

For coefficient extraction $[\,\cdot\,]$ in nonnegative parameters, seek nonnegative rational multipliers $u,v_j$ satisfying

$$
 M_{\rm row}^{\mathsf T}u+S^{\mathsf T}v_j\ge[W_j],\qquad
 \mathbf1^{\mathsf T}v_j\le[q_j],\qquad c^{\mathsf T}u=[B].
$$

Multiply the first inequalities by $z_j$ and add. The **same** $u$ across all intervals spends the scalar bound once, and each $v_j$ uses only its own $n_j$. Summing with the nonnegative monomials gives $Z\le Z_0$. The projections are held fixed at the actual parameter throughout each coefficient comparison. They need not vary continuously. Replacing a coefficient target $[W_j]$ by $[W_j]-\mathbf1$ everywhere and $[B]$ by $[B]-14$ gives a gain of $\delta$ times that monomial in $m^2 H(Z_0-Z)$ since $\sum_{j,A}z_{jA}=14-\delta$.

## A rotation at the last interval

We prove $U_*=S_*$ for the full three-pair domain. Use the preceding secants with $m=2$. The knot sequence starts at zero and continues through the following complementary plane sums, with an arithmetic midpoint inserted into each interval, then the entire sequence is doubled. Each parameter $h,k,s$ ranges independently over $[1,\infty)$.

$$
 \begin{array}{c|c|c|l}
 & (x,y,z)&H&\text{plane representatives}\\\hline
 L&(hks^2,ks,s)&hk^2s&0167,0246,0145,0123\\
 R&(hks^2,hks,hs)&1&0167,0356,0246,0145,0123
 \end{array}
$$

The inverse parameters $(h,k,s)$ are $(x/(yz),y/z,z)$ on L and $(yz/x,y/z,x/y)$ on R. These are the regions $x\ge yz$ and $x\le yz$. The midpoint pair of amplitudes agrees at $h=1$.

Let $J$ index the last interval and write $v_A=q^{-1/2}\Pi u_A$ with the original one-frame normalization $q=4/d$. Keep all the projections $E_j$ fixed. Rotate columns three and four by a two-dimensional unitary diagonalizing the Gram matrix of the two columns $E_Jv_{0123},E_Jv_{0124}$, assigning the smaller eigenvalue to label four. The projected wedges transform by that unitary because the last factor is linear. Denote the new weights by $z'_{jA}$. Then

$$
 \sum_{a=3}^7 z'_{J,012a}+2z'_{J,0124}\le n_J .
$$

For rank zero this is immediate. For rank one the smaller eigenvalue is zero and the sum is at most one by the triple row for 012. At rank at least two the same row gives a total at most one and the smaller eigenvalue is at most one half. The integral rank of the actual projection is essential.

Wedges containing both columns change only by a determinant of modulus one. Those containing neither are unchanged. For $T$ a triple outside these columns,

$$
 z'_{j,T\cup\{3\}}+z'_{j,T\cup\{4\}}=
 z_{j,T\cup\{3\}}+z_{j,T\cup\{4\}} .
$$

The rotated vectors have the same total span as the original ones, so the fixed sum of the projections is the identity on that span. The scalar and site bounds still hold. The $E_j$ need not diagonalize the rotated matrix.

## Why coefficient extraction permits the rotation

Expand the actual targets $W,q_j,B$ of the secant comparison, including $H$, in $h-1,k-1,s-1$. For the coefficient of $(h-1)^0$ this is equivalent to setting $h=1$ in the formal targets before extracting the other two powers. At that value the two middle amplitudes agree. Consequently the coefficient of $W_{jA}$ agrees on each of the twenty pairs interchanged by the rotation. The entire linear expression for that coefficient is unchanged on replacing $z$ by $z'$, even when the **actual** value of $h$ exceeds one.

Put $Q_A=\mathbf1_{\{012\subset A\}}+2\mathbf1_{\{A=0124\}}$. At a coefficient with first degree zero one may therefore add $wQ$, $w\ge0$, on the left of the last interval's column inequalities, and $w$ on the left of its site budget. The common cost stays unchanged. Use the rotated weights for this coefficient, the original weights elsewhere. Summing the numerical comparisons gives $4HZ\le4HZ_0$. This is a statement about a change of frame for a linear expression. No eigenvector is transported across parameter values. The failure of a relaxation using just one frame is discussed in [companion note PC-ESP-01-A075](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A075/paper.md).

Every amplitude is a monomial whose exponent vector decreases componentwise along the sorted list. Twice the first four exponent sums plus the exponent vector of $H$ bounds all degrees, giving boxes of sizes $10\cdot15\cdot26$ and $19\cdot13\cdot25$. The verifier reads the two arrays **193-L.json** and **193-R.json** included below. The first degree varies slowest. It computes the common cost and uses **195-dual.json** exactly where this cost exceeded the target. It checks the replacement indices, twenty paired column equalities in every affected interval, the extra multiplier Q in the last interval and every bound after substitution.

$$
 \begin{array}{c|rrrr}
 &\text{retained}&\text{replaced}&\text{columns}&\text{budgets}\\\hline
 L&3847&53&2184000&31200\\
 R&6131&44&4322500&61750
 \end{array}
$$

There are 10075 systems and 17280 comparisons of paired coefficients. Every final cost is exact. The finite check uses only the three certificate files. The actual implication uses the rotation lemma above.

## Strictness from the constant term

When all parameters of the monomials equal one, the knots are $0,2,4,4,\ldots,4$ and $H=1$. Keep the actual interval projections in the coefficient comparison. For $m_j=\sum_A z_{jA}\le2n_j$ the constant contributions are $28m_0$, $60m_1-32n_1$ and $76m_j-64n_j$ for $j\ge2$, each at most $44m_j$. The constant target is $616=44\cdot14$. Use this comparison at degree zero and the certified comparisons elsewhere to obtain $Z_0-Z\ge11\delta/H$. Thus the joint optimum is the sorted value, and both deficits vanish at one-frame equality.

## Two different extremal spectra

We use the full sorted optimum just proved, incorporating the change of basis of [companion note PC-ESP-01-A074](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A074/paper.md). This removes the need for any allowance in $U_*-S_*$. There is no gain for a product factor or for $x\ge yz$. Otherwise let $g=(abc)^{1/3}$ and

$$
 T=(a-b)^2+(b-c)^2+(c-a)^2 .
$$

Here $a,b,c$ are the three symmetric ratio parameters in the middle-transposition calculation. The factorizations

$$
 R=64\Delta(a^2+3)(b^2+3)(c^2+3),\qquad
 N_*=64\Delta(a+1)^2(b+1)^2(c+1)^2
$$

follow by expanding one factor at a time. By the arithmetic-geometric mean inequality $ab+bc+ca\ge3g^2$, so

$$
 D_*\le(g-1)^2(2g+1)-T/2 .
$$

Indeed $a^2+b^2+c^2=T/2+ab+bc+ca$. Expanding each denominator and applying the same inequality gives

$$
 \begin{aligned}
 \frac{U_*}{P}-1&\le\frac{21}{2}
      \frac{(g-1)^2(2g+1)-T/2}{(g^2+3)^3},\\
 U_*-P&\le\frac{21}{2}
      \frac{(g-1)^2(2g+1)-T/2}{(g+1)^6}.
 \end{aligned}
$$

The term $T/2$ quantifies the loss from unequal spectra. Dropping it gives one-variable bounds attained at three equal ratios. For $g>1$ the respective derivatives after dropping it have the signs of $-(g^2-g-4)$ and $-(g^2-2g-1)$, by the quotient rule. Both expressions vanish at one and tend to zero at infinity. Thus the unique maximizing $g$ for the entropy decrease is $g_*=(1+\sqrt{17})/2$ and

$$
 \max\log_2(U_*/P)=\log_2\left(1+
 \frac{21(g_*-1)^2(2g_*+1)}{2(g_*^2+3)^3}\right)
 \simeq0.2379857416\ \text{bits}.
$$

The maximum absolute increase occurs at $g=1+\sqrt2$ and is

$$
 \max(U_*-P)=\frac{21}{8}(17-12\sqrt2)\simeq0.07727278525 .
$$

In both cases all three single-pair spectra agree since $T$ must vanish and $a$ increases strictly with $x\ge1$. For larger Schmidt probability $p$ we have $p(1-p)=1/[2(g+1)]$. Thus the two targets require $1/(3+\sqrt{17})$ and $(1-1/\sqrt2)/2$, respectively. These give $p$ approximately $0.8310767234$ and $0.8217971265$.

## An independent comparison without rotating the frame

The four files named **193-L.json**, **193-R.json**, **193-A.json** and **193-B.json** also support a weaker estimate using just the original scalar and site rows. The extra two charts have the following form for $h,k,s\ge1$.

$$
 \begin{array}{c|ccc|c|l}
 &x&y&z&H&\text{knots as in}\\\hline
 A&hks^4&ks^2&s&hk^2&L\\
 B&hks^3&hks^2&ks^2&1&R
 \end{array}
$$

For A take $s=z,k=y/z^2,h=x/(yz^2)$, requiring $x\ge yz^2$ and $y\ge z^2$. For B take $s=x/y,k=z/s^2,h=y/z$, requiring $x^2\le y^2z$. In each case compute the designated sums from its own amplitudes. In lexicographic degree order, with last index varying fastest, the bounds for the exponents and counts are

$$
 \begin{array}{c|rrr|rr}
 &h-1&k-1&s-1&\text{systems}&\text{positive excess}\\\hline
 L&9&14&25&3900&53\\
 R&18&12&24&6175&44\\
 A&9&14&44&6750&0\\
 B&12&18&42&10621&0
 \end{array}
$$

Use the same coefficient test with the unrotated multipliers, permitting common cost $[B]_\alpha+e_\alpha$, where $B=4HZ_0$ here denotes the target. For A and B every $e_\alpha$ is zero. For L and R the files certify $0\le e_\alpha\le[4H\Delta T]_\alpha$. The identity

$$
 4\Delta(a-b)^2=z^4(x^2-y^2)^2(x^2y^2-1)^2
$$

and its cyclic permutations allow integer expansion. Put $F=\sum_\alpha e_\alpha(h-1)^{\alpha_1}(k-1)^{\alpha_2}(s-1)^{\alpha_3}$. Summing gives $4H(Z-Z_0)\le F\le4H\Delta T$, hence

$$
 0\le U_*-S_*\le6F/(HN_*)\le24\Delta T/N_* .
$$

The last inequality alone suffices for the two extremal values. In the strict region replace $T/2$ in the two estimates by $13T/28$. In the other region $T\le2(a-c)^2\le2a^2$, so the relative and absolute increases are both at most $3/64$ by the product formulas. Both maxima exceed that number, for example at $p(1-p)=1/8$ the increases are $49/288$ and $147/2048$.

There is a subtlety in verifying the more precise estimate involving $F$. The four-chart checker can enlarge the triple multiplier T012 to the permitted cost before it checks the columns. This is sufficient for the estimate involving $T$. It would leave a gap if used alone to justify the smaller cost $F$. The included **unpadded.cjs** checks every L and R inequality again using exactly its original numerator list and denominator, with no enlargement. It uses the same row routine and polynomial expansion. Only the cost comparison changes.

The 97 positive excesses all have first degree zero. Hence $F$ is independent of $h$, and $HR$ is nondecreasing in $h$ with $k,s$ fixed. At $h=1$ the ratios are $(ks^2,ks,s)$. With $\epsilon=1$ on L and zero on R, **193-ratio.cjs** checks positivity of all coefficients in $k-1,s-1$ of

$$
 k^{256}s^{256}
 \left(k^{2\epsilon}s^\epsilon f(ks^2)f(ks)f(s)-1536F\right).
$$

There are $275\cdot290+273\cdot289=158647$ comparisons. As $S_*\ge P$, they give $(U_*-S_*)/S_*<1/256$ even without the rotation. The rotated proof above gives zero.

The four-chart run checks 27446 systems, 17721200 columns and 253160 budgets. Separately **193-samples.cjs** evaluates the cleared middle-swap identity at nine integer values in each of three variables. Degree at most eight in each variable makes this an interpolation proof of the identity. The same code tests 21 spectra using 8859648 Pauli terms and 856128 minors. These samples do not establish the operator bounds.

## Equality

The positive coefficient of $\delta$ in the one-frame loss forces $\delta=\mathcal D(N)=0$ at equality. The following argument from [companion note PC-ESP-01-A058](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A058/paper.md) is included to handle all multiplicities.

## From one-frame equality to a matching

The following argument classifies optimal physical states, allowing repeated amplitudes. It applies whenever $G(U)\le\pi_0$ in each original dimension and equality forces both $\delta=0$ and $\mathcal D(N)=0$.

The two-sided trace comparison then gives both one-frame equalities. [Sierant's (B85)](https://arxiv.org/pdf/2609.13106#page=28) contains $d^{-1}\Delta_d(N^2)$ as a nonnegative summand of the defect. By [his Theorem 14](https://arxiv.org/pdf/2609.13106#page=23), vanishing makes $N^2$ diagonal in a stabilizer basis. A Clifford takes the commuting Pauli generators to single-bit diagonal generators by binary elimination. This also works for the conjugate marginal since complex conjugation preserves the Clifford group. After these local operations both marginals are computationally diagonal. All equalities persist by invariance of the Pauli sum.

In either register let $S$ be the eight coordinate points supporting its marginal. The sum $\sum_A b_A$ depends only on the subspace since it equals $q^{-1}\operatorname{Tr}(\Pi P_{\Lambda^4\operatorname{span}S})$, where the span is of the corresponding basis vectors. In coordinates this counts planes inside $S$. There are fourteen by $\delta=0$, hence $14\cdot4=56$ covered triples, all distinct. Every triple closes under taking its binary sum. After translation to include zero, $S$ is a three-dimensional linear space. Bit flips, swaps and controlled additions implement invertible affine maps and send it to the low three bits in the original register.

Remove the fixed zero bits. They have purity one and purity multiplies on products. Now the frames $U,V'$ are unitary of order eight. The equality $T_U=T_{V'}$ still holds for the compressed state because the fixed bits contribute the scalar one to the normalized fourth tensor sum. Cancel the invertible amplitude factors. With $\mathcal P=\sum_P P^{\otimes4}$ on the full tensor space we have

$$
 (U^\dagger)^{\otimes4}\mathcal P U^{\otimes4}
 =((V')^\dagger)^{\otimes4}\mathcal P (V')^{\otimes4}.
$$

Thus $W=V'U^\dagger$ preserves $\mathcal P$ under its fourth tensor power. Expand $WPW^\dagger=\sum_Q c_Q Q$ with real coefficients in the normalized trace inner product. Orthogonality gives $\sum c_Q^2=1$ and pairing the fourth tensor power with $\mathcal P$ gives $\sum c_Q^4=1$. A single coefficient is therefore nonzero and equals $\pm1$. Since this holds for every $P$, $W$ is Clifford. Apply $\overline W^\dagger$ on the second register. The coefficient matrix becomes $UMU^\dagger$, the positive square root of the first diagonal marginal. We now have a computational matching in some order.

## Equality of the plane sums

For a permutation $g$ sending labels to physical locations let $\mathcal A_g$ consist of the four-sets with binary image sum zero. Only the plane sum in the purity formula changes. Compare the polynomial

$$
 \sum_{F\in\mathcal A}\prod_{i\in F}p_i
 -\sum_{F\in\mathcal A_g}\prod_{i\in F}p_i,\qquad
 p_i=\sum_{j>i}h_j,\quad h_j=p_{j-1}-p_j,\quad p_8=0 .
$$

The coefficients in the nonnegative gaps are nonnegative. One direct proof is the finite computation **188-orbits.cjs**. Generate all 40320 bijections, group by the induced plane family and expand the four factors by choosing a gap for each index. This gives 30 systems of size 1344. All $30\cdot330=9900$ coefficient differences are checked, with 2360 strictly positive. Run **node 188-orbits.cjs** in the code directory. Alternatively the zero-deficit quartic certificate in [companion note PC-ESP-01-A057](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A057/paper.md) applies to every permuted plane indicator.

At equality every monomial involving only positive gaps has coefficient zero. With zero gaps fixed the expression is identically zero. Color the indices by equal probabilities. The surviving gaps and the values of the color classes are related by an invertible triangular linear change. Hence the two arrangements have equal counts of each plane color multiset.

These counts determine a coloring with fixed multiplicities up to affine equivalence. Here is a proof covering ties.

- If a color occurs twice, identify its two points with $(0,0),(0,1)$ in $\mathbb F_2^2\times\mathbb F_2$. The planes containing both give the multiset of color pairs over the three nonzero first coordinates. Linear maps permute these three coordinates arbitrarily. The change $t\mapsto t+\lambda(x)$ with $\lambda$ affine can swap the three pairs independently since the three nonzero first coordinates are affinely independent.
- If a color occurs three times, the fourth point of their unique plane has known color. Move it to zero and take the plane to $t=0$. The maps $(x,t)\mapsto(Lx+tv,t)$, with $L$ invertible, realize all 24 permutations on the other plane.
- If a color occurs four times, its coplanarity is known. For a plane, every permutation of the complementary plane is affine there and extends. Otherwise the complement, too, is noncoplanar since all eight points sum to zero. It is an affine basis, so any color-preserving matching of its four points extends.
- A class of at least five leaves at most three points, which can always be matched in order by an affine map. If all colors are different, the matching preserves every plane. Translate the origins to agree and use $\{0,x,y,x+y\}$ for distinct nonzero $x,y$ to obtain additivity.

Thus a simultaneous affine map sorts the matching. All local Clifford images attain equality and these exhaust the physical optimizers up to global phase. Degenerate Schmidt frames themselves can vary continuously. The finite test also compares color data with affine equivalence for $30\cdot128=3840$ choices of system and tie pattern.

## Certificate convention and independent checks

Each certificate gives a positive common denominator and a list of row names with nonzero positive numerators. T and F are followed by the three included or three excluded labels in ascending order. The F encoding therefore names the complement of the five-set in the scalar formula. H specifies six labels followed by a dot and the included label. S specifies the interval index, a dot and a row from zero through fifteen. The first eight require inclusion and the rest require exclusion of the label eight lower. Interval indices start at zero. Verification reconstructs the targets and compares integer products after clearing denominators.

Run the commands below in the code directory. The exact checks use Node.js and no optimizer. For optional regeneration, use Python 3.12.14 in an isolated environment with NumPy 2.3.5 and highspy 1.16.1. Run **python -B regenerate.py** to rebuild the listed witnesses in temporary directories and compare parsed data. A different solver basis can give different witnesses. The certificates establish finite inequalities under the stated analytic hypotheses.

```
node 195-check.cjs
node 193-check.cjs
node unpadded.cjs
node 193-ratio.cjs
node 193-samples.cjs
node 188-orbits.cjs
```
