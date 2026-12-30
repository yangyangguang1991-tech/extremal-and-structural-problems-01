# Combining the auxiliary labels in projective separation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](strata.pdf) · [TeX](strata.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/strata.md)

## Statement

For fixed positive integers $d,r$ put $k=d+r$. Let $q=p^e$ be a prime power and $B=\lceil\log_2 q\rceil$. A positive integer weight on the points of $\mathrm{PG}(k-1,q)$ separates vector $d$-spaces if their point sums are pairwise distinct. We use the minimum multiset size $\nu_r(k,q)$ of [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24). A positive weight on every point gives a spanning multiset.

**Proposition.** Set $a=\min(d,r)$ and $T=r(d+a-1)$. Then
$$
 \nu_r(k,q)\le C_k q^{(d+1)r} B^{6drT+2}.
$$
For $d=r=7$ the sufficient exponent of $B$ is 26,756. The separate moduli in [the deterministic construction, Sections 6 to 8](deterministic.md) give 189,371. Both bounds apply to all sufficiently large fields for fixed dimensions, with the remaining finite set absorbed into the constant. The exponent on $q$ agrees with the incidence lower bound. For a constant-factor bound when $a\ge7$, see the [fixed-position argument](sharp.md).

This note uses the [affine tests](affine-tests.md) and the [deterministic construction](deterministic.md), both included with this question. The first change keeps a shortened initial symbol. The second uses a single polynomial to record the constant contributions from all coordinate pairs. Its lowest relevant coefficient recovers a row and its lowest relevant radix position recovers a column.

## 1. A smaller set of possible differences

Write $M=dr$. Use the affine systems from Section 1 of the deterministic construction, with a suitable sublist as in its Section 6. A position is bad on a space if any of the required rank or avoidance conditions fails there. Each space excludes at most $K=d(k-1)(2d-1)(k-2)$ field parameters. A random list of $N=O_k(B)$ distinct nonzero parameters has probability at most
$$
 O_k(q^{dr})\binom{N}{M+1}\left(\frac{K}{q-1}\right)^{M+1}=o(1)
$$
of giving more than $M$ bad positions to any space. The same estimate holds when retaining the initial symbol.

Use the digit list of Section 6 of that construction before its deletion. If $A_l$ bounds symbol $l$ and $H$ is one plus the number of triples, the radices are $\beta_l=A_l+2H+1$. Their initial product is at most $C_0 q$ for a constant depending only on $k$. Fix an integer $L>4HC_0+4$. Change only the first symbol, as follows. Rounding is to the nearest integer, with ties away from zero.

When $p<B$, the first block has $m=p^u\ge B$ strings, where $u$ is minimal and $m<B^2$. For its ordinary index $j$ use
$$
 f_1(j)=C+\operatorname{round}\big((2j+1-m)/(2L)\big),\qquad C=\lceil m/(2L)\rceil .
$$
Reversing the index proves the mean is $C$ and the range is contained in $[0,2C]$. Equality implies that the two translated indices differ by at most $L$. In base $p$ a unit increment changes just an initial string of low digits by one modulo $p$. Thus the vector differences of two such indices have at most $(2u+1)^L$ possibilities, independently of the translation.

When $p\ge B$, keep every transition radix $D_j$ of the angular construction. Only at the first coordinate and its initial position use
$$
 f_1(b)=C+\operatorname{round}\big((D_0+1)\langle b/p\rangle/L\big),\qquad C=\lceil(D_0+1)/(2L)\rceil .
$$
Here brackets mean centered reduction modulo one. The prime is odd for large $B$. Negation proves the mean is $C$ even with the specified tie convention. Equality implies $|\langle(b-b')/p\rangle|\le L/(D_0+1)$. The range is contained in $[0,2C]$.

In both cases the new initial radix divided by the old one is at most $2/L$ for large $q$, since the old alphabet size tends to infinity. The new product $P$ satisfies $HP<q$. Recompute all place values with these radices. The main point weight $W$ of the affine tests still has total $O_k(q^{(d+1)r})$.

Suppose the pivot sets and main sums agree. At the first unequal reduced entry, in order from the bottom row upward and from left to right, Section 5 of the affine tests gives a difference of two commonly translated symbols at each position good on both spaces. The integral carry into a position has magnitude at most $H$. A good position has zero outgoing carry. Consequently at most $w\le 2M$ positions are unrestricted, and only their immediate good successors can have a nonzero symbol difference, of magnitude at most $H$. The initial carry is zero.

In small characteristic each unrestricted block permits at most $B^2$ differences. A good successor costs at most $(2u+1)^H$ by the same unit increments, since the skipped middle value for an even block only increases distances. The initial good block costs at most $(2u+1)^L$. All other blocks have zero difference.

For the angular case consider one coordinate difference $b$. With $L_j=\prod_{i<j}D_i$ write $x_j=\langle L_jb/p\rangle$ and $n_j=D_jx_j-x_{j+1}\in\mathbb Z$. At an ordinary good position $|x_j|<(H+1)/(D_j+1)$, and the numerator can be replaced by one for equal symbols. The strict bound uses the odd denominator before rounding. A good shortened initial position uses the bound with numerator $L$ established above.

Each unrestricted position costs $O(B^2)$ possible integers $n_j$, since $D_j\le B^2$. At a good position this cost is $O_k(1)$. Two consecutive ordinary equalities within a block give $n_j=0$ by the nondecreasing radices and strict inequalities. An ordinary block of entirely equal symbols gives $b=0$ by the last bound and $\prod_j D_j\ge p$.

There are at most $2w+1$ affected blocks, allowing the first block and the successors just described. Only the exceptional positions, their immediate predecessors within a block and the last position in each affected block need a transition count. Here exceptional includes a possible carry successor and the shortened symbol. Once these integers are specified, $\big(\prod_jD_j\big)x_0$ is restricted to an interval of length one by the final centered residue. There are at most two choices for $x_0$ on the grid of spacing $1/p$.

There are $O_k(B^w)$ choices for the unrestricted positions. Summing for $0\le w\le2M$ and adjoining negatives gives one symmetric difference set $\mathcal D$, independent of all translations, of size at most
$$
 R=C_k B^{6M}(1+\log B)^{C'_k}.
$$
Increase the constant so $R\ge1$. By Sections 3 and 8 of the deterministic construction there is a label $c$ with integer values between zero and $O_k(R)$ and positive integers $\lambda_S=O_k(1)$ for coordinate subsets $S$. For a nonzero $x-y\in\mathcal D$, any nonempty collection of distinct subsets and arbitrary translations $u_S$ satisfy
$$
 \sum_S\lambda_S\big(c(x+u_S)-c(y+u_S)\big)\ne0.
$$

## 2. One polynomial for all coordinate pairs

Normalize a projective point $v$ at its first nonzero coordinate $i$ by $v_i=1$. For $h>i$ take all subsets $S$ of the coordinates strictly between $i$ and $h$ with $s=|S|\le d-1$ and $1\le g=h-i-s\le r$. Choose an integer $D\ge2$ strictly larger than the sum of $\lambda_S\max c$ over all allowed triples $(i,h,S)$, with $D=O_k(R)$. Assign the additional point weight
$$
 U(v)=\sum_{h,S}q^s D^{g-1}\lambda_S {\bf1}_{v_S=0}c(v_h).
$$
Each summand has at most $q^{k-i-s}$ points in its support. Thus the total is $O_k(q^{k-1}R^r)$.

On a fixed space, column ranks determine feasibility, slice size and whether $v_h$ is constant or uniform. The uniform contribution is known from the sum of $c$ over the field. Subtract it for the moment. The leading coordinate is a pivot $i=i_t$ of the row in position $t$, numbered from one. Let $\rho$ be the rank of the zero constraints on the $d-t$ lower rows. A nonempty constant slice contributes
$$
 q^z D^{g-1}\lambda_S c(v_h),\qquad z=d-t+s-\rho .
$$
The column $h$ cannot be a pivot because its row vanishes on every earlier column and would leave $v_h$ free. Each intervening pivot in $S$ contributes an independent constraint. Hence $0\le s-\rho\le a-1$, since there are at most $r-1$ intervening nonpivots. This is also bounded by $d-1$ from the restriction on $s$.

The constant contribution is therefore $Q(q)$ for a polynomial $Q$ of degree at most $d+a-2$. Each coefficient has $r$ base-$D$ places, indexed by $g$. Every place is less than $D$ by the choice of radix. In particular the highest degrees are allowed all $r$ places, even when the constraints are dependent.

## 3. Recovering the polynomial

All coefficient differences have magnitude below $D^r<q$ for sufficiently large $q$. Successive reduction and division by $q$ show that a nonzero difference polynomial never vanishes at $q$. There are at most $(2D^r)^{d+a-1}=O_k(R^T)$ difference polynomials. Each evaluated nonzero difference has at most $O_k(B)$ distinct prime divisors by its size.

Choose a prime $\ell$ avoiding all of those divisors, the characteristic and the bounded primes for the zero-coordinate indicators of the affine tests. We may take
$$
 \ell\le C_k B^{6MT+2}.
$$
Indeed at most $O_k(B^{6MT+1}(1+\log B)^{C''_k})$ primes have been excluded. The lower bound for the prime count in Section 4 of the deterministic construction supplies more primes than this for large $B$.

Let $A$ be the product of these bounded indicator primes and $\ell$. Give $U$ the Chinese remainder idempotent $e_\ell$ and give each indicator $I$ its own idempotent $e_I$, all represented in $[0,A)$. Use the positive point weight
$$
 1+AW(v)+e_\ell U(v)+\sum_I e_I I(v).
$$
The extra total is admissible because $(d+1)r-(k-1)=d(r-1)+1>0$ and $R$ is polylogarithmic. Equal sums first recover equal column ranks by the zero indicators. They also recover equal residues for $U$ after subtracting the fixed number of points. Removing the known uniform contribution modulo $\ell$ recovers $Q$ exactly. Thus the entire integer sums of $U$ are equal. Subtracting the equal auxiliary contributions now gives equal main sums.

## 4. Why no two spaces survive

At the first unequal entry in row $t$ and nonpivot column $h$ write $i=i_t$. Consider degree $z=d-t$ in $Q$. Higher rows have strictly larger minimum degree. Lower rows depend only on data already equal. At row $t$ only terms with $\rho=s$ reach this degree.

For a nonpivot $h'>i$ let $n'$ count the intervening pivots and $j'=h'-i-n'$ the number of nonpivots in $(i,h']$. The intermediate columns on the lower rows span dimension $n'$. A term at this degree has $s\le n'$, hence $g\ge j'$. In the place indexed by the target count $j=h-i-n$, all later nonpivots are excluded. All earlier columns give identical contributions.

The remaining terms have $h'=h$ and $s=n$, where $n$ counts the intervening pivots. Choosing precisely those pivots for $S$ gives at least one constant term at this place. Every contributing subset fixes the first $n$ lower coefficients uniquely. They agree for the two spaces by the preceding columns and lower rows. Rows beginning after $h$ do not affect the value. Thus the tested values are $x+u_S$ and $y+u_S$ with common translations and $x,y$ the unequal entries. The noncancellation property contradicts equality of this place. This proves separation.

The [test program](check-strata.py) and [output](strata-log.txt) give separate checks. The finite computations concern the label mechanism. They do not verify the asymptotic choice of a sublist or a uniform constant for full separation.
