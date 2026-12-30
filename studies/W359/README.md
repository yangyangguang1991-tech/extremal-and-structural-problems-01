# Even-modulus reciprocal and sine gaps with integer checks

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W359 · First edition

Under the unit budget the reciprocal minimum is less than $0.94$ and the sine minimum is less than $0.95$. The final section also gives a weaker comparison.

## Scope of the combined argument

The check on 14,953 intervals gives the five-percent sine gap. A different subdivision of 11,931 intervals gives the $0.97$ comparison. The latter bound would not imply the $0.95$ target. The reciprocal bound concerns a separate minimum.

## Articles and computations

The notation and programs in the main text follow A359. Each article below links to its complete argument, sources and reproduction instructions.

- [A359 · Verifying the even modulus bound with interval and integer arithmetic](../../articles/PC-ESP-01-A359/README.md) · [Full text](../../articles/PC-ESP-01-A359/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A359/code/README.md)
- [A358 · A uniform gap of five percent in the sine rows at even moduli](../../articles/PC-ESP-01-A358/README.md) · [Full text](../../articles/PC-ESP-01-A358/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A358/code/README.md)

## Main text

**Abstract.** We give the integer verification behind [companion note PC-ESP-01-A358](../../articles/PC-ESP-01-A358/paper.md), including the analytic reductions. A 14953-interval calculation and a separate small-modulus search establish the five-percent gap. An additional subdivision and a second search method give a comparison at the weaker threshold of 0.97. The two verification targets are distinguished below.

## Rows indexed by denominators

Let $A$ be a nonempty set of distinct unit classes modulo $q$ up to sign. Represent them by $1\le x<q/2$ and write $|u|_q$ for the nonnegative distance of $u$ to $q\mathbb Z$. With modular division set

$$
 r_{xy}=|y/x|_q,\qquad w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\qquad
 S_x=\sum_{y\ne x}w_q(r_{xy}),\qquad H_x=\sum_{y\ne x}1/r_{xy}.
$$

All sums are over $A$ unless indicated otherwise. Within a row the labels $r_{xy}$ are distinct. The row index is the denominator of the modular ratio. Inverting all vertices transposes the matrix but need not preserve the sum of representatives. In particular the subcritical result of [Tan and Zhang, Theorem 4.2](https://arxiv.org/pdf/2609.01570v2#page=10) concerns the opposite orientation with an additional size condition. In their acknowledgments, Graham and O'Bryant credit Greg Martin with the main idea of Lemma 4.5. For the Fourier method and its application to coverings, see [Graham and O'Bryant, Lemma 4.5](https://arxiv.org/pdf/math/0407306#page=19).

## Statement and application

For every even $q$ and every set as just defined with $\sum A\le q$ we prove

$$
 \min_x H_x<0.94,\qquad \min_x S_x<0.95 .
$$

These are uniform bounds. We do not assert that either bound is optimal.

Let $1\le u_1<\dots<u_n<q$ be units, let $v_i$ be integers and let $\zeta=e^{2\pi i/q}$. If $\sum_i\zeta^{v_i}/(1-\zeta^{u_i})=0$ and no two exponents sum to $q$, then $\sum_i|tu_i|_q>q$ for **every** unit $t$. Indeed otherwise those absolute representatives are distinct. Applying the automorphism of exponent $u_i^{-1}$ and dividing by summand $i$ shows by the triangle inequality that $S_{|tu_i|_q}\ge1$ for each $i$. At $q=2$ there is at most one term.

It follows that the positive exponent sum is at least $q$, as asked in [Graham and O'Bryant, Conjecture 5.1](https://arxiv.org/pdf/math/0407306#page=22). Equality requires exactly two complementary terms. With $u_1+u_2=q$ the necessary and sufficient shift condition by direct multiplication is $v_1\equiv v_2+u_1\bmod q$.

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

## Specialization to odd representatives and labels

Take $b=1$, $s=2$. Assume provisionally that every $H_x\ge0.93$. We show $F<10$. First suppose $F\ge256$. Put $P=\lceil F^3\rceil$, $K=\lceil20F\rceil$. Since $E_2(P)=E_1(P)/2$, the product bound gives $E_2(P)<2+20\log F$. At most $K$ classes would imply $F\le E_2(P)(1+K/P)<F$. With more classes the chosen maximum has $\alpha<1/(20F)$ and hence $d>10F$ for every nonordinary term. At price $1/5$ its row is at most

$$
 1/5+ E_2(P)K/P+(F+22)/(5F)<0.93 .
$$

Here use $K\le21F$ and check the decreasing ratios at $F=256$. Thus $F<256$. With $P=50000$, $K=1024$, the integer product check below gives $E_2(P)<9.7$. With at most $K$ classes this gives $F\le9.7(1+1024/50000)<10$. Otherwise take $\lambda=0.15$. Each contributing nonordinary denominator is greater than $1025-2/0.15>1011$ and the row is bounded by

$$
 0.15+9.7\cdot1024/50000+2(256+4.4/0.15)/1011<0.93 ,
$$

a contradiction.

At each subsequent stage let $d_j$ denote the increasing sequence of odd integers greater than one with no prime factor up to $P$. This includes every odd integer greater than one for $P=1$. With at most $K$ classes we have the sharper estimate

$$
 F\le E_2(P)\left(1+\sum_{j=1}^{K-1}1/d_j\right).
$$

With more, choose the maximum in class $K+1$ as before. At price $\lambda$ the total bound on its row is $\lambda(1-\alpha)$ plus the priced contribution of the fractions and the following upper bound for the priced ordinary part,

$$
 \sum_{j=1}^K\ \sum_{\substack{u\ \mathrm{odd},\,\rho_P(u)=1\\2d_ju\alpha\le1}}
 \left(\frac1{d_ju}-\lambda d_ju\alpha\right)_+ .
$$

Replacing any available residual factors by the smallest ones only increases this bound. All nonordinary denominators are odd, and one is impossible since $d\alpha>1/2$. We can also omit three. For the first four stages $\alpha\le1/6$. In the fifth, $x$ is the fourth largest representative and $\alpha<1/4$. If $d=3$ then $h=l=1$ since $l$ is odd and $1-3\alpha>1/4$. Thus $y=q-3x>x$, and $x,y$ and two other representatives greater than $x$ would exceed the budget.

## Verification on the continuous intervals

For each row of the table the input bound $F_0$ is used to rule out more than $K$ classes. The first four upper bounds are below $0.93$. The fifth uses the additional hypothesis $\min H_x\ge0.94$. The final column bounds $F$ once the class bound is established.

$$
 \begin{array}{r|r|r|r|r|r}
 P&K&F_0&\text{intervals}&\text{upper bound}&\text{next}\\ \hline
 41&20&10&1118&0.929559&4.31\\
 13&10&4.31&1070&0.929567&3.44\\
 7&7&3.44&1342&0.928887&2.97\\
 3&5&2.97&2659&0.928991&2.27\\
 1&3&2.27&8764&0.939577&1.59
 \end{array}
$$

The code **even-gap.cjs** constructs a subdivision and verifies it in a separate function given only triples of integers. The following rules specify the check independently of how the subdivision was found. Let $D=10^8$. Each triple $(H,p,R)$ covers $[L/D,H/D]$ at price $\lambda=p/100$, beginning at $L=0$ and carrying each right endpoint forward. The last endpoint must reach $1/(K+1)$, and the test of denominator three is required only on the feasible portion. The verifier uses $2\le p\le150$ and $5\le R\le32768$.

1. Sieve the primes and round each product step upward on scale $10^{17}$. Compute the $d_j$ separately by factor removal. Check the next bound on $F$ and charge $\lambda(1-L/D)$. If $L<5000$, bound the ordinary part by $E_2(P)\sum_{j\le K}1/d_j$. Otherwise sum over allowed odd labels $3\le r\le1000$ with $2rL\le D$, taking $(1/r-\lambda rL/D)_+$. Larger labels have $pr^2L\ge100D$.
2. For odd $5\le d\le R$ use all positive $h$ coprime to $d$ from $\lfloor dL/D\rfloor$ through $\lfloor dH/D\rfloor+1$. Other centers cannot satisfy $|d\alpha-h|<1/2$. Put $z=\max(0,dL-hD,hD-dH)$, so $|d\alpha-h|\ge z/D$. Discard centers with $2z>D$ or $pdz\ge100D$.
3. For odd $l$ from one through eleven use weight $1/l$, placing the entire remaining harmonic allowance at thirteen. All input bounds exceed that initial sum. Use the factor $d^{-1}(1-pdl^2z/(100D))_+$ and skip $2lz>D$. This is an upper bound by the decreasing weight argument. Round gains upwards and subtract only downward-rounded weights when computing the residual allowance.
4. Add $2(F_0+4.28/\lambda)/(R+1)$ for the remaining denominators. Require a strict comparison against the threshold of that stage. All rounding of contributions uses integers. Index products preceding conversion to arbitrary precision stay below $2^{53}$ for the feasible endpoints, or in a cutoff comparison are already strictly larger than $10^{10}$, where rounding cannot reverse the decision.

The largest verified upper bound is $93957692025561240/10^{17}$, on $[4133125,4134687]/10^8$ with $p=36$, $R=2048$. This bounds an interval, with no assertion of attainment. Under $\min H_x\ge0.94$ the last stage implies at most three vertices. Each row then has weight at most $1/3+1/5$ because the labels are distinct odd integers greater than one. This proves the claimed strict bound on the minimum reciprocal sum.

## From reciprocal rows to sine rows

Suppose $\min S_x\ge0.95$. Distinct positive odd representatives give $n^2\le q$ for $n=|A|$. When $q\ge4096$ this yields $H_x\ge0.95-5/(4\sqrt q)>0.93$. Thus the first four stages apply. Every representative is $d3^j$ for one of at most five odd values of $d$ coprime to three. In increasing order they are at least $1,5,7,11,13$.

For $4096\cdot2^i\le q<8192\cdot2^i$ with $i\ge0$, the condition $d3^j<q/2$ permits at most $8,7,6,6,6$ exponents respectively at $i=0$ and at most one more per doubling. Hence $n\le33+5i$. We obtain

$$
 S_x-H_x\le\frac{5(32+5i)}{4\cdot4096\cdot2^i}<0.01 .
$$

This contradicts the bound on $\min H_x$. The use of the first four stages before the fifth avoids assuming the stronger reciprocal threshold at the start.

For even $8\le q\le4096$ take $M=10^8$, $c=\lfloor M/(3q)\rfloor$ and

$$
 U_r=\lceil M/r\rceil+\lceil5Mr/(2q^2)\rceil .
$$

These weights dominate $Mw_q(r)$. Add representatives in descending order. For the newly added vertex, let $s$ be the sum of its integer weights to already selected vertices and let $B$ be the remaining budget. With smaller candidates $y$ any extension scores at most

$$
 s+cB+\max_{\substack{0\le t_y\le1\\\sum yt_y\le B}}
       \sum_y t_y(U_{r_{xy}}-cy)_+ .
$$

This follows by charging $cy$ first and allowing fractional inclusions. Greedy filling in decreasing order of gain per unit cost maximizes the relaxation by exchange. Skipping tests of older rows cannot eliminate a solution. Rows are built directly by $r\mapsto|rx|_q$. The code checks the ceiling operations with adjacent products and tests the last fractional item by cross multiplication. All scores and products fit exact integer arithmetic in binary64 for $q\le4096$.

The run of **even-small.cjs** over 2045 moduli visits 4030 nodes with 1780419 tests. Its maximum depth is zero, one and two at 1172, 547 and 326 moduli respectively. No third choice passes even this relaxation at $0.95M$. With two terms the sole label is at least three and the weight bound excludes $0.95$. Below eight there is at most one class. This completes the proof.

## Reproduction and comparison

Run in the code directory with Node.js. Both computations are deterministic. The first constructs and checks 14953 intervals, the second repeats the small-modulus search.

```
node even-gap.cjs
node even-small.cjs
```

## A separate calculation at a weaker threshold

For comparison the supplied 11931 intervals and two other searches certify the estimates $\min H_x<0.95$ and $\min S_x<0.97$ independently of the tightened subdivision. The same five $(P,K)$ pairs now require only $0.95$ in all stages. The counts are 486, 504, 674, 1350 and 8917. The largest upper bound is $94919603516304759/10^{17}$. The inequality $S_x-H_x\le5/(4\sqrt q)$ suffices from 4096 onwards.

For even moduli from 8 through 4096 the C# implementation uses

$$
 U_r=\left\lceil\frac{3q^2M}{r(3q^2-5r^2)}\right\rceil,\qquad c=\lceil M/(4q)\rceil
$$

by the cubic lower bound on sine and $\pi^2<10$. It enumerates the positive residual pairs via $x=|y/r|_q$, tests previously selected rows as well, and uses monotonicity in the largest available representative for binary search. Compilation enables checked integer arithmetic. The other implementation uses the direct multiplication method above at the weaker goal. The former visits 3329 nodes and the latter 3406. Neither reaches a viable triple. The latter also checks the order, unit counts and empty survivor lists of the supplied records.

Run the following separately, using PowerShell 7 on the path for the first command. The generator proposes interval triples while the checker independently bounds every interval. Verify the generated outputs by comparison with the supplied files. These runs concern the weaker thresholds only.

```
python -B reconstruct.py --all
node 175-even.cjs
node 175-check.cjs
node 175-small-check.cjs
```

## Attribution within the study

**A358 and A359.** Both articles use the $0.94$ reciprocal and $0.95$ sine bounds. The additional subdivision in A359 also supplies a separate $0.97$ sine comparison.

## Related material

These articles in the same volume share arguments or background with this study.

- [A367 · Vanishing sums at multiples of three and the equality cases of Conjecture 5.1](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A367/paper.md)
