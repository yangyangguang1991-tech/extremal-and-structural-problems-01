# Three odd parts, doubling successors and equality at multiples of three

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W367 · First edition

The conjugate reduction for odd multiples of three at least 4,096 uses 68,643 interval checks. Six tables of successors and an inclusive search complete the odd case. The even case is separate.

## Scope of the combined argument

At equality a complementary pair remains possible. A binary orbit can give a multiple of three exactly for even period because $2\equiv-1\pmod3$. The boundary argument uses the inclusive search and the compatibility of the exponent signs with the shift congruences.

## Articles and computations

The notation and programs in the main text follow A367. Each article below links to its complete argument, sources and reproduction instructions.

- [A367 · Vanishing sums at multiples of three and the equality cases of Conjecture 5.1](../../articles/PC-ESP-01-A367/README.md) · [Full text](../../articles/PC-ESP-01-A367/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A367/code/README.md)
- [A365 · Three odd parts in a normalized vanishing sum at multiples of three](../../articles/PC-ESP-01-A365/README.md) · [Full text](../../articles/PC-ESP-01-A365/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A365/code/README.md)
- [A366 · Grouping moduli divisible by three and verifying two-frequency intervals](../../articles/PC-ESP-01-A366/README.md) · [Full text](../../articles/PC-ESP-01-A366/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A366/code/README.md)
- [A368 · Doubling successors and an inclusive search at odd multiples of three](../../articles/PC-ESP-01-A368/README.md) · [Full text](../../articles/PC-ESP-01-A368/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A368/code/README.md)

## Main text

**Abstract.** For every multiple of three, a vanishing sum in Graham and O'Bryant's Conjecture 5.1 has positive exponent sum at least the modulus. We include equality. The only possibilities at equality are a complementary pair with $v_1\equiv v_2+u_1\bmod q$ or the powers of two modulo a Mersenne number of even exponent with constant centered shift. We extend the normalization to a possible negative representative and check the additional price constraint in every two-frequency cell. The proof incorporates [companion note PC-ESP-01-A365](../../articles/PC-ESP-01-A365/paper.md), [companion note PC-ESP-01-A366](../../articles/PC-ESP-01-A366/paper.md) and the inclusive computation of [companion note PC-ESP-01-A368](../../articles/PC-ESP-01-A368/paper.md). The even case uses the proof of [companion note PC-ESP-01-A358](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A358/paper.md).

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

## Exponents and their signs

Let $q$ be an odd multiple of three and $1\le u_1<\cdots<u_n<q$ units. For integer shifts $v_i$ suppose

$$
 \sum_i\frac{\zeta^{v_i}}{1-\zeta^{u_i}}=0,\qquad
 \zeta=e^{2\pi i/q},\qquad \sum_i u_i\le q .
$$

The strict inequality case is the obstruction in [Graham and O'Bryant, Conjecture 5.1](https://arxiv.org/pdf/math/0407306#page=22). A complementary pair exhausts this budget. For this pair a common unit sends the first exponent to $(q-1)/2$ and the other to $(q+1)/2$. Both have the same absolute representative above $q/6$. In the following reduction suppose there is no complementary pair. One term cannot vanish, and two would have equal denominator magnitudes and hence be complementary. For the large-modulus argument suppose $q\ge4096$. Conjugate by a common unit, multiplying all exponents and all shifts. For the set of absolute representatives $A$ we need a choice with $\sum A\le q$. In every such choice $S_x\ge1$ for all $x$, by normalizing the conjugate of exponent $u_i^{-1}$ by summand $i$ and applying the triangle inequality. In particular $n\ge4$, since even the two largest possible nontrivial weights $w_q(2),w_q(3)$ sum to less than one by the estimate below. Absence of complementary pairs guarantees distinct classes.

**Normalization allowing equality.** Iterate simultaneous doubling, always taking positive residues of the exponents. If all representatives are below $q/2$, stop. As long as this has not happened exactly one representative exceeds $q/2$, so the total changes from $B$ to $2B-q\le B$. Doubling is periodic on units. If the process never stops, every total equals $q$. Take the smallest positive exponent $z$ occurring anywhere in the period. Then $z\le q/n$ and $z$ is odd, since otherwise its predecessor would have been $z/2$. Go to the preceding configuration. Its exceptional exponent is $(q+z)/2$, with least signed representative $-a$ where

$$
 a=(q-z)/2\ge3q/8 .
$$

All other exponents are positive below half the modulus, and the absolute sum is $2a<q$. Consequently it suffices to work with either all positive representatives below $q/2$ or one negative sign at a representative of size at least $3q/8$. Only a common conjugation has been used. We retain the actual signs in the phase estimates.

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

## Starting bounds with a unit budget

Fix $b=1$. From $q\ge4096$, $\sum A\le q$ and $\min S_x\ge1$ we obtain $H_x\ge1-5(|A|-1)/(4q)>0.972$ using $|A|\le\sqrt{2q}$. If $F\le F_0$ and there are more than $K$ classes, price $1/4$ at the chosen class maximum gives

$$
 H_x\le1/4+2(F_0+20)/(K-7)+K E_s(P)/P.
$$

All four bounds below lie strictly below $0.972$. The resulting estimate $E_s(P)(1+K/P)$ gives the final column. The last row starts from the first and is only used when $15\mid q$.

$$
\begin{array}{r|r|r|r|c|r}
 s&P&K&F_0&\text{row bound}&\text{next bound}\\ \hline
 1&1000000&5000&512&0.586136&26\\
 1&16000&300&26&0.887602&18\\
 1&10500&225&18&0.952472&17\\
 15&16000&300&26&0.736585&11
\end{array}
$$

The sieve and upward product calculations are in **176-check.cjs**. The general starting value 17 uses no assumption about the prime divisors of the modulus.

## A bound at a class maximum

Let $d_1<d_2<\cdots$ list the integers greater than one coprime to $s$ with $\rho_P(d_i)=d_i$. At most $K$ classes give

$$
 F\le E_s(P)\left(1+\sum_{i=1}^{K-1}1/d_i\right).
$$

Otherwise at the maximum $x$ of class $K+1$ in descending order, the ordinary labels have at most $K$ different residual parts greater than one. With $\lambda>0$, the priced ordinary contribution is bounded by

$$
 O=\sum_{i=1}^K\ \sum_{\substack{\rho_P(u)=1,\ (u,s)=1\\2d_i u\alpha\le1}}
 (1/(d_i u)-\lambda d_i u\alpha)_+ .
$$

Replacing the actual parts by the smallest possible can only increase the bound. Also $O\le E_s(P)\sum_{i=1}^K1/d_i$. Every nonordinary reduced denominator $d$ exceeds $K$ in the uses here, where $K\ge2$. Otherwise $y/q\ge1-K\alpha>\alpha$. Counting $y,x$ and $K-1$ further representatives above $x$ exceeds the budget. We thus have

$$
 H_x\le\lambda(1-\alpha)+O+
 \sum_{h/d}\frac1d\sum_l\frac1l(1-\lambda dl^2|d\alpha-h|)_+ .
$$

The fraction sum is over the nonordinary transitions with the grouping above. Terms with $d>R$ cost at most $2(F+5/\lambda)/\max(R+1,1/\alpha-2/\lambda)$ before adding the common price.

## Integer verification of fraction bounds

Let $D$ denote the interval scale specified below and $Z=1000D$. A triple $(H,p,R)$ covers $[L/D,H/D]$, where $L$ is the previous right endpoint or the start of the table. Take $\lambda=p/1000$. The verifier checks coverage and recomputes all costs without trusting the floating point subdivision search. Nonintegral costs are rounded up at scale $10^{18}$ and subtractions of nonnegative weights use downward rounding.

Use $\lambda(1-L/D)$ for the price. Below a supplied positive cutoff for $L$ the ordinary part may be charged in full by the product bound. Otherwise a permitted label $r$ contributes $(Z-pr^2L)_+/(rZ)$ if $2rL\le D$. For each retained denominator $d$ coprime to $s$, enumerate positive integers $h$ coprime to $d$ between $\lfloor dL/D\rfloor$ and $\lfloor dH/D\rfloor+1$. Put $z=\max(0,dL-hD,hD-dH)$. The distance $|d\alpha-h|$ is at least $z/D$. Include

$$
 c_l\frac{(Z-pdl^2z)_+}{dZ}\quad\text{if }2lz\le D,
 \qquad \frac{2(F_0+5/\lambda)}{\max(R+1,D/H-2/\lambda)}
 \quad\text{for the entire tail}.
$$

Use the first expression for each multiplier and add the tail once per interval. Allocate $c_l$ in increasing order of $l$ coprime to $s$, taking the smaller of $1/l$ and the remaining allowance until the first admissible $l\ge64$, where all unused weight can be placed. The coefficient of $c_l$ is nonincreasing, justifying this relaxation. Integer comparisons omit only terms of zero gain or infeasible size.

## Successive restrictions when three divides the modulus

Take $b=1$, $s=3$ in the cost estimates. The first $n$ positive integers not divisible by three sum to at least $3n^2/4$, by grouping $3j+1,3j+2$. Thus $n\le\sqrt{4q/3}$ and $H_x>0.977$. If $\alpha\le10^{-4}$ then $q\ge10000$ and $H_x>0.985$. From the general estimate $F\le26$ at $P=10^6$, take $P=16000$, $K=300$ and price $1/4$. The upper bound $1/4+92/293+300E_3(16000)/16000<0.972$ rules out a further class, giving $F\le E_3(16000)(1+300/16000)<12$.

For the following interval calculations take $D=1009008000$. The table lists the bounds from the ordinary class argument. The first three use threshold $0.972$ and the rest $0.977$, except that intervals wholly below or at $10^{-4}$ may use $0.985$. All end at or above $1/(K+1)$. Two intervals at the origin are treated separately below.

$$
\begin{array}{r|r|r|c|r|r}
 P&K&F_0&\text{start}&\text{cells}&\text{next}\\ \hline
 113&26&12&0&305&6.70\\
 43&13&6.70&0&377&5.60\\
 19&8&5.60&0&600&4.78\\
 13&6&4.78&0&774&4.30\\
 7&5&4.30&0&934&3.74\\
 5&5&3.74&0.002&952&3.43\\
 2&4&3.43&0.004&1774&2.87
\end{array}
$$

There is one refinement in the regular rows. If $2Ld_1>D$ and $30L\ge D$, no ordinary transition is possible. Choose $K$ representatives larger than $x$. For these, replace the price $\lambda\beta$, where $\beta=y/q$, by $\lambda(\beta-\alpha)$. Subtract $K\lambda L/D$ from the price bound. Each of the $K$ positive parts increases by at most

$$
 \min\{\lambda\alpha,\ (1/r-\lambda(\beta-\alpha))_+\}.
$$

Here $\alpha<\beta<1-K\alpha$ by counting the other $K-1$ larger representatives. The strict upper inequality holds also under the inclusive budget because $K\ge2$. For each actual label $K<r\le R$, $3\nmid r$, enumerate integers $k$ between $\lfloor rL/D\rfloor$ and $\lfloor rH/D\rfloor$. Put $a=rL-kD$ and $b'=rH-kD$.

- For $\beta=r\alpha-k$ require $(r-1)H>kD$, $(r+K)L<(k+1)D$ and $2a<D$. Bound $\beta-\alpha$ below by $\max(0,a-H)/D$.
- For $\beta=k+1-r\alpha$ require $(r+1)L<(k+1)D$, $(r-K)H>kD$ and $2b'>D$. Use $\max(0,D-b'-H)/D$ instead.

Take the largest increment for each label capped at $\lambda H/D$. Include $K$ copies of $1/(R+1)$ for larger labels and add the largest $K$ increments. The cap can also be applied to these copies. This estimates the change on the actual labels while leaving the original positive parts grouped by reduced denominators. All steps follow from the two possible signs and the stated open interval for $\beta$.

## A shared phase at two frequencies

For actual exponents $u_i,u_j$, let $c=u_i^{-1}$ and $cu_j\equiv sr\bmod q$ with $s=\pm1$ and $1<r<q/2$. At the two conjugates $c,2c$ divide by the term at $i$. With

$$
 a=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\quad
 b'=\frac{\sin(2\pi/q)}{\sin(2\pi r/q)},\quad
 \phi=\frac\pi q\big(2c(v_j-v_i)+1-sr\big),
$$

the ratios are $sa e^{i\phi}$ and $sb'e^{2i\phi}$. We have $b'/a=\cos(\pi/q)/\cos(\pi r/q)\ge1$. Take negative real parts with weights $2/3,1/3$ and maximize the resulting quadratic in $\cos\phi$ on $[-1,1]$. For $s=1$ its maximum is at $-a/(2b')$, and for $s=-1$ it is at one. Thus

$$
 1\le\sum_{j\ne i}J_{ij},\qquad
 J_{ij}=\begin{cases}
 (b'+a^2/(2b'))/3,&s=1,\\
 (2a+b')/3,&s=-1.
 \end{cases}
$$

This is a necessary condition. Maximizing the individual terms does not assert simultaneous attainment. For $r\le q/4$ the sine bounds give $a\le1/r+5r/(2q^2)$, $b'\le1/r+10r/q^2$, so

$$
 J_{ij}\le c_s/r+5r/q^2,\qquad c_+=1/2,\quad c_-=1.
$$

For $r>q/4$ write $d=q-2r$, odd and positive. Then $a\le\pi\sqrt2/q$, $b'\le2/d+5d/q^2$ and $J_{ij}\le2/(3d)+3.8/q$. The total error in replacing the weights by these main terms is at most $3.8(n-1)/q$.

## Spacing for the two kinds of fractions

In a row with positive representative $x$ assume for the moment all exponents are positive below $q/2$. Subtract $\lambda y/q$ from the main terms just obtained, sum positive parts and restore the price using the budget. In the range $r\le q/4$ the ordinary coefficient is $1/2$. For nonordinary terms reduce $k/r=h/l$, $r=ml$. For $h/l<\alpha$ the sign is positive and otherwise negative. In a block $V\le l<2V$ replace $l$ by $V$. At level $u\in(0,1)$ the set of centers where the factor $(c_s-\lambda m^2 V^2|\alpha-h/l|)_+$ exceeds $u$ lies in an interval of length

$$
 \frac{(1/2-u)_++(1-u)_+}{\lambda m^2V^2}.
$$

The integral of the numerator is $5/8$, and the spacing is at least $1/(4V^2)$. Thus by the decreasing weight allocation the bound over $l\ge V$ is $2(F+25/(8\lambda))/V$. A positive term requires $l>1/\alpha-2/\lambda$.

In the other range $2y=|dx-kq|$ with $k\ge0$, $k\equiv x\bmod2$, since $2r=q-d$ and $2y<q$. For $k>0$ reduce $k/d=h/l$, $d=ml$. Both $l,m$ are odd, $h\equiv x\bmod2$ and $y=m|lx-hq|/2$ with integral base. The weight allowance $F$ applies. When $l\alpha>1/2$, factor out $2/3$ and use price $3\lambda/4$. A contributing denominator exceeds $1/\alpha-8/(3\lambda)$. The difference of two cross products of distinct fractions is a nonzero even integer. This doubles the spacing to $1/(2V^2)$. Using the symmetric interval on both sides and $\sum_{m\ \mathrm{odd}}m^{-3}<1.07$ gives a bound $4(F+2.14/(3\lambda/4))/(3V)$ over this part for $l\ge V$. These estimates leave the case $k=0$ and the case $l\alpha\le1/2$ in the second range for separate treatment.

## A small minimum in a maximal class

At $P=7$ we already know that $F\le3.74$ and at most five classes occur. For $P=5$ or $2$, call a class maximal if its residual value has no proper multiple among the residual values present. Let $x$ be the minimum of such a class with $5\le x\le0.028q$. We claim that $x$ is odd and $(q-x)/2\in A$. In particular there can be at most one such class, since two different minima and their predecessors would have total $q+(x+x')/2>q$.

Suppose $|x/2|_q$ is absent. The representative $x$ has positive sign in either normalization because the exceptional negative term would have magnitude at least $3q/8$. For $r\le q/4$, ordinary labels have form $2^i5^j>1$ by maximality, allowing five also for $P=2$ as a relaxation. For $r>q/4$, with $d=q-2r$ and $2y=|dx-kq|$, the case $k=0$ requires even $x$. Then $d$ is a power of five larger than one, since the residual class cannot grow and $d=1$ gives the missing predecessor. For $k>0$ the odd reduced denominator $l$ cannot be one. Indeed $m|\alpha-h|<1$ would force $m=h=1$, again the missing predecessor. All labels and multipliers under consideration are coprime to three.

**Checking the exceptional sign.** In the first range the cost formula based on positive labels could underestimate the contribution of $y=a$ if its actual sign is negative. Write $\beta=a/q\ge3/8$. Since $a=|rx|_q\le rx$, we have $1/r\le\alpha/\beta$. At every price used below we verify $\lambda\ge8\alpha$. Consequently

$$
 c_s/r\le1/r\le\alpha/\beta\le\lambda\beta
$$

for either sign. This term has zero positive part, including when its transition is ordinary. The second range uses a sign-independent upper bound. Thus the same bounds apply to the inclusive normalization. The extra price comparisons are checked by **signed-prices.py**, separately from the tests of the row estimates.

The total trigonometric error is bounded by $\min(0.054,3.8\sqrt{4\alpha/15})$. For the second bound use $q\ge5/\alpha$. For the first, the five smallest possible residual parts at seven are $1,11,13,17,19$. Replacing the actual parts in order by these lower values preserves distinctness. The smallest 59 integers attainable by multiplying them by powers of two, five and seven sum to 4196, checked by integer division in the verifier. If $n\ge59$, the average is at least $4196/59$, and otherwise use $n\le58$, $q\ge4096$.

## Verifying the two-frequency bound

There are 31543 cells for even $x$ and 4182 for odd $x$, from $1000/D$ to at least $0.028$. The first maximum after upward rounding is $0.999994937530362339$, and the second is $0.999975750244709208$. The following rules include the error at the right endpoint, computed with an integer square-root bound, and the common price $\lambda(1-L/D)$. Here $p\ge5$, $R\ge1024$ and the interval scale is unchanged.

- Ordinary first-range labels as above contribute $(Z-2pr^2L)_+/(2rZ)$ when $2rL\le D$. For the nonordinary first range use the fraction calculation with multiplier $m$ and denominator $l$ from two up to $R$, replacing the factor $Z$ inside the positive part by $c_sZ$. Use $c_s=1/2$ if $hD\le lL$ and one otherwise.
- For even $x$ the second-range terms with $k=0$ contribute $(4Z-3pd^2L)_+/(6dZ)$ for $d=5^j$, $j\ge1$. For positive $k$ use odd $l,m$ and $h\equiv x\bmod2$. With $z=\max(0,lL-hD,hD-lH)$ require $mz\le D$ and add $c_m(4Z-3plm^2z)_+/(6lZ)$. Here $c_m$ denotes the decreasing allocation of harmonic weight, recalculated on odd multipliers prime to three. For both ranges enumerate every eligible positive numerator with $hD$ between $lL-D$ and $lH+D$.
- For the two tails with $l\alpha>1/2$ the spacing estimates give the total bound

$$
 \frac{2(F+25/(8\lambda))}{\max(R+1,D/H-2/\lambda)}
 +\frac{4(F+2.14/(3\lambda/4))}{3\max(R+1,D/H-8/(3\lambda))}.
$$

In the second range with $l\alpha\le1/2$, we must have $m=h=1$ and $x$ odd. If also $l>R$, the price of $\beta\ge1/4$ covers $2/(3l)$ at $\lambda\ge0.005$. This completes the bounds for these cells.

Below $1000/D<10^{-6}$ take the full ordinary sum $(2\cdot5/4-1)/2=3/4$ in the first range and error less than $0.002$. In the two tail bounds replace $D/H$ by $10^6$ and omit $R+1$. For even $x$ take $\lambda=0.03$. The second ordinary sum is at most $1/6$, and no second-range fraction has $l\alpha\le1/2$. Including the price, the total is below $0.950$. For odd $x$ take $\lambda=0.2$. There is no second ordinary sum, and for $l\alpha\le1/2$ the only possible positive gain among $d=5,7,11,13$ is at five, less than $0.034$. Indeed it is $(2/(3d)-0.1(1-d\alpha))_+$. For $d\ge17$ the price covers the main term. The total is below $0.987$. Both prices exceed $8\alpha$.

This contradicts the necessary joint inequality. An even $x$ would have the smaller representative $x/2$ in the same class. Thus $x$ is odd and has the claimed predecessor.

## Completing the two intervals at zero

For $(P,K)=(5,5)$ or $(2,4)$ take the maximum $x$ at rank $K+1$ with $\alpha<0.002$ or $\alpha<0.004$ respectively, and put $t=\rho_P(x)$. Every maximal class occurs in the first $K$. Otherwise its maximum $z\le x$ would have no ordinary terms, giving at price $1/4$ the bound $H_z\le1/4+2(3.74+20)/(250-8)<0.447$. Each residual part therefore divides a maximal one in these first classes.

Only a class of form $td$ can supply ordinary labels. For each assumption in the table the interval test bounds the row below its threshold. An initial term denotes all its multiples by integers supported on primes at most $P$ and coprime to three. An extra initial term $a$ represents only $a5^i$, $i\ge0$.

$$
 \begin{array}{c|l|l|r|r}
 P&\text{assumption}&\text{initial terms}&\text{extra}&\text{cells}\\\hline
 5&11x\notin A&7,13,17,19,22&55&102\\
 5&7x\notin A&11,13,14,17,19&35&68\\
 5&td,\ d\ge77&7,11,13,17,77&-&112\\
 5&49t,\ 13x\notin A&7,11,17,19,49&65&84\\
 2&td,\ d\ge25&5,7,11,25&-&14027\\
 2&7x\notin A&5,11,13,14&-&286\\
 2&5x\notin A&7,10,11,13&-&155
 \end{array}
$$

The class references in this table are to the first $K$ classes. To see the dominance rule, if $dx$ is missing, the even labels in its progression start no earlier than $2d$, and at five the remaining odd labels start with $5d$ and grow by powers of five. If the entire class is missing, use the smallest permissible alternative parts. For instance after omitting seven at $P=5$ the first five become $11,13,17,19,23$, and lowering 23 to 14 is safe. If $49t$ is present and $13x$ absent, reserve one place for 49. A present $13t$ class has even labels starting at 26, which may be lowered to 19. Three other initial terms may be lowered to $7,11,17$. Without $13t$ take $7,11,17,19$ besides 49. The same ordered replacement gives the other rows.

All seven tables start at zero and end exactly at the starting points of the last two regular rows. They retain the nonordinary restriction $d>K$ on reduced denominators. Below the cutoff for the full ordinary sum add $5/(4a)$ for an extra progression. Above it list all eligible labels and apply the positive-part rule. A finite list suffices since $p\ge3$ and $pr^2L\ge Z$ gives no gain. There are 20550 cells over all regular and special rank tables. The closest comparison is $0.976998305299815306<0.977$ at $P=7$.

At five both $7x,11x$ must occur and $11t$ is maximal, since otherwise a maximal multiple would have $d\ge77$. Either $7t$ is maximal too, or $49t$ is present in the first five. In the latter case $13x$ occurs and $13t$ is maximal. Both alternatives give two maximal classes with minima from seven to $13x<0.026q$, impossible. At two both $5x,7x$ must occur, with both classes maximal since otherwise $d\ge25$ occurs. Their minima are at least five and at most $7x<0.028q$, again impossible. This completes the regular table and proves the bounds of four odd parts and $F\le2.87$.

## The largest member of each odd part

Now $n\le4\log_2q$ because the powers in each class lie below $q/2$. Thus $H_x>0.985$. When $|7\alpha-1|\le10000/D$, coprimality gives $|7x-q|\ge1$ and hence $q\ge100901$, improving the bound to $H_x>0.999$.

Take a maximum $x$ of any odd part. If $\alpha\le1/6$, the ordinary labels can be bounded by the progressions from $5,7,11$ under doubling. Nonordinary denominators are at least four since $d\alpha>1/2$ and $3\nmid d$. For $\alpha\le1/4000$ we obtain

$$
 H_x\le2(1/5+1/7+1/11)+1/20+2(2.87+100)/(4000-40)<0.970.
$$

The first table of **177-max-check.cjs** covers $[1/4000,1/6]$ in 2462 cells with those ordinary progressions, denominator start four and $F_0=2.87$. Only 29 intervals contained wholly in the region about $1/7$ use the improved threshold. The smallest verified gap is $0.000009691468056387$. Therefore each class has a member above $q/6$. Call these representatives large. Five large elements are impossible because two would share an odd part and one of those would be at least twice the other.

## Ruling out four large representatives

Suppose there are four. On these four draw edges between different vertices when $r_{xy}\le8$. A simple directed cycle has product between two and $8^4=4096$ congruent to $\pm1\bmod q$. But $q\ge4101$ since it is odd and divisible by three. Thus a large vertex $x$ has no outgoing edge. The other three large elements have distinct labels at least ten coprime to three. Each has $\beta=y/q$ satisfying

$$
 1/6<\beta<\min(1/2,2/3-\alpha).
$$

The small elements have total normalized size below $1/2-\alpha$. They contribute no ordinary terms and no denominator below four. Indeed denominator two would force $\beta\ge1-2\alpha>1/2-\alpha$. Price only the small elements, charging $\lambda(1/2-L/D)$ and requiring $6mz\le D$ and $2(mz+L)<D$ in the fraction test, with $m$ the multiplier. Keep $F_0=2.87$.

For the three large terms examine each $10\le r\le2000$ coprime to three once. For $k$ from $\lfloor rL/D\rfloor$ to $\lfloor rH/D\rfloor+1$ set $a=rL-kD$, $b'=rH-kD$. The two possible signs require one of

$$
 \begin{array}{lll}
 b'>D/6,& a<D/2,& a+L<2D/3,\\
 -a>D/6,&-b'<D/2,&-b'+L<2D/3.
 \end{array}
$$

Use the reciprocals of the first three permitted labels, allowing $1/2001$ for each unfilled place. Over 9906 cells of $[1/6,1/2]$ the second table has upper bound $0.984998257762460616<0.985$. This excludes the fourth large representative.

We have proved that at most three large representatives occur and that every odd part occurs among them. In particular $F\le2(1+1/5+1/7)=94/35$. No step has assumed that a progression contains all intermediate powers of two.

## Checking the rank and phase estimates

Run the following in the code directory. The first command supplies the general starting inequalities from its initial product checks. The next two verify 20550 rank cells, 35725 phase cells and 12368 cells for the large representatives. The Python check additionally verifies $pD\ge8000H$ in every phase cell, exactly the condition $\lambda\ge8H/D$. It requires no floating point comparisons. The minimum ratios of the price to the right endpoint are $58522464/6822125$ and $38090052/3500125$ for the two parities.

The local command list specifies the full generator arguments, including the modulus restrictions, for **176-interval.cjs**, **177-probe.cjs**, **177-joint.cjs** and **177-max.cjs**. The generated subdivisions can be compared to the supplied inputs before running the integer checks. Only the integer checks and the analytic reductions are used to exclude cases.

```
node 176-check.cjs
node 177-check.cjs
node 177-max-check.cjs
python -B signed-prices.py
```

## Successors of large vertices

Continue with the normalized absolute set just obtained. Let $s$ now denote the number of representatives above $q/6$. We have $1\le s\le3$, and at most $s$ odd parts occur. The respective upper bounds on $F$ for $s=1,2,3$ are $2,2.4,2.69$. These follow by summing powers of two starting at the smallest possible odd quotients $1,5,7$. Put $T(x)=|2x|_q$. The remaining argument on the set uses only the absolute row estimates, independently of the signs retained in the normalization.

Suppose $T(x)$ is absent. Reserve some terms of the row at a combined reciprocal upper bound $J$. The other targets have $\beta=y/q\le U$ and total normalized cost at most $C-\alpha$. The row is then bounded by

$$
 J+\lambda(C-\alpha)+O+
 \sum_{h/d}\sum_m\left(\frac1{dm}-\lambda m|d\alpha-h|\right)_+ .
$$

Here $O$ bounds the ordinary positive parts and the fraction sum concerns the remaining nonordinary transitions. For a fixed fraction $h/d$, since $y=m|dx-hq|$, the multipliers have at most $s$ odd parts. Lower their progressions to the first $s$ of $1,5,7$ and all doublings. At $d=2$ start the first progression at two because label two is absent. If odd part one did not occur, its replacement starts below the actual first odd part. Feasibility and gain only increase on lowering a multiplier. Use the original harmonic bound for the long-denominator tail.

On the large elements draw directed edges to different large elements when $r_{xy}\le16$. A simple cycle would have product between two and $16^3=4096$ congruent to $\pm1\bmod q$, impossible since $q\ge4101$. Choose a large vertex $c$ with no outgoing edge. If $T(c)$ were absent, charge the other $s-1$ large elements by the required initial terms of $1/17,1/19$. Take $C=1-(s-1)/6$, $U=1/6$, $O=0$ for the remaining small targets. The first three rows of the table below give $H_c<0.985$.

Therefore $T(c)$ occurs and is small. As $c>q/6$, this implies $c>5q/12$ and $y_0=T(c)=q-2c$ is odd. Some large representative $z=2^a y_0$ has the same odd part, $a\ge1$. If $a\le3$ and $z\ne c$, the congruence $z\equiv-2^{a+1}c$ gives a forbidden edge. If $z=c$, it would force $q\mid2^{a+1}+1$. Hence $a\ge4$ and $z<q/2$ gives

$$
 y_0<q/32,\qquad c>31q/64.
$$

Suppose another large $x$ has no successor. Reserve $c$ and any third large representative. Take $C=33/64-(s-2)/6$, $U=1/6$, $O=0$. The distance $\|r\alpha\|$ to the nearest integer must exceed $31/64$ for the label leading to $c$. For a third large representative it must belong to $(1/6,33/64-\alpha)$. Use the smallest possible label for each separately, starting at four and skipping multiples of three. The next two rows of the table again give $H_x<0.985$.

If $s=3$, the large elements other than $c$ are below $67q/192$. Both must have large successors since $q/6<x<67q/192$ implies $T(x)>q/6$. Doubling is injective on sign classes, so acyclicity forces a path $z\to x\to c$. Now $31q/128<x<33q/128$. The predecessor $z=x/2$ would be too small and $(q-x)/2>95q/256$ would be too large. Hence $s\le2$.

## Small vertices and the six interval tables

For a small $x$ without successor take $J=0$, $C=1$, $U=1/2$ and allow two odd parts. The ordinary labels are bounded by the progressions from four and five, since the same odd part allows only powers of two above two and there is at most one other odd part. For $\alpha\le1/10000$ price $1/25$ on nonordinary terms yields

$$
 H_x\le1/2+2/5+1/25+2(2.4+125)/(10000-50)<0.966 .
$$

The final row below covers the remaining range. Column $K$ denotes the allowed number of progressions. All bounds in the last column are rounded upward.

$$
\begin{array}{l|r|c|c|c|r|c}
 \text{row}&K&\alpha&C&U&\text{cells}&\text{upper bound}\\ \hline
 c&3&[1/6,1/2]&2/3&1/6&1265&0.984996\\
 c&2&[1/6,1/2]&5/6&1/6&1327&0.984927\\
 c&1&[1/6,1/2]&1&1/6&1322&0.984877\\
 \text{other}&3&[1/6,67/192]&67/192&1/6&698&0.984966\\
 \text{other}&2&[1/6,1/2]&33/64&1/6&816&0.984325\\
 \text{small}&2&[1/10000,1/6]&1&1/2&5448&0.984998
\end{array}
$$

For these six tables reset the interval scale to $D=960000000$, $Z=1000D$. Each triple $(H,p,R)$ provides the next right endpoint, price $p/1000$ and cutoff $R\le32768$. Use the previous left endpoint $L$ in the price $\lambda(C-L/D)$. For each reduced fraction with $2\le d\le R$ coprime to three compute $z=\max(0,dL-hD,hD-dH)$ as before. If $z=0$, count the full progression beginning with $m_0$ at $2/(dm_0)$. Otherwise include $(Z-pdm^2z)_+/(dmZ)$ only for $mz\le\min(UD,CD-L)$. For the tail use $2(F_0+5/\lambda)/\max(R+1,D/H-2/\lambda)$ with the bounds for $K$ progressions. The last row includes ordinary terms $(Z-pr^2L)_+/(rZ)$ for $r=4\cdot2^i,5\cdot2^i$ with $2rL\le D$.

For the fourth and fifth rows test the complete distance range of $[rL,rH]$ to $D\mathbb Z$ against $[31D/64,D/2]$ and, when needed, $[D/6,33D/64-L]$. Endpoints give the extrema unless an integer or half-integer multiple of $D$ is present. Use the reciprocal of the first eligible label through 256, or $1/257$ if none is found. The two upper bounds can be added even if attained at different points. The integer verifier checks 10876 cells with all upper bounds rounded up at scale $10^{18}$. No row reaches $0.985$. Thus every vertex has its successor.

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

The plus family has row sum strictly below one. The minus family has row sum exactly one.

## Small moduli with equality included

The inclusive calculation uses $M=10^8$, $c=\lfloor M/(3q)\rfloor$ and $U_r=\lceil M/r\rceil+\lceil5Mr/(2q^2)\rceil$. These dominate $Mw_q(r)$ and are checked by adjacent products. Form each row directly by $r\mapsto|rx|_q$. Select vertices in descending order until no extension fits. If a selected row has current score $s$ and the remaining budget is $B$, the score after adding smaller units at most $h$ is bounded by

$$
 s+cB+\max_{\substack{0\le t_y\le1\\\sum yt_y\le B}}\sum_{y\le h}t_y(U_{r_{xy}}-cy)_+.
$$

This follows by charging $cy$ for each addition and allowing fractional inclusion. Sort by gain per unit cost and fill greedily, which is optimal by exchange. The bound increases weakly with $h$. Hence failing an old row even when the next candidate and every smaller unit are permitted justifies dropping the remaining candidates at that depth. Failing only the new row drops just that candidate. Continue after a hit to find proper supersets. Each set has a unique decreasing order. A single term cannot pass, and two terms give rows with a single weight strictly below one.

The special case $q=3$ has no three distinct units. For the other odd multiples of three below 4096, **inclusive-three.cjs** covers $9,15,\ldots,4095$. It visits 185167 nodes and makes 54678537 attempts over 682 moduli with budget $q$, using the single-frequency test on absolute representatives. It leaves exactly

$$
 q=15,33,63,129,255,513,1023,2049,4095 ,
$$

one orbit $A=\{|2^j|_q:0\le j<k\}$ at each, with $q=2^k\pm1$, $4\le k\le12$. The displayed cosecant identity excludes the plus family. For these small moduli simply take the absolute representatives of the original exponents, retaining the signs for the phase test. No assumption on the location of a negative representative is needed.

Run **node 178-check.cjs** and **node inclusive-three.cjs** in the code directory. The generator **node 178-generate.cjs** produces the six subdivisions for comparison to the supplied input. The inclusive program reports every preliminary survivor, so the modulus and the complete list of vertices can be checked against the explicit formula.

## Returning to the original exponents

In either size range the absolute representatives of the chosen conjugate form the minus orbit and all rows equal one. Each term of a conjugate normalized by the summand at $i$, other than that summand, must be negative real. This uses equality in the triangle inequality. With $h$ the inverse of the **actual** exponent at $i$, a step to its negative double would give

$$
 -\frac{\exp(\pi i(2h(v_j-v_i)+3)/q)}{2\cos(\pi/q)}.
$$

The odd numerator makes this impossible. Thus all actual exponents in cycle order double positively. This relation survives undoing any common unit multiplier. In the original list write $u_i\equiv a2^i$ with $1\le a<q$ and $0\le i<n$, where $q=2^n-1$. Multiplication by two rotates an $n$-bit word cyclically modulo $q$. If the binary expansion of $a$ has $w$ ones, every position is occupied $w$ times through the $n$ rotations. Hence

$$
 \sum_{i=0}^{n-1}u_i=w(2^n-1)=wq .
$$

The original positive budget forces $w=1$, so the exponents are exactly the powers of two and the sum is $q$. This last step is needed because the conjugation need not preserve the positive sum. For positive doubling the normalized ratio is $-\zeta^{h(c_j-c_i)}/(2\cos(\pi/q))$, where $c_i=v_i-u_i/2$ modulo $q$. Thus $c_i$ is constant, and conversely summing $z/(1-z^2)=1/(1-z)-1/(1-z^2)$ at $z=\zeta^{u_i/2}$ cancels around the orbit. In this family $3\mid q$ is equivalent to even $n$.

For a complementary pair, multiplication by both denominators gives the exact condition $v_1\equiv v_2+u_1\bmod q$. In every case of cancellation with sum at most the modulus the sum is therefore exactly the modulus. The conclusion concerns the specified positive budget and does not assert that all vanishing sums without a budget have this form.

## The even case

Here the notation is local and the gap applies to every even modulus.

## Rows indexed by denominators

Let $A$ be a nonempty set of distinct unit classes modulo $q$ up to sign. Represent them by $1\le x<q/2$ and write $|u|_q$ for the nonnegative distance of $u$ to $q\mathbb Z$. With modular division set

$$
 r_{xy}=|y/x|_q,\qquad w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\qquad
 S_x=\sum_{y\ne x}w_q(r_{xy}),\qquad H_x=\sum_{y\ne x}1/r_{xy}.
$$

All sums are over $A$ unless indicated otherwise. Within a row the labels $r_{xy}$ are distinct. The row index is the denominator of the modular ratio. Inverting all vertices transposes the matrix but need not preserve the sum of representatives. In particular the subcritical result of [Tan and Zhang, Theorem 4.2](https://arxiv.org/pdf/2609.01570v2#page=10) concerns the opposite orientation with an additional size condition. For the Fourier method and its covering application see [Graham and O'Bryant, Lemma 4.5](https://arxiv.org/pdf/math/0407306#page=19).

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

Run with Node.js in the [A367 code directory](../../articles/PC-ESP-01-A367/code/README.md). Both computations are deterministic. The first constructs and checks 14953 intervals, the second repeats the small-modulus search.

```
node even-gap.cjs
node even-small.cjs
```

## Additional arguments and certificates

### [A368](../../articles/PC-ESP-01-A368/paper.md)

### Additional searches under a strict budget

For comparison the initial single-frequency and two-frequency searches both used $q-1$. This comparison is independent of the inclusive enumeration at the endpoint. Under a strictly smaller positive total one may choose a conjugate with all positive representatives below half the modulus by the doubling argument.

The direct search uses the upper weight $\lceil3q^2M/(r(3q^2-5r^2))\rceil$ from the cubic sine bound. The two-frequency search uses the single-frequency integer bound $U_r$ from the inclusive calculation and also sets $V_r=2U_{|2r|_q}$ and $W_r=\min(U_r,V_r)$. The extra integer weights for the two signs are

$$
 \left\lceil\frac{V_r+\lceil W_r^2/(2V_r)\rceil}{3}\right\rceil,\qquad
 \left\lceil\frac{2U_r+V_r}{3}\right\rceil .
$$

Indeed $V_r$ dominates $Mb'$ by $\sin(2\theta)\le2\sin\theta$, and the positive branch is increasing in both arguments on $0<a\le b'$. The fractional upper bound uses $c=\lceil M/(4q)\rceil$ separately in each row and each test. The sparse lists retain only positive gains and increasing the largest available vertex cannot lower the bound. This permits binary search for the smallest feasible next maximum. Both C# searches use checked arithmetic.

The two-frequency calculation visits 146888 nodes with 46354810 trials. In all 682 cases the two preliminary lists agree and give the same nine orbits as the inclusive calculation. Regenerate the strict-budget records with Python and PowerShell 7, then compare them with Node.js. Run these commands in the [A368 code directory](../../articles/PC-ESP-01-A368/code/README.md).

```
python -B reconstruct.py --all
node 178-compare.cjs
```

## Attribution within the study

**A365 and A366.** Both texts describe the same three-odd-part result. The argument uses 68,643 interval checks and an extra cost test at 35,725 with the stated sign normalization.

**A365 and A367.** The conjugate selected in A365 can have negative sign. A367 adds the even case and the remaining equality argument at multiples of three.

**A365 and A368.** The large odd case begins at 4,096. A368 treats smaller odd moduli by an inclusive search and adds the successor comparison.

**A366 and A367.** The intervals cover the large odd-modulus reduction. The equality claim in A367 also needs sign conditions and a small-modulus search including the boundary.

**A366 and A368.** The rank and phase calculations are common to the two texts. The six successor tables and the three-odd-part cost test certify different steps.

**A367 and A368.** The equality proof uses the six tables and the inclusive count of 682 small odd moduli. The strict-budget calculations give additional evidence away from equality.

## Related material

These articles in the same volume share arguments or background with this study.

- [A358 · A uniform gap of five percent in the sine rows at even moduli](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A358/paper.md)
- [A359 · Verifying the even modulus bound with interval and integer arithmetic](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A359/paper.md)
