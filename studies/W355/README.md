# Phase patterns on one-third cycles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W355 · First edition

The phase equations on a prescribed complete doubling orbit are treated by finite checks for lengths below thirty and an analytic argument from thirty onward.

## Scope of the combined argument

In the two nonconstant solutions, the exponents double without a change of sign. It is the increments of the centered shifts that follow $a s(-2)^i$ modulo $q$, with $s=\pm1$. The proof below determines when these increments close up and give cancellation.

## Articles and computations

The notation and programs in the main text follow A355. Each article below links to its complete argument, sources and reproduction instructions.

- [A355 · Phase classification at one-third of a period and alternating solutions](../../articles/PC-ESP-01-A355/README.md) · [Full text](../../articles/PC-ESP-01-A355/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A355/code/README.md)
- [A356 · Cycle lengths at one-third of a period and two verification procedures](../../articles/PC-ESP-01-A356/README.md) · [Full text](../../articles/PC-ESP-01-A356/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A356/code/README.md)

## Main text

**Abstract.** At a modulus equal to one third of a binary period we determine all signs and shifts on a complete doubling orbit. Two alternating solutions join the constant one at even lengths. Odd lengths admit no cancellation. The proof is analytic from length 30 and includes two finite verifications. The underlying cancellation question is due to Graham and O'Bryant. We also classify unrestricted sets subject to a bound of three halves on the scaled sum divided by the modulus, for sufficiently large moduli. We include the details of [companion note PC-ESP-01-A356](../../articles/PC-ESP-01-A356/paper.md) and the reductions of [companion note PC-ESP-01-A354](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A354/paper.md).

## The phase problem on a prescribed cycle

Let $q$ be odd, $\zeta=\exp(2\pi i/q)$, and take one signed unit exponent $u_i$ from each class of $a2^i$ up to sign, $0\le i<k$, where $a$ is a unit. For integer shifts $v_i$ consider

$$
 f(z)=\sum_{i=0}^{k-1}\frac{z^{v_i}}{1-z^{u_i}} .
$$

We ask when $f(\zeta)=0$, in the setting of [Graham and O'Bryant, Conjecture 5.1](https://arxiv.org/pdf/math/0407306#page=22). For $q=2^k-1$ with $k\ge3$ the answer requires positive doubling throughout. Choose the sign of $a$ to match $u_0$. Then

$$
 u_i\equiv a2^i,\qquad
 v_i\equiv u_i/2+\gamma+a s\,\frac{1-(-2)^i}{3}\pmod q
 \tag{1}
$$

with $s=0$ and a common $\gamma$. For $q=(2^k+(-1)^{k+1})/3$, $k\ge5$, the classes are distinct since $2^{k-2}<q-1$ and $q+1<2^{k-1}<2q-1$. Odd $k$ admits no solution. Even $k$ admits precisely (1) with $s=0,1,-1$. Here halving uses the modular inverse, while the quotient by three is taken in the integers even if $3\mid q$. The three choices are distinct for fixed first exponent and first shift. Changing the starting point can interchange the alternating choices.

## Signs from two successive terms

Use cyclic indices. Put $c_i=v_i-u_i/2$, $h_i=u_i^{-1}\bmod q$ and $u_{i+1}\equiv2\tau_i u_i$ with $\tau_i=\pm1$. Apply the automorphism of exponent $h_i$ and normalize by the summand at $i$. Denote the other terms by $Z_j$. For $1\le l<k$,

$$
 Z_{i+l}=-\left(\prod_{b=0}^{l-1}\tau_{i+b}\right)
 \frac{\sin(\pi/q)}{\sin(2^l\pi/q)}
 \zeta^{h_i(c_{i+l}-c_i)}.
$$

Indeed modular halving of the normalized exponent one contributes a minus sign relative to ordinary halving, whereas the signed powers at positive steps are even. Let $S=\sum_{j\ne i}|Z_j|$. Then $\sum_{j\ne i}(|Z_j|+\Re Z_j)=S-1$ with nonnegative summands. Telescoping the signed cosecant sum via $\csc t=\cot(t/2)-\cot t$ gives one if $2^k=q+1$ or $3q+1$, and $2\cos(\pi/q)-1$ if $2^k=3q-1$. In the quotient cases only the last sine is negative, so absolute values add $4\sin(\pi/(2q))$.

In the ordinary case $S=1$ and all $Z_j$ are negative real. The adjacent phase must equal $\tau_i$, which forces $\tau_i=1$ since $q$ is odd. Then $c_i$ is constant. For the quotient cases assume now $k\ge8$, so $q\ge85$. The excess is below $2\pi/q$. At steps one and two the magnitudes are at least $1/2$ and $1/4$. Thus the phases $\zeta^{h_i(c_{i+1}-c_i)}$ and $\zeta^{h_i(c_{i+2}-c_i)}$ have angular errors less than $\pi/5$ and $\pi/3$ relative to $\tau_i$ and $\tau_i\tau_{i+1}$ respectively. Indeed $4\pi/85<1-\cos(\pi/5)$ and $8\pi/85<1/2$. The second phase is the first times the adjacent phase in the next row raised to $2\tau_i$. It is within $3\pi/5$ of $\tau_i$ in angle. Since $3\pi/5+\pi/3<\pi$, we have $\tau_{i+1}=1$ everywhere. Closing the cycle excludes odd $k$.

## Exact identities

For $s=0$ the identity $w/(1-w^2)=1/(1-w)-1/(1-w^2)$ telescopes with $w=z^{u_i/2}$. For the other choices normalize $a=1$ and $\gamma=0$ by a unit substitution and translation. Take $z^q=1$, $z\ne1$, and $t^3=z$. In exponents of $t$ take halves modulo $3q$. Put $w_i=t^{2^i/2}$, $e_i=s(-1)^i$, $y_i=w_i^{e_i}$. Then $w_k=w_0$, $y_{i+1}=y_i^{-2}$, and after removing $t^s$ each term is

$$
 \frac{w_i^{3-2e_i}}{1-w_i^6}=e_i\frac{y_i}{1-y_i^6},\qquad
 \frac{y}{1-y^6}=G(y)+G(y^{-2}),\quad G(y)=\frac{y}{1-y^3}.
$$

The alternating sum cancels around the cycle. All denominators are nonzero since $w_i^6=z^{2^i}\ne1$. These identities work at every nontrivial $q$th root.

## A real-part identity and parity

Continue with even $k\ge8$, $2^k=3q+1$ and $a=1$. Let $d_i$ be the signed least representative of $h_i(c_{i+1}-c_i)$, and $D=\max_i |d_i|<q/10$ by the angular bound. For $1\le l<k$ put

$$
 T_l=2^l,\quad N_{j,l}=\sum_{b=0}^{l-1}2^b d_{j-l+b},\quad
 A_l=|\sin((3+1/q)\pi/T_l)|,\quad H(t)=1-\cos(2\pi t).
$$

Since $h_j(c_{j-l}-c_j)\equiv-2^{k-l}N_{j,l}$ and $|N_{j,l}|\le(T_l-1)D$, subtracting the constant solution in the real part gives

$$
 E_{j,l}=\frac{H((3+1/q)N_{j,l}/T_l)}{A_l},\qquad
 \sum_{l=2}^{k-1}E_{j,l}=E_{j,1}.
 \tag{2}
$$

Only $l=1$ has the opposite sign. If $d_{j-1}$ is even then $E_{j,1}\le10D^2/q^2<0.1$, since $A_1=\cos(\pi/(2q))>1/2$. Unless $4\mid3N_{j,2}$ we get $E_{j,2}\ge8(1/4-1/10)^2=0.18$ from $H(t)\ge8\|t\|^2$, where $\|t\|$ is distance to the nearest integer. Thus $d_{j-2}$ is even, and parity propagates around the cycle. At $|d_j|=D$ we have

$$
 E_{j,k-1}=H(D/q)/\sin(2\pi/q)\ge2.85D^2/q .
$$

Indeed $\sin t\ge t-t^3/6$ and $3.14<\pi<22/7$ give $H(t)>18t^2$ for $0<t\le1/10$. The even case forces $D=0$.

## A sharper bound in the odd case

If all $d_i$ are odd then all $N_{j,l}$ are odd. For $l\ge2$, set $B_l=H(1/T_l)/A_l$. We have

$$
 2.7/T_l\le A_l\le11/T_l,\qquad T_l/q<2 .
$$

At $l=2$ use $\sin(0.24\pi)>0.675$ by the cubic lower bound. For $l\ge3$ concavity gives $A_l\ge6/T_l$. The distance of the argument of $H$ in (2) to an integer is at least $(1/T_l-D/q)_+$. Since $|H'(t)|\le40t$ on $[0,1/2]$,

$$
 E_{j,l}\ge B_l-15D/q,\qquad |E^*_{j,l}-B_l|\le 12/q .
$$

The star denotes the alternating solution with initial difference one. There $3N^*_{j,l}=(-1)^{j-l}(1-(-2)^l)$ so the distance before perturbation is $1/T_l$ and the change is at most $5/(12q)$. For the second bound use $(40/2.7)(5/12)(1+10/12)<12$. Also $E_{j,1}\le2/A_1\le E^*_{j,1}+10/q^2$. Subtract (2) for the two solutions, bounding the other $k-3$ terms from below relative to the star. This yields

$$
 E_{j,l}\le B_l+27kD/q .
 \tag{3}
$$

At a maximum difference take $l=k-1$ and use $B_{k-1}\le20/(2.7T_{k-1})<5/q$. Then $2.85D^2\le5+27kD$, giving $D\le10k$.

For $k\ge30$ take $T=2^l\in[32k,64k)$. Since $q>9000k^3$ at 30 and the ratio increases, $DT<q$ and $l<k$. If $3N_{j,l}\not\equiv\pm1\bmod T$, the distance is at least $3/T-D/q>2/T$. Hence

$$
 E_{j,l}-B_l\ge\frac{2\sin(3\pi/T)\sin(\pi/T)}{11/T}
 \ge\frac{24}{11T}>\frac{1}{32k},
$$

contradicting (3) since $270k^2/q<1/(32k)$. Thus $3N_{i+l,l}\equiv s_i=\pm1\bmod T$ throughout. Subtract twice the next congruence to get $3d_i\equiv s_i-2s_{i+1}\bmod T$. Since $T>3D+3$ this holds over the integers. Divisibility by three forces $s_{i+1}=-s_i$, giving $d_i=s_i$. Summing the differences recovers (1).

## Interval and integer verification

For $8\le k\le38$ even, the two accompanying programs also check the weaker search bound $D\le80k$. This supplies overlap with the analytic proof starting at 30. Write

$$
 U_l(d,b)=\frac{H((b/2^l-d/q)_+)}{A_l}.
$$

Here $b=1$ for $l\ge2$ or $b=3$ for $l\ge3$. At a maximum $d=D$ the necessary test is

$$
 \frac{H(d/q)}{A_{k-1}}+\sum_{l=2}^{k-2}U_l(d,1)\le 2/A_1 .
$$

Scan all odd $1\le d\le80k$, $10d<q$, and call the largest survivor $D_0$. The following strict test at one level $l\ge3$ forces the sign congruences at **every** starting point by (2) and monotonicity.

$$
 U_l(D_0,3)+\sum_{\substack{2\le b<k\\b\ne l}}U_b(D_0,1)>2/A_1 .
$$

In increasing order of $k$ the first program obtains

$$
\begin{array}{c|rrrrrrrr}
 k&8&10&12&14&16&18&20&22\\
 D_0&5&7&9&11&13&15&17&21\\
 l&3&4&6&7&9&10&12&13\\ \hline
 k&24&26&28&30&32&34&36&38\\
 D_0&23&25&27&31&33&35&37&41\\
 l&15&17&19&20&22&24&26&28
\end{array}
$$

For $k\ge12$, $2^l>3D_0+3$ finishes the argument. At 8 and 10 enumerate cyclic signs and odd $|d_i|\le D_0$ satisfying the adjacent congruences, then require $\sum 2^i d_i\equiv0\bmod q$. Of 6562 and 1024 words, respectively 98 and four close. The finite-field test below leaves precisely the two alternating choices for each length.

The first program encloses $\pi$ by Machin's identity with alternating arctangent sums, using scale $10^{24}$. It encloses the sine terms by outward integer rounding through indices 15 and 16 starting at zero, with arguments reduced to $[0,\pi/2]$. It uses $H(t)=2\sin^2(\pi t)$ and rounds the left side down and the right side up for rejection.

## Short lengths and exact rejection

For $k=5,6,7$ fix $u_0=1,v_0=0$ by conjugation and translation. Each remaining position admits $2q$ choices of sign and shift. Split the remaining positions into two parts and match opposite sums, keeping all preimages. For a prime $p\equiv1\bmod q$ take a residue $z$ of exact order $q$. Complex cancellation implies that the polynomial obtained by clearing denominators after reducing exponents modulo $q$ is divisible by $\Phi_q$. Hence its reductions vanish at all $z^h$ for $(h,q)=1$, with no pole since every $u_i$ is a unit. This supplies a necessary test. Sufficiency for the survivors follows from the identities already proved.

$$
\begin{array}{r|r|r|r|r|r}
 q&p&z&\text{pairs}&\text{initial hits}&\text{survivors}\\ \hline
 11&2000153&869399&234256&0&0\\
 21&2000083&1766803&130691232&62&3\\
 43&2000447&1540292&404567235136&202656&0
\end{array}
$$

For $q=21$ the shift vectors are $(0,10,13,11,2,15)$, $(0,11,12,14,18,5)$ and $(0,12,11,17,13,16)$. The other exponents in each case are positive doublings modulo 21.

## A second implementation

The second check uses convexity of $H$ on $[0,1/4]$ to replace the ordinary lower bounds by $B_l-dH'(2^{-l})/(qA_l)$. The tangent remains below zero when the argument clips at zero. It combines these bounds with $2.85d^2/q$ for the final term. At length 12 it checks $d=11,13,15$ directly and uses the full sum for the sign test. From 14 it uses the tangents for the other nonfinal levels and drops the nonnegative final term. It forms Taylor terms directly as rational numbers at scale $10^{30}$, with indices 13 and 14 and $\pi$ between $3.141592653589793$ and $3.141592653589794$ as certified by the first enclosure.

At lengths 8 and 10 it starts with all odd differences up to 7 and 11 in magnitude, respectively. With $c_0=c_k=0$ it meets in the middle by both shift and residue sum. The two half sizes are $8^4$ and $12^5$ per side for the respective cases. At 5 through 7 it instead anchors $v_0=1/2$. It uses new primes and a linear combination of evaluations at $z,z^2$ of

$$
 (1-z)\frac{z^v}{1-z^u}=\sum_{j=0}^{[u^{-1}]_q-1}z^{v+ju},
$$

where brackets here denote the least positive residue. Since $q$ is odd both evaluations are at primitive roots. Each match then faces direct evaluation of the cleared polynomial at every conjugate. The survivor counts for lengths $5,6,7,8,10$ are $0,3,0,2,2$. Both programs check primality by trial division, exact order by enumeration and $p^2<2^{53}$ before modular products. The two routes share the mathematical reduction.

Run in the code directory with Node.js. Compare the complete JSON outputs to their corresponding files. The last command separately counts group-ring coefficients in 75 instances with even $6\le k\le20$. All 4207527 positions checked belong to constant coefficient arrays. This last test illustrates sufficiency only.

```
node 174-phase.cjs
node 174-cross.cjs
node 174-cyclic.cjs
```

## Extension to arbitrary input sets

For distinct unit exponents with no complementary pair, we shall reduce the problem to the prescribed cycles above whenever the scaled absolute sum is at most $3q/2$ and $q$ is sufficiently large. The rest of the paper gives this reduction, including the proof that no additional vertices can occur.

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

## Orbits under a budget of three halves

Write $C_k(m)=\{|m2^j|_q:0\le j<k\}$. A complete cycle has $k$ distinct vertices, $2^k\equiv\pm1\bmod q$, and we use $m$ for its smallest representative. With $k\ge3$, $\sum C\le3q/2$ and the row bound $S_x\ge1$ computed on $C$ alone, the list is

$$
\begin{array}{c|c|c|c}
 q&m& k&\sum C\\ \hline
 2^k-1&1&k\ge3&q-1\\
 2^k-1&3&k\ge5\ \text{odd}&3(q-3)/2\\
 (2^k-1)/3&1&k\ge6\ \text{even}&3(q-1)/2\\
 (2^k+1)/3&1&k\ge5\ \text{odd}&3(q-1)/2
\end{array}
$$

The first two have row sum one and the other two have row sum strictly greater than one.

## Running the cycle backwards

Suppose first that $k\ge32$. List successive inverse doublings as $x_0,\ldots,x_{k-1}=m$. By minimality of $m$ and the two possibilities for a preimage,

$$
 x_0=(q-m)/2,\quad x_j=x_{j-1}/2+e_j,\quad
 e_j\in\{0,q/2-x_{j-1}\}.
$$

Therefore $x_1=(q+\delta m)/4$ with $\delta=\pm1$, and

$$
 \sum C=(q-m)(1-2^{-k})+
 \sum_{j=1}^{k-1}2(1-2^{j-k})e_j .
$$

Here $m/q\le3/64$. The first term divided by $q$ is at least $(1-3/64)(1-2^{-32})$. If the first nonzero correction from index two onwards has $3\le j\le k-2$, it adds at least $(3/2)(3/8-3/512)q$ since $x_{j-1}\le(q+m)/8$. These bounds exceed the budget together. At the last index a correction would give $m>q/4$. A correction at index two gives $x_2=(3q-\delta m)/8$. Any further correction makes the combined addition at least

$$
 \left[2(1-2^{-30})(1/4-3/256)+1/8-3/512\right]q ,
$$

again impossible. With only ordinary halvings from index two, $2^km=q+\delta m$ forces $m=1$ by coprimality. With a correction at index two followed by ordinary halvings, $2^km=3q-\delta m$ forces $m\mid3$ and the sum is $m(2^{k-2}-1)+x_1+x_0=3(q-m)/2$.

For $q=2^k\pm1$ the rows are independent of the initial unit. Writing $a=\pi/q$ and telescoping $\csc t=\cot(t/2)-\cot t$ gives

$$
 \sin a\sum_{j=1}^{k-1}\csc(2^ja)=
 \begin{cases}1,&q=2^k-1,\\ 2\cos a-1,&q=2^k+1.\end{cases}
$$

This excludes the plus sign. In the minus family the ordinary powers give sum $q-1$, and $m=3$ requires odd $k$. In that case the first $k-2$ representatives are $3\cdot 2^j$ for $0\le j\le k-3$, followed by the distances of $3\cdot2^{k-2}$ and $3\cdot2^{k-1}$ to the nearest multiple of $q$. These give the displayed minimum and sum for $k\ge5$.

For the two quotient families $2^{k-2}<q-1$ and $q+1<2^{k-1}<2q-1$ in the listed ranges. Thus the first return up to sign occurs at $k$. Folding the last two powers gives the displayed sum and $|2^{k-1}|_q=(q-1)/2$. The row is at least $1-2^{2-k}+2/(q-1)>1$ by the integral multiple inequality for sine applied to the first $k-2$ powers and the last representative. The row is also $1+O(1/q)$ since the last two distances are of order $q$ and the errors for the preceding powers are bounded by $5\sum_{j\le k-3}2^j/(2q^2)$.

## Checking shorter cycles

For $3\le k\le31$ the recurrence has at most five entries above $q/4$ that arise from a reflected preimage, including $x_0$. Indeed six would exceed $3q/2$. Write $x_j=(c_jq+s_jm)/2^{j+1}$, starting at $(1,-1)$. Halving preserves the pair and reflection sends it to $(2^j-c_{j-1},-s_{j-1})$. Enumerate up to four further reflections. Since $x_{k-1}=m$, reducing $c_{k-1}/(2^k-s_{k-1})$ recovers $m/q$ uniquely. Iterate forward on each reduced pair to test exact return time, minimum and sum. All integers here are below $2^{40}$.

Run **node 174-orbit.cjs** in the code directory. Among 206364 words, 114 pass. The six regular cases are $m=1,3$ at $2^k\pm1$ when the minimum and unit tests permit them, and $m=1$ at $(2^k\pm1)/3$. The sole additional cycle has $q=33$, $m=5$, $k=5$, sum 49 and representatives $5,7,10,13,14$. It too has the deficient row of the plus family. The saved output lists all lengths by type.

## Fractions attached to a row

Assume $\sum A\le Bq$ with $B>0$. Fix $x$ and include $y=x$ for this count. Set $r=r_{xy}$ and let $k$ be the unique nonnegative integer with $|rx-kq|=y$. Reduce $k/r=h/d$ to lowest terms. Then

$$
 r=ld,\quad k=lh,\qquad a=|dx-hq|>0,\quad y=la.
$$

The class $h=0$ consists of ordinary multiples, including $r=1$. Otherwise $d>q/(2x)$. In a group with given reduced fraction the multipliers $l$ are distinct. Summing $a$ once per group costs at most $Bq$.

For $D\le d<2D$, $D\ge1$, at most $B\sqrt D$ groups have $a\ge q/\sqrt D$. The remaining fractions lie within $D^{-3/2}$ of $x/q$, separated by at least $1/(4D^2)$. There are at most $1+8\sqrt D$ of these. Summing over successive doublings gives, for $\sigma>1/2$,

$$
 \sum_{\text{groups with }d\ge D}d^{-\sigma}
 \le C_\sigma D^{1/2-\sigma},\qquad
 C_\sigma=(B+9)/(1-2^{1/2-\sigma}).
$$

## Removing the dependence on the number of terms

Suppose $\min S_x\ge\theta$ with $0<\theta\le1$. Let $F=\max_{a\ge1}\sum_{l:\,la\in A}1/l$, where $a$ is integral. The nonordinary terms in $S_x$ contribute at most $2FC_1\sqrt{2x/q}$. Thus if

$$
 \delta=\theta^2/(32C_1^2F^2),\qquad T=\{x\in A:x\ge\delta q\},\qquad
 M_0=\lceil B/\delta\rceil ,
$$

then $|T|\le M_0$ and every $x\notin T$ needs more than $\theta/2$ from ordinary strict multiples.

Write $\rho_P(z)$ for the integer left on removing all prime powers at primes up to $P$, and $E(P)=\prod_{p\le P}(1-1/p)^{-1}$. This is the sum of reciprocals of integers supported on those primes. For $P\ge2$ take $s=1+1/\log P$. Then $\log E(P)\le2\sum_{p\le P}1/p\le2e\log\zeta(s)$ and $\zeta(s)\le1+\log P$, by the Euler product and the integral test. In particular $E(P)\le(1+\log P)^6$.

Choose $P=\lceil K(1+F)^4\rceil$ with $K$ sufficiently large in terms of $B,\theta$ so $2M_0 E(P)/P<\theta/2$ uniformly in $F\ge1$. Indeed the ratio is bounded by a constant times

$$
 \frac{(1+\log(2K)+4\log(1+F))^6}{K(1+F)^2}.
$$

Separating the two logarithms by $(u+v)^6\le32(u^6+v^6)$ proves the uniform assertion. If $\rho_P(A)\ne\rho_P(T)$, take the largest $x$ with $\rho_P(x)\notin\rho_P(T)$. Every strict multiple $rx\in A$ has $\rho_P(rx)\in\rho_P(T)$. Hence the integers $\rho_P(r)=\rho_P(rx)/\rho_P(x)$ take at most $M_0$ values, each greater than $P$. Their total sine contribution is at most $2M_0E(P)/P$, impossible.

For any $a$, the same counting gives at most $M_0$ values of $\rho_P(l)$ when $la\in A$, this time allowing one. The harmonic sum over these distinct integers gives

$$
 F\le E(P)(1+\log M_0)\ll_{B,\theta}(1+\log(1+F))^7.
$$

This bounds $F$, hence $P,M_0$, in terms of $B,\theta$ alone. Increasing $P$ can only decrease the number of remaining parts. We may therefore fix $P,M$ uniformly with $|\rho_P(A)|\le M$. Counting the exponents of primes at most $P$ gives $|A|\le M(1+\log_2q)^{\pi(P)}$, with $\pi(P)$ the prime count.

## The uniform estimate

For $1/2<\sigma<1$, the sum of $l^{-\sigma}$ over all $la\in A$ is bounded by $M\prod_{p\le P}(1-p^{-\sigma})^{-1}$. Apply this in each fraction group and use $D=1$. With $C$ equal to this bound times $C_\sigma$,

$$
 \sum_{y\in A} r_{xy}^{-\sigma}\le C,\qquad
 \sum_{r_{xy}>R}w_q(r_{xy})\le 2C R^{\sigma-1}\qquad(R\ge1).
$$

In particular the truncation for a fixed error is independent of both the modulus and the number of terms. The dependence on a positive lower bound for every row is essential to this proof.

## A graph on small ratios

Fix an integer $b\ge1$ and assume $\sum A\le bq$. Put

$$
 W=100b,\qquad J=2W+4,\qquad L=3J+2,\qquad \epsilon=2^{-L-3}.
$$

For a cutoff $R$ retain the directed edges $x\to y$, $x\ne y$, with label $r_{xy}\le R$. We shall use two conditions on this graph.

1. In every row the sum of reciprocals of retained labels is at least $1-\epsilon$.
2. All simple directed cycle products are powers of a common integer $P_*>1$.

A cycle exists by the first condition. Every closed walk decomposes into simple cycles, so the second condition extends to nonempty closed walks.

## Establishing the two conditions for large moduli

Use the uniform estimate above at $B=b$, $\theta=1/2$, $\sigma=3/4$. Fix $R\ge2^L$ so that the omitted sine weight is below $\epsilon/3$. Since $\sum_{r\le R}|w_q(r)-1/r|\to0$, a lower bound $S_x\ge1-\epsilon/3$ gives the first condition when $q$ is sufficiently large.

A simple cycle has at most $2bR$ edges for which $y\ne r_{xy}x$ as integers. Each such source is at least $q/(2R)$ and occurs once. There is at least one, since the remaining edges strictly increase the representative. Split cyclically at those edges. The product along each intervening segment is the quotient of its final and initial representatives and is less than $q$. Thus every cycle product $Z$ satisfies

$$
 1<Z\le(qR)^{2bR},\qquad Z\equiv\pm1\pmod q,
$$

the congruence following by cancellation of the unit vertices.

Apply [Corvaja and Zannier, Proposition 2, inequality (2.8)](https://arxiv.org/pdf/math/0311030#page=7) to $u=Z_1^2,v=Z_2^2$ for two such cycles, using the primes up to $R$ and the infinite place. These are units outside that fixed set. For the standard absolute values, with $|p|_p=1/p$ and $\log^- t=\min(0,\log t)$,

$$
 \sum_w\log^-\max(|u-1|_w,|v-1|_w)\le-\log q
 <-\frac{\max(\log u,\log v)}{10bR}
$$

once $q>R$. The finite places dividing $q$ give the first inequality, and both heights are at most $8bR\log q$. Apart from finitely many pairs the two numbers are multiplicatively dependent. Each exceptional pair permits only finitely many moduli since $q$ divides $u-1>0$. This gives a simultaneous conclusion even for cycles in separate components.

The prime exponent vectors of the cycle products now lie on a single rational ray. Taking the primitive integral direction defines $P_*$. We need no congruence for this primitive base. This proof of the second condition gives no computable starting modulus.

## The largest prime in a cycle

Take a strongly connected component $V$ with no edge leaving it. Each internal edge belongs to a cycle, so all its primes divide $P_*$. For the largest prime $p\mid P_*$ put

$$
 D_p(r)=\log r-\frac{\log P_*}{v_p(P_*)}v_p(r).
$$

This additive function of a product sums to zero on closed walks. The sum from a fixed root in $V$ to a vertex is path independent, by appending a common return path. At a vertex of maximum sum each outgoing label has $D_p(r)\le0$ and hence is divisible by $p$. If $p\ge5$ the row contributes at most

$$
 \frac1p\prod_{\ell\le p,\ \ell\ \mathrm{prime}}(1-1/\ell)^{-1}\le3/4 .
$$

The bound is $3/4$ at five and changes by a factor $p/(p'-1)$ at the next prime $p'$. This contradicts the first condition. Powers of three alone give at most $1/2$. If only two occurs, omitting label two would likewise leave at most $1/2$. Thus every vertex of $V$ then has its doubling edge. In particular $q$ is odd, the map $x\mapsto |2x|_q$ closes up into a complete cycle in $A$, and **every edge on any directed cycle of the retained graph has a power of two as label**.

## Excluding a base divisible by both two and three

In this case every label in $V$ has form $2^i3^j$. All labels divisible by three together have reciprocal sum at most one. Call a vertex terminal if it has no edge with label $2^g$ for $1\le g\le L$. One exists, since otherwise a cycle with only powers of two would contradict the common base.

At a terminal vertex $x$ the pure powers of two contribute at most $2^{-L}$. Thus every label $3^j2^i$ with $1\le j\le J$, $0\le i\le J$ occurs. Omitting even one loses at least $6^{-J}\ge2^{2-L}$. Their targets are distinct, so with $\|t\|$ the distance to the nearest integer,

$$
 \sum_{j=1}^J\sum_{i=0}^J\|2^i3^j x/q\|\le b.
$$

Some inner sum is below $1/4$. All its distances therefore double without reflection, and $\|3^j x/q\|<2^{-J}/4$. At the previous level the distance is either below $2^{-J}/12$ or within $2^{-J}/12$ of $1/3$. The second option would make all $J+1$ distances there at least $1/4$, impossible since $J>4b$. Repeating back to level one gives $|3x|_q<q/(4\cdot2^J)$.

Let $Y$ be the maximum of these $|3x|_q$ over terminal vertices. At a maximizing vertex the forced labels show that $3^jY\in V$ for $1\le j\le W$, with $Y<3^jY<q/12$ since $3^W/(4\cdot2^J)<1/12$. Any $z\in V$ between $Y$ and $q/12$ is nonterminal, as $|3z|_q=3z>Y$. From each $3^jY$ take the least available pure exponent $g\le L$ and follow its edge as long as $2^gz<q/12$. These integer increases must end at $2^gz\ge q/12$.

If $g\le2$ then $z\ge q/48$. Otherwise all labels $3\cdot2^d$ for $0\le d\le g-3$ occur. Any omission loses at least $(8/3)2^{-g}>2^{1-g}+\epsilon$, more than the possible pure contribution plus the tolerance. Since $3\cdot2^{g-3}z\ge q/32$, choose the least $d$ reaching $q/48$. The product is below $q/4$ if $d=0$ and below $q/24$ otherwise. This actual integer also belongs to $V$.

Each $j$ thus supplies a representative at least $q/48$ of form $Y2^a3^{j+e}$ with $e=0$ or $1$. The exponent of three permits at most two uses per representative. The cost is at least $Wq/96>bq$, a contradiction.

## Excluding additional vertices for large moduli

Under the row theorem proved here, assume $\sum A\le3q/2$ and $\min S_x\ge1$. Use $b=2$ in the graph argument. It gives one complete orbit $C$ whose length $k$ tends to infinity since $q\mid 2^k\pm1$. The inverse recurrence, applied **before** the row test on $C$ alone, gives $q\ge(2^k-1)/3$ and either $q=2^k\pm1$ with minimum one or an orbit costing $3(q-m)/2$ with $m\le3$.

If $A\setminus C$ is nonempty, take a strongly connected component $V$ without outgoing edges in the induced graph on that difference. Edges from $V$ lead to $V$ or $C$. All internal labels are powers of two by the cycle result. From a fixed source in $V$ the labels leading to $C$ have a common odd part. Indeed any two satisfy $r\equiv\pm2^dr'\bmod q$ with $0\le d\le k/2$ after a possible interchange. Since $R(1+2^{k/2})<q$ for large $q$, this is an integer equality with the plus sign. The odd part cannot be one since then the source would lie in $C$. The contribution to the reciprocal sum from those labels is at most $2/3$. Every vertex in $V$ must have an internal label two or four, since otherwise the total is at most $2/3+1/4$.

If $C$ costs $3(q-m)/2$, the remaining representatives total at most $9/2$. Doubling or quadrupling the largest element of $V$ now gives a larger integer without reflection, impossible. This leaves the case $q=2^k\pm1$ with $C=C_k(1)$. If no edge enters $C$ from $V$, each vertex of $V$ must have label two. A second complete orbit costs $(1-o(1))q$ or more by the first term of the recurrence and the bound on the minimum. This is too much.

Otherwise take an edge to $C$ with odd part $3\le d\le R$. Its source lies in $d^{-1}C$. Follow internal labels two or four indefinitely. The exponent in the coset advances by one or two modulo $k$. Each traversal of an interval of $\lfloor k/2\rfloor+1$ consecutive exponents visits at least $\lfloor k/4\rfloor$ of them. For $0\le j\le\lfloor k/2\rfloor$, the corresponding representative $z$ satisfies $dz\equiv\pm2^j\bmod q$. Since $d$ is odd and greater than one, $dz=2^j$ is impossible. Thus $z\ge(q-2^{k/2})/R$, again exceeding the budget in aggregate. This proves $A=C$, so the isolated row test in the table is justified.

The least cost after excluding the first family is therefore $3(q-3)/2$ as a uniform lower bound, attained for infinitely many moduli. Excluding every unit scaling of that family raises it to $3(q-1)/2$, also attained infinitely often. The second statement excludes the second row by the scaling $3^{-1}$, while the quotient moduli differ from $2^k-1$ at the same cardinality.

## The distinction between absolute and positive representatives

For sufficiently large $q$ the preceding arguments apply to every vanishing sum of distinct unit exponents without complementary pairs for which $\min_t\sum_i|tu_i|_q\le3q/2$, with $t$ ranging over units. Indeed, choose a minimizing $t$, apply each automorphism $\zeta\mapsto\zeta^{u_i^{-1}}$ and divide by the conjugated summand at $i$. The triangle inequality gives precisely $S_{|tu_i|_q}\ge1$. The orbit classification then applies, and the unit scaling is absorbed into $a$. Conversely the classes in (1) have such a scaling and the identities show cancellation.

If the original positive representatives themselves total at most $3q/2$, use $t=1$. Starting with the positive minimum and following positive doubling, the sums in the ordinary family are $q$ for $m=1$ and $2q$ for $m=3$. For $q=(2^k-1)/3$, $m=1$, the sum is $2q$. In the latter two cases the unreduced geometric series totals $3q$ and only the largest term requires subtraction of $q$. Starting at the negative minimum complements every term, replacing a total $s$ by $kq-s$. For large $k$ only the ordinary positive choice with $m=1$ survives. Thus the positive exponents are precisely $1,2,\ldots,2^{k-1}$ in geometric progression and $v_i-u_i/2$ is constant modulo $q$.

## Attribution within the study

**A355 and A356.** The one-third-cycle counts support the finite part of the phase classification. The calculation at length twenty-eight includes level nineteen. The analytic proof begins at length thirty.
