# Sharp projective flat sums through dimension or codimension three

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](supplement-025.pdf) · [TeX](supplement-025.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/supplement-025.md)

For the extension through vector dimension five see [orthogonal transfer](orthogonal-transfer.md).

For the extension through codimension five see [polynomial separation](polynomial-separation.md).

## Result and scope

Let $1\le r<k$ be fixed and set $d=k-r$. Give every projective point of $\mathbb F_q^k$ a nonnegative integer weight, require the support to span and require the total weights on distinct vector $d$-subspaces to differ. Denote the minimum sum of all point weights by $\nu_r(k,q)$. This is the growing-field question of [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24). We propose the following bound, with constants depending only on $k$. Define

$$
 E=\max\{0,\min(d,r)-3\}.
$$

Then

$$
 q^{(d+1)r}\ll_k \nu_r(k,q)
 \ll_k q^{(d+1)r+(r-1)E}.
$$

In particular the counting exponent is attained whenever $r\le3$ or $d\le3$. For $d\ge4$ and $r\ge4$ these estimates still leave an exponent gap. The argument below is independent of the two special constructions in [Article A025](../../articles/PC-ESP-01-A025/README.md). No priority claim is made.

There are $M=\genfrac{[}{]}{0pt}{}{k}{d}_q$ subspaces and each point belongs to $L=\genfrac{[}{]}{0pt}{}{k-1}{d-1}_q$ of them. Double counting gives the lower bound $M(M-1)/(2L)$. The product formula for Gaussian coefficients gives $M\asymp_k q^{dr}$ and $L\asymp_k q^{(d-1)r}$.

## Auxiliary observations encoded in the weight

Write $q=p^b$. Fix a basis over the prime field. Let $D(x)$ be the integer with the coordinates of $x$ as its $b$ base-$p$ digits, starting at the least significant digit. Normalize projective representatives $P$ at the first nonzero coordinate $i$, so $P_i=1$.

Use one indicator for each set of coordinates required to be zero. Counts of such points in an unknown $d$-space $U$ recover the rank of every set of columns of a generator matrix. In fact one residue per count suffices. Add constraints one at a time. From the preceding exact projective count, either the count stays the same or it drops by a power of $q$. At dimension zero only the first alternative is possible. A prime different from $p$ separates the alternatives. These ranks give the pivot positions $i_1<\cdots<i_d$ of the reduced row echelon matrix $X=(x_{th})$ and the complementary positions $h_1<\cdots<h_r$.

Consider any slice with leading index $i$, an extra set $Z$ of zeros and a coordinate $h$. The zero conditions include every index below $i$. The ranks tell whether the functional at $i$ survives on their common kernel. If so, setting it to one leaves an affine space of known dimension. Adding coordinate $h$ to the rank computation with $i$ tells whether $P_h$ varies on that slice. If it varies, it takes each field value equally often.

For the digit test put $N=\sum_{s=0}^{d-1}\binom{k-2}{s}$, using zero for out-of-range coefficients. For $p\le N$ use further auxiliary functions. On each of the above slices record the integer formed by the top $\min(b,N)$ digits of $D(P_h)$, and put zero off the slice. Its range is bounded in terms of $k$. For a varying coordinate its exact sum is known by uniformity. For a constant coordinate its value follows from the sum modulo a prime larger than the range and different from $p$, since the slice size is a power of $q$. Empty slices contribute zero. In particular the high digits of every $D(x_{th})$ are known. Take $i=i_t$ and set all other pivot coordinates to zero to select that one point.

For precision, assign all auxiliary functions distinct primes satisfying the stated requirements. Their product $A$ is bounded in terms of $k$, since at most one prime must be skipped on account of the characteristic. Use the ordinary sum of the functions times their Chinese remainder idempotents in $[0,A)$. Do not reduce that sum pointwise. The main weight will be multiplied by $A$, so each auxiliary residue is readable. The preceding argument recovers the exact auxiliary totals and permits their subtraction.

## Coordinates and their sizes

For every $i<h$ enumerate the subsets $S\subseteq\{i+1,\ldots,h-1\}$ of size $s\le d-1$ in any fixed order, putting the empty set first at index zero. Set $\lambda_{ihS}=1$ for $p>N$, and otherwise use $p$ to the power of the index of $S$ in that list. For a point with leading coordinate $i$ define $F_h(P)=0$ if $h\le i$. Otherwise put

$$
 F_h(P)=D(P_h)\sum_S\lambda_{ihS}q^{|S|}
 {\bf1}_{P_S=0}.
$$

Each summand has support of size at most $q^{k-i-s}$ and size $O_k(q^{s+1})$. Thus $\sum_P F_h(P)=O_k(q^k)$.

From the sum on $U$ of each $F_h$ discard all contributions on empty slices and on slices where $P_h$ varies. The latter contributions are known from the ranks and uniformity. A leading index is necessarily a pivot $i_t$. If $h$ is a later pivot then the corresponding free row changes $P_h$ without changing any coordinate before $h$, so no unknown term remains in a pivot column.

For $h=h_j$, write $m=h-j$ for the number of preceding pivots. Only $t\le m$ can contribute. For a fixed $t,S$ let $\rho$ be the rank of the constraints at $S$ on rows strictly below $t$. On a nonempty constant slice choose any feasible coefficients $u_\ell$ of these rows. Its contribution is

$$
 \lambda_{ihS} q^{d-t+s-\rho}
 D\left(x_{th}+\sum_{\ell>t}u_\ell x_{\ell h}\right).
$$

All pivot columns in $S$ are independent on these lower rows. Therefore $0\le s-\rho\le\min(d-1,j-1)$. Write $T_j$ for the sum of the remaining terms in column $h_j$. For a constant $K$ depending only on $k$,

$$
 q^{d-m}\mid T_j,\qquad
 0\le T_j\le K q^{d+\min(d-1,j-1)}.
$$

## Reading a column modulo a power of the characteristic

Suppose all earlier columns agree for two spaces with matching auxiliary data. Congruence of the two $T_j$ modulo $q^d$ forces equality of the whole column. Indeed, compare rows $t=m,m-1,\ldots,1$. Rows below $m$ are already zero. Subtract the terms from rows already matched and divide by $q^{d-t}$. Modulo $q$, rows above $t$ disappear, and in row $t$ only $s=\rho$ survives. At least one such term occurs. Choose the pivot columns $i_{t+1},\ldots,i_m$ as $S$. The coordinate at $h$ is then constant. All translations in the surviving terms are known, since the slice equations use only earlier columns and the translating entries in column $h$ are in lower rows.

If the two proposed field entries differ first at digit $a$, all the translated integer differences have valuation $a$ and the same nonzero residue after division by $p^a$ modulo $p$. This uses digitwise field addition. For $p>N$ the number of summands is between one and $N$, so their sum cannot vanish modulo $q$. For $p\le N$ the high digits already agree. A difference would require $b>N$ and $a<b-N$. The weighted valuations are distinct, with minimum less than $b$. Again the sum cannot vanish. This proves the column assertion, including the case $m=0$ where the column vanishes.

## Packing the coordinates into one integer

Fix a nonnegative integer matrix $H$ with $r$ rows and $k$ columns. Allow a positive entry $H_{\ell h}$ precisely when $h\le d+\ell$. Require every square minor that admits a permutation of allowed positions to be nonzero. Such a matrix exists. Give the allowed positions separate indeterminates. In each indicated determinant a permitted permutation gives a monomial that cannot cancel. The product of these finitely many determinants is nonzero and cannot vanish on the entire positive integer grid, by induction on the number of variables.

Choose a sufficiently large fixed integer $C$ and set

$$
 B=Cq^{d+E},\qquad w_h=\sum_{\ell=1}^r H_{\ell h}B^{\ell-1}.
$$

The main point weight is $\sum_h w_h F_h(P)$. Suppose two subspace sums agree. After recovering the auxiliary data and subtracting the known main terms we have

$$
 \sum_{j=1}^r w_{h_j} z_j=0,\qquad z_j=T_j(U)-T_j(U').
$$

All subsequent constants are uniform in $C\ge1$. Each $w_h$ is comparable to $B^{r-1}$ because its final coefficient is positive. For $r=1$ the equation already gives $z_1=0$. Take $r\ge2$.

Call an index $j$ terminal if $h_j=d+j$. The terminal indices form a suffix. Write $t$ for the number of preceding, nonterminal indices. For every $j\le t$ we have $q\mid z_j$.

## Removing the largest possible terms

When $d\ge3$ and $d\le r$, a preliminary step improves the size estimate. We need only consider the first $t$ columns. If $t=0$ this step is empty. Keep the full list of columns in the matrix calculation below. A column of rank zero is zero in both spaces and already gives $T_j=z_j=0$. This includes every column before the first pivot. Among the nonzero columns, call a column pure if it is a multiple of the first pivot column. This is detected by rank one for the pair. Such a column has $h_j>i_1$, and only the slice leading at $i_1$ can contribute. Hence

$$
 T_j=q^{d-1} b_j D(x_{1,h_j}),\qquad
 b_j=\sum_{\text{nonempty slices at }i_1}\lambda_{i_1 h_j S}q^{s-\rho}.
$$

The integer $b_j$ agrees for the two spaces. It is a unit modulo $p$ for $p>N$, as its residue counts between one and $N$ terms with $s=\rho$. For $p\le N$ the empty set gives one and all other coefficients are multiples of $p$. In particular $b_j$ is coprime to $q$ in either case.

Write $J$ for the first $t$ rows of $H$ on columns $h_1,\ldots,h_t$. It is invertible. Put $v=J(z_1,\ldots,z_t)^{\mathsf T}$. The weighted relation gives $\sum_{\ell=1}^t v_\ell B^{\ell-1}\equiv0\pmod{B^t}$. This also holds for $t=r$, when the sum is zero. Thus $c_0=0$ and $c_\ell=(v_\ell+c_{\ell-1})/B$ are integers by successive division. The original size bound gives $|v_\ell|\le K_0q^{2d-1}$. Here $B=Cq^{2d-3}$, so $|c_\ell|\le 2K_0q^2/C$ by a geometric sum.

Multiply $v_\ell=Bc_\ell-c_{\ell-1}$ in vector form by the adjugate of $J$. For a pure column $j$ this gives

$$
 (\det J) z_j = B u_j-e_j,\qquad
 u_j,e_j\in\mathbb Z,\quad |e_j|\le K_1q^2/C .
$$

Both the left side and the first term on the right are divisible by $q^{d-1}$. Since $d\ge3$, choosing $C>K_1$ forces $e_j=0$. Require $C$ also to be divisible by all possible absolute determinants of $J$. It follows that $q^d\mid z_j$. The formula for a pure column and invertibility of $b_j$ modulo $q$ then give equal digits, hence $z_j=0$ exactly. This step does not assume earlier columns have been decoded.

For each nonzero column that is not pure the bound improves to $|z_j|\le K_2q^{2d-2}$. A term of greater order would require a leading slice with row index one, $s=d-1$ and $\rho=0$. On such a nonempty slice all lower rows are free. Constancy at $h_j$ would force every entry below the first to vanish, contrary to the choice of column.

## Eliminating the remaining carries

If $t=r$, the preceding bounds for $j<r$ give $|z_j|\le K q^{d+E+1}$ after increasing $K$. The displayed relation and comparability of the weights give the same bound with another constant for $j=r$. Divide the relation by $q$. The coefficient of each $B^{\ell-1}$ now has absolute value strictly below $B$ for large $C$. Reduction modulo $B$ followed by division forces all coefficients to vanish. The selected square matrix is invertible because $h_j\le d+j$. Thus every $z_j$ is zero.

Suppose $0<t<r$. For $1\le\ell\le t$ put $v_\ell=\sum_{j\le t}H_{\ell,h_j}z_j$. Terminal columns do not enter these rows. We have

$$
 \sum_{\ell=1}^t v_\ell B^{\ell-1}\equiv0\pmod{B^t},
 \qquad q\mid v_\ell,\qquad
 |v_\ell|\le K' q^{d+E+1}.
$$

For $d\le2$ or $r<d$ the last bound follows from $j\le r-1$. For $3\le d\le r$ it follows from the preliminary step. For $\ell<t$, after earlier coefficients have vanished, $v_\ell/B$ is an integer congruent to $-v_{\ell+1}$ modulo $B$. It is divisible by $q$ and has absolute value below $q$ for $C>K'$. Hence $v_1,\ldots,v_{t-1}$ vanish. The first $t-1$ rows on columns $h_2,\ldots,h_t$ are invertible, since $h_{j+1}\le d+j$. Thus $z_2,\ldots,z_t$ are bounded multiples of $z_1$ in absolute value. For $t=1$ this step is empty. Since $|z_1|\le Kq^d$, taking $C$ sufficiently large gives $|v_t|<B$. But $B\mid v_t$, so $v_t=0$. The first $t$ selected columns on the first $t$ rows are invertible, giving $z_1=\cdots=z_t=0$.

Read these first $t$ columns in order by the column assertion. If $t=0$ start immediately with the terminal suffix. At a terminal index $j$, after removal of earlier columns, divide the relation by $B^{j-1}$. It gives $H_{j,d+j}z_j\equiv0\pmod B$. Choose $C$ also divisible by every $H_{j,d+j}$. Then $q^d\mid z_j$. The column assertion gives equality of the column and hence equality of its exact total. Induction completes the recovery. Every restriction on $C$ involves only the fixed matrix and finitely many constants depending on $k$.

## Cost and checks

Add one at every point after combining the auxiliary weight and $A$ times the main weight. The number of points in a $d$-space is fixed, so this preserves separation and ensures spanning. The total is $O_k(q^k B^{r-1})$, yielding the claimed exponent. For $d=1$ the elementary assignment of distinct consecutive positive integers also attains the lower order.

For the concrete matrices used in the finite checks it suffices to test the leading row minors whose ordered column indices $j_a$ satisfy $j_a\le d+a$. These include every minor used in the argument. The companion check uses direct projective point sums over prime fields and verifies the required minors of a concrete matrix in the tested dimensions. It compares full totals within pivot classes, omitting the small-characteristic colours in the finite experiment. The proof uses those colours. The finite examples do not establish the general assertion.
