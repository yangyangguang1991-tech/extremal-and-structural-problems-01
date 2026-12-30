# Doubling cycles and denominator bounds for constant coverings

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W347 · First edition

The maximal-period argument gives a bound on the common denominator. A lower construction under relaxed constraints illustrates the role of complete doubling cycles.

## Scope of the combined argument

Avoiding a full doubling cycle does not impose the shifts and subset conditions of a covering. The exponent is fixed strictly below the cutoff before the size tends to infinity. The stronger comparison uses the auxiliary scale of Fan and Pollack.

## Articles and computations

The notation and programs in the main text follow A347. Each article below links to its complete argument, sources and reproduction instructions.

- [A347 · Lower bounds without a doubling cycle and denominators of constant covers](../../articles/PC-ESP-01-A347/README.md) · [Full text](../../articles/PC-ESP-01-A347/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A347/code/README.md)
- [A333 · Maximal periods and doubling cycles in the covering conjecture](../../articles/PC-ESP-01-A333/README.md) · [Full text](../../articles/PC-ESP-01-A333/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A333/code/README.md)

## Main text

**Results.** For any fixed $c<0.3368\log2$ with $c>0$ and every sufficiently large $n$, there are systems of $n$ rows with no complete doubling cycle and modulus greater than $\exp(n^{c/\log\log n})$. Every row reaches at least $77/72$. In the opposite direction any failure of the zero-sum implication below has subexponential modulus. Any nonbinary constant covering satisfying the hypotheses below has subexponential common denominator, even with several maximal periods. These deductions use the proof of [companion note PC-ESP-01-A345](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A345/paper.md) and the orbit argument of [companion note PC-ESP-01-A333](../../articles/PC-ESP-01-A333/paper.md), both given here.

## The extremal problem

Represent the units modulo $q$ up to sign by their least positive absolute residues $|u|_q$. For $n\ge3$ take $n$ distinct classes $X$, so $q\ge2n+1$. Set

$$
 r_{xy}=|yx^{-1}|_q,\qquad w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\qquad
 S_x=\sum_{y\ne x}w_q(r_{xy}).
$$

For $0\le\eta<1$ let $N_\eta(n)$ be the maximum modulus with $S_x\ge1-\eta$ in every row and no complete doubling cycle in $X$. Set the maximum to zero if empty. A complete cycle consists of all successive doubles of a unit class through its first return. No such cycle exists at even modulus. Other cycles are allowed. The question is motivated by [Graham and O'Bryant's reciprocal sine inequalities](https://arxiv.org/pdf/math/0407306#page=22), with no bound here on the sum of representatives.

Finiteness follows from $w_q(r)\le\pi/(2r)$ by concavity of sine. Each row admits a ratio at most $\pi(n-1)/(2(1-\eta))$. Choosing one edge per vertex gives a directed cycle. The product of its labels exceeds one and is $\pm1$ modulo $q$, bounding $q$ in terms of $n,\eta$ only. We use natural logarithms except where a base is indicated.

## Superpolynomial growth at zero error

For every fixed $0<c_0<0.3368\log 2$ and all sufficiently large $n$ we prove

$$
 N_0(n)\ge\exp\left(n^{c_0/\log\log n}\right).
$$

In particular $c_0=0.233$ works. We detail the size quantifier in the arithmetic input.

**Choosing the modulus.** The older route uses [Adleman, Pomerance and Rumely, Theorem 3](https://math.dartmouth.edu/~carlp/PDF/paper37.pdf#page=24) and [Pelikan, Pintz and Szemeredi, equation (1.4)](https://publi.math.unideb.hu/paper/603/download/10_5486_PMD_2000_2339.pdf#page=2). For large integers $Y$ there is a $D$ with $\log D\le2.302\log\log Y\log\log\log Y$ and $\prod_{p-1\mid D}p>\sqrt Y$, over primes $p$. With $A=n^{c_0/\log\log n}$ and $Y=\lceil e^{4A}\rceil$ this gives $D^2=o(n)$ for $c_0<1/4.604$. The construction below then applies after omitting two and three.

For the sharper exponent use the unconditional proof of [Fan and Pollack, Section 3, pages 7 to 9](https://arxiv.org/pdf/2510.14167#page=7). Their Theorem 1.1 states an infinitely-often result. We need the estimate **before** the change from the auxiliary size parameter to the particular integer produced by averaging. In their notation let $\theta=0.4736$, let $u$ maximize their (3.12) and put $Y=x^{u+1-\theta}$. Write $f=f_\theta(u)>0.6736\log2$. For each sufficiently large real $x$, the comparison immediately after their (3.15) gives an integer $D$ with

$$
 D\le Y^{1+o(1)},\qquad
 \#\{p\text{ prime}:p-1\mid D\}
 \ge\exp((f+o(1))\log Y/\log\log Y).
$$

For clarity, their admissible divisors are constructed at the prescribed $x$ in (3.13) through (3.18). The exceptional prime is removed at that scale. The pairs counted there produce multiples of a common integer $k$, with size bounded by $Y x^\epsilon\exp(O(\log x/(\log\log x)^2))$, where $\epsilon=(\log\log x)^{-1/2}$. The lower bound for the total number of pairs has factor $Y x^\epsilon/k$ times the exponential in the display, with smaller logarithmic errors absorbed in $o(1)$. Division by the number of possible multiples cancels the factor $Y x^\epsilon/k$. At a fixed product $m(p-1)$ the prime determines $m$ and the divisor in their count is determined by the gcd condition. This is the averaging step on [page 8](https://arxiv.org/pdf/2510.14167#page=8). It makes no selection of a sparse subsequence of the initial scales.

Choose $c_0/(0.6736\log2)<\alpha<1/2$ and set $Y=n^\alpha$ using the corresponding $x$. Then $D^2=o(n)$. The product $q$ of all primes $p\ge5$ with $p-1\mid D$ satisfies $\log q>n^{c_0/\log\log n}$ for all large $n$ by the strict inequality in the exponent. This grows faster than every fixed multiple of $\log n$.

## Breaking every doubling cycle

In $G=(\mathbb Z/q\mathbb Z)^\times/\{\pm1\}$ let $H$ be generated by two and three, $h=|H|$, and $b$ the order of two in $G$. The modulus is squarefree. Fermat's theorem at each prime and the Chinese remainder theorem show that all orders divide $D$, whence $h\le D^2=o(n)$. Also $b\ge\log_2(q-1)\to\infty$. As $p-1\ge\sqrt p$ for $p\ge5$, $|G|\ge\sqrt q/2$, enough to choose the following cosets.

Take $k=\lceil n/(h-h/b)\rceil$ distinct cosets of $H$ with union $U$, $m=kh$. Then $m(1-1/b)\ge n$ and $m<n/(1-1/b)+h$, so $m/n\to1$. Let

$$
 F=\{2,3,4,6,8,9,12\}.
$$

For $q>24$ these are distinct nonidentity classes and $xF\subset U$ for every $x\in U$. Choose deletions whose pairwise ratios avoid $FF^{-1}$. This ensures that at most one point of each $xF$ is lost.

First remove one point from each of the $m/b$ doubling orbits. At an unprocessed orbit $O$, for each $a\in FF^{-1}$ only a deletion in $a^{-1}O$ can forbid a position through multiplication by $a$. At most one such deletion has been made there. Thus at most 49 positions are forbidden and $b>49$ eventually. Next remove any further admissible points until exactly $n$ remain. Each deletion forbids at most 49 positions including itself and $m-n=o(m)$. No deletion can restore a complete orbit.

Each surviving row contains all but at most one of the indicated contributions. Using $|\sin(rt)|\le r|\sin t|$ gives

$$
 S_x\ge\sum_{r\in F}1/r-1/2=(113-36)/72=77/72.
$$

This gives the asserted lower bound without any phase or subset restriction.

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

## A complete orbit for direct exponents

Suppose the implication fails and $X$ contains a complete doubling cycle of length $s$. Then $q$ is odd, $s\ge3$, and $q\mid 2^s\pm1$. Scaling the exponents by a unit, with the corresponding automorphism applied to the entire identity, gives signed powers $2^j$ for $0\le j<s$. As proved in the complete-orbit appendix the subset sums traverse the integer interval from minus the negative magnitude to the total positive magnitude. Only zero can be a multiple of $q$, so $2^s\le2q-2$ by parity. Since $2^s\pm1$ are odd, the divisibility forces $q=2^s\pm1$.

At least $q-1$ residues occur. Two outside exponents are impossible because the negative of one must be represented by a subset of the orbit. For a single outside exponent, its row consists of a full doubling orbit of ratios missing both one and two. The estimate in the complete-orbit appendix, including its small-modulus comparisons, uses only those properties and proves that the row sum is below one. Thus the original orbit is the entire list.

The exact row sum computed in that appendix excludes $q=2^s+1$ and equals one when $q=2^s-1$. Equality in the triangle inequality means that after conjugating by $a=u_i^{-1}$ and dividing by term $i$, each other term is negative real. If the next actual exponent is $u_j\equiv-2u_i\bmod q$, the corresponding ratio is

$$
 \zeta^{a(v_j-v_i)}\frac{1-\zeta}{1-\zeta^{-2}}
 =-\frac{\exp(\pi i(2a(v_j-v_i)+3)/q)}{2\cos(\pi/q)} .
$$

Its being negative real would force the odd integer in the exponent to be divisible by $2q$. Every step is therefore positive doubling and the total exponent sum vanishes, a contradiction. This argument has no size bound.

## Consequence for the cancellation problem

With no nonempty zero-sum subset, the cancellation identity just considered forces $n\ge3$ distinct classes satisfying the row inequalities. The argument for direct exponents and the orbit estimates below exclude every complete doubling cycle. Hence a failure of the stated implication satisfies $q\le N_0(n)$. It follows that $\log q=o(n)$ along any sequence of failures with $n\to\infty$. In particular for each fixed $\epsilon>0$, the implication holds at $q\ge\exp(\epsilon n)$ for sufficiently large $n$. No finite enumeration of the cases through twenty is required.

## A common denominator with many maximal periods

Use the setting of the complete-orbit appendix with $Q$ for the common denominator. Let $\mathcal M$ be the distinct maximal reduced periods and let $t_d$ be the number of occurrences of $d$. The Fourier calculation there gives $t_d\ge3$ and applies the row condition at modulus $d$ to the inverse classes of the corresponding reduced numerators. A full orbit in any group would give a full orbit after inversion, forcing the entire covering to be binary. Hence in any nonbinary covering $d\le N_0(t_d)$ for all $d\in\mathcal M$.

For $\epsilon>0$ choose $t_0$ with $N_0(t)\le e^{\epsilon t/2}$ for $t\ge t_0$. Let $B$ be the maximum of one and the finitely many smaller values for $t\ge3$, and put $L=\operatorname{lcm}(1,\ldots,B)$. The gcd condition on the original numerators implies that the least common multiple of all reduced periods is $Q$. Each divides a maximal period. Therefore

$$
 Q=\operatorname{lcm}_{d\in\mathcal M}d
 \le L\prod_{d:\ t_d\ge t_0,\ d\in\mathcal M}d
 \le L\exp\left(\tfrac{\epsilon}{2}\sum_{d\in\mathcal M}t_d\right)
 \le L e^{\epsilon m/2}.
$$

All small groups together cost at most one fixed factor $L$, irrespective of their number. Thus $\log Q=o(m)$ along nonbinary covers as $m\to\infty$. No effective threshold is furnished. The row construction alone cannot give a counterexample to either original question, since it does not supply phases or the required subset conditions.

## Verification

Run the following in the code directory.

```
node 172-places.cjs
node 172-construct.cjs
node 172-check.cjs
python -B block-rows.py
```

The local arithmetic program checks 3096 height examples by integer products. The construction program deletes points from seven unions of cosets and then verifies the surviving rows and all maximal doubling paths. The next program reads the stored construction table and checks local estimates and sixteen periodic interval examples. Its coarser gap bound and examples with consecutive exponents are auxiliary checks.

As a supplementary test, the Python program checks the positive-error construction of [A345](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A345/paper.md) for 104 choices including padding, with 23748 rows and 1280364 distinct terms counted within rows. It checks 2991 gap budgets by rational arithmetic. The proof of injectivity, the application of the Subspace Theorem and the uniform size quantifier in the prime estimate are analytic steps.

For the short orbits and the finite shift test in the last appendix also run the following command.

```
python -B orbit-check.py
```

## Appendix on the subexponential upper bound

We return to the row modulus $q$. Only the case of zero error is needed for the two applications.

## Keeping a connected set of rows

**Upper bound.** For each fixed positive integer $W$ and $0\le\eta\le3^{-W}/64$ we prove

$$
 \limsup_{n\to\infty}\frac{\log_2\max(1,N_\eta(n))}{n}\le\frac2W .
$$

Set $\tau=3^{-W}/256$, so $\eta\le4\tau$. It suffices to consider any sequence with $q\to\infty$ and $n\le C\log q$ for fixed $C>0$, as a violation would supply one. The bound

$$
 w_q(r)\le\frac{3q^2}{r(3q^2-5r^2)}\le\frac1r+\frac{3r}{q^2}\le\frac1r+\frac3{2q}
$$

follows from $\sin u\ge u-u^3/6$, $\pi^2<10$ and $(1+3z)(1-5z/3)\ge1$ on $[0,1/4]$. Thus each reciprocal sum is at least $1-5\tau$ eventually. Keep the directed edge $x\to y$ with label $r_{xy}$ exactly when

$$
 \sum_{z\ne x:\ r_{xz}\ge r_{xy}}1/r_{xz}\ge\tau .
$$

The deleted tail has sum below $\tau$. Each retained sum is at least $1-6\tau$ and every retained label is at most $(n-1)/\tau$. Any label with reciprocal at least $\tau$ is retained. Choose a strongly connected component $V$ with no outgoing edges to other components. It contains a cycle, and its rows retain this same lower bound.

## Short products representing vertices

On all of $X$ give each ordered pair a separate edge usable in either direction with cost $(\log r_{xy})^2$. Multiply by the label in the forward direction and divide in reverse. Both orientations of each ordered pair are available regardless of the preceding deletion. From $o\in V$ let $f(x)$ be the least cost of reaching $x$. Then $|f(z)-f(x)|\le(\log r_{xz})^2$.

For a retained edge $x\to y$ and any $t$ between $f(x)$ and $f(y)$, every $z$ in the defining tail has $|t-f(z)|\le2(\log r_{xz})^2$. Along a retained path from $o$ to $v\in V$, the intervals between successive values cover $[0,f(v)]$. Thus throughout this interval

$$
 \sum_{z\in X}\exp(-\sqrt{|t-f(z)|/2})\ge\tau .
$$

Each summand has integral eight on the whole line, by the substitution $u=\sqrt{|t-f(z)|/2}$. Integration gives $f(v)\le8n/\tau$. No disjointness of the tails is required.

Choose a shortest path in the cost graph to represent $x\in V$ by a positive rational $a_x\equiv\pm x/o\bmod q$. Write $B(z)=\sum_p |v_p(z)|(\log p)^2$. This function is subadditive on products, invariant under inversion and bounded by $(\log r)^2$ for an integer $r>0$. Hence $B(a_x)\le f(x)$. Each retained edge of $V$ supplies

$$
 b_e=a_xr_{xy}/a_y\equiv\pm1\pmod q,\qquad
 B(b_e)\le16n/\tau+(\log((n-1)/\tau))^2=O_{C,W}(\log q).
$$

All numerator and denominator factors are coprime to $q$. By the weighted height lemma proved below, all pairs $b_e,b_{e'}$ are multiplicatively dependent for sufficiently large $q$. The threshold is uniform over the pairs because the height constant is uniform.

## The common integer base

The product of the $b_e$ along a directed cycle equals the product of its labels and exceeds one. Thus the prime-exponent vectors lie on a common rational line and generate a nonzero cyclic group. Indeed take a primitive integral vector on the line and multiply by the gcd of the integer coordinates along that vector. Choose the corresponding positive rational generator $P>1$. A positive power is a cycle product and therefore an integer, so $P$ is an integer. Being a product of signed integer powers of the $b_e$, it satisfies $P\equiv\pm1\bmod q$ and $P\ge q-1$. Every retained edge of $V$ belongs to a directed cycle. Its label has no prime divisor outside those of $P$.

Take the largest prime $p\mid P$ and maximize over $x\in V$ the quantity

$$
 F(a_x),\qquad F(z)=\log z-\frac{\log P}{v_p(P)}v_p(z).
$$

For every retained outgoing label $r$ at this vertex, $F(r)=F(a_y)-F(a_x)\le0$. Hence $p\mid r$. If $p\ge5$ the distinct labels give a reciprocal sum at most

$$
 \frac1{p-1}\prod_{\ell<p,\ \ell\text{ prime}}(1-1/\ell)^{-1}\le3/4 .
$$

At five the expression is $3/4$, and at successive primes $p,p'$ its ratio is $p/(p'-1)\le1$. This contradicts the retained lower bound. With only the prime three the sum is at most $1/2$. With only two some row must lack a double, again giving at most $1/2$. It follows that $P=2^\alpha3^\beta$ with $\alpha,\beta\ge1$. Every retained label in $V$ is of the form $2^d3^j$, $d,j\ge0$.

## A bound on the sum of the gaps

Write $c=\log_2 3$, $L=\lceil cW\rceil+2$, and take $q>6\cdot2^L$. For $x\in V$ let $g_x$ be the least $d$ with $1\le d<L$ and retained label $2^d$, or $L$ if none exists. Call the latter vertices terminal. There is a terminal vertex, since otherwise the selected pure powers of two would give a cycle whose product cannot be a power of $P$.

Fix $x$ and abbreviate $g=g_x$. The potential labels divisible by three have total reciprocal sum $\sum_{j\ge1,d\ge0}3^{-j}2^{-d}=1$. The possible pure powers of two start no earlier than $2^g$ and sum to $2^{1-g}$ in reciprocals. Thus the total missing reciprocal mass from these two particular lists satisfies

$$
 \sum_{\substack{j\ge1,\ d\ge0\\3^j2^d\text{ absent}}}3^{-j}2^{-d}
 +\sum_{\substack{d\ge g\\2^d\text{ absent}}}2^{-d}
 \le 2^{1-g}+6\tau .
$$

Absence means that the indicated integer is not a retained label, including values beyond the range of the row. In particular at a terminal vertex all $3^j$ for $1\le j\le W$ occur, since $2^{1-L}+6\tau<3^{-W}$.

Let $u_x$ count the retained labels $3\cdot2^d$ with $0\le d<g_x$. The targets of all these labels over all vertices are distinct. Indeed a collision with $d>d'$ implies $x'=|2^{d-d'}x|_q$. This is a pure power with exponent strictly between zero and $g_x$, whose reciprocal is above $\tau$, forcing its retention. Equal exponents force equal sources. Consequently $\sum_x u_x\le |V|$.

**Accounting for two missing labels.** Multiply the missing-mass inequality by $2^g$. The budget is $2+6\tau 2^g<2+1/3$ since $2^L<8\cdot3^W$. Among the $g$ labels just counted the costs of missing terms in increasing order are $2/3,4/3,8/3,\ldots$. At most two can be missing. If two are absent, their total cost is exactly two. The remaining budget is strictly below $1/3$, so the labels

$$
 2^g,\quad 2^{g+1},\quad 3\cdot2^g
$$

are all present, with respective costs $1,1/2,1/3$. At $y=|2^gx|_q$ the second and third of those targets supply labels two and three, both automatically retained. Thus $g_y=u_y=1$.

The assignment of such $x$ to $y$ is injective. A collision with $g_x>g_{x'}$ forces a retained power $2^{g_x-g_{x'}}$ at $x$, contradicting minimality or terminal status. Equal gaps give equal sources. No image is itself a source missing two labels. In the sum of $g_x-u_x$ each value two can therefore be paired with a distinct zero. All other values are at most one. We obtain

$$
 \sum_{x\in V}g_x\le |V|+\sum_{x\in V}u_x\le2|V|.
$$

## Covering a real period

Set $T=\log_2 P$. Place vertex $x$ at every position $\log_2 a_x+kT$ for integer $k$, and draw the half-open interval $[s,s+g_x)$ from each position $s$. Following an edge of label $r$ adds $\log_2 r$ and lands on a position of its target since $b_e$ is a power of $P$.

Fix real $t$. Among terminal positions no greater than $t-cW$ take the last, say $s$. Such a maximum exists by periodicity and finiteness. The forced powers of three give $W$ initial positions $s+cj\le t$, $1\le j\le W$. Move from each position along the chosen power of two to the right endpoint of the current interval whenever the interval does not contain $t$. At a terminal position strictly beyond $s$ and at most $t$, the choice of $s$ implies that the position exceeds $t-cW$. Its interval has length $L>cW$ and contains $t$. Otherwise every step advances by at least one without passing $t$, so each walk stops. The final positions differ modulo one because the advances are integral and $c$ is irrational.

Every real point is therefore covered at least $W$ times. Integrating over one period gives

$$
 W\log_2(q-1)\le WT\le\sum_{x\in V}g_x\le2n.
$$

This proves the upper bound. For $\eta=0$ we may first take the limit in $n$ with $W$ fixed, then let $W$ tend to infinity. No uniform effective threshold in $W$ is needed.

## A weighted height lemma

For a positive rational $z$ define

$$
 B(z)=\sum_p |v_p(z)|(\log p)^2.
$$

Logs are natural. The function is subadditive under multiplication, invariant under inversion and at most $(\log r)^2$ on positive integers $r$.

**Lemma.** For fixed $K>0$ and sufficiently large $q$, let $u,v$ be positive rationals with numerators and denominators coprime to $q$. If $u\equiv v\equiv1\bmod q$ and $B(u)+B(v)\le K\log q$, then $u^a v^b=1$ for some integers $a,b$ not both zero. Each congruence may independently have sign minus, by applying the lemma to the squares with $2K$.

This is an application of the Subspace Theorem. Related general results on greatest common divisors appear in [Corvaja and Zannier](https://arxiv.org/abs/math/0311030) and in [Xiao on almost units](https://arxiv.org/abs/2110.01751). We give the reduction with the exceptional sets included. We do not claim a new form of the underlying theorem.

## Normalizations

Use the usual absolute value and $|p|_p=p^{-1}$. Write $\|Y\|_w=\max_i|Y_i|_w$, $h(Y)=\sum_w\log\|Y\|_w$ and $h(z)=h(1,z)$ for scalars. For fixed finite $S$ containing infinity and $m\ge2$ independent rational forms $L_{w,i}$ in $m$ variables at each $w\in S$, put

$$
 \mathcal D(Y)=\sum_{w\in S}
 \left(m\log\|Y\|_w-\sum_{i=1}^m\log|L_{w,i}(Y)|_w\right).
$$

By the [Subspace Theorem as stated by Xiao, Theorem 2.1](https://arxiv.org/pdf/2110.01751#page=8), with projective dimension $m-1$, the condition $\mathcal D(Y)\ge(m+\epsilon)h(Y)$ for fixed $\epsilon>0$ puts the nonzero rational vectors in finitely many proper rational subspaces. For the finite-place version compare [Schlickewei's theorem in Evertse's notes](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1). Scale to primitive integral coordinates, so the norms at finite places are one. Use a smaller positive exponent to accommodate a strict inequality, treating bounded projective height separately. A vanishing form itself supplies a hyperplane. Finitely many choices of bases can be handled by taking a union.

Suppose there is a sequence of multiplicatively independent counterexamples with $q\to\infty$. Take $S$ to include all primes up to $R$. Write

$$
 H=h(u)+h(v),\quad E=\sum_{p\notin S}(|v_p(u)|+|v_p(v)|)\log p,\quad A=K/\log2.
$$

Then $H\le A\log q$ and $E\le K\log q/\log R$. Thus we can fix $S$ before passing to the limit so that $E$ is any prescribed small fraction of $\log q$.

## Obtaining a polynomial relation

Fix $d\ge2$ and list $z_j=u^i v^k$ for $0\le i,k\le d$ with $z_0=1$, $m=(d+1)^2-1$. All values are distinct. For $Y=(z_j-1)_{j=1}^m$ we have $h(Y)\le dH+\log2$ by bounding each monomial locally, paying a factor two for subtraction at infinity. Factor $q=q_S q_o$ according as its prime powers are in $S$ or outside. For $p\mid q$ every difference of the monomials has absolute value at most $|q|_p$. Estimating outside $S$ gives

$$
 \sum_{w\in S}\log\|Y\|_w\ge h(Y)+\log q_o-dE .
$$

At each $w\in S$ choose $\ell$ minimizing $|z_\ell|_w$ and take the $m$ forms $z_j-z_\ell$ for $j\ne\ell$. They are an invertible change from differences based at zero. The absolute value of each is bounded by $|z_j|_w$ at finite places and $2|z_j|_w$ at infinity. At $p\mid q_S$ we gain the extra factor $|q|_p$ since all monomials are units there. Consequently

$$
 \sum_{w\in S}\sum_{j\ne\ell(w)}\log|z_j-z_{\ell(w)}|_w
 \le -m\log q_S +m\log2+(m+1)dE+dH.
$$

Indeed the product formula bounds the sum of the logs of all monomials on $S$ by $(m+1)dE$. Omitting the smallest at each place costs at most $dH$ by summing the positive parts of the logs of $1/u$ and $1/v$. Hence

$$
 \mathcal D(Y)\ge m h(Y)+m\log q-dH-(2m+1)dE-m\log2 .
$$

This uses both factors of $q$. Choose $d$ so large that $dA\le m/4$, then choose $R$ so large that $(2m+1)dK/\log R\le m/4$. For large $q$ the excess over $mh(Y)$ is at least $(m/3)\log q$. The height bound permits a fixed positive $\epsilon$. On an infinite subsequence there is therefore a fixed nonzero rational relation on the differences, hence a fixed nonzero polynomial relation on $u,v$.

## Eliminating the exceptional relation

Among all such relations valid on an infinite subsequence choose one with as few monomials as possible. Combine equal powers and write $\sum_{i=1}^k t_i=0$ with $t_i=c_i u^{a_i}v^{b_i}$ and $c_i\in\mathbb Q^\times$. For $k=2$ a ratio of distinct monomials is constant and congruent to one modulo unbounded $q$. The difference of its reduced numerator and denominator must vanish, contradicting independence.

Otherwise take $D\ge1$ bounding all exponents and put $T=(t_1,\ldots,t_k)$, $Y'=(t_1,\ldots,t_{k-1})$, $m'=k-1$. We have

$$
 \log q-O(1)\le h(T),\qquad h(Y')\le h(T)\le DH+O(1).
$$

For the lower bound the ratio of two distinct monomials is unequal to one yet congruent to it. Its reduced numerator and denominator differ by at least $q$. Fixed coefficients change this height by a bounded amount, and the height of a coordinate ratio is bounded by the vector height.

Enlarge $S$ to include all primes of the $c_i$ and ensure $2kDE\le(\log q)/4$. At each place omit a term of maximum absolute value. The remaining $m'$ terms are independent forms on $Y'$ because $t_k=-\sum_{i<k}t_i$. The product formula and the bounds outside $S$ give

$$
\begin{aligned}
 \sum_{w\in S}\sum_i\log|t_i|_w&\le kDE,\\
 \sum_{w\in S}\log\|T\|_w&\ge h(T)-DE,\\
 \sum_{w\in S}\log\|Y'\|_w&\ge h(Y')-DE.
\end{aligned}
$$

Subtract the second sum from the first to estimate the forms. Thus $\mathcal D(Y')\ge m'h(Y')+h(T)-2kDE$. For large $q$ the excess is at least $(\log q)/2$. Applying the theorem again gives a fixed relation on at most $k-1$ terms along an infinite subsequence, contradicting minimality. The lemma follows without a squarefree restriction or a lower bound on the least prime of $q$. This proof supplies no effective starting modulus.

## Appendix on the complete doubling orbit

The following proof restates its hypotheses and uses local notation.

**Result.** For a constant covering by rational Beatty sets satisfying the irreducibility hypothesis below, one complete doubling orbit at a maximal period forces the binary form. The number of sets is unrestricted. The argument requires the entire orbit.

## Statement and attribution

We use the covering version of [Graham and O'Bryant, Conjecture 1.4](https://arxiv.org/pdf/math/0407306#page=7). It allows multiplicity greater than one. Compare the partition theorem reported by [Hu Tan and Ying Zhang](https://arxiv.org/abs/2609.01570). The Fourier approach and the covering question belong to the preceding literature. This note develops a sufficient condition and a quantitative constraint on three phases.

Let $m,q\ge3$, let the $a_i$ be distinct integers in $(0,q)$ with $\gcd(q,a_1,\ldots,a_m)=1$, and let $r_i$ be integers. Write

$$
B_{a_i,r_i}^q=\{\lfloor jq/a_i\rfloor+r_i:j\in\mathbb Z\}.
$$

Suppose each integer lies in equally many sets and no nonempty proper subcollection has numerator sum divisible by $q$. Put $g_i=\gcd(a_i,q)$, $d_i=q/g_i$, $b_i=a_i/g_i$. Call an occurring period $d$ maximal if no proper multiple occurs. Write $T=\{i:d_i=d\}$ and $t=|T|$. For a unit $b$ modulo $d$ write $\langle b\rangle$ for the class up to sign.

Assume that for some maximal period, the classes in $T$ include the distinct classes of $u,2u,\ldots,2^{s-1}u$ for a unit $u$, with $2^s\equiv\pm1\pmod d$. Then $m=t=s$, $q=d=2^m-1$, and after reordering there are a unit $\delta$ modulo $q$ and an integer $\gamma$ with

$$
a_i\equiv\delta\,2^{m-i},\qquad r_i\equiv\gamma-\delta^{-1}2^{i-1}\pmod q .
$$

Conversely these parameters give a constant cover. The stronger equality $q=2^m-1$ is consistent with the order condition in the covering conjecture. If $q$ were a proper divisor of $2^m-1$, the binary expansion of $q$ would give a forbidden proper sum for the predicted numerators.

## The Fourier conditions

Use $[z]_d$ for the least nonnegative residue. Membership of $x$ in the $i$th set is equivalent to $[-b_i(x-r_i)]_{d_i}<b_i$, by asking whether the half-open interval from $b_i(x-r_i)/d_i$ to $b_i(x-r_i+1)/d_i$ contains an integer. Put $\xi=\exp(2\pi i/q)$. Summing the geometric progression of the $b_i$ selected residues and its $g_i$ repetitions, then cancelling $1-\xi^{-j}$, gives for $1\le j<q$

$$
\sum_{i:g_i\mid j}\frac{g_i\xi^{jr_i}}{1-\xi^{-j b_i^{-1}}}=0.
$$

The inverse is taken modulo $d_i$. Vanishing of all nonconstant Fourier coefficients is equivalent to constant coverage. The multiplicity is $\sum_i a_i/q$. Simultaneous changes $a_i\mapsto [v a_i]_q$ and $r_i\mapsto v^{-1}r_i+w$ for a unit $v$ preserve the equations by permuting frequencies and multiplying by a common phase. They also preserve the subset condition, although multiplicity can change.

Take $j=(q/d)h$ for a unit $h$ modulo $d$. A term contributes just when $d\mid d_i$, so by maximality only $T$ remains. With $\zeta=\exp(2\pi i/d)$ we obtain

$$
\sum_{i\in T}\frac{\zeta^{h r_i}}{1-\zeta^{-h b_i^{-1}}}=0 .
$$

The reduced numerators in $T$ are distinct and none are complementary since $m\ge3$ and a complementary pair would give a proper zero sum. One term cannot vanish, and two cancelling terms must have equal absolute denominators, requiring equal or complementary numerators. Thus $t\ge3$. A nonempty subset of $T$ with reduced sum zero modulo $d$ must be the entire covering.

Label rows by reduced numerators $a$. Set $h=a$ and divide the equation by the term indexed by $a$. Then $1+\sum_{b\ne a} Z_{ab}=0$. For $v\equiv a/b\pmod d$ with $0<|v|<d$,

$$
\begin{aligned}
Z_{ab}&=\zeta^{a(r_b-r_a)}(1-\zeta^{-1})/(1-\zeta^{-v}),\\
|Z_{ab}|&=w_d(|v|)=\sin(\pi/d)/\sin(\pi |v|/d),\\
\theta_{ab}&=\arg Z_{ab}\equiv
\pi(2a(r_b-r_a)+v-1)/d+\pi 1_{v<0}\pmod{2\pi}.
\end{aligned}
$$

The least absolute representatives $R_{ab}$ are distinct in each row and are at least two. The triangle inequality gives $S_a=\sum_{b\ne a}w_d(R_{ab})\ge1$. For $1\le r\le d/2$,

$$
w_d(r)\le U_d(r)=\frac{3d^2}{r(3d^2-5r^2)}
\le V_d(r)=\frac1r+\frac{3r}{d^2}.
$$

Use $\sin x\ge x-x^3/6$, $\pi^2<10$ and $(1+3y)(1-5y/3)\ge1$ for $0\le y\le1/4$.

## Three phases

Suppose $d>4$, $a,b,c$ are distinct, $a/b\equiv v$, $b/c\equiv u$ with $v,u\in\{-2,2\}$, and $S_a,S_b<1+11/72$. We prove $u=2$. Let $\Delta_{ab}$ be the circular distance of $\theta_{ab}$ from $\pi$. Taking real parts gives

$$
\sum_{b\ne a}|Z_{ab}|(1-\cos\Delta_{ab})=S_a-1.
$$

Set $x=\Delta_{ab}$, $y=\Delta_{ac}$, $z=\Delta_{bc}$ and $E=11/72$. The sine multiple inequality gives weights at least $1/2,1/4,1/2$ respectively. Consequently

$$
(1-\cos x)/2+(1-\cos y)/4<E,\qquad (1-\cos z)/2<E.
$$

All three angles are below $6/5$, since $(6/5)^2/2-(6/5)^4/24>4E$. In this range $1-\cos h\ge11h^2/25$. Cauchy-Schwarz now gives

$$
(x+y+2z)^2<(\sqrt6+\sqrt8)^2\,25E/11<175/18<\pi^2.
$$

Use the representatives $vu,v,u$ in the phase formula. Because $a\equiv vb$ and $v$ is even,

$$
\theta_{ac}-\theta_{ab}-v\theta_{bc}\equiv
\pi(1_{vu<0}-1_{v<0})\pmod{2\pi}.
$$

If $u=-2$ this is $\pi$ modulo $2\pi$, but its distance from $\pi-\pi-v\pi\equiv0$ is at most $x+y+2z<\pi$. This proves the assertion.

## The orbit and its complement

The orbit hypothesis makes $d$ odd. Since $t\ge3$ we have $\varphi(d)\ge6$, hence $d\ge7$ and $s\ge3$. Normalize the orbit by multiplying the reduced numerators by $u^{-1}$. Their representatives are signed powers $\varepsilon_j2^j$. Write $M=2^s-1$ and let $P,N$ be the sums of the positive powers and the absolute values of the negative ones, so $P+N=M$. Reversing membership of every negative position identifies the subset sums bijectively with the consecutive integers from $-N$ to $P$.

If the orbit is the entire covering, this interval contains exactly two multiples of $d$, from the empty and full subsets. Otherwise it contains only zero. Thus $M\le3d-2$, and in the proper case $M\le2d-2$. Since $d$ divides $M$ or $M+2$ and both are odd, the possibilities are

$$
d=M,\qquad d=M+2,\qquad d=(M+2)/3.
$$

The last case requires that the orbit be the entire covering. The interval contains at least $d-1$ residues. If two further reduced numerators $y,z$ were present in $T$, at least one of $-y,-z$ would be represented. Adjoining the corresponding element gives a nonempty zero sum omitting the other one. Thus there is at most one further element.

Suppose there is one. Then $d=2^s\pm1$. In its row the ratios form another doubling orbit because the inverses of the original classes also form an orbit. The new orbit contains neither one nor two up to sign, since a predecessor of two would be one. Let its minimum be $R\ge3$ and write $r_j$ for the least absolute representative of $2^jR$, $0\le j<s$.

For $s\ge6$ we have $d/s\ge21/2$. The upper estimate by $V_d$ gives $S_y\le\sum_j1/r_j+3s/(2d)$. If $R\ge4s/3$ this is at most $3/4+1/7<1$. Otherwise the terms with $2^jR<d/2$ contribute at most $2/R$ to the reciprocal sum. For the rest let $k=s-j\ge1$. Since $2^kr_j\equiv\pm R$ and $2^kr_j>R$ by minimality, $2^kr_j\ge d-R$. Also

$$
2^k<2R\,2^s/d\le2R+2R/d<2R+1.
$$

The sum of these distinct powers of two is at most $4R-2$. We deduce

$$
S_y\le 2/R+(4R-2)/(d-R)+3s/(2d).
$$

The right side is convex in $R$ on $[3,4s/3]$. At the endpoints it is bounded respectively by $2/3+10/60+1/7$ and $1/4+32/55+1/7$, both below one. This contradicts the row condition.

For $s=3,4,5$ the possibilities are $7,9,15,17,31,33$. The first three have no spare unit class. At seventeen the extra orbit is $(3,6,5,7)$ and the sum of $U_d$ is below $0.995$. At thirty-one the orbits $(3,6,12,7,14)$ and $(5,10,11,9,13)$ give upper bounds $0.892$ and $0.684$. At thirty-three the orbit $(5,10,13,7,14)$ gives $0.687$. These rational comparisons exclude the remaining cases. Thus $t=s$.

## Exact row sums and signs

Set $x=\pi/d$. All rows have the same sum $S=\sin x\sum_{j=1}^{s-1}1/|\sin(2^jx)|$. For $d=2^s\pm1$ the sines are positive. Telescoping $\csc h=\cot(h/2)-\cot h$ gives

$$
S=\cos x-\sin x\cot(2^{s-1}x)
=\begin{cases}1&d=2^s-1,\\ 2\cos x-1&d=2^s+1.\end{cases}
$$

The second value is too small. In the first case the three-phase argument makes each successive ratio, oriented from a double to its predecessor, positive two. Each edge occurs as the second edge of a triple. The reduced numerators therefore sum to a unit times $2^s-1$, zero modulo $d$. The orbit must be the full covering.

In the third case $d=(2^s+1)/3$, $s$ is odd. Only the last sine is negative. Telescoping the positive terms and adding the absolute last term gives

$$
S=\cos x-\sin x\cot(3\pi/4-x/4)+\sin x\sec(x/2)<1+2\pi/d .
$$

For $s\ge7$ we have $d\ge43$ and $2\pi/d<11/72$. Again every ratio must be positive two, impossible since $2^s\equiv-1\pmod d$.

The only remaining case is $s=5,d=11$. The entire covering is present, so the common divisor hypothesis forces $q=d$. Reverse signs if necessary so that $P>N$. Then $P-N=11$ and $P+N=31$, giving $N=2+8$. The normalized numerators are $1,3,4,5,9$ and the multiplicity is two. Fix the shift for four at zero. The first three sets to examine are

$$
\{0,2,5,8\},\qquad r+\{0,2,4,6,8\},\qquad h+\{0,3,7\}.
$$

Their total indicator must equal one plus the indicator of the two positions missed by nine, minus the singleton indicator. Thus no point can have multiplicity three and at most two can be double. If two are double their cyclic distance must be five. Testing only the multiplicity bounds for $0\le r,h<11$ gives these shifts and distances.

$$
(1,3,2),(1,10,3),(4,0,3),(4,7,2),(6,4,3),(7,3,2),(9,7,2),(10,6,3).
$$

All have two double points, never at distance five. This eliminates the third case.

## Recovering the shifts

Now every period is $d$. The common divisor condition gives $q=d$. Normalize the numerators to $2^{m-i}$ and set $r_1=0$ by translation. Their sum is $q$, so the normalized covering is a partition. The first set covers zero and every odd residue through $q-2$. At step $i\ge2$ put $L=q+1$ and $h=2^{i-1}$. Inductively the available residues are $h,2h,\ldots,L-h$. The numerator is $L/(2h)$.

If it exceeds one, the first two residues before reduction are $r_i$ and $r_i+2h-1$, with $0\le r_i<q$. The first is a positive multiple of $h$. The second must strictly exceed $q$, since a smaller value is not a multiple of $h$ and equality gives zero. Hence $r_i>L-2h$, forcing $r_i=L-h$. For $1\le j<a_i$ the unshifted floor is $2hj-1$. The new residues are $(2j-1)h$, together with $L-h$. These are precisely the remaining odd multiples of $h$. The final singleton is forced as well.

This proves both existence and uniqueness in normalized coordinates. The normalized shifts are $1-2^{i-1}$ modulo $q$, and proper nonempty numerator sums lie strictly between zero and $q$. Inverting the unit and translation changes proves the displayed form and its converse. Covers without a complete doubling orbit in any maximal period group require a separate argument.

## Additional arguments and certificates

### [A333](../../articles/PC-ESP-01-A333/paper.md)

### Finite verification

The companion program checks the small orbit estimates, numerical inequalities and finite shift table. The unbounded part uses the Fourier and phase arguments above.

## Attribution within the study

**A333 and A347.** The denominator proof uses a maximal-period orbit lemma with a finite check of small orbits. The lower construction omits phase and subset constraints and therefore does not produce nonbinary coverings.
