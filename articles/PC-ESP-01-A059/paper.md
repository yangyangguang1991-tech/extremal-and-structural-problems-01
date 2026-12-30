# Arithmetic and geometric Schmidt spectra in arbitrary qubit registers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A059

**Abstract.** We prove optimality of the ordered computational matching for arithmetic and geometric Schmidt amplitudes of length eight in arbitrary qubit registers, and for a third family with three levels. A piecewise linear bound on the square of each eigenvalue permits a common set of scalar occupation inequalities across all intervals. We also classify all equality states up to local Clifford operations. The calculation uses 85 rational certificates and five strengthened inequalities.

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

## Families and knots

The sorted matching is optimal for each of the following unnormalized amplitude lists.

- An arithmetic progression $b+(7-i)h$, with $b>0$ and $h\ge0$.
- A geometric progression $r^{7-i}$ with $r\ge1$.
- The eight entries $(r^2,r^2,r,r,r,r,1,1)$ with $r\ge1$.

Write $p_i'=7-i$ and $P(F)=x_F+x_{F^c}$. The knots after zero are the indicated plane sums in order. Put

$$
 \begin{aligned}
 I_0&=(0356,0347,0257,0246,0167,0145,0123),\\
 I_1&=(0356,0347,0257,0167,0246,0145,0123).
 \end{aligned}
$$

For the arithmetic branches use the following polynomials in $s\ge0$, entry by entry. The last column gives $b/h$ up to the common scale.

$$
 \begin{array}{c|c|c|c}
 &\mu_i&\text{order}&b/h\\ \hline
 A0&p_i'+s(2p_i'+1)& I_0&s/(1+2s)\\
 Am&2p_i'+1+s(p_i'+1)& I_1&(1+s)/(2+s)\\
 A1&p_i'+1+s&I_1&1+s
 \end{array}
$$

Use $s>0$ for A0. The three ranges are $(0,1/2),[1/2,1),[1,\infty)$ in succession. The two exchanged pair sums agree at $b/h=1/2$. The flat spectrum is included at $r=1$ in the geometric family.

For branch G take $r=1+s$ and $m=2$. The knots after zero are $P(0167)$ followed by twice the sums for $0167,0246,0145,0123$. The unscaled plane sums for these representatives are $2r^{14},r^{16}+r^{12},r^{18}+r^{10},r^{22}+r^6$. For the third family, branch B, take $r=1+s$ and just the sums for $0167,0123$. Except on G the scale $m$ is one. In all cases $H=1$.

The target degrees are eight for each arithmetic branch, 44 for G and twelve for B, obtained by doubling the largest product degree. For every coefficient from zero up to the degree, **189-dual.json** gives the common and interval multipliers. A second file **189-gap.json** gives the strengthened comparison at degree $k=1$ on A0 and $k=0$ elsewhere. Replacing that coefficient in each sum yields

$$
 m^2(Z_0-Z)\ge s^k\delta .
$$

The coefficient is positive throughout each specified domain, including the flat limit on G with $k=0$. This proves optimality and the two one-frame equality conditions.

## A single pair

For the normalized pair proportional to $|00\rangle+u|11\rangle$ put

$$
 J(u)=\tfrac12\left(1+\left(\frac{1-u^2}{1+u^2}\right)^4+
                         \left(\frac{2u}{1+u^2}\right)^4\right).
$$

Only $II,ZZ,ZI,IZ,XX,YY$ can have nonzero expectation. The first two give one, the next two give $(1-u^2)/(1+u^2)$ and the last two have opposite signs and magnitude $2u/(1+u^2)$. Hence $J$ is the purity. Pauli sums multiply on tensor products. Optimality for one pair also follows from [Sierant's rank bound](https://arxiv.org/pdf/2609.13106#page=4).

## Eight levels of a geometric distribution

[Zhang, Jin and Fan, Supplement III.B](https://arxiv.org/pdf/2611.38179#page=22) derive the binary factorization of the truncated geometric reference state. Here take probabilities $(1-q)q^i/(1-q^8)$ for $0<q<1$, using $q$ locally for the probability ratio. Branch G with $r=q^{-1/2}$ applies. Expanding the binary label $i=i_0+2i_1+4i_2$ gives three pairs with amplitude ratios $q^{1/2},q,q^2$. Thus even under joint rotations of all qubits within each register the minimum entropy is

$$
 -\log_2\left(J(q^{1/2})J(q)J(q^2)\right).
$$

This concerns eight levels. It gives no infinite-dimensional conclusion. The third family similarly has optimal purity $J(1/r)^2$ by using two identical pairs and one Bell pair and sorting the basis states. That last example is also covered by [companion note PC-ESP-01-A060](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A060/paper.md).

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

The main file checks 30800 columns and 440 interval budgets. The second invocation checks 1960 columns and 28 budgets on the strengthened targets. The checker reconstructs the benchmark both from the complementary pairs and from the explicit plane sum.

```
node 189-check.cjs
node 189-check.cjs --gap
```
