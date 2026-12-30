# Projective flat sums by polynomial separation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](polynomial-separation.pdf) · [TeX](polynomial-separation.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/polynomial-separation.md)

## Question and bounds

For fixed $k=d+r$ assign nonnegative integer weights to the projective points of $\mathbb F_q^k$, with spanning support. Require different weight sums on distinct vector $d$-spaces. Write $\nu_r(k,q)$ for the least total weight. This is the fixed-dimension, growing-field part of [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24). We give a proposed bound for $d\ge4$, $r\ge1$ and arbitrary prime powers $q$. Put

$$
 G(n)=\max\left(0,\sum_{j=4}^n\min(d-3,j-3)-1\right),
 \qquad P_n=nd+G(n)
$$

with empty sums zero. Then

$$
 q^{(d+1)r}\ll_k \nu_r(k,q)\ll_k q^{(d+1)r+G(r-1)} .
$$

In particular the exponents agree through codimension five. At codimension six the excess in the upper bound is one for $d=4$ and two for $d\ge5$. For larger codimensions this estimate still has a gap. The [shorter construction](shorter-construction.md) sharpens the estimate, including at $d=r=6$. The constants can be very large. The argument concerns the order of growth, without a priority claim.

Indeed, each point is incident with $L$ vector $d$-spaces, where $L$ is the Gaussian coefficient with parameters $(k-1,d-1)$. The total number $M$ of spaces is the Gaussian coefficient with parameters $(k,d)$. The product formula gives $M\asymp_k q^{dr}$ and $L\asymp_k q^{(d-1)r}$. Summing the $M$ distinct nonnegative totals gives a lower bound of $M(M-1)/(2L)$ on the total weight. We prove the upper bound.

## A point label and its auxiliary information

Use normalized representatives $v$ with the first nonzero entry $v_i=1$. For $q=p^b$ fix a basis over the prime field. Encode the coordinates of a field element $x$ as the digits of $D(x)\in[0,q-1]$ in base $p$, starting at the units place. In particular $D(0)=0$.

For any $i<h$, list the subsets $S$ of $\{i+1,\ldots,h-1\}$ of size at most $d-1$, starting with the empty set, with indices starting at zero. Take $N=2^k$. Use $\lambda_{ihS}=1$ if $p>N$ and otherwise use $p$ raised to the index of $S$. These positive coefficients are bounded solely in terms of $k$. Define

$$
 F_h(v)=D(v_h)\sum_S \lambda_{ihS} q^{|S|}{\bf1}_{v_S=0}
 \quad (h>i),\qquad F_h(v)=0\quad (h\le i).
$$

For $s=|S|$ the corresponding term has size $O_k(q^{s+1})$ on at most $q^{k-i-s}$ points. Hence $\sum_v F_h(v)=O_k(q^k)$. The main label is

$$
 W(v)=\sum_{h=1}^k w_h(q)F_h(v)
$$

for polynomials with nonnegative integer coefficients and degree at most $P_{r-1}$. These polynomials will be fixed independently of $q$.

We describe additional bounded labels, explaining how to obtain their exact sums from residues. On a vector $d$-space $U$ the number of projective points with any specified coordinates zero determines the rank of the corresponding columns in a generator matrix. A residue modulo a fixed prime other than $p$ suffices for each such count. Starting with all points, impose constraints one at a time. The dimension either stays fixed or decreases by one. When it decreases from $a\ge1$, the projective count drops by $q^{a-1}$, nonzero modulo that prime. The ranks determine pivot columns $i_1<\cdots<i_d$ of the reduced row echelon generator matrix $X=(x_{th})$. Write $h_1<\cdots<h_r$ for its other columns.

On a slice of points with first index $i$ and $v_S=0$, the ranks give the dimension of the homogeneous kernel before imposing $v_i=1$, and determine whether this normalization is possible. If possible, the size is a known power of $q$. Adjoining coordinates $i$ and $h$ to the zero conditions in rank calculations also determines whether $v_h$ is constant there. Otherwise it takes every value equally often. The same argument applies when zeros outside the interval are specified.

Fix an integer $K$ depending only on $k$, to be chosen after the polynomials. On every such slice record $\lfloor K D(v_h)/q\rfloor$, extended by zero off the slice. These auxiliary functions are bounded. For varying coordinates the full sums are known by uniformity. For constant coordinates take a prime larger than the range and different from $p$. The size of a nonempty slice is invertible modulo this prime, so a residue recovers the constant label and hence the exact sum. Taking all other pivot coordinates zero at $i=i_t$ gives these labels for $x_{th}$ itself.

Use distinct primes for the auxiliary functions, let $A$ be their product and take integer representatives $e_f\in[0,A)$ of their Chinese remainder idempotents. The primes can be bounded in terms of $k$ because only the characteristic is excluded. The point weight is

$$
 1+\sum_f e_f f(v)+A W(v).
$$

The uniform one enforces spanning and adds a fixed sum on every space. After subtracting this sum the auxiliary residues are available. The auxiliary part is used as an ordinary sum without reduction, so its exact total can be subtracted. It remains to separate spaces having the same auxiliary data.

## Polynomials for column differences

Let two such spaces have equal main totals. Discard empty slices and subtract the known uniform sums from varying coordinates. Only a leading position $i=i_t$ is possible. A pivot column later than $i$ always varies, since its row can change without affecting any preceding coordinate.

Fix $h=h_j$ and write $m=h-j$, the number of earlier pivots. Only $t\le m$ can contribute. For each $S$ let $\rho$ be the rank of its columns restricted to rows below $t$. On a nonempty constant slice choose feasible lower row coefficients $u_l$. Its size is $q^{d-t-\rho}$ and its contribution to the remaining total of $F_h$ is

$$
 \lambda_{ihS} q^{d-t+s-\rho}
 D\left(x_{th}+\sum_{l>t}u_l x_{lh}\right).
$$

The ranks and the types of slices are identical for the two spaces. For example $\rho$ is the rank increase when adjoining $S$ to the first $t$ pivot columns. Define $Z_j(X_0)$ over the integers by taking the difference of these contributions on all nonempty constant slices and replacing the displayed power of $q$ by the same power of an indeterminate $X_0$. Keep the actual digit differences as integer coefficients. Pivot columns in $S$ are independent on lower rows, so

$$
 0\le s-\rho\le\min(d-1,j-1).
$$

The equality of main sums at $q$ implies the polynomial identity

$$
 \sum_{j=1}^r w_{h_j}(X_0) Z_j(X_0)=0 .
$$

To see this, the two integer digits on each constant slice lie in the same interval of length $q/K$. Every coefficient of the left side has absolute value at most $C_k q/K$, where $C_k$ is independent of $K$ and $q$. One may take the sum of the coefficient norms of the $w_h$ times $kN$ times the maximum possible $\lambda$. Take $K>C_k$. An integer polynomial with all coefficients of magnitude less than $q$ which vanishes at $q$ has all coefficients zero, by reduction modulo $q$ and successive division.

## Reading one column

If earlier columns agree and $X_0^d$ divides $Z_j$, then the current column agrees. Compare rows $t=m,m-1,\ldots,1$. Rows after $m$ are zero. After canceling already equal lower rows, the coefficient at degree $d-t$ comes only from row $t$ and $s=\rho$. At least one term occurs, by taking the pivot positions $i_{t+1},\ldots,i_m$ as $S$. The translations in the displayed digit expression agree, since they use earlier columns and equal lower entries.

If the entries first differ at digit $a$, each translated digit difference divided by $p^a$ has the same nonzero residue modulo $p$ by digitwise addition in the field. For $p>N$ there are at most $N$ such terms and no cancellation modulo $p$ after division. For $p\le N$ the individual weighted differences have distinct $p$-adic valuations, so their sum is nonzero. Both statements contradict a zero coefficient. Thus the column agrees. Its exact contributions then agree, so $Z_j=0$.

## The degree saving

Call $j$ terminal if $h_j=d+j$. Terminal indices form a suffix. Let $u$ be the number of nonterminal indices. For $j\le u$, $m\le d-1$, so $Z_j$ is divisible by $X_0$. Let $\alpha$ be the first such index with a nonzero entry in row one, or infinity if there is none. A column is called pure here if all entries below row one vanish. Both properties follow from ranks by adjoining the column to the appropriate subset of pivot columns, so they are shared by the two spaces.

Put

$$
 b_j=d-1+\min(d-2,j-2),\qquad \delta_j={\bf1}_{j=\alpha}.
$$

For a nonterminal index the support of $Z_j$ lies in one of the following integer intervals, endpoints included.

$$
 I_j=
 \begin{cases}
 [d-1,d-2+\min(d,j)] & \text{for a pure column},\\
 [1,b_j+\delta_j] & \text{otherwise}.
 \end{cases}
$$

For a pure column only row one contributes a nonzero digit. For a column that is not pure, terms from $t\ge2$ have degree at most $d-2+\min(d-1,j-1)=b_j$. A constant slice from row one requires $\rho\ge1$, so its degree is at most $2d-3$. There is nothing more to prove for $j\ge d$.

For $j<d$, the only degree from row one above $b_j$ would require $s-\rho=j-1$. All earlier nonpivot columns must then belong to $S$, and the pivot columns selected in $S$ must span all its columns on rows below row one. Each selected pivot forces its lower row coefficient to vanish. Feasibility therefore forces the first entry in every earlier nonpivot column to be zero. In addition, if $j<\alpha$ then row one itself satisfies the constraints, and its entry at $h_j$ is zero. A constant coordinate on that slice contributes zero. Thus an exceptional degree is possible only for $j=\alpha$. This use of a single exceptional index is what saves a degree across several columns at once.

## Choosing one set of weights for every pivot pattern

For every $h$ allow all powers in $w_h$ from $P_{\max(0,h-d-1)}$ through $P_{r-1}$, inclusive. We require positive integer coefficients in this range. We will choose them so the following map over the rationals is injective for every possible pattern of the first $u$ nonterminal indices, purity and exceptional index. In this test give a pure column before $\alpha$ the ordinary interval $[1,b_j]$. Such a column is identically zero, so its polynomial has empty support and the replacement is valid.

$$
 (Z_1,\ldots,Z_u)\longmapsto
 \sum_{j=1}^u w_{h_j} Z_j
 \quad\text{with support of each } Z_j\text{ in } I_j .
$$

When $u<r$ retain only degrees strictly less than $P_u$ in the image. When $u=r$ retain all degrees. An empty domain needs no test.

First fix a pattern. To show that some maximal minor is a nonzero polynomial in the allowed coefficients, it suffices to choose one monomial per column at this stage, allowing the other coefficients to vanish. The following placement uses disjoint intervals. Write $I_j=[L_j,H_j]$ and $B_j=\sum_{a=1}^j b_a$, with $B_0=0$. Starting with $e_0=0$, place each $I_j$ by the shift

$$
 c_j=\max\{P_{\max(0,j-2)},e_{j-1}+1-L_j\},
 \qquad e_j=c_j+H_j.
$$

Use this rule through $\min(u,r-1)$. Since $h_j\le d+j-1$, it respects the minimum allowed exponent. Each interval has length at most $b_j+\delta_j$. At $j=1$, the pure interval ends at $d-1=b_1+1$ and in that case $\delta_1=1$. At $j=2$ its upper endpoint is $d$, which is at most $B_2=2d-3$. For an ordinary interval the first two minimum shifts are zero and the claimed cumulative bound follows from the lengths.

For $j\ge3$ we have $P_{j-2}\le B_{j-2}+3$, since $B_1=d-2$ and

$$
 B_a=ad-3+\sum_{l=4}^a\min(d-3,l-3)\qquad(a\ge2).
$$

For ordinary intervals, $b_{j-1}\ge d-1\ge3$ gives $P_{j-2}+H_j\le B_j+\delta_j$. For pure intervals, $H_j\le 2d-2$ and $b_{j-1}+b_j\ge 2d-1$. At $j=3$ use the sharper $P_1=d$ and $H_3=d+1$, giving $P_1+H_3=2d+1\le B_3=3d-3$. At $j\ge4$ the sum $b_{j-1}+b_j$ is at least $2d+1$, as required. This proves $P_{\max(0,j-2)}+H_j\le B_j+\sum_{a\le j}\delta_a$ in all cases. The alternative in the maximum adds just the interval length to the previous endpoint. Induction now gives

$$
 e_j\le B_j+\sum_{a\le j}\delta_a\le B_j+1<P_j.
$$

The last inequality follows directly from the formula for $B_j$, including $j=1$. In particular every shift used so far is at most $P_{r-1}$. If $u=r$, shift the last interval by $P_{r-1}$ itself. It is disjoint from the others and no truncation is needed. These monomial shifts prove the required full column rank for this pattern.

For each pattern fix one minor witnessed in this way. Include also all individual allowed coefficient variables in their product. The resulting polynomial over the rationals is nonzero, since the polynomial ring has no zero divisors. It is nonzero somewhere on the positive integer grid by induction on the number of variables and the univariate root bound. This gives a simultaneous choice independent of the field. No reduction of these determinants modulo the characteristic is involved. This reasoning allows a different monomial witness for each pattern while producing just one set of positive weights.

## Completion

All terminal terms start at degree at least $P_u$, since $w_{d+j}$ starts at $P_{j-1}$. The retained degrees in the identity therefore force $Z_1,\ldots,Z_u$ to vanish. Read the corresponding columns in order. For a terminal index $j$, remove all earlier terms. The current multiplier starts at degree $P_{j-1}$ with nonzero coefficient. Every later multiplier starts at degree at least $P_j\ge P_{j-1}+d$. The identity forces the first $d$ coefficients of $Z_j$ to be zero. Read the column and repeat. For $j=r$ there is no later term, so the same conclusion follows immediately. This proves equality of the spaces.

The main label costs $O_k(q^{k+P_{r-1}})$ in total, because each $F_h$ costs $O_k(q^k)$. The auxiliary and uniform terms cost $O_k(q^{k-1})$ apart from a constant multiplier. Since $k+P_{r-1}=(d+1)r+G(r-1)$, the asserted upper bound follows.

## Reproducibility

The companion Python program checks the interval induction on a finite grid, checks one placement per enumerated pattern in selected dimensions, and tests a common choice of coefficients by modular rank. It also gives a small direct enumeration. The mathematical existence proof uses the nonzero minors and does not depend on these tests. The prime used to certify a rational minor in the program is unrelated to the characteristic of the geometry.

To reproduce the complete table, including the 3,309,747 binary subspaces in the case $(d,r)=(4,5)$, run

    python -B check-polynomial.py --large

The default run omits this enumeration. Compare with [the complete output](polynomial-log.txt).
