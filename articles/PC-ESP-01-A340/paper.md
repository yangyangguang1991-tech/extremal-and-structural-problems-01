# Sharp exponential growth for reciprocal sine rows with a missing double

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A340

**Abstract.** Let $M(n)$ be the largest modulus for a system of $n$ rows as below in which at least one vertex has no doubling successor. Put $M(n)=0$ when no such system exists. We prove, with $\rho=4^{1/3}$,

$$
 M(n)<\min\{4H_{n-1}+15,42\}\rho^{n-2}\quad(n\ge3),\qquad
 M(n)\ge4^{\lfloor n/3\rfloor}+1\quad(n\ge9).
$$

In particular $M(n)=\Theta(4^{n/3})$ and $M(n)^{1/n}\to\rho$. We impose no upper bound on the sum of representatives. The leading multiplicative constant is undetermined.

## The row problem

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

The successor of $x$ is $|2x|_q$ if this belongs to $X$. See [companion note PC-ESP-01-A343](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A343/paper.md) for the related problem with a bound on the sum of representatives.

## Contributions from earlier points

Normalize a point without a successor to one. The sorted representatives satisfy $1=x_1<x_2<\cdots<x_n<q/2$ and $x_i\ge i+1$ for $i\ge2$. Write $r=|y/x|_q$ in row $x$ and put $rx=mq\pm y$ with $m\ge0$. After multiplication by $q/x$ the row contributions are at most

$$
 q/(rx)+3/(2x).
$$

The first term is at most $q/y$, with equality for ordinary divisibility $x\mid y$. Otherwise $m\ge1$ and it is less than two.

Let $D$ be the maximum number of points in an interval $[u,2u)$ with $u>0$. The sum of the first terms from all $y<x$ is at most

$$
 B=\min\{2H_{n-1},\,11+40D/127\},\qquad H_t=\sum_{j=1}^t1/j .
$$

Indeed, for each $m\ge1$ there is at most one $r$ on either side of $mq/x$ within distance strictly less than one, and each determines $y$. The bounds are $1/(m-1/2)$ and $1/m$. Merging these lists gives $2/j$ for $j\ge1$.

For the second estimate use $2H_{126}<11$ at $m<64$. In $K\le m<2K$ with $K=2^j$, $j\ge6$, at most $(j+2)D$ earlier points lie in $[x/(4K),x)$. For two of the remaining pairs $(m_1,y_1),(m_2,y_2)$ elimination of $q$ shows that $x$ divides one of $m_1y_2\pm m_2y_1$. The sum of the magnitudes is strictly below $x$, forcing $m_1y_2=m_2y_1$. All these smaller points are proportional to their multipliers and therefore lie within a factor strictly less than two. This adds at most $D$ points. Each term in the block is bounded by $(128/127)2^{-j}$. Summation uses

$$
 (128/127)\sum_{j\ge6}(j+3)2^{-j}=40/127 .
$$

**Refinement for small density.** When $D\le9$ we can also take the minimum with $27/2$. For $j=6,7$ the block starts with index $a_j+1$ in the list $2/i$, where $a_j=2^{j+1}-2$. Use its first $(j+3)D$ terms as an upper bound. For $j\ge8$ the multiplier $128/127$ can be replaced by $512/511$. The resulting bound is at most

$$
 2H_{126}+2\sum_{j=6}^7(H_{a_j+9(j+3)}-H_{a_j})
              +\frac{512}{511}\frac{24}{256}\,9 < 13.276.
$$

Here and below $B$ incorporates this refinement when applicable.

## An estimate skipping the nearest point

Put $a_i=q/x_i$, $v_i=a_i+3/2$, $E=B+15/2$ and $T_i=E+\sum_{j=i}^n v_j$, extending the empty sum through $i=n+2$. Row one gives $q\le\sum_{j=2}^nv_j<T_2$. We prove by forward induction

$$
 a_i\le T_{i+2}-2\qquad(2\le i\le n).
$$

If $i=n$ or $x_i\nmid x_{i+1}$, row $i$ gives at most $B+2$ from the earlier main terms and the possible next one. Their errors total at most $3i/(2x_i)\le3/2$. Use $v_j$ for all remaining terms.

Now let $x=x_i$ divide $y=x_{i+1}$, so $y\ge2x$. For $i=2$ the first row gives $3a_2\le q\le a_2+a_3+3+\sum_{j\ge4}v_j$ and $a_3\le a_2$, proving the estimate. For $i\ge3$ with $x\ge2x_{i-1}$, induction gives

$$
 2a_i\le a_{i-1}\le T_{i+1}-2=a_{i+1}+T_{i+2}-1/2 .
$$

Here $a_i-a_{i+1}\ge a_i/2>2$ since $y<q/2$. Otherwise write $b=x_{i-1}$, so $b<x<2b$, and use row $b$. If $b\nmid y$, the main terms of $x,y$ total less than four. If $b\mid y$, then $y/b$ and $y/x$ are distinct integers and $q/b-q/y\ge q/x$. Subtract the main term $q/y$ from both sides. In either case $a_i$ is bounded by $B+4+3/2+\sum_{j\ge i+2}v_j=T_{i+2}-2$, since $3i/(2b)\le3/2$.

## Three consecutive representatives

For $2\le i\le n-2$ write $(x,y,z)=(x_i,x_{i+1},x_{i+2})$. We obtain

$$
\begin{array}{l|l}
 x\mid y&T_i\le(5/2)T_{i+2}\\
 x\nmid y,\ x\nmid z&T_i\le T_{i+1}+T_{i+3}\\
 x\nmid y,\ z=rx,\ r\in\mathbb Z,\ r\ge3&T_i\le4T_{i+3}\\
 x\nmid y,\ z=2x&T_i\le2T_{i+3}+3T_{i+4}.
\end{array}
$$

In the first case $a_{i+1}\le a_i/2$ and the preceding estimate gives $v_i+v_{i+1}\le(3/2)(T_{i+2}-2)+3$. In the second case use row $x$ and bound the earlier terms and the next two by $B+4$ with error at most $3(i+1)/(2x)\le3/2$. Thus $a_i\le T_{i+3}-2$.

In the third case keep the term $a_{i+2}$ in the same row. This gives $a_i\le T_{i+3}-2+a_{i+2}$, with $a_{i+2}\le a_i/3$. Hence $a_i+a_{i+2}\le2(T_{i+3}-2)$ and $a_{i+1}\le T_{i+3}-2$. Add back $9/2$ for the three errors. In the fourth case $a_i=2a_{i+2}$. Apply the previous estimate at $i+1,i+2$ to get

$$
 T_i\le T_{i+3}+3(T_{i+4}-2)+T_{i+3}-2+9/2 .
$$

Write $\rho=4^{1/3}$. We have $T_n\le2E$ and $T_{n-1}\le3E$ when the latter index is at least two. At $i=n-2\ge2$ the four bounds give at most $5E,4E,4E,5E$ respectively. Using $5/2<\rho^2$, $\rho^2+1<4$, $\rho^3=4$ and $2\rho+3<\rho^4$, backward induction gives

$$
 T_i\le2E\rho^{n-i}\quad(2\le i\le n+1).
$$

This includes $T_{n+1}=E$ and needs only the terminal estimates at $n=3$. In particular $q<(4H_{n-1}+15)\rho^{n-2}$. For $D\le9$ the refinement gives $2E\le42$.

## Dense intervals

If $D\ge10$ take a maximizing interval with points indexed by $s$ through $s+D-1$. Necessarily $s\ge2$. Every $v_i$ in it is at most twice the last, which is below $T_{s+D}$ by the estimate skipping the nearest point. Thus

$$
 T_s\le(1+2D)T_{s+D}\le2E(1+2D)\rho^{n-s-D}.
$$

At $i=s,\ldots,s+3$ this gives $T_i\le2E(1+2D)\rho^{3-D}\rho^{n-i}$. The recurrences reach at most four indices ahead, so the same bound propagates to $i=2$. Finally

$$
 (18.5+40D/127)(1+2D)\rho^{3-D}<21.
$$

At ten use $\rho^7=16\rho>24$. Thereafter the ratio of consecutive products of the first two factors is at most $(11/10)(23/21)<3/2<\rho$. This proves $q<42\rho^{n-2}$.

## Matching exponential rate

Let $n=3l+h$, $l\ge3$, $0\le h\le2$, $q=4^l+1$. Take the following union in unit classes up to sign.

$$
 A=\{4^i:0\le i<l\},\quad B'=\{3\cdot2^j:0\le j<2l\},\quad
 C=\{2\cdot4^i:0\le i<h\}.
$$

Since $q$ is odd and $q\equiv2\bmod3$, all are units. The order of two up to sign is exactly $2l$, since all preceding powers are at most $(q-1)/2$ and the last power is $-1$ modulo $q$. None of those representatives equals three, so the three sets are disjoint. At least one element of $A$ lacks a double.

For any positive $r$ not divisible by $q$ we have $w_q(|r|_q)\ge1/r$ by the sine multiple inequality. The weight is also at least $3/q$ by concavity on $[0,\pi/6]$. For $x\in A$, division by $x$ permutes $A$ and $B'$. Their contributions excluding the diagonal are at least

$$
 \sum_{i=1}^{l-1}4^{-i}+\tfrac13\sum_{j=0}^{2l-1}2^{-j}=1-2/(q-1).
$$

Replace the last lower bound $2/(3(q-1))$ by $3/q$. The gain exceeds $2/(q-1)$ because $q>9$. For $x\in B'$ the internal sum is at least $1-2/(q-1)$, and a single point of $A$ adds at least $3/q$. For $x\in C$ the ratios from $A$ are the odd powers of two and those from $B'$ again give $B'$. Their sum is at least

$$
 \tfrac12\sum_{i=0}^{l-1}4^{-i}+\tfrac13\sum_{j=0}^{2l-1}2^{-j}
 =\tfrac43(1-4^{-l})>1.
$$

Thus a missing edge is compatible with the asserted exponential rate. The construction contains a full doubling orbit in $B'$. The same lower bound for systems without any full orbit would require a different construction.

## Reproduction

Run both commands from the code directory.

```
node 171-sharp.cjs
python -B chain-constants.py
```

The first program uses downward rounding at 192 binary digits on 11592 rows of 144 examples, from nine to 152 vertices. It checks the coarser coefficient 44. The second program checks the harmonic estimates and the improved coefficient 42 by rational arithmetic. Its path constants concern [companion note PC-ESP-01-A338](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A338/paper.md). The proof of the growth rate uses no extrapolation from these examples.
