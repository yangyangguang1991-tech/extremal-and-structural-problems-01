# Paired multipliers for projective flat sums

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](paired-multipliers.pdf) · [TeX](paired-multipliers.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/paired-multipliers.md)

## The proposed boundary case

For fixed vector dimension $d$ and codimension $r$ let $k=d+r$. On the projective points of $\mathbb F_q^k$ assign nonnegative integer weights with spanning support. Write $\nu_r(k,q)$ for the least total weight that gives distinct sums on all vector $d$-spaces. We consider [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24) as $q$ ranges over prime powers. We propose the estimate

$$
 \nu_r(k,q)\asymp_k q^{(d+1)r}\qquad\text{if }\min(d,r)=6.
$$

The [general construction](sharp.md) covers all fixed positive dimensions and codimensions. At $d=r=6$ the present argument supplies another route to the exponent 42. The paired argument uses six nonpivot columns.

The lower estimate follows from incidence counting. There are $\asymp_k q^{dr}$ spaces and each point belongs to $\asymp_k q^{(d-1)r}$ of them, by the Gaussian binomial formula. The distinct space sums are nonnegative integers, so their sum is at least the number of unordered pairs of spaces. Divide by the common point incidence.

## Two changes to the construction

Put $b=\max(d,r)\ge6$. Work on a $b$-space $V$ of codimension six. For the direct case $d=b$ use $V$ itself. In the transfer case $r=b$ use $V=U^\perp$ for the original space $U$. Write $\epsilon=0$ in the direct case and $\epsilon=1$ in the transfer case. We use [polynomial separation](polynomial-separation.md) and [orthogonal transfer](orthogonal-transfer.md). We recall the precise parts needed here.

Normalize each projective representative $v$ at its first nonzero position $i$. For $h>i$ and $S\subseteq\{i+1,\ldots,h-1\}$ of size $s\le b-1$ take the term

$$
 w_h(q)\lambda_{ihS}q^s {\bf1}_{v_S=0}D(v_h).
$$

Here $D$ writes the prime-field coordinates of a field element in a fixed basis as the digits of an integer between zero and $q-1$. For a characteristic $p>2^k$ use $\lambda_{ihS}=1$. Otherwise at each pair $i,h$ use distinct successive powers of $p$ starting with one. These constants are bounded in terms of $k$.

In the direct case only, multiply the single term for $(i,h,S)=(k-1,k,\varnothing)$ by $q^b$ as in the [shorter construction](shorter-construction.md). For all other terms keep the displayed formula. In the transfer case use the formula without this shift, allowing a rational value on the auxiliary space $V$.

Let $L=b+3$ and $R=b+4$. The first change is to impose

$$
                  w_R(X)=X^b w_L(X).
$$

The second change concerns the lower exponent in the transfer case. For $h\ne R$ use all integer powers in the interval

$$
 \left[b\max(0,h-b-1)-\epsilon {\bf1}_{h\le b},
       \ 5b-b{\bf1}_{h=L}\right].
$$

All coefficients in these intervals will be positive integers, fixed independently of $q$. Thus the powers at $R$ run from $3b$ to $5b$. The terminal starts at columns $b+j$ remain $b(j-1)$ for $1\le j\le6$.

## Integrality and total weight

In the direct case each ordinary term has total $O_k(q^{5b+k})$ since its support has size $q^{k-i-s}$. The shifted term has at most $q$ points, with cost $O_k(q^{5b+b+2})$. Both are within the target exponent $6(b+1)$.

In the transfer case put $B=\{1,\ldots,i-1\}\cup S$. Use the projective points with $x_h=1$ supported on $B\cup\{i,h\}$ and give each the term

$$
            \lambda_{ihS} w_h(q)q^{b-i}D(-x_i).
$$

For $h\le b$ one has $b-i\ge1$, so the extra power $X^{-1}$ is harmless. For $h>b$ the minimum power $b(h-b-1)$ is at least $i-b$. The weights on the original points are therefore integers. There are $q^{i+s}$ such points, so the total per term is $O_k(q^{5b+b+s+1})=O_k(q^{7b})$, as required for $d=6$.

For clarity let $M$ generate $V$. On $U$ the indicated coordinates solve $M_Bx_B+x_iM_i=-M_h$. When the normalized slice is nonempty and constant with value $c$, the equation forces $x_i=-c$ and gives $q^{|B|-\operatorname{rank} M_B}$ completions. Multiplication by $q^{b-i}$ gives exactly $q^s$ times the slice size. In the other cases the discrepancy is fixed by the ranks, by the empty and uniform cases of the orthogonal transfer proof. This is a rational identity before subtraction of the common terms. Only the weights on $U$ have to be integral.

## The column data

Use the auxiliary labels proved in the [polynomial separation](polynomial-separation.md) and [transfer](orthogonal-transfer.md) notes. They supply the ranks of every coordinate set and the coarse digit intervals on constant slices. Zero-coordinate point counts change by zero or a known power of $q$ upon imposing one more zero. A prime distinct from $p$ distinguishes the two choices. Each nonempty constant slice has size a power of $q$, so a prime larger than the number of digit intervals and different from $p$ recovers the interval by division. On varying coordinates the total is known by uniformity. Use separate bounded primes, their Chinese remainder idempotents and the product of the primes multiplying the main weight. Add one at every point. Equality of totals then gives the exact auxiliary sums, which can be subtracted. Their total cost is $O_k(q^{k-1})$.

Write $h_1<\cdots<h_6$ for the nonpivots of the reduced generator of $V$ and $m_j=h_j-j$ for the number of preceding pivots. The indices with $m_j<b$ form a prefix of length $u$. Compare two spaces with identical auxiliary data. Write $Z_j$ for the digit-difference polynomial of the separation proof, with the special direct term shifted as above. From row $t\le m_j$ a constant slice contributes at power

$$
                  e=b-t+s-\rho ,
$$

before the special shift, where $\rho$ is the rank on rows below $t$ of the columns on $S$. At $h_j\le b$ one has $e\ge b-t\ge1$. Thus all products $w_{h_j} Z_j$ have nonnegative exponents even in the transfer case. Taking more digit intervals than the sum of coefficient bounds gives the identity

$$
                 \sum_{j=1}^6 w_{h_j} Z_j=0 .
$$

Indeed every coefficient of the difference has magnitude strictly less than $q$, and the polynomial vanishes at $q$. Successive reduction modulo $q$ and division prove the assertion over the integers.

If all prior columns agree, vanishing of coefficients of degrees zero through $b-1$ in an unshifted $Z_j$ implies agreement at $h_j$. Descend from $t=m_j$ to one. After the lower rows cancel, degree $b-t$ uses only $s=\rho$. The intervening pivots supply one such subset. The translations of the compared entries are identical. At the first differing prime-field digit every difference has the same nonzero leading residue. There are fewer than $p$ terms in large characteristic, all with coefficient one. In small characteristic the distinct powers of $p$ separate their valuations. Thus the coefficient cannot vanish unless the entries agree. Once the column agrees its entire polynomial vanishes.

## Packing the prefix

Let $\alpha$ be the first nonterminal index with nonzero first entry, or infinity if none exists. Put $\delta_j={\bf1}_{j=\alpha}$ and $c_j=b+j-3+\delta_j$. For $j\le u$ the support is contained in

$$
                       [b-m_j,c_j].
$$

Indeed $s-\rho\le j-1$ since the selected pivots are independent below row $t$. A degree above $b+j-3$ requires $t=1$ and every preceding nonpivot selected with its lower part spanned by the selected pivots. Those pivot coefficients must vanish. Thus all preceding nonpivot first entries vanish by feasibility, and the first row alone gives the constant. A nonzero difference can then occur only at $\alpha$. The special direct shift never affects the prefix.

When $L,R$ are both in the prefix they are consecutive nonpivots, say at indices $j,j+1$. Replace their two unknown polynomials by the single polynomial $Z_j+X^b Z_{j+1}$ multiplying $w_L$. Use the union of their degree intervals after this shift. Vanishing of the combined polynomial suffices. Once the earlier columns agree, read the first of the pair from its first $b$ coefficients and subtract its full polynomial. The second can then be read in turn.

We give monomial choices witnessing injectivity for the prefix polynomials after this combination. Write $p_j$ for the exponent chosen at $h_j$. The permitted range starts no higher than $b\max(0,j-2)$ in the prefix. In the transfer case the first column permits $-1$ whenever $u>0$, since $h_1\le b$. All upper endpoints are $5b$ except for $L$, where the endpoint is $4b$. If only $R$ is used, an exponent from $3b$ through $5b$ can be realized through $L$.

For $u\le4$ take $p_j=\sum_{v<j}c_v$ throughout the prefix. The empty prefix needs no test. These shifts give disjoint intervals ending strictly below $bu$ for a nonempty prefix, since the sums of $c_j$ up to indices one through four are at most $b-1,2b-2,3b-2,4b-1$. The pair cannot occur together, since $L$ in the prefix requires index at least four.

For $u\ge5$ and $m_4=b-1$, necessarily $h_4=L,h_5=R$. Take

$$
 p_j=\sum_{v<j}c_v-\epsilon\quad(1\le j\le4),
 \qquad p_5=p_4+b .
$$

The first three intervals are disjoint, starting no earlier than $1-\epsilon$. The combined interval begins after them and ends no later than

$$
 p_4+\max(c_4,b+c_5)
 =5b-1-\epsilon+\delta_1+\delta_2+\delta_3+\delta_5
 \le5b-\epsilon .
$$

Here $b+c_5>c_4$ even if $\delta_4=1$. When $u=6$ the last column is $b+5$ and receives $p_6=5b$.

In the remaining case $u\ge5$ and $m_4\le b-2$, the first four intervals all begin at two or later before shifting. Take

$$
                   p_j=\sum_{v<j}c_v-(j-1)\quad(1\le j\le4).
$$

They are disjoint and end no later than $4b-4$. None of these four columns is $L$ or $R$. Ordinarily take $p_5=4b-3-\delta_5$. This interval begins at or above $4b-3$ and ends at or below $5b-1$. If $u=6$, set $p_6=5b$, with the following two exceptions.

When $(h_5,h_6)=(L,R)$ use $p_5=4b,p_6=5b$ for the combined polynomial. When $h_6=L$ use $p_5=5b,p_6=4b-3-\delta_6$. Here $m_6=b-3$, so the sixth interval begins at or above $4b-1$ and ends at or below $5b$, before the fifth interval begins. In both exceptions there is no terminal suffix.

All the shifts satisfy the prescribed bounds. In particular the smallest third and fourth shifts in the last case are $2b-5$ and $3b-6$, at least $b$ and $2b$ respectively. The ordinary fifth shift is at least $3b$. If the sixth column is $R$ alone, $p_6=5b$ is allowed by taking exponent $4b$ at the unused $L$. These possibilities exhaust the relative positions of the tied pair.

## One simultaneous choice and decoding

For $u\le4$ retain powers below $bu$. For $u=5$ retain powers through $5b-\epsilon$. For $u=6$ retain all powers. On the indicated prefix intervals, with the pair combined when necessary, the monomial choices give a permutation minor. Thus a full column minor is a nonzero polynomial in the independent multiplier coefficients even after the relation between $L$ and $R$ is imposed. Take the product of one such minor for every pattern and every exceptional index, and multiply by all independent coefficient variables. This nonzero rational polynomial cannot vanish on the whole positive integer grid, by induction on the variables. Fix a choice there once for the given parameters. The coefficients used in the auxiliary bounds can now be fixed as well.

For $u\le4$ any terminal suffix starts at degree at least $bu$. Its columns are read in order by the gap of $b$ between successive multiplier starts. For $u=5$ the last pivot is $k-1$ and $h_6=k$. In the transfer case the terminal multiplier starts at $5b$, above the retained range. In the direct case the only possible degree-zero term in $Z_6$ was moved to degree $b$, so the terminal contribution starts above $5b$. In every case the retained identity forces the prefix polynomials, or their indicated combinations, to vanish. Decode the prefix from left to right.

For the sole shifted terminal column the last row vanishes before its pivot at $k-1$. Its last entry has known zero status from the ranks. If nonzero, every constant slice from an earlier row must include the last pivot among the zero constraints. If zero, this row has no effect on the last coordinate. Thus degrees one through $b-1$ read the first $b-1$ rows in descending order independently of the last entry. Subtract their full contributions. The remaining shifted digit determines the last row. In the unshifted case ordinary column recovery suffices. This completes the proposed upper bound.

## Reproduction

The file check-paired.py tests both orientations on every choice of six nonpivots for $6\le b\le12$, including all possible exceptional indices. It also checks modular rank with a common coefficient list on a family with $m_1=\cdots=m_5=b-1$. The universal quantifiers use the disjoint intervals and simultaneous nonvanishing argument above.
