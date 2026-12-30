# Two frequency constraints and doubling predecessors for odd moduli

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A364

**Abstract.** Two conjugates of a putative vanishing sum give a quadratic upper bound that keeps the sign of a modular ratio. For a small representative admitting only dyadic integral ratios of the specified kind we force its predecessor up to a relative size of one in 392. We force both successors up to one in 512 for either parity and up to one in 392 for odd representatives. These are necessary conditions for the normalized form of a potential counterexample.

## Normalizing an odd modulus

Consider [Graham and O'Bryant, Conjecture 5.1](https://arxiv.org/pdf/math/0407306#page=22). Assume $q$ odd and

$$
 1\le u_1<\cdots<u_n<q,\quad (u_i,q)=1,\quad v_i\in\mathbb Z,\quad
 \sum_{i=1}^n\frac{\zeta^{v_i}}{1-\zeta^{u_i}}=0,\qquad
 \zeta=e^{2\pi i/q}.
$$

A common unit multiplier on all exponents and all shifts preserves cancellation by conjugation. If the positive exponent sum is below $q$, minimize it over these multipliers. In this normalization each representative lies below $q/2$. Otherwise doubling reduces a sum $B<q$ to at most $2B-q<B$. Denote this set by $A$. Each conjugation of exponent $u_i^{-1}$, followed by division by the term at $i$, gives $S_{u_i}\ge1$ by the triangle inequality. The minimization concerns positive representatives. Arbitrary individual changes of sign need not preserve cancellation.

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

## A predecessor and two successors

Suppose $q\ge4096$, $x\in A$, and for every $y\in A$ an integral ratio $2y/x$ must be a nonnegative power of two. We prove

- If $\alpha=x/q\le1/512$, the modular predecessor $|x/2|_q$ is present.
- If also $x$ is odd, then $2x,4x$ are present. Without the parity restriction both are present for $\alpha\le1/736$.

First suppose the predecessor is absent and take $\lambda=0.27$. Ordinary labels in the first range are positive powers of two, so their priced main terms total at most

$$
 P(\alpha)=\sum_{i\ge1}(2^{-i-1}-\lambda2^i\alpha)_+.
$$

In the second range $k=0$ would imply $2y/x=d$ is odd and so equals one, impossible. If $l\alpha\le1/2$ then $m|l\alpha-h|<1$ forces $m=h=1$, so $d=l$ and $y/q=(1-d\alpha)/2$. The case $d=1$ gives the missing predecessor. For $d=5,7,9$ the price covers $2/(3d)$ directly at $\alpha\le1/512$. From eleven onwards use $y/q\ge1/4$. Only $d=3$ can contribute. Define

$$
 \begin{aligned}
 D_1&=\frac{2(F+25/(8\lambda))}{1/\alpha-2/\lambda},\qquad
 D_2=\frac{4(F+2.14/(3\lambda/4))}{3(1/\alpha-8/(3\lambda))},\\
 T&=2/9-\lambda(1-3\alpha)/2.
 \end{aligned}
$$

If that exceptional term is present, the other $n-1$ representatives sum to at most $q(1+3\alpha)/2$, so $n-1\le\sqrt{q(1+3\alpha)}$. Otherwise use $n-1\le\sqrt{2q}$. The total upper bound is therefore

$$
 P(\alpha)+\lambda+D_1+D_2+
 \max\{3.8\sqrt{2/q},\,T+3.8\sqrt{(1+3\alpha)/q}\}.
$$

The first numerical column below makes this strictly less than one.

## Restoring the cost of a large predecessor

If two or four is absent in the ordinary labels of the single-frequency row, the priced ordinary part is bounded by

$$
 P_\mu(\alpha)=\sum_{\substack{i\ge1\\i\ne2}}(2^{-i}-\mu2^i\alpha)_+.
$$

Omitting label four loses no more than omitting label two. When $x$ is odd its forced predecessor $(q-x)/2$ has label $(q-1)/2$ and reciprocal contribution below $4/q$. Charge this one separately, leaving at most $(1+\alpha)/2$ of the normalized budget. In general allow the whole budget. The resulting upper bound on $S_x$ is

$$
 P_\mu(\alpha)+\mu B+\frac{2(F+5/\mu)}{1/\alpha-2/\mu}+
 \frac54\sqrt{2/q}+e.
$$

For odd $x$ take $(\mu,B,e)=(0.21,(1+\alpha)/2,4/q)$ and otherwise $(0.13,1,0)$. The corresponding last two columns are below one, proving the assertion.

## Numerical margins

Ranges begin at the indicated modulus and end just before the next. Use $F\le H_n^{\mathrm{harm}}=\sum_{j=1}^n 1/j$, with $n\le128,1449,5793$ on the first three ranges respectively. The last range uses the general bound from the class argument.

$$
 \begin{array}{r|r|r|r|r}
 q\ \text{from}&F_0&\text{predecessor}&\text{odd successors}&\text{general successors}\\ \hline
 4096&6&0.984174&0.947461&0.995785\\
 8192&8&0.979970&0.946843&0.991661\\
 1048576&10&0.954823&0.936515&0.979083\\
 16777216&17&0.998364&0.963078&0.997216
 \end{array}
$$

For $512\le j<1024$ check $1/(j+1)\le\alpha\le1/j$, using the left endpoint in $P,P_\mu$ and the right in every increasing term. The general successor check begins at 736. The remaining interval up to $1/1024$ uses $P(0)=1/2$ and $P_\mu(0)=3/4$. For positive left endpoints, powers from $2^{12}$ onwards have zero gain. Use the lower endpoint of the modulus range in all errors. The script uses rational arithmetic and bounds the square roots above by one more than the integer part at scale $10^{12}$.

For a class of fixed odd part maximal under divisibility, its smallest $x$ satisfies the ratio assumption. If $x/q\le1/512$ then it must be odd or else $x/2$ is a smaller member. It follows that $2x,4x,(q-x)/2$ all belong to $A$. Two distinct such minima $x,z$ would cost at least $x+z+(q-x)/2+(q-z)/2>q$.

## Separating fractions of numerator one

The same hypotheses give stronger cutoffs. The predecessor is forced for $\alpha\le1/392$, as are both successors when $x$ is odd. For either parity the two successors are forced for $\alpha\le1/512$.

We refine the priced bounds for the terms with $l\alpha>1/2$. Use the following parameters, factoring out $2/3$ in the folded range as before. The pair in the third column gives the two heights of the positive part on the two sides of the center. The spacing $s_0$ applies to denominators at numerator one, and the last two rows distinguish the parity of $x$.

$$
\begin{array}{l|c|c|c|c|c|c}
 & u & (c_1,c_2)& s_0 & C & I & H\\ \hline
 \text{one frequency}&\mu&(1,1)&1&5/4&1&2\\
 r\le q/4 &\lambda&(1/2,1)&1&25/32&1&2\\
 r>q/4,\ x\text{ odd} &3\lambda/4&(1,1)&2&107/200&1&3\\
 r>q/4,\ x\text{ even}&3\lambda/4&(1,1)&2&107/200&0&2
\end{array}
$$

Here $I$ indicates whether numerator one is possible, and every other numerator is at least $H$. Put $z=1-2\alpha/u$. In the ranges below $z>0$. The refined bound for each row of this table, before any external factor, is

$$
 R(u,C,I,H)=I\,\frac{\alpha}{z}\left(F+\frac{C}{uz}\right)
 +\frac{2\alpha}{H-2\alpha/u}\left(F+\frac{4C}{u}\right).
$$

Indeed positivity forces $|l\alpha-h|<1/(ul)$, whence $l\alpha>h-2\alpha/u$. For $h=1$ this gives $1/l<\alpha/z$. At level $t$ for multiplier $m$, the inequality $c_i-um^2l|l\alpha-1|>t$ restricts $l$ on side $i$ of $1/\alpha$ to an interval of length at most $(c_i-t)_+/(um^2z)$. Counting integers with spacing $s_0$ costs one plus the combined length divided by $s_0$. Integrating from zero to one and using the decreasing weight allocation gives the first term, since

$$
 C\ \ge\ \frac{c_1^2+c_2^2}{2s_0}\sum_{m\ \mathrm{permitted}} m^{-3}.
$$

For the other numerators start the previous dyadic estimate at $H/\alpha-2/u$. The spacing in a block beginning at $V$ is at least $s_0/(4V^2)$, giving the second term.

For the predecessor use $\lambda=0.272$ throughout, replacing $D_1$ by the second row of the table and $D_2$ by $2/3$ times the applicable folded row. The checks for $d=5,7,9$ still hold at $\alpha=1/392$, and $2/33<\lambda/4$. For the successors keep the earlier prices and replace the nonordinary priced tail by the first row. The odd case uses the strengthened predecessor conclusion first.

For each modulus range keep its lower endpoint in the error terms. Freeze $\alpha$ in the square root at the upper endpoint of its interval. All remaining expressions are convex in $\alpha$ on this interval, since the positive parts are convex, the finite maximum preserves convexity and the rational terms are positive multiples of $\alpha/(a-b\alpha)^j$ with $a,b>0$ and $j=1,2$. The infinite dyadic sums extend continuously to zero by geometric domination. It suffices to test zero and the relevant upper endpoint. The following upward roundings are in millionths.

$$
\begin{array}{r|r|r|r}
 q\ \text{from}&\text{predecessor}&\text{odd successors}&\text{general successors}\\ \hline
 4096&969056&930162&981852\\
 8192&967724&931978&981755\\
 1048576&945430&924082&971943\\
 16777216&999074&959162&998624
\end{array}
$$

Run **python -B local-tests.py** from the article directory to reproduce both sets of endpoint estimates using rational arithmetic and upper square roots at scale $2^{80}$. This also raises the cutoff in the preceding conclusion about minima of maximal odd parts to $1/392$.

## A distinction between the tests

At modulus 13 the set $\{1,2,3,4,5\}$ passes each single-frequency row, since each has four different labels and $1/3+1/4+1/5+\sin(\pi/13)>1$. In row one all signs are positive. Bounding $a$ by $U(r)=1/r+5r/(2\cdot13^2)$ and $b'$ by $2U(|2r|_{13})$, with the first upper bound clipped at the second, gives upper bounds $0.282,0.217,0.212,0.269$ respectively. These sum to less than one. The set exceeds the budget and serves only to distinguish the tests.

## Reproduction

Run the following in the code directory. The first checks the general starting value through its initial product tests. Only these tests are used here. The second checks the original three numerical columns. The final command separately computes coarser bounds with the common denominator 768.

```
node 176-check.cjs
python -B adjacent.py
node 176-frequencies.cjs
```
