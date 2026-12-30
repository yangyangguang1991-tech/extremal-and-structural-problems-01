# Cycle lengths at one-third of a period and two verification procedures

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A356

**Abstract.** At a modulus equal to one third of a binary period we determine all signs and shifts on a complete doubling orbit. Two alternating solutions join the constant one at even lengths. Odd lengths admit no cancellation. The proof is analytic from length 30 and includes two finite verifications. The underlying cancellation question is due to Graham and O'Bryant. This verification accompanies [companion note PC-ESP-01-A355](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A355/paper.md) and treats prescribed orbits only.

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
