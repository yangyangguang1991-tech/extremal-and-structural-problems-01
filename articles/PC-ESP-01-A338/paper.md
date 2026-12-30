# A bound for the modulus from a longest doubling path

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A338

**Abstract.** A long path of successive doubles restricts the modulus in two ways. It supplies an interval of subset sums, and its contribution to suitable rows admits a geometric estimate. We combine these observations with ordinary divisibility to bound the modulus in terms of the number of vertices outside the path.

## Assumptions

Use $|u|_q$ for the least absolute residue, taken nonnegative. Let $X$ consist of $n\ge3$ distinct units modulo $q$ up to sign, represented in $(0,q/2)$, so $q\ge7$. Division inside residue signs uses a modular inverse. Assume

$$
 S_x=\sum_{y\in X\setminus\{x\}}w_q(|y/x|_q)\ge1,\qquad
 w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)} .
$$

This system is motivated by [Graham and O'Bryant, Lemma 4.5 and Conjecture 5.2](https://arxiv.org/pdf/math/0407306#page=19). The authors use Fourier analysis to obtain the row inequalities. In their acknowledgments, they credit Greg Martin with the main idea of Lemma 4.5. The present arguments concern specified variants of the row problem. An admissible row system alone does not supply phases for a covering.

For $1\le r\le q/2$ we use

$$
 w_q(r)\le\frac{3q^2}{r(3q^2-5r^2)}\le\frac1r+\frac{3r}{q^2}\le\frac1r+\frac3{2q}.
$$

Indeed $\sin t\ge t-t^3/6$, $\pi^2<10$ and $(1+3v)(1-5v/3)\ge1$ for $0\le v\le1/4$. Scaling all vertices by a unit preserves the inequalities.

Suppose that either $X$ or the set of inverse classes admits a signing with no nonempty proper subset summing to zero modulo $q$. The full sum may vanish. Retain edges $x\to|2x|_q$ with both ends in $X$ and assume there is no directed cycle. Choose a longest path with $b$ vertices and put $k=n-b$. Scale its final vertex to $x_0=1$ and sort the other $k$ vertices outside the path as $x_1<\cdots<x_k$. Scan these from the left. Pair consecutive points whenever the first does not divide the second as an integer, skipping both after each pairing. Write $h$ for the number of pairs.

**Theorem.** We have

$$
 q<497\cdot4^{k-2h}(35/4)^h\le497\cdot4^k.
$$

Consequently $b\le10$ if $k=0$. For $k\ge1$,

$$
 b<10+2k-h\log_2(64/35).
$$

In particular $k\ge\lceil(n-9)/3\rceil$ for $n\ge11$. Both signing hypotheses give the same bounds.

## Two uses of the path

In the set on which the signing is given, a separate unit scaling gives signed powers $1,2,\ldots,2^{b-1}$, reversing the order for inverses. Denote the total positive magnitude by $A$ and the total negative magnitude by $B$. Flipping the membership of negative terms shows that subset sums traverse the integers from $-B$ to $A$ once each. When $k\ge1$, only zero can be a multiple of $q$, so $2^b\le2q-1$, hence $2^b\le2q-2$ by parity. If $k=0$ at most two multiples occur. An interval containing zero and at most one other multiple has at most $3q-1$ integers, giving $2^b\le3q-1$.

Return to the original path with endpoint one. Write its vertices in reverse order as $p_0=1,\ldots,p_{b-1}$. For $x=x_i$ put $r_j=|p_j/x|_q$, omitting $j=0$ when $x=1$. Every $r_j\ge3$. The endpoint has no successor and a vertex outside cannot double into the path, since it would either lengthen the path or duplicate a predecessor. When $q$ is even there are no such edges. In particular

$$
 2^j x r_j\equiv\pm1\pmod q,\qquad 2^j x r_j\ge q-1.
$$

For any integer $\ell\ge0$ consider the first $\ell$ available terms in decreasing order of $j$, taking all if fewer are present. They follow $r\mapsto |2r|_q$. If $s$ terms in this part remain including the current one, and $r<q/2^s$, the rest of this part doubles without reduction. Its reciprocal sum is below $2/r\le2/3$. Before the first such event the reciprocals sum to less than $2^{\ell+1}/q$. Bound the tail using the preceding product inequality and sum a geometric series. This gives

$$
 \sum_j1/r_j\le2/3+2^{\ell+1}/q+2^{b-\ell}x/(q-1).
$$

For $k\ge1$ take $\ell$ nearest to $\log_2\sqrt{qx}$. With $s=2^\ell/\sqrt{qx}$ the last two terms are at most $(2s+2/s)\sqrt{x/q}\le3\sqrt2\sqrt{x/q}$ by the subset bound and $1/\sqrt2\le s\le\sqrt2$. For $k=0$ round up and use $2^b\le4(q-1)$. Now $1\le s<2$ and the coefficient is at most $2s+4/s\le6$.

## The contribution of a divisibility chain

In row $x$ take a strictly increasing chain of smaller representatives $y$ in which each divides the next. Write $r=|y/x|_q$, $rx=mq\pm y$. Then $m\ge1$ and $\kappa_y=|yq^{-1}|_x$ lies between one and $m$. Before the first point with $\kappa_y<y/2$,

$$
 q/(rx)\le q/(mq-y)\le2q/((q-2)y).
$$

These terms sum to less than $4q/(q-2)$ by doubling. From the first such point $y$ onward, every $z=ay$ in the chain has $\kappa_z=a\kappa_y$ because $a\kappa_y<z/2<x/2$. These values at least double. Since $q/(rx)\le2/\kappa_y$, the second sum is below four. The total is below ten for $q\ge7$ and below $8.01$ for $q\ge1988$.

Every failure of adjacent divisibility was either selected or immediately followed a selected edge. Thus any prefix of the outside vertices splits into at most $2h+1$ such chains.

## Backward estimate

Suppose the asserted strict inequality fails. We first have $n-1\le\sqrt q/2$. For $k=0$, use $q\ge497$ and $n-1<\log_2(3q/2)$, which is less than ten at 497 and grows more slowly than the square root in relative terms. For $k\ge1$, $q\ge1988$ and $q\ge497( \sqrt{35}/2)^k$. This last quantity is at least $36k^2$ by direct inspection at one and two and comparison of consecutive ratios thereafter. Thus $k\le\sqrt q/6$ and $b-1\le\log_2 q\le\sqrt q/3$. The logarithm divided by the square root is decreasing here.

The error in using reciprocal weights for the whole row is at most $3/(4\sqrt q)$. For $k=0$ the endpoint inequality now gives $1\le2/3+(6+3/4)/\sqrt q$, forcing $q\le(81/4)^2<497$. For $k\ge1$ put $V_i=q/x_i$. Multiply row $i$ by $V_i$. The path terms and the entire error contribute at most

$$
 \tfrac23 V_i+(3\sqrt2+3/4)\sqrt{V_i}<\tfrac23 V_i+5\sqrt{V_i}.
$$

The smaller outside vertices contribute at most $8.01(2h+1)$. Each larger vertex $x_j$ contributes at most $V_j$ since $rx_i\ge x_j$. For the first point of a pair the second contributes less than two since $rx_i\ge q-x_{i+1}>q/2$.

Partition the outside list into the selected pairs and the remaining singletons. Let $T$ be the sum of the $V_j$ strictly after a block. Write $E=16.02h+10.01$ and $Z=\sqrt{T+E+75/4}$. Each member of the block satisfies

$$
 V_i\le3T+15\sqrt{V_i}+3E,\qquad
 \sqrt{V_i}\le\sqrt3\,Z+15/2.
$$

After adding the $r$ members to the tail, with $r=1$ or $2$, the Euclidean triangle inequality yields

$$
 Z'\le\sqrt{1+3r}\,Z+(15/2)\sqrt r,\qquad
 Z'+15/2\le\sqrt{1+3r}\,(Z+15/2),
$$

since $1+\sqrt r\le\sqrt{1+3r}$. Start at the empty tail and finish by applying the singleton estimate at $x_0$. Hence

$$
 q\le3\cdot4^{k-2h}7^h(\sqrt{16.02h+28.76}+7.5)^2.
$$

At $h=0$ the squared bracket times three is below 497 since $\sqrt{28.76}<5.37$. Its unsquared consecutive ratio decreases by concavity and is at most $(6.70+7.5)/(5.36+7.5)<10/9$. Now $7(10/9)^2<35/4$, a contradiction. The two bounds for $2^b$ give the stated consequences.

## Numerical checks

Run these commands in the code directory.

```
node 170-chain.cjs
python -B chain-constants.py
```

The first program checks 233702 path and row combinations, 1774211 split inequalities and 39792 rows of a divisibility-chain dynamic program for $7\le q\le511$. It uses the coarse constant ten and also tests a weaker overall constant 512. The second checks the rational comparisons for the improved constants and the density estimates in [companion note PC-ESP-01-A340](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A340/paper.md). Neither sample enumeration is needed for the theorem.
