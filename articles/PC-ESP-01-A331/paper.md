# A classification of constant coverings by eight rational Beatty sets

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A331

**Result.** Under the covering hypotheses below, eight sets give a constant covering precisely in the binary case with $q=255$. The enumeration leaves six candidate numerator lists up to scaling. A sharpened sine estimate removes all five nonbinary lists before any choice of shifts. We also give two different finite tests of the shift obstruction.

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

## Small groups and uniqueness of the maximal period

The following bounds use the short-cycle argument of [Graham and O'Bryant, Lemma 4.5](https://arxiv.org/pdf/math/0407306#page=19). See also [the cycle estimate](https://arxiv.org/pdf/math/0407306#page=20) and their [acknowledgments](https://arxiv.org/pdf/math/0407306#page=24) crediting Greg Martin with the main idea of the lemma. Use the indicated cutoffs $z$ and period bounds $B_t$.

$$
 \begin{array}{c|rrrrr}
 t&3&4&5&6&7\\\hline
 z&1&2&2&3&3\\
 B_t&7&17&33&730&2188
 \end{array}
$$

If each row has a ratio at most $z$, choose one such outgoing edge per vertex. On a directed cycle the product is greater than one and is $\pm1$ modulo $d$. Hence $d\le z^t+1\le B_t$. Otherwise in a row missing all such ratios, the sum for $d>B_t$ is at most $\sum_{r=z+1}^{z+t-1}U_{B_t+1}(r)$. Direct substitution gives upper bounds $0.994,0.852,0.977,0.885,0.996$, respectively. All contradict the required sum. The argument uses the monotonicity of the true weights before replacing them by the rational bounds.

If there are several maximal periods and one occurs three times, that period is seven by its bound and $\varphi(d)\ge6$. No other period can be a multiple of seven, by maximality. The density sum from the three terms with period seven and the sum from the remaining terms have coprime denominators. Since their total is integral, both are integers, contradicting the proper subset condition.

For two maximal periods each occurring four times, each lies in $\{11,13,15,16,17\}$ by the bound and $\varphi(d)\ge8$. Any two distinct choices are coprime. Every other period divides one of them and is greater than one. Grouping by these coprime denominators again contradicts the subset condition.

This exhausts the ways of having several maximal periods in the stated range. The unique maximal period equals $\operatorname{lcm}_i d_i=q$ by the gcd assumption. Its terms are precisely the unit numerators. There are at least $m$ nonzero classes up to sign among all residues, so $q\ge2m-1$.

## A short cycle at large periods

When $q\ge66$, if some row on the unit vertices had no ratio two, three or four, the at most seven terms would give a sum no larger than

$$
                    \sum_{r=5}^{11} U_{66}(r)\le 95865/100000<1.
$$

Thus every vertex has an outgoing edge with label in $\{2,3,4\}$. The product along a cycle of length $s$ is congruent to $\pm1\bmod q$. Since $4^3+1=65$, we have $4\le s\le8$ and $q\le4^8+1=65537$. Enumerating divisors of each such product plus or minus one, keeping those at least 66, and adjoining the periods 15 through 65 gives 309 possible periods. Two cycles can occur only as two disjoint four-cycles.

For $q\le65$ enumerate all sets of inverse classes containing one and subject to the small group bounds. For larger $q$, choose one allowed outgoing edge at each vertex. Each component has exactly one cycle. Normalize a cycle vertex to one and enumerate the ordered edge labels until the first return, rejecting intermediate repetitions. Vertices outside the cycles can all be added in order of increasing distance to a cycle, as predecessors $x/r$ using allowed unit labels. Cycle orders on the same vertex set have the same possible completions. If there are two cycles, enumerate the second with all unit scalings and require disjointness.

Check every row using the prefix minimum of $\lceil10^5 U_q(j)\rceil$ up to each ratio. Deduplicate inverse class sets, then fix the numerator one and invert the other classes with both signs. Enumerate nonunit numerators in increasing order, using the total sum modulo $q$ to determine the final nonunit when present. For a zero total it suffices to test subsets of sizes two through four by complementation. Scale each possible unit numerator to one, sort the numerators, and take the lexicographically smallest resulting string. This uses all representatives containing one and therefore identifies the scaling orbit.

The primary program checks 6082785 class lists with repetitions. After the row test and deduplication it has 3432. The completion gives 15145 lists of zero total modulo $q$, of which 31 pass the proper subset test. There are six representatives. In the weight calculation the upward rounding is verified by cross multiplication. Products are bounded by $3\cdot10^5q^2+3q^3/2<2^{53}$ in this range.

## Excluding the five exceptional lists by row sums

At $q=37$ the list is $(1,16,17,18,31,33,34,35)$. The row for 18 has ratios $18,15,12,3,14,6,9$. The rational bound below gives less than one. At $q=129$ there are four lists. In each case the inverse classes of the units are $1,2,4,8,16,32,64$ up to sign. Put $\theta=\pi/129$. Using $\csc x=\cot(x/2)-\cot x$ and $64\theta=(\pi-\theta)/2$,

$$
    \sum_{j=1}^{6}w_{129}(2^j)
        =\sin\theta(\cot\theta-\cot(64\theta))=2\cos\theta-1<1.
$$

Thus the only possible list is the binary one at 255. The rational verification below also handles 129 directly.

## An additional test using differences of shifts

After the numerator search we can check the remaining orbits without a global search over shifts. In a row $j=a$ for a unit numerator $a$, only unit numerators occur. Divide by the term for $a$. For another unit numerator $b$ let $s$ be the signed least residue of $a/b$ and $x=r_b-r_a$. Its relative term is

$$
 Z_{ab}=\xi^{ax}\frac{1-\xi^{-1}}{1-\xi^{-s}},\quad
 |Z_{ab}|=w_q(|s|),\quad
 \arg Z_{ab}=\frac{\pi}{q}\big(2ax+s-1+q\mathbf1_{s<0}\big)\pmod {2\pi}.
$$

This follows by factoring the denominator as $2i\exp(-\pi i s/q)\sin(\pi s/q)$. Write $S_a=\sum_{b\ne a}|Z_{ab}|$ over units. Let $\Delta$ be the circular distance of this argument from $\pi$ and $w=|Z_{ab}|$. Necessarily $S_a\ge1$ and $|1+Z_{ab}|\le S_a-w$. Squaring gives

$$
             2w(1-\cos\Delta)\le (S_a-1)(S_a+1-2w).
$$

Use $w\ge1/|s|$ by the sine multiple inequality. For an upper bound on $S_a$ put $L=333/106<\pi<H=355/113$ and $P(t)=1-t/6+t^2/120$. The code uses

$$
      w_q(r)\le\frac{P((L/q)^2)}
                {r\big(P((Hr/q)^2)-(Hr/q)^6/5040\big)} .
$$

Indeed $\sin x/x$ is decreasing here. The numerator uses its Taylor upper bound at the lower endpoint and the denominator a positive Taylor lower bound at the upper endpoint. The bounds on $\pi$ follow from the alternating arctangent series and Machin's formula. If $\Delta=\pi d/q$ with $0\le d\le q$, set $t=(Ld/q)^2$. Then $1-\cos\Delta\ge t/2-t^2/24+t^3/720-t^4/40320$ by monotonicity and the alternating tail. All comparisons are rational.

Let $C_{ab}$ contain the differences $x\bmod q$ surviving the necessary inequality. Remove $x$ if $-x\notin C_{ba}$ or if some third unit $c$ has no $z\in C_{ac}$ with $z-x\in C_{bc}$. Repeat to stability or until a set is empty. A true assignment supplies every required witness at every deletion step. A nonempty outcome need not in general certify a solution. For each surviving binary list the program checks that every difference set is the singleton specified by the binary shifts.

For these six lists the row test alone excludes the five exceptional lists. The differences for 255 agree with the binary shifts.

## Two further checks of the exclusions

Fix the shift for one at zero. In a prime field of order $L$ take $z$ of order exactly $q$. A constant covering requires the sums with weights $z^x$ and $z^{2x}$ both to vanish for these odd periods. A nonunit numerator has zero contribution by repetition of the shorter period, checked for all shifts. The numerator one contributes $(1,1)$. For each other unit $a$ the pair at shift $r$ has coordinates

$$
               z^{kr}\sum_{j=0}^{a-1}z^{k\lfloor jq/a\rfloor},
                         \qquad k=1,2.
$$

Form one list of sums for the first three free units, and another of $(-1,-1)$ minus sums for the remaining ones. Sort the pairs encoded as $xL+y$ using representatives in $[0,L-1]$. The lists are disjoint in each case. Their lengths per representative are shown below.

$$
\begin{array}{c|rr|rr}
 q & L & z & \text{first} & \text{second}\\\hline
 37&20000573&11999543&50653&1874161\\
 129&20000161&4847807&2146689&2146689
\end{array}
$$

Trial division checks primality and testing all smaller positive exponents checks the order. The program verifies $4L^2<2^{53}-1$ and uses exact integer arithmetic in this range. An intersection would give only a necessary condition.

The second enumeration completes ordered cycles by arbitrary unused classes, without any connectivity requirement. It uses the looser $V_q$ with integer rounding and checks all proper subsets. The 309 periods give 5298 starting sets and eight representatives, including the six above and additional lists at 37 and 41. Each nonbinary list has at most one nonunit numerator. Let $d$ be its period, or one if absent. The sum $G$ of the unit indicators must satisfy $G(x)-G(x+d)=0$. Two fixed linear projections modulo $2^{32}$ give necessary tests. The program retains all sources of each projected pair and finds no cancellation for any of the seven nonbinary lists. For the binary representative both searches check the unique anchored shifts.

## Shifts for the binary representative

For $q=2^m-1$ take numerators $a_i=2^{m-i}$ in decreasing order. Their sum is $q$, so this representative must partition the residues. Every proper nonempty sum is strictly between zero and $q$. Set $r_1=0$. The first support occupies zero and every odd residue through $q-2$, since $\lfloor jq/a_1\rfloor=2j-1$ for $1\le j<a_1$.

At step $i\ge2$ put $s=2^{i-1}$. The unused residues are $s,2s,\ldots,2^m-s$. The shift must be one of them. If $a_i>1$ the second point before reduction is $r_i+2s-1$. This must exceed $q$ since otherwise it is either not divisible by $s$ or reduces to zero. Thus $r_i>2^m-2s$ and the only possibility is $2^m-s$. The points with $1\le j<a_i$ now reduce to $(2j-1)s$, since $\lfloor jq/a_i\rfloor=2sj-1$. Together with the shift these occupy exactly the odd multiples of $s$. This proves the induction. The last singleton uses the last available point.

The shifts are therefore uniquely $r_i=1-2^{i-1}\bmod q$ after anchoring. Unit scaling and translation give precisely the binary family and prove sufficiency, including all multiplicities obtained by scaling.

Here the descending numerators have shifts $(0,254,252,248,240,224,192,128)$ after anchoring.

## Reproduction

In the code directory run

```
node 165-verify.cjs
node 165-audit.cjs
python -B phase-165.py
```

The first program regenerates the six representatives. Both other programs use the included primary results. The second reconstructs the search with its own filters. The third checks the final lists with rational arithmetic. The two enumerations share the short-cycle necessity proof.
