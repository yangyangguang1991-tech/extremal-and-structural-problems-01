# Rank-eight logarithmic bounds and local Clifford orbits

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W058 · First edition

For two three-qubit registers we classify the minimizers for every positive Schmidt spectrum of rank eight. Two further regimes allow arbitrarily many qubits on either side.

## Scope of the combined argument

Within a degenerate Schmidt block the physical Schmidt bases may be changed by $H$ and $\bar H$ for any unitary $H$. In the notation below this sends $(U,V')$ to $(UH,V'H)$. Thus continuously many frame choices can describe the same physical state.

## Articles and computations

The notation and programs in the main text follow A058. Each article below links to its complete argument, sources and reproduction instructions.

- [A058 · Local Clifford orbits of minimizing states at Schmidt rank eight](../../articles/PC-ESP-01-A058/README.md) · [Full text](../../articles/PC-ESP-01-A058/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A058/code/README.md)
- [A056 · A logarithmic bound for Schmidt rank eight in arbitrary qubit registers](../../articles/PC-ESP-01-A056/README.md) · [Full text](../../articles/PC-ESP-01-A056/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A056/code/README.md)

## Main text

**Abstract.** We classify the minimizers of order-two stabilizer entropy at Schmidt rank eight for all spectra on two three-qubit registers and for two classes of spectra in arbitrary embeddings. They form one orbit under $K_A\otimes K_B$, where each Clifford acts independently on its entire register and may couple qubits within it. The proof uses a trace inequality and plane counts on eight points.

## The optimization and the benchmark

On a pure state of total dimension $D$ put $\pi=D^{-1}\sum_P\langle P\rangle^4$, using one Hermitian Pauli string per label. We minimize $-\log_2\pi$ over independent local unitaries on the two qubit registers. Their dimensions can differ. Let $\mu_0\ge\cdots\ge\mu_7>0$ be the positive Schmidt amplitudes, with all remaining entries zero. Write $p_i=\mu_i^2$, $\Delta=\prod_i\mu_i$ and $x_A=\prod_{i\in A}\mu_i$. We allow unnormalized amplitudes and divide degree-eight expressions by $(\sum_i p_i)^4$ at the end.

Identify $V=\{0,\ldots,7\}$ with $\mathbb F_2^3$. Of its seventy four-subsets, the fourteen with zero binary sum are affine planes. Denote this collection by $\mathcal A$. For the sorted representative with coefficients $\mu_i$ on $|i\rangle|i\rangle$ and all extra bits fixed at zero, the unnormalized purity is

$$
 \pi_0=7\left(\sum_i p_i^2\right)^2-6\sum_i p_i^4+
      168\sum_{F\in\mathcal A}x_F^2+1344\Delta.
$$

[Kang](https://github.com/d3741141-arch/e27-stabilizer-entropy) obtains this optimum on two three-qubit registers. The [E27 catalog](https://openquantumproblems.com/p/E27) records [Sierant's Conjecture 1](https://arxiv.org/pdf/2609.13106#page=3) for general spectra. A [preprint by Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf) claims the optimal value through rank eight in arbitrary qubit registers. We allow rotations into extra dimensions and do not assume that claim.

## Reduction to one frame

Write the state using orthonormal columns as $\sum_i\mu_i u_i\otimes\overline{v_i}$ with frames $U,V'$ in dimensions $d_A,d_B$. For $M=\operatorname{diag}(\mu_i)$ put

$$
 T_U=d_A^{-1}\sum_P (M^{1/2}U^\dagger P U M^{1/2})^{\otimes4},\qquad
 G(U)=\operatorname{Tr}T_U^2 .
$$

Define $T_{V'}$ likewise. Expanding a joint Pauli expectation gives a trace of the product of the two compressed matrices, up to a sign from transposition. The fourth power removes the sign. Thus the unnormalized purity is $\operatorname{Tr}(T_U T_{V'})\le\sqrt{G(U)G(V')}$, the rectangular form of [Sierant's Lemma 1](https://arxiv.org/pdf/2609.13106). For the identical frames the trace equals $G(U)$. If $G\le\pi_0$ on both sides, equality requires $T_U=T_{V'}$ and both squared norms equal to $\pi_0$.

For a register of dimension $d=2^n\ge8$, let $\Pi=d^{-2}\sum_P P^{\otimes4}$ restricted to $\Lambda^4\mathbb C^d$. This is an orthogonal projection since fourth powers remove Pauli multiplication phases. For increasing index sets let $u_A$ be the unit wedge of those columns. Put $q=4/d$, $N=UMU^\dagger$ and

$$
 \begin{aligned}
 C_A&=q^{-1}|\Pi u_A\rangle\langle\Pi u_A|,\quad b_A=\operatorname{Tr}C_A,\\
 C&=\sum_A C_A,\qquad X=\sum_A x_A C_A,\qquad Y=\sum_A x_A^2 C_A .
 \end{aligned}
$$

Matrices here act on the range of $\Pi$. Complete the frame and pad the spectrum with zeros. [Sierant's Proposition 2](https://arxiv.org/pdf/2609.13106#page=9) and [(B85)](https://arxiv.org/pdf/2609.13106#page=28) give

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

These follow from [Sierant's (C40)](https://arxiv.org/pdf/2609.13106#page=34), [Corollary 4](https://arxiv.org/pdf/2609.13106#page=30) and [Proposition 10](https://arxiv.org/pdf/2609.13106#page=34). For the triple, sum over an entire basis of fourth vectors before dropping the external terms. The five-dimensional estimate uses the volume form, while the last bound is the five-vertex inequality on complementary pairs in six dimensions. See also the [rank-seven note directed by Singh](https://research.shunyaekam.com/papers/schmidt-rank-seven/). The 280 inequalities are tight for $b^0$. Each triple determines one plane, and in a six-set the planes containing a specified point correspond by complementation to planes through the excluded pair avoiding that point, of which there are two. Summing the triple bounds gives $\delta=14-\operatorname{Tr}C\ge0$.

## A criterion and its applications

Suppose in both original dimensions the one-frame inequality $G(U)\le\pi_0$ holds and equality implies $\delta=\mathcal D(N)=0$. Then every minimizing state is a local Clifford image of the sorted representative, up to a global phase. The two Cliffords may be chosen independently, one per register. We verify the criterion in three regimes.

- Both dimensions equal eight and the spectrum is arbitrary.
- Six amplitudes agree, or five agree and the remaining three are on the same side of their common value with larger-to-smaller ratios $a\ge b\ge c$ satisfying $(b-1)(c-1)\le1$.
- The product of the largest four divided by that of the smallest four is at most $\exp(4001/2000)$.

The latter two regimes allow arbitrary registers. The value for two three-qubit registers is due to [Kang](https://github.com/d3741141-arch/e27-stabilizer-entropy). We provide the equality analysis and include the sufficient one-frame arguments from [companion note PC-ESP-01-A055](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A055/paper.md) and [companion note PC-ESP-01-A056](../../articles/PC-ESP-01-A056/paper.md) below.

For dimension eight the frame is complete. Every triple row is an equality, so $\delta=0$ and the inclusion weights through one, two and three points are $7,3,1$. Inclusion-exclusion gives $b_{A^c}=14-4\cdot7+6\cdot3-4+b_A=b_A$. Also $C=2I$ by the parallel-plane computation on a complete space, and each single occupation equals $I$. Thus in the signed occupation calculation below $\sum_A \ell_A C_A=0$ and $\sum_A r_t(\ell_A) C_A=tI$ for every threshold, with no restriction on the logarithms. The scalar integration is valid on every bounded interval and the odd correction cancels in complementary pairs. Hence $\operatorname{Tr}X^2\le\operatorname{Tr}Y+14\Delta$. The zero-deficit quartic lemma bounds $\operatorname{Tr}Y$ without a ratio condition. This proves the criterion's hypotheses in dimension eight.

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

Thus a simultaneous affine map sorts the matching. Conversely, independent Cliffords on the two registers preserve purity. Their orbit exhausts the physical optimizers up to global phase. Degenerate Schmidt frames themselves can vary continuously. The finite test also compares color data with affine equivalence for $30\cdot128=3840$ choices of system and tie pattern.

## Marked positions

At each marked position independently, let selection mean either inclusion in $A$ or exclusion from $A$. Write $U_T$ for the sum of $C_A$ satisfying all marks in $T$, with $U_\varnothing=C$. A nonempty mark set gives $U_T\preceq I$. For one, two and three marks in the same direction the trace bounds are $7,3,1$ respectively. For inclusions sum the triple rows through the prescribed points, dividing by the number of eligible triples per four-set. For exclusions sum over five-subsets of the $m=7,6,5$ remaining positions and divide by $m-4$. For a mixed pair use the six-sets containing the included point inside the remaining seven positions. Each qualifying four-set is counted three times, giving $6\cdot2/3=4$. All these bounds are attained in the computational basis. Four marks of the same kind have trace at most one by retaining any three.

Let the common amplitude be $h>0$. For each larger amplitude select inclusion and for each smaller one select exclusion. Write $a_i\ge1$ for the ratio of the larger to the smaller of the amplitude and $h$. Divide all $x_A$ by $g=h^4\prod_{\mu_i<h}(\mu_i/h)$, and $X,Y$ by $g,g^2$ respectively. The new weight is the product of the selected ratios, so the rescaled $X$ is

$$
 X=\sum_T\left(\prod_{i\in T}(a_i-1)\right)U_T .
$$

For $Y$ replace $a_i$ by $a_i^2$. Thus any comparison of all relevant marked traces with the sorted arrangement gives a trace gain of at least $\delta$ in $Y$, coming from the constant term.

## A trace comparison at finitely many thresholds

For $X\succeq0$ set $F_X(t)=\operatorname{Tr}(X-tI)_+$. Spectral decomposition gives

$$
 F_X(t)=\max_{0\preceq Z\preceq I}\operatorname{Tr}(Z(X-tI)),\qquad
 \operatorname{Tr}X^2=2\int_0^\infty F_X(t)\,dt .
$$

In particular $X\preceq tI+R$ with $R\succeq0$ implies $F_X(t)\le\operatorname{Tr}R$. By convexity, comparison with $F_{X_0}$ at zero and at the positive eigenvalues of $X_0$ suffices for all $t\ge0$. Between consecutive knots $F_{X_0}$ is affine, and past the last knot both sides vanish if the comparison holds there.

For two exceptional positions or three on one side of $h$, the marked trace bounds give $\operatorname{Tr}X\le\operatorname{Tr}X_0$ and $\operatorname{Tr}Y+\delta\le\operatorname{Tr}Y_0$. Also $X\preceq(1+\prod_i a_i)I$ by using $2I$ on the constant term and $I$ on the others. This treats the first and last knots.

## Two exceptional positions

Let the ratios be $a,b\ge1$. There are $m$ complementary pairs whose two plane weights sum to $1+ab$ and $7-m$ summing to $a+b$. Here $m=3$ for the same direction and $m=4$ for opposite directions, by counting planes satisfying both marks. Bounding the constant and singleton terms gives

$$
 X\preceq(a+b)I+(a-1)(b-1)U_{\{1,2\}} .
$$

It follows that $F_X(a+b)\le m(a-1)(b-1)=F_{X_0}(a+b)$. Absent exceptions may be padded with ratios of one.

## Three positions on the same side

For $a\ge b\ge c\ge1$ suppose $s=(b-1)(c-1)\le1$. Let $Z_S$ sum $C_A$ with exactly the marks in $S\subseteq\{1,2,3\}$ satisfied. Call the corresponding product of ratios $x_S$. Thus $U_T=\sum_{S\supseteq T}Z_S$. The traces for the empty and full patterns are at most one. The eigenvalues in decreasing order are, for the benchmark,

$$
 M_*=1+abc,\qquad K=c+ab,\qquad H=b+ac,\qquad L=a+bc
$$

with multiplicities $1,2,2,2$ before combining ties. This follows from the unique plane through three points and the two planes through each pair missing the third. Reversing all marks exchanges complementary planes.

For $t=L,H,K$ put

$$
 \begin{aligned}
 h_0&=1-s,\qquad h_1=a+\min(t,H)-L,\quad h_2=b+(t-H)_+,\quad h_3=c,\\
 r(S)&=h_0+\sum_{i\in S}(h_i-h_0).
 \end{aligned}
$$

The constant and the three slopes are nonnegative, with $2h_0+\sum_i(h_i-h_0)=t$. Hence $\sum_S r(S) Z_S\preceq tI$. For $\rho_S=(x_S-r(S))_+$, direct evaluation gives

$$
 \rho_\varnothing=s,\quad \rho_i=0,\quad
 \rho_{12}=K-t,\quad \rho_{13}=(H-t)_+,\quad \rho_{23}=0,\quad
 \rho_{123}=M_*-t-s .
$$

For instance $r(12)=t-h_3$ and $r(23)=t-h_1\ge bc$. With $\beta=\rho_{12}+\rho_{13}$ one has

$$
 M_*-t-s-\beta=
 \begin{cases}
 s+(a-1)(b-1)(c-1),&t=L,\\
 b(a-1)(c-1),&t=H,K .
 \end{cases}
$$

Both expressions are nonnegative. Cover the two positive pair remainders by their simultaneous mark sums, paying once for their contribution to the full pattern. This gives

$$
 X\preceq tI+sZ_\varnothing+\rho_{12}U_{12}+\rho_{13}U_{13}
            +(M_*-t-s-\beta)Z_{123}.
$$

Taking the trace of the remainder gives $F_X(t)\le M_*-t+2\beta=F_{X_0}(t)$. Integration and the two one-frame inequalities give the claimed optimum, with $G(U)=\pi_0$ possible only if $\delta=\mathcal D(N)=0$. The condition on $s$ ensures $h_0\ge0$. Failure of this argument for larger $s$ gives no obstruction to optimality.

## Geometry needed just beyond the unit threshold

We will use $\operatorname{Tr}C(2I-C)\le30\delta$. We first give the support estimate from [companion note PC-ESP-01-A065](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A065/paper.md), in local notation independent of the Schmidt spectrum. In this calculation $V$ is not used, and $T$ will be a scalar.

Let $P$ run over the Hermitian Pauli strings in dimension $d=2^n$, without phases. The average $\Pi=d^{-2}\sum_P P^{\otimes4}|_{\Lambda^4\mathbb C^d}$ is an orthogonal projection since fourth powers cancel the multiplication phases. We normalize wedges of orthonormal vectors to have norm one. For an ordered four-tuple $A$ of columns of an isometry $U$ set $b_A=(d/4)\|\Pi u_A\|^2$, where $u_A$ is their exterior product.

## A Pfaffian formula

Put $Q^T=\epsilon_Q Q$ and $PQP=\chi(P,Q)Q$ for Pauli labels. In the vectorization basis $\operatorname{vec}(Q)/\sqrt d$ of the doubled register, $P\otimes P$ has eigenvalue $\epsilon_P\chi(P,Q)$. Character orthogonality therefore makes the four-copy average the projection onto the vectors $\operatorname{vec}(Q)\otimes\operatorname{vec}(Q)/d$. Only skew $Q$ contribute on the antisymmetric subspace. In a unit four-fold wedge the 24 terms group into three pairings of eight terms, with common factor $8/(d\sqrt{24})$ before the Pfaffian. Complex conjugation of $Q$ changes at most a sign. Thus
$$
 b_A=\frac{2}{3d}\sum_{\epsilon_Q=-1}|\operatorname{Pf}((U^T Q U)_{A,A})|^2,\qquad
 \operatorname{Pf}(M)=M_{12}M_{34}-M_{13}M_{24}+M_{14}M_{23}.
$$
Here $T$ on a matrix denotes ordinary transpose.

## Comparing two quantities

Write $R=UU^\dagger$ with rank $r$. For $r\ge3$ set
$$
 \mathcal B(R)=\frac{4\sum_{|A|=4}b_A}{\binom r3},\qquad
 \mathcal S(R)=\frac{\sum_P|\operatorname{Tr}(RP)|^4}{dr^3}.
$$
The sum is over increasing four-tuples. The first expression is independent of column basis by the trace on $\Lambda^4\operatorname{ran}R$. The second also makes sense at smaller positive ranks. Put $r'=2\lfloor r/2\rfloor$. We claim
$$
 0\le\mathcal B(R)\le \frac{r(r'-2)}{r'(r-2)}\mathcal S(R)\le\mathcal S(R)\le1.
$$
The coefficient is one for even rank and $r(r-3)/((r-1)(r-2))$ for odd rank.

For skew $Q$ let $A_Q=U^TQU$ and $t_Q=\|A_Q\|_F^2$, defining $t_Q$ also for symmetric $Q$. Under unitary congruence the skew matrix splits into two-dimensional skew blocks with parameters $\sigma_j\ge0$ and possibly one zero row and column. This follows by choosing a unit right singular vector $u$ for $\sigma>0$ and pairing it with $\overline{A_Qu}/\sigma$, then repeating on the orthogonal complement. The sum of the squared principal Pfaffians is the squared norm of half the exterior square of the associated two-form. In the block basis this is
$$
 \sum_{j<k}\sigma_j^2\sigma_k^2=\tfrac18t_Q^2-\tfrac14\operatorname{Tr}((A_Q^\dagger A_Q)^2)
 \le\frac{r'-2}{8r'}t_Q^2 .
$$
Cauchy-Schwarz uses at most $r'$ nonzero singular values, including multiplicity. This parity restriction gives the odd-rank gain.

Write $s_P=|\operatorname{Tr}(RP)|^2$, $k_Q=\|U^\dagger Q U\|_F^2$ and $T=\sum_Ps_P^2$. Expanding $R$ and its transpose in the Pauli basis gives
$$
 k_Q=d^{-1}\sum_P\chi(P,Q)s_P,\qquad
 t_Q=d^{-1}\sum_P\chi(P,Q)\epsilon_Ps_P.
$$
In the binary label space $\epsilon_{P+P'}=\epsilon_P\epsilon_{P'}\chi(P,P')$ by transposing a product, and $\sum_Q\epsilon_Q\chi(Z,Q)=d\epsilon_Z$ by translation and $\sum_Q\epsilon_Q=(3-1)^n$. Orthogonality and these identities yield
$$
 \sum_Qt_Q^2=T,\qquad
 \sum_Q\epsilon_Qt_Q^2=d^{-1}\sum_{P,P'}s_Ps_{P'}\chi(P,P')
 =\sum_Ps_Pk_P\ge T/r .
$$
The last step uses $s_P\le rk_P$. Hence the skew contribution is at most $(r-1)T/(2r)$. Combining with the Pfaffian formula proves the claimed bound on $\mathcal B$. Finally $s_P\le r^2$ and $\sum_Ps_P=dr$ prove $\mathcal S\le1$.

## The nearest code

Let $r$ be a power of two with $1\le r\le d$. A rank-$r$ stabilizer code is a simultaneous eigenspace of $\log_2(d/r)$ independent commuting labels with consistent signs. Minimize over their orthogonal projections $D$. If $1-\mathcal S(R)\le\varepsilon<1/16$, we claim
$$
 \eta(R)=\min_D\frac{\|R-D\|_F^2}{2r}=1-\max_D\frac{\operatorname{Tr}(RD)}r
 \le f(\varepsilon)=\frac12\left(1-\sqrt{\frac{1+\sqrt{1-4\varepsilon}}2}\right).
$$
If $r\ge4$ we may also use $\varepsilon=1-\mathcal B(R)$ whenever it meets this threshold.

Set $m=d/r$ and $h_P=s_P/r^2$. Then $0\le h_P\le1$, $\sum h_P=m$, and $\sum h_P(1-h_P)\le m\varepsilon$. Let $A$ consist of labels with $h_P>3/4$ and $H$ those with $h_P>1/2$. The latter commute pairwise, since for an anticommuting pair the squared expectations in $R/r$ sum to at most one by squaring real linear combinations. For labels in $A$ choose each sign to make its expectation positive. In a joint measurement, the probability of opposite signs is at most the sum of the two negative probabilities. The product expectation is therefore at least $2\sqrt{3/4}-1>1/\sqrt2$, so $A+A\subset H$.

We have $|A|\ge\sum_Ah_P\ge m(1-4\varepsilon)$ and $|H|\le m+2m\varepsilon$ by applying the deficit bound to $A^c$ and $H$ respectively. Thus $G=A+A$ has fewer than $3|A|/2$ elements. If $x=a+b\in G$, both translates $a+A,b+A$ lie in $G$, so $|A\cap(x+A)|>|A|/2$. Two such intersections for $x,y$ must overlap, giving $x+y\in G$. The identity lies in $A$, hence $A\subset G$. The subgroup size is a power of two strictly between $m/2$ and $2m$. It equals $m$.

Choose commuting generators of $G$ and write $D_j$ for their joint spectral projections, all of rank $r$. With $p_j=\operatorname{Tr}(RD_j)/r$ we get $\sum_j p_j^2=m^{-1}\sum_{P\in G}h_P\ge1-4\varepsilon$ by character orthogonality. Take $p_0=1-x$ maximal, so $0\le x\le4\varepsilon<1/4$.

## Recovering the sharp constant

For $P\in G$, $h_P\ge(1-2x)^2$. Outside $G$, anticommutation with a group element gives $h_P\le4x(1-x)$. Otherwise $P$ commutes with $D_0$ and $\operatorname{Tr}(D_0P)=0$ by Pauli orthogonality. Both $D_0-D_0RD_0$ and the complementary diagonal block of $R$ are positive with trace $rx$. Consequently $|\operatorname{Tr}(RP)|\le2rx$ and $h_P\le4x^2\le4x(1-x)$.

The sum of $1-h_P$ in $G$ equals the sum of $h_P$ outside it, both equal to $m(1-\sum_jp_j^2)$. Hence
$$
 \varepsilon\ge2(1-2x)^2(1-\sum_jp_j^2)\ge4x(1-x)(1-2x)^2,
$$
using $\sum_{j\ne0}p_j^2\le x^2$. Now $y=(1-2x)^2>1/4$ satisfies $y(1-y)\le\varepsilon$. The smaller root is below $1/4$, so $y\ge(1+\sqrt{1-4\varepsilon})/2$. This proves $\eta(R)\le x\le f(\varepsilon)$.

## Transferring support distance to the occupation operator

Use the preceding estimate at $r=8$. Write $\varepsilon=\delta/14$. If $\varepsilon\ge1/16$ then $\operatorname{Tr}C(2I-C)\le2(14-\delta)\le30\delta$. Otherwise the proof gives a code with $x=1-\operatorname{Tr}(RD)/8\le\varepsilon/3$. Indeed $x\le f(1/16)<1/32$ makes $4(1-x)(1-2x)^2>3$ in the preceding inequality.

A simultaneous Clifford change of coordinates carries the code to the first eight basis vectors. To see this, send a nonidentity generator to a single $Z$ by one-qubit changes, a permutation and controlled additions. Commutation makes the remaining generators diagonal or trivial on that bit. Clear the diagonal factors by multiplying by the chosen generator, then repeat on the other bits and correct the signs. The fourth tensor power of a Clifford commutes with $\Pi$. Hence the image under $\Pi$ of the fourth exterior power of the code spans a seven-dimensional space by the plane description. Call its projection $P_0$.

Changing the orthonormal basis of the support leaves $C$ unchanged. Use principal vectors $u_i=c_i v_i+s_i w_i$ with $v_i$ orthonormal in the code, $w_i$ orthonormal outside it for $s_i>0$, and $\sum_i s_i^2=8x$. Expand each wedge by replacing factors by $c_iv_i$ in index order and taking the telescoping differences. The final all-code term is killed by $(I-P_0)\Pi$. A difference at $i$ contains $s_iw_i$, earlier factors $c_jv_j$ and later factors $u_j$. For fixed $i$ these other seven directions after removing the factors $c_j$ are orthonormal and perpendicular to $w_i$. The sum over all choices of three of them, after applying $\Pi$ and dividing squared norms by $q$, is at most seven by the single-position trace bound. The dropped scalar factors have modulus at most one. Squaring the sum of at most four differences gives

$$
 \operatorname{Tr}((I-P_0)C)\le 4\cdot7\sum_i s_i^2\le16\delta/3.
$$

Let $\tau$ be the sum of eigenvalues of $C$ past the largest seven. Then $\tau\le16\delta/3$ by the variational principle. The seven deficits $2-\lambda_i$ for $1\le i\le7$ sum to $\delta+\tau$. Bound $\lambda(2-\lambda)$ by $2(2-\lambda)$ there and by $2\lambda$ on the remainder. This gives $\operatorname{Tr}C(2I-C)\le2\delta+4\tau\le30\delta$. The estimate is independent of the number of extra qubits.

## Signed occupations and threshold integration

Return to the eight positive amplitudes. Use natural logarithms and set

$$
 \begin{aligned}
 \sigma_i(A)&=2\mathbf1_{\{i\in A\}}-1,\quad
 \ell_A=\log(x_A/\sqrt\Delta)=\tfrac12\sum_i\sigma_i(A)\log\mu_i,\\
 L&=\max_A|\ell_A|=\tfrac12\log(x_{0123}/x_{4567}),\\
 m_k&=\min(k,8-k),\quad Q_k(A)=\sum_{i<k}\sigma_i(A)/m_k,\quad
 w_k=\tfrac12 m_k\log(\mu_{k-1}/\mu_k).
 \end{aligned}
$$

Strings of four digits denote sets. Telescoping gives $\ell_A=\sum_{k=1}^7w_k Q_k(A)$ with $w_k\ge0$ and $\sum w_k=L$ by taking $A=0123$. For $k>4$ use the average of the remaining $-\sigma_i$. Hence each $Q_k$ is a signed average of single marks. Both signs of $\sum_A\sigma_i(A) C_A$ are bounded above by $2I-C$. Thus for any real $v,z$,

$$
 \sum_A(v+z\ell_A)C_A\preceq 2vI+(|z|L-v)(2I-C).
$$

Put $B=X/\sqrt\Delta$. For $t\ge0$ use $r_t(x)=t/2+z_t x$ where

$$
 z_t=\begin{cases}
 t/2,&0\le t\le2,\\
 \sinh u/u,&t=2\cosh u,\ u>0 .
 \end{cases}
$$

Let $P_t$ be the spectral projection of $B$ above $t$ and $\rho_t=(z_t L-t/2)_+$. In the trace against $P_t$ apply the affine estimate first, then bound each remaining scalar by its positive part. We obtain

$$
 \operatorname{Tr}(B-tI)_+\le\sum_A b_A(e^{\ell_A}-r_t(\ell_A))_+
                 +\rho_t\operatorname{Tr}(P_t(2I-C)).
$$

For any real $x$ the scalar difference is nonnegative below two by $e^x\ge1+x$ when $1+x\ge0$, and directly otherwise. Above two the line is the secant of the exponential through $-u,u$. The difference is nonnegative until $t=2\cosh x$ and nonpositive afterwards. Integrating gives

$$
 \begin{aligned}
 2\int_0^\infty(e^x-r_t(x))_+\,dt&=e^{2x}+1-f(x),\\
 f(x)&=2x+4x\int_0^{|x|}\frac{\sinh^2 u}{u}\,du-\sinh(2x)
 =\sum_{k\ge1}\frac{(2x)^{2k+1}}{2k(2k+1)!}.
 \end{aligned}
$$

Indeed integrating $2e^x-t$ up to the cutoff gives $e^{2x}+1+\sinh(2x)$. Use $dt=2\sinh u\,du$ in the upper part for the slope. The series follows by integrating $2\sinh^2u=\cosh(2u)-1$ termwise on bounded intervals. Consequently

$$
 \operatorname{Tr}B^2\le
 \frac{\operatorname{Tr}Y}{\Delta}+14-\delta-\sum_A b_A f(\ell_A)+
 2\int_0^\infty\rho_t\operatorname{Tr}(P_t(2I-C))\,dt .
$$

For $L\le1$, $\rho_t=0$ by $\tanh u\le u$. For larger $L$ this step requires an explicit error estimate.

## Odd moments without complementary symmetry

For any product $S$ of an odd number of signs $\sigma_i$ we have $|\sum_A b_A S(A)|\le19\delta/7$. Repeated signs cancel and all eight multiply to one, leaving one or three distinct signs. For one sign both occupations have trace at most seven and their sum is $14-\delta$. For a triple $T$ let $m_j'$ be the weight at intersection size $j$ with $T$. The positive part has mass $m_1'+m_3'\le3\cdot2+1$, by the six-set rows for each lone point and the triple row. In the other direction,

$$
 m_0'\le1,\qquad 2m_2'+3m_3'\le15,\qquad 2m_1'+3m_2'\le30 .
$$

Use the five-set outside $T$, then all triples containing exactly two points of $T$, then all five-sets with exactly two such points. Multiply by $26,4,6$ and add to get $26(m_0'+m_2')+12(m_1'+m_3')\le266$, giving the desired bound. Expanding $\ell_A$ gives $-\sum_A b_A\ell_A^j\le(19/7)\delta L^j$ at every odd degree.

At degree three the cubic certificate gives coefficient one except for $166,167$, where the coefficient is $9/7$. Their combined ordered weight is $3w_1w_6^2+6w_1w_6w_7\le3w_1(L-w_1)^2\le4L^3/9$. Thus the cubic coefficient improves to $71/63$. Since the series has coefficients $2/3,1/15$ at orders three and five and the successive term ratio from order five is at most $2L^2/21$, the upper bound on the odd correction is

$$
 -\sum_A b_A f(\ell_A)\le\delta\left(\frac{142}{189}L^3+
 \frac{19L^5}{105(1-2L^2/21)}\right)
$$

for $L\le4001/4000$. At $L=1$ this gives $(1-46/945)\delta$.

## Extending the threshold

For $L\le4001/4000$ the preceding rational expression in parentheses is less than $0.953$ by substitution. Also $\rho_t\le t/8000$, and $\rho_t=0$ for $t\ge2.02$. Indeed $u\coth u$ increases for $u>0$ since $\sinh u\cosh u>u$. At $u=1/10$, $\cosh u\ge1.005$ and $\sinh u/u\le(1-0.01/6)^{-1}$ by the power series, so $u\coth u>4001/4000$. At the same point $2\cosh u<2.02$.

On an eigenvector of $B$ with eigenvalue $\lambda$, twice the integral of $\rho_tP_t$ is at most $\min(\lambda,2.02)^2/4000\le2.02\lambda/4000$. Since $B\preceq e^L C$ and $e^L<2.73$, the trace error is at most

$$
 \frac{2.02}{4000}\operatorname{Tr}(B(2I-C))
 \le\frac{2.02\cdot2.73\cdot30}{4000}\delta<0.042\delta .
$$

For the exponential bound use $e<2.72$ by the series through degree six with tail at most $8/(7\cdot7!)$, and $e^{1/4000}\le4000/3999$. Thus

$$
 \operatorname{Tr}X^2\le\operatorname{Tr}Y+14\Delta-\delta\Delta/200.
$$

For $L\le1$ the final decrement may be replaced by $46\delta\Delta/945$. Apply the quartic lemma to $p_i=\mu_i^2$, using $e^{4L}<2.73^4<89$, to obtain $\operatorname{Tr}Y\le\operatorname{Tr}Y_0$. This proves the asserted optimum and forces $\delta=\mathcal D(N)=0$ at one-frame equality. Complementary symmetry of the scalar occupations was never assumed. The larger quartic range by itself gives no such conclusion.

## A spectrum with all amplitudes distinct

The vector $(17,16,15,14,13,12,11,10)$ normalized in Euclidean norm has extreme ratio $1.7>\sqrt e$ but product ratio $476/143$. Its optimal purity is $1975422437/2197265625$. Run **node 187-samples.cjs** in the code directory for ten exact spectra with product ratio at most $51/7<e^2$. The program uses **186-frames.cjs** to test forty paired and twenty rectangular examples, including twenty computational equalities. These examples do not test the increased endpoint. For an example in the extra interval, take the last seven amplitudes proportional to $(16,15,14,13,12,11,10)$ and the first to $(7391/1000)(13\cdot12\cdot11\cdot10)/(16\cdot15\cdot14)$. The product ratio is strictly between $e^2$ and $\exp(4001/2000)$. Run **python -B log-constants.py** for rational series bounds, the trace error budget and an independent interpolation check of the degree-five coefficients below.

The following certificate argument is included from [companion note PC-ESP-01-A057](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A057/paper.md).

## Dual comparison of occupations

On $V=\{0,\ldots,7\}$, suppose $b_A\ge0$ for every four-set, subject to the 280 inequalities

$$
 \sum_{A\supset R}b_A\le1\ (|R|=3),\quad
 \sum_{A\subset R}b_A\le1\ (|R|=5),\quad
 \sum_{i\in A\subset R}b_A\le2\ (|R|=6,\ i\in R).
$$

Call the three types T, F and H. Each row is tight at the indicator $b^0$ of the fourteen binary affine planes. Three points determine a unique plane and the complement of a plane is a plane. In the last type take complements and count the planes through the excluded pair missing $i$, of which there are two. Put $\delta=14-\sum_A b_A\ge0$ by summing the triple rows. For any vector $v$ write $D(v)=\sum_A(b_A^0-b_A)v_A$. A certificate is a nonnegative rational combination of rows with coefficient vector at least $v$ and right side $\sum_A b_A^0 v_A$. It proves $D(v)\ge0$. The comparison follows the coefficient method of [Kang](https://github.com/d3741141-arch/e27-stabilizer-entropy) with inequality rows in place of complete-frame identities.

**Quartic lemma.** If $p_0\ge\cdots\ge p_7>0$ and

$$
 \frac{p_0p_1p_2p_3}{p_4p_5p_6p_7}\le89,
$$

then $D((\prod_{i\in A}p_i)_A)\ge0$. With $\delta=0$ the product condition can be removed.

Set $p_8=0$ and $h_i=p_{i-1}-p_i$, $1\le i\le8$. For each nondecreasing word $J$ of four indices let $v_J(A)$ be the coefficient of $h_J=\prod_{\nu=1}^4h_{j_\nu}$ in $\prod_{i\in A}p_i$, and put $D_J=D(v_J)$. Writing $d_J$ for the product of multiplicity factorials gives

$$
 d_Jv_J(A)=\prod_{\nu=1}^4\left(|A\cap[0,j_\nu)|-\nu+1\right)_+ .
$$

Indeed assign indices of $A$ successively to the four labeled slots, then remove overcounting. The first certificate file gives $2d_J D_J+\varepsilon_J\delta\ge0$ for all 330 words. The only nonzero corrections are

$$
 \begin{array}{c|ccccc}
 J&1277&1367&1377&2277&2377\\ \hline
 \varepsilon_J&2&1&2&4&2
 \end{array}
$$

This proves the unrestricted assertion at $\delta=0$. In general each exception has $D_J\ge-\delta/2$, and $v_{1277}=v_{2277}$ since either requires both zero and one and all indices below seven, with coefficient one.

## Paying for the five exceptions

Write $x=h_1,y=h_2,z=h_3,a=h_6,b=h_7,p=h_8$, $T=a+b+p=p_5$. The scalar $b$ in this calculation is a gap. Put

$$
 \begin{aligned}
 P&=(x+y+z)y b^2+xz b(a+b),\\
 R&=(2b+3p)T^3+\tfrac12(x+2y+2z)(b+3p)T^2,\\
 g&=\max(0,-D_{1277},-D_{1367},-D_{1377},-D_{2377}).
 \end{aligned}
$$

Here $P$ is the sum of the five exceptional monomials. Write $2R=\sum_G m_Gh_G$ with 41 positive coefficients, all outside the exception list. The second certificate file gives $2D_G+m_GD_J\ge0$ for each such $G$ and each of $1277,1367,1377,2377$. When $g>0$ choose the **same** $J$ with $D_J=-g$ for every $G$. The contribution from these 41 terms is then at least $gR$. No term is counted twice. When $g=0$ their direct bounds suffice. Thus the total difference is at least $g(R-P)$.

Set $X=(x+y+z)/T$, $Y=(y+z)/T$, $t=p/T$, $v=b/T$, $r=\sqrt{XY}$. We have $0<t\le1$, $0\le v\le1-t$ and

$$
 (1+r)^2\le(1+X)(1+Y)\le p_0p_1/T^2\le89p_6p_7/p_5^2\le89t,
$$

using $p_2\ge p_5$ and $p_3\ge p_4$. Also $(x+y+z)y+xz\le(x+y+z)(y+z)$, so

$$
 P/T^4\le r^2v(1-t),\qquad R/T^4\ge2v+3t+r(v+3t).
$$

It suffices by affinity to take $v=0,1-t$. Only the latter needs a check. It reduces to $r^2(1-t)^2\le2+t+r(1+2t)$. The difference of left and right is convex in $r$, so check zero and $s-1$, $s=\sqrt{89t}$. At the latter the difference equals

$$
 s^2(1-t)^2-t(1-t)-s(3-2t+2t^2).
$$

To check the sign it suffices by squaring to show

$$
 P_*(t)=89(3-2t+2t^2)^2-t(1-t)^2(88-89t)^2\ge0.
$$

We verify the inequality at 89 using two integer expansions. Substitute $t=(a+bz)/(22+22z)$ for $z\ge0$. In increasing order of degree the coefficients of $(22+22z)^5P_*(t)$ are

$$
 \begin{array}{c|rr}
 & (a,b)=(0,5)&(a,b)=(5,22)\\ \hline
 0&4128059232&5667947\\
 1&10318976800&2261446\\
 2&8667046080&27631138436\\
 3&2481717260&28646942632\\
 4&36009820&16387144224\\
 5&5667947&4128059232
 \end{array}
$$

Both columns are positive. The intervals cover $[0,1]$ by including their limiting endpoints, proving the lemma.

## The cubic certificate

For $1\le k\le7$ set $m_k=\min(k,8-k)$ and $Q_k(A)=(2|A\cap[0,k)|-k)/m_k$. For the 84 nondecreasing words $J=ijk$ let $\alpha_J=9$ at $166,167$ and seven otherwise. The first file also certifies

$$
 D\left(m_im_jm_k(\alpha_J\mathbf1-7Q_iQ_jQ_k)\right)\ge0.
$$

Complementation reverses all three signs and preserves the planes. Hence $-\sum_A b_A Q_i(A)Q_j(A)Q_k(A)\le(\alpha_J/7)\delta$.

## Reconstructing the rational combinations

The files **187-dual.json** and **187-pairs.json** store positive denominators and lists of representative row names with numerator weights. Masks use bit zero for label zero. T and F use their triple and five-set masks, respectively, and H uses a six-set mask followed by the selected label. Split the labels into intervals at every prefix endpoint of the target word or both target words. Permutations inside the intervals preserve the target. The weight of a representative is divided **equally** among distinct images, with the orbit determined by the type, all intersection sizes and the marked interval for H. Enumerating the 280 rows recovers the orbit. This makes no symmetry assumption on the variables.

One verifier counts assignments by the 24 permutations and checks 414 certificates with 28980 coefficient inequalities and 5796 plane equalities. The other expands the linear factors, reconstructs $m_G$ and checks 164 certificates with 11480 inequalities and 2296 plane equalities. The two generators repeat rational simplex searches and compare the resulting data with the stored files. Use the code directory without any write option.

```
node 187-check.cjs
node 187-pairs-check.cjs
node 187-generate.cjs
node 187-pairs-generate.cjs
```

## Attribution within the study

**A056 and A058.** A056 controls the support error in the logarithmic estimate beyond $\exp(2)$. A058 uses this estimate in one of its three regimes. Its classification requires the one-frame bound and the necessary conditions for equality in each register. At a physical optimum the two fourth-order operators must also coincide.
