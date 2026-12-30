# Binary rank tests and logarithmic support bounds for prime squares

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A328

**Results.** We give a binary matrix test for the rational independence of the nonprincipal $L(1,\chi)$ modulo $p^2$. Two finite calculations reach all odd primes $p\le9000$. For an auxiliary family of cyclotomic numbers we also prove that a rational relation has at least $(3/(2\log 3)-o(1))\log p$ nonzero coefficients, and that an odd-order multiplicative coset cannot give a zero sum. Logarithms are natural. Support need not be preserved when passing to the original character basis.

By [Kandhil and Rath, Theorems 3 and 5](https://arxiv.org/pdf/2212.00358#page=6), the nonprincipal even values are independent over the algebraic numbers and their rational span meets the span of the odd values only in zero. The even-character independence is due to [M. Ram Murty and V. Kumar Murty, Corollary 7](https://doi.org/10.1016/j.jnt.2011.04.003). The separation of the two spans is Theorem 5 of the cited survey. Thus $d(q)=d_-(q)+N-1$. Here $q\ge3$, $N=\varphi(q)/2$, and $d_-(q)$ and $d(q)$ denote the rational dimensions of the spans of $L(1,\chi)$ for odd and for all nonprincipal characters modulo $q$, respectively.

## Reduction to a family at the prime

Fix an odd prime $p$ and set $q=p^2$, $n=p-1$, $h=n/2$ and $\zeta_d=\exp(2\pi i/d)$. Fix a generator $g$ modulo $p$ and a character $\theta(g)=\zeta_n$. For units put

$$
 Q_p(a)=\frac{a^{p-1}-1}{p}\bmod p,\qquad
 W(a)=\zeta_p^{-Q_p(a)}.
$$

The quotient is additive on products, with $Q_p(1+p)=-1\bmod p$. Thus $W$ has order $p$ and $W(1+p)=\zeta_p$. All odd characters modulo $q$ are $\chi_j=\theta^j W^w$ for odd $j\bmod n$ and $0\le w<p$. The factors have coprime orders, and their products account for all characters.

For an odd character $\chi$ use

$$
 T_\chi=\frac{2q}{\pi i}L(1,\chi)
   =\sum_{a\in(\mathbb Z/q\mathbb Z)^\times}
                \chi(a)\frac{\zeta_q^a+1}{\zeta_q^a-1}.
$$

This follows by summing the symmetric cotangent partial fractions, using $\chi(-a)=-\chi(a)$. For any $s$ coprime to $qn$ and congruent to one modulo $pn$, raising $\zeta_{qn}$ to $s$ fixes the character values and takes $T_\chi$ to $\chi(s)^{-1}T_\chi$ by substitution. Such $s$ run through $1+p\mathbb Z$ modulo $p^2$ by the Chinese remainder theorem. Character orthogonality on that group splits every rational relation into separate relations for each $w$. This is the prime square instance of the argument in [companion note PC-ESP-01-A324](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A324/paper.md).

When $w=0$ the values agree with those at modulus $p$. The same automorphism argument at modulus $p$ allows all units there while fixing $\zeta_n$ since $(p,n)=1$. It separates the characters individually. Dirichlet's nonvanishing theorem gives independence of this block.

Fix $1\le w<p$ and let $a_0=p-w$. For a character $\psi$ put $B_d(\psi)=d^{-1}\sum_{b=1}^d b\psi(b)$. Summing over units $a+pk$ with $1\le a<p$ and $0\le k<p$ gives

$$
 \chi_j(a+pk)=\chi_j(a)\zeta_p^{wk/a},\qquad
 \tau(\chi_j)=\sum_{b=1}^q\chi_j(b)\zeta_q^b
        =p\theta(a_0)^jW(a_0)^w\zeta_q^{a_0}.
$$

The inner sum over $k$ survives only when $1+w/a=0\bmod p$. The analogous sum with $\zeta_q^{bt}$ is $\overline{\chi_j}(t)\tau(\chi_j)$ by substitution for units $t$, and is zero by the inner sum if $p\mid t$. For $z^q=1$ with $z\ne1$, $\sum_{t=1}^q t z^t=qz/(z-1)$. Hence $T_{\chi_j}=2\tau(\chi_j)B_q(\overline{\chi_j})$, using the zero character sum. Divide out the common nonzero factor to obtain columns

$$
 V_j=\theta(a_0)^j B_q(\overline{\chi_j})
     =\sum_{a=1}^{p-1}\theta(a_0/a)^j F_a(w),\qquad
 F_a(w)=\frac{\zeta_p^{wQ_p(a)}}{\zeta_p^{-w/a}-1}.
$$

The last step uses $\sum_{k=0}^{p-1}kz^k=p/(z-1)$ for nontrivial $p$th roots. All divisions in the exponents are modulo $p$.

The identity $Q_p(p-a)=Q_p(a)+1/a\bmod p$ gives $F_{p-a}(w)=-F_a(w)$. Thus $V_j=2\sum_{a=1}^h\theta(a_0/a)^j F_a(w)$. As $j$ runs through the odd exponents, the transformation is invertible over $\mathbb Q(\zeta_n)$ by the Vandermonde determinant on the distinct nodes $\theta(a_0/a)^2$. The fields $\mathbb Q(\zeta_n)$ and $\mathbb Q(\zeta_p)$ are linearly disjoint by the degree formula for coprime conductors. The lists of $F_a(w)$ for nonzero $w$ are conjugate. Consequently rational independence of $F_1(1),\ldots,F_h(1)$ suffices for rational independence of all odd values at $p^2$. The parity theorem then covers all nonprincipal characters. This is a sufficient condition and need not be necessary.

## A binary rank criterion

Write $\zeta=\zeta_p$, $F_a=F_a(1)$ and let $D_a$ indicate the subset

$$
 S_a=\{Q_p(a)+i/a:1\le i\le a\}\subset\mathbb F_p.
$$

The geometric sum with ratio $\zeta^{1/a}$ gives

$$
            (\zeta-1)F_a=-\sum_{t=0}^{p-1}D_a(t)\zeta^t .
$$

A polynomial of degree at most $p-1$ over $\mathbb Q$ vanishing at $\zeta$ is a constant multiple of $1+X+\cdots+X^{p-1}$. Thus rational independence of the $F_a$ for $1\le a\le h$ is equivalent to full rational column rank of the matrix $[\mathbf 1,D_1,\ldots,D_h]$. Full column rank modulo two on any subset of rows suffices because it gives an odd minor. A failure modulo two would be inconclusive.

## Conjugates and cycle weights

For any subset $I\subseteq\{1,\ldots,h\}$ of size $k$ we may replace $Q_p(b)$ in the numerator by an arbitrary integer $e_b$ for each $b\in I$. Take the conjugate under $\zeta\mapsto\zeta^a$ as row $a$ for $a\in I$ and divide each row by its diagonal entry. The resulting complex matrix has diagonal one. Let $T$ be the absolute values off the diagonal and zero on the diagonal. With $[x]_p$ denoting the least nonnegative residue,

$$
 T_{ab}=w(r_{ab}),\qquad w(r)=\frac{\sin(\pi/p)}{\sin(\pi r/p)},\qquad
 r_{ab}=\min\{[a/b]_p,[-a/b]_p\}\ge2\quad(a\ne b).
$$

For a simple directed cycle of length at least two, counted up to rotation, let $P$ be the product of its ratios $r_{ab}$ and let its weight be the product of the corresponding entries of $T$. Since $P>1$ and $P\equiv\pm1\bmod p$, we have $P\ge p-1$.

Put $m=p/2$ and suppose $p\ge5$. With $\gamma=\log(\pi/2)/\log m$ and $s=1-\gamma$ the weight is at most $P^{-s}$. In fact $\log(r w(r))$ is convex as a function of $\log r$ on $1\le r\le m$. Its derivative there is $1-x\cot x$ for $x=\pi r/p$, increasing since $\sin x\cos x<x$. The endpoint values are zero and $\log(m\sin(\pi/p))\le\log(\pi/2)$. Interpolation gives $w(r)\le r^{-s}$.

**Two cycles on one vertex set.** Write $D=(p-1)^{-s}$. Each cycle weighs at most $D$. Two distinct cycles on the same set of $d$ vertices have product of weights at most $D^3$. Indeed choose an edge $v\to w$ of the second which is absent in the first. Combine it with the path from $w$ to $v$ on the first. This removes a cycle of length at most $d-1$ from the directed multiset union. The remaining directed multigraph is balanced at every vertex and has more than $d$ edges. It decomposes into simple cycles by successively following edges to a repeated vertex and removing that cycle. At least two cycles are required. Hence at most one cycle on a given support can weigh more than $D^{3/2}$.

**Short products.** Fix a start $a$ on a given support. On a segment with product less than $m$ every partial product from the start of that segment to a vertex $b$ is exactly the least positive signed representative of the corresponding quotient. These integers strictly increase, so the start and the set of visited vertices determine their order. The same reasoning backwards uses the products from the vertices to the end of the segment.

If $P<m^2$, assign vertices other than $a$ to the initial segment when the product from $a$ is less than $m$, and to the final segment otherwise. In the latter case the product back to $a$ is less than $m$. Both orders are determined. There are at most $2^{d-1}$ such cycles on this support.

## A logarithmic lower bound for support

For every fixed $c<3/(2\log3)$ and all sufficiently large $p$, the total cycle weight tends to zero uniformly for $1\le k\le c\log p$. This assertion is independent of the numerator phases.

Indeed put $R_0=m^{-s}=\pi/p$. For $P<m^2$ the total, summed over all supports, is bounded by

$$
                2^k D+3^k D^{3/2}.
$$

At most one cycle per support exceeds $D^{3/2}$, and even that one weighs at most $D$, and the remaining count is bounded by summing $2^{d-1}$ over supports. Both terms tend to zero since $D=O(1/p)$ and $3\log2<2\log3$.

For $t\ge2$ consider $m^t\le P<m^{t+1}$. Start at a prescribed vertex of each cycle, say its least. Multiply ratios in order from that starting point. Each time the running product reaches or exceeds $m$, mark the arriving vertex and restart with product one. There are $j\le t$ marks, including the return vertex if the closing step is marked. The ordered start and marked arrivals have at most $k^{j+1}$ possibilities. Every other vertex is absent or belongs to one of $j+1$ segments. The order within each segment before its marked arrival is determined by increasing partial products, all below $m$. The closing edge, if unmarked, has known endpoint. Hence an upper bound for the number in this range is $(t+1)k^{t+1}(t+2)^k$. This overcounts incomplete descriptions harmlessly.

Each weight is at most $R_0^t$. Since $t+2\le 2^t$ for $t\ge2$, the sum over these ranges is at most

$$
                 k\sum_{t\ge2}(t+1)(k\,2^k\pi/p)^t=o(1),
$$

as $c\log2<1$. This proves the estimate. An elementary alternative for small fixed $k$ is to bound a nonidentity permutation term by $(\pi/2)^k/(p-1)$ using one cycle and $w(r)\le\pi/(2r)$. Thus $(k!-1)(\pi/2)^k<p-1$ also suffices by direct expansion. The logarithmic bound avoids the factorial loss.

## Why the sum of cycle weights suffices

Let $W(S)$ be the total weight of simple cycles in $S\subseteq I$ and $H(S)=\det(I_S-T_S)$, where $I_S$ denotes the identity. Put $H(\varnothing)=1$. A permutation expansion at $v\in S$ gives

$$
 H(S)=H(S\setminus\{v\})-
        \sum_{v\in C,\ V(C)\subseteq S} w(C)H(S\setminus V(C)).
$$

Here $w(C)$ denotes the cycle weight. Each nontrivial cycle contributes a minus sign after combining its permutation sign with those of its entries. If $W(I)<1$, induction gives $1-W(S)\le H(S)\le1$. For the upper bound subtract nonnegative quantities, and for the lower bound replace the determinants in the sum by one.

Thus all principal minors of the identity minus $T$ are positive. Its inverse is entrywise nonnegative. Indeed elimination at any positive diagonal pivot leaves nonpositive off-diagonal entries and positive principal minors by the Schur complement determinant identity. A nonnegative right side remains nonnegative, and back substitution preserves that property. A null vector $z$ of the normalized conjugate matrix would satisfy $|z|\le T|z|$ entrywise, forcing $z=0$. Every rational relation gives a null vector because it survives conjugation and row scaling.

The quantitative argument in [companion note PC-ESP-01-A329](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A329/paper.md) uses the same method for a uniform eleven-column conclusion. Neither argument places this support restriction directly on relations among the $L$-values.

## No single coset of odd order

Let $H\subseteq\mathbb F_p^\times$ be a subgroup of odd order $d>1$ and let $A=cH$ with representatives in $1,\ldots,p-1$. We claim $\sum_{a\in A}F_a\ne0$. Since $-1\notin H$, this also excludes a signed relation on folding into the first half of the representatives.

Put $K_a(t)=[a(Q_p(a)-t)]_p$ and $b_a(t)=a+pK_a(t)$. The weighted geometric sum used above gives

$$
        pF_a=\sum_{t=0}^{p-1}K_a(t)\zeta^t,\qquad
        b_a(t)\equiv a^p(1-pt)\pmod {p^2}.
$$

If the sum vanished, $\sum_{a\in A} b_a(t)$ would be constant by the cyclotomic polynomial. The lift $a\mapsto a^p\bmod p^2$ is multiplicative and independent of the representative by the binomial theorem. Multiplication by $u^p$ for $1\ne u\in H$ permutes the lifted coset, and $u^p-1$ is a unit modulo $p^2$. Thus $\sum_{a\in A}a^p\equiv0\bmod p^2$ and the constant is divisible by $p^2$.

Write $\sum_{a\in A}a=lp$ with $1\le l<d$, using the reduction of the same congruence modulo $p$. Each $K_a(t)$ runs through all residues, so averaging gives $lp+dp(p-1)/2$ for the constant. Hence $p\mid 2l-d$, impossible since this is an odd integer of magnitude below $p$.

## A conditional consequence for partitions

The condition $D_a(t)=1$ is equivalent to $1\le [a(t-Q_p(a))]_p\le a$. Its periodic extension to the integers has support

$$
           \{1+Q_p(a)+\lfloor jp/a\rfloor:j\in\mathbb Z\},
$$

since $jp<av\le jp+a$ has the unique integer solution $v=1+\lfloor jp/a\rfloor$. Compare [Graham and O'Bryant on rational Beatty sets](https://arxiv.org/pdf/math/0407306#page=3). We have $D_{p-a}=1-D_a$ by the quotient identity. In any nonzero rational relation, clear denominators and replace negatively weighted columns by their complements. This gives a constant covering with positive integer multiplicities. Only one of each opposite pair occurs.

Assuming the density classification in [Tan and Zhang, Theorem 1.1](https://arxiv.org/pdf/2609.01570v2#page=2), this covering cannot have multiplicity one. Such a partition would have no repetitions. One class cannot fill the period and two would have complementary densities. For $b\ge3$ classes the cited result gives the reduced densities $2^j/(2^b-1)$ for $0\le j<b$. Consequently $p=2^b-1$, which forces $b$ to be an odd prime by factorization. The numerators form the order-$b$ subgroup generated by $2$. Their indicators would sum to one, giving a zero coset sum by the geometric identity. This contradicts the preceding argument. This application uses a preprint as an external input. The rank tests and all preceding estimates are independent of it. Coverings with higher multiplicity have not been excluded.

## Finite calculation and reproduction

For every odd prime $p\le9000$ we used the first $\min(p,h+33)$ rows of the binary matrix, beginning at zero. All 1116 cases have full column rank with no extra rows. The total of the column counts including the constants is 2337452. The largest prime is 8999. The calculation uses the specified Fermat quotients.

Run the following in the code directory.

```
node 163-verify.cjs 9000 --csv
node rank-alternate.cjs
node 163-audit.cjs --all
```

The first command writes a CSV table to standard output and a summary to standard error. It computes quotients by powering modulo $p^2$ and sets the bits in the progressions $S_a$. Products are less than $9000^4<2^{53}$. The elimination treats columns as packed vectors and caches combinations of pivots in blocks of eight bits. Each new pivot invalidates the cache. Every nonzero remainder gives a distinct leading coordinate.

The second program uses a sieve and arbitrary precision modular powers. It constructs coordinate rows independently by $1\le [a(t-Q_p(a))]_p\le a$. It reduces a row by the stored pivot at its least set bit until zero or a new pivot, without a combination table. It requires all 1116 ranks to be full. The last command performs a separate check of the shorter table through 5000 by ordinary column-by-column elimination with exact integer powers. It checks 668 primes and 774401 columns. Without the final option that program samples the ranks. The longer and shorter tables agree on their common rows.

The largest tested square is $8999^2=80982001$. This range concerns squares of primes only. It is not an interval of consecutive moduli. See [companion note PC-ESP-01-A327](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A327/paper.md) for separate algebraic classes of prime squares.
