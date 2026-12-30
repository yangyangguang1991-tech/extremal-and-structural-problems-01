# Removing prime factors successively and tracking the 3-adic valuation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A360

**Abstract.** We bound the number of possible prime factors left after removing powers of two and three from the least representatives in a reciprocal sine system. The residual factors lie near a finite set in the divisibility order. The valuations at three require a separate estimate. All constants are explicit. The comparison with cancellation in [companion note PC-ESP-01-A361](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A361/paper.md) uses these estimates along paths of ordinary integer multiples.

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

## The parameters and the three estimates

Let $b\ge1$ be integral and $\sum A\le bq$. All logs with subscript 2 are to base two. Put

$$
 \begin{aligned}
 \ell&=1+\lfloor\log_2 b\rfloor,\quad K=2^{16}b^2,\quad h=2^{16}b\ell,\quad
 P=2^{24}b^4,\quad R=2^h,\\
 D&=(2hK)^{512\ell},\quad C=K(D+1),\quad U=\log_2 q,\quad
 T=\{x\in A:x\ge bq/K\}.
 \end{aligned}
$$

Suppose $m\ge K$ is an integer, $U\ge m^2$, $V=U/m$ and $\min S_x\ge1-2^{-2m}$. We prove the following.

1. For $L=600b+14$ the reciprocal sum in each row restricted to $2\le r_{xy}\le R$ is at least $1-2^{-L-3}$. Any vertex outside $T$ can reach $T$ by ordinary transitions in this range.
2. Every $t\in\rho_3(A)$ divides some $\rho_3(z)$ with $z\in T$ and quotient at most $2^D$. Every strictly increasing divisibility chain in $\rho_3(A)$ has length at most $C$.
3. Every $v_3(x)$ belongs to $[v_3(z)-8CV,v_3(z)]$ for some $z\in T$.

Since $|T|\le K$, these give at most $K2^D$ remaining parts and $9KCV$ values of $v_3$. At row threshold one, take $m=\lfloor\sqrt U\rfloor$ when permitted. Counting also the $1+\lfloor U\rfloor$ possible exponents of two gives $|A|=O_b((\log q)^{3/2})$.

## An elementary product estimate

We use $E_1(P)\le e(1+4\log P)$ for integers $P\ge2$. Indeed $\lfloor P/p\rfloor\ge P/(2p)$ implies $\sum_{p\le P}(\log p)/p\le2\log(P!)/P\le2\log P$. Consequently $\sum_{p\le P}(\log p)/(p-1)\le4\log P$. This bounds the magnitude of the logarithmic derivative of $\prod_{p\le P}(1-p^{-t})^{-1}$ on $t\ge1$. Integrate to $1+1/(4\log P)$ and use $\zeta(1+u)\le1+1/u$.

## A uniform starting value

For integer $b\ge1$ and $\min H_x\ge0.95$ we have $F<512b$. Otherwise take $P=\lceil F^3\rceil$, $K_0=\lceil32bF\rceil$. The preceding estimate gives

$$
 E_1(P)\le 4+40\log F<F/2,\qquad K_0/P\le33/(512F).
$$

Use $P\le2F^3$, $e<11/4$, $\log2<0.7$ and check the decreasing ratio at 512. At most $K_0$ classes would give $F\le E_1(P)(1+K_0/P)<F$. With more classes the specified maximum has $\alpha<1/(32F)$. At price $1/(16b)$ its row is bounded by $33/1024+1/16+(1+80/512)/8<0.95$, a contradiction.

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

## First reduction and a fixed cutoff

We have $H_x\ge1-2^{-2m}-2\sqrt{b/q}>0.95$. By the starting estimate $F<512b$. For $x\notin T$ price $1/(16b)$ gives

$$
 N_x<1/16+4(512+80)/2^{16}<1/10.
$$

Also $\log_2 P\le24\ell$ and $E_1(P)\le192\ell\le192b$. If a residual part at $P$ does not occur in $T$, take the largest such representative $x$. Every ordinary strict multiple has its residual part represented in $T$, with quotient greater than $P$. Thus $H_x<1/10+KE_1(P)/P\le1/10+3/(4b)$, impossible. So $|\rho_P(A)|\le K$.

Take $\sigma=1-1/(64\ell)$. Then $p^{1-\sigma}\le\sqrt2$ up to $P$, so $-\log(1-p^{-\sigma})\le p^{-\sigma}/(1-p^{-\sigma})\le5/p$. Consequently the product of $(1-p^{-\sigma})^{-1}$ is at most $E_1(P)^5$. The bound on residual parts implies $\sum_{l:\,la\in A}l^{-\sigma}\le KE_1(P)^5$ for every positive integer $a$. Using the fraction count at $B=b$ yields

$$
 \sum_{r_{xy}>R}1/r_{xy}
 \le R^{\sigma-1}\frac{b+9}{1-2^{1/2-\sigma}}KE_1(P)^5
 \le 2^{-1024b}\,64bK(192b)^5<2^{-L-6}.
$$

For the last comparison bound the prefactor by $2^{62}b^8$ and use $\log_2 b\le b$. Together with the error in $H_x$ this proves the first estimate. Outside $T$ at least one retained transition is ordinary, and following such transitions strictly increases the integer until reaching $T$.

## Removing the primes above three in groups

Partition the consecutive primes from five to $P$ greedily into maximal blocks for which the increase of $E_1$ is at most $3/4$. The increase at a single prime $p$ equals $E_1(p)/p$ and is at most $3/4$ from five onwards, changing by the factor $p/(p'-1)$ at the next prime. The increases of any adjacent blocks sum to more than $3/4$. Pairing disjoint neighbors and using $E_1(P)-3\le192\ell-3$ gives at most $512\ell$ blocks.

Process these in decreasing order. At a block $(a,c]$, suppose each $\rho_c$ value divides a value at a vertex of $T$ with quotient at most $2^{D_0}$. This holds initially with $D_0=0$. A strict divisibility chain at $c$ has length at most $K(D_0+1)$, since successive quotients belonging to the same final vertex decrease at least by halves.

For a given $\rho_a$ value take its largest representative $x$. Stop if it belongs to $T$. Otherwise ordinary strict multiples preserving $\rho_c$ must use a prime above $a$ by maximality and none above $c$. Their reciprocal contribution is at most $E_1(c)-E_1(a)\le3/4$. The bounds on $N_x$ and the truncated row give a retained ordinary transition increasing $\rho_c$ strictly by divisibility. Go to the largest representative in the new $\rho_a$ class. This preserves the updated $\rho_c$ and the multiplier on $\rho_a$ is at most $R$. The process reaches $T$ within $K(D_0+1)$ steps, so $hK(D_0+1)$ is a new logarithmic quotient bound. At each block the bound plus one increases by at most a factor $2hK$. This proves the second assertion, including the chain bound at three.

## The borderline prime three

For each occurring pair $(t,j)=(\rho_3(x),v_3(x))$ let $x_j$ be its largest representative, with $t$ implicit. Set $x=x_j$. Let $d$ be the least $v_3(y)-j$ among $y\in A$ for which $\rho_3(y)$ is a proper multiple of $t$ and $v_3(y)\ge j$, or infinity if there is no such $y$.

Ordinary strict multiples remaining at $t$ have labels $3^i2^l$ with $i\ge1$, $l\ge0$, by maximality. The reciprocal sum of all these possible labels is exactly one. Let $\Delta$ be the missing mass. Every ordinary transition changing $t$ has label divisible by $3^d$, so its class of transitions contributes at most $F3^{-d}$ by using $a=3^dx$ in the definition of $F$, or zero if $d=\infty$. Therefore

$$
 \Delta\le1-H_x+N_x+F3^{-d}.
$$

If $x_{j+1}$ is absent or below $3x$, then $\Delta\ge2/3$. Otherwise let $l_0$ be the first integer $l\ge0$ with $3\cdot2^lx>x_{j+1}$. The missing tail at $i=1$ gives $\Delta\ge2/(3\cdot2^{l_0})\ge x/x_{j+1}$.

For $x\notin T$ and $d\ge2m$ the bounds above give $\Delta<2/3$. Hence we can advance to $x_{j+1}\ge3x$. If $\alpha\le2^{-4m}$, take price $2^{-2m}$ in the first estimate for $N_x$. Then

$$
 \Delta\le2^{-2m}+2\sqrt{b/q}+(b+4F+20)2^{-2m}+F3^{-2m}<2^{-m}.
$$

Here $F<512b$ and $m\ge2^{16}b^2$ suffice. Thus each such step multiplies the representative by at least $2^m$.

Continue while $x\notin T$ and $d\ge2m$. At fixed $t$ at most $V$ steps start below the small threshold and at most $4m$ can follow it. If still outside $T$, choose an actual $y$ attaining $d<2m$ and move to the maximum for its new pair. This need not be an edge. The move increases $t$ strictly along a divisibility chain and adds less than $2m$ to the valuation. At most $C$ different $t$ occur before reaching $T$. Thus the total valuation increase lies between zero and $C(V+6m)\le8CV$, as asserted.

## Arithmetic check

In the code directory run **python -B flat-comparison.py**. It checks the numerical inequalities used for the path comparison, the exponent bound after replacing $14+2\ell$ by $16\ell^2$ and ten illustrative choices of $b$. The universal argument is the chain of inequalities in the text. The last lines also check the smaller parameters for the unit budget of [companion note PC-ESP-01-A370](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A370/paper.md). The arithmetic does not test an enumeration of sets at these large moduli.
