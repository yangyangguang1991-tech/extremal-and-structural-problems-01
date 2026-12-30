# Maximal periods with up to fifteen occurrences and counts by covering multiplicity

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A335

**Result.** For a constant covering satisfying the hypotheses below, if any maximal reduced period occurs at most fifteen times, the covering is binary. In particular this gives a classification for three through fifteen sets. We count classes by multiplicity and give a divisor formula for multiplicity three. The numerical ranges overlap the separate studies of smaller lists. The short-group proof and complete-orbit argument of [companion note PC-ESP-01-A334](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A334/paper.md) and [companion note PC-ESP-01-A333](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A333/paper.md) are included in the appendices.

## Setting and prior work

For integers $q,m\ge3$, distinct integers $0<a_i<q$ and integer shifts $r_i$, put

$$
 B^q_{a_i,r_i}=\{\lfloor jq/a_i\rfloor+r_i:j\in\mathbb Z\}.
$$

Assume $\gcd(q,a_1,\ldots,a_m)=1$ and that no nonempty proper subset of the numerators has sum divisible by $q$. A constant covering requires every integer to lie in the same number of these sets. We allow multiplicity greater than one.

[Graham and O'Bryant, Conjecture 1.4](https://arxiv.org/pdf/math/0407306#page=7) proposed the covering classification and proved it through five sets in [Theorem 4.7](https://arxiv.org/pdf/math/0407306#page=21). Their [Theorem 4.2](https://arxiv.org/pdf/math/0407306#page=13) proves sufficiency of the binary construction, including its multiplicity. See also the [journal formulation](https://www.impan.pl/shop/en/publication/transaction/download/product/83355#page=5). [Tan and Zhang, Theorem 1.1](https://arxiv.org/pdf/2609.01570v2#page=2) address partitions. We do not use their single-cover result.

Call the following form binary, allowing reordering, a unit $\delta$ and a common shift $\gamma$ modulo $q$.

$$
 q=2^m-1,\qquad a_i\equiv\delta 2^{m-i},\qquad
 r_i\equiv\gamma-\delta^{-1}2^{i-1}\pmod q,\qquad 1\le i\le m.
$$

The order condition in the conjecture would give $q\mid 2^m-1$. Once the numerator pattern is known, a smaller divisor is impossible since the binary expansion of $q$ gives a forbidden proper subset sum.

## Fourier equations and maximal periods

We derive the formula of [Graham and O'Bryant, Theorem 1.1](https://arxiv.org/pdf/math/0407306#page=3), using the positive sign in the Fourier exponent. Write $[x]_d$ for the least nonnegative residue and $|x|_d=\min([x]_d,[-x]_d)$. Put $g_i=\gcd(q,a_i)$, $d_i=q/g_i$, $b_i=a_i/g_i$ and $\xi=\exp(2\pi i/q)$. The indicator at $x$ equals one precisely when $[-b_i(x-r_i)]_{d_i}<b_i$, since the interval from $b_i(x-r_i)$ inclusive to $b_i(x-r_i+1)$ exclusive must contain a multiple of $d_i$. Thus the support modulo $d_i$ consists of $r_i-b_i^{-1}j$ for $0\le j<b_i$.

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

Use $X=\{|b_i^{-1}|_d:i\in T\}$. A zero subset among the actual $b_i$ in $T$ gives a zero subset among the original numerators by multiplication by $q/d$. It must therefore be the whole covering. If $T$ is the whole covering then $d=q$ and its total must be zero modulo $d$. In particular the necessary sign test concerns the inverses of $X$.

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

The cycle argument adapts [Graham and O'Bryant, Lemma 4.5](https://arxiv.org/pdf/math/0407306#page=19) and [its proof](https://arxiv.org/pdf/math/0407306#page=20). Their [acknowledgments](https://arxiv.org/pdf/math/0407306#page=24) credit Greg Martin with its main idea. If some row misses both two and three, anchor it at one, omit two and three and search below the corresponding smaller cutoff. Otherwise choose a shortest cycle of edges $x\to |fx|_d$ with $f\in\{2,3\}$ a unit and both endpoints in the set. Unless there is already a doubling cycle, it must use a three. No other edge between cycle vertices is possible, since it would shorten the cycle. The labels give distinct neighbors for $d\ge23$. Start at one, trace all simple cycles up to the cap and require the first return to one. Normalize at each vertex and take the least sorted encoding under scaling to remove duplicates.

From a singleton or a cycle one may add arbitrary remaining unit classes. In any selected row order the available vertices by increasing ratio. Branch on the first chosen extension in this order, banning earlier choices until that level returns. The next row can be chosen afresh, since each completion has a first new element in the current order. The code needs no connectivity assumption. In each row use the prefix minimum of $\lceil10^7 U_d(r)\rceil$ computed with arbitrary precision integers. It bounds the scaled true weight by monotonicity. If the largest $\ell$ remaining bounds cannot fill the deficit, the node fails. At each permissible final size whose rows pass, test both subset conditions with a full multiplicity table. Continue to consider longer lists if allowed. The sums of at most fourteen scaled weights fit signed 32-bit integers. At most $2^{15}$ subsets contribute to any count, which fits an unsigned 16-bit integer.

$$
\begin{array}{c|r|r|r|r|r}
 t&\text{singleton visits}&\text{cycle starts}&\text{cycle visits}&\text{tables}&\text{hits}\\\hline
 11\text{ to }13&2634732&2476&27747&112&0\\
 14\text{ to }15&51879546&12770&110674&635&0
\end{array}
$$

The counts are traversal totals, including repeated configurations. There is no survivor outside the case of a full doubling cycle. This proves the exclusion lemma subject to the stated computations.

## Conclusion of the classification

The lemma forces a complete doubling cycle when $11\le t\le15$. Inversion reverses such a cycle, giving a complete orbit among the reduced numerator classes. The second appendix proves that the orbit is the entire covering and forces the binary shifts. The first appendix treats $t\le10$. Thus the asserted classification follows. A nonbinary example would require every maximal period to occur at least sixteen times. In the range $16\le m\le31$ this forces a unique maximal period equal to $q$ but would still allow smaller periods. See [companion note PC-ESP-01-A341](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A341/paper.md) for a larger finite range.

## Counting binary classes

Use the $m$-bit expansion of $1\le\delta<q=2^m-1$ with $(\delta,q)=1$. Multiplication by two rotates the bits. All $m$ rotations are distinct since $2^j\not\equiv1\bmod q$ for $0<j<m$. Each bit occurs once in each position. Consequently $\sum_i a_i=q\,s_2(\delta)$ and the multiplicity equals the number $s_2(\delta)$ of ones.

Two parameters yield the same unordered numerator set exactly when they are related by a rotation. The same rotation permutes the corresponding shifts in the binary formula, since the inverse parameter rotates backwards. There are no other shift choices after a common translation is fixed. Because the densities distinguish the sets, a stabilizing translation must preserve each set separately. Its period must be divisible by $q$, since each reduced density has denominator $q$. Thus the numbers of binary families modulo reordering and common translation are

$$
 N_{m,c}=\frac{1}{m}\#\{1\le u<q:(u,q)=1,\ s_2(u)=c\},
             \qquad \sum_c N_{m,c}=\varphi(q)/m .
$$

Keeping translations distinct multiplies each count by $q$. No further scaling or reflection is factored out. The counts are symmetric under $c\mapsto m-c$ by $u\mapsto q-u$. These formulas apply to binary families for every $m$. Their interpretation as counts of all coverings uses the classification.

## A divisor formula for multiplicity three

For $d\mid q$, $d>1$, let $H_d$ be the subgroup of units generated by two, $r_d=m/|H_d|$ and $B_d=\#\{u\in H_d:-1-u\in H_d\}$. Then, with $\mu$ the Möbius function,

$$
  6N_{m,3}=(m-1)(m-2)+
      \sum_{\substack{d\mid q\\d>1}}\mu(d)\left(
      r_d^2B_d-3r_d\mathbf1_{-1\in H_d}+2\mathbf1_{d\mid3}\right).
$$

Here the summation is over divisors $d>1$. To see this, count ordered triples of distinct bit positions and translate the first position to zero modulo $m$. There are $m$ choices for the original first position. Rotation preserves the gcd. The remaining two ordered positions $i,j$ must be distinct and nonzero. For each $d>1$ count $1+2^i+2^j=0\bmod d$. Allowing all positions gives $r_d^2B_d$. Each of the conditions $i=0$, $j=0$, $i=j$ contributes $r_d$ exactly when $-1\in H_d$, since both $-2$ and $-1/2$ belong to that same coset. Their pairwise and triple intersections all contribute $\mathbf1_{d\mid3}$. Inclusion and exclusion gives the displayed summand. For $d=1$ the count is $(m-1)(m-2)$. Möbius inversion selects coprime sums. Finally the six orders of three bits and the $m$ rotations give the required normalization. This also gives zero for $m=3$, when all three bits would represent $q$.

The following lists run through multiplicities one to $m-1$, with the row totals on the right.

$$
\begin{array}{r|l|r}
 m& (N_{m,c})_c&\text{total}\\\hline
 11&1,5,14,28,40,40,28,14,5,1&176\\
 12&1,1,8,17,35,20,35,17,8,1,1&144\\
 13&1,6,22,55,99,132,132,99,55,22,6,1&630\\
 14&1,3,21,39,106,122,172,122,106,39,21,3,1&756\\
 15&1,7,22,81,164,258,367,367,258,164,81,22,7,1&1800
\end{array}
$$

## Reproduction

In the code directory use the following commands for the two caps, followed by the counting checks.

```
node 169-gap.cjs
node 169-audit.cjs
node 169B-gap.cjs
node 169B-scan.cjs
```

```
node 169-count.cjs
python -B triple-weights.py
```

The counting program checks coprime rotations for $3\le m\le15$, uniqueness of the anchored shifts, and one pointwise reconstruction at each occurring multiplicity. The Python calculation compares the divisor formula with direct enumeration of triples for every $3\le m\le52$. A second enumeration for the exclusion lemma is in [companion note PC-ESP-01-A336](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A336/paper.md). The primary proof here requires only the first route.

Use these commands for the appended arguments. The family generator can be compared with the supplied family table. The independent completion search and the shift test read the saved data. The direct ten-set program is a cross-check of that particular size. The Python orbit check verifies the small estimates and the finite shift table in the second appendix.

```
node 167-family.cjs
node 167-audit.cjs
node 167-verify.cjs
node 167-check.cjs
python -B orbit-check.py
```

## Appendix on groups of size at most ten

Here assume $3\le t\le10$. The group and Fourier notation are those above.

For the chosen group put $b_i=a_i/(q/d)$ and $X=\{|b_i^{-1}|_d\}$, where $|z|_d$ is the least absolute residue. The Fourier reduction above shows that the classes are distinct units up to sign and that

$$
\sum_{y\in X,\ y\ne x}w_d(|y/x|_d)\ge1,\qquad
w_d(r)=\sin(\pi/d)/\sin(\pi r/d).
$$

Multiplication by a common unit followed by taking absolute representatives permits any element to be normalized to one. Use the bounds $U_d,V_d$ from the Fourier argument above. Both $w_d$ and $V_d$ are decreasing on the relevant interval.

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

In the last case $M=3d-2>2d-2$, so the orbit must be the entire covering. The interval contains at least $d-1$ residues. If two further reduced numerators $y,z$ were present in $T$, at least one of $-y,-z$ would be represented. Adjoining the corresponding element gives a nonempty zero sum omitting the other one. Thus there is at most one further element.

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

For the strict estimate, $-\cot(3\pi/4-x/4)<1$ and $\sin x\sec(x/2)=2\sin(x/2)<x$. For $s\ge7$ we have $d\ge43$ and $2\pi/d<11/72$. Again every ratio must be positive two, impossible since $2^s\equiv-1\pmod d$.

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
