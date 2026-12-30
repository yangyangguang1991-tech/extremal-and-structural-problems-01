# Two integer searches for a missing doubling successor

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A344

**Result.** For a reciprocal sine system with a missing doubling successor we prove the strict inequality $q<(7/4)^n$. The main purpose is to give the two finite searches including their common analytical estimates. The classification of the positive representatives and the application to coverings are in [companion note PC-ESP-01-A343](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A343/paper.md).

## Notation

Use $|u|_q$ for the least absolute residue, taken nonnegative. Let $X$ consist of $n\ge3$ distinct units modulo $q$ up to sign, represented in $(0,q/2)$, so $q\ge7$. Division inside residue signs uses a modular inverse. Assume

$$
 S_x=\sum_{y\in X\setminus\{x\}}w_q(|y/x|_q)\ge1,\qquad
 w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)} .
$$

This system is motivated by [Graham and O'Bryant, Lemma 4.5 and Conjecture 5.2](https://arxiv.org/pdf/math/0407306#page=19). The authors use Fourier analysis to obtain the row inequalities. In their acknowledgments, they credit Greg Martin with the main idea of Lemma 4.5. The present arguments concern specified variants of the row problem. An admissible row system alone does not supply phases for a covering.

For $1\le r\le q/2$ we use

$$
 w_q(r)\le\frac{3q^2}{r(3q^2-5r^2)}\le\frac1r+\frac{3r}{q^2}\le\frac1r+\frac3{2q}.
$$

Indeed $\sin t\ge t-t^3/6$, $\pi^2<10$ and $(1+3v)(1-5v/3)\ge1$ for $0\le v\le1/4$. Scaling all vertices by a unit preserves the inequalities.

## A Fibonacci estimate

Suppose $|2x|_q\notin X$ for some $x$. Scale this vertex to one and sort the representatives as $1=x_1<x_2<\cdots<x_n<q/2$. Thus $x_i\ge i+1$ for $i\ge2$. Let $H_i$ be the harmonic numbers with $H_0=0$, and set $F_1=F_2=1$, $F_{j+2}=F_{j+1}+F_j$. We prove

$$
 q\le(2H_{n-1}+7)F_{n+1}.
$$

In row $x=x_i$ write $r=|y/x|_q$, $rx=kq\pm y$. Multiplying by $q/x$, the contribution is at most $q/(rx)+3/(2x)$. The first term is at most $q/y$ and is equal to it if $x\mid y$. If $x\nmid y$ then $k\ge1$ and the term is below two. For $y<x$ the sum of the first terms is at most $2H_{i-1}$. Indeed for fixed $k\ge1$ the integer $r$ must be on one side or the other of $kq/x$ at distance less than one. Each side gives at most one $r$ and at most one $y$. Interlacing the corresponding bounds $1/k$ and $1/(k-1/2)$ gives $2/j$ for $j\ge1$.

Choose $E\ge2H_{n-1}+7$, $v_i=q/x_i+3/2$, and $T_i=E+\sum_{j=i}^n v_j$, with $T_{n+1}=T_{n+2}=E$. The key estimate is

$$
 v_i\le T_{i+2},\qquad 2\le i\le n .
$$

Prove it in increasing index order. At $i=n$ use the earlier-point bound and $3(n-1)/(2x_n)+3/2\le3$. Otherwise write $x=x_i$ and $y=x_{i+1}$. If $x\nmid y$, use row $x$ with $2H_{i-1}$ for earlier main terms and two for $y$. Their total error is at most $3i/(2x)\le3/2$, so the claim follows upon adding $3/2$.

If $x\mid y$, then $y\ge2x$. For $i=2$ use $3(v_2-3/2)\le q\le\sum_{j=2}^n v_j$ from row one and $v_3\le v_2$. This gives $v_2\le9/2+\sum_{j\ge4}v_j$. For $i\ge3$ put $b=x_{i-1}$. If $x\ge2b$ we have

$$
 2v_i-3/2\le v_{i-1}\le v_{i+1}+T_{i+2}
$$

by induction. As $v_i-v_{i+1}\ge q/(2x)>2$, this is enough.

When $b<x<2b$, examine row $b$. Its main contribution from $x$ is below two. If $b\nmid y$ the same holds for $y$ and $q/x\le q/b$. If $b\mid y$, subtract its contribution $q/y$ from $q/b$. The difference is at least $q/x$ since $y/b>y/x$ are integers. In both cases

$$
 v_i\le2H_{i-2}+4+3i/(2b)+3/2+\sum_{j\ge i+2}v_j\le T_{i+2}.
$$

Thus $T_i\le T_{i+1}+T_{i+2}$ for $i\ge2$ through $n$. Backward induction and row one yield $T_i\le E F_{n-i+3}$ for $2\le i\le n+1$ and $q\le T_2$. In particular

$$
 q\le E F_{n+1},\qquad \sum_{j=n-\ell+1}^n v_j\le E F_{\ell+2}\quad(1\le\ell<n).
$$

At $n=31$, $2H_{30}+7<15$ and $15F_{32}<(7/4)^{31}$ by integer comparison. Thereafter $F_{n+2}/F_{n+1}\le5/3$ since $[3/2,5/3]$ is stable under $t\mapsto1+1/t$. The coefficient grows by a factor at most $1+2/(7n)$. Their product is below $7/4$. Hence a missing double forces $q<(7/4)^n$ for $n\ge31$.

## The finite range

We exclude the same configuration for $3\le n\le30$ at $q>(7/4)^n$. Here $E=15$ is valid. The threshold is never integral. For $3\le n\le10$ start at $q=\lfloor7^n/4^n\rfloor+1$ and end at $15F_{n+1}$. Start with one, forbid two and choose the row with the smallest current sum of upper weights. Use the nonincreasing majorant

$$
 H(r)=\min_{1\le s\le r}\left\lceil10^7\frac{3q^2}{s(3q^2-5s^2)}\right\rceil .
$$

It bounds the scaled weight since the true weight decreases. Order new points by increasing unit ratio in that row. Each completion has a first new point in this order. Branch on it, keeping earlier choices forbidden for later siblings and restoring the marks on return. If the current ratio and the next $\ell-1$ ratios cannot fill the deficit with $\ell$ places left, no later choice can. Including banned points in this upper estimate is harmless.

The only surviving record is $n=4$, $q=11$, $X=\{1,3,4,5\}$. Its first row fails the following test.

For fixed $q$ a sharper bound used in the search is

$$
 w_q(r)\le\frac1{r(1-z/6+z^2/130)},\qquad z=10r^2/q^2.
$$

With $t=\pi r/q$, the alternating series bounds $\sin t/t$ below by $1-t^2/6+t^4(1/120-t^2/5040)$. The last coefficient is at least $1/130$ for $t^2\le z\le5/2$. The polynomial $1-u/6+u^2/130$ is decreasing there. Use $\sin(\pi/q)\le\pi/q$. Round the rational bound up at scale $10^7$ with integer division and take prefix minima in order of increasing ratio. This is safe since the true weights decrease.

At eleven, summing this bound over $3,4,5$ gives less than $0.985$. A second enumeration for sizes three through eight uses this sharper bound and increasing combinations starting at three. It prunes by the first row only, testing the other rows on completion. At size eight it visits 80893065 nodes. No list survives.

## Bounds uniform in the unknown modulus

Fix an integer $D\le q$. During the search only already selected representatives are constrained to be below $D/2$. Ordinary multiples $y=jx$ contribute at most $1/j+3j/D^2$ and also at most $1/j+C$ with $C=3/(2D)$. For a selected nonmultiple, $rx=kq\pm y$ with $k\ge1$, and $g=\gcd(x,y)$ divides $k$ since $x$ is a unit. Thus

$$
 w_q(r)\le \frac{x}{gD-y}+C\le\frac{x}{g(D-y)}+C .
$$

The first program uses the smaller expression capped at $1/2+6/D^2$ and the second uses the larger one. Any unselected nonmultiple has $rx\ge q-y>q/2$ and contributes at most $B_x=2x/D+C$. For the final $t$ points in increasing order the Fibonacci estimate bounds their total row contribution by $15x F_{t+2}/D$ for $t>0$, and zero for $t=0$. Indeed each scaled contribution is at most its corresponding $v_j$.

Let $s_x$ be one minus the upper bound for already chosen terms and let $\ell$ places remain, each with value at least $Y$ above the selected prefix. For the first $h$ of these places use

$$
 \sum_{i=0}^{h-1}\max(B_x,1/(j+i)+C),\qquad j=\lceil Y/x\rceil .
$$

To see this bound, order the multiples by quotient and put nonmultiples last. For the final $\ell-h$ places use the Fibonacci estimate. A deficit exceeding the combined bound rules out this $Y$ and all larger values. Try all splits. If a tested window already contains every possible next point, enumerate them in increasing order, or in the second version use bisection for the last possible point and visit the choices in reverse. Otherwise freeze the lower limit and switch to the next rule. Window widths affect only the switching point.

## Forced multiples after the prefix

Now ignore the relative order of new representatives. Whenever $s_x>\ell B_x$ with $\ell>0$, a contribution of at least $s_x/\ell$ is needed. It must come from a multiple, and the least added multiplier satisfies

$$
 j(s_x-\ell C)\le\ell,\qquad jx<D/2 .
$$

Thus even if a completion contains points beyond $D/2$ it can be explored starting with a smaller multiple. Mark previously tried least multiples at this level. Bound the best possible further contribution by summing the first available values $\max(B_x,1/j+C)$ in increasing quotient order. The alternate program recomputes all deficits and branches on inclusion or exclusion of a single least possible multiple. It may use a different row after the exclusion.

With no remaining places a positive deficit proves failure. In the absence of any forced step or contradiction the program stops with an unresolved case, even at full size. It also stops if a selected point violates the range condition. Neither event occurs.

$$
\begin{array}{l|c|c|r|r}
\text{search}&n&D&\text{scale}&\text{visits}\\\hline
\text{prefix}&11\text{ to }30&\lfloor(7/4)^n\rfloor+1&10^8&449793\\
\text{binary}&9\text{ to }30&\lfloor(7/4)^n\rfloor&10^7&696988
\end{array}
$$

The second count splits into 169848 prefix visits and 527140 further steps. The two searches share the Fibonacci argument. Integer powers and fixed-modulus fractions use arbitrary precision. The other ceilings are checked by verifying exact integer products on either side of the quotient. For example $15\cdot10^8 F_{32}<2^{53}$. No floating point sine evaluation determines an exclusion.

## Reproduction

Run these commands in the code directory and compare parsed JSON with the supplied outputs.

```
node 168-small.cjs
node 168-prefix.cjs
node 168-audit.cjs
node 168-orbits.cjs
```

The first three programs prove the finite exclusion subject to the branching argument. The last checks the separate orbit calculation for $3\le n\le17$ by considering divisors of $2^n\pm1$ above the threshold and enumerating 15863 full cycles of length $n$. With the numerator sum bound alone both moduli permit two choices of positive representatives at each size. For the plus modulus the ordinary powers sum to $q-2$, and switching the largest adds one. The sine bound excludes both choices at that modulus.
