# Independence of eleven columns in the auxiliary matrix for prime squares

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A329

Let $p$ be an odd prime, $h=(p-1)/2$ and $\zeta_p=\exp(2\pi i/p)$. For $1\le a<p$ write

$$
 Q_p(a)=\frac{a^{p-1}-1}p\bmod p,\qquad
 F_a(1)=\frac{\zeta_p^{Q_p(a)}}{\zeta_p^{-1/a}-1},
$$

where the exponent arithmetic uses $\mathbb F_p$.

**Theorem.** Every subset of at most eleven members of $F_1(1),\ldots,F_h(1)$ is linearly independent over $\mathbb Q$. For $p>9000$ the numerator exponents can be chosen arbitrarily. For smaller primes the specified exponents are essential to the finite test.

The connection with the question of [Baker discussed by Kandhil and Rath](https://arxiv.org/pdf/2212.00358#page=6) is given in [companion note PC-ESP-01-A328](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A328/paper.md). The change to a character basis can alter support, so the theorem does not assert independence of eleven individual values of Dirichlet functions.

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

## Counting a third segment

For $P<m^3$, use the same initial segment and take all remaining vertices whose product back to $a$ is less than $m$ as a final segment. The vertices between them, if present, form a middle segment. Its first vertex has prefix product at least $m$ and its last vertex has suffix product at least $m$. Thus the internal product from first to last is less than $m$. The order is determined upon specifying the first middle vertex and the assignment of every other vertex to one of the three segments. With empty middle there are at most $2^{d-1}$ choices. Otherwise there are at most $(d-1)3^{d-2}$ choices.

## An explicit budget for eleven vertices

Assume $p>9000$. Since $(11/7)^{500}<4500^{27}$, we have $s>473/500$. We use the following rational upper bounds.

$$
 D<D_0=\frac{182}{10^6},\qquad
 D^{3/2}<E_0=\frac{246}{10^8},\qquad
 m^{-s}<R_0=\frac{351}{10^6}.
$$

These follow by taking integer powers, using $p-1\ge9000$ and $m>4500$. On a given support of size $d$ put

$$
 a_d=(d-1)!,\quad b_d=\min(a_d,2^{d-1}),\quad
 c_d=\min(a_d,2^{d-1}+(d-1)3^{d-2}).
$$

In decreasing order of weight, every cycle after the first has weight at most $E_0$. After position $b_d$ the weights are at most $R_0^2$, because any larger weight would require $P<m^2$. After $c_d$ the bound is $R_0^3$ by the third segment count. Consequently the sum on at most eleven vertices is bounded by

$$
\begin{aligned}
 &\sum_{d=2}^{11}\binom{11}{d}
  \big[D_0+(b_d-1)E_0+(c_d-b_d)R_0^2+(a_d-c_d)R_0^3\big]\\
 &\hspace{10mm}=\frac{187199131914335189}{200000000000000000}<\frac{94}{100}.
\end{aligned}
$$

The counts can only decrease on smaller sets. An additional range for arbitrary numerator exponents is available. If $p>5000$, use $s>47/50$ and repeat the same sum on ten vertices with $(D_0,E_0,R_0)=(334/10^6,611/10^8,640/10^6)$. The result is below $74/100$. Thus arbitrary numerator exponents are allowed for ten columns in this range.

Run the exact rational check from the code directory.

```
python -B cycle-mass.py
```

## Why the sum of cycle weights suffices

Let $W(S)$ be the total weight of simple cycles in $S\subseteq I$ and $H(S)=\det(I_S-T_S)$, where $I_S$ denotes the identity. Put $H(\varnothing)=1$. A permutation expansion at $v\in S$ gives

$$
 H(S)=H(S\setminus\{v\})-
        \sum_{v\in C,\ V(C)\subseteq S} w(C)H(S\setminus V(C)).
$$

Here $w(C)$ denotes the cycle weight. Each nontrivial cycle contributes a minus sign after combining its permutation sign with those of its entries. If $W(I)<1$, induction gives $1-W(S)\le H(S)\le1$. For the upper bound subtract nonnegative quantities, and for the lower bound replace the determinants in the sum by one.

Thus all principal minors of the identity minus $T$ are positive. Its inverse is entrywise nonnegative. Indeed elimination at any positive diagonal pivot leaves nonpositive off-diagonal entries and positive principal minors by the Schur complement determinant identity. A nonnegative right side remains nonnegative, and back substitution preserves that property. A null vector $z$ of the normalized conjugate matrix would satisfy $|z|\le T|z|$ entrywise, forcing $z=0$. Every rational relation gives a null vector because it survives conjugation and row scaling.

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
