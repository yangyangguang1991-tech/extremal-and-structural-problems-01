# Grouping congruence ratios and a uniform tail estimate

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A353

**Abstract.** Under a bound on the total of the representatives and a positive lower bound on every row, a bounded set of primes accounts for all but a bounded number of distinct residual factors. Every positive inverse moment of the row labels is uniformly bounded. We obtain a sine tail estimate with a power of a logarithm and exhibit a family for which a constant times the inverse cutoff cannot suffice. This supplies the truncation in [companion note PC-ESP-01-A352](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A352/paper.md).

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

## A bound for every positive exponent

Retain the hypothese $\sum A\le Bq$ and $\min S_x\ge\theta>0$, with $B,\theta$ fixed. There are constants $K$ and a positive integer $s$, depending only on $B,\theta$, such that for every $x\in A$ and every real $H\ge1$,
$$
\#\{y\in A:r_{xy}\le H\}\le K(1+\log(2H))^s.
$$
In particular the row sum of $r_{xy}^{-\sigma}$ is uniformly bounded for every $\sigma>0$, including the endpoint $1/2$ of the preceding argument. The sine tail is bounded by
$$
\sum_{r_{xy}>H} w_q(r_{xy})\ll_{B,\theta}\frac{(1+\log(2H))^s}{H}.
$$

To prove this choose an integer $N\ge2$ so that the preceding tail bound with $\sigma=3/4$ is less than $\theta$ at $N$. Each vertex has an outgoing label between 2 and $N$. Let $T_*=\{t\in A:t\ge q/(2N)\}$. There are at most $2BN$ members. If $y<q/(2N)$, following one such edge replaces $y$ by an ordinary integer multiple $ry>y$, since $ry<q/2$. These increases terminate in $T_*$. Consequently every $y\in A$ has a representation $y=t/d$ with $t\in T_*$ and all prime factors of $d$ at most $N$. We also allow $d=1$.

Let $s$ count the primes up to $N$. When $y\ge q/(2H)$ we have $d\le H$, so at most $(1+\log_2 H)^s$ choices per $t$ are possible. For the smaller $y$ with $r_{xy}\le H$, write $r_{xy}x=kq\pm y$. Two such pairs of labels satisfy
$$
q|k_1r_2-k_2r_1|\le y_1r_2+y_2r_1<q.
$$
Hence they all give the same fraction $k/r=h/d_0$ in lowest terms. Set $a=|d_0x-hq|$. Then $y=la$, $r=ld_0$, $l\le H$. For a fixed $t$ we have $lad=t$ with $d$ supported on primes at most $N$. Whenever a solution exists, the part of $l$ supported on larger primes is exactly that of $t/a$. There are again at most $(1+\log_2 H)^s$ choices. This argument applies also to the zero fraction with denominator one. Combining the two counts gives the first bound, with the more explicit right side $4BN(1+\log_2 H)^s$.

Split the labels above $H$ into $(2^jH,2^{j+1}H]$. The geometric sum of $2^{-j}(2+j)^s$ converges, so the bound $w_q(r)<2/r$ yields the asserted tail. With $H=1$, summing $2^{-j\sigma}(2+j)^s$ instead and adding the diagonal gives every positive moment claimed above.

## Why the logarithm cannot simply be discarded

Take an integer $m\ge2$, put $H=2^m$, $n=m+1$, $D=6^n$, $q=D-1$, and use
$$
A=\{|d|_q:d\mid D,\ d>0\}.
$$
Every class is a unit. The class of $D$ already occurs at 1. The cost is at most the sum of the proper divisors,
$$
(2^{n+1}-1)(3^{n+1}-1)/2-D<2q.
$$
Every class has a representative among the proper divisors before taking absolute residues. Multiplying it by either 2 or 3, chosen to stay a divisor of $D$, leads to a different class since neither multiplier is congruent to $\pm1$. The label is the chosen multiplier, so every row has sine sum at least $1/3$.

In the row $x=1$ choose $0\le j\le\lfloor m/2\rfloor$. Then $3^j\le H$, and the least integer $i\ge0$ for which $2^i3^j>H$ satisfies $i\le m+1$. The resulting integers divide $D$, are distinct, and lie in $(H,2H]$ below $q/2$. Thus
$$
\sum_{r_{1y}>H} w_q(r_{1y})\ge\frac{\lfloor m/2\rfloor+1}{2H}.
$$
A uniform bound of the form $C/H$ therefore fails even with $B=2$ and $\theta=1/3$. This example does not determine the least possible power of the logarithm in the upper bound.

The standard-library command **python -B divisor-tail.py** in the article directory tests these examples by integer arithmetic. It verifies the cost, an outgoing label at every vertex and the indicated distinct labels in the first row. The argument above gives the infinite family.
