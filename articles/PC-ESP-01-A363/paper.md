# Interval and integer checks for moduli divisible by fifteen

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A363

**Abstract.** We specify the 8706 real intervals, the arithmetic of the upper bounds and the inclusive small-modulus search for the odd part of [companion note PC-ESP-01-A362](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A362/paper.md). The hypotheses for the last interval table differ from those for the first four. All reductions for the odd-modulus statement are included.

## Rows indexed by denominators

Let $A$ be a nonempty set of distinct unit classes modulo $q$ up to sign. Represent them by $1\le x<q/2$ and write $|u|_q$ for the nonnegative distance of $u$ to $q\mathbb Z$. With modular division set

$$
 r_{xy}=|y/x|_q,\qquad w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\qquad
 S_x=\sum_{y\ne x}w_q(r_{xy}),\qquad H_x=\sum_{y\ne x}1/r_{xy}.
$$

All sums are over $A$ unless indicated otherwise. Within a row the labels $r_{xy}$ are distinct. The row index is the denominator of the modular ratio. Inverting all vertices transposes the matrix but need not preserve the sum of representatives. In particular the subcritical result of [Tan and Zhang, Theorem 4.2](https://arxiv.org/pdf/2609.01570v2#page=10) concerns the opposite orientation with an additional size condition. In their acknowledgments, Graham and O'Bryant credit Greg Martin with the main idea of Lemma 4.5. For the Fourier method and its application to coverings, see [Graham and O'Bryant, Lemma 4.5](https://arxiv.org/pdf/math/0407306#page=19).

## The row and cancellation statements

For odd $q$ divisible by fifteen, $\sum A\le q$ and $\min S_x\ge1$ hold together exactly when

$$
 q=2^k-1,\quad4\mid k,\qquad A=\{2^j:0\le j\le k-2\}\cup\{2^{k-1}-1\}.
$$

For odd $q$ divisible by fifteen, let $1\le u_1<\cdots<u_n<q$ be units and let the $v_i$ be integral. If $\sum_i\zeta^{v_i}/(1-\zeta^{u_i})=0$ for $\zeta=\exp(2\pi i/q)$, then $\sum u_i\ge q$. This is the restriction of [Graham and O'Bryant, Conjecture 5.1](https://arxiv.org/pdf/math/0407306#page=22). We determine equality as well. For odd $q$ first assume $q\ge4096$.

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

## Reducing to three odd parts

Take $s=15$. The first four rows below eliminate a class of rank $K+1$ with threshold $0.972$, with $K<d\le R$. The last row is a separate test for a missing doubling successor.

$$
 \begin{array}{c|r|r|r|r|r}
 P&K& F_0&\text{intervals}&\text{row bound}&\text{next}\\ \hline
 43&16&11&383&0.971534&4.70\\
 19&7&4.70&651&0.947362&3.70\\
 2&4&3.70&1051&0.971776&2.63\\
 2&3&2.63&3283&0.971985&2.47\\
 \text{successor}&3&2.47&3338&0.981998&-
 \end{array}
$$

Use $D=10^9$. The first four tables cover zero to $1/(K+1)$. The verifier sieves primes, checks the next allowances separately, and checks the bound on every interval with the stated eligible labels. Hence at most three odd parts occur, since $\rho_2$ removes only powers of two. Now $|A|\le3(1+\log_2 q)$, giving $H_x>0.982$ for $q\ge4096$ by the sharper error $5(|A|-1)/(4q)$.

## Forcing the successor

Assume $|2x|_q\notin A$ and write $x=2^j t$ with $t$ odd. First suppose $\alpha\le1/50$ and every odd part is divisible by $t$. For a nonordinary target $y=2^a t'$ we have $a<j$, since $x\mid y$ would make the transition ordinary. Then $2^a t\mid kq$ implies $2^a t\mid k$. Since $r\alpha\ge k-1/2\ge k/2$, summing $1/r\le2\alpha/(2^a t)$ over all three possible odd parts gives at most $12\alpha$.

Ordinary labels occur in at most three geometric progressions, which we may lower to first terms $d_i=4,7,11$ respectively. Indeed one and two are excluded in the same odd part, while the two other odd quotients are distinct and coprime to fifteen. If a progression uses total normalized cost $B_i$, its mass is at most

$$
 2/d_i-2\alpha/(B_i+d_i\alpha).
$$

For a given count $l$ moving to the initial $l$ terms raises the mass and lowers the cost to $d_i\alpha(2^l-1)$. The formula also permits an empty progression. By Cauchy's inequality and $\sum B_i\le1$ this gives

$$
 H_x\le1/2+2/7+2/11-18\alpha/(1+22\alpha)+12\alpha<0.982.
$$

The last two terms sum to a nonpositive quantity for $\alpha\le1/50$. If some odd part is not divisible by $t$, only the progressions starting at four and seven are needed. With $\alpha\le9/10000$ use price $1/10$ on the nonordinary terms alone. This yields

$$
 H_x\le1/2+2/7+1/10+2(2.47+50)/(10000/9-20)<0.982.
$$

The final table covers $9/10000\le\alpha\le1/2$. For intervals ending at or below $1/50$ only the two ordinary progressions remain to be considered. Else allow all three. This is now an arbitrary row, so retain every $2\le d\le R$ coprime to fifteen. At a fixed fraction the multipliers $l$ have at most three odd parts because $y=l|dx-hq|$. Replace the progressions by initial terms $1,7,11$ followed by all doublings. At $d=2$ replace one by two, since label two is missing. If odd part one is absent the true smallest odd part is at least seven, so this relaxation still works. Use $c_l=1/l$ in each progression, summing the entire geometric tail as $2/(dl_0)$ from first term $l_0$ when $z=0$. At $z>0$ stop at the first zero or infeasible term. For the long denominators retain $F_0=2.47$.

Among all 8706 intervals the fourth and fifth stages reach upper bounds of $0.971984344458595137$ and $0.981997229818642309$ respectively. The latter occurs at $[2725000,2750000]/D$. It proves that every vertex has a successor.

## Closing the cycle

Doubling permutes the unit classes modulo sign at odd modulus. With every successor present the set contains a complete cycle.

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

For odd multiples of fifteen below 4096 the run covers 137 moduli, 18703 nodes and 4940827 attempts. Only $q=15,255,4095$ survive, each with precisely the minus orbit above. The comparison with a separate decreasing search covers only the strict budget. Its upper weights are $\lceil 3q^2 M/(r(3q^2-5r^2))\rceil$ by the cubic sine estimate. The inclusive enumeration is sufficient in its own right.

In the minus family divisibility by fifteen is equivalent to $4\mid k$, by the orders of two modulo three and five. The positive exponent sum classification therefore applies in all these cases.

## Reproduction

Run the following from the code directory. The first command regenerates the auxiliary strict-budget records using PowerShell 7. The interval generator takes the five parameter arrays shown in the local command list. Its output can be compared to the supplied subdivision before running the integer checker and the inclusive search.

```
python -B reconstruct.py --all
node 176-check.cjs
node 176-small.cjs
```

## Equality for the original exponents

Suppose cancellation holds with positive exponent sum at most $q$. A complementary pair leaves no room for another term. In that case multiplication by the two denominators gives $v_1\equiv v_2+u_1\bmod q$. Otherwise the absolute representatives are distinct. In each conjugate of exponent $u_i^{-1}$, division by term $i$ and the triangle inequality give $S_{|u_i|_q}\ge1$. Thus the unit-budget classification just proved gives the minus family. At exponent $h=u_i^{-1}$, divide all conjugated terms by term $i$. Every other normalized term is negative real by equality. A successor $u_j\equiv-2u_i$ would contribute

$$
 -\frac{\exp(\pi i(2h(v_j-v_i)+3)/q)}{2\cos(\pi/q)},
$$

impossible by parity. Thus all steps are positive doublings, so summing the congruences gives $\sum u_i\equiv0\bmod q$. The total must be $q$. Starting from the absolute representatives of total $q-1$, the only change of sign increasing the total by exactly one replaces $(q-1)/2$ by $(q+1)/2$. The exponents are therefore the powers of two from one through $2^{k-1}$. At a positive doubling the normalized term is $-\zeta^{h(c_j-c_i)}/(2\cos(\pi/q))$ for $c_i=v_i-u_i/2$. Thus all $c_i$ coincide. For a converse at a nontrivial root take $w=\zeta^{u_i/2}$. Summing $w/(1-w^2)=1/(1-w)-1/(1-w^2)$ over the positive doubling cycle gives zero.
