# Vanishing sums through modulus 8192 including the equality case

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A372

**Abstract.** We give a computer-assisted verification of Graham and O'Bryant's Conjecture 5.1 through modulus 8192 with arbitrary term count. We include equality in the positive exponent budget and classify the shifts in both surviving families. A separate search at moduli coprime to six uses simultaneous conjugates under a strict budget. Direct enumeration checks the smaller cases for each budget.

## Rows indexed by denominators

Let $A$ be a nonempty set of distinct unit classes modulo $q$ up to sign. Represent them by $1\le x<q/2$ and write $|u|_q$ for the nonnegative distance of $u$ to $q\mathbb Z$. With modular division set

$$
 r_{xy}=|y/x|_q,\qquad w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\qquad
 S_x=\sum_{y\ne x}w_q(r_{xy}),\qquad H_x=\sum_{y\ne x}1/r_{xy}.
$$

All sums are over $A$ unless indicated otherwise. Within a row the labels $r_{xy}$ are distinct. The row index is the denominator of the modular ratio. Inverting all vertices transposes the matrix but need not preserve the sum of representatives. In particular the subcritical result of [Tan and Zhang, Theorem 4.2](https://arxiv.org/pdf/2609.01570v2#page=10) concerns the opposite orientation with an additional size condition. In their acknowledgments, Graham and O'Bryant credit Greg Martin with the main idea of Lemma 4.5. For the Fourier method and its application to coverings, see [Graham and O'Bryant, Lemma 4.5](https://arxiv.org/pdf/math/0407306#page=19).

## The problem and the finite range

We consider [Graham and O'Bryant, Conjecture 5.1](https://arxiv.org/pdf/math/0407306#page=22). Let $2\le q\le8192$ and let $1\le u_1<\cdots<u_n<q$ be units, with integer shifts $v_i$. Suppose

$$
 \sum_i\frac{\zeta^{v_i}}{1-\zeta^{u_i}}=0,\qquad
 \zeta=\exp(2\pi i/q),\qquad \sum_i u_i\le q.
$$

**Finite theorem.** The sum of exponents is $q$. Either the exponents are complementary with $v_1\equiv v_2+u_1\bmod q$, or $q=2^n-1$ with $n\ge3$, the exponents are $1,2,\ldots,2^{n-1}$ in geometric progression of ratio two, and $v_i-u_i/2$ is constant modulo $q$.

A single term cannot vanish. For two terms equality of magnitudes forces complementary exponents, and clearing denominators gives the indicated necessary and sufficient condition. Three or more terms leave no room for a complementary pair. In particular $q\ge7$, since at least three distinct unit classes up to sign are needed. Put $A=\{|u_i|_q\}$. Then $\sum A\le q$ and every row satisfies $S_x\ge1$ by dividing the conjugate of exponent $u_i^{-1}$ by summand $i$ and taking absolute values. This test requires no choice of signs.

For the second search only, assume $(q,6)=1$ and $\sum_i u_i<q$. Minimize the sum of positive representatives over joint unit conjugations of the exponents and shifts. If any representative exceeds $q/2$, doubling changes the minimum $m$ to at most $2m-q<m$. Thus the resulting positive representatives all lie below $q/2$. Neither the strict budget nor this choice of signs is used to justify the inclusive single-frequency search.

## Single-frequency enumeration

Scale by $M=10^8$. The inequality $\sin t\ge t-t^3/6$ on $[0,\pi/2]$, with $\pi^2<10$, gives the upward bound

$$
 Mw_q(r)\le U(r)=\left\lceil\frac{3Mq^2}{r(3q^2-5r^2)}\right\rceil .
$$

The implementation constructs each row without inversions by iterating $r\mapsto y=|rx|_q$ on unit classes with $r>1$. Choose representatives in decreasing order. For an old row at $x$, with score $s$, remaining budget $B$ and next choice at most $h<x$, any price $a\ge a_0=\lceil M/(3q)\rceil$ gives the upper bound

$$
 s+aB+\sum_{y\le h}(U(r_{xy})-ay)_+ .
$$

Here $y$ ranges over unit representatives. Charge the actual cost first and relax each excess independently. Only the positive excesses at $a_0$ need be stored. If $d=M-s>a_0 B$ and $B>0$, use both

$$
 a_1=\max(a_0,\lfloor3d/(5B)\rfloor),\qquad
 a_2=\max(a_0,\lfloor d/(4B)\rfloor).
$$

Accumulate the excesses in increasing order of $y$ until both upper bounds reach $M$. The first such $y$ is a necessary lower bound on the next choice. If the bounds still fail at the largest available representative, the branch is impossible. With no remaining budget the score itself is decisive.

For a new row, order the positive-excess entries by decreasing $U(r_{xy})/y$, allow fractional use and supply unlimited remaining score at rate $a_0$. Filling greedily minimizes cost by an exchange of fractions. Rounding this cost up still gives a lower bound on the necessary integer budget. When the initial score is small, precomputed costs with supplied scores $\lfloor M/100\rfloor$ and $\lfloor M/6\rfloor$ can be used whenever the corresponding supplied score dominates the actual score. The routine may return $q$ upon spending at least $q$ because the new choice has already consumed at least one unit. This truncation is valid even with initial budget $q$.

Every admissible set has a unique decreasing order. Scores of old rows are restored after each recursive call. Record every passing set of size at least three and continue searching its extensions. The inclusive program changes the initial budget from $q-1$ to $q$ and scans every modulus in one pass. Both versions use checked C# arithmetic. The row labels fit in unsigned 16-bit integers and the sizes and products in the stated range are also checked by the runtime.

## A separate test at coprime moduli

This computation requires $(q,6)=1$ and uses budget $q-1$. The two phase bounds follow the analysis of [companion note PC-ESP-01-A364](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A364/paper.md) and [companion note PC-ESP-01-A371](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A371/paper.md). We include their derivations to specify the integer tests exactly.

## Comparing the two weights

For $1\le r\le q/2$ one has

$$
 \frac1r\le w_q(r)\le\frac1r+\frac{5r}{2q^2}\le\frac1r+\frac5{4q}.
$$

The first bound follows from $|\sin(rt)|\le r|\sin t|$ for integral $r$. Put $v=(r/q)^2$, $t=\pi r/q$. The alternating series gives $\sin t/t\ge1-t^2/6+t^4/130$ since $1/120-(\pi/2)^2/5040>1/130$. Using $\pi^2<10$ and $\pi^4>90$, this is at least $1-5v/3+9v^2/13$. Multiplication by $1+5v/2$ gives an excess of $v(65-271v+135v^2)/78$, nonnegative up to $v=1/4$ by direct substitution and monotonicity of the quadratic. Thus $\sum A\le bq$ implies $|A|\le\sqrt{2bq}$ and $S_x-H_x\le 2\sqrt{b/q}$. We also use $w_q(r)\le\pi/(2r)<2/r$ by concavity.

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

## A family of simultaneous inequalities

Let $q\ge7$, let $u_i$ be distinct units modulo $q$, no two opposite, and assume

$$
 \sum_i\frac{\zeta^{v_i}}{1-\zeta^{u_i}}=0,\qquad
 v_i\in\mathbb Z,\qquad \zeta=\exp(2\pi i/q).
$$

Take an integer $h\ge1$ such that every integer from one through $h$ is a unit modulo $q$. Write $\theta=\pi/q$ and $L=h(h+1)/2$. In row $i$ use an inverse $c$ of $u_i$ modulo $q$. For each $j\ne i$ set

$$
 cu_j\equiv sr\pmod q,\quad s=\pm1,\quad 1<r<q/2,\qquad
 \phi_j=\theta(2c(v_j-v_i)+1-sr).
$$

Conjugate by $tc$, then divide by the term indexed by $i$. The remaining terms sum to $-1$ and have the form

$$
 \frac{\sin(t\theta)}{\sin(tsr\theta)}e^{it\phi_j}.
$$

This follows by factoring $1-e^{2iu}=-2ie^{iu}\sin u$. The phase at $t$ is a multiple of a single angle for each $j$. With $T_t(\cos u)=\cos(tu)$ set

$$
 F_h(s,r)=\max_{-1\le z\le1}
 \left(-\frac1L\sum_{t=1}^h
 t(h+1-t)\frac{\sin\theta}{\sin(tsr\theta)}T_t(z)\right).
$$

**Proposition.** In every row, using the corresponding signs and labels,

$$
 \sum_{j\ne i} F_h(s,r)\ \ge\
 \sum_{t=1}^h \frac{h+1-t}{L}\frac{t\sin\theta}{\sin(t\theta)}
 \ \ge\ 1+\frac{(h+1)(h+2)-6}{9q^2}.
$$

Indeed, take negative real parts with the positive weights in the middle sum and maximize separately in $z=\cos\phi_j$. To check the last bound, $\sin(t\theta)/(t\sin\theta)$ is the mean of $\cos((t-1-2a)\theta)$ over $0\le a<t$. Each angle has absolute value below $\pi$, so $1-\cos u\ge2u^2/\pi^2$. The mean squared integer multiplier is $(t^2-1)/3$. Hence the reciprocal ratio is at least $1+2(t^2-1)/(3q^2)$. Now use

$$
 \sum_{t=1}^h (h+1-t)t^2/L=(h+1)(h+2)/6 .
$$

In particular the right side exceeds one by at least $8/(3q^2)$ for $h=4$. The finite tests below may safely drop this increment.

## Positive small ratios

Suppose $s=1$ and $hr\le q/2$. Replacing each sine ratio by $1/(tr)$ introduces error at most $5tr/(2q^2)$ by the weight comparison. The leading part is bounded above using the classical Fejer kernel identity

$$
 0\le\left|\sum_{a=0}^h e^{ia\phi}\right|^2
 =h+1+2\sum_{t=1}^h(h+1-t)\cos(t\phi).
$$

Consequently

$$
 F_h(1,r)\le \frac1{hr}+\frac{5(h+1)(h+2)r}{12q^2}.
$$

For $h=4$ this gives $1/(4r)+25r/(2q^2)$. The estimate is local. A higher harmonic with $tr$ close to a multiple of $q$ can have a large reciprocal sine and the sign also matters.

## An integer bound on the full interval

Take $h=4$, so $(q,6)=1$, and put $M=10^8$. For $1\le t\le4$, let $d_t=|tr|_q$, $\sigma_t=1$ if $tr<q$ and $-1$ otherwise. Since $0<tr<2q$ and $t,r$ are units, $\sigma_t$ is the sign of $\sin(tr\theta)$. Put

$$
 \begin{aligned}
 a_t&=t(5-t)\sigma_t\lfloor M/d_t\rfloor,\qquad P(z)=\sum_{t=1}^4a_tT_t(z),\\
 E&=\sum_{t=1}^4t(5-t)(1+\lceil5Md_t/(2q^2)\rceil).
 \end{aligned}
$$

The function being maximized in $10MF_4$ differs from $-sP(z)$ by at most $E$ throughout $[-1,1]$. This follows by applying the weight comparison at $d_t$, allowing one for truncation, and using $|T_t|\le1$. Direct differentiation gives $|P''|\le B=4|a_2|+24|a_3|+80|a_4|$. For $D=64$ the error of linear interpolation between consecutive grid points $i/D$ is at most $B/(8D^2)$ by the interpolation remainder formula. Thus define

$$
 \begin{aligned}
 G_s&=\max\bigl(\{0\}\cup\{-sD^4P(i/D):-D\le i\le D,\ i\in\mathbb Z\}\bigr),\\
 H(s,r)&=\left\lceil\frac{E+\lceil B/(8D^2)\rceil+\lceil G_s/D^4\rceil}{10}\right\rceil .
 \end{aligned}
$$

Then $MF_4(s,r)\le H(s,r)$. Every grid value after scaling is integral. The curvature correction controls the gaps between the 129 grid points. The extra zero in the maximum can only raise the bound.

## Search with three tests per row

The ordinary integer weight here is $U_r=\lceil M/r\rceil+\lceil5Mr/(2q^2)\rceil$. Set $V_r=2U_{|2r|_q}$ and $W_r=\min(U_r,V_r)$. Use the following weights for the positive and negative branches of the two-frequency test, respectively,

$$
 \left\lceil\frac{V_r+\lceil W_r^2/(2V_r)\rceil}{3}\right\rceil,\qquad
 \left\lceil\frac{2U_r+V_r}{3}\right\rceil .
$$

Indeed $Mb'\le V_r$, $Ma\le W_r$, and the positive-branch expression is increasing in both arguments for $a\le b'$. The final test uses $H(s,r)$ from the four-frequency calculation. Every row must reach $M$ separately in all three tests.

The program obtains inverses by the extended Euclidean algorithm and reconstructs $x=|yr^{-1}|_q$ from each label and smaller representative. Use the positive sign when $yr^{-1}$ has least positive residue $x$ and the negative sign otherwise. For any one test, let $s$ be the accumulated score, $U_{xy}$ its integer weights, $c=\lceil M/(4q)\rceil$ and $h$ the largest allowable next choice. An upper bound is

$$
 s+cB+\max_{\substack{0\le t_y\le1\\\sum_{y\le h}yt_y\le B}}
 \sum_{y\le h}t_y(U_{xy}-cy)_+ .
$$

Sort by decreasing gain per cost, use the same exchange argument and test the final fractional entry by cross multiplication. Monotonicity in $h$ permits binary search for a necessary minimum next choice. For a new row use the fractional cost test with initial scores $\lfloor M/100\rfloor$, $\lfloor M/16\rfloor$, $\lfloor M/4\rfloor$ when the maximum of the three actual scores is at most the corresponding value. Pruning for fewer than three possible terms uses only the remaining count or the sum of the smallest missing choices. Overflow checking is enabled here too.

## Counts and comparisons

Under the strict budget the single-frequency runs partition the 8186 moduli as follows. The last row is a separate calculation.

$$
 \begin{array}{lrrrr}
 \text{Test}&\text{Moduli}&\text{Nodes}&\text{Choices}&\text{Sets}\\ \hline
 \text{Single, coprime to six}&2729&66413929&6296297673&11\\
 \text{Single, remaining}&5457&788848&420140287&9\\
 \text{Single, all}&8186&67202777&6716437960&20\\
 \text{Three tests, coprime}&2729&44739864&3928001435&10
 \end{array}
$$

The comparison verifies the modulus order, the count of unit classes from Euler's function and agreement with the separate 4090-row enumeration through 4096 of [companion note PC-ESP-01-A357](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A357/paper.md). On the next 4096 moduli the single test visits 58177310 nodes and leaves only one set each at 4097 and 8191. On the common domain of the two methods there is just one difference, at eleven. An additional enumeration without row pruning checks 1919193 subsets at the 74 moduli through 80. It obtains the labels by trial multiplication and evaluates Chebyshev polynomials by recurrence. The complete single lists and the 25 applicable joint lists agree with their respective searches.

With the inclusive budget $q$, **inclusive-check.py** visits 67338588 nodes and tries 6727211880 choices. All twenty previous sets remain, together with exactly one new set, $\{1,2,3,5\}$ at eleven. The separate program **inclusive-brute.cjs** compares these 21 sets against the explicit list below. It also enumerates all 2113227 admissible subsets of size at least three through modulus 80 with no row pruning, recovering all eight small survivors.

## Examination of survivors

At $q=11$, $A=\{1,2,3,4\}$, the row at three has labels $3,4,5$. Bound $\pi$ between $3.14159$ and $3.14160$ and use monotonicity of sine on $[0,\pi/2]$. The degree-five Taylor polynomial bounds the numerator above at the upper endpoint and the degree-seven polynomial bounds each denominator below at the lower endpoint. The extra set at eleven has exactly the same labels in its row at two. Integer rounding upwards at scale $10^{18}$ gives $S_3\le0.967162085323104723<1$.

The other sets have $A=\{|2^j|_q:0\le j<k\}$, at $q=2^k+1$ for $5\le k\le12$ and $q=2^k-1$ for $3\le k\le13$. Every row has the same labels, since multiplication by two cycles these classes. For $t=\pi/q$, telescoping $\csc u=\cot(u/2)-\cot u$ gives

$$
 \sin t\sum_{j=1}^{k-1}\csc(2^jt)=
 \begin{cases}1,&q=2^k-1,\\2\cos t-1,&q=2^k+1.\end{cases}
$$

Thus the plus family fails. For the minus family equality in the triangle inequality forces every term other than the normalizing one to be negative real after division. Let $c=u_i^{-1}$ using the actual exponent. A step to $u_j\equiv-2u_i$ would give

$$
 -\frac{\exp(\pi i(2c(v_j-v_i)+3)/q)}{2\cos(\pi/q)} .
$$

Its odd numerator rules out a negative real value. Hence the actual exponents double positively. In fact the absolute representatives $1,2,\ldots,2^{k-2},2^{k-1}-1$ (powers of two up to the last entry) already sum to $q-1$. Only reversal of the last representative costs at most one. Positive doubling requires precisely this reversal, giving the stated exponents at equality.

For a positive doubling step write $c_i=v_i-u_i/2$ modulo $q$. Its normalized ratio is $-\zeta^{c(c_j-c_i)}/(2\cos(\pi/q))$, so the $c_i$ must be constant. Conversely sum $z/(1-z^2)=1/(1-z)-1/(1-z^2)$ around the orbit with $z=\zeta^{u_i/2}$, then multiply by the common shift. This proves sufficiency. The analysis concerns only the indicated finite range.

## Regeneration

Run the following commands in the code directory with Python 3.11, PowerShell 7.7 on PATH and Node.js 24. The first command recreates and compares four strict-budget data files, including the shorter enumeration. The fourth compiles the inclusive variant in a temporary directory and prints counts, the digest of the ordered records and the entire survivor list. The first two JavaScript comparisons use the strict-budget files. The two single-frequency budgets use the same pruning logic and hence share any defect in that logic.

```
python -B reconstruct.py --all
node 180-compare.cjs
node 180-brute.cjs
python -B inclusive-check.py
node inclusive-brute.cjs
```
