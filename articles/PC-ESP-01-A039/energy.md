# A sharp estimate for binary sums on initial intervals

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · ESP-01 · PC-ESP-01-A039

**Abstract.** For three independent uniform labels in initial binary intervals with lengths $a,b,m$, where $1\le a,b\le m$, consider the probability that their bitwise exclusive or is below $m$. For fixed $m$ the minimum is attained at $a=b=m$. We enclose the infimum over all lengths in a rational interval of width $10^{-29}$. The proof uses additive energy and a certificate with 50 terminal intervals. No finite triple attains this infimum. We give an explicit gap in terms of the odd part of the longest interval.

## 1. The minimizing lengths

Let $J_s=\{0,\ldots,s-1\}$. View the nonnegative integers as a binary vector space with addition $\oplus$. Define
$$
 I_{a,b}(v)=\#\{x\in J_a:x\oplus v\in J_b\},
 \qquad I_m=I_{m,m},\qquad E(m)=\sum_v I_m(v)^2 .
$$
All sums can be taken in any large enough finite binary space. If $X,Y,Z$ are independent and uniform on $J_a,J_b,J_m$, respectively, write $T(a,b,m)=\Pr(X\oplus Y\oplus Z<m)$. We will prove
$$
 \inf_{a,b,m} T(a,b,m)=\inf_{m\ge1}\frac{E(m)}{m^3}=\gamma,\qquad
 \frac{N}{10^{29}}<\gamma<\frac{N+1}{10^{29}},
$$
where the first infimum is subject to $1\le a,b\le m$ and $N=70921849584750325396358981347$.

First, $I_{a,b}(v)$ is nonincreasing in the usual integer order. To compare $v<v'$ let $h$ be the highest power of two on which their bits differ. Partition into blocks of length $2h$. Both shifts send a given block to the same block, where the source and target intervals cut out initial pieces of lengths $A,B$. Within the block, $v$ preserves halves and $v'$ interchanges them.

If both pieces have length at most $h$, the second overlap vanishes. If just one has length at most $h$, the first overlap is the entire smaller length. If both have length at least $h$, the first overlap is at least $h+\max(0,A+B-3h)$, whereas the second is exactly $A+B-2h$. In each case the first overlap dominates regardless of the lower bits. Sum over the blocks.

The function $I_m$ is therefore a nonnegative linear combination of indicators of initial intervals, by taking successive differences. For fixed $b$ it follows that $x\mapsto\sum_{y<b} I_m(x\oplus y)$ is nonincreasing, since each summand after this decomposition gives a multiple of some $I_{b,s}(x)$. Averaging over $x<a$ decreases weakly with $a$. Interchanging the two inputs proves the corresponding assertion for $b$. Consequently
$$
 T(a,b,m)=\frac{\sum_{x<a,\,y<b}I_m(x\oplus y)}{abm}
 \ge T(m,m,m)=\frac{E(m)}{m^3}.
$$

## 2. A dyadic recursion

For a power of two $q$ and $0\le r\le q$, the interval of length $q+r$ consists of a complete lower block and an upper block of length $r$. A lower shift $v<q$ gives overlap $q+I_r(v)$. An upper shift $q\le v<2q$ gives $2r$. Since $\sum_v I_r(v)=r^2$ this proves
$$
 E(q+r)=q^3+6qr^2+E(r),\qquad E(0)=0 .
$$
The convention at $r=q$ agrees with $E(2q)=(2q)^3$. More generally $E(2m)=8E(m)$ because three binary low bits can be chosen freely in the equation defining the fourth label. Extend $E$ to nonnegative dyadic rationals by $E(k/2^j)=8^{-j}E(k)$. The identities persist by clearing denominators. It suffices to work on $[1,2]$ at dyadic arguments.

A simple estimate already gives $E(m)\ge7m^3/10$ for all positive integers. Use induction on the remainder $r<q$ in the recursion. With $s=r/q$, the required difference after multiplication by $10/q^3$ is bounded below by $3-21s+39s^2$. This quadratic has negative discriminant and positive leading coefficient.

For high precision consider the cells described by integers $m,A,B,C$ with
$$
 E(m+t)=A+Bt+Ct^2+E(t),\qquad 0\le t\le1,\quad t\text{ dyadic}.
$$
The initial cell is $(1,1,0,6)$. Substituting $t/2$ and $(1+t)/2$ into the parent identity, and multiplying by eight, gives the two children
$$
 \begin{aligned}
 &(2m,\ 8A,\ 4B,\ 2C),\\
 &(2m+1,\ 8A+4B+2C+1,\ 4B+4C,\ 2C+6).
 \end{aligned}
$$
The second identity uses $E(1+t)=1+6t^2+E(t)$. The children represent the closed halves of the parent after scaling. The energy divided by the cube of the argument is unchanged. Neither the recurrence nor the coverage argument requires a continuity assumption.

## 3. The rational enclosure

Set $D=10^{29}$. In each cell compute the four integer coefficients of the following cubic.
$$
 g(t)=D(A+Bt+Ct^2)-N(m+t)^3=u+vt+wt^2+zt^3 .
$$
Dropping the nonnegative term $D E(t)$ gives a lower bound. Accept the entire cell if
$$
 3u>0,\qquad 3u+v>0,\qquad 3u+2v+w>0,\qquad 3(u+v+w+z)>0.
$$
These numbers are the coefficients of $3g$ in the Bernstein basis of degree three. The basis is nonnegative on $[0,1]$ and sums to one. Strict positivity of all four numbers proves a uniform positive margin in the cell. Split every other cell by Section 2. With the displayed $N$, the integer recursion visits 99 cells and accepts 50 terminal cells with maximum depth 47. Taking the least of the finitely many positive margins after division by $D(m+1)^3$ gives the strict lower bound on the infimum.

For the other direction the integer witness $m_0=180660490005489$ has
$$
 E(m_0)=4181861109133476110662458205267882478428065.
$$
The integer comparison $D E(m_0)<(N+1)m_0^3$ supplies the strict upper bound. The two rational bounds differ by $10^{-29}$.

**Reproduction.** Run **python -I -B energy.py** with Python 3. The first check implements the four coefficient tests. The second reconstructs the coefficients directly. For each set bit $q$ of $m$, let $r$ be the part of $m$ below that bit. The contribution to $(A,B,C)$ is $(q^3+6qr^2,12qr,6q)$ by applying the recursion to $r+t$. Since $z=-N<0$, the quadratic $u+vt+(w+z)t^2$ is below the cubic throughout the interval. Its minimum is at an endpoint unless the quadratic is strictly convex with a strictly interior vertex. In that case positivity is equivalent to $4(w+z)u>v^2$. This second test visits 69 cells with a different subdivision criterion. Direct counts through $m=40$ check the minimizing-length argument on 22,140 triples.

## 4. A strict gap at every finite length

No finite triple attains $\gamma$. In fact, if $s$ is the odd part of $m$, then

$$
T(a,b,m)\ \ge\ \frac{E(m)}{m^3}\ >\ \gamma+\frac{7}{250s^4}.
$$

Write $F(n)=E(n)/n^3$. By doubling, $F(m)=F(s)$. We construct a strictly better length from the odd integer $s$. Let $U(v)$ count triples from $J_s$ with exclusive or $v$, so $U(v)=\sum_{x<s} I_s(x\oplus v)$. Put $u=U(s-1)$ and $w=U(s)$. Since $s-1$ and $s$ differ only in the last bit, the sums over the complete pairs in $J_s$ agree. The last label gives

$$
u-w=I_s(0)-I_s(1)=1.
$$

Take the least power of two $q\ge4s$ and put $M=qs$. The analogous triple counts on $J_M$ at $M-1$ and $M$ are $q^2u$ and $q^2w$. The high labels determine the old triple and two low labels are free. Counting the ordered quadruples affected by adding or deleting one label gives

$$
\begin{aligned}
 E(M+1)&=E(M)+4q^2 w+6M+1,\\
 E(M-1)&=E(M)-4q^2 u+6M-3.
\end{aligned}
$$

For addition the new label occurs once, twice or four times. For deletion the four possible marked positions count quadruples with two marked labels twice and the constant quadruple four times. Subtracting the excess $6(M-1)+3$ from the marked count gives the second formula.

Set $c=3E(s)/s$. Since $(4u-c)+(c-4w)=4$, one summand is at least two. Choose $n=M-1$ in the first case and $n=M+1$ in the second, breaking a tie either way. Using $E(M)=q^3E(s)$ and expanding $n^3$ yields

$$
 F(s)n^3-E(n)\ \ge\ 2q^2-6M-1\ \ge\ 7q^2/16 .
$$

Indeed $F(s)(M\pm1)^3=E(M)\pm cq^2+(3M\pm1)F(s)$, where $0<F(s)\le1$ follows by choosing the first three labels freely. Also $M\le q^2/4$ and $q\ge4$. Since $n\le5M/4$ and $q<8s$,

$$
 F(s)-F(n)\ \ge\ \frac{28}{125qs^3}\ >\ \frac{7}{250s^4}.
$$

The definition of $\gamma$ gives $F(n)\ge\gamma$. This proves the claimed gap and shows that the odd part of $m$ tends to infinity along every minimizing sequence.

**Context.** This sharpens the auxiliary estimate in [A039](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A039/paper.md). The affine counting problem arises in work of [Sierant](https://arxiv.org/pdf/2609.13106#page=20) and [Donahue](https://github.com/0thernes/nonlocal-magic-spectral-frontier) on [E27](https://openquantumproblems.com/p/E27). The enclosure concerns a scalar probability. It does not give the optimum of the full eight-rank comparison or settle E27.
