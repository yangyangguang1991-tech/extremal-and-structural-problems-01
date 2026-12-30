# Prime-factor multiplicities and a forest estimate at large moduli

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W370 · First edition

Bounds on chain height and prime-factor multiplicities enter a spanning-forest argument under the unit budget. The conclusion applies for sufficiently large moduli.

## Scope of the combined argument

The near-one hypothesis allows both signed binary families in the large-modulus range. A row lower bound of exactly one excludes the plus family. The argument does not extend the threshold to smaller moduli.

## Articles and computations

The notation and programs in the main text follow A370. Each article below links to its complete argument, sources and reproduction instructions.

- [A370 · Reciprocal sine rows at large moduli via a spanning forest](../../articles/PC-ESP-01-A370/README.md) · [Full text](../../articles/PC-ESP-01-A370/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A370/code/README.md)
- [A369 · Prime factor multiplicities and divisibility chain height at large moduli](../../articles/PC-ESP-01-A369/README.md) · [Full text](../../articles/PC-ESP-01-A369/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A369/code/README.md)

## Main text

**Abstract.** At $q\ge2^{2^{164}}$, a nonempty set of unit classes up to sign with total representative sum at most $q$ and minimum row at least $1-2^{-2^{83}}$ is precisely the doubling orbit of one at $q=2^k\pm1$. The exact threshold one excludes the plus family. We deduce the positive exponent bound in Graham and O'Bryant's Conjecture 5.1 with its equality cases at these moduli. The proof combines [companion note PC-ESP-01-A369](../../articles/PC-ESP-01-A369/paper.md) and a rational comparison as in [companion note PC-ESP-01-A361](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A361/paper.md).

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

## An elementary product estimate

We use $E_1(P)\le e(1+4\log P)$ for integers $P\ge2$. Indeed $\lfloor P/p\rfloor\ge P/(2p)$ implies $\sum_{p\le P}(\log p)/p\le2\log(P!)/P\le2\log P$. Consequently $\sum_{p\le P}(\log p)/(p-1)\le4\log P$. This bounds the magnitude of the logarithmic derivative of $\prod_{p\le P}(1-p^{-t})^{-1}$ on $t\ge1$. Integrate to $1+1/(4\log P)$ and use $\zeta(1+u)\le1+1/u$.

## A uniform starting value

For integer $b\ge1$ and $\min H_x\ge0.95$ we have $F<512b$. Otherwise take $P=\lceil F^3\rceil$, $K_0=\lceil32bF\rceil$. The preceding estimate gives

$$
 E_1(P)\le 4+40\log F<F/2,\qquad K_0/P\le33/(512F).
$$

Use $P\le2F^3$, $e<11/4$, $\log2<0.7$ and check the decreasing ratio at 512. At most $K_0$ classes would give $F\le E_1(P)(1+K_0/P)<F$. With more classes the specified maximum has $\alpha<1/(32F)$. At price $1/(16b)$ its row is bounded by $33/1024+1/16+(1+80/512)/8<0.95$, a contradiction.

## Initial reduction for the unit budget

Assume $b=1$ and $H_x>0.972$ throughout. If $F\le F_0$ and there are more than $j$ classes for $P$, use the preceding class maximum and price $1/4$. The row is bounded above by

$$
 \frac14+\frac{2(F_0+20)}{j+1-8}+\frac{jE_s(P)}P.
$$

The following rows have upper bounds strictly below $0.972$. Thus the next bound on $F$ follows from $E_s(P)(1+j/P)$. Here $s=1$ in both rows.

$$
 \begin{array}{r|r|r|r|r}
 P&j&F_0&\text{row bound}&\text{next bound}\\ \hline
 1000000&5000&512&0.586136&26\\
 16000&300&26&0.887602&18
 \end{array}
$$

## A chain bound for the unit budget

For this application take

$$
 m=2^{82},\quad U=\log_2 q\ge m^2,\quad V=U/m,\quad K=180,\quad C=2^{52}.
$$

Suppose $\sum A\le q$, $\min S_x\ge1-2^{-2m}$. Then $H_x\ge1-2^{-2m}-2/\sqrt q>0.999$. We prove $|\rho_{1600}(A)|\le100$, a bound of $C$ on the length of increasing divisibility chains in $\rho_3(A)$, and a covering of all $v_3(x)$ by the intervals $[v_3(z)-8CV,v_3(z)]$ with $z\in T=\{x\in A:x\ge q/K\}$. In particular $|T|\le K$.

Take $P=1600$ so $E_1(P)<13.2$. Were there 101 classes, take the 101st maximum $x$ in decreasing order. The nonordinary denominators satisfy $d\ge101$. Otherwise $y/q\ge1-100\alpha>\alpha$, and $x,y$ and 99 further vertices above $x$ already exceed the budget. For $\alpha\le1/3200$ the row is at most $100(13.2)/1600+B(3200,0.056,18)<0.949$. Otherwise there is no ordinary transition, since its multiplier would exceed 1600. The lower bound on $d$ then gives $H_x\le0.315+2(18+5/0.315)/101<0.986$. This proves the class bound and hence

$$
 F\le13.2(1+100/1600)<14.1,\qquad |A|\le100(U+1)^{1600}.
$$

The second inequality counts possible exponents of the small primes separately.

## Counting the larger prime exponents

For $p\ge17$ prime, take the largest $x$ for each occurring value of $v_p(x)$. Every ordinary multiplier then has a factor $p$, so the ordinary contribution is at most $F/p$. If $x\le q/D$, the upper bounds below apply.

$$
 \begin{array}{c|r|c|r}
 p&D&\lambda&14.1/p+B(D,\lambda,14.1)\ \text{at most}\\\hline
 17&2048&0.070&0.984118\\
 19,23&1024&0.100&0.969795\\
 \ge29&300&0.180&0.956130
 \end{array}
$$

Thus each maximum exceeds $q/D$ and there are at most $D$ exponent values for that prime. Every strict step of a divisibility chain at $\rho_{13}$ raises either $\rho_{1600}$ or the exponent of a prime from 17 through 1600. There are at most 250 primes from 29 through 1600, so we may take $C_{13}=100+2048+2\cdot1024+250\cdot300=79196$.

## Three blocks of smaller primes

For a block $I=\{p:a<p\le c\}$ of primes put $\Omega_I(u)=\sum_{p\in I}v_p(u)$. Choose $D,\lambda,k$ as below. The bound in the fifth column is an upward rounding of

$$
 E_1(c)-E_1(a)+14.1\left(\sum_{p\in I}1/p\right)^k+B(D,\lambda,14.1).
$$

$$
\begin{array}{c|r|c|c|c|r}
 (c,a)&D&\lambda&k&\text{bound}&C_a\\ \hline
 (13,7)&2600&0.062&4&0.985526&617802796\\
 (7,5)&560&0.135&3&0.988703&692556933756\\
 (5,3)&1000&0.100&5&0.985329&2770920291954756
\end{array}
$$

Take a maximum $x$ for a given $\rho_a$. If $x\le q/D$, ordinary strict multiples preserving $\rho_c$ must change $\rho_a$, so their mass is at most $E_1(c)-E_1(a)$. Multipliers containing at least $k$ prime factors in $I$ with repetition are covered by ordered products $e$ of $k$ such primes. Each contributes at most $F/e$ by using $ex$ in the definition of $F$. Nonordinary terms are covered by $B$. The table therefore forces an ordinary transition increasing $\rho_c$ strictly with $\Omega_I(r)\le k-1$.

Move to the maximum in the resulting $\rho_a$ class. This preserves $\rho_c$ and $\Omega_I$. In at most $C_c-1$ steps a representative above $q/D$ is reached. The total increase of $\Omega_I$ is at most $(k-1)(C_c-1)$. There are at most $D$ possible terminal representatives, so all starting values lie in at most $D$ intervals of this integer length. Along a divisibility chain at $\rho_a$ either $\rho_c$ or $\Omega_I$ must increase at every step. This proves the recurrence

$$
 C_a=C_c+D\big((k-1)(C_c-1)+1\big).
$$

In particular $C_3<2^{52}$. For $x\notin T$, $N_x\le B(180,1/4,14.1)<0.65$. The strict gap from $2/3$ is sufficient in the next step.

## The borderline prime three

For each occurring pair $(t,j)=(\rho_3(x),v_3(x))$ let $x_j$ be its largest representative, with $t$ implicit. Set $x=x_j$. Let $d$ be the least $v_3(y)-j$ among $y\in A$ for which $\rho_3(y)$ is a proper multiple of $t$ and $v_3(y)\ge j$, or infinity if there is no such $y$.

Ordinary strict multiples remaining at $t$ have labels $3^i2^l$ with $i\ge1$, $l\ge0$, by maximality. The reciprocal sum of all these possible labels is exactly one. Let $\Delta$ be the missing mass. Every ordinary transition changing $t$ has label divisible by $3^d$, so its class of transitions contributes at most $F3^{-d}$ by using $a=3^dx$ in the definition of $F$, or zero if $d=\infty$. Therefore

$$
 \Delta\le1-H_x+N_x+F3^{-d}.
$$

If $x_{j+1}$ is absent or below $3x$, then $\Delta\ge2/3$. Otherwise let $l_0$ be the first integer $l\ge0$ with $3\cdot2^lx>x_{j+1}$. The missing tail at $i=1$ gives $\Delta\ge2/(3\cdot2^{l_0})\ge x/x_{j+1}$.

For $x\notin T$ and $d\ge2m$ the bound $N_x<0.65$, together with $1-H_x<0.001$ and $F3^{-d}<0.001$, gives $\Delta<2/3$. Hence we can advance to $x_{j+1}\ge3x$. If $\alpha\le2^{-4m}$, take price $2^{-2m}$ in the first estimate for $N_x$. Then

$$
 \Delta\le2^{-2m}+2\sqrt{b/q}+(b+4F+20)2^{-2m}+F3^{-2m}<2^{-m}.
$$

Here $b=1$, $m=2^{82}$ and $F<14.1$. Thus each such step multiplies the representative by at least $2^m$.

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

## Retaining a finite set of transitions

Use the following parameters for the unit budget.

$$
 W=100,\quad J=204,\quad L=614,\qquad
 h=L+6+\left\lceil\log_2(100(U+1)^{1600})\right\rceil,\quad R=2^h.
$$

Here $h\le V$ since at $U=m^2$ we have $L+7+7+1600\cdot165<2^{82}$, and the continuous upper bound divided by $U$ decreases thereafter. By the cardinality estimate $|A|/R\le2^{-L-6}$. Thus $1-H_x+|A|/R\le2^{-2m}+2/\sqrt q+2^{-L-6}<2^{-L-3}$. This proves the first graph condition. Since $N_x<0.65$ outside $T$, some retained ordinary transition is available at each such vertex. Strict increase gives the required paths to $T$. Finally $160\cdot180^3\cdot2^{52}<2^{82}$, so the comparison that follows is applicable.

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

## Exact classification at the unit budget

We have proved the existence of a complete cycle. Let its length be $k$ and smallest representative $a$. Since $q\mid2^k\pm1$ we have $k\ge12$, and $a\le q/k$. List inverse doublings $x_0,\ldots,x_{k-1}=a$. By minimality,

$$
 x_0=(q-a)/2,\qquad x_i=x_{i-1}/2+e_i,\qquad e_i\in\{0,q/2-x_{i-1}\}.
$$

The sum on the cycle is $(q-a)(1-2^{-k})+\sum_{i=1}^{k-1}2(1-2^{i-k})e_i$. The first term is at least $q-a-1$ since $q-a\le2^k$. We have $x_1=(q\pm a)/4$. At the first nonzero $e_i$ with $i\ge2$, $x_{i-1}\le(q+a)/4$, so the additional cost is at least $(q-a)/4>a+1$, impossible. Thus $2^ka=q\pm a$, whence $a=1$ by coprimality.

The cycle has representatives $|2^j|_q$, $0\le j<k$. Their sum is $q-1$ for $q=2^k-1$ and $q-2$ for $q=2^k+1$. Since one and two already occur, no other vertex fits. The return time is exactly $k$ since $1<2^j<q-1$ for $1\le j<k$. All rows coincide. For $t=\pi/q$, telescoping $\csc u=\cot(u/2)-\cot u$ gives

$$
 \sin t\sum_{j=1}^{k-1}\csc(2^jt)=
 \begin{cases}1,&q=2^k-1,\\2\cos t-1,&q=2^k+1.\end{cases}
$$

The plus case is deficient by at most $\pi^2/q^2<2^{-2m}$. This proves both directions of the classification. At threshold one exactly the minus family remains.

## Equality for the original exponents

Suppose cancellation holds with positive exponent sum at most $q$. A complementary pair leaves no room for another term. In that case multiplication by the two denominators gives $v_1\equiv v_2+u_1\bmod q$. Otherwise the absolute representatives are distinct, $S_x\ge1$ and the unit-budget classification just proved gives the minus family. At exponent $h=u_i^{-1}$, divide all conjugated terms by term $i$. Every other normalized term is negative real by equality. A successor $u_j\equiv-2u_i$ would contribute

$$
 -\frac{\exp(\pi i(2h(v_j-v_i)+3)/q)}{2\cos(\pi/q)},
$$

impossible by parity. Thus all steps are positive doublings, so summing the congruences gives $\sum u_i\equiv0\bmod q$. The total must be $q$. Starting from the absolute representatives of total $q-1$, the only change of sign increasing the total by exactly one replaces $(q-1)/2$ by $(q+1)/2$. The exponents are therefore the powers of two from one through $2^{k-1}$. At a positive doubling the normalized term is $-\zeta^{h(c_j-c_i)}/(2\cos(\pi/q))$ for $c_i=v_i-u_i/2$. Thus all $c_i$ coincide. Conversely these choices cancel by the telescoping identity given above. The proof covers the stated large moduli and leaves an intermediate range.

## Reproducing the constants

Run the following in the code directory. The first Node.js program checks the chain bounds with reduced integer fractions. The second uses a separate prime sieve, directed rounding at scale $10^{18}$ and a slightly larger final chain bound of 2770943616827516. Both allow $C=2^{52}$. The Python program verifies the height inequality and the endpoint of the logarithm estimate. These checks operate on the proof constants only.

```
node sharp-chain.cjs
node sharp-chain-check.cjs
python -B flat-comparison.py
```

## Attribution within the study

**A369 and A370.** Bounds on residual factors and chain length enter the spanning-forest estimate. The cutoff at 1,600 concerns a projection. The final double-exponential threshold leaves an intermediate range untreated.
