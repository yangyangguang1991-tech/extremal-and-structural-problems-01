# Prime-factor removal and path products in vanishing sums

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W361 · First edition

Removing a prime controls the change in valuation along a path. A quantitative bound on the connecting forest then limits the size of the modulus.

## Scope of the combined argument

Estimates on individual rational products need to be combined along a forest connecting the contracted vertices. The double-exponential threshold depends on the integer budget. It gives no exclusion below that threshold.

## Articles and computations

The notation and programs in the main text follow A361. Each article below links to its complete argument, sources and reproduction instructions.

- [A361 · A quantitative bound for vanishing sums via rational path products](../../articles/PC-ESP-01-A361/README.md) · [Full text](../../articles/PC-ESP-01-A361/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A361/code/README.md)
- [A360 · Removing prime factors successively and tracking the 3-adic valuation](../../articles/PC-ESP-01-A360/README.md) · [Full text](../../articles/PC-ESP-01-A360/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A360/code/README.md)

## Main text

**Abstract.** For a positive integer budget $b$ on the normalized sum of direct exponents, a double exponential with exponent $34000(1+\lfloor\log_2 b\rfloor)^2$ suffices to force a zero subset under cancellation. We contract ordinary paths to a bounded set of large representatives and compare rational products on a spanning forest. This gives an explicit lower bound, exponential in the square root of the iterated logarithm, on the normalized sum in a putative counterexample. We include the prime estimates of [companion note PC-ESP-01-A360](../../articles/PC-ESP-01-A360/paper.md) and the cycle argument of [companion note PC-ESP-01-A352](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A352/paper.md).

## Two questions on cancellation

Let $q\ge2$, $1\le u_1<\cdots<u_n<q$, $(u_i,q)=1$ and $v_i\in\mathbb Z$. For $\zeta=e^{2\pi i/q}$ consider the implication

$$
 \sum_{i=1}^n\frac{\zeta^{v_i}}{1-\zeta^{u_i}}=0
 \quad\Longrightarrow\quad
 \sum_{j\in J}u_j\equiv0\pmod q\quad\text{for some nonempty }J.
$$

The full set is allowed. This implies [Graham and O'Bryant, Conjecture 5.1](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=20) because the sum of a nonempty subset is a positive multiple of $q$. Under the zero-sum prohibition in [their Conjecture 6.1](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=21) it precludes the antecedent. We use the stronger implication as our target.

The lower bound $\sum u_i\ge q$ is attained for every $n\ge2$. Take $q=2^n-1$, $u_i=2^{i-1}$, $v_i\equiv u_i/2\bmod q$ by modular division. The identity $w/(1-w^2)=1/(1-w)-1/(1-w^2)$ with $w=\zeta^{v_i}$ telescopes since doubling permutes these exponents. This construction does not classify equality.

One term cannot cancel. Two cancelling terms have equal denominator magnitudes, so distinct exponents must be complementary. Any complementary pair suffices for the conclusion. Otherwise the exponents give distinct unit classes up to sign, $X=\{|u_i|_q\}$, and a counterexample requires $n\ge3$. Applying the cyclotomic automorphism $\zeta\mapsto\zeta^{u_i^{-1}}$ and the triangle inequality gives the row system used below.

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

## Charging for the representatives

Suppose $\sum A\le bq$. Call a transition ordinary if $y=r_{xy}x$ as integers, and write $N_x$ for the contribution of the remaining transitions to $H_x$. Define

$$
 \alpha=x/q,\quad F=\max_{a\in\mathbb Z_{>0}}\sum_{l:\,la\in A}\frac1l,\quad
 \rho_P(x)=x\prod_{p\le P}p^{-v_p(x)},\qquad E_s(P)=\prod_{\substack{p\le P\\p\nmid s}}\frac p{p-1}.
$$

Products run over primes and $s$ is a chosen divisor of $q$. If there are at most $K$ different $\rho_P(x)$, there are at most $K$ values of $\rho_P(l)$ for any fixed $a$ in the definition of $F$. Each value $d$ contributes at most $E_s(P)/d$ and those other than one exceed $P$. Thus $F\le E_s(P)(1+K/P)$. If there are more than $K$ classes, order them by decreasing maximum and choose the maximum $x$ in class $K+1$. Then $\alpha<b/(K+1)$, and every ordinary transition goes to one of the first $K$ classes, changing $\rho_P(x)$ by a factor exceeding $P$. The ordinary part of $H_x$ is therefore at most $K E_s(P)/P$.

For a nonordinary transition put $r=r_{xy}$ and reduce $k/r=h/d$ where $y=|rx-kq|$ and $k\ge1$. Thus $r=ld$, $y=l|dx-hq|$ and $d\alpha>1/2$. For each fraction the $l$ are distinct, coprime to $s$ and their reciprocals total at most $F$. Given a price $\lambda>0$, subtract $\lambda y/q$ from each reciprocal and retain only the positive part. A fraction contributes at most

$$
 \frac1d\sum_l\frac1l(1-\lambda l^2d^2|\alpha-h/d|)_+ .
$$

When $F\le F_0$, a common upper bound is obtained by allocating weight up to $1/l$ in order of increasing permitted $l$ until reaching $F_0$, with the last weight possibly fractional. The factor multiplying the weight decreases with $l$. Write $c_l$ for this allocation.

For $D\le d<2D$ the distinct reduced fractions have spacing at least $1/(4D^2)$. Replace $d$ by $D$ in both factors. For each $l$ the positive part exceeds $t\in(0,1)$ at no more than $1+8(1-t)/(\lambda l^2)$ centers by the length of the interval about $\alpha$. Integrate over $t$ and sum over the intervals beginning at $D,2D,4D,\ldots$. The total priced contribution from $d\ge D$ is at most

$$
 \frac2D\left(F_0+\frac{C_s}{\lambda}\right),\qquad
 C_s\ge 4\sum_{(l,s)=1}l^{-3},
$$

using $c_l\le1/l$. We may always take $C_s=5$ since $1+1/8+\int_2^\infty t^{-3}\,dt=5/4$. For $2\mid s$ take $4.28$ by $1+1/27+1/36<1.07$, bounding the remaining odd terms by half the integral from three.

A positive contribution also requires $|d\alpha-h|<1/(\lambda d)$, so $d>1/\alpha-2/\lambda$ since $d\alpha>1/2$. Restoring the price on the nonordinary terms costs at most $\lambda b$. In particular

$$
 \begin{aligned}
 N_x&\le\lambda b+4\alpha(F+5/\lambda),\\
 N_x&\le B(D,\lambda,F)=\lambda b+\frac{2(F+5/\lambda)}{D-2/\lambda}
 \quad(\alpha\le1/D,\ D>2/\lambda).
 \end{aligned}
$$

## The parameters and the three estimates

Let $b\ge1$ be integral and $\sum A\le bq$. All logs with subscript 2 are to base two. Put

$$
 \begin{aligned}
 \ell&=1+\lfloor\log_2 b\rfloor,\quad K=2^{16}b^2,\quad h=2^{16}b\ell,\quad
 P=2^{24}b^4,\quad R=2^h,\\
 D&=(2hK)^{512\ell},\quad C=K(D+1),\quad U=\log_2 q,\quad
 T=\{x\in A:x\ge bq/K\}.
 \end{aligned}
$$

Suppose $m\ge K$ is an integer, $U\ge m^2$, $V=U/m$ and $\min S_x\ge1-2^{-2m}$. We prove the following.

1. For $L=600b+14$ the reciprocal sum in each row restricted to $2\le r_{xy}\le R$ is at least $1-2^{-L-3}$. Any vertex outside $T$ can reach $T$ by ordinary transitions in this range.
2. Every $t\in\rho_3(A)$ divides some $\rho_3(z)$ with $z\in T$ and quotient at most $2^D$. Every strictly increasing divisibility chain in $\rho_3(A)$ has length at most $C$.
3. Every $v_3(x)$ belongs to $[v_3(z)-8CV,v_3(z)]$ for some $z\in T$.

Since $|T|\le K$, these give at most $K2^D$ remaining parts and $9KCV$ values of $v_3$. At row threshold one, take $m=\lfloor\sqrt U\rfloor$ when permitted. Counting also the $1+\lfloor U\rfloor$ possible exponents of two gives $|A|=O_b((\log q)^{3/2})$.

## An elementary product estimate

We use $E_1(P)\le e(1+4\log P)$ for integers $P\ge2$. Indeed $\lfloor P/p\rfloor\ge P/(2p)$ implies $\sum_{p\le P}(\log p)/p\le2\log(P!)/P\le2\log P$. Consequently $\sum_{p\le P}(\log p)/(p-1)\le4\log P$. This bounds the magnitude of the logarithmic derivative of $\prod_{p\le P}(1-p^{-t})^{-1}$ on $t\ge1$. Integrate to $1+1/(4\log P)$ and use $\zeta(1+u)\le1+1/u$.

## A uniform starting value

For integer $b\ge1$ and $\min H_x\ge0.95$ we have $F<512b$. Otherwise take $P=\lceil F^3\rceil$, $K_0=\lceil32bF\rceil$. The preceding estimate gives

$$
 E_1(P)\le 4+40\log F<F/2,\qquad K_0/P\le33/(512F).
$$

Use $P\le2F^3$, $e<11/4$, $\log2<0.7$ and check the decreasing ratio at 512. At most $K_0$ classes would give $F\le E_1(P)(1+K_0/P)<F$. With more classes the specified maximum has $\alpha<1/(32F)$. At price $1/(16b)$ its row is bounded by $33/1024+1/16+(1+80/512)/8<0.95$, a contradiction.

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

## First reduction and a fixed cutoff

We have $H_x\ge1-2^{-2m}-2\sqrt{b/q}>0.95$. By the starting estimate $F<512b$. For $x\notin T$ price $1/(16b)$ gives

$$
 N_x<1/16+4(512+80)/2^{16}<1/10.
$$

Also $\log_2 P\le24\ell$ and $E_1(P)\le192\ell\le192b$. If a residual part at $P$ does not occur in $T$, take the largest such representative $x$. Every ordinary strict multiple has its residual part represented in $T$, with quotient greater than $P$. Thus $H_x<1/10+KE_1(P)/P\le1/10+3/(4b)$, impossible. So $|\rho_P(A)|\le K$.

Take $\sigma=1-1/(64\ell)$. Then $p^{1-\sigma}\le\sqrt2$ up to $P$, so $-\log(1-p^{-\sigma})\le p^{-\sigma}/(1-p^{-\sigma})\le5/p$. Consequently the product of $(1-p^{-\sigma})^{-1}$ is at most $E_1(P)^5$. The bound on residual parts implies $\sum_{l:\,la\in A}l^{-\sigma}\le KE_1(P)^5$ for every positive integer $a$. Using the fraction count at $B=b$ yields

$$
 \sum_{r_{xy}>R}1/r_{xy}
 \le R^{\sigma-1}\frac{b+9}{1-2^{1/2-\sigma}}KE_1(P)^5
 \le 2^{-1024b}\,64bK(192b)^5<2^{-L-6}.
$$

For the last comparison bound the prefactor by $2^{62}b^8$ and use $\log_2 b\le b$. Together with the error in $H_x$ this proves the first estimate. Outside $T$ at least one retained transition is ordinary, and following such transitions strictly increases the integer until reaching $T$.

## Removing the primes above three in groups

Partition the consecutive primes from five to $P$ greedily into maximal blocks for which the increase of $E_1$ is at most $3/4$. The increase at a single prime $p$ equals $E_1(p)/p$ and is at most $3/4$ from five onwards, changing by the factor $p/(p'-1)$ at the next prime. The increases of any adjacent blocks sum to more than $3/4$. Pairing disjoint neighbors and using $E_1(P)-3\le192\ell-3$ gives at most $512\ell$ blocks.

Process these in decreasing order. At a block $(a,c]$, suppose each $\rho_c$ value divides a value at a vertex of $T$ with quotient at most $2^{D_0}$. This holds initially with $D_0=0$. A strict divisibility chain at $c$ has length at most $K(D_0+1)$, since successive quotients belonging to the same final vertex decrease at least by halves.

For a given $\rho_a$ value take its largest representative $x$. Stop if it belongs to $T$. Otherwise ordinary strict multiples preserving $\rho_c$ must use a prime above $a$ by maximality and none above $c$. Their reciprocal contribution is at most $E_1(c)-E_1(a)\le3/4$. The bounds on $N_x$ and the truncated row give a retained ordinary transition increasing $\rho_c$ strictly by divisibility. Go to the largest representative in the new $\rho_a$ class. This preserves the updated $\rho_c$ and the multiplier on $\rho_a$ is at most $R$. The process reaches $T$ within $K(D_0+1)$ steps, so $hK(D_0+1)$ is a new logarithmic quotient bound. At each block the bound plus one increases by at most a factor $2hK$. This proves the second assertion, including the chain bound at three.

## The borderline prime three

For each occurring pair $(t,j)=(\rho_3(x),v_3(x))$ let $x_j$ be its largest representative, with $t$ implicit. Set $x=x_j$. Let $d$ be the least $v_3(y)-j$ among $y\in A$ for which $\rho_3(y)$ is a proper multiple of $t$ and $v_3(y)\ge j$, or infinity if there is no such $y$.

Ordinary strict multiples remaining at $t$ have labels $3^i2^l$ with $i\ge1$, $l\ge0$, by maximality. The reciprocal sum of all these possible labels is exactly one. Let $\Delta$ be the missing mass. Every ordinary transition changing $t$ has label divisible by $3^d$, so its class of transitions contributes at most $F3^{-d}$ by using $a=3^dx$ in the definition of $F$, or zero if $d=\infty$. Therefore

$$
 \Delta\le1-H_x+N_x+F3^{-d}.
$$

If $x_{j+1}$ is absent or below $3x$, then $\Delta\ge2/3$. Otherwise let $l_0$ be the first integer $l\ge0$ with $3\cdot2^lx>x_{j+1}$. The missing tail at $i=1$ gives $\Delta\ge2/(3\cdot2^{l_0})\ge x/x_{j+1}$.

For $x\notin T$ and $d\ge2m$ the bounds above give $\Delta<2/3$. Hence we can advance to $x_{j+1}\ge3x$. If $\alpha\le2^{-4m}$, take price $2^{-2m}$ in the first estimate for $N_x$. Then

$$
 \Delta\le2^{-2m}+2\sqrt{b/q}+(b+4F+20)2^{-2m}+F3^{-2m}<2^{-m}.
$$

Here $F<512b$ and $m\ge2^{16}b^2$ suffice. Thus each such step multiplies the representative by at least $2^m$.

Continue while $x\notin T$ and $d\ge2m$. At fixed $t$ at most $V$ steps start below the small threshold and at most $4m$ can follow it. If still outside $T$, choose an actual $y$ attaining $d<2m$ and move to the maximum for its new pair. This need not be an edge. The move increases $t$ strictly along a divisibility chain and adds less than $2m$ to the valuation. At most $C$ different $t$ occur before reaching $T$. Thus the total valuation increase lies between zero and $C(V+6m)\le8CV$, as asserted.

## A graph on small ratios

Fix an integer $b\ge1$ and assume $\sum A\le bq$. Put

$$
 W=100b,\qquad J=2W+4,\qquad L=3J+2,\qquad \epsilon=2^{-L-3}.
$$

For a cutoff $R$ retain the directed edges $x\to y$, $x\ne y$, with label $r_{xy}\le R$. We shall use two conditions on this graph.

1. In every row the sum of reciprocals of retained labels is at least $1-\epsilon$.
2. All simple directed cycle products are powers of a common integer $P_*>1$.

A cycle exists by the first condition. Every closed walk decomposes into simple cycles, so the second condition extends to nonempty closed walks.

## Compressing paths to the large representatives

Here is an elementary comparison that bounds the dependence on the budget. In the following argument $U=\log_2q$, $U\ge m^2$, $V=U/m$, $m\ge160K^3C$, $R=2^h$ and $h\le V$. We use the three properties just established in the following form.

- The first graph condition holds and each vertex has a path of ordinary retained edges to some element of $T$, with $|T|\le K$.
- A strictly increasing divisibility chain of $\rho_3$ values has length at most $C$.
- The exponents of three lie in at most $K$ intervals of length $8CV$.

Along any ordinary path the product of labels is the integer ratio of the endpoints, less than $q$. Edges with a prime factor above three strictly increase $\rho_3$ by divisibility and contribute at most $Ch$ to the binary logarithm from such primes. The exponents of three are nondecreasing with jumps at most $h$. Merge overlapping intervals. Movement inside them costs at most $8KCV$, and at most $K-1$ intervening gaps can be crossed, each at most $h$. The binary logarithm of the odd part of any ordinary path product is at most

$$
 Ch+2K(8CV+h)\le17KCV ,
$$

where we use $K,C\ge4$ and $\log_2 3<2$.

Choose a path for every $x$, of length zero on $T$, with endpoint $t_x\in T$ and product $n_x=t_x/x$. For every retained edge $e=(x,y)$ make an edge $t_x\to t_y$ with rational label

$$
 d_e=r_{xy}\frac{n_y}{n_x}\equiv\pm t_y/t_x\pmod q.
$$

All numerators and denominators are coprime to $q$. For a reduced positive rational $z$ let $H_2(z)$ be the binary logarithm of the larger of numerator and denominator and $H_o(z)=H_2(z/2^{v_2(z)})$. Both are subadditive under multiplication and invariant under inversion. We have

$$
 H_2(d_e)\le U+h,\qquad H_o(d_e)\le17KCV+h\le18KCV.
$$

In each weak component of the compressed multigraph take an undirected spanning tree. Let $a_t$ be the product along the unique tree path from a fixed root to $t$, inverting a label when traversed backwards. Then

$$
 z_e=a_{t_x}d_e/a_{t_y}\equiv\pm1\pmod q,\qquad
 H_2(z_e)\le K(U+h),\qquad H_o(z_e)\le18K^2CV.
$$

Indeed the shared part of the two tree paths cancels and the remaining tree path has at most $K-1$ edges. This includes loops and parallel edges without modification.

## Comparing two rational labels

Take any $z_1,z_2$ from these labels, possibly from different components. Invert either if necessary and order them so $0\le a_1=v_2(z_1)\le a_2=v_2(z_2)$. There exist integers $1\le s\le2K$, $0\le t\le2K$ with

$$
 |sa_1-ta_2|\le a_2/(2K).
$$

When $a_2>0$, place the fractional parts of $ja_1/a_2$, $0\le j\le2K$, in $2K$ equal intervals and subtract two in the same interval, using the corresponding difference of integer parts for $t$. When $a_2=0$ take $s=1,t=0$. Write $z_1^s z_2^{-t}=v/w$ in lowest terms. Then

$$
 \log_2\max(v,w)\le (U+h)/2+72K^3CV\le0.96U .
$$

The last inequality uses $h/U\le1/m$, $m\ge160K^3C$ and $K,C\ge4$. But $v\equiv\pm w\bmod q$ and $v+w<q$. Thus $v=w$, proving pairwise multiplicative dependence.

The valuation vectors of all the $z_e$ lie in a common rational line, since any nonzero one spans a line containing all the others. At least one is nonzero. Around every directed cycle of the original graph the tree factors and the $n_x$ cancel, leaving the product of the original labels, an integer greater than one. These products thus lie on a single ray of nonnegative prime exponents. Its primitive integral direction supplies the common integer base for the second graph condition. The comparison addresses **all** directed cycles even if they have many nonordinary edges.

## An explicit modulus and its inverse

With the general parameters take

$$
 m=160K^3C,\qquad Q(b)=2^{\,2^{34000\ell^2}}.
$$

Then $m\ge K\ge h$. Since $\log_2(2hK)\le33+4\log_2 b\le33\ell$, we have $\log_2 D\le16896\ell^2$, and

$$
 2\log_2 m\le2(9+4(14+2\ell)+16896\ell^2)\le34000\ell^2.
$$

Thus $q\ge Q(b)$ suffices for $U\ge m^2$, $h\le V$, and $R(1+\sqrt{q+1})<q$ since $h\le U/m$. At the row threshold $1-2^{-2m}$ both graph conditions follow. The elementary proof below therefore gives a complete doubling cycle in this range.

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

## From one orbit to a zero sum

Consider a vanishing sum as in the question. Suppose no nonempty subset of the exponents sums to zero modulo $q$. In particular there is no complementary pair. For any unit $t$, $A=\{|tu_i|_q\}$ has distinct representatives and $S_x\ge1$ in every row by the cyclotomic automorphisms described above. Suppose this set contains a complete doubling cycle of length $k$ in an odd modulus. We use the retained row bound with $R(1+\sqrt{q+1})<q$.

Multiply all exponents by a common unit so those on the cycle are signed powers $2^j$ for $0\le j<k$ modulo $q$. Write $U_+,U_-$ for the sums of magnitudes with the two signs. Flipping the choices at negative entries shows that the subset sums run once through every integer from $-U_-$ to $U_+$. Neither endpoint can reach magnitude $q$. Thus

$$
 2^k-1=U_++U_-\le2q-2,\qquad q\mid2^k\pm1.
$$

The divisible odd number is at most $2q$, so $q=2^k\pm1$. At least $q-1$ residues occur. Two outside entries are impossible since the negative of at least one would be represented. If there is just one, all retained labels in its row lead into the cycle. Any two such labels satisfy $r\equiv\pm2^dr'\bmod q$ with $0\le d\le k/2$ after interchanging them if necessary. Our size condition forces $r=2^dr'$ as integers. The labels share an odd part. It cannot be one, since division by two preserves a complete orbit. Otherwise their reciprocal sum is at most $2/3$, impossible.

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

## Growth forced by the absence of a zero subset

For a vanishing sum without a nonempty zero subset, put $X=\log_2\log_2 q$. For $X\ge34000$ let $j=\lfloor\sqrt{X/34000}\rfloor$ and $b=2^j-1$. Then $\ell=j$ and the preceding result gives

$$
 \frac1q\min_{(t,q)=1}\sum_i |t u_i|_q>2^{\lfloor\sqrt{X/34000}\rfloor}-1 .
$$

Indeed any smaller or equal normalized sum would furnish the requisite graph and force a zero subset. This bound grows faster than every fixed power of $X$. At $b=1$ the same theorem proves the positive exponent bound of Conjecture 5.1 for $q\ge2^{2^{34000}}$. An example with positive total below $q$ would have no nonempty zero subset and would satisfy the budget at $t=1$. The argument does not exclude the intermediate moduli or an unbounded normalized sum in the stronger question.

## Arithmetic check

In the code directory run **python -B flat-comparison.py**. It checks the numerical inequalities used for the path comparison, the exponent bound after replacing $14+2\ell$ by $16\ell^2$ and ten illustrative choices of $b$. The universal argument is the chain of inequalities in the text. The last lines also check the smaller parameters for the unit budget of [companion note PC-ESP-01-A370](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A370/paper.md). The arithmetic does not test an enumeration of sets at these large moduli.

## Attribution within the study

**A360 and A361.** The path-product argument uses repeated prime removal and valuation estimates. Its double-exponential threshold depends on a fixed budget.
