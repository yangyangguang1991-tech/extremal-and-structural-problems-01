# Coverings with a maximal period of multiplicity at most ten

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A334

**Result.** Under the hypotheses of the covering problem of [Graham and O'Bryant](https://arxiv.org/pdf/math/0407306#page=7), suppose at least one maximal reduced period occurs at most ten times. A finite enumeration and the complete-orbit argument then force the binary form. The appended argument gives the Fourier reduction and the orbit theorem used here. Compare the partition problem treated by [Tan and Zhang](https://arxiv.org/abs/2609.01570). This paper permits multiplicities greater than one.

## Hypotheses

Let $m,q\ge3$, let $0<a_i<q$ be distinct integers with $\gcd(q,a_1,\ldots,a_m)=1$, and suppose no nonempty proper subset of the numerators sums to zero modulo $q$. For integers $r_i$ take the sets $\{\lfloor jq/a_i\rfloor+r_i:j\in\mathbb Z\}$, and suppose their total indicator is constant on the integers. Among $d_i=q/\gcd(q,a_i)$ choose an occurring $d$ without an occurring proper multiple. Write $t$ for its multiplicity. If $t\le10$, the conclusion is

$$
m=t,\qquad q=d=2^m-1,\qquad
a_i\equiv\delta\,2^{m-i},\qquad r_i\equiv\gamma-\delta^{-1}2^{i-1}\pmod q
$$

after a reordering, with $\delta$ a unit and $\gamma$ an integer. In particular this covers $3\le m\le10$. In a counterexample every maximal period must occur at least eleven times. For $11\le m\le21$ there could then be only one maximal period. It would equal $q$ since $\operatorname{lcm}_i d_i=q$ by the common divisor condition.

## Restriction to a short labeled cycle

For the chosen group put $b_i=a_i/(q/d)$ and $X=\{|b_i^{-1}|_d\}$, where $|z|_d$ is the least absolute residue. By the Fourier reduction below $3\le t\le10$, the classes are distinct units up to sign, and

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

## Direct check for ten sets

A second script treats exactly ten sets. For multiplicities three, four and five the rounded test retains the respective candidate lists $\{7\},\{11,15\},\{11,13,31\}$. The exact row inequalities exclude eleven at multiplicity four. Indeed the four classes omit one unsigned unit $b$ modulo eleven. In the row at $b/2$ the missing ratio is two, leaving $3,4,5$. Their weights sum to less than $0.282(1/0.755+1/0.909+1/0.989)<0.97$. For the numerator use the sine Taylor upper polynomial through degree five at $355/(113\cdot11)$. For each denominator use the lower polynomial through degree seven at $333r/(106\cdot11)$, valid by monotonicity on the first quadrant and alternating remainders. Thus only fifteen remains at multiplicity four. To bound the search use $B=7,17,33$ and $z=1,2,2$, respectively. If every row has a ratio at most $z$ then the cycle gives $d\le z^t+1\le B$. Otherwise at $d>B$ the row sum is at most $\sum_{j=1}^{t-1}U_{B+1}(z+j)<1$, using the decreasing sine weights before passing to the upper bound. Direct enumeration covers smaller periods. A prime period cannot be a proper maximal group here, and the four classes at fifteen give the complete doubling orbit. Two maximal groups would include one of size at most five, so the maximal period is uniquely $q$.

The analogous bound for $t=6,7$ uses $z=3$, with $B=730,2188$. For $8\le t\le10$ use $4^t+1$. Ten distinct noncomplementary numerators require $q\ge20$. The calculation enumerates cycles and their unit completions, then chooses nonunits in increasing order, with the last fixed by the total sum. The signed subset check excludes every earlier zero sum. The additional eighteen surviving lists comprise five at $511$, twelve at $513$ and one at $1023$. Their unit parts form complete doubling orbits, so only the last is compatible with the orbit theorem. These eighteen lists are distinct from the eighteen low-multiplicity shift tests above.

## Reproduction boundary

The files for the audit, direct ten-set enumeration and shift test check different stages. The comparison input for the audit is an archived enumeration. Repeating a comparison does not independently validate the common mathematical reductions. The proof leaves unrestricted covers without any short maximal group or complete doubling orbit untreated.

## Appendix on complete doubling orbits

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

## Finite verification

The companion program checks the small orbit estimates, numerical inequalities and finite shift table. The unbounded part uses the Fourier and phase arguments above.
