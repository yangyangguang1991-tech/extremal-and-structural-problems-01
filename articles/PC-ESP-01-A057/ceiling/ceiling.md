# The limit of a scalar comparison for quartic occupations

## 1. A threshold for the comparison

Let $V=\{0,\ldots,7\}$ with its binary labels in $\mathbb F_2^3$. Give each four-element subset $A$ a real weight $b_A\ge0$. Impose the three families of inequalities
$$
\sum_{A\supset R}b_A\le1\quad(|R|=3),\qquad
\sum_{A\subset R}b_A\le1\quad(|R|=5),\qquad
\sum_{i\in A\subset R}b_A\le2\quad(|R|=6,\ i\in R).
$$
Write $b^0_A=1$ if the binary sum of the labels of $A$ is zero and $b_A^0=0$ otherwise.

**Theorem.** For $p_0\ge\cdots\ge p_7>0$ set $C=p_0p_1p_2p_3/(p_4p_5p_6p_7)$. Then
$$
\sum_A b_A\prod_{i\in A}p_i\le\sum_A b_A^0\prod_{i\in A}p_i
\qquad\text{whenever } C\le89.152407365742 .
$$
The particular polynomial comparison $R\ge P$ in Section 3 has a limiting sufficient ratio $C_*$ determined in Section 4. It satisfies
$$
89.152407365742<C_*<89.152407365743 .
$$
The upper endpoint obstructs that comparison only. It supplies no counterexample to the occupation inequality itself.

**Scope and prior work.** The occupation problem arises in [Sierant's work](https://arxiv.org/abs/2609.13106) on nonlocal stabilizer entropy. The use of coefficients of ordered gaps and rational dual bounds follows [Kang](https://github.com/d3741141-arch/e27-stabilizer-entropy). The three inequality families, rational certificates and comparison polynomials used here are from [A057](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A057/paper.md), where the sufficient ratio was 89.

We derive a scalar minimum, exhibit a family reaching the limiting comparison, and verify the dual data by averaging on the subset coordinates. The hypothesis concerns real weights satisfying the displayed inequalities. No assertion about realizing an arbitrary feasible vector by quantum states is needed.

## 2. What the rational data certify

The preferred four-sets are the fourteen binary affine planes. Each triple determines one plane, since the sum of its three labels is a different fourth label. Each plane accounts for four triples. Complementation preserves planes, proving the assertion of tightness also for a five-set. Exactly three planes contain a given pair, by matching the six remaining points in pairs. Of these planes exactly one contains a specified third point. Taking complements proves tightness of the marked six-set inequality.

Set $D(v)=\sum_A(b_A^0-b_A)v_A$ and $\delta=D(\mathbf 1)$. The sum of the triple inequalities gives $4\sum b_A\le56$, so $\delta\ge0$. A nonnegative linear combination of rows whose coefficients dominate $v$ and whose total right side is $\sum b_A^0v_A$ proves $D(v)\ge0$.

Put $p_8=0$ and $h_i=p_{i-1}-p_i$ for $1\le i\le8$. For each sorted four-letter word $J$ in these indices write $v_J(A)$ for the coefficient of its monomial $h_J$ in $\prod_{i\in A}(\sum_{j>i}h_j)$, and $D_J=D(v_J)$. With $d_J$ the product of multiplicity factorials, the first data file yields
$$
2d_J D_J+\varepsilon_J\delta\ge0
$$
for all 330 words. The only nonzero corrections are $2,1,2,4,2$ at $1277,1367,1377,2277,2377$ in that order. Also $v_{1277}=v_{2277}$. In either case both labels zero and one must occur, all labels are below seven, and then the coefficient is one. Define
$$
g=\max(0,-D_{1277},-D_{1367},-D_{1377},-D_{2377}).
$$
Set $x=h_1$, $y=h_2$, $z=h_3$, $a=h_6$, $b=h_7$, $p=h_8$ and $T=a+b+p=p_5$. Here $b$ alone is a gap. Write
$$
R=(2b+3p)T^3+\tfrac12(x+2y+2z)(b+3p)T^2,\qquad 2R=\sum_G m_G h_G .
$$
The 41 words with $m_G>0$ are disjoint from the five exceptions. For each of them and each of the four exceptional subscripts in the definition of $g$, the second file gives $2D_G+m_GD_J\ge0$. Section 5 describes a finite check of both files.

## 3. Reduction and the extremal family

The five exceptional monomials sum to
$$
P=(x+y+z)yb^2+xzb(a+b).
$$
If $g>0$, fix a single word $J$ realizing $D_J=-g$. The 41 inequalities paired with this word give $\sum_G D_G h_G\ge gR$. The five exceptional terms contribute at least $-gP$ and the rest are nonnegative. For $g=0$ the first file already gives nonnegativity of the full difference. It suffices to have $R\ge P$.

Write $X=(x+y+z)/T$, $Y=(y+z)/T$, $r=\sqrt{XY}$, $t=p/T$ and $v=b/T$. Then $0<t\le1$, $0\le v\le1-t$ and
$$
(1+r)^2\le(1+X)(1+Y)\le p_0p_1/T^2
=C\frac{p_4p_6p_7}{p_2p_3 T}\le Ct.
$$
The middle comparison uses $p_2\ge T$ and the last one uses $p_2\ge p_6$ and $p_3\ge p_4$. Since $(x+y+z)y+xz\le(x+y+z)(y+z)$ and $X+Y\ge2r$, we get
$$
P/T^4\le r^2 v(1-t),\qquad R/T^4\ge2v+3t+r(v+3t).
$$
The difference of the bounds is affine in $v$. The endpoint zero needs no restriction. At $v=1-t$ we require
$$
E(r,t)=r^2(1-t)^2-r(1+2t)-(2+t)\le0 .
$$

**Necessity for this comparison.** For any $t\in(0,1)$ and $r\ge0$, take
$$
(p_0,\ldots,p_7)=(1+r,1+r,1,1,1,1,1,t).
$$
Here $x=z=a=0$, $y=r$, $b=1-t$, $T=1$, and $C=(1+r)^2/t$. Direct substitution gives $P-R=E(r,t)$. Thus the scalar test captures the exact universal range of $R\ge P$ under the ratio constraint.

## 4. An exact minimum and a rational enclosure

For $0<t<1$ let
$$
u(t)=\frac{1+2t+\sqrt{(1+2t)^2+4(1-t)^2(2+t)}}{2(1-t)^2}.
$$
This is the positive root of $E(r,t)=0$. At $t=1$ the inequality is automatic. By Section 3 the limiting ratio is
$$
C_*=\min_{0<t<1}(1+u(t))^2/t .
$$
Indeed $E$ is positive precisely for $r>u(t)$ on the nonnegative axis. The objective diverges at both ends, so the minimum is attained. For any larger ratio choose a minimizing $t$ and increase $r$ in the displayed family of Section 3 until this ratio is reached.

To enclose the minimum, let $L=89.152407365742$, $H=89.152407365743$ and put
$$
B_K(t)=K(3-2t+2t^2)^2-t(1-t)^2\bigl(K(1-t)-1\bigr)^2.
$$
For $Kt\ge1$ set $s=\sqrt{Kt}$. Then
$$
E(s-1,t)=t(1-t)\bigl(K(1-t)-1\bigr)-s(3-2t+2t^2).
$$
The second term being subtracted is positive. Thus $B_L(t)>0$ implies $E(\sqrt{Lt}-1,t)<0$ whenever $Lt\ge1$, by comparing squares. When $Lt<1$ the objective already exceeds $L$.

Take $N=10^{18}$ and $j=227589174381479978$. For each pair $(a,b)=(0,j),(j,N)$ all six coefficients of
$$
\bigl(N(1+z)\bigr)^5 B_L\left(\frac{a+bz}{N(1+z)}\right)
$$
are positive by the rational expansion in the supplied program. This covers $[0,1]$, including the limiting endpoints by the leading coefficients. At $t=j/N$ the program checks $H(1-t)>1$ and $B_H(t)<0$. Both terms in the comparison of squares are now positive and $E(\sqrt{Ht}-1,t)>0$. These strict bounds and attainment prove the stated enclosure.

## 5. Checking the dual data by averaging columns

The files [187-dual.json](187-dual.json) and [187-pairs.json](187-pairs.json) contain positive denominator strings and lists of row tags with positive numerator strings. The first file indexes the quartic rows by the word $J$. Its cubic rows are a separate check described below. Each pair key lists the exceptional word followed by the positive word, separated by an underscore.

**Row tags.** A mask uses bit zero for label zero. The letter T denotes a triple, F a five-set, and H a six-set with the marked member appended after a dot. The program constructs 56, 56 and 168 rows respectively and checks the right side by counting incident planes.

**Averaging.** For a given target, cut the labels at every prefix endpoint appearing in its word or words. The group of permutations within the resulting intervals preserves the target. It need not preserve the list of affine planes. Two four-sets are in the same orbit exactly when all their prefix counts agree, because corresponding parts of each interval can then be matched bijectively.

A weight on a representative row denotes the average over its orbit. At coordinate $A$ the averaged coefficient is
$$
\frac{\#\{S\text{ in the orbit of } A\text{ incident with the representative row}\}}
{\#\{S\text{ in the orbit of }A\}} .
$$
Indeed a uniformly chosen permutation sends $A$ back to a uniformly chosen member of its orbit under inversion. Thus we can average over columns, keeping the representative row fixed. The program sums the resulting fractions exactly and checks every coordinate as well as the entire objective at the given affine planes.

**Verification.** Run [verify.py](verify.py) with Python 3.9 or later and assertions enabled. It expands the ordered gaps by ordinary polynomial multiplication and checks 330 quartic and 164 paired certificates. No optimizer is required. The auxiliary 84 cubic targets use
$$
\alpha_J\prod_{i\in J}\min(i,8-i)-7\prod_{i\in J}(2|A\cap[0,i)|-i),
$$
with repeated indices included and $\alpha_J=9$ at $166,167$ and seven elsewhere. These targets do not enter the threshold proof. There are 40,460 coordinate checks and 8,092 plane equalities in total. The final sign tests expand the two homogeneous polynomials directly. The [expected output](output.txt) gives the results.
