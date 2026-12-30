# Deterministic affine tests and a bound on the logarithmic loss

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](deterministic.pdf) · [TeX](deterministic.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/deterministic.md)

## Statement and prerequisites

Let $d,r$ be positive, $k=d+r$, and $q=p^e$ a prime power. Use the notation for separating projective weights in [the affine tests note](affine-tests.md). We study [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24) for fixed $d,r$ and growing $q$.

**Proposition.** Put $B=\lceil\log_2 q\rceil$. For each of the two values of $J$ below, we obtain the following bound with an explicit exponent.
$$
\begin{aligned}
 E&=4J,\qquad G=26(E+2),\\
 A&=\binom{k}{2}(dG+2),\\
 \nu_r(k,q)&\le C_k q^{(d+1)r} B^A .
\end{aligned}
$$
One may take $J=kd+1$. Alternatively one may use
$$
 J=1+d(k-1)(2d-1)(k-2).
$$
For the latter choice all affine tests come from a single list of field elements. No search over subspaces is needed to choose these tests. The former choice also works with the same family if one searches for an appropriate sublist. Sections 6 through 8 reduce the sufficient exponent further. For a constant-factor bound see the [fixed-position argument](sharp.md).

The previous argument needs three ingredients. Its main weight has total $O_k(q^{(d+1)r})$. Each space must have fewer than $J$ exceptional positions. Finally, if two main sums and the pivot sets agree, the first unequal entry in the recovery order has difference in a fixed symmetric set $\mathcal D$. This follows from the coefficient and carry argument of Sections 4 and 5 of the affine tests note. The order is from bottom row to top row and from left to right within a row. We replace the choice of affine equations and the auxiliary color information. We retain the indicators of coordinate zeros for recovering all column ranks.

## 1. Simultaneous equations from polynomial evaluation

We use the folded Wronskian criterion of [Guruswami and Kopparty, Lemma 12](https://www.math.utoronto.ca/swastik/subspace-designs.pdf#page=8). They credit earlier arguments of Guruswami and Wang and of Forbes and Shpilka. See also [Forbes and Guruswami, Construction 2.7](https://arxiv.org/pdf/1411.7455#page=7). Lemma 12 uses a generator. For the two nested spaces on each normalized slice we need only an element whose order exceeds the degree bound. We include the leading-term argument for this version.

Take $q$ sufficiently large in terms of $k$. Fix $\gamma\in\mathbb F_q^\times$ of order at least $k$. If $P_1,\ldots,P_a$ are independent polynomials of degree at most $L<k$, the following determinant is a nonzero polynomial of degree at most $aL$.
$$
 \det \big(P_j(\gamma^u T)\big)_{0\le u<a,\ 1\le j\le a}.
$$
Indeed an invertible constant change of basis gives distinct leading degrees $b_j$. The coefficient at degree $\sum_j b_j$ is the product of the leading coefficients times a Vandermonde determinant on the distinct values $\gamma^{b_j}$. For dimension zero use determinant one.

For every position $l$ choose a distinct nonzero $z_l$. For a normalized point of leading index $i$ and a target column $h>i$ let $L=h-i-1$. Encode its intermediate coordinates $y$ by
$$
 P_y(T)=1+\sum_{j=1}^{L} y_j T^j .
$$
For a triple $(i,h,s)$ in the affine tests note impose
$$
 P_y(\gamma^u z_l)=0\qquad(0\le u<s).
$$
These are affine equations. The first $s$ variable columns form a Vandermonde matrix times invertible diagonal factors, since $s\le L$. This includes the vacuous test $s=0$.

Fix a space and a leading pivot $i$. At a given $h$ the attainable intermediate vectors form an affine space of dimension $n$. Their polynomials are a coset $P_0+V$ where $V$ has dimension $n$ and zero constant terms. The linear span of the coset has dimension $n+1$ because $P_0(0)=1$.

Use the determinant above on $V$ and on its span with $P_0$. Outside at most $(2n+1)L$ field elements both are nonzero. The first $n$ evaluation rows on $V$ are then independent, so any initial $s\le n$ impose independent conditions. For $s>n$ the first $n+1$ evaluations are injective on the span, so no member of the coset can vanish there. If $n=L$, this second test is needed only in the determinant argument, since no allowed $s$ exceeds $L$.

There are at most $d(k-1)$ pivot and target pairs on the space. As $n\le d-1$ and $L\le k-2$, the union of bad values has size at most $K=d(k-1)(2d-1)(k-2)$. This bound concerns all field elements, before the positions are chosen. The list length $N$ is $O_k(B)$ and hence at most $q-1$ for large $q$. Thus any distinct choices work for $J=K+1$.

For $J=kd+1$ choose $N$ distinct field elements uniformly without replacement from the nonzero elements. On each fixed space the probability that a specified set of $J$ positions belongs to its bad set is at most $(K/(q-1))^J$. This follows by multiplying the successive fractions, or is zero when $K<J$. A union bound over at most $q^{kd}$ matrices and $\binom{N}{J}$ sets of positions tends to zero. If $J>N$ the failure event is empty. An exhaustive choice in a fixed ordering of the lists and spaces would therefore terminate for sufficiently large fields.

## 2. Size of the unresolved difference set

Write $R=\max(1,|\mathcal D|)$ for the set constructed in Section 1 of the affine tests note. We may use
$$
 R\le C_k B^{13(E+2)} .
$$
Indeed there are at most $E+2$ exceptional positions including the two discarded positions. For small characteristic there are at most $B$ blocks, each with fewer than $B^8$ differences. The number of choices for $w$ exceptional positions and their differences is at most $B^{9w}$.

For large characteristic there are at most $2B$ positions. In a block with $v>0$ exceptions, at most $2v+1\le3v$ transition integers are free. Each has at most $D+2=O(B^4)$ choices, where $D$ is the odd radix parameter in that construction. The final interval gives at most two choices for the coordinate difference. Thus $w$ exceptions in all blocks give at most $C_k B^{12w}$ differences after specifying their locations. Choosing their locations costs at most $(2B)^w$. The bounded sum over $w$ and symmetrization give the claim.

## 3. A label stable under sums of translated differences

Put $Z=2^k$. There is a nonnegative integer function $c$ on the field with maximum $O_k(R^2)$ and positive integer coefficients $\lambda_S=O_k(1)$ indexed by the coordinate subsets. For any nonempty collection of distinct subsets and any translations $u_S$ the implication is
$$
 x-y\in\mathcal D\setminus\{0\}
 \quad\Longrightarrow\quad
 \sum_S\lambda_S\big(c(x+u_S)-c(y+u_S)\big)\ne0.
$$

**First case.** Suppose $p\le 64 Z^2 R$. Let $m$ be least with $p^m>R$. A linear map over the prime field into $\mathbb F_p^m$ can avoid zero on all the nonzero differences in $\mathcal D$. A random linear map kills any fixed such difference with probability $p^{-m}$. The union bound is strictly less than one. Encode the coordinates of the map by ordinary base-$p$ digits starting with the least significant one. Then $c<p^m\le pR$.

For a fixed difference let $j$ be the first nonzero coordinate of its image, numbered from zero. Each translated integer difference divided by $p^j$ is an integer with the same nonzero residue modulo $p$. If $p>Z$, take all coefficients one. Fewer than $p$ equal nonzero residues cannot sum to zero. If $p\le Z$, number all subsets from zero and take the corresponding powers of $p$. The unique summand of least $p$-adic valuation prevents cancellation. These powers are bounded solely in terms of $k$.

**Second case.** Let $p>64 Z^2R$ and $M=16Z^2R$. Choose a linear functional $F$ to the prime field so that for every nonzero difference $v$ in $\mathcal D$ and $1\le j\le Z$,
$$
 \operatorname{dist}(j F(v)/p,\mathbb Z)>Z/M .
$$
The inequality uses any integer lift. For a uniform functional the residue $j F(v)$ is uniform, since $j<p$. The probability of failing any specified condition is at most $2Z/M+1/p$. Multiplying by $ZR$ gives less than one.

Take all coefficients one and $c(x)=\lfloor M [F(x)]/p\rfloor$, with brackets denoting the least nonnegative representative. For $j$ summands the sum of the unrounded differences equals $M(jF(x-y)/p+b)$ for an integer $b$. The total rounding error is strictly less than $j$ in magnitude. The distance condition makes the unrounded magnitude greater than $Z$, which proves the implication. Both finite choices in this section can also be made by enumeration.

## 4. One auxiliary modulus per coordinate pair

On points normalized at leading index $i$, for each $h>i$ assign the point label
$$
 U_{ih}(v)=\sum_{S\subseteq\{i+1,\ldots,h-1\}}
 \lambda_S {\bf1}_{v_S=0}\,c(v_h).
$$
On other points put $U_{ih}=0$. Keep the separate zero-coordinate indicators of the affine tests note. Their number depends only on $k$, and they use distinct bounded primes avoiding the characteristic.

Once the ranks are known, the slice for each $S$ is known to be empty, uniform in $v_h$ or constant in $v_h$. Indeed impose all the zeros, then normalize coordinate $i$ to one. A rank increase at $i$ is necessary and sufficient for feasibility. A further increase at $h$ gives a uniform coordinate. The slice size is a known power of $q$. In the uniform case its contribution is the size divided by $q$ times the sum of $c$ on the field, with the indicated coefficient.

The constant parts of the space sum for one pair are of the form $Q(q)$, with $Q$ an integer polynomial of degree at most $d-1$ and coefficients between zero and an integer $L_0=O_k(B^G)$. Indeed each slice contains $q^u$ points for some $0\le u\le d-1$ and each coefficient is a sum of at most $Z$ bounded multiples of the maximum label.

One can choose a distinct prime $\ell_{ih}\le C_k B^{dG+2}$ for each pair so that distinct such polynomials have distinct values at $q$ modulo that prime. Exclude the characteristic and the primes for the zero tests. For each nonzero difference polynomial with coefficients of magnitude at most $L_0$ its evaluation is nonzero for sufficiently large $q$, by reduction modulo $q$ and successive division. Its magnitude is at most $d L_0 q^{d-1}$, so it rules out $O_k(B)$ prime divisors. There are at most $(2L_0+1)^d$ possible difference polynomials. Thus only $O_k(B^{dG+1})$ primes have been ruled out.

For clarity, at least a constant times $x/\log x$ primes lie below $x$ for large $x$. Indeed $\binom{2m}{m}\ge4^m/(2m+1)$, and its exponent at any prime $l$ is at most $\lfloor\log_l(2m)\rfloor$ by the factorial valuation formula. Each prime contributes at most $2m$. Taking logarithms proves the required bound, first for $x=2m$ and then by monotonicity. This leaves enough primes for all pairs.

Let $A_0$ be the product of the chosen primes including those for the zero tests. Use the point weight $1+A_0 W(v)$ plus the sum of the auxiliary labels multiplied by their Chinese remainder idempotents in $[0,A_0)$. Here $W$ is the main weight from Section 3 of the affine tests note. Since $A_0=O_k(B^A)$, the main contribution meets the claimed bound. The auxiliary cost is at most $O_k(q^{k-1}B^{A+G})$, also within the bound because $(d+1)r-(k-1)=d(r-1)+1>0$. The unit term ensures spanning.

## 5. Decoding and scope

Subtract the known number of points of a space. The zero indicators first determine the ranks. At each pair modulus subtract the known uniform contribution. The residue uniquely determines the whole polynomial of the constant parts. This recovers every auxiliary sum exactly and permits subtraction of the idempotent terms. Equal final sums therefore imply equal ranks, equal polynomials at each pair and equal main sums.

If two reduced matrices differ, take their first unequal entry $(t,h)$ in the recovery order, with leading pivot $i$. Their entries there are $x,y$ with nonzero difference in $\mathcal D$. For a slice used by $U_{ih}$ the constraints on the lower row coefficients coincide in both matrices, since they involve only preceding columns on row $t$ and the already equal lower rows. Whenever the tested value is constant it has the form $x+u_S$ and $y+u_S$ with the same translation. The count power is the same too.

At least one constant slice occurs. Choose precisely the intervening pivot positions for $S$. Their row coefficients are forced to zero and all rows starting after $h$ vanish there. Take the coefficient of the common count power for that slice in the difference of the two recovered polynomials. It is a nonempty sum of the kind excluded in Section 3. This contradicts equality and finishes the proof. The finitely many smaller fields can again be covered by distinct powers of two on points.

There is a limitation of the digit argument. Suppose a single field element must be distinguishable from its symbols after an arbitrary deletion of one symbol, using a supplementary label with $C$ possibilities. Use no translations. If symbol $j$ is deleted, counting gives
$$
 q\le C\prod_{l\ne j}(A_l+1)\le CP/\beta_j .
$$
As $HP<q$, this forces $C>H\beta_j$. The retained radices in the cited construction grow with $q$. Thus keeping this particular single-element deletion requirement while imposing a uniformly bounded set of extra colors cannot remove the loss. This is a restriction on that proof strategy. It supplies no extra lower bound on the projective minimum.

See the [finite tests](check-deterministic.py) and [test output](deterministic-log.txt).

## 6. A smaller logarithmic exponent

The same construction admits a smaller exponent by keeping the information that survives a carry. Set $K=d(k-1)(2d-1)(k-2)$ as in Section 1. Use $M=K$ for an arbitrary distinct list, or $M=dr$ for a suitable sublist. In the latter case the Gaussian count is $O_k(q^{dr})$, so the union bound in Section 1 with $J=dr+1$ still tends to zero. At most $M$ positions are bad on any one space.

**Refinement.** For either choice of $M$, Sections 4 and 5 remain valid with
$$
 G=6M+3,\qquad A=\binom{k}{2}(dG+2).
$$
For instance, at $d=r=7$ the sublist bound uses $A=189371$. This exponent is only a sufficient bound. The construction still costs a growing factor above the counting lower bound.

Keep the triples, $H$, the main weight and the radices $\beta_l=A_l+2H+1$ from the affine tests note. Replace the functions at the positions as follows. Throughout this section the field is sufficiently large in terms of $k$. Use a basis over the prime field and let $B=\lceil\log_2 q\rceil$ as before.

**Blocks for $p<B$.** Use the least $u$ with $p^u\ge B$. Group the coordinates into blocks of $u$ digits with a possibly shorter final block. In a block of size $v$ use the ordinary base-$p$ index of the digits. If $p$ is two, add one to the indices in the upper half. As in the affine tests note the mean is integral. Use the bound $A_l=p^v$. Every full block has an alphabet size between $B$ and $B^2$.

**Blocks for $p\ge B$.** For a prime-field coordinate put $m=\lfloor\log_B p\rfloor$. Take $D_0,\ldots,D_{m-2}$ equal to $B$ and $D_{m-1}=\lceil p/B^{m-1}\rceil$. This includes $m=1$. The sequence is nondecreasing, each member is in $[B,B^2]$, and its product lies between $p$ and $p(1+1/B)$. With $L_j=\prod_{i<j}D_i$ and $a$ the coordinate, use
$$
 C_j=\lceil(D_j+1)/2\rceil,\qquad
 f_j(a)=C_j+\operatorname{round}\left((D_j+1)\left\langle L_ja/p\right\rangle\right).
$$
Here the brackets are centered reduction modulo one. The mean is $C_j$ by negation symmetry and the bound is $A_l=2C_j\le D_j+2$. The denominator is odd, excluding ties. Concatenate the blocks in basis order.

In both cases the number of positions is at most $B$. Before discarding any positions, the radix product is $O_k(q)$. For small characteristic each full block costs a factor at most $1+(2H+1)/B$ above its alphabet, and one shorter block costs a bounded factor. For large characteristic the analogous factor per position is at most $1+(2H+3)/B$, with at most $B$ additional factors $1+1/B$ from the block products. In both cases discard just the first position of the whole list. It has radix at least $B$, so the retained product satisfies $HP<q$. The first small-characteristic block is full because $q>B^2$. There are enough remaining positions since the untrimmed alphabet product is at least $q$ and each alphabet has at most $B^2+3$ symbols.

## 7. Counting possible differences after a carry

Suppose that the pivot lists and main sums agree and consider the first unequal entry in the recovery order. Call a retained position bad if it is bad on either space. Their number $w$ is at most $2M$. At every other position the difference coefficient at the target degree is just the difference of two translated symbols. By the carry recursion in Section 4 of the affine tests note the outgoing carry there is zero. The incoming carry has magnitude at most $H$. Thus the absolute symbol difference is at most $H$ immediately after a bad position and zero elsewhere among the good positions. Only the bad positions and the single discarded position are unrestricted. The discarded position never enters the recursion.

In small characteristic an unrestricted position allows at most $B^2$ possible vector differences. At a good position with a possible incoming carry, the ordinary indices differ by at most $H$ because the skipped value only enlarges distances. A unit step in base $p$ changes a consecutive string of low digits by one modulo $p$, including the digit at which the carry stops. There are at most $u$ such vectors. A difference of at most $H$ steps therefore has at most $(2u+1)^H$ possibilities, including zero, independently of the common translation. This costs only a fixed power of $1+\log B$ for all the affected good positions together.

For large characteristic put $x_j=\langle L_j b/p\rangle$ for the coordinate difference $b$, also defining $x_m$ using the whole product. Then $n_j=D_jx_j-x_{j+1}$ is integral. At a good position with symbol difference at most $a_0$ we have
$$
 |x_j|<(a_0+1)/(D_j+1).
$$
Indeed two rounded quantities differ by at most $a_0$, and centering their difference can only decrease its absolute value. If consecutive positions in a block have equal symbols across the two spaces then $n_j=0$, by $D_j/(D_j+1)+1/(D_{j+1}+1)\le1$ and strictness. In a wholly equal block this forces $|x_0|<1/\prod_jD_j\le1/p$, hence $b=0$.

In any other block each unrestricted position allows $O(B^2)$ choices for its transition integer. A good position allows $O_k(1)$ choices since $a_0\le H$. Only the unrestricted positions, their possible carry successors, the immediate predecessors of those two sets within the block and the last position of the block need to be counted. All other transitions vanish. Every affected block contains an unrestricted position or a possible carry successor, so there are at most $2w+1$ such blocks. Once the transitions are fixed, $L_m x_0$ lies in a fixed interval of length one because $x_m$ does. As $L_m\ge p$, this leaves at most two possible coordinate differences.

Choosing the $w$ bad positions costs at most $B^w$. Their possible successors are then fixed. The discarded position has a fixed location. After summing over $w$ and adjoining negatives the resulting difference set has size
$$
 R\le C_k B^{6M+2}(1+\log B)^{C'_k}\le C''_k B^{6M+3}.
$$
This counts a single set of allowable differences before the translations are specified.

## 8. Compressing the auxiliary colors

We can also take the maximum color in Section 3 to be $O_k(R)$, using $R\ge1$ as before. If $p\le Z$, the first case of Section 3 already gives $c<pR\le ZR$ with the same powers for the coefficients. For $p>Z$ take all coefficients one. Let $s$ be least with $p^s>8Z^2R$, put $P_0=p^{s-1}$ and take $T=\lceil8Z^2R/P_0\rceil$. Sample $s$ linear functionals independently and uniformly from the whole dual over the prime field. Encode the first $s-1$ outputs as ordinary base-$p$ digits in $a(x)\in[0,P_0)$. With last functional $F$, use
$$
 c(x)=a(x)+P_0\left\lfloor T[F(x)]/p\right\rfloor ,
 \qquad 0\le c(x)<P_0T\le16Z^2R .
$$

For a fixed nonzero difference $v$ from the set, if its first $s-1$ outputs do not all vanish, the lowest nonzero digit gives a nonzero residue after division by its place value, even when summed over $j\le Z<p$ translations. If all those outputs vanish, each difference of low parts is exactly zero. Require $\operatorname{dist}(jF(v)/p,\mathbb Z)>Z/T$ for every $1\le j\le Z$ in this case. For each $v,j$ the probability of vanishing low outputs and failure of this condition is at most
$$
 P_0^{-1}(2Z/T+1/p).
$$
The union bound over at most $ZR$ choices is at most $1/4+1/(8Z)<1$. An admissible choice therefore exists. For the remaining high parts, the unrounded difference of the sums has absolute value greater than $Z$ before multiplication by $P_0$, whereas the rounding error is strictly less than $j$. This proves exactly the noncancellation property needed in Section 5. The prime selection in Section 4 now applies with $G=6M+3$ and proves the refinement. Neither the field threshold nor the multiplicative constant is uniform in $k$.

**A finite example.** Consider the color lemma alone on the additive group $\mathbb F_{101}^2$ with $Z=4$. Use the 18 differences $(0,\pm1),(0,\pm2)$ and $(\pm i,0)$ for $1\le i\le7$. Here $8Z^2R=2304$, so $P_0=101$ and $T=23$. Take the low digit to be the first coordinate and $F(x,y)=20y$. For $b=1,2$ the absolute least residues of $20jb$ are
$$
\begin{array}{c|rrrr}
 &j=1&j=2&j=3&j=4\\ \hline
 b=1&20&40&41&21\\
 b=2&40&21&19&42
\end{array}
$$
The minimum gives $23\cdot19>4\cdot101$. Negating a difference preserves the distances. The other 14 differences have nonzero low digit. Thus the specific label $[x]+101\lfloor23[20y]/101\rfloor$ has the claimed noncancellation for every choice of up to four translations. This verifies the color step in isolation. The asymptotic estimate does not assert that this field size meets all the thresholds above.
