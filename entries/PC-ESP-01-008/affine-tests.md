# Separating projective flats up to a polylogarithmic factor

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](affine-tests.pdf) · [TeX](affine-tests.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/affine-tests.md)

## Statement

Fix positive integers $d,r$ and put $k=d+r$. Write $\nu_r(k,q)$ for the least total nonnegative integer weight of a spanning multiset of projective points in $\mathbb F_q^k$ whose sums on vector $d$-spaces are pairwise distinct. We consider the growing-field regime of [Li, Li and Luo, Problem 5.3, page 24](https://arxiv.org/pdf/2610.42006#page=24).

**Theorem.** There are positive constants $c_k,C_k,A_k$ such that for every prime power $q$,
$$
 c_k q^{(d+1)r}\ \le\ \nu_r(k,q)
 \le\ C_k q^{(d+1)r}(1+\log q)^{A_k}.
$$
In particular $\log_q\nu_r(k,q)$ tends to $(d+1)r$ for fixed $d,r$. The estimate does not prove a constant-factor upper bound. The [low-dimensional](supplement-025.md), [polynomial](polynomial-separation.md), [dual](orthogonal-transfer.md) and [paired](paired-multipliers.md) constructions give such a bound when $\min(d,r)\le 6$. No uniform estimate in the ambient dimension is intended.

There are $M\asymp_k q^{dr}$ spaces, and each point lies on $L\asymp_k q^{(d-1)r}$ of them, by the Gaussian binomial formula. Summing the distinct nonnegative integers gives a total weight at least $M(M-1)/(2L)$. We prove the upper bound for sufficiently large $q$ depending on $k$. Powers of two on the individual points handle the finitely many smaller fields after enlarging the constant.

Here is the idea. Different parts of a field element will use different affine tests on a point. We choose them so that on every space all but a bounded number of positions behave as if the tests were in general position. Carrying may spoil one additional position per exception. The differences of two field elements that can escape all the other tests form a set of polylogarithmic size. A bounded number of small supplementary labels then suffices.

## 1. Short integer labels on a field

Fix positive integers $H$ and $E$, independent of $q$. We will specify them below. Let $B=\lceil\log_2 q\rceil$ and $X=B^4$. There exist $N=O(B)$ functions
$$
 f_l:\mathbb F_q\longrightarrow\{0,\ldots,A_l\},\qquad
 \beta_l=A_l+2H+1,\qquad R_l=\prod_{v<l}\beta_v
 \quad(1\le l\le N)
$$
with the following properties.

1. The field average of every $f_l$ is an integer. All $A_l$ are polynomially bounded in $B$.
2. The product $P=\prod_{l=1}^N\beta_l$ satisfies $HP<q$.
3. There is a symmetric set $\mathcal D\subseteq\mathbb F_q$ of size at most $B^{O_{H,E}(1)}$ with this property. If two elements $x,y$ satisfy $f_l(x+c_l)=f_l(y+c_l)$ at all but $E$ positions for some translations $c_l$ that may differ from one position to the next, then $x-y\in\mathcal D$. The set is fixed before the translations are chosen.

Write $q=p^e$ and choose a basis over the prime field. First construct a list of positions and then omit its last two positions. We count the omitted positions among the exceptions when proving property 3.

**Small characteristic.** If $p<X$, take the least $u$ with $p^u\ge X$. Group the $e$ coordinates into blocks of size $u$, except possibly the last. One block of size $v$ gives a position with $M=p^v$ different strings. Number them $0,\ldots,M-1$ in any order. For odd $M$ use the number itself. For even $M$ increase numbers at least $M/2$ by one. The averages are $(M-1)/2$ and $M/2$, respectively. We can take $A_l=M$. Equality after a common translation forces equality of all coordinates in that block.

The product of the $M$ over the full list is $q$. All full blocks have $X\le M<X^2$. The possible short final block is discarded, and the product removed is at least $X$. Thus the retained radices have product at most
$$
 (q/X)\exp((2H+1)B/X).
$$
At most $E+2$ exceptional blocks in the original list can carry a nonzero difference, and each has fewer than $X^2$ possibilities. Choosing the blocks and their differences gives a polynomial bound in $B$.

**Large characteristic.** If $p\ge X$, let $m$ be the least positive integer with $X^m\ge p$. Let $D$ be the least odd integer at least $p^{1/m}$. Then
$$
 \sqrt X\le p^{1/m}\le D<p^{1/m}+2\le X+2 .
$$
The first inequality follows from $m\le 2\log_X p$. For each prime-field coordinate $a$ use $m$ positions indexed by $j=0,\ldots,m-1$. Write $\langle t\rangle$ for the representative modulo one in $[-1/2,1/2)$. Identify $a$ with any integer lift. Set
$$
 f_j(a)=\frac{D+1}{2}+
 \operatorname{round}\!\left((D+1)\left\langle\frac{D^j a}{p}\right\rangle\right).
$$
Here $j$ is local to the coordinate. The global list concatenates the blocks in basis order. There are no rounding ties since the denominator divides the odd prime $p$. Negation pairs opposite centered values, so the average is $(D+1)/2$ even when $p$ divides $D$. Take $A_l=D+1$. The list has $em\le 2B$ positions. The full product of radices is at most $q\exp(2B(2H+4)/\sqrt X)$. Omitting two radices divides this by at least $X$. In either construction the full list has more than two positions for all sufficiently large $q$, since its length is at least $\log q/\log(X^2+2)$.

Suppose two translated symbols agree at a position $j$ of this coordinate and let $b$ be the coordinate difference. Then
$$
 x_j=\left\langle D^j b/p\right\rangle,\qquad |x_j|<1/(D+1).
$$
Indeed the two quantities rounded lie in the same open unit interval centered at an integer. For the full block put $n_j=D x_j-x_{j+1}\in\mathbb Z$, defining $x_m$ by the same rule. If $j$ and $j+1$ are both good then $|n_j|<1$, so $n_j=0$. A wholly good block has $|x_0|<1/((D+1)D^{m-1})\le 1/p$, hence $b=0$.

In a block with $w\ge1$ exceptions at most $2w+1$ integers $n_j$ remain unspecified, allowing also the final position. Each has magnitude at most $(D+1)/2$. Once these integers are chosen, $D^m x_0$ lies in an interval of length one, since $x_m$ does. There are at most two possible multiples of $1/p$ for $x_0$ since $D^m\ge p$. Choose at most $E+2$ exceptional positions out of at most $2B$. The product of the numbers of possible differences over the affected blocks is polynomial in $B$. Here the product bounds in both cases imply $HP<q$ for large $B$. Taking the union and adjoining its negatives proves property 3. None of these counts depends on the translations.

Color the additive group of the field so that elements with difference in $\mathcal D\setminus\{0\}$ have different colors. Greedy coloring needs at most $|\mathcal D|+1$ colors because every vertex has at most $|\mathcal D|$ neighbors. Denote the resulting nonnegative integer label by $\chi$.

## 2. Affine tests with few exceptions

Use the reduced row echelon generator matrix of a space $U$. Let $i_t$ denote the pivot of row $t$, and $h_j$ the $j$th nonpivot. For $i<h$ use every integer $s$ satisfying
$$
 0\le s\le\min(d-1,h-i-1),\qquad 1\le g=h-i-s\le r.
$$
Let $H$ be one plus the total number of these triples. Set $J=kd+1$ and $E=4J$. Use the functions and radices of Section 1 with these constants.

Normalize each projective point $v$ to have its first nonzero coordinate $v_i=1$. For each position $l$ and triple $(i,h,s)$ choose a system of $s$ affine equations on $(v_{i+1},\ldots,v_{h-1})$. Its coefficient matrix must have row rank $s$. The system is empty when $s=0$. Its indicator is denoted $I_{ihsl}(v)$.

For a fixed $U$, a leading position $i$ can occur only at a pivot $i_t$. Let $m$ be the number of pivots strictly before $h$. The intermediate coordinates on this normalized slice fill an affine space of dimension $n=m-t$, since they include the intervening pivots and later rows vanish there. Each value has $q^{d-m}$ completions. Call a position good for $U$ if the following conditions hold for every such triple.

- If $s>n$, the system misses the affine space.
- If $s\le n$, the restriction has rank $s$ and there are $q^{d-t-s}$ points satisfying it.
- If $s=n$, exactly one intermediate vector is selected.

The last assertion follows from the second. If $h$ is a pivot, it remains free after any consistent test because its row vanishes on all earlier coordinates. For a nonpivot, the coordinate $v_h$ is affine on the intermediate space. We do not require its variation to be preserved by a test.

To obtain simultaneous choices, for each position and triple choose independent uniform matrix entries and an independent uniform right side, conditioning the matrix on full ambient row rank. This conditioning costs at most a factor two for large $q$. Indeed the probability of failure in exposing at most $k$ independent rows of the required lengths is at most $k/q$ by the union bound. Before conditioning, for $s>n$ a union bound over $q^n$ possible inputs gives probability at most $q^{n-s}$ of a hit. For $s\le n$ the restricted rows are independent uniform samples in the dual of the $n$-space. The chance of linear dependence is at most $s/q$.

Consequently a position is bad for a specified space with probability at most $C'_k/q$. The positions are independent. There are at most $q^{kd}$ generator matrices. The chance that some space has at least $J$ bad positions is at most
$$
 q^{kd}\binom NJ(C'_k/q)^J=o(1).
$$
Fix choices for which every space has fewer than $J$ bad positions. These choices may depend on the field. No effective search time is claimed.

## 3. Point weights and auxiliary data

On a point with leading coordinate $i$ define the main weight
$$
 W(v)=\sum_{h,s}q^{s+d(g-1)}
       \sum_{l=1}^N R_l I_{ihsl}(v) f_l(v_h),
 \qquad g=h-i-s .
$$
The sum uses only the triples specified above. Each test has $q^{k-i-s}$ points in its ambient support. Since $\sum_l R_l A_l\le P-1<q$, the total for one triple is at most $q^{k-i+d(g-1)+1}\le q^{(d+1)r}$. All terms are nonnegative integers.

Here are the subsidiary labels needed to compare spaces. Use the indicators that all coordinates in a specified subset vanish, for every subset. Also use the following functions for every set $T$ of $d$ coordinate positions, every $i\in T$ and every $h\notin T$. On points with $v_i\ne0$ and $v_j=0$ for $j\in T\setminus\{i\}$ assign $\chi(v_h/v_i)$, and assign zero elsewhere. These ratios are independent of normalization.

Assign each subsidiary function $u$ its own prime larger than every label and different from $p$. Their number depends only on $k$. By Bertrand's postulate, their product $A$ is polynomially bounded in $B$, increasing the exponent if necessary. Let $e_u\in[0,A)$ be the Chinese remainder idempotent for that prime. Use the final weight
$$
 1+A W(v)+\sum_u e_u u(v).
$$
The constant one ensures spanning. The auxiliary contribution costs at most $q^{k-1}B^{O_k(1)}$ up to a fixed factor, and $k-1\le(d+1)r$. This proves the claimed total bound.

On a space, subtract its known number of points. Reduction at each prime gives the corresponding subsidiary sum modulo that prime. Counts with one more zero imposed either stay unchanged or drop by a known power of $q$, distinguishable at the assigned prime. Starting with no constraints recovers exact counts and hence all column ranks. This gives the pivot list.

For a ratio label, ranks determine whether the slice with the indicated coordinate normalized to one is empty, constant in the tested coordinate, or uniform there. This follows by adjoining the normalization coordinate and then the tested coordinate to the zero constraints. A nonempty slice has a known power of $q$ points. In the constant case the residue and the invertible slice size recover the color. In the uniform case the sum is known from the field multiplicities. Thus every subsidiary sum is known exactly. Taking $T$ to be the pivot set recovers the colors of the individual nonpivot entries. Equal totals therefore imply equal pivot data, equal colors and equal sums of $W$.

## 4. Coefficients and carries

For a fixed space write the sum of $W$ as an integer polynomial evaluated at $q$. The chosen functions, spaces and test outcomes are held fixed in this notation. For a nonempty test with leading pivot $i_t$ let $\rho$ be its actual rank on the lower rows. The size of the slice is $q^{d-t-\rho}$. Its contribution for one $l$ has degree
$$
 d(g-1)+d-t+s-\rho .
$$
Its coefficient is $R_l$ times either a constant symbol or the field average of $f_l$, an integer in the same range. This holds at bad positions too. The degree is nonnegative since $\rho\le s$. Empty slices contribute zero. If the two spaces put a triple at different degrees, its difference at either degree still lies between $-R_l A_l$ and $R_l A_l$.

If two sums agree, each coefficient of the difference has absolute value at most $H(P-1)<q$. Reduction modulo $q$ followed by division proves that every coefficient vanishes. At a single degree, write the equality as $\sum_l R_l a_l=0$, with $|a_l|\le H A_l$. Define $c_1=0$ and $c_{l+1}=(c_l+a_l)/\beta_l$. These are integers by successive reduction and division. Induction gives $|c_l|\le H$ since $H(1+A_l)\le H\beta_l$. If $|a_l|\le A_l$, then $|c_l+a_l|<\beta_l$, so $c_{l+1}=0$. Two consecutive positions with this sharper bound force $a_l=0$ at the second one. At position one it suffices to have the sharper bound there.

## 5. Recovery

Compare two reduced matrices with the data just obtained. Use rows in descending order and, within a row, nonpivots to the right of its pivot in increasing order. Fix row $t$, pivot $i=i_t$ and target $h=h_j>i$. Put $m=h-j$. There are $i-t$ nonpivots before $i$. Therefore
$$
 s_0=m-t,\qquad g_0=h-i-s_0=j-(i-t)
$$
give an allowed triple. Inspect degree $d(g_0-1)+d-t$.

At a position good for both spaces, a nonempty test has $\rho=s$. The degree then specifies both $g_0$ and $t$ uniquely by division by $d$. Tests on a later pivot column give the same uniform symbol average on the two spaces whenever consistent, and consistency is fixed by the pivot positions at good positions.

For a nonpivot $h'>i$ write $m'$ for its preceding pivot count. The size parameter at this degree must be $s'=h'-i-g_0$. Thus
$$
 s'-(m'-t)=\#\{\text{nonpivots up to }h'\}-j .
$$
A later nonpivot therefore gives an empty test. At an earlier nonpivot all coordinates involved, on row $t$ and the lower rows, already agree. The equations and the distribution of the tested value are identical. Positions lacking an allowed triple contribute nothing.

At the target the $s_0$ equations determine the $m-t$ intervening row coefficients uniquely. Their values are the same for both matrices by the preceding-column and lower-row agreements. Rows starting after $h$ vanish at $h$. Hence the only remaining difference at this position is
$$
 a_l=f_l(x_{th}+c'_l)-f_l(y_{th}+c'_l)
$$
for a common translation $c'_l$. In particular $|a_l|\le A_l$. By Section 4 the symbols agree except possibly at positions bad for one of the spaces and their immediate successors. Fewer than $4J$ positions are lost. Property 3 gives $x_{th}-y_{th}\in\mathcal D$. The colors agree, so the entries coincide. This proves the induction, including the case $m=t$ of an empty system. All entries before or at pivots are already fixed. The two spaces are equal.

## Scope of the conclusion

This is an existence argument for arbitrary prime powers at fixed dimension. In the range $\min(d,r)\ge7$ it replaces the positive fixed excess in the upper exponent of the [common multiplier construction](group-multiplier.md) by a polylogarithmic factor. The [fixed-position construction](sharp.md) removes the logarithmic factor by separating the prefix and the terminal columns. The proof does not determine exact minima, leading constants or a joint limit in which the dimension grows. The accompanying finite tests examine the mechanisms in the proof separately. See [the program](check-affine.py) and [its output](affine-log.txt).
