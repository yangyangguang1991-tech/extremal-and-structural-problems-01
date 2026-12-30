# Missing doubling successors and the Fibonacci modulus bound

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W343 · First edition

A large-modulus estimate is supplemented by two integer searches. Their output is a list of candidates for the subsequent orbit test.

## Scope of the combined argument

Each diagonal term equals one, so the off-diagonal sum must be at least one. The strict modulus threshold forces a complete doubling cycle. The numerator budget then leaves two sets of positive representatives. To classify a covering one must also use its Fourier phases and the hypothesis on proper subsets.

## Articles and computations

The notation and programs in the main text follow A343. Each article below links to its complete argument, sources and reproduction instructions.

- [A343 · A Fibonacci bound and the two numerator sets in the reciprocal sine problem](../../articles/PC-ESP-01-A343/README.md) · [Full text](../../articles/PC-ESP-01-A343/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A343/code/README.md)
- [A344 · Two integer searches for a missing doubling successor](../../articles/PC-ESP-01-A344/README.md) · [Full text](../../articles/PC-ESP-01-A344/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A344/code/README.md)

## Main text

**Theorem.** Let $n\ge3$ and let $p_i$ be distinct positive integers coprime to $q>(7/4)^n$, with sum at most $q$. Suppose each row satisfies

$$
 \sum_{i=1}^n\frac{\sin(\pi/q)}{|\sin(\pi p_k p_i^{-1}/q)|}\ge2 .
$$

Then $q=2^n-1$ and the numerator set is precisely one of the two choices

$$
 \{2^j:0\le j<n-1\}\cup\{a\},\qquad a=2^{n-1}\ \text{or}\ 2^{n-1}-1 .
$$

Both choices work. The respective sums are $q$ and $q-1$. At two terms a complementary pair would already suffice. The proof gives a second result without a numerator sum restriction. A missing doubling successor implies both a Fibonacci bound and the strict upper bound $(7/4)^n$ for the modulus.

[Graham and O'Bryant, Conjecture 5.2](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=20) imposes an upper bound on the numerator sum and suggests an ordinary residue set. The [public trureturing counterexample](https://www.trureturing.org/research/graham-obryant-inverse-sine-conjecture52-refutation/) replaces the largest power by its negative residue. Its family and the telescoping check are prior work. The question here is which other choices can occur. The sign issue concerns a necessary row test. A counterexample to that test's proposed conclusion does not supply a Beatty covering.

For the all-modulus result under a numerator budget see [companion note PC-ESP-01-A349](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A349/paper.md). The contribution of the argument here includes a bound for the unrestricted row problem, which also applies to multiple coverings. The calculations of [companion note PC-ESP-01-A344](../../articles/PC-ESP-01-A344/paper.md) and the orbit proof of [companion note PC-ESP-01-A333](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A333/paper.md) are included for independent reading.

## The unrestricted rows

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

## A Fibonacci estimate

Suppose $|2x|_q\notin X$ for some $x$. Scale this vertex to one and sort the representatives as $1=x_1<x_2<\cdots<x_n<q/2$. Thus $x_i\ge i+1$ for $i\ge2$. Let $H_i$ be the harmonic numbers with $H_0=0$, and set $F_1=F_2=1$, $F_{j+2}=F_{j+1}+F_j$. We prove

$$
 q\le(2H_{n-1}+7)F_{n+1}.
$$

In row $x=x_i$ write $r=|y/x|_q$, $rx=kq\pm y$. Multiplying by $q/x$, the contribution is at most $q/(rx)+3/(2x)$. The first term is at most $q/y$ and is equal to it if $x\mid y$. If $x\nmid y$ then $k\ge1$ and the term is below two. For $y<x$ the sum of the first terms is at most $2H_{i-1}$. Indeed for fixed $k\ge1$ the integer $r$ must be on one side or the other of $kq/x$ at distance less than one. Each side gives at most one $r$ and at most one $y$. Interlacing the corresponding bounds $1/k$ and $1/(k-1/2)$ gives $2/j$ for $j\ge1$.

Choose $E\ge2H_{n-1}+7$, $v_i=q/x_i+3/2$, and $T_i=E+\sum_{j=i}^n v_j$, with $T_{n+1}=T_{n+2}=E$. The key estimate is

$$
 v_i\le T_{i+2},\qquad 2\le i\le n .
$$

Prove it in increasing index order. At $i=n$ use the earlier-point bound and $3(n-1)/(2x_n)+3/2\le3$. Otherwise write $x=x_i$ and $y=x_{i+1}$. If $x\nmid y$, use row $x$ with $2H_{i-1}$ for earlier main terms and two for $y$. Their total error is at most $3i/(2x)\le3/2$, so the claim follows upon adding $3/2$.

If $x\mid y$, then $y\ge2x$. For $i=2$ use $3(v_2-3/2)\le q\le\sum_{j=2}^n v_j$ from row one and $v_3\le v_2$. This gives $v_2\le9/2+\sum_{j\ge4}v_j$. For $i\ge3$ put $b=x_{i-1}$. If $x\ge2b$ we have

$$
 2v_i-3/2\le v_{i-1}\le v_{i+1}+T_{i+2}
$$

by induction. As $v_i-v_{i+1}\ge q/(2x)>2$, this is enough.

When $b<x<2b$, examine row $b$. Its main contribution from $x$ is below two. If $b\nmid y$ the same holds for $y$ and $q/x\le q/b$. If $b\mid y$, subtract its contribution $q/y$ from $q/b$. The difference is at least $q/x$ since $y/b>y/x$ are integers. In both cases

$$
 v_i\le2H_{i-2}+4+3i/(2b)+3/2+\sum_{j\ge i+2}v_j\le T_{i+2}.
$$

Thus $T_i\le T_{i+1}+T_{i+2}$ for $i\ge2$ through $n$. Backward induction and row one yield $T_i\le E F_{n-i+3}$ for $2\le i\le n+1$ and $q\le T_2$. In particular

$$
 q\le E F_{n+1},\qquad \sum_{j=n-\ell+1}^n v_j\le E F_{\ell+2}\quad(1\le\ell<n).
$$

At $n=31$, $2H_{30}+7<15$ and $15F_{32}<(7/4)^{31}$ by integer comparison. Thereafter $F_{n+2}/F_{n+1}\le5/3$ since $[3/2,5/3]$ is stable under $t\mapsto1+1/t$. The coefficient grows by a factor at most $1+2/(7n)$. Their product is below $7/4$. Hence a missing double forces $q<(7/4)^n$ for $n\ge31$.

## The finite range

We exclude the same configuration for $3\le n\le30$ at $q>(7/4)^n$. Here $E=15$ is valid. The threshold is never integral. For $3\le n\le10$ start at $q=\lfloor7^n/4^n\rfloor+1$ and end at $15F_{n+1}$. Start with one, forbid two and choose the row with the smallest current sum of upper weights. Use the nonincreasing majorant

$$
 H(r)=\min_{1\le s\le r}\left\lceil10^7\frac{3q^2}{s(3q^2-5s^2)}\right\rceil .
$$

It bounds the scaled weight since the true weight decreases. Order new points by increasing unit ratio in that row. Each completion has a first new point in this order. Branch on it, keeping earlier choices forbidden for later siblings and restoring the marks on return. If the current ratio and the next $\ell-1$ ratios cannot fill the deficit with $\ell$ places left, no later choice can. Including banned points in this upper estimate is harmless.

The only surviving record is $n=4$, $q=11$, $X=\{1,3,4,5\}$. Its first row fails the following test.

For fixed $q$ a sharper bound used in the search is

$$
 w_q(r)\le\frac1{r(1-z/6+z^2/130)},\qquad z=10r^2/q^2.
$$

With $t=\pi r/q$, the alternating series bounds $\sin t/t$ below by $1-t^2/6+t^4(1/120-t^2/5040)$. The last coefficient is at least $1/130$ for $t^2\le z\le5/2$. The polynomial $1-u/6+u^2/130$ is decreasing there. Use $\sin(\pi/q)\le\pi/q$. Round the rational bound up at scale $10^7$ with integer division and take prefix minima in order of increasing ratio. This is safe since the true weights decrease.

At eleven, summing this bound over $3,4,5$ gives less than $0.985$. A second enumeration for sizes three through eight uses this sharper bound and increasing combinations starting at three. It prunes by the first row only, testing the other rows on completion. At size eight it visits 80893065 nodes. No list survives.

## Bounds uniform in the unknown modulus

Fix an integer $D\le q$. During the search only already selected representatives are constrained to be below $D/2$. Ordinary multiples $y=jx$ contribute at most $1/j+3j/D^2$ and also at most $1/j+C$ with $C=3/(2D)$. For a selected nonmultiple, $rx=kq\pm y$ with $k\ge1$, and $g=\gcd(x,y)$ divides $k$ since $x$ is a unit. Thus

$$
 w_q(r)\le \frac{x}{gD-y}+C\le\frac{x}{g(D-y)}+C .
$$

The first program uses the smaller expression capped at $1/2+6/D^2$ and the second uses the larger one. Any unselected nonmultiple has $rx\ge q-y>q/2$ and contributes at most $B_x=2x/D+C$. For the final $t$ points in increasing order the Fibonacci estimate bounds their total row contribution by $15x F_{t+2}/D$ for $t>0$, and zero for $t=0$. Indeed each scaled contribution is at most its corresponding $v_j$.

Let $s_x$ be one minus the upper bound for already chosen terms and let $\ell$ places remain, each with value at least $Y$ above the selected prefix. For the first $h$ of these places use

$$
 \sum_{i=0}^{h-1}\max(B_x,1/(j+i)+C),\qquad j=\lceil Y/x\rceil .
$$

To see this bound, order the multiples by quotient and put nonmultiples last. For the final $\ell-h$ places use the Fibonacci estimate. A deficit exceeding the combined bound rules out this $Y$ and all larger values. Try all splits. If a tested window already contains every possible next point, enumerate them in increasing order, or in the second version use bisection for the last possible point and visit the choices in reverse. Otherwise freeze the lower limit and switch to the next rule. Window widths affect only the switching point.

## Forced multiples after the prefix

Now ignore the relative order of new representatives. Whenever $s_x>\ell B_x$ with $\ell>0$, a contribution of at least $s_x/\ell$ is needed. It must come from a multiple, and the least added multiplier satisfies

$$
 j(s_x-\ell C)\le\ell,\qquad jx<D/2 .
$$

Thus even if a completion contains points beyond $D/2$ it can be explored starting with a smaller multiple. Mark previously tried least multiples at this level. Bound the best possible further contribution by summing the first available values $\max(B_x,1/j+C)$ in increasing quotient order. The alternate program recomputes all deficits and branches on inclusion or exclusion of a single least possible multiple. It may use a different row after the exclusion.

With no remaining places a positive deficit proves failure. In the absence of any forced step or contradiction the program stops with an unresolved case, even at full size. It also stops if a selected point violates the range condition. Neither event occurs.

$$
\begin{array}{l|c|c|r|r}
\text{search}&n&D&\text{scale}&\text{visits}\\\hline
\text{prefix}&11\text{ to }30&\lfloor(7/4)^n\rfloor+1&10^8&449793\\
\text{binary}&9\text{ to }30&\lfloor(7/4)^n\rfloor&10^7&696988
\end{array}
$$

The second count splits into 169848 prefix visits and 527140 further steps. The two searches share the Fibonacci argument. Integer powers and fixed-modulus fractions use arbitrary precision. The other ceilings are checked by verifying exact integer products on either side of the quotient. For example $15\cdot10^8 F_{32}<2^{53}$. No floating point sine evaluation determines an exclusion.

## What a complete cycle permits

Assume $q>(7/4)^n$. Every vertex has a double by the preceding proof. Thus $q$ is odd and doubling permutes the classes. All cycles have the same length $s$, the least positive integer with $2^s\equiv\pm1\bmod q$. Two cycles would give $q\le2^{n/2}+1<(7/4)^n$. The last inequality holds at three and persists since the left side grows by a factor below $\sqrt2$. The list is a single cycle.

Now take distinct positive units $p_i$ with $\sum_i p_i\le q$ and use $X=\{|p_i^{-1}|_q\}$. Since $n\ge3$, there is no complementary pair and every $p_i$ is below $q$. The row condition on $X$ is the original reciprocal sine condition with the diagonal one removed. Inverting reverses a cycle, so the least absolute representatives $r_j$ of the numerators also form a doubling cycle. Their sum $S$ is at most $q$.

A step takes $r$ to $2r$ below $q/4$, and to $q-2r$ above it. Begin a new segment just after each step of the second kind. There is at least one such step. With $h$ segments, initial values $c_j$ and lengths $l_j$, cyclically,

$$
 2^{l_j}c_j+c_{j+1}=q,\qquad S=hq-2\sum_j c_j,\qquad 3\sum_jc_j\le hq .
$$

Indeed the segment sum is $(2^{l_j}-1)c_j$. Hence $S\ge hq/3$ and $h\le3$. Equality at three would require every length to be one. Iterating $c_{j+1}-q/3=-2(c_j-q/3)$ forces all values to equal $q/3$, contrary to distinctness.

For one segment $(2^n+1)c_1=q$, so $c_1=1$ by coprimality. For two, write $A=2^{l_1},B=2^{l_2}$. Then

$$
 c_1=(B-1)q/(AB-1),\qquad c_2=(A-1)q/(AB-1).
$$

The sum constraint gives $(A-2)(B-2)\le1$, so one power must be two. The corresponding other initial value is $q/(2^n-1)$ and is a unit, forcing $q=2^n-1$.

For either modulus the off-diagonal row sum, with $t=\pi/q$, is

$$
 \sin t\sum_{j=1}^{n-1}\csc(2^jt)=\cos t-\sin t\cot(2^{n-1}t)
 =\begin{cases}2\cos t-1&q=2^n+1,\\1&q=2^n-1.\end{cases}
$$

Use $\csc z=\cot(z/2)-\cot z$ and positivity of the sines. The first value fails the row test. In the second case the least representatives are $1,2,\ldots,2^{n-2}$ in powers of two and $2^{n-1}-1$. They sum to $q-1$. Replacing $r$ by $q-r$ costs $q-2r$, so only the largest can change. Both choices give equality in all rows. The modulus exceeds the threshold at three and subsequently grows by a factor above two.

## Consequence for multiple coverings

Use the assumptions and notation of the complete-orbit appendix below, with common denominator $q$ and maximal period $d$ occurring $t_d$ times. Its Fourier argument supplies $t_d\ge3$ inverse classes satisfying the row problem at modulus $d$. No bound on their sum is needed. In a nonbinary cover no such group contains a complete orbit, by that appendix. In particular every such list lacks a doubling successor. Consequently

$$
 d<(7/4)^{t_d},\qquad d\le(2H_{t_d-1}+7)F_{t_d+1}.
$$

The gcd condition makes $q$ the least common multiple of the reduced periods, and each divides a maximal one. Hence

$$
 q\le\prod_{d\text{ maximal}}d<(7/4)^{\sum_d t_d}\le(7/4)^m.
$$

This restricts possible counterexamples. It leaves the smaller periods to be considered separately.

## Reproduction

Run these commands in the code directory and compare parsed JSON with the supplied outputs.

```
node 168-small.cjs
node 168-prefix.cjs
node 168-audit.cjs
node 168-orbits.cjs
```

The first three programs prove the finite exclusion subject to the branching argument. The last checks the separate orbit calculation for $3\le n\le17$ by considering divisors of $2^n\pm1$ above the threshold and enumerating 15863 full cycles of length $n$. With the numerator sum bound alone both moduli permit two choices of positive representatives at each size. For the plus modulus the ordinary powers sum to $q-2$, and switching the largest adds one. The sine bound excludes both choices at that modulus.

For the small cases in the covering appendix also run the following command.

```
python -B orbit-check.py
```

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

## Attribution within the study

**A343 and A344.** The two missing-successor searches treat complementary finite ranges in the Fibonacci estimate. The signed counterexample is attributed to the earlier work cited in the articles.
