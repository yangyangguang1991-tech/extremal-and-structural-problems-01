# Two finite exclusions for eleven to fifteen inverse classes in Beatty coverings

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A336

**Result.** Consider eleven through fifteen distinct unit classes up to sign modulo $d$. Under the row and subset conditions below, they must contain a complete doubling cycle. Two searches prove this finite exclusion using different thresholds, edge labels and sign tests. The conclusion is about necessary conditions in [Graham and O'Bryant's covering problem](https://arxiv.org/pdf/math/0407306#page=7). It does not assert that lists passing the conditions admit shifts.

We recall why the restrictions arise. Write $q$ for the original common denominator and $d$ for a maximal reduced period. In the programs the variable named $q$ denotes this latter period. The hypotheses on the covering are as follows.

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

## The two subset conditions

Fix $d\ge3$ and $t$ distinct unit classes up to sign $X$ modulo $d$. We represent them in $(0,d/2)$. For $x\in X$ choose either representative $c_x$ of its inverse up to sign. The test is whether these representatives admit signs with one of the following properties.

- No nonempty subset sums to zero. In this case require $d$ to be composite.
- Only the empty set and the entire set sum to zero.

For a maximal period $d$, the signed inverses represent the reduced numerators $b_i$. Multiplication by $q/d$ turns a zero subset modulo $d$ into a zero subset of the original numerators modulo $q$. Such a nonempty subset must be the entire covering. The composite restriction in the first case arises as follows. At a prime maximal period the vanishing equations include every nonzero frequency of the group of sets with that period, so their combined indicator is constant. Their reduced numerators then sum to zero modulo $d$, forcing the group to be the entire covering.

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

## A second full enumeration

A separate large-period calculation branches on inclusion or exclusion of the first available multiple, recomputing the available contribution bounds after each exclusion. It uses the looser bounds $1/r+3/(2D)$ and $x/(g(D-y))+3/(2D)$ at scale $10^7$. For missing two the cutoff 2750 takes 646819 visits. For missing two, three and four the cutoff 410 takes 1932637 visits. Neither search leaves an undecided branch.

Below 410 the second fixed-period search allows the normalized row at one to miss all three labels. Below 2750 it also considers a shortest cycle in labels two, three and four. Lengths one and two are impossible as $d\ge23$ and the product would be at most sixteen. Two consecutive twos, even across the end, give a shortcut labelled four. For each remaining cyclic word the product must equal $\pm1$ modulo $d$. Reconstruct the cycle starting at one and reject early repetitions and shortcuts. In this search the presence of a doubling orbit elsewhere in the set is allowed.

The word generator uses one representative per rotation. A separate program verifies the encoding, product, least rotation, forbidden adjacency and absence of duplicates. A word contributes as many distinct rotations as its least period. For each length $j=3,\ldots,15$, the total is checked against

$$
          \operatorname{tr}\left(\begin{pmatrix}0&2\\1&2\end{pmatrix}^j\right).
$$

The states are two and a label other than two. The two choices for the latter give the second column. The trace imposes cyclic adjacency. The count has initial terms $2,2$ for lengths zero and one and recurrence $a_j=2a_{j-1}+2a_{j-2}$. Equality with the count of distinct rotations verifies completeness.

The second weight bound is $1/(r(1-z/6+z^2/130))$ with $z=10r^2/d^2$. Indeed for $u=\pi r/d$, $u^2<z\le5/2$, the alternating series gives

$$
 \frac{\sin u}u\ge1-u^2/6+u^4/120-u^6/5040
       \ge 1-u^2/6+u^4/130\ge1-z/6+z^2/130 .
$$

Use upward rounding and prefix minima as before. Maintain the uniquely represented residues $V$ by $V'=(V\setminus(B+a))\cup((V+a)\setminus B)$. At final tests fix the sign of one positive by simultaneous negation, then enumerate all other signs. A nonempty proper zero subset already present cannot be repaired by adding further terms.

There are 387941 word representatives, 667264 cycle starts, 196127739 visits and 121 final sign searches. The 4101 signed outputs all contain a doubling orbit. The last two columns count zero-free and full minimal records. These are traversal counts. Different cycle seeds can yield the same signed set, even before quotienting by unit scaling.

$$
 \begin{array}{r|r|r|r|r}
 d&t&\text{cycle length}&\text{zero-free}&\text{full}\\\hline
 683&11&11&0&2\\
 2047&11&11&2046&2\\
 2049&11&11&2048&0\\
 2731&13&13&0&3
 \end{array}
$$

The check traces doubling directly on the signed numerator classes. Inversion reverses the direction of a complete doubling cycle and hence preserves its presence. This last fact does not make zero sums invariant under inversion.

## A limited additional search

A separate program searches from a missing two for $t=11,12,13$ up to periods $471,825,1443$, respectively, using scale $10^6$. These are only the windows of this extra test. They coincide with the integer parts of $(7/4)^t$, as in the question studied in [companion note PC-ESP-01-A343](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A343/paper.md). Neither full enumeration depends on an external period cutoff.

For a prefix of total $H$ and last representative $a$, a minimal signed zero sum requires a unique prefix representation $s$ with $2s\equiv H\pm a\bmod d$. This follows by moving the last sign to the other side. The code also tests uniqueness for the whole list at composite periods. Across 587242942 visits only periods 127 and 257 reach a final test and neither passes. A diagnostic stop at twenty million visits per period was never reached.

## Reproduction

Run all commands in the code directory. The first four are the primary search.

```
node 169-gap.cjs
node 169-audit.cjs
node 169B-gap.cjs
node 169B-scan.cjs
```

```
node 169C-gap.cjs
node 169C-audit.cjs
node 169C-check.cjs
node 169-scan.cjs
```

The word check reads the beginning of the second fixed-period program and its saved JSON output. It verifies the actual rotation representatives and the exception table. The last program performs only the shorter additional search. The scripts use built-in Node.js modules. Both full paths use the same Fourier necessity proof and subset identity. The classification of actual coverings and the multiplicity counts in [companion note PC-ESP-01-A335](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A335/paper.md) also require the separate complete-orbit argument.
