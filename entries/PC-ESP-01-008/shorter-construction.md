# A shorter polynomial construction for projective flat sums

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](shorter-construction.pdf) · [TeX](shorter-construction.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/shorter-construction.md)

## The bound

Write $k=d+r$ and $a=\min(d,r)$, $b=\max(d,r)$. Let $\nu_r(k,q)$ be the least total nonnegative integer weight on the projective points of $\mathbb F_q^k$ with spanning support and distinct sums on all vector $d$-spaces. We consider [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24) for fixed $k$ and growing field size. This proposed argument supplements the two construction notes in this entry.

Assume $b\ge a\ge6$. Set $n=a-1$, $T_j=j(j+1)/2$ for $j\ge0$, and let $L$ be the largest integer with $T_L\le b-2$. Define

$$
 E=T_{n-3}-1,\qquad
 H=T_{n-2}-\max(0,\min(n-2,\lfloor(b-1)/2\rfloor)-1),
$$

$$
 s_*=\max\left(0,\left\lceil\frac{n-5-L}{2}\right\rceil,
                      {\bf1}_{H>b-2}\right).
$$

Then the proposed estimate is

$$
 q^{(d+1)r}\ll_k \nu_r(k,q)
 \ll_k q^{(d+1)r+E-s_*-{\bf1}_{d\ge r}}.
$$

In particular at $d=r=6$ one has $n=5$, $E=2$, $H=5$ and $s_*=1$. The proposed order is $q^{42}$. The upper exponent still has positive excess in the other cases with both parameters at least six. We do not determine a leading constant. For the lower bound there are order $q^{dr}$ spaces, each point is on order $q^{(d-1)r}$ of them, and distinct nonnegative integer sums on $M$ spaces total at least $M(M-1)/2$.

## Setting up the two constructions

First work in vector dimension $b$ and codimension $a$. The direct construction will move one term to a higher power. For the construction to be transferred to the orthogonal space we leave that term in place. Put $\eta=1$ for the direct version and $\eta=0$ for the version to be transferred. Define

$$
 P_j=bj+\max\left(0,\sum_{l=4}^j(l-3)-1\right)\quad(0\le j<n),
 \qquad P_n=bn+E-s_*-\eta.
$$

Write $D_*=P_n$ and $R=bn+E-1-s_*$. Then $D_*=R$ in the direct version and $D_*=R+1$ otherwise. All successive differences of the $P_j$ are at least $b$. Indeed $s_*+1\le n-3$ for $n\ge5$, and the last unshortened increment above $b$ is $n-3$. We also have $s_*\le b-4$.

Use the notation of the [companion proof on polynomial separation](polynomial-separation.md) with $b$ rows. In each column $h$ allow a multiplier $w_h(X)$ with positive integer coefficients at every exponent in

$$
 [P_{\max(0,h-b-1)},D_*].
$$

On a point normalized by its first nonzero coordinate $v_i=1$, the contribution for each $h>i$ and $S\subseteq\{i+1,\ldots,h-1\}$ of size $s\le b-1$ is

$$
 w_h(q)\lambda_{ihS} q^s {\bf1}_{v_S=0}D(v_h).
$$

Here $D$ encodes the prime-field coordinates as digits. Use the coefficients of the companion proof, equal to one for characteristic greater than $2^k$ and distinct consecutive powers of the characteristic for the subsets at any fixed pair in smaller characteristic. They are bounded in terms of $k$.

In the direct version only, multiply the term with $i=k-1,h=k,S=\varnothing$ by $q^b$. Its support has $q$ points in the ambient space and its digit is below $q$. Its cost is $O_k(q^{D_*+b+2})$, within $O_k(q^{D_*+k})$ since $a\ge2$. All other terms have the latter total bound by counting points on their supports. The transfer version uses exactly the unmodified point formula with the shortened degree range.

Use the same bounded auxiliary functions for zero-coordinate ranks and coarse digit intervals as in the companion proof. After the multipliers have been chosen, the interval count can be taken larger than the sum of absolute coefficient bounds. A shift of a term by $b$ powers does not change its coefficient norm. Equality of point sums then forces a formal identity over the integers, by the successive reductions modulo $q$ in that proof.

## Supports in the nonterminal prefix

Let $i_t$ be the pivot position in row $t$ of the reduced generator matrix and $h_j$ the $j$th nonpivot. Put $m_j=h_j-j$. The nonterminal indices, those with $m_j<b$, form a prefix of length $u$. In the identity

$$
 \sum_{j=1}^a w_{h_j}(X)Z_j(X)=0,
$$

the polynomial $Z_j$ records digit differences on feasible constant slices. The special term can only affect a nonzero difference when $k-1$ is a pivot and $k$ is a nonpivot. In that case $u=n$ and it belongs to the terminal column. Indeed a pivot at $k$ would make the coordinate variable. Thus the nonterminal polynomials have their original form.

A row $t\le m_j$ contributes only at degrees $b-t+s-\rho$, where $\rho$ is the rank of the selected columns below row $t$. Since the selected pivot columns are independent there, $s-\rho\le j-1$. Let $\alpha$ be the first nonterminal column with nonzero first entry, taking infinity when none exists. Write

$$
 c_j=b+j-3,\qquad \delta_j={\bf1}_{j=\alpha},\qquad
 B_j=\sum_{v=1}^j c_v.
$$

For every nonterminal column the set $A_j$ of degrees with nonzero difference satisfies

$$
 A_j\subseteq [1,c_j+\delta_j].
$$

The lower bound uses $t<b$. Above $c_j$ the only possibility is $t=1$ and $s-\rho=j-1$. This requires all previous nonpivots in $S$ and their restrictions below the first row in the span of the selected pivots. The equations at those pivots force the corresponding row coefficients to zero. Feasibility then forces all earlier nonpivot first entries to vanish. Row one by itself is feasible, so a nonzero constant requires the current first entry to be nonzero. This argument also covers columns supported only on the first row. All zero tests of individual entries are determined by ranks, and hence are shared by the two compared spaces.

## A loss in the number of possible coefficients

Assume $u\ge n$ and put $F=B_n+1-\sum_{j=1}^n |A_j|$. We show

$$
 F\ge \max(0,n-5-L,{\bf1}_{H>b-2}).
$$

Fix the first of the two matrices. At $j=1$ all eligible restrictions use only pivots, and a constant value in row $t$ must be the entry in that row. Each zero in rows $2,\ldots,b-1$ of column $h_1$ therefore removes its degree $b-t$. Let $z$ count these zeros. The loss at column one is at least $z$, including any rows whose pivot occurs later.

Call a column full if every degree from 1 to $c_j+\delta_j$ is present. Among $j=3,\ldots,n$ at most $F-z$ columns are not full. Discard also the first two occurrences of nonzero first entries and the first occurrence of a nonzero second entry, if present. At every remaining full index the top degree $c_j$ requires a term with nonzero constant value. Feasibility and constancy follow from ranks, and whether that constant is zero follows by imposing one more zero condition. Thus we may work with the first matrix alone.

The top term cannot come from row two. That would require $s-\rho=j-1$ there, forcing all earlier second entries to be zero and the current one nonzero by the same pivot argument. Rows after two have insufficient degree. In row one we need $s-\rho=j-2$. Omitting one earlier nonpivot would force every included nonpivot to have zero first entry and the current entry to be nonzero, placing $j$ among the first two occurrences. Omitting two is impossible. If all earlier first entries vanished then row one itself would be feasible and the current first entry would have to be nonzero. Thus the first row on the previous nonpivots is nonzero.

All $j-1$ earlier nonpivots are selected and at most $b-j$ pivots are selected. Delete the selected pivot rows below row one. On the remaining rows the matrix of the earlier nonpivots has rank one because $\rho$ exceeds the number of selected pivots by one. Its row span contains the first row on those earlier columns by feasibility. Every remaining row with a nonzero entry at $h_1$ is thus a nonzero multiple of the first row on the earlier columns.

No such multiple persists on adjoining $h_j$. Indeed let $R_1$ denote the first row on the earlier columns. If a remaining row restricts to $c R_1$ with $c\ne0$, subtracting that row divided by $c$ from row one gives a feasible vector. Its value at $h_j$ must be nonzero, ruling out the same proportionality there. Hence a row used this way at one index cannot be used at a later index. This also shows why only nonzero rows at $h_1$ are counted.

At least $(j-2-z)_+$ rows are used at this index, where $x_+=\max(x,0)$. This follows by starting with the $b-2-z$ nonzero rows at $h_1$ below row one and above row $b$. At least $(n-5-F+z)_+$ indices remain. Summing the smallest possible row counts gives

$$
 T_{(n-5-F)_+}\le b-2,
$$

which proves the second bound on $F$.

## The zero-loss case

Suppose $F=0$. Then $\alpha\le n$, all columns through $n$ are full, and $z=0$. In particular $m_1=b-1$ and this holds throughout the nonterminal prefix. Row two cannot supply a top degree after column one.

We must have $\alpha=1$. If $\alpha>2$, the second column cannot attain its top degree from row one because row one is feasible and has zero value at $h_2$. If $\alpha=2$, every index $j\ge3$ other than the second occurrence of a nonzero first entry must use all earlier nonpivots. At least one remaining lower row is then proportional to the first row on the earlier columns and nonzero at $h_1$, impossible since that first entry is zero.

With $\alpha=1$, each index $3\le j\le n$ uses at least $j-2$ distinct rows by the preceding argument, except possibly one index $\beta$ where the first row is nonzero for the second time and the witness omits $h_1$. If there is no such exception the counts total $T_{n-2}$. If there is an exception, column two itself uses up a row. Its first entry is zero but the entry in row $b-1$ is nonzero since degree one occurs. This row ceases to be proportional to the first row at column two.

For $3\le j<\beta$ each row used at $j$ vanishes at $h_2,\ldots,h_{j-1}$ and is nonzero at $h_j$, since the first row vanishes on columns two through $\beta-1$. Together with the row from column two these rows give a triangular minor of size $\beta-2$ below the first row on columns $h_2,\ldots,h_{\beta-1}$. At $\beta$ those columns are selected. Consequently $\rho\ge\beta-2$, and

$$
 2(\beta-2)\le \rho+\beta-2=s\le b-1.
$$

The total number of rows used is at least $T_{n-2}-(\beta-2)+1\ge H$. In all cases zero loss requires $H\le b-2$, proving the claim.

## Fitting the degree sets

For columns $j\le n$ give each present degree $e\in A_j$ a starting position

$$
 z_{je}=P_{\max(0,j-2)}+e.
$$

The prescribed minimum power of $w_{h_j}$ is no larger since $h_j\le b+j-1$. For a shorter nonterminal prefix $u<n$, we need all the starts through $u$ to fit into distinct positions below $P_u$, moving only to the right. Place the whole intervals in order with first position at least $P_{\max(0,j-2)}+1$. Their last positions are at most $B_j+\sum_{v\le j}\delta_v$. At the first two indices the minimum shift is zero. For $j\ge3$ use $P_{j-2}\le B_{j-2}+3$ and $c_{j-1}\ge3$. This proves the bound by induction and $B_j+1<P_j$ for $1\le j<n$.

For $u\ge n$ we fit the starts through $n$ into positions 1 through $R=B_n+1-s_*$. Let $N(y)$ count starts at least $y$. It suffices that

$$
 y-1+N(y)\le R\qquad (1\le y\le R).
$$

Indeed, sort the starts and assign the largest available positions in descending order. For $1\le y\le b-1$ we have both $N(y)\le B_n+1-F$ and $N(y)\le B_n+1-2(y-1)$ by the first two columns. The saving in the displayed inequality is at least $\max(F-y+1,y-1)\ge\lceil F/2\rceil\ge s_*$. At $y=b$ the second estimate loses at most one unit, still saving at least $b-2$.

Now let $P_{j-2}<y\le P_{j-1}$ for $3\le j\le n$ and put $x=y-P_{j-2}$. Columns through $j-2$ have no starts at least $y$. Indeed their starts are at most $P_{\max(0,j-4)}+b+j-4$, at most $P_{j-2}$ by the spacing, checking $j=3$ directly. Column $j-1$ contributes at most $j-3$ starts, since its largest start is at most $P_{j-2}+j-3$. As $1\le x\le c_j$, the remaining columns contribute at most $B_n-B_{j-1}+1-(x-1)$. Hence

$$
 y-1+N(y)\le B_n+1+P_{j-2}-B_{j-1}+j-3
 \le B_n+1-(b-4).
$$

Finally beyond $P_{n-1}$ only the last column can contribute. Its starts are distinct and at most $P_{n-2}+b+n-2\le R$ by the same spacing and $s_*\le b-4$. This proves the required fit.

## Why the fit implies separation

Fix the pivot pattern and the sets of degrees. Temporarily set the coefficients below $P_{\max(0,j-2)}$ of each tested multiplier to zero. In the retained rows of the map $(Z_j)\mapsto\sum_j w_{h_j}Z_j$, column $(j,e)$ consists of the coefficient vector of $w_{h_j}$ shifted by $e$. Take the square minor on the fitted positions. A matching of nonzero entries exists by the fit. Every matched difference of row position minus $e$ is within the degree budget, since no retained position exceeds $D_*$.

To see why equal parameters on matrix diagonals do not cause cancellation, choose distinct real $\epsilon_j$ strictly between zero and one. Assign weight $(v-P_{\max(0,j-2)}-\epsilon_j)^2$ to the variable of degree $v$ in multiplier $w_{h_j}$. Each permutation term has weight equal to the sum of squared distances from $z_{je}+\epsilon_j$ to the assigned row positions. The unique minimizer pairs the two lists in increasing order. Swapping an inversion strictly reduces that sum. The sorted pairing is feasible by the fit and the degree budget. Its monomial therefore occurs exactly once. The determinant is a nonzero polynomial.

For $u=n$ the only remaining term is at $h_a=k$. In the transfer version it starts at $D_*=R+1$. In the direct version its degree-zero part before multiplication could only have come from row $b$, whose pivot is $k-1$. That term has been moved to degree $b$. Thus it also starts above $R$. For $u=a$, temporarily take the final multiplier to be $X^{D_*}$. Its column polynomial has no constant term, so it does not affect the chosen minor. To obtain full rank for the entire nonterminal prefix in this case, add the rows at $D_*+e$ for all $e\in A_a$. They form an identity block on the final columns under this specialization. For $u<n$ the terminal suffix starts at $P_u$.

There are finitely many patterns and degree sets. The product of their nonzero witness minors and all allowed coefficient variables is a nonzero polynomial over the rationals. It does not vanish everywhere on the positive integer grid, by repeated use of the univariate root bound. Fix one simultaneous choice of positive integer coefficients. The identity forces all nonterminal polynomials to vanish. Read their columns in order by the digit argument of the companion proof.

If $u<n$, the special term never has a leading pivot at $k-1$. Use the original terminal decoding with the gaps of at least $b$. For $u=n$ in the direct version, the remaining last-column polynomial vanishes. Its first $b-1$ rows can be read in descending order before reading row $b$. Indeed the last pivot at $k-1$ has zeros in all preceding columns. If the last entry at $k$ is nonzero, every constant slice from an earlier row must set the last pivot to zero. If the entry is zero, this last row has no effect. Its zero status is known from the ranks. In either case the translations in the earlier rows are independent of the last entry. The degrees 1 through $b-1$ therefore determine those rows. Subtract their full contributions, leaving precisely the shifted digit of row $b$. This completes separation.

The direct total is $O_k(q^{k+D_*})$. When $d<r$, apply the [orthogonal transfer proof](orthogonal-transfer.md) to the unmodified formula. Its integrality only requires $P_j\ge bj$ and its total uses the new degree $D_*$. In the original dimensions this gives $O_k(q^{(d+1)r+E-s_*})$, as asserted.

## Verification scope

The companion check tests the counting inequalities and the placement test. It also checks the exceptional constant-slice mechanism on small fields. All tests are finite. The determinant argument and the row count above carry the quantifiers over all fields and pivot patterns.
