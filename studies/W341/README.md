# Vanishing Fourier sums and constant coverings through twenty terms

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W341 · First edition

The signed-list tests through sixteen terms and the weighted exclusions from seventeen through twenty cover consecutive ranges. A separate calculation tests the terminal coefficient.

## Scope of the combined argument

The inverse and direct subset tests impose different necessary conditions. The application to coverings also requires the hypotheses on maximal period, common divisors and subsets. Vanishing at a primitive root alone gives no classification of coverings.

## Articles and computations

The notation and programs in the main text follow A341. Each article below links to its complete argument, sources and reproduction instructions.

- [A341 · Vanishing Fourier sums and constant Beatty coverings through twenty terms](../../articles/PC-ESP-01-A341/README.md) · [Full text](../../articles/PC-ESP-01-A341/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A341/code/README.md)
- [A337 · Vanishing Fourier sums and constant Beatty coverings through sixteen terms](../../articles/PC-ESP-01-A337/README.md) · [Full text](../../articles/PC-ESP-01-A337/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A337/code/README.md)
- [A339 · Finite exclusions for direct and inverse subset sums](../../articles/PC-ESP-01-A339/README.md) · [Full text](../../articles/PC-ESP-01-A339/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A339/code/README.md)
- [A342 · Weighted row inequalities for finite searches with seventeen to twenty terms](../../articles/PC-ESP-01-A342/README.md) · [Full text](../../articles/PC-ESP-01-A342/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A342/code/README.md)

## Main text

**Theorem.** Cancellation at a primitive root in the denominator sum below forces a nonempty zero-sum subset of the exponents when there are at most twenty terms. In a constant covering by distinct rational Beatty sets under the stated gcd and subset conditions, a single maximal reduced period occurring at most twenty times forces the binary numerators and shifts. The proofs use finite computation. The paper includes the shorter cases of [companion note PC-ESP-01-A337](../../articles/PC-ESP-01-A337/paper.md) and the weighted search of [companion note PC-ESP-01-A342](../../articles/PC-ESP-01-A342/paper.md). No assertion of a general solution is made.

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

## A complete orbit for direct exponents

Suppose the implication fails and $X$ contains a complete doubling cycle of length $s$. Then $q$ is odd, $s\ge3$, and $q\mid 2^s\pm1$. Scaling the exponents by a unit, with the corresponding automorphism applied to the entire identity, gives signed powers $2^j$ for $0\le j<s$. As proved in the complete-orbit appendix the subset sums traverse the integer interval from minus the negative magnitude to the total positive magnitude. Only zero can be a multiple of $q$, so $2^s\le2q-2$ by parity. Since $2^s\pm1$ are odd, the divisibility forces $q=2^s\pm1$.

At least $q-1$ residues occur. Two outside exponents are impossible because the negative of one must be represented by a subset of the orbit. For a single outside exponent, its row consists of a full doubling orbit of ratios missing both one and two. The estimate in the complete-orbit appendix, including its small-modulus comparisons, uses only those properties and proves that the row sum is below one. Thus the original orbit is the entire list.

The exact row sum computed in that appendix excludes $q=2^s+1$ and equals one when $q=2^s-1$. Equality in the triangle inequality means that after conjugating by $a=u_i^{-1}$ and dividing by term $i$, each other term is negative real. If the next actual exponent is $u_j\equiv-2u_i\bmod q$, the corresponding ratio is

$$
 \zeta^{a(v_j-v_i)}\frac{1-\zeta}{1-\zeta^{-2}}
 =-\frac{\exp(\pi i(2a(v_j-v_i)+3)/q)}{2\cos(\pi/q)} .
$$

Its being negative real would force the odd integer in the exponent to be divisible by $2q$. Every step is therefore positive doubling and the total exponent sum vanishes, a contradiction. This argument has no size bound.

## Direct and inverse signs

For a list $X$ as above consider two tests.

- **F.** The classes themselves admit a signing for which no nonempty subset sums to zero modulo $q$.
- **B.** The inverse classes admit a signing for which no nonempty proper subset sums to zero modulo $q$. In this section at a prime modulus we require the full signed sum to vanish in test B.

These correspond to different necessary conditions. In a denominator sum the exponents themselves are constrained. In a covering the reduced numerators have the subset restriction and their inverses occur as exponents up to sign. For a maximal period that is prime, all nonconstant Fourier coefficients of that group vanish, so it covers constantly and its full numerator sum vanishes modulo that period.

Take representatives $c_i$ in either direction and let $\sigma(J)=\sum_{i\in J}c_i\bmod q$. A signing with negatives at $N$ turns the sum over $J$ into $\sigma(J\triangle N)-\sigma(N)$. Thus F requires a residue of multiplicity one. B can also use a residue $s$ of multiplicity two with $2s=\sigma(X)$, since then its two representations are complements. At prime $q$ only this latter option is used for B.

**Finite lemma.** Exclude lists containing a complete doubling cycle. Up to unit scaling, permutation and the indicated restoration of signs, the only possible F lists through size sixteen are contained in the three rows below. There is no B list of size sixteen. These conclusions extend to sizes seventeen and eighteen if $q\ge1950$ or if there is a cycle using labels two and three, with at least one label three. The prime rule is part of this statement.

$$
\begin{array}{r|l|r|r}
 q&\text{signed residues}&\sum [u_i^{-1}]_q&\text{sum modulo }p\\\hline
 23&1,10,11,16,17,21&72&3\\
 23&1,3,15,17,18,21&68&22\\
 25&1,11,17,18,19,23&43&3
\end{array}
$$

Here $p$ is the unique prime factor of $q$. The table comes from a search with upper bounds and need not certify the true sine inequalities in either direction.

## Large periods

Say a row is missing $2$ through $h$ if no such ratio occurs. Normalize that row to one by unit scaling. For every $q\ge D$ and $r\le q/2$, we have $w_q(r)\le1/r+3r/q^2\le1/r+3/(2D)$. Maintain selected integers $R\subset[1,D/2)$ starting at one. For distinct $x,y\in R$ put $r=|y/x|_q$. When $x\mid y$ use $r=y/x$ and the bound $1/r+3r/D^2$. Otherwise $rx=kq\pm y$ with $k\ge1$, and $g=\gcd(x,y)$ divides $k$ because $x$ is a unit. Use

$$
      w_q(r)\le\min\left(\frac12+\frac6{D^2},
                          \frac{x}{gD-y}+\frac3{2D}\right).
$$

Any unselected $y$ other than a multiple $jx<D/2$ contributes at most $L_x=2x/D+3/(2D)$. In the nonmultiple case $rx\ge q-y>q/2$ and otherwise $rx=y\ge D/2$. With a size cap $n$, let $\ell=n-|R|$ and let $s_x$ be one minus the upper sum of existing contributions. If $s_x>\ell L_x$, a new multiple is necessary. At $\ell=0$ a positive deficit already excludes the node. Otherwise a term contributes at least $s_x/\ell$, so the least added multiplier satisfies

$$
                j(s_x-3\ell/(2D))\le\ell .
$$

Branch over this least multiplier, banning those previously tried until the parent returns. To bound the best possible contribution of $\ell$ additions, take the first $\ell$ available multipliers $j$ and sum $\max(L_x,1/j+3/(2D))$. Even allowing multipliers past the permitted range only enlarges this bound. The distinct ratios $2,\ldots,\ell+1$ give another upper estimate. A branch that cannot be excluded or forced to grow is an error in a proposed certificate. It is never counted as a contradiction.

All uniform runs use upward rounding at scale $10^8$, with the integer quotient checked on both sides. Each ends with no undecided node. The cutoffs are sufficient values.

$$
\begin{array}{r|r|r|r}
 n\text{ cap}&h&D&\text{nodes}\\\hline
18&2&8800&16717991\\
18&3&1950&21879050\\
18&4&840&30003993\\
18&5&540&30190778\\
16&3&1000&1766620\\
16&4&500&2384432
\end{array}
$$

## Starting lists

At $q\ge8800$ the first line supplies every vertex with a doubling successor, forcing a complete doubling cycle. At smaller moduli draw edges from $x$ to $|fx|_q$ when the endpoint belongs to the list and $f=2$ or $3$.

Take a shortest directed cycle if one exists. At least one label is three. The two labels cannot lead to the same class for $q\ge7$, and any additional internal edge would give a shorter cycle. Starting at one after scaling, the product of the labels is $\pm1$ modulo $q$. This ensures all labels are units. Enumerate words of lengths two through eighteen containing a three, retaining a least rotation. Reject repeated vertices before closure and internal shortcuts. Extend the resulting lists without any connectivity requirement.

A separate count assigns each rooted word weight reciprocal to its number of distinct rotations and enumerates divisors of the two values of the product plus or minus one. Multiplication by $12252240$, the least common multiple through eighteen, makes the weights integral. From 524267 rooted words there are 31218 rotation classes and 95927 starts before the capacity test. Removing one start each at eight and ten, with fewer than three classes, leaves 95925 over 590 moduli. The counts agree modulus by modulus.

In the absence of a directed cycle some vertex lacks both outgoing edges. Normalize that vertex to one and forbid two and three. Through size sixteen this requires only $7\le q<1000$. Extensions may acquire cycles and thus overlap the other search. For sizes seventeen and eighteen the large-period estimate alone suffices when $q\ge1950$.

## Extending a fixed list

For fixed $q$ a sharper bound used in the search is

$$
 w_q(r)\le\frac1{r(1-z/6+z^2/130)},\qquad z=10r^2/q^2.
$$

With $t=\pi r/q$, the alternating series bounds $\sin t/t$ below by $1-t^2/6+t^4(1/120-t^2/5040)$. The last coefficient is at least $1/130$ for $t^2\le z\le5/2$. The polynomial $1-u/6+u^2/130$ is decreasing there. Use $\sin(\pi/q)\le\pi/q$. Round the rational bound up at scale $10^7$ with integer division and take prefix minima in order of increasing ratio. This is safe since the true weights decrease.

At any chosen row, sort available extensions by increasing ratio. If the largest $\ell$ remaining bounds cannot fill a deficit, reject. Otherwise branch on the first member of a nonempty extension, forbidding previously tried members until return to the parent. Every extension has exactly one first member in this order, even if a different row will be chosen next. Also reject suffixes too short for the required size. The cycle search favors minimum slack and the single-vertex search favors maximum deficit. All row sums fit signed 32-bit arithmetic.

For each sign direction maintain sets $A,V$ of residues represented at least once and exactly once, initially both $\{0\}$. On adding $a$ use

$$
 A'=A\cup(A+a),\qquad
 V'=(V\setminus(A+a))\cup((V+a)\setminus A).
$$

These are the two disjoint choices for membership of the new term, implemented by cyclic bit shifts. A strict prefix needs uniqueness in the relevant direction. Once lost it cannot return. If $A$ is full the next step destroys uniqueness. For F this prevents any further extension. For B at least sixteen elements are required here, so a full $A$ at size at most fourteen prevents completion. Test a possible final list before pruning longer extensions. Count all subset sums at the final test using unsigned 32-bit counters, with at most $2^{18}$ subsets.

## Search records

$$
\begin{array}{l|r|r|r|r|r|r}
\text{start}&\text{roots}&\text{visits}&\text{leaves}&\text{cycles}&F&B\\\hline
\text{cycle}&95925&473801779&2513&1&5&0\\
\text{single},\,q<1000&990&281516410&13&0&0&0\\
\text{single},\,q<1950&1940&449700631&13&0&0&0
\end{array}
$$

Leaves are visits passing the row upper bounds at a tested size. The cycles column records leaves with complete doubling cycles. The final two columns count records outside that case. The last line includes the preceding one and uses the same size cap of sixteen. Its additional 950 moduli do not test larger lists. At eight, ten and twelve the group lacks three distinct classes.

Restore all signs on the five F records, fixing one positive by overall negation. For each signing normalize at each possible first term, sort, and choose a least encoding. This gives the three displayed rows. A separate signed enumeration through modulus 41, anchored only at one, gives the same table. The checks of rotation counts and small moduli are independent of the main completion order. They do not constitute a second complete traversal of the full search.

## A phase-independent exclusion

Let $q=p^e$ with $p$ prime. For $1\le u_i<q$ coprime to $q$, and any integers $v_i$, a necessary condition for cancellation at a primitive $q$th root is

$$
 \sum_i u_i^{-1}=0\bmod p.
$$

In fact write $H_i(z)=1+\cdots+z^{u_i-1}$, including the constant term once, and reduce all $v_i$ to $[0,q)$. Multiply $\sum_i z^{v_i}/(1-z^{u_i})$ by $(1-z)\prod_iH_i(z)$. If the sum vanishes at a primitive root the integral polynomial $\sum_i z^{v_i}\prod_{j\ne i}H_j(z)$ is divisible by the cyclotomic polynomial $\Phi_q$. Evaluate at one, use $\Phi_{p^e}(1)=p$ and divide modulo $p$ by the product of the $u_i$. This proves the condition. Its truth is invariant under common unit scaling. All three rows of the table violate it, so no shifts can realize any of them.

## Coverings and small maximal periods

In this part the common denominator is denoted by $q$ and the modulus of the preceding row problem by $d$.

## Setting and prior work

For integers $q,m\ge3$, distinct integers $0<a_i<q$ and integer shifts $r_i$, put

$$
 B^q_{a_i,r_i}=\{\lfloor jq/a_i\rfloor+r_i:j\in\mathbb Z\}.
$$

Assume $\gcd(q,a_1,\ldots,a_m)=1$ and that no nonempty proper subset of the numerators has sum divisible by $q$. A constant covering requires every integer to lie in the same number of these sets. We allow multiplicity greater than one.

[Graham and O'Bryant, Conjecture 1.4](https://arxiv.org/pdf/math/0407306#page=7) proposed the covering classification and proved it through five sets in [Theorem 4.7](https://arxiv.org/pdf/math/0407306#page=21). See also the [journal formulation](https://www.impan.pl/shop/en/publication/transaction/download/product/83355#page=5). [Tan and Zhang, Theorem 1.1](https://arxiv.org/pdf/2609.01570v2#page=2) address partitions. We do not use their single-cover result.

Call the following form binary, allowing reordering, a unit $\delta$ and a common shift $\gamma$ modulo $q$.

$$
 q=2^m-1,\qquad a_i\equiv\delta 2^{m-i},\qquad
 r_i\equiv\gamma-\delta^{-1}2^{i-1}\pmod q,\qquad 1\le i\le m.
$$

The order condition in the conjecture would give $q\mid 2^m-1$. Once the numerator pattern is known, a smaller divisor is impossible since the binary expansion of $q$ gives a forbidden proper subset sum.

## Fourier equations and maximal periods

Write $[x]_d$ for the least nonnegative residue and $|x|_d=\min([x]_d,[-x]_d)$. Put $g_i=\gcd(q,a_i)$, $d_i=q/g_i$, $b_i=a_i/g_i$ and $\xi=\exp(2\pi i/q)$. The indicator at $x$ equals one precisely when $[-b_i(x-r_i)]_{d_i}<b_i$, since the interval from $b_i(x-r_i)$ inclusive to $b_i(x-r_i+1)$ exclusive must contain a multiple of $d_i$. Thus the support modulo $d_i$ consists of $r_i-b_i^{-1}j$ for $0\le j<b_i$.

With Fourier weight $\xi^{jx}$ at $1\le j<q$, repetition gives zero unless $g_i\mid j$. In that case summing the geometric progression gives $g_i\xi^{jr_i}(1-\xi^{-j})/(1-\xi^{-j b_i^{-1}})$, using an inverse modulo $d_i$. By Fourier inversion the covering condition is precisely

$$
       \sum_{i:\ g_i\mid j}g_i\frac{\xi^{jr_i}}{1-\xi^{-j b_i^{-1}}}=0
                           \qquad(1\le j<q).
$$

The multiplicity is $\sum_i a_i/q$, necessarily integral. Replacing $a_i$ by $[ua_i]_q$ for a common unit $u$ and $r_i$ by $u^{-1}r_i+v$ preserves the covering property and the subset condition. Indeed the new equation is the old one at frequency $ju^{-1}$ times a common phase. Multiplicity can change under scaling.

Choose a period $d$ maximal for divisibility among the $d_i$ and let $T=\{i:d_i=d\}$, $t=|T|$. At $j=(q/d)h$ for $(h,d)=1$, a term can occur only when $d\mid d_i$, so exactly $T$ contributes. One term cannot vanish. Cancellation of two would require equal denominator magnitudes, hence equal or opposite numerators, both excluded. Thus $t\ge3$ and $\varphi(d)\ge2t$. Set $h=b_i$ and apply the triangle inequality. For $x_i=|b_i^{-1}|_d$ we obtain

$$
  \sum_{k\in T,\ k\ne i}w_d(|x_k/x_i|_d)\ge1,\qquad
  w_d(r)=\frac{\sin(\pi/d)}{\sin(\pi r/d)} .
$$

Inverses here are taken modulo $d$. Every row has distinct ratios at least two. The vertices represent units up to sign. Normalizing a vertex to one is allowed by scaling.

For $1\le r\le d/2$ we have

$$
 w_d(r)\le U_d(r)=\frac{3d^2}{r(3d^2-5r^2)}
       \le V_d(r)=\frac1r+\frac{3r}{d^2}.
$$

The first inequality follows from $\sin x\ge x-x^3/6$ and $\pi^2<10$, the second from $(1+3z)(1-5z/3)\ge1$ for $0\le z\le1/4$. The true weight and $V_d$ decrease with $r$. Thus a prefix minimum of upward rounded $U_d$ values is still an upper bound. For fixed $r$, both bounds decrease with $d$.

## The two subset conditions

Fix $d\ge3$ and $t$ distinct unit classes up to sign $X$ modulo $d$. We represent them in $(0,d/2)$. For $x\in X$ choose either representative $c_x$ of its inverse up to sign. The test is whether these representatives admit signs with one of the following properties.

- No nonempty subset sums to zero. In this case require $d$ to be composite.
- Only the empty set and the entire set sum to zero.

The composite restriction in the first case arises in the covering problem. At a prime maximal period the vanishing equations include every nonzero frequency of the group of sets with that period, so their combined indicator is constant. Their reduced numerators then sum to zero modulo $d$, forcing the group to be the entire covering.

Let $\sigma(I)=\sum_{x\in I}c_x\bmod d$. With negatives at the positions in $N$, the signed sum at $J$ is $\sigma(J\triangle N)-\sigma(N)$. Translation by symmetric difference is a bijection. Thus the first test asks for a residue with exactly one representation. The second asks for a residue $s$ with exactly two representations and $2s=\sigma(X)\bmod d$. Indeed if $N$ represents it, so does the complement, and these are distinct for a nonempty set. No division by two is needed.

For any strict prefix of a valid signing there must still be some uniquely represented residue. Maintain the sets $B,C$ of residues attained at least once and at least twice. Initially $B=\{0\}$ and $C=\varnothing$. Adding the next representative $a$ gives

$$
 B'=B\cup(B+a),\qquad
 C'=C\cup(C+a)\cup(B\cap(B+a)).
$$

These are the two choices of excluding and including the new term. If $B=C$, uniqueness can never return. If $B$ is already the whole group then the next extension has no unique residue, so at most one further term is possible. Test for a final list before using a strict-prefix rejection. The programs implement translation by cyclic bit shifts.

## Exclusion lemma for eleven to fifteen classes

Consider $11\le t\le15$ and the two subset tests just stated. Suppose also that

$$
 \sum_{y\in X,\ y\ne x} w_d(|y/x|_d)\ge1
                      \qquad\text{for all }x\in X.
$$

Then $X$ contains a complete doubling cycle. This means that for some unit class all its iterates under multiplication by two belong to $X$ and return to the starting class. We give the finite proof, using multiples of an already selected representative to bound all large periods at once.

## Bounds uniform in the period

Say a row is missing $2$ through $h$ if no such ratio occurs. Normalize that row to one by unit scaling. For every $d\ge D$ and $r\le d/2$, we have $w_d(r)\le1/r+3r/d^2\le1/r+3/(2D)$. Maintain selected integers $R\subset[1,D/2)$ starting at one. For distinct $x,y\in R$ put $r=|y/x|_d$. When $x\mid y$ use $r=y/x$ and the bound $1/r+3r/D^2$. Otherwise $rx=kd\pm y$ with $k\ge1$, and $g=\gcd(x,y)$ divides $k$ because $x$ is a unit. Use

$$
      w_d(r)\le\min\left(\frac12+\frac6{D^2},
                          \frac{x}{gD-y}+\frac3{2D}\right).
$$

Any unselected $y$ other than a multiple $jx<D/2$ contributes at most $L_x=2x/D+3/(2D)$. In the nonmultiple case $rx\ge d-y>d/2$ and otherwise $rx=y\ge D/2$. With a size cap $n$, let $\ell=n-|R|$ and let $s_x$ be one minus the upper sum of existing contributions. If $s_x>\ell L_x$, a new multiple is necessary. At $\ell=0$ a positive deficit already excludes the node. Otherwise a term contributes at least $s_x/\ell$, so the least added multiplier satisfies

$$
                j(s_x-3\ell/(2D))\le\ell .
$$

Branch over this least multiplier, banning those previously tried until the parent returns. To bound the best possible contribution of $\ell$ additions, take the first $\ell$ available multipliers $j$ and sum $\max(L_x,1/j+3/(2D))$. Even allowing multipliers past the permitted range only enlarges this bound. The distinct ratios $2,\ldots,\ell+1$ give another upper estimate. A branch that cannot be excluded or forced to grow is an error in a proposed certificate. It is never counted as a contradiction.

The primary bound uses upward rounding at scale $10^8$ and checks the integer products on either side of each quotient. All lists in the two size ranges are covered by the corresponding cap. The following runs leave no undecided nodes.

$$
\begin{array}{r|c|r|r}
 n&\text{missing}&D&\text{nodes}\\\hline
 13&2&800&39270\\
 13&2,3&350&55869\\
 15&2&2100&371393\\
 15&2,3&660&593842
\end{array}
$$

## The finite search

Since $\varphi(d)/2\ge t$, start at $d\ge2t+1$. At and above the first cutoff for the cap, every row has a doubling successor and a cycle is forced. Below that cutoff there are two searches.

If some row misses both two and three, anchor it at one, omit two and three and search below the corresponding smaller cutoff. Otherwise choose a shortest cycle of edges $x\to |fx|_d$ with $f\in\{2,3\}$ a unit and both endpoints in the set. Unless there is already a doubling cycle, it must use a three. No other edge between cycle vertices is possible, since it would shorten the cycle. The labels give distinct neighbors for $d\ge23$. Start at one, trace all simple cycles up to the cap and require the first return to one. Normalize at each vertex and take the least sorted encoding under scaling to remove duplicates.

From a singleton or a cycle one may add arbitrary remaining unit classes. In any selected row order the available vertices by increasing ratio. Branch on the first chosen extension in this order, banning earlier choices until that level returns. The next row can be chosen afresh, since each completion has a first new element in the current order. The code needs no connectivity assumption. In each row use the prefix minimum of $\lceil10^7 U_d(r)\rceil$ computed with arbitrary precision integers. It bounds the scaled true weight by monotonicity. If the largest $\ell$ remaining bounds cannot fill the deficit, the node fails. At each permissible final size whose rows pass, test both subset conditions with a full multiplicity table. Continue to consider longer lists if allowed. The sums of at most fourteen scaled weights fit signed 32-bit integers. At most $2^{15}$ subsets contribute to any count, which fits an unsigned 16-bit integer.

$$
\begin{array}{c|r|r|r|r|r}
 t&\text{singleton visits}&\text{cycle starts}&\text{cycle visits}&\text{tables}&\text{hits}\\\hline
 11\text{ to }13&2634732&2476&27747&112&0\\
 14\text{ to }15&51879546&12770&110674&635&0
\end{array}
$$

The counts are traversal totals, including repeated configurations. There is no survivor outside the case of a full doubling cycle. This proves the exclusion lemma subject to the stated computations.

For $11\le t\le15$ the lemma forces a full orbit, which inversion reverses. For $t\le10$ we supply the finite classification in the first appendix. At size sixteen the inverse part of the finite lemma on direct and inverse signs excludes all groups without a complete orbit. In all remaining orbit cases the last appendix gives the asserted binary form together with sufficiency.

## Scope of the larger searches

Use $q$ for the row modulus. In this part F again requires signs on the classes with no nonempty zero sum. For B we allow signs on the inverse classes with no nonempty proper zero sum, even allowing the full sum to be nonzero at a prime modulus. This relaxation can only enlarge the candidate set. We prove the following two exclusions under the row inequalities.

- With seventeen or eighteen terms, no list passing F or B can have a vertex missing both two and three at $35\le q<1950$.
- With nineteen or twenty terms, no list passing F or B can lack a complete doubling cycle.

The separate large-modulus and cycle calculations for seventeen and eighteen use the prime condition on B. They are needed for a statement about all maximal covering groups at those sizes.

If a vertex lacks both successors, scale it to one and exclude two and three. If there are no directed cycles this is always possible. Otherwise, in the absence of a complete doubling cycle, take a shortest cycle on the two labels by anchoring a vertex at one. Normalization neither creates nor removes the signing property. All searches may include extra cycles in completions.

## A joint test for several rows

Let $R$ be the current list, $\ell$ the number of unused places, $M=10^7$, $U_{iy}$ an integer upper bound for the scaled contribution of $y$ to row $i$, and

$$
 s_i=M-\sum_{y\in R,\ y\ne i}U_{iy},\qquad d_i=\max(0,s_i).
$$

A completion $Z$ must have $\sum_{y\in Z}\min(d_i,U_{iy})\ge d_i$. One term reaching the deficit suffices, and otherwise truncation changes nothing. For any nonnegative integers $\lambda_i$ this gives the necessary inequality

$$
 \sum_i\lambda_i d_i\le
 \operatorname{Top}_{\ell}\left(
     \sum_i\lambda_i\min(d_i,U_{iy}): y\text{ available}\right),
$$

where the operator sums the largest $\ell$ scores, padding with zeros. The same places must suffice for every row. A larger upper bound obtained by omitting any truncations is safe.

If $U_{iy}\le T_i+E_{iy}$ with nonnegative terms, subtract $\ell T_i$ from $s_i$ before taking its positive part and apply the same test to $E_{iy}$. Only excesses over the baseline need be stored. The implementations try up to four multiplier vectors, starting from scaled deficits and updating using the shortfalls after taking the current best set. Rounding these heuristic multipliers never decides feasibility by itself. Every rejection uses a strict integer comparison. In the dense implementation the initial coefficients are $\lfloor d_i/10000\rfloor$ and subsequent ones are at most 5000. For deficits at least 5001000 it can omit truncation. With at most twenty rows and twenty places and individual bounds below $2M$, the weighted totals stay below $4\cdot10^{13}$, within signed 64-bit and exact JavaScript integer range.

## Row bounds and extension order

The sparse search rounds up $3q^2/[r(3q^2-5r^2)]$ at scale $M$ and retains prefix minima. It uses the first 64 nonidentity unit distances or all if fewer, with the first omitted bound as baseline and zero if none are omitted. Products involving $q^2M$ use 64-bit arithmetic for $q<165000$. The dense search uses the following majorant.

For fixed $q$ a sharper bound used in the search is

$$
 w_q(r)\le\frac1{r(1-z/6+z^2/130)},\qquad z=10r^2/q^2.
$$

With $t=\pi r/q$, the alternating series bounds $\sin t/t$ below by $1-t^2/6+t^4(1/120-t^2/5040)$. The last coefficient is at least $1/130$ for $t^2\le z\le5/2$. The polynomial $1-u/6+u^2/130$ is decreasing there. Use $\sin(\pi/q)\le\pi/q$. Round the rational bound up at scale $10^7$ with integer division and take prefix minima in order of increasing ratio. This is safe since the true weights decrease.

Choose a row of maximum deficit and order the available points by increasing ratio in this row. This permutes the available units up to sign. Branch on the first new point in this order, marking it unavailable to later siblings and restoring those marks on return to the parent. Every nonempty completion has one first point at this node. A sliding window of at most $\ell$ available bounds suffices to test all suffixes. Stop when the current best window fails to fill the deficit, or too few points remain to reach minimum size. At a qualifying size record a list whose row bounds pass before trying to extend it. This is important when searching two adjacent sizes together.

## Exact multiplicities

For representatives $c_i$ of the direct or inverse classes and negative positions $N$, put $\sigma(I)=\sum_{i\in I}c_i\bmod q$. A signed subset $J$ sums to $\sigma(J\triangle N)-\sigma(N)$. Thus a unique representation of some residue suffices in the corresponding direction. B also allows exactly two representations of $s$ when $2s=\sigma(X)$, since these representations are complementary. Every strict prefix in the relevant direction must still have a unique residue.

Use $H,V$ for the missing residues and those represented once. Adding $a$ updates these sets by

$$
 H'=H\cap(H+a),\qquad V'=(V\cap(H+a))\cup(H\cap(V+a)).
$$

Uniqueness cannot return after it is lost. Once $H$ is empty the next update destroys uniqueness. Before saturation each additional unit increases the number of attained residues by at least one, since a proper nonempty set cannot be invariant under translation by a generator. If another $b=\max(1,n_{\min}-|R|)$ places are needed to extend, F consequently needs at least $b$ missing residues and B needs at least $b-1$. Reject only if both directions fail. The dense program implements cyclic shifts with 64-bit blocks, copying initial bits across the end and masking padding. The sparse version stores sets of residues with at least one and at least two representations as arbitrary precision integers. It skips prefix tests beyond modulus 3500, which only enlarges the search.

At a final record count subsets exactly by $P_0(0)=1$ and zero elsewhere, with

$$
 P_{j+1}(r)=P_j(r)+P_j((r-c_{j+1})\bmod q).
$$

The total $2^j$ is at most $2^{20}$, so unsigned 32-bit counts suffice. A second algorithm evaluates $\prod_i(1+t^{c_i})$ at $t=2^{24}$ modulo $t^q-1$. Folding exponents collects classes. Every digit is at most $2^{20}$, so neither carrying nor an all-maximal-digit ambiguity is possible. Reading the three-byte digits gives the same test by a different computation.

## Excluding a missing pair at large moduli

At $q\ge D=3500$ for size at most twenty, suppose one is present and two and three absent. Only select representatives below $D/2$. In row $x$, an already chosen multiple $y=jx$ contributes at most $1/j+3j/D^2$. Otherwise $rx=mq\pm y$ with $m\ge1$ divisible by $g=\gcd(x,y)$ since $x$ is a unit. Use

$$
 \min\left(\tfrac12+6/D^2,\ x/(gD-y)+3/(2D)\right).
$$

For a new point use $C=3/(2D)$ and $L_x=2x/D+C$ except for an ordinary multiple $jx<D/2$, whose contribution is bounded by $1/j+C$. Indeed in all other cases $rx\ge D/2$. A deficit $s>\ell L_x$ in unscaled units forces a new multiple when $\ell>0$. Some contribution must reach $s/\ell$, so the least new multiplier satisfies $j(s-\ell C)\le\ell$. Branch on this multiplier with the same earlier-choice exclusions. The inequality forces $jx<D/2$. Sum the first $\ell$ available bounds $\max(L_x,1/j+C)$ in increasing multiplier order to test capacity. Taking $\max(L_x,1/65+C)$ as baseline allows the joint inequality to examine only $2\le j\le64$.

All positive bounds are rounded up separately at scale $M$, including $C$. A positive deficit with zero places is impossible. A node with no forced multiple and no contradiction would stop the calculation as unresolved. The search visits 4724158 nodes and uses 2929383 joint rejections. Its largest selected representative is 1344 and no node is unresolved. Each stack of sibling marks has capacity $D$ with a checked limit.

## Fixed moduli with a missing pair

The table records the full interval, the number of moduli with enough units up to sign, visits, joint rejections and hits. The first two rows cover the same moduli by different implementations. The dense versions share their main code.

$$
\begin{array}{l|r|r|r|r|r}
\text{method}&q&\text{eligible}&\text{visits}&\text{cuts}&\text{hits}\\\hline
\text{dense}&35\text{ to }1949&1885&49742000&6436225&0\\
\text{sparse}&35\text{ to }1949&1885&177510646&14638898&0\\
\text{dense}&39\text{ to }3499&3427&198561265&32538021&0
\end{array}
$$

The interval lengths are 1915 for sizes seventeen and eighteen and 3461 for sizes nineteen and twenty. The lower endpoints follow from $\varphi(q)\ge2n$.

## Cycles at nineteen and twenty terms

The growth argument below bounds $q$ by $(4H_{19}+15)4^6<126976$ whenever a doubling successor is absent and $n\le20$. A system with no complete doubling cycle must have a missing successor. We use the larger search interval $39\le q<165000$.

On a shortest cycle with $k$ labels including $b\ge1$ threes, $q$ divides $2^{k-b}3^b\pm1$. Generate binary words up to rotation and test divisors of these two integers. Starting at one, multiply by the labels and take least absolute representatives. A repeated point before closure or an additional edge within the cycle contradicts shortest length. The two labels have different endpoints and neither gives a loop. A label on the cycle is a unit by the product condition. Distinct rotations differ only in starting point and scaling. Complete each existing row separately with its best unused unit ratios and upper bounds $1/r+3/(2q)$. A second generator uses a necklace recursion, tests divisibility by modulus and removes matching ordered records individually.

For the joint filter use $h=\min(72,\lfloor(q-1)/2\rfloor)$ and baseline $1/(h+1)+3/(2q)$, then continue by the sparse search. The successive record counts are

$$
\begin{array}{l|r}
\text{rotation classes of lengths two through twenty}&111300\\
\text{word and modulus pairs after capacity and divisibility}&1048117\\
\text{simple cycles without shortcuts}&759363\\
\text{single-row bounds, 902 moduli}&260725\\
\text{joint bounds, 540 moduli}&63973\\
\text{completion visits}&2218612\\
\text{terminal records, 17 moduli}&4886\\
\text{size nineteen and size twenty}&4003,\ 883\\
\text{passing either subset test}&0
\end{array}
$$

The records need not be distinct. The largest terminal modulus is 391. The separate integer evaluation checks 1227322 residue counts across both directions and also finds no survivor. This completes the two exclusions.

## Checks on the implementation

The dense diagnostic compares 31968 states and 17201616 residue counts, including word boundaries. At 11944 sampled joint rejections it recomputes and sorts all eligible truncated scores. A comparison on twelve fixed moduli gives 110744693 visits without the joint test and 5385365 with it. This is a sample comparison. No second complete implementation for every step at nineteen and twenty is claimed.

## Classification and limits

For a failure of the direct implication we need F. For a maximal period of a covering we need B with the prime rule when required. A complete doubling orbit excludes a direct counterexample and forces the binary covering by the appendix. Without such an orbit the cases through sixteen are excluded above. At seventeen or eighteen the cycle search covers every list with a cycle on labels two and three, and at modulus at least 1950 a sink is impossible. The weighted calculation treats all smaller moduli with a sink. At nineteen and twenty it handles both cases. Thus the two conclusions hold over the stated ranges.

For any counterexample to the direct implication, $n\ge21$. For a nonbinary covering, each maximal period occurs at least 21 times. In either case the corresponding row modulus is strictly less than

$$
 U(n)=\min(4H_{n-1}+15,42)\,4^{(n-2)/3},
$$

where $n$ counts the terms in that group. Indeed a full orbit is already decisive and otherwise some double is missing. If $21\le m\le41$ the covering has a unique maximal period, hence all reduced periods divide it. Their least common multiple is the common denominator by the gcd condition. The denominator is then below $U(m)$. For several maximal periods this argument gives only separate bounds for the individual groups.

## Counting binary classes

Use the $m$-bit expansion of $1\le\delta<q=2^m-1$ with $(\delta,q)=1$. Multiplication by two rotates the bits. All $m$ rotations are distinct since $2^j\not\equiv1\bmod q$ for $0<j<m$. Each bit occurs once in each position. Consequently $\sum_i a_i=q\,s_2(\delta)$ and the multiplicity equals the number $s_2(\delta)$ of ones.

Two parameters yield the same unordered numerator set exactly when they are related by a rotation. The same rotation permutes the corresponding shifts in the binary formula, since the inverse parameter rotates backwards. There are no other shift choices after a common translation is fixed. Because the densities distinguish the sets, a stabilizing translation must preserve each set separately. Its period must be divisible by $q$, since each reduced density has denominator $q$. Thus the numbers of binary families modulo reordering and common translation are

$$
 N_{m,c}=\frac{1}{m}\#\{1\le u<q:(u,q)=1,\ s_2(u)=c\},
             \qquad \sum_c N_{m,c}=\varphi(q)/m .
$$

Keeping translations distinct multiplies each count by $q$. No further scaling or reflection is factored out. The counts are symmetric under $c\mapsto m-c$ by $u\mapsto q-u$. These formulas apply to binary families for every $m$. Their interpretation as counts of all coverings uses the classification.

## Multiplicity two

Write $m=2^a t$ with $t$ odd. Two ones give a unit precisely when $1+2^d$ is coprime to $2^m-1$, where $1\le d<m$ is their directed distance. Put $g=\gcd(m,d)$. When $m/g$ is odd, raising $2^d\equiv-1$ modulo a common divisor to the power $m/g$ shows that this odd divisor is one. When $m/g$ is even, $d/g$ is odd, so $2^g+1$ divides both numbers. Thus exactly the positive multiples of $2^a$ below $m$ are allowed distances. Counting the $m(t-1)$ ordered pairs and dividing by two and by $m$ yields

$$
 N_{m,2}=N_{m,m-2}=(t-1)/2.
$$

For $m=16$, $q=65535$, there are $2048$ classes. In order of increasing multiplicity their counts are

$$
 1,\ 0,\ 21,\ 54,\ 162,\ 202,\ 392,\ 384,\ 392,\ 202,\ 162,\ 54,\ 21,\ 0,\ 1 .
$$

## Counts at the larger sizes

For the following table the common denominator is $q=2^m-1$. Counts identify permutations and simultaneous translations. The last column counts covers of multiplicity two.

$$
\begin{array}{r|r|r|r}
 m&q&\text{classes}&\text{double}\\\hline
17&131071&7710&8\\
18&262143&7776&4\\
19&524287&27594&9\\
20&1048575&24000&2
\end{array}
$$

The program counts unit orbits, independently checks the number of parameters of each weight by inclusion and exclusion over prime factors, and tests one example of each occurring weight at every residue. The binary counts themselves do not depend on the completeness of the search.

## Reproduction of the weighted searches

Use a clean copy of the code directory. The Node programs read the bundled tables. The two generators of large lists write ordered JSON Lines on standard output and a separate JSON summary on standard error. Compare these streams separately with the two corresponding files in the code guide. Output redirection is optional. The following commands use PowerShell 7 for redirection.

```
node 171-words.cjs > words.out 2> words.summary
node 171-wordcheck.cjs
node 171-thin.cjs > seeds.out 2> seeds.summary
python -B reconstruct.py --list
python -B reconstruct.py --all
node 171-end.cjs 171-cycles.jsonl 171-rerun.jsonl
python -B independent-subsets.py
node 171-count.cjs
node 171-sharp.cjs
python -B chain-constants.py
node 171-review.cjs
```

The reconstruction script verifies source hashes, stages inputs separately, runs the eight PowerShell and C# tasks and compares ordered parsed records. The cycle task reads the stored filtered lists. Compare the newly generated streams with those inputs before relying on the final counts. The review script checks interval coverage, capacities, rotation counts, inclusion of the filtered lists, terminal prefixes, sizes and totals. It reruns the final subset test and two auxiliary checks on rotations and the growth example. Its use of saved logs does not itself regenerate the searches.

## Reproducing the search

Use Node.js in the code directory. The code guide identifies the expected outputs and input tables. Leave the supplied tables intact when comparing regenerated results.

```
node 170-gap.cjs
node 170-limit.cjs
node 170-cycles.cjs
node 170-base.cjs
node 170-orbits.cjs
node 170-tiny.cjs
node 169-count.cjs
node 170-count.cjs
node 170-review.cjs
```

The default single-vertex command covers $[7,1950)$. Supply arguments **7 205** and **205 1000** in two calls to reproduce the shorter input tables separately. The review program checks their concatenation, the rotation counts, the surviving signatures and the small enumeration. Its counts for this branch cover the first 990 rows only. The full run has also been repeated and its prefix compared with those tables. The counting programs supply the review's auxiliary checks of binary rotations.

## Reproducing the shorter cases

Run the following in the code directory for sizes eleven through fifteen, then for the short groups and complete orbits.

```
node 169-gap.cjs
node 169-audit.cjs
node 169B-gap.cjs
node 169B-scan.cjs
```

```
node 167-family.cjs
node 167-audit.cjs
node 167-verify.cjs
node 167-check.cjs
python -B orbit-check.py
```

## Appendix on groups of size at most ten

Here assume $3\le t\le10$. The group and Fourier notation are those above.

For the chosen group put $b_i=a_i/(q/d)$ and $X=\{|b_i^{-1}|_d\}$, where $|z|_d$ is the least absolute residue. By the Fourier reduction above $3\le t\le10$, the classes are distinct units up to sign, and

$$
\sum_{y\in X,\ y\ne x}w_d(|y/x|_d)\ge1,\qquad
w_d(r)=\sin(\pi/d)/\sin(\pi r/d).
$$

Multiplication by a common unit followed by taking absolute representatives permits any element to be normalized to one. Use the upper bounds $U_d,V_d$ proved in the appendix. Both $w_d$ and $V_d$ are decreasing on the relevant interval.

We first show that when $d\ge66$ every row contains at least one ratio in $\{2,3,4\}$. At $d\ge576$ suppose otherwise and normalize the offending row to one. Its other representatives $r_1<r_2<\cdots$ are at least five. Since

$$
\sum_{j=5}^{11}V_{576}(j)+2V_{576}(33)<0.999,
$$

there must be at least eight others and $r_8\le32$. In the row at $r_8$, for each smaller $b$ the positive ratio representative $v$ satisfies $r_8v\equiv\pm b$ and $r_8v>b$, hence $v\ge(d-32)/32\ge17$. There is at most one other term. This gives $8V_{576}(17)+V_{576}(2)<0.972$, a contradiction.

For periods from $66$ through $575$ enumerate the remaining unit classes at least five in increasing order, starting with one. At a prefix bound the sum for all extensions by the earliest available contributions. If even this is too small, prune. Every length with an adequate sum is tested against all rows, and may still be extended through length ten. Using the second rational majorant the recorded count is $821425$ adequate first rows, with no complete survivor. The separate count with the first majorant is $592326$.

For $d\ge4096$ every row must even contain two or three. Otherwise the other representatives start at four. Since

$$
\sum_{j=4}^8 V_{4096}(j)+4V_{4096}(36)<0.996,
$$

we have $r_6\le35$. Its ratios to the six smaller elements exceed $116$ by the same product estimate. If two is absent there, the sum is bounded by $6V_{4096}(116)+\sum_{j=3}^5V_{4096}(j)<0.836$. Consequently $2r_6$ belongs to the set and $r_7\le70$. Its seven ratios to smaller representatives exceed $57$, leaving an upper bound of $7V_{4096}(57)+V_{4096}(2)+V_{4096}(3)<0.957$. This proves the stronger restriction.

Choose one outgoing edge at each element to the absolute representative of $fx$ for an allowed label $f$. A directed cycle exists. For the product $P$ of its labels, $d\mid P-1$ or $d\mid P+1$. Its length lies between four and ten when $d\ge66$, since $4^3+1<66$. The stronger bound makes $d\le3^{10}+1=59050$ whenever $d\ge4096$. At $d\le65$ use direct enumeration from one.

## Exhaustion and integer comparisons

The integer threshold is $K=100000$. Use $\min_{1\le j\le r}\lceil K U_d(j)\rceil$ as a nonincreasing upper bound on $K w_d(r)$, since $w_d$ decreases. The same operation is valid for $V_d$. Reject a row only if its upper bound is strictly below $K$. All threshold comparisons are integer operations. The implementation uses verified integer rounding and checks the relevant intermediate ranges.

Enumerate products $P=2^a3^b$ at cycle length $n$. There are $b$ labels equal to three, hence $n-b\le a\le2(n-b)$ and for large periods $a=n-b$. For each possible divisor of $P\pm1$, start at the normalized element one and generate cycles by successive edges, rejecting repetitions before closure. Distinct classes may be added outside the cycle, with no connectivity requirement. At a partial set choose a row of least current upper sum and order additions by their ratio in this row. Each branch chooses the first added element of a putative completion in this order and forbids all earlier elements at this level. Restore those marks on return. Changing the selected row later preserves coverage because each possible completion has a first new element at the current level. Even including forbidden elements in a bound on the remaining contributions only weakens pruning.

After returning from inverse classes to numerator classes, normalize each possible distinguished element to one and sort the resulting lists. A common canonical key identifies only sets related by a unit and signs. For positive representatives $c_i$ and negative positions $N$, a signed subset $J$ sums to zero precisely when

$$
\sum_{i\in J\mathbin{\triangle}N}c_i\equiv\sum_{i\in N}c_i\pmod d .
$$

Thus one table of subset-sum multiplicities tests every signing. If the signed total is nonzero the target must have exactly one representation, from $N$. If the total is zero exactly two are allowed, from $N$ and its complement. Full doubling orbits are handled by the appended theorem.

The verification implementation records $410$ periods, $280268$ normalized starts and $1041173$ recursive visits. It compares its results with the stored enumeration using products of ordered labels and increasing completions. Both records give $18773$ unsigned classes after scaling, including $29$ single doubling orbits. The two enumerations share the Fourier restriction and the sign conventions.

## Excluding the residual cases

For the chosen group sum its indicators as a function on $\mathbb Z/d\mathbb Z$. The Fourier coefficients at unit frequencies vanish. At prime $d$ this makes the function constant, forcing its numerator sum to be zero modulo $d$. For composite $d$ the only remaining representative with nonzero sum is $d=25$ and numerators $1,11,17,18,19,23$. The Fourier support is contained in the multiples of five. The function has period five, so the sum over a period of length twenty-five must be divisible by five. Its value is $89$, a contradiction invariant under unit scaling.

A group with zero numerator sum must be the entire cover, with $q=d$. Besides the single orbits there are eighteen representatives. Their periods, numbers of terms and multiplicities in the list are

$$
\begin{array}{c|rrrrrrrr}
d&11&13&17&19&23&29&31&37\\
t&4&5&6&6&6&7&7&8\\
\text{count}&1&1&1&4&3&5&2&1
\end{array}
$$

Normalize one numerator to one and fix its shift to zero. Split the others as evenly as possible. Encode a count vector $f$ by $\sum_{x=0}^{q-1}f(x)16^x$. No coordinate reaches sixteen, so sums have no carries. Generate the shifted supports both by floors and by the residue condition and check agreement. Store all first-half encodings. For a second-half sum $B$ look up

$$
\left(\sum_i a_i/q\right)\sum_{x=0}^{q-1}16^x-1-B .
$$

The subtraction of one removes the singleton at zero. Equality of integers here is equivalent to equality of count vectors by uniqueness of the carry-free encoding. No lookup succeeds. At period thirty-seven this checks $37^7$ choices by enumerating lists of lengths $37^3$ and $37^4$. The only remaining possibility is a complete doubling orbit, which forces the claimed form by the appended proof.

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

## Appendix on the modulus bound

For completeness we include the upper bound for any system with one missing doubling successor from [companion note PC-ESP-01-A340](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A340/paper.md). Restore the row notation with modulus $q$. The constant 42 is useful beyond the finite cutoff.

## Contributions from earlier points

Normalize a point without a successor to one. The sorted representatives satisfy $1=x_1<x_2<\cdots<x_n<q/2$ and $x_i\ge i+1$ for $i\ge2$. Write $r=|y/x|_q$ in row $x$ and put $rx=mq\pm y$ with $m\ge0$. After multiplication by $q/x$ the row contributions are at most

$$
 q/(rx)+3/(2x).
$$

The first term is at most $q/y$, with equality for ordinary divisibility $x\mid y$. Otherwise $m\ge1$ and it is less than two.

Let $D$ be the maximum number of points in an interval $[u,2u)$ with $u>0$. The sum of the first terms from all $y<x$ is at most

$$
 B=\min\{2H_{n-1},\,11+40D/127\},\qquad H_t=\sum_{j=1}^t1/j .
$$

Indeed, for each $m\ge1$ there is at most one $r$ on either side of $mq/x$ within distance strictly less than one, and each determines $y$. The bounds are $1/(m-1/2)$ and $1/m$. Merging these lists gives $2/j$ for $j\ge1$.

For the second estimate use $2H_{126}<11$ at $m<64$. In $K\le m<2K$ with $K=2^j$, $j\ge6$, at most $(j+2)D$ earlier points lie in $[x/(4K),x)$. For two of the remaining pairs $(m_1,y_1),(m_2,y_2)$ elimination of $q$ shows that $x$ divides one of $m_1y_2\pm m_2y_1$. The sum of the magnitudes is strictly below $x$, forcing $m_1y_2=m_2y_1$. All these smaller points are proportional to their multipliers and therefore lie within a factor strictly less than two. This adds at most $D$ points. Each term in the block is bounded by $(128/127)2^{-j}$. Summation uses

$$
 (128/127)\sum_{j\ge6}(j+3)2^{-j}=40/127 .
$$

**Refinement for small density.** When $D\le9$ we can also take the minimum with $27/2$. For $j=6,7$ the block starts with index $a_j+1$ in the list $2/i$, where $a_j=2^{j+1}-2$. Use its first $(j+3)D$ terms as an upper bound. For $j\ge8$ the multiplier $128/127$ can be replaced by $512/511$. The resulting bound is at most

$$
 2H_{126}+2\sum_{j=6}^7(H_{a_j+9(j+3)}-H_{a_j})
              +\frac{512}{511}\frac{24}{256}\,9 < 13.276.
$$

Here and below $B$ incorporates this refinement when applicable.

## An estimate skipping the nearest point

Put $a_i=q/x_i$, $v_i=a_i+3/2$, $E=B+15/2$ and $T_i=E+\sum_{j=i}^n v_j$, extending the empty sum through $i=n+2$. Row one gives $q\le\sum_{j=2}^nv_j<T_2$. We prove by forward induction

$$
 a_i\le T_{i+2}-2\qquad(2\le i\le n).
$$

If $i=n$ or $x_i\nmid x_{i+1}$, row $i$ gives at most $B+2$ from the earlier main terms and the possible next one. Their errors total at most $3i/(2x_i)\le3/2$. Use $v_j$ for all remaining terms.

Now let $x=x_i$ divide $y=x_{i+1}$, so $y\ge2x$. For $i=2$ the first row gives $3a_2\le q\le a_2+a_3+3+\sum_{j\ge4}v_j$ and $a_3\le a_2$, proving the estimate. For $i\ge3$ with $x\ge2x_{i-1}$, induction gives

$$
 2a_i\le a_{i-1}\le T_{i+1}-2=a_{i+1}+T_{i+2}-1/2 .
$$

Here $a_i-a_{i+1}\ge a_i/2>2$ since $y<q/2$. Otherwise write $b=x_{i-1}$, so $b<x<2b$, and use row $b$. If $b\nmid y$, the main terms of $x,y$ total less than four. If $b\mid y$, then $y/b$ and $y/x$ are distinct integers and $q/b-q/y\ge q/x$. Subtract the main term $q/y$ from both sides. In either case $a_i$ is bounded by $B+4+3/2+\sum_{j\ge i+2}v_j=T_{i+2}-2$, since $3i/(2b)\le3/2$.

## Three consecutive representatives

For $2\le i\le n-2$ write $(x,y,z)=(x_i,x_{i+1},x_{i+2})$. We obtain

$$
\begin{array}{l|l}
 x\mid y&T_i\le(5/2)T_{i+2}\\
 x\nmid y,\ x\nmid z&T_i\le T_{i+1}+T_{i+3}\\
 x\nmid y,\ z=rx,\ r\in\mathbb Z,\ r\ge3&T_i\le4T_{i+3}\\
 x\nmid y,\ z=2x&T_i\le2T_{i+3}+3T_{i+4}.
\end{array}
$$

In the first case $a_{i+1}\le a_i/2$ and the preceding estimate gives $v_i+v_{i+1}\le(3/2)(T_{i+2}-2)+3$. In the second case use row $x$ and bound the earlier terms and the next two by $B+4$ with error at most $3(i+1)/(2x)\le3/2$. Thus $a_i\le T_{i+3}-2$.

In the third case keep the term $a_{i+2}$ in the same row. This gives $a_i\le T_{i+3}-2+a_{i+2}$, with $a_{i+2}\le a_i/3$. Hence $a_i+a_{i+2}\le2(T_{i+3}-2)$ and $a_{i+1}\le T_{i+3}-2$. Add back $9/2$ for the three errors. In the fourth case $a_i=2a_{i+2}$. Apply the previous estimate at $i+1,i+2$ to get

$$
 T_i\le T_{i+3}+3(T_{i+4}-2)+T_{i+3}-2+9/2 .
$$

Write $\rho=4^{1/3}$. We have $T_n\le2E$ and $T_{n-1}\le3E$ when the latter index is at least two. At $i=n-2\ge2$ the four bounds give at most $5E,4E,4E,5E$ respectively. Using $5/2<\rho^2$, $\rho^2+1<4$, $\rho^3=4$ and $2\rho+3<\rho^4$, backward induction gives

$$
 T_i\le2E\rho^{n-i}\quad(2\le i\le n+1).
$$

This includes $T_{n+1}=E$ and needs only the terminal estimates at $n=3$. In particular $q<(4H_{n-1}+15)\rho^{n-2}$. For $D\le9$ the refinement gives $2E\le42$.

## Dense intervals

If $D\ge10$ take a maximizing interval with points indexed by $s$ through $s+D-1$. Necessarily $s\ge2$. Every $v_i$ in it is at most twice the last, which is below $T_{s+D}$ by the estimate skipping the nearest point. Thus

$$
 T_s\le(1+2D)T_{s+D}\le2E(1+2D)\rho^{n-s-D}.
$$

At $i=s,\ldots,s+3$ this gives $T_i\le2E(1+2D)\rho^{3-D}\rho^{n-i}$. The recurrences reach at most four indices ahead, so the same bound propagates to $i=2$. Finally

$$
 (18.5+40D/127)(1+2D)\rho^{3-D}<21.
$$

At ten use $\rho^7=16\rho>24$. Thereafter the ratio of consecutive products of the first two factors is at most $(11/10)(23/21)<3/2<\rho$. This proves $q<42\rho^{n-2}$.

## Additional arguments and certificates

### [A337](../../articles/PC-ESP-01-A337/paper.md)

### Consequences of the two searches

A failure of the direct implication needs F. The orbit argument and the three prime-power exclusions eliminate it through sixteen. In a covering the maximal group must pass B, and the preceding results establish the binary form if some group has size at most sixteen. For either question the finite lemma also applies at seventeen or eighteen if the relevant modulus is at least 1950 or there is a directed cycle on labels two and three. Pure doubling cycles are already covered analytically.

In particular a nonbinary covering requires at least seventeen occurrences of each maximal period. With at most thirty-three sets there can be only one such period. All periods divide it and their least common multiple equals the common denominator by the gcd condition. These are necessary restrictions. They do not bound the number of terms in general.

## Attribution within the study

**A337 and A339.** The direct and inverse searches both enter the sixteen-term classification. The single-vertex calculation ranges over 1,940 moduli. The saved component tables cover 990.

**A337 and A341.** A341 incorporates the shorter classification and draws intermediate consequences for seventeen and eighteen terms under the maximal-period hypotheses.

**A339 and A341.** The short signed lists and the inverse branch have a cap of sixteen. The cycle branch and subsequent weighted tests use their own cutoffs.

**A341 and A342.** The independent computation checks the final residue counts. For seventeen and eighteen terms the missing-pair search covers moduli from 35 through 1,949. For nineteen and twenty terms the fixed-modulus search for missing pairs runs through 3,499. A uniform argument handles the missing-pair branch from modulus 3,500 onward.
