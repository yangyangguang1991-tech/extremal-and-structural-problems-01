# Prime factor multiplicities and divisibility chain height at large moduli

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A369

**Abstract.** Under a unit budget for a system of reciprocal sine inequalities, we bound the number of residual factors after small primes are removed, the height of their divisibility chains at three and the possible exponents of three. The proof uses an explicit interval length in terms of the binary logarithm of the modulus. This supplies the arithmetic estimates for [companion note PC-ESP-01-A370](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A370/paper.md).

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

## Initial reduction for the unit budget

Assume $b=1$ and $H_x>0.972$ throughout. If $F\le F_0$ and there are more than $j$ classes for $P$, use the preceding class maximum and price $1/4$. The row is bounded above by

$$
 \frac14+\frac{2(F_0+20)}{j+1-8}+\frac{jE_s(P)}P.
$$

The following rows have upper bounds strictly below $0.972$. Thus the next bound on $F$ follows from $E_s(P)(1+j/P)$. Here $s=1$ in both rows.

$$
 \begin{array}{r|r|r|r|r}
 P&j&F_0&\text{row bound}&\text{next bound}\\ \hline
 1000000&5000&512&0.586136&26\\
 16000&300&26&0.887602&18
 \end{array}
$$

## A chain bound for the unit budget

For this application take

$$
 m=2^{82},\quad U=\log_2 q\ge m^2,\quad V=U/m,\quad K=180,\quad C=2^{52}.
$$

Suppose $\sum A\le q$, $\min S_x\ge1-2^{-2m}$. Then $H_x\ge1-2^{-2m}-2/\sqrt q>0.999$. We prove $|\rho_{1600}(A)|\le100$, a bound of $C$ on the length of increasing divisibility chains in $\rho_3(A)$, and a covering of all $v_3(x)$ by the intervals $[v_3(z)-8CV,v_3(z)]$ with $z\in T=\{x\in A:x\ge q/K\}$. In particular $|T|\le K$.

Take $P=1600$ so $E_1(P)<13.2$. Were there 101 classes, take the 101st maximum $x$ in decreasing order. The nonordinary denominators satisfy $d\ge101$. Otherwise $y/q\ge1-100\alpha>\alpha$, and $x,y$ and 99 further vertices above $x$ already exceed the budget. For $\alpha\le1/3200$ the row is at most $100(13.2)/1600+B(3200,0.056,18)<0.949$. Otherwise there is no ordinary transition, since its multiplier would exceed 1600. The lower bound on $d$ then gives $H_x\le0.315+2(18+5/0.315)/101<0.986$. This proves the class bound and hence

$$
 F\le13.2(1+100/1600)<14.1,\qquad |A|\le100(U+1)^{1600}.
$$

The second inequality counts possible exponents of the small primes separately.

## Counting the larger prime exponents

For $p\ge17$ prime, take the largest $x$ for each occurring value of $v_p(x)$. Every ordinary multiplier then has a factor $p$, so the ordinary contribution is at most $F/p$. If $x\le q/D$, the upper bounds below apply.

$$
 \begin{array}{c|r|c|r}
 p&D&\lambda&14.1/p+B(D,\lambda,14.1)\ \text{at most}\\\hline
 17&2048&0.070&0.984118\\
 19,23&1024&0.100&0.969795\\
 \ge29&300&0.180&0.956130
 \end{array}
$$

Thus each maximum exceeds $q/D$ and there are at most $D$ exponent values for that prime. Every strict step of a divisibility chain at $\rho_{13}$ raises either $\rho_{1600}$ or the exponent of a prime from 17 through 1600. There are at most 250 primes from 29 through 1600, so we may take $C_{13}=100+2048+2\cdot1024+250\cdot300=79196$.

## Three blocks of smaller primes

For a block $I=\{p:a<p\le c\}$ of primes put $\Omega_I(u)=\sum_{p\in I}v_p(u)$. Choose $D,\lambda,k$ as below. The bound in the fifth column is an upward rounding of

$$
 E_1(c)-E_1(a)+14.1\left(\sum_{p\in I}1/p\right)^k+B(D,\lambda,14.1).
$$

$$
\begin{array}{c|r|c|c|c|r}
 (c,a)&D&\lambda&k&\text{bound}&C_a\\ \hline
 (13,7)&2600&0.062&4&0.985526&617802796\\
 (7,5)&560&0.135&3&0.988703&692556933756\\
 (5,3)&1000&0.100&5&0.985329&2770920291954756
\end{array}
$$

Take a maximum $x$ for a given $\rho_a$. If $x\le q/D$, ordinary strict multiples preserving $\rho_c$ must change $\rho_a$, so their mass is at most $E_1(c)-E_1(a)$. Multipliers containing at least $k$ prime factors in $I$ with repetition are covered by ordered products $e$ of $k$ such primes. Each contributes at most $F/e$ by using $ex$ in the definition of $F$. Nonordinary terms are covered by $B$. The table therefore forces an ordinary transition increasing $\rho_c$ strictly with $\Omega_I(r)\le k-1$.

Move to the maximum in the resulting $\rho_a$ class. This preserves $\rho_c$ and $\Omega_I$. In at most $C_c-1$ steps a representative above $q/D$ is reached. The total increase of $\Omega_I$ is at most $(k-1)(C_c-1)$. There are at most $D$ possible terminal representatives, so all starting values lie in at most $D$ intervals of this integer length. Along a divisibility chain at $\rho_a$ either $\rho_c$ or $\Omega_I$ must increase at every step. This proves the recurrence

$$
 C_a=C_c+D\big((k-1)(C_c-1)+1\big).
$$

In particular $C_3<2^{52}$. For $x\notin T$, $N_x\le B(180,1/4,14.1)<0.65$. The strict gap from $2/3$ is sufficient in the next step.

## The borderline prime three

For each occurring pair $(t,j)=(\rho_3(x),v_3(x))$ let $x_j$ be its largest representative, with $t$ implicit. Set $x=x_j$. Let $d$ be the least $v_3(y)-j$ among $y\in A$ for which $\rho_3(y)$ is a proper multiple of $t$ and $v_3(y)\ge j$, or infinity if there is no such $y$.

Ordinary strict multiples remaining at $t$ have labels $3^i2^l$ with $i\ge1$, $l\ge0$, by maximality. The reciprocal sum of all these possible labels is exactly one. Let $\Delta$ be the missing mass. Every ordinary transition changing $t$ has label divisible by $3^d$, so its class of transitions contributes at most $F3^{-d}$ by using $a=3^dx$ in the definition of $F$, or zero if $d=\infty$. Therefore

$$
 \Delta\le1-H_x+N_x+F3^{-d}.
$$

If $x_{j+1}$ is absent or below $3x$, then $\Delta\ge2/3$. Otherwise let $l_0$ be the first integer $l\ge0$ with $3\cdot2^lx>x_{j+1}$. The missing tail at $i=1$ gives $\Delta\ge2/(3\cdot2^{l_0})\ge x/x_{j+1}$.

For $x\notin T$ and $d\ge2m$ the bound $N_x<0.65$, together with $1-H_x<0.001$ and $F3^{-d}<0.001$, gives $\Delta<2/3$. Hence we can advance to $x_{j+1}\ge3x$. If $\alpha\le2^{-4m}$, take price $2^{-2m}$ in the first estimate for $N_x$. Then

$$
 \Delta\le2^{-2m}+2\sqrt{b/q}+(b+4F+20)2^{-2m}+F3^{-2m}<2^{-m}.
$$

Here $b=1$, $m=2^{82}$ and $F<14.1$. Thus each such step multiplies the representative by at least $2^m$.

Continue while $x\notin T$ and $d\ge2m$. At fixed $t$ at most $V$ steps start below the small threshold and at most $4m$ can follow it. If still outside $T$, choose an actual $y$ attaining $d<2m$ and move to the maximum for its new pair. This need not be an edge. The move increases $t$ strictly along a divisibility chain and adds less than $2m$ to the valuation. At most $C$ different $t$ occur before reaching $T$. Thus the total valuation increase lies between zero and $C(V+6m)\le8CV$, as asserted.

## Reproducing the constants

Run the following in the code directory. The first Node.js program checks the chain bounds with reduced integer fractions. The second uses a separate prime sieve, directed rounding at scale $10^{18}$ and a slightly larger final chain bound of 2770943616827516. Both allow $C=2^{52}$. The Python program verifies the height inequality and the endpoint of the logarithm estimate. These checks operate on the proof constants only.

```
node sharp-chain.cjs
node sharp-chain-check.cjs
python -B flat-comparison.py
```
