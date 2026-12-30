# Grouping reduced fractions in the bounded-budget problem

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W352 · First edition

For fixed row and cost parameters the estimate in A353 applies to each positive exponent. An explicit family rules out a general inverse-cutoff bound for the reciprocal sine tail.

## Scope of the combined argument

One admissible scaling bounds the minimum over all unit scalings. The identity suffices when the sum of positive representatives is below the modulus. The uniform estimate fixes the row and cost parameters before increasing the modulus. An ineffective step in the cycle argument leaves the starting modulus unspecified.

## Articles and computations

The notation and programs in the main text follow A352. Each article below links to its complete argument, sources and reproduction instructions.

- [A352 · Doubling cycles with bounded total denominator exponent and Conjecture 5.1](../../articles/PC-ESP-01-A352/README.md) · [Full text](../../articles/PC-ESP-01-A352/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A352/code/README.md)
- [A353 · Grouping congruence ratios and a uniform tail estimate](../../articles/PC-ESP-01-A353/README.md) · [Full text](../../articles/PC-ESP-01-A353/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A353/code/README.md)

## Main text

**Abstract.** For any fixed $b>0$ and all sufficiently large moduli, cancellation at a primitive root forces a nonempty zero sum of denominator exponents if $\min_{(t,q)=1}\sum_i|tu_i|_q\le bq$. In particular the positive exponents must sum to at least the modulus even without a prior budget. We prove a stronger stability statement for the absolute values of conjugate terms. The proof here uses a theorem of Corvaja and Zannier. An elementary quantitative argument appears in [companion note PC-ESP-01-A361](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A361/paper.md).

## Two questions on cancellation

Let $q\ge2$, $1\le u_1<\cdots<u_n<q$, $(u_i,q)=1$ and $v_i\in\mathbb Z$. For $\zeta=e^{2\pi i/q}$ consider the implication

$$
 \sum_{i=1}^n\frac{\zeta^{v_i}}{1-\zeta^{u_i}}=0
 \quad\Longrightarrow\quad
 \sum_{j\in J}u_j\equiv0\pmod q\quad\text{for some nonempty }J.
$$

The full set is allowed. For sufficiently large moduli the bounded-cost case implies [Graham and O'Bryant, Conjecture 5.1](https://arxiv.org/pdf/math/0407306#page=22) in that range. If the total were below $q$, the identity scaling would give a budget of one, but no nonempty subset could reach $q$. Under the zero-sum prohibition in [their Conjecture 6.1](https://arxiv.org/pdf/math/0407306#page=23) it precludes the antecedent. We use the stronger implication as our target.

There are examples with $\sum u_i=q$ for each $n\ge2$. Take $q=2^n-1$, $u_i=2^{i-1}$, $v_i\equiv u_i/2\bmod q$ by modular division. The identity $w/(1-w^2)=1/(1-w)-1/(1-w^2)$ with $w=\zeta^{v_i}$ telescopes since doubling permutes these exponents. This construction does not classify equality.

One term cannot cancel. Two cancelling terms have equal denominator magnitudes, so distinct exponents must be complementary. Any complementary pair suffices for the conclusion. Otherwise the exponents give distinct unit classes up to sign, $X=\{|u_i|_q\}$, and a counterexample requires $n\ge3$. Applying the cyclotomic automorphism $\zeta\mapsto\zeta^{u_i^{-1}}$ and the triangle inequality gives the row system used below.

**Row theorem.** Increasing $b$ to an integer if necessary, fix $b\ge1$. For sufficiently large $q$, $\sum A\le bq$ and $\min S_x\ge1-2^{-58b-9}/3$ force an odd modulus and at least one complete doubling cycle. The grouping argument is also given in [companion note PC-ESP-01-A353](../../articles/PC-ESP-01-A353/paper.md).

## Rows indexed by denominators

Let $A$ be a nonempty set of distinct unit classes modulo $q$ up to sign. Represent them by $1\le x<q/2$ and write $|u|_q$ for the nonnegative distance of $u$ to $q\mathbb Z$. With modular division set

$$
 r_{xy}=|y/x|_q,\qquad w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\qquad
 S_x=\sum_{y\ne x}w_q(r_{xy}),\qquad H_x=\sum_{y\ne x}1/r_{xy}.
$$

All sums are over $A$ unless indicated otherwise. Within a row the labels $r_{xy}$ are distinct. The row index is the denominator of the modular ratio. Inverting all vertices transposes the matrix but need not preserve the sum of representatives. In particular the subcritical result of [Tan and Zhang, Theorem 4.2](https://arxiv.org/pdf/2609.01570v2#page=10) concerns the opposite orientation with an additional size condition. In their acknowledgments, Graham and O'Bryant credit Greg Martin with the main idea of Lemma 4.5. For the Fourier method and its application to coverings, see [Graham and O'Bryant, Lemma 4.5](https://arxiv.org/pdf/math/0407306#page=19).

## Comparing the two weights

For $1\le r\le q/2$ one has

$$
 \frac1r\le w_q(r)\le\frac1r+\frac{5r}{2q^2}\le\frac1r+\frac5{4q}.
$$

The first bound follows from $|\sin(rt)|\le r|\sin t|$ for integral $r$. Put $v=(r/q)^2$, $t=\pi r/q$. The alternating series gives $\sin t/t\ge1-t^2/6+t^4/130$ since $1/120-(\pi/2)^2/5040>1/130$. Using $\pi^2<10$ and $\pi^4>90$, this is at least $1-5v/3+9v^2/13$. Multiplication by $1+5v/2$ gives an excess of $v(65-271v+135v^2)/78$, nonnegative up to $v=1/4$ by direct substitution and monotonicity of the quadratic. Thus $\sum A\le bq$ implies $|A|\le\sqrt{2bq}$ and $S_x-H_x\le 2\sqrt{b/q}$. We also use $w_q(r)\le\pi/(2r)<2/r$ by concavity.

## Fractions attached to a row

Assume $\sum A\le Bq$ with $B>0$. Fix $x$ and include $y=x$ for this count. Set $r=r_{xy}$ and let $k$ be the unique nonnegative integer with $|rx-kq|=y$. Reduce $k/r=h/d$ to lowest terms. Then

$$
 r=ld,\quad k=lh,\qquad a=|dx-hq|>0,\quad y=la.
$$

The class $h=0$ consists of ordinary multiples, including $r=1$. Otherwise $d>q/(2x)$. In a group with given reduced fraction the multipliers $l$ are distinct. Summing $a$ once per group costs at most $Bq$.

For $D\le d<2D$, $D\ge1$, at most $B\sqrt D$ groups have $a\ge q/\sqrt D$. The remaining fractions lie within $D^{-3/2}$ of $x/q$, separated by at least $1/(4D^2)$. There are at most $1+8\sqrt D$ of these. Summing over successive doublings gives, for $\sigma>1/2$,

$$
 \sum_{\text{groups with }d\ge D}d^{-\sigma}
 \le C_\sigma D^{1/2-\sigma},\qquad
 C_\sigma=(B+9)/(1-2^{1/2-\sigma}).
$$

## Removing the dependence on the number of terms

Suppose $\min S_x\ge\theta$ with $0<\theta\le1$. Let $F=\max_{a\ge1}\sum_{l:\,la\in A}1/l$, where $a$ is integral. The nonordinary terms in $S_x$ contribute at most $2FC_1\sqrt{2x/q}$. Thus if

$$
 \delta=\theta^2/(32C_1^2F^2),\qquad T=\{x\in A:x\ge\delta q\},\qquad
 M_0=\lceil B/\delta\rceil ,
$$

then $|T|\le M_0$ and every $x\notin T$ needs more than $\theta/2$ from ordinary strict multiples.

Write $\rho_P(z)$ for the integer left on removing all prime powers at primes up to $P$, and $E(P)=\prod_{p\le P}(1-1/p)^{-1}$. This is the sum of reciprocals of integers supported on those primes. For $P\ge2$ take $s=1+1/\log P$. Then $\log E(P)\le2\sum_{p\le P}1/p\le2e\log\zeta(s)$ and $\zeta(s)\le1+\log P$, by the Euler product and the integral test. In particular $E(P)\le(1+\log P)^6$.

Choose $P=\lceil K(1+F)^4\rceil$ with $K$ sufficiently large in terms of $B,\theta$ so $2M_0 E(P)/P<\theta/2$ uniformly in $F\ge1$. Indeed the ratio is bounded by a constant times

$$
 \frac{(1+\log(2K)+4\log(1+F))^6}{K(1+F)^2}.
$$

Separating the two logarithms by $(u+v)^6\le32(u^6+v^6)$ proves the uniform assertion. If $\rho_P(A)\ne\rho_P(T)$, take the largest $x$ with $\rho_P(x)\notin\rho_P(T)$. Every strict multiple $rx\in A$ has $\rho_P(rx)\in\rho_P(T)$. Hence the integers $\rho_P(r)=\rho_P(rx)/\rho_P(x)$ take at most $M_0$ values, each greater than $P$. Their total sine contribution is at most $2M_0E(P)/P$, impossible.

For any $a$, the same counting gives at most $M_0$ values of $\rho_P(l)$ when $la\in A$, this time allowing one. The harmonic sum over these distinct integers gives

$$
 F\le E(P)(1+\log M_0)\ll_{B,\theta}(1+\log(1+F))^7.
$$

This bounds $F$, hence $P,M_0$, in terms of $B,\theta$ alone. Increasing $P$ can only decrease the number of remaining parts. We may therefore fix $P,M$ uniformly with $|\rho_P(A)|\le M$. Counting the exponents of primes at most $P$ gives $|A|\le M(1+\log_2q)^{\pi(P)}$, with $\pi(P)$ the prime count.

## The uniform estimate

For $1/2<\sigma<1$, the sum of $l^{-\sigma}$ over all $la\in A$ is bounded by $M\prod_{p\le P}(1-p^{-\sigma})^{-1}$. Apply this in each fraction group and use $D=1$. With $C$ equal to this bound times $C_\sigma$,

$$
 \sum_{y\in A} r_{xy}^{-\sigma}\le C,\qquad
 \sum_{r_{xy}>R}w_q(r_{xy})\le 2C R^{\sigma-1}\qquad(R\ge1).
$$

In particular the truncation for a fixed error is independent of both the modulus and the number of terms. The dependence on a positive lower bound for every row is essential to this proof.

## A graph on small ratios

Fix an integer $b\ge1$ and assume $\sum A\le bq$. Put

$$
 W=32b+1,\quad I=51b+2,\quad J=4b+1,\quad L=58b+6,\qquad \epsilon=2^{-L-3}.
$$

For a cutoff $R$ retain the directed edges $x\to y$, $x\ne y$, with label $r_{xy}\le R$. We shall use two conditions on this graph.

1. In every row the sum of reciprocals of retained labels is at least $1-\epsilon$.
2. All simple directed cycle products are powers of a common integer $P_*>1$.

The first condition guarantees positive outdegree at every vertex, hence a cycle. Every closed walk decomposes into simple cycles, so the second condition extends to nonempty closed walks.

## Establishing the two conditions for large moduli

Use the uniform estimate above at $B=b$, $\theta=1/2$, $\sigma=3/4$. Fix $R\ge2^L$ so that the omitted sine weight is below $\epsilon/3$. Since $\sum_{r\le R}|w_q(r)-1/r|\to0$, a lower bound $S_x\ge1-\epsilon/3$ gives the first condition when $q$ is sufficiently large.

A simple cycle has at most $2bR$ edges for which $y\ne r_{xy}x$ as integers. Each such source is at least $q/(2R)$ and occurs once. There is at least one, since the remaining edges strictly increase the representative. Split cyclically at those edges. The product along each intervening segment is the quotient of its final and initial representatives and is less than $q$. Thus every cycle product $Z$ satisfies

$$
 1<Z\le(qR)^{2bR},\qquad Z\equiv\pm1\pmod q,
$$

the congruence following by cancellation of the unit vertices.

Apply [Corvaja and Zannier, Proposition 2, inequality (2.8)](https://arxiv.org/pdf/math/0311030#page=7) to $u=Z_1^2,v=Z_2^2$ for two such cycles, using the primes up to $R$ and the infinite place. These are units outside that fixed set. For the standard absolute values, with $|p|_p=1/p$ and $\log^- t=\min(0,\log t)$,

$$
 \sum_w\log^-\max(|u-1|_w,|v-1|_w)\le-\log q
 <-\frac{\max(\log u,\log v)}{10bR}
$$

once $q>R$. The finite places dividing $q$ give the first inequality, and both heights are at most $8bR\log q$. Apart from finitely many pairs the two numbers are multiplicatively dependent. Each exceptional pair permits only finitely many moduli since $q$ divides $u-1>0$. This gives a simultaneous conclusion even for cycles in separate components.

The prime exponent vectors of the cycle products now lie on a single rational ray. Taking the primitive integral direction defines $P_*$. We need no congruence for this primitive base. This proof of the second condition gives no computable starting modulus.

## The largest prime in a cycle

Take a strongly connected component $V$ with no edge leaving it. Each internal edge belongs to a cycle, so all its primes divide $P_*$. For the largest prime $p\mid P_*$ put

$$
 D_p(r)=\log r-\frac{\log P_*}{v_p(P_*)}v_p(r).
$$

This additive function of a product sums to zero on closed walks. The sum from a fixed root in $V$ to a vertex is path independent, by appending a common return path. At a vertex of maximum sum each outgoing label has $D_p(r)\le0$ and hence is divisible by $p$. If $p\ge5$ the row contributes at most

$$
 \frac1p\prod_{\ell\le p,\ \ell\ \mathrm{prime}}(1-1/\ell)^{-1}\le3/4 .
$$

The bound is $3/4$ at five and changes by a factor $p/(p'-1)$ at the next prime $p'$. This contradicts the first condition. Powers of three alone give at most $1/2$. If only two occurs, omitting label two would likewise leave at most $1/2$. Thus every vertex of $V$ then has its doubling edge. In particular $q$ is odd, the map $x\mapsto |2x|_q$ closes up into a complete cycle in $A$, and **every edge on any directed cycle of the retained graph has a power of two as label**.

## Excluding a base divisible by both two and three

In this case every label in $V$ has form $2^i3^j$. All labels divisible by three together have reciprocal sum at most one. Call a vertex terminal if it has no edge with label $2^g$ for $1\le g\le L$. One exists, since otherwise a cycle with only powers of two would contradict the common base.

At a terminal vertex $x$ the pure powers of two contribute at most $2^{-L}$. Every label divisible by three and at most $2^{L-2}$ of the form $2^i3^j$ must occur. Its omission would give a total at most $1-2^{2-L}+2^{-L}<1-\epsilon$. In particular we can force two separate sets of labels,
$$
\{2^i3^j:0\le i\le I,\ 1\le j\le J\},\qquad
\{3^j:1\le j\le W+1\}.
$$
Indeed $3^4<2^7$ gives $2^I3^J<2^{58b+4}$, and $3^{32}<2^{51}$ gives $3^{W+1}<2^{51b+4}$. Both bounds are at most $2^{L-2}$. Within the first set distinct labels give distinct targets. With $\|t\|$ the distance to the nearest integer,
$$
\sum_{j=1}^J\sum_{i=0}^I\|2^i3^jx/q\|\le b .
$$
Some inner sum is below $1/4$ because $J>4b$. Every distance there is below $1/4$ and doubles without reflection up to index $I$, so $\|3^jx/q\|<2^{-I}/4$. When $j>1$ the preceding distance $\|3^{j-1}x/q\|$ is below $2^{-I}/12$ or within $2^{-I}/12$ of $1/3$. In the latter case each of its first $I+1$ distances under doubling is at least $1/3-1/12=1/4$, contradicting $I+1>4b$. Repetition down to level one proves $|3x|_q<q/(4\cdot2^I)$.

Let $Y$ be the largest $|3x|_q$ at a terminal vertex. At that vertex the second set of labels supplies the ordinary integers $3^jY$ in $V$ for $1\le j\le W$, since $3^W<2^I$. They lie strictly between $Y$ and $q/4$. Every $z$ in this interval belonging to $V$ is nonterminal. Indeed $3z>Y$ and $q-3z>q/4>Y$, so $|3z|_q>Y$. Starting from each $3^jY$, follow the least available pure exponent $1\le g\le L$ as long as $2^gz<q/4$. The integer increases strictly, so we reach a vertex $z$ with $2^gz\ge q/4$.

If $z\ge q/16$, retain this vertex. Otherwise $g\ge3$. All labels $3\cdot2^d$ with $0\le d\le g-3$ occur at $z$. A missing label would cost at least $(8/3)2^{-g}>2^{1-g}+\epsilon$, while the pure powers contribute at most $2^{1-g}$. Now $3\cdot2^{g-3}z\ge3q/32$. Choose the first $d$ for which $3\cdot2^dz\ge q/16$. The product is below $3q/16$ if $d=0$ and below $q/8$ otherwise. Thus this integer itself is a vertex of $V$.

Every starting index $j$ supplies a representative of size at least $q/16$ and form $Y2^a3^{j+e}$ for $a\ge0$ and $e=0$ or $1$. For fixed representative, comparison of the exponents of three after cancelling $Y$ gives at most two such indices. The resulting cost is at least $Wq/32>bq$, a contradiction.

## From one orbit to a zero sum

Consider a vanishing sum as in the question. Suppose no nonempty subset of the exponents sums to zero modulo $q$. In particular there is no complementary pair. For any unit $t$, $A=\{|tu_i|_q\}$ has distinct representatives and $S_x\ge1$ in every row by the cyclotomic automorphisms described above. Suppose this set contains a complete doubling cycle of length $k$ in an odd modulus. We use the retained row bound with $R(1+\sqrt{q+1})<q$.

Multiply all exponents by a common unit so those on the cycle are signed powers $2^j$ for $0\le j<k$ modulo $q$. Write $U_+,U_-$ for the sums of magnitudes with the two signs. Flipping the choices at negative entries shows that the subset sums run once through every integer from $-U_-$ to $U_+$. Neither endpoint can reach magnitude $q$. Thus

$$
 2^k-1=U_++U_-\le2q-2,\qquad q\mid2^k\pm1.
$$

The divisible odd number is at most $2q$, so $q=2^k\pm1$. At least $q-1$ residues occur. Two outside entries are impossible since the negative of at least one would be represented. If there is just one, all retained labels in its row lead into the cycle. The row has at least two labels since a lone reciprocal is at most $1/2$. Any two such labels satisfy $r\equiv\pm2^dr'\bmod q$ with $0\le d\le k/2$ after interchanging them if necessary. Our size condition forces $r=2^dr'$ as integers. The labels share an odd part. It cannot be one, since division by two preserves a complete orbit. Otherwise their reciprocal sum is at most $2/3$, impossible.

The entire set therefore forms one orbit. For $a=\pi/q$ the identity $\csc t=\cot(t/2)-\cot t$ gives

$$
 S_x=\sin(a)\sum_{j=1}^{k-1}\csc(2^ja)=
 \begin{cases}1,&q=2^k-1,\\2\cos(a)-1,&q=2^k+1.\end{cases}
$$

Only the first passes. In the conjugate indexed by $h=u_i^{-1}$ divide by the term at $i$. Equality in the triangle inequality makes every other term negative real. A successor $u_j\equiv-2u_i$ would give

$$
 -\frac{\exp(\pi i(2h(v_j-v_i)+3)/q)}{2\cos(a)},
$$

which cannot be negative real by parity. All steps are positive doublings and summing $u_{i+1}\equiv2u_i$ over the orbit gives a zero sum, a contradiction.

## Consequences and limits

If the positive exponents total less than $q$, their least absolute residues already satisfy the budget with $b=1$ and no nonempty subset can sum to zero. This proves the stated lower bound. For a complementary pair with positive total at most $q$ there are precisely two terms and direct multiplication gives $v_1\equiv v_2+u_1\bmod q$. The larger budget $3q/2$ leads to a more precise orbit classification in [companion note PC-ESP-01-A354](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A354/paper.md) and phase classification in [companion note PC-ESP-01-A355](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A355/paper.md). The proof above does not rule out cancellation with unbounded normalized least sum and no zero subset.

## Attribution within the study

**A352 and A353.** The reduced-fraction argument in A352 uses the exponent $3/4$. The [tail estimate and divisor example](../../articles/PC-ESP-01-A353/paper.md) in A353 cover arbitrary positive exponents and explain the obstruction to inverse-cutoff decay. A352 also invokes an ineffective Diophantine estimate.
