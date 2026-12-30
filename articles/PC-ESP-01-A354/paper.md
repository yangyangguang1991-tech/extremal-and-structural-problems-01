# The two smallest thresholds for sums on doubling cycles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A354

**Abstract.** Among single complete cycles of unit classes with representative sum at most three halves of the modulus and minimum row at least one, there are four families. For sufficiently large moduli we remove the assumption that the input is one cycle. We determine two sharp lower bounds according to whether unit scaling is allowed. The graph argument is shared with [companion note PC-ESP-01-A352](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A352/paper.md) and the small cycle enumeration with [companion note PC-ESP-01-A357](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A357/paper.md).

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

## Orbits under a budget of three halves

Write $C_k(m)=\{|m2^j|_q:0\le j<k\}$. A complete cycle has $k$ distinct vertices, $2^k\equiv\pm1\bmod q$, and we use $m$ for its smallest representative. With $k\ge3$, $\sum C\le3q/2$ and the row bound $S_x\ge1$ computed on $C$ alone, the list is

$$
\begin{array}{c|c|c|c}
 q&m& k&\sum C\\ \hline
 2^k-1&1&k\ge3&q-1\\
 2^k-1&3&k\ge5\ \text{odd}&3(q-3)/2\\
 (2^k-1)/3&1&k\ge6\ \text{even}&3(q-1)/2\\
 (2^k+1)/3&1&k\ge5\ \text{odd}&3(q-1)/2
\end{array}
$$

The first two have row sum one and the other two have row sum strictly greater than one.

## Running the cycle backwards

Suppose first that $k\ge32$. List successive inverse doublings as $x_0,\ldots,x_{k-1}=m$. By minimality of $m$ and the two possibilities for a preimage,

$$
 x_0=(q-m)/2,\quad x_j=x_{j-1}/2+e_j,\quad
 e_j\in\{0,q/2-x_{j-1}\}.
$$

Therefore $x_1=(q+\delta m)/4$ with $\delta=\pm1$, and

$$
 \sum C=(q-m)(1-2^{-k})+
 \sum_{j=1}^{k-1}2(1-2^{j-k})e_j .
$$

Here $m/q\le3/64$. The first term divided by $q$ is at least $(1-3/64)(1-2^{-32})$. If the first nonzero correction from index two onwards has $3\le j\le k-2$, it adds at least $(3/2)(3/8-3/512)q$ since $x_{j-1}\le(q+m)/8$. These bounds exceed the budget together. At the last index a correction would give $m>q/4$. A correction at index two gives $x_2=(3q-\delta m)/8$. Any further correction makes the combined addition at least

$$
 \left[2(1-2^{-30})(1/4-3/256)+1/8-3/512\right]q ,
$$

again impossible. With only ordinary halvings from index two, $2^km=q+\delta m$ forces $m=1$ by coprimality. With a correction at index two followed by ordinary halvings, $2^km=3q-\delta m$ forces $m\mid3$ and the sum is $m(2^{k-2}-1)+x_1+x_0=3(q-m)/2$.

For $q=2^k\pm1$ the rows are independent of the initial unit. Writing $a=\pi/q$ and telescoping $\csc t=\cot(t/2)-\cot t$ gives

$$
 \sin a\sum_{j=1}^{k-1}\csc(2^ja)=
 \begin{cases}1,&q=2^k-1,\\ 2\cos a-1,&q=2^k+1.\end{cases}
$$

This excludes the plus sign. In the minus family the ordinary powers give sum $q-1$, and $m=3$ requires odd $k$. In that case the first $k-2$ representatives are $3\cdot 2^j$ for $0\le j\le k-3$, followed by the distances of $3\cdot2^{k-2}$ and $3\cdot2^{k-1}$ to the nearest multiple of $q$. These give the displayed minimum and sum for $k\ge5$.

For the two quotient families $2^{k-2}<q-1$ and $q+1<2^{k-1}<2q-1$ in the listed ranges. Thus the first return up to sign occurs at $k$. Folding the last two powers gives the displayed sum and $|2^{k-1}|_q=(q-1)/2$. The row is at least $1-2^{2-k}+2/(q-1)>1$ by the integral multiple inequality for sine applied to the first $k-2$ powers and the last representative. The row is also $1+O(1/q)$ since the last two distances are of order $q$ and the errors for the preceding powers are bounded by $5\sum_{j\le k-3}2^j/(2q^2)$.

## Checking shorter cycles

For $3\le k\le31$ the recurrence has at most five entries above $q/4$ that arise from a reflected preimage, including $x_0$. Indeed six would exceed $3q/2$. Write $x_j=(c_jq+s_jm)/2^{j+1}$, starting at $(1,-1)$. Halving preserves the pair and reflection sends it to $(2^j-c_{j-1},-s_{j-1})$. Enumerate up to four further reflections. Since $x_{k-1}=m$, reducing $c_{k-1}/(2^k-s_{k-1})$ recovers $m/q$ uniquely. Iterate forward on each reduced pair to test exact return time, minimum and sum. All integers here are below $2^{40}$.

Run **node 174-orbit.cjs** in the code directory. Among 206364 words, 114 pass. The six regular cases are $m=1,3$ at $2^k\pm1$ when the minimum and unit tests permit them, and $m=1$ at $(2^k\pm1)/3$. The sole additional cycle has $q=33$, $m=5$, $k=5$, sum 49 and representatives $5,7,10,13,14$. It too has the deficient row of the plus family. The saved output lists all lengths by type.

## From a general set to a cycle

We give the large-modulus argument in full to justify the additional assertion for sets on which a single orbit was not assumed.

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
 W=100b,\qquad J=2W+4,\qquad L=3J+2,\qquad \epsilon=2^{-L-3}.
$$

For a cutoff $R$ retain the directed edges $x\to y$, $x\ne y$, with label $r_{xy}\le R$. We shall use two conditions on this graph.

1. In every row the sum of reciprocals of retained labels is at least $1-\epsilon$.
2. All simple directed cycle products are powers of a common integer $P_*>1$.

A cycle exists by the first condition. Every closed walk decomposes into simple cycles, so the second condition extends to nonempty closed walks.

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

At a terminal vertex $x$ the pure powers of two contribute at most $2^{-L}$. Thus every label $3^j2^i$ with $1\le j\le J$, $0\le i\le J$ occurs. Omitting even one loses at least $6^{-J}\ge2^{2-L}$. Their targets are distinct, so with $\|t\|$ the distance to the nearest integer,

$$
 \sum_{j=1}^J\sum_{i=0}^J\|2^i3^j x/q\|\le b.
$$

Some inner sum is below $1/4$. All its distances therefore double without reflection, and $\|3^j x/q\|<2^{-J}/4$. At the previous level the distance is either below $2^{-J}/12$ or within $2^{-J}/12$ of $1/3$. The second option would make all $J+1$ distances there at least $1/4$, impossible since $J>4b$. Repeating back to level one gives $|3x|_q<q/(4\cdot2^J)$.

Let $Y$ be the maximum of these $|3x|_q$ over terminal vertices. At a maximizing vertex the forced labels show that $3^jY\in V$ for $1\le j\le W$, with $Y<3^jY<q/12$ since $3^W/(4\cdot2^J)<1/12$. Any $z\in V$ between $Y$ and $q/12$ is nonterminal, as $|3z|_q=3z>Y$. From each $3^jY$ take the least available pure exponent $g\le L$ and follow its edge as long as $2^gz<q/12$. These integer increases must end at $2^gz\ge q/12$.

If $g\le2$ then $z\ge q/48$. Otherwise all labels $3\cdot2^d$ for $0\le d\le g-3$ occur. Any omission loses at least $(8/3)2^{-g}>2^{1-g}+\epsilon$, more than the possible pure contribution plus the tolerance. Since $3\cdot2^{g-3}z\ge q/32$, choose the least $d$ reaching $q/48$. The product is below $q/4$ if $d=0$ and below $q/24$ otherwise. This actual integer also belongs to $V$.

Each $j$ thus supplies a representative at least $q/48$ of form $Y2^a3^{j+e}$ with $e=0$ or $1$. The exponent of three permits at most two uses per representative. The cost is at least $Wq/96>bq$, a contradiction.

## Excluding additional vertices for large moduli

Under the row theorem proved here, assume $\sum A\le3q/2$ and $\min S_x\ge1$. Use $b=2$ in the graph argument. It gives one complete orbit $C$ whose length $k$ tends to infinity since $q\mid 2^k\pm1$. The inverse recurrence, applied **before** the row test on $C$ alone, gives $q\ge(2^k-1)/3$ and either $q=2^k\pm1$ with minimum one or an orbit costing $3(q-m)/2$ with $m\le3$.

If $A\setminus C$ is nonempty, take a strongly connected component $V$ without outgoing edges in the induced graph on that difference. Edges from $V$ lead to $V$ or $C$. All internal labels are powers of two by the cycle result. From a fixed source in $V$ the labels leading to $C$ have a common odd part. Indeed any two satisfy $r\equiv\pm2^dr'\bmod q$ with $0\le d\le k/2$ after a possible interchange. Since $R(1+2^{k/2})<q$ for large $q$, this is an integer equality with the plus sign. The odd part cannot be one since then the source would lie in $C$. The contribution to the reciprocal sum from those labels is at most $2/3$. Every vertex in $V$ must have an internal label two or four, since otherwise the total is at most $2/3+1/4$.

If $C$ costs $3(q-m)/2$, the remaining representatives total at most $9/2$. Doubling or quadrupling the largest element of $V$ now gives a larger integer without reflection, impossible. This leaves the case $q=2^k\pm1$ with $C=C_k(1)$. If no edge enters $C$ from $V$, each vertex of $V$ must have label two. A second complete orbit costs $(1-o(1))q$ or more by the first term of the recurrence and the bound on the minimum. This is too much.

Otherwise take an edge to $C$ with odd part $3\le d\le R$. Its source lies in $d^{-1}C$. Follow internal labels two or four indefinitely. The exponent in the coset advances by one or two modulo $k$. Each traversal of an interval of $\lfloor k/2\rfloor+1$ consecutive exponents visits at least $\lfloor k/4\rfloor$ of them. For $0\le j\le\lfloor k/2\rfloor$, the corresponding representative $z$ satisfies $dz\equiv\pm2^j\bmod q$. Since $d$ is odd and greater than one, $dz=2^j$ is impossible. Thus $z\ge(q-2^{k/2})/R$, again exceeding the budget in aggregate. This proves $A=C$, so the isolated row test in the table is justified.

The least cost after excluding the first family is therefore $3(q-3)/2$ as a uniform lower bound, attained for infinitely many moduli. Excluding every unit scaling of that family raises it to $3(q-1)/2$, also attained infinitely often. The second statement excludes the second row by the scaling $3^{-1}$, while the quotient moduli differ from $2^k-1$ at the same cardinality.
