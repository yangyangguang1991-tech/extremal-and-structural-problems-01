# Constant coverings by six or seven rational Beatty sets

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A330

**Result.** Under the covering hypotheses below, six or seven sets form a constant covering if and only if they are binary. Their respective periods are 63 and 127. The proof includes a finite search. A second enumeration uses a weaker weight bound. A third check rules out all the nonbinary numerator lists of the first search by rational constraints on shifts.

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

This exhausts the ways of having several maximal periods in the stated range. The unique maximal period equals $\operatorname{lcm}_i d_i=q$ by the gcd assumption. Its terms are precisely the unit numerators. There are at least $m$ nonzero classes up to sign among all residues, so $q\ge2m-1$.

## A finite search for the numerators

For each $m=6,7$ take $2m-1\le q\le B_m$ and each possible number $3\le t\le m$ of units with $q\le B_t$. Normalize one unit numerator to one. If every inverse class has a neighbor at ratio two, $q$ is odd and doubling permutes those classes. Every cycle has length the least $s>0$ with $2^s\equiv\pm1\bmod q$, so $2^t\equiv\pm1\bmod q$. If this fails, or $q$ is even, choose an anchor with no ratio two. Its other ratios start at three. Otherwise allow two as well.

Enumerate distinct first-row ratios in increasing order. Each ratio $r$ gives a numerator $\pm r^{-1}$ when $(r,q)=1$. To bound the score of a partial choice fill the remaining slots with the smallest available consecutive integers, even allowing nonunits in the bound. Use the prefix minimum of $\lceil10^6 U_q(j)\rceil$ through each ratio. Prune only when the resulting upper bound is below $10^6$. For all-unit lists the final numerator is forced by the total sum modulo $q$. Verify the final ratio and its order. For mixed lists complete by increasing nonunits with last entry likewise forced. In both cases enumerate all free signs.

With the total zero modulo $q$, checking pairs and triples suffices for proper subsets by complementation. Test every unit row against the same bound. Finally scale each possible unit numerator to one, sort the resulting list numerically and retain the least of the resulting comma-separated strings. This is a canonical representative because it uses every scaling that yields a one. The search produces the following counts, including repetitions before taking representatives.

$$
\begin{array}{c|rr}
 m&6&7\\\hline
 \text{completed lists}&2318&845259\\
 \text{subset test passed}&1945&720232\\
 \text{all rows passed}&20&44\\
 \text{scaling orbits}&9&15
\end{array}
$$

## Testing the shifts directly

Anchor the largest numerator at shift zero. Each other shift runs over one reduced period $d_i$. If the multiplicity is one, add only disjoint supports and verify the final union. For higher multiplicities encode the indicators as base-eight integers with one digit per residue. Adding at most seven indicators has no carries. Enumerate the sums from one half with their occurrence counts and for every sum from the second half look up the difference from the target. This counts all compatible assignments exactly.

The only nonzero counts are one each at $q=63$ and $q=127$, with ascending powers of two starting at one. The shift test and the direct binary construction agree. The primary calculation checks the direction of rounding by cross multiplication. The denominators are below $3q^3/2$ and the products against rounded bounds are at most $3\cdot10^6q^2+3q^3/2$, within the exact integer range of binary64. The packed shifts use arbitrary precision integers.

## Checking with a different enumeration

The second program generates unsigned inverse classes before choosing signs and uses $V_q$ rounded up by integer division. It anchors a class missing two if such a class exists. Otherwise it follows the doubling orbit of one. A cycle of size $t$ fixes the entire class set. For shorter cycles it allows every completion containing one and two when the cycle length divides $t$. All proper subsets are checked. Of 8813370 unsigned lists, 515 reach the sign enumeration and yield 43 representatives including the original 24.

This time anchor the numerator one and generate the supports from the residue inequality. A linear projection modulo $2^{32}$ filters possible matches between sums of indicators. The program keeps every pair with matching projections and tests the 973 matches in full coordinates. Therefore possible collisions cannot hide a solution. The two surviving counts agree with the primary test. Both searches share the maximal period reduction.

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

Among the 24 primary representatives the rational test rejects six by a row sum below one, four by an empty initial difference set and twelve by consistency. It leaves the same two binary lists.

## Shifts for the binary representative

For $q=2^m-1$ take numerators $a_i=2^{m-i}$ in decreasing order. Their sum is $q$, so this representative must partition the residues. Every proper nonempty sum is strictly between zero and $q$. Set $r_1=0$. The first support occupies zero and every odd residue through $q-2$, since $\lfloor jq/a_1\rfloor=2j-1$ for $1\le j<a_1$.

At step $i\ge2$ put $s=2^{i-1}$. The unused residues are $s,2s,\ldots,2^m-s$. The shift must be one of them. If $a_i>1$ the second point before reduction is $r_i+2s-1$. This must exceed $q$ since otherwise it is either not divisible by $s$ or reduces to zero. Thus $r_i>2^m-2s$ and the only possibility is $2^m-s$. The points with $1\le j<a_i$ now reduce to $(2j-1)s$, since $\lfloor jq/a_i\rfloor=2sj-1$. Together with the shift these occupy exactly the odd multiples of $s$. This proves the induction. The last singleton uses the last available point.

The shifts are therefore uniquely $r_i=1-2^{i-1}\bmod q$ after anchoring. Unit scaling and translation give precisely the binary family and prove sufficiency, including all multiplicities obtained by scaling.

## Reproduction

Run in the code directory.

```
node 164-verify.cjs
node 164-audit.cjs
python -B phase-164.py
```

The first program generates the numerator and shift table. The second compares with the included results and also reports search counts on standard error. The Python check reads the primary table, so its coverage depends on the numerator enumeration. The argument does not allow repeated numerators or a proper zero subset.
