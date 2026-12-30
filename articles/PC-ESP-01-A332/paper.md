# Nine rational Beatty sets and a phase bound for signed doubling

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A332

**Result.** Under the covering hypotheses below, nine sets give a constant covering exactly in the binary form with $q=511$. A local phase restriction for successive signed ratios of magnitude two holds for any number of terms when the two relevant row sums are at most $7/6$. The proof of the nine-set classification also involves a finite enumeration.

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

The remaining case with two maximal periods is a four-term group and a five-term group. If the four-term period is prime, it is coprime to the other maximal period, again impossible. At 16 the only available ratios $3,5,7$ give $\sum U_{16}(r)<0.803$. Thus this period must be 15. The other period $e$ shares a factor with 15, is incomparable with it under divisibility, has $\varphi(e)\ge10$ and satisfies $e\le33$. For the possibilities, a row omitting two has the following bounds, using the smallest four available ratios and $U_e$.

$$
\begin{array}{c|c|c}
 e&\text{ratios}&\text{upper bound}\\\hline
 21&4,5,8,10&0.813\\
 25&3,4,6,7&0.952\\
 27&4,5,7,8&0.779\\
 33&4,5,7,8&0.758
\end{array}
$$

So doubling permutes the five classes. All cycles have the same length, the order of two up to sign. Hence $e\mid2^5\pm1$, leaving only 33. There the ratios are $2,4,8,16$. With $\theta=\pi/33$, the identity $\csc x=\cot(x/2)-\cot x$ gives a sum of $2\cos\theta-1<1$, since $16\theta=(\pi-\theta)/2$. This also rules out the last case.

This exhausts the ways of having several maximal periods in the stated range. The unique maximal period equals $\operatorname{lcm}_i d_i=q$ by the gcd assumption. Its terms are precisely the unit numerators. There are at least $m$ nonzero classes up to sign among all residues, so $q\ge2m-1$.

## Forcing an edge of ratio two or three

We show that at $q\ge66$ each row of the unit group has ratio two or three. First suppose $q\ge2048$. If either ratio were available the row would already qualify, so assume both absent, normalize to one and write the other vertices as $4\le r_1<\cdots<r_{t-1}$. There must be a sixth such vertex with $r_6\le30$, since

$$
 \sum_{r=4}^8 V_{2048}(r)+3V_{2048}(31)<0.982 .
$$

For a smaller vertex $b$ and the ratio $v=|b/r_6|_q$ we have $r_6v\ge q-b$ since $b<r_6$. Thus $v\ge(q-30)/30>67$. At $r_6$ the six smaller vertices and at most two larger ones give a sum at most

$$
                 6 V_{2048}(67)+V_{2048}(2)+V_{2048}(3)<0.924,
$$

a contradiction.

For $66\le q<2048$ enumerate the other vertices in increasing order from four. Use $V_q$ rounded up in units of $10^{-5}$. At a partial list fill the available slots by the smallest remaining units for an upper estimate at one. Upon adding the sixth vertex after one, bound its two remaining contributions by those at two and three. If either upper estimate falls below one, prune. At every size with a sufficient first row, test all other rows. The program checks 2164726 such lists and none passes.

Choosing one edge per vertex yields a cycle of length $4\le l\le9$ as $3^3+1<66$. Hence $q$ divides $2^a3^{l-a}\pm1$ for $0\le a\le l$. The divisors at least 66 plus the periods 17 through 65 give 190 candidates, all at most 19684. Two cycles must have lengths four and four or four and five. Three cycles are impossible.

For $q\le65$ enumerate all sets of inverse classes containing one and subject to the small group bounds. For larger $q$, choose one allowed outgoing edge at each vertex. Each component has exactly one cycle. Normalize a cycle vertex to one and enumerate the ordered edge labels until the first return, rejecting intermediate repetitions. Vertices outside the cycles can all be added in order of increasing distance to a cycle, as predecessors $x/r$ using allowed unit labels. Cycle orders on the same vertex set have the same possible completions. If there are two cycles, enumerate the second with all unit scalings and require disjointness.

Check every row using the prefix minimum of $\lceil10^5 U_q(j)\rceil$ up to each ratio. Deduplicate inverse class sets, then fix the numerator one and invert the other classes with both signs. Enumerate nonunit numerators in increasing order, using the total sum modulo $q$ to determine the final nonunit when present. For a zero total it suffices to test subsets of sizes two through four by complementation. Scale each possible unit numerator to one, sort the numerators, and take the lexicographically smallest resulting string. This uses all representatives containing one and therefore identifies the scaling orbit.

There are 10633261 checks of class lists with repetitions, 21340 distinct passing lists, 153693 zero-total completions and 65 passing the proper subset condition. The final 13 representatives have the following data. Rows use the upward bounds already described. For the final weight bounds, both numerator and rounding checks are within $3\cdot10^5q^2+3q^3/2<2^{53}$ for the main search.

$$
  \begin{array}{c|r|r|r}
   q&\text{lists}&\text{units}&\max S_a\ \text{at most}\\\hline
   171&1&9&1.03844\\
   255&11&8&1.00102\\
   511&1&9&1.00053
  \end{array}
$$

Each list has its unit inverse classes in one complete doubling cycle. This is checked by tracing the orbit of one, recording the signs and verifying that the first return visits exactly as many distinct classes as there are units.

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

## A three-term phase restriction

Suppose $q>8$ and $a,b,c$ are distinct unit numerators with signed ratios $s=a/b=\pm2$ and $t=b/c=\pm2$ modulo $q$. In a constant covering, if $S_a,S_b\le7/6$, then $t=+2$.

Write $\theta_{ab}=\arg Z_{ab}$ and similarly for other pairs. The signed ratio for $a/c$ is $st=\pm4$. Subtracting the argument identities and using $sb\equiv a\bmod q$ gives

$$
 \theta_{ac}-\theta_{ab}-s\theta_{bc}
       \equiv\pi(\mathbf1_{st<0}-\mathbf1_{s<0})\pmod{2\pi}.
$$

The $s$-multiple of the sign term for $t$ vanishes modulo $2\pi$ since $s$ is even. Set $u=\theta_{ab}-\pi$, $v=\theta_{ac}-\pi$, $z=\theta_{bc}-\pi$. If $t=-2$ then $v-u\equiv\pi+sz\bmod2\pi$.

By taking real parts of the normalized equation, the row excess $S_a-1$ equals the sum of $|Z|(1-\cos(\arg Z-\pi))$ over all its nonleading terms. Each summand is nonnegative. Because $w_q(2)>1/2$, $S_b-1\le1/6$ gives $\cos z>2/3$. Thus $\cos(v-u)=1-2\cos^2 z<1/9$. But $w_q(4)\ge1/4$ implies

$$
\begin{aligned}
 S_a-1&\ge \tfrac12(1-\cos u)+\tfrac14(1-\cos v)\\
      &\ge \tfrac14\left(3-|2e^{iu}+e^{iv}|\right)
       =\tfrac14\left(3-\sqrt{5+4\cos(v-u)}\right)>\tfrac16.
\end{aligned}
$$

This contradiction proves the restriction at the stated inclusive endpoint. The enumeration uses the narrower bound $17/16$ for an additional direct check.

Each edge is the second edge of some consecutive triple. Hence all the signs on the doubling cycle are positive. At 171 this contradicts $2^9\equiv-1\bmod171$. At 255 the eight unit numerators then form a unit multiple of the first eight powers of two, a forbidden proper zero subset. Only $q=511$ remains and its numerators are $1,2,\ldots,256$ restricted to powers of two. The rational difference check separately rejects eleven lists at the initial pair stage and one during consistency.

## A second enumeration

The second program uses edges of ratio two, three or four. For $66\le q<258$ it searches normalized lists whose other vertices all start at five, using the upward prefix bounds on $U_q$. Of 617 lists passing the first row, none passes the others. At $q\ge258$, a row missing all three types of edge would force eight other vertices with maximum at most 16 since $\sum_{r=5}^{11}V_{258}(r)+V_{258}(17)<0.999$. At that maximum every other ratio would be at least $(q-16)/16\ge15$, giving a sum at most $8V_{258}(15)<0.54$.

Thus at $q\ge66$ there is a cycle of length four through nine with labels in $\{2,3,4\}$. Generate all ordered products and their neighboring divisors, checking the small periods separately. Anchor a cycle at the vertex with least internal upper sum and complete it from arbitrary unused units, which also covers disconnected graphs. The second search uses integer division with arbitrary precision for the weight bounds. The smaller modular products are below $262145^2$. It tests all proper subsets until a failure. The cycle divisors and periods 17 through 65 give 441 moduli. Including every modulus in the preliminary scan through 257 raises this count to 563. The program processes 16802 starting lists and 14976208 complete class lists, recovering exactly the same 13 representatives.

For each surviving list the second program independently uses $S_a<17/16$. The real-part estimate then forces circular distances from $\pi$ less than $\pi/6$ at ratios of magnitude two and $\pi/4$ at four since $(1-\cos(\pi/6))/2$ and $(1-\cos(\pi/4))/4$ exceed $1/16$. For each consecutive triple, fix the first shift at zero and enumerate both relative shifts modulo $q$, using units of $\pi/q$ for the angle tests. Twelve lists each have a triple admitting no shifts. The program checks uniqueness directly on the remaining binary list.

## Shifts for the binary representative

For $q=2^m-1$ take numerators $a_i=2^{m-i}$ in decreasing order. Their sum is $q$, so this representative must partition the residues. Every proper nonempty sum is strictly between zero and $q$. Set $r_1=0$. The first support occupies zero and every odd residue through $q-2$, since $\lfloor jq/a_1\rfloor=2j-1$ for $1\le j<a_1$.

At step $i\ge2$ put $s=2^{i-1}$. The unused residues are $s,2s,\ldots,2^m-s$. The shift must be one of them. If $a_i>1$ the second point before reduction is $r_i+2s-1$. This must exceed $q$ since otherwise it is either not divisible by $s$ or reduces to zero. Thus $r_i>2^m-2s$ and the only possibility is $2^m-s$. The points with $1\le j<a_i$ now reduce to $(2j-1)s$, since $\lfloor jq/a_i\rfloor=2sj-1$. Together with the shift these occupy exactly the odd multiples of $s$. This proves the induction. The last singleton uses the last available point.

The shifts are therefore uniquely $r_i=1-2^{i-1}\bmod q$ after anchoring. Unit scaling and translation give precisely the binary family and prove sufficiency, including all multiplicities obtained by scaling.

The shifts in descending numerator order are $(0,510,508,504,496,480,448,384,256)$.

## Reproduction

From the code directory run

```
node 166-verify.cjs
node 166-audit.cjs
python -B phase-166.py
```

Both later commands read the supplied primary results. The second carries out its own enumeration. The Python calculation tests only the shift constraints on the supplied representatives. The three checks share the Fourier equations.
