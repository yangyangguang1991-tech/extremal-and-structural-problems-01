# Maximal periods and doubling cycles in the covering conjecture

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A333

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
