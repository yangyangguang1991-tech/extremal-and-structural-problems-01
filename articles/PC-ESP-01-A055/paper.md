# Two or three exceptional Schmidt amplitudes in larger qubit registers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A055

**Abstract.** The sorted computational representative minimizes stabilizer entropy of order two at Schmidt rank eight in arbitrary qubit registers if six positive amplitudes agree. The same holds with five equal to $h$ and three on the same side of $h$ if their ratios to the background, taken larger over smaller and ordered $a\ge b\ge c$, satisfy $(b-1)(c-1)\le1$. The proof uses finitely many trace thresholds. We count only positive amplitudes. The [two-exception result directed by Singh](https://research.shunyaekam.com/papers/schmidt-rank-seven/) counts a full list including any appended zeros. Our sufficient conditions are subsumed in the broader result of [companion note PC-ESP-01-A071](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A071/paper.md), which uses additional inequalities.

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

For a single register of dimension $d=2^n\ge8$, let $\Pi=d^{-2}\sum_P P^{\otimes4}$ restricted to $\Lambda^4\mathbb C^d$. This is an orthogonal projection since fourth powers remove Pauli multiplication phases. For increasing index sets let $u_A$ be the unit wedge of those columns. Put $q=4/d$, $N=UMU^\dagger$ and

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

## Exact checks and an example

Divide $(12,12,12,12,12,6,6,1)$ by $\sqrt{793}$. The ratios $12,2,2$ give the boundary $s=1$. The maximum purity is $233217289153/395451064801$, for example in local dimensions 16 and 32.

The weight test checks 112 choices each for the two- and three-position patterns on the fourteen planes. It tests 6090 two-ratio and 27727 three-ratio tuples, including 490 boundary cases and 83181 intermediate knots. The frame test constructs complex rotations with denominator five and computes the Pauli sum by a Walsh transform. It also checks the exterior traces by minors for paired frames. There are ten spectra with 40 paired and 20 rectangular tests, 4177920 Pauli terms and 407680 minors. All twenty computational examples attain the bound. The record reports 39 strict comparisons among the remaining forty tests. Degeneracy can make a rotated example attain equality. The integer transform is bounded by the squared norm of the unnormalized state via Cauchy-Schwarz and the higher powers use arbitrary precision. Run in the code directory. The samples test the formulas on specific frames only.

```
node 186-weights.cjs
node 186-frames.cjs
```
