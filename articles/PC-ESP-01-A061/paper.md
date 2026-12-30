# Perturbations of eight Schmidt amplitudes with an unbounded first ratio

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A061

**Abstract.** We give six regions of strictly decreasing eight-term Schmidt spectra on which the sorted representative is optimal in arbitrary qubit registers. Three have no upper bound on the largest amplitude ratio. A bound on the sum of the four largest perturbations extends each coordinate box using the same 108 rational certificates. Equality holds precisely on one local Clifford orbit.

## The optimization and the benchmark

On a pure state of total dimension $D$ put $\pi=D^{-1}\sum_P\langle P\rangle^4$, using one Hermitian Pauli string per label. We minimize $-\log_2\pi$ over independent local unitaries on the two qubit registers. Their dimensions can differ. Let $\mu_0\ge\cdots\ge\mu_7>0$ be the positive Schmidt amplitudes, with all remaining entries zero. Write $p_i=\mu_i^2$, $\Delta=\prod_i\mu_i$ and $x_A=\prod_{i\in A}\mu_i$. We allow unnormalized amplitudes and divide degree-eight expressions by $(\sum_i p_i)^4$ at the end.

Identify $V=\{0,\ldots,7\}$ with $\mathbb F_2^3$. Of its seventy four-subsets, the fourteen with zero binary sum are affine planes. Denote this collection by $\mathcal A$. For the sorted representative with coefficients $\mu_i$ on $|i\rangle|i\rangle$ and all extra bits fixed at zero, the unnormalized purity is

$$
 \pi_0=7\left(\sum_i p_i^2\right)^2-6\sum_i p_i^4+
      168\sum_{F\in\mathcal A}x_F^2+1344\Delta.
$$

[Kang](https://github.com/d3741141-arch/e27-stabilizer-entropy) treats two three-qubit registers. The [E27 catalog](https://openquantumproblems.com/p/E27) lists an unrefereed [manuscript by Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf) claiming optimality through rank eight for arbitrary qubit registers. We allow arbitrary embeddings and do not rely on that claim. See [Sierant's Conjecture 1](https://arxiv.org/pdf/2609.13106#page=3).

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

## Six perturbation domains

Choose a row of the table and set $\mu_i=a_i(1+s)^{\mathbf1_{\{i=0\}}}(1+z_i)$ before normalization. Here the $z_i$ are perturbations, distinct from the interval weights $z_{jA}$. All are nonnegative. The sum of the **four largest** perturbations must be at most $4/N_*$.

$$
 \begin{array}{c|c|r|c}
 &a&N_*&s\\\hline
 A&(8,7,6,5,4,3,2,1)&800&0\\
 B&(31,20,12,7,6,4,3,1)&800&0\\
 C&(50,40,31,22,9,6,4,1)&400&0\\
 D&(50,7,6,5,4,3,2,1)&400&[0,\infty)\\
 E&(100,13,11,10,9,6,4,2)&400&[0,\infty)\\
 F&(100,11,9,8,7,6,4,3)&400&[0,\infty)
 \end{array}
$$

This includes the full box $0\le z_i\le1/N_*$ and permits a single perturbation of $4/N_*$ when the others vanish. Each adjacent ratio in the table exceeds $1+4/N_*$, even before increasing the first entry. The normalized lists remain strictly decreasing and give sets with interior. For instance the product ratio in row A at its center $z=0$ is 70. On D, E and F the first ratio is unbounded. We prove optimality and uniqueness up to local Clifford operations on every listed domain.

Take $m=H=1$ in the secant comparison of [companion note PC-ESP-01-A059](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A059/paper.md). Represent the seven plane pairs by the planes through zero. Order the pairs once at $s=0,z=0$ by increasing plane sum. Start the knots at zero and use the actual seven sums in that fixed order. The last pair is $0123,4567$ throughout and this is sufficient for coverage.

## Paying for the endpoint columns

Let $e_{jA}$ be zero on the planes of either endpoint pair for interval $j$, and one elsewhere. The initial zero contributes no pair. Write $\mathcal C(W,q,B)$ for feasibility of the multiplier inequalities with the supplied arrays as targets. Feasibility is preserved by sums, nonnegative scaling and reduction of entries of $W$.

Treat $s,z_i$ as indeterminates. For each plane $F$, assign $(7x_F^2+4\Delta)/4$ to each of its four triple rows. Every triple receives exactly one assignment. Their common cost is $B$. A plane column receives $7x_F^2+4\Delta$. Use zero site multipliers on the first interval. On every other interval, each site test selects one plane $U$ from the left pair and one $V$ from the right. Give it multiplier $x_Ux_V$. Planes of distinct directions meet in two points, so each pair of choices is made by two inclusion and two exclusion tests. The sum of the sixteen multipliers is $4lr=q_j$. A left plane $F$ receives $4x_Fr$ from these tests. In total it receives exactly

$$
 7x_F^2+4\Delta+4x_F r=3x_F^2+4(l+r)x_F .
$$

The right planes are analogous and the first interval needs only the common term. Even at a tie the two directions are distinct. All assignments have nonnegative coefficients. Thus for every monomial coefficient operator $D$,

$$
 \mathcal C((1-e)DW,Dq,DB)
$$

holds with the first product entrywise. This handles endpoint columns at **every** order.

## Averaging the linear terms

Write $N=N_*$. Let $D_p$ extract $s^p$ at zero perturbation and $D_{pi}$ extract $s^p z_i$. Set $D_{p*}=0$. For the first three rows use $p=0$, and for the last three use $p=0,1,2$ since each label occurs at most twice. Put

$$
 R=(1+1/N)^8-1-8/N,\quad L_{pi}=D_p+(8/N)D_{pi},\quad
 \epsilon_p=\mathbf1_{\{p=0\}} .
$$

For the nine choices $i=*,0,\ldots,7$, the integer file **191-dual.json** proves

$$
 \mathcal C(L_{pi}W+R\,e\,D_pW-\epsilon_p\mathbf1,\ L_{pi}q,\ L_{pi}B-14\epsilon_p).
$$

Average the eight ordinary choices with weights $Nz_i/8$ and give the remaining weight to the star. This is feasible because $\sum_i z_i\le8/N$. It recovers exactly the constant and linear terms in the perturbations.

For the remaining terms each summand of $W$ after extracting $s^p$ is a nonnegative multiple of $\prod_i(1+z_i)^{d_i}$ where $d_i\in\{0,1,2\}$ and $\sum d_i=8$. Write $T=\sum d_i z_i$. Then $T$ is at most twice the sum of the largest four perturbations, hence at most $8/N$. Applying the arithmetic-geometric mean inequality to eight factors gives

$$
 \prod_i(1+z_i)^{d_i}-1-T\le (1+T/8)^8-1-T\le R .
$$

The last function is increasing for $T\ge0$. Thus the extra term in the certificate covers the full remainder on nonendpoint columns. For endpoint columns add back the explicit coefficient certificates at all orders at least two, multiplied by the actual perturbation monomials. This restores the corresponding budget and cost terms exactly. Finally sum with weights $s^p$ to obtain $\mathcal C(W-\mathbf1,q,B-14)$. We have $Z_0-Z\ge\delta$, with no sign restriction on the order of the intermediate knots.

The same proof permits any nonnegative perturbations preserving the order and satisfying $\sum_i z_i\le8/N$ and $\prod_{i=1}^4(1+z_{(i)})^2-1-2\sum_{i=1}^4z_{(i)}\le R$, where $z_{(i)}$ are the four largest in decreasing order. Indeed the multiset of eight perturbations in a product is coordinatewise dominated after sorting by two copies of those four, and the remainder has nonnegative coefficients.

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

The certificate order is increasing in the exponent $p$ and then star followed by labels zero through seven. Multiplication by $N^8$ gives integer targets. The checker forms products truncated in $s$ through degree two and in one perturbation through degree one. It recomputes the order at the base point, the remainder allowance and the coefficient targets. It checks 52920 column inequalities and 756 budgets. The program's adjacent-order assertion checks the original coordinate box. For the extended region the separate comparison of adjacent ratios with $1+4/N$ above handles order. The certificates concern only the algebraic inequalities.

```
node 191-check.cjs
```
