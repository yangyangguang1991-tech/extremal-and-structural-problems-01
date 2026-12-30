# Weak Schur numbers with unequal numbers of summands

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A093

Let $W(p,q)$ be the least $n$ such that every red and blue coloring of $[n]=\{1,\ldots,n\}$ gives either $p$ distinct red summands with red sum or $q$ distinct blue summands with blue sum. Throughout, $p,q\ge3$. Write $C(i)=i(i-1)/2$, $t_i=C(i+1)$ and

$$
\begin{aligned}
L&=t_p+pb,\\
D_{p,q}(b)&=t_b+(q-b)L+C(q-b)\\
&=q t_p+C(q)+(p-1)b(q-1-p/2-b),\qquad 0\le b<q.
\end{aligned}
$$

Let $N$ be the largest of these numbers in both orientations, interchanging $p,q$ in the second. For a single orientation one may round $(2q-2-p)/4$ to a nearest integer and replace a negative index by zero.

**Proposed theorem.** For all sufficiently large $\max(p,q)$, uniformly over the other parameter, $W(p,q)=N$. We also give an explicit sufficient range,

$$
p\ge2000q^3\quad\Longrightarrow\quad W(p,q)=qt_p+C(q).
$$

The latter bound is deliberately coarse. The proof of the general assertion gives no universal numerical cutoff. The unmodified formula fails in small cases, for example $W(4,3)=39$ whereas $N=33$.

[Ahmed, Boza, Revuelta and Sanz](https://doi.org/10.1016/j.procs.2023.08.261) studied this off-diagonal problem. See their [conference announcement](https://idus.us.es/server/api/core/bitstreams/e7dae811-6f41-4e29-9717-fb95995e2a45/content) and [Revuelta's table on slide 49](https://us.ticmeet.com/assets/archivos/094a99f2-2acc-435d-8458-7a375432b449/Revuelta.pdf#page=49). We separate previously tabulated results from the proposed uniform argument. We do not claim priority for the finite values.

## Lower bounds and consequences

Color $[b+1,L-1]$ red in $[D_{p,q}(b)-1]$ and the remainder blue. Red sums start at $L$. Even taking every low blue point, the smallest possible blue sum is at least $D_{p,q}(b)$. Reversing the colors gives $W(p,q)\ge N$.

Let $u=\max(p,q)$ and $v=\min(p,q)$. If $u\to\infty$ and $u/v\to\alpha<\infty$, the theorem gives

$$
\lim W(p,q)/v^3=
\begin{cases}
\alpha(1+\alpha/2)^2/4,&1\le\alpha\le2,\\
\alpha^2/2,&\alpha\ge2.
\end{cases}
$$

Indeed, maximizing the displayed quadratic in $b$ for $p=u,q=v$ gives these limits. For the reverse orientation the limit is $(\alpha+1/2)^2/4$. The difference on the first interval is $(\alpha^3-1)/16$, and on the second the first orientation wins strictly. If $u/v\to\infty$, the eventual value is $v t_u+C(v)$. The forward maximum occurs at zero. Dividing by $vu^2$, the reverse maximum tends to $1/4$ when $v$ grows and to $(v+1)/(4v)$ for fixed $v$. Both are smaller than $1/2$.

## Three elementary observations

Assume an avoiding coloring up to a target $M$. A red sum of $p$ distinct terms in range must be blue, and conversely for a blue sum of $q$ terms. Suppose two blue sums $H<H'\le M$ differ by a sum of $p-1$ distinct red points. If none of these points equals $H$, then $H$ and $H'$ are red and $H'$ is a red sum. It suffices, but is unnecessary, that $H$ exceed every point used in the difference.

Let $A=\{a_1<\cdots<a_l\}$ be the first $l\ge p+1$ red points, $a=a_l$, $B=[a]\setminus A$, $b=|B|$. Unless $A$ is an arithmetic progression starting no later than its step, some $x,y,z\in A$ with $x\ne y$ satisfy $w=x+y-z\in B$. To prove this, assume no such relation and take a closest pair $r,r+d$. Translation by $d$ preserves membership inside $[a]$ except possibly starting at $r+d$, and translation by $-d$ except at $r$. Both exceptions are on the same maximal chain. A second chain would reach within $d-1$ of both boundaries and leave no place at distance $d$ for the first chain. Thus there is one chain. Its first point is at most $d$ by considering $a_1+a_2-a_3$.

Given the relation, take a red set $F$ of size $p+1$ containing $x,y,z$ and let $Z=\sum F-z$. Then $Z$ is blue when in range, and $Z-w=\sum(F\setminus\{x,y\})$. It therefore suffices to choose $q-1$ common blue points avoiding $w,Z$ and adjoin $w$ or $Z$. We check separately that the smaller sum $H$ does not occur in the difference.

Finally, in an integer interval with at most $h$ nonred points a target $W$ can be represented by $p$ distinct red points if $p\ge\max(8,h+3)$ and $W/p$ is at distance at least $p/2+h+5$ from each endpoint. For odd $p$ reserve a red point within $h+1$ of the mean. With $2g$ points remaining and residual sum $V$, use pairs with sums $J=\lfloor V/g\rfloor$ and $J+1$, taking the latter $V-gJ$ times at the end. Start the left point at $\lfloor(J-1)/2\rfloor$ and decrease after every attempt. The right point increases strictly, and the two sides stay on opposite sides of $J/2$. Each forbidden point blocks at most one attempt. The furthest point is within $g+h+2$ of $J/2$, which is within $1/2+(h+1)/(p-1)$ of the original mean. This proves the assertion. With no holes, sums of any fixed number of distinct points of an interval cover all integers between their extrema, by increasing one coordinate at a time.

## An effective range for unequal parameters

Take $p\ge2000q^3$ and $M=qt_p+C(q)$. We show directly that an avoiding coloring is impossible. If $[n]\subseteq[M]$ contains $r$ red points, then $n\le qr+q^2$. For a blue endpoint take the first $q-2$ blue numbers, of sum $\sigma\le(q-2)r+t_{q-2}$, unless there are fewer than $q-2$ blue points, when the estimate follows from $n<r+q-2$. Among $1\le i<n-\sigma$, the pair $i,n-\sigma-i$ is excluded at most $2r+2(q-2)+1$ times by a red point, a previously used point or the midpoint. A surviving pair gives a blue solution at $n$. This proves the estimate. A terminal run of red points can be deleted and added back.

Consequently $a_i\le qi+q^2$ through $i=p+2$, since already $M>q(p+2)+q^2$. In particular $a_{p+2}\le2qp$. Take $l=p+1$ and put $Y=\sum_{i=1}^p a_i$.

### Many early blue points

Suppose there is a relation $w=x+y-z\in B$ and $b\ge q+1$. Choose $q$ points of $B$ including $w$ whose sum $H$ differs from $z$. There are at least two possible sums. Start with $F=A$. If $H$ belongs to $F\setminus\{x,y,z\}$, replace that point by $a_{p+2}$. Now $H$ does not occur in $F\setminus\{x,y\}$. The new $Z$ exceeds $a$ and satisfies $Z\le Y+2a_{p+2}<M$. Replacing $w$ by $Z$ must give a sum greater than $M$. Since $H\le qa$,

$$
Y>q t_p-(q+2)2qp,\qquad
\sum_{i=1}^p(qi+q^2-a_i)<5q^2p.
$$

Every deficit on the left is nonnegative. Let $h=\lfloor p/(8q)\rfloor\ge p/(9q)$. If $a_p<(q-1/4)p$, the last $h$ deficits each exceed $p/8$, contradicting the bound. Also $[2h]$ must contain at least $q-1$ blue points. Otherwise $a_i\le i+q$ through $h$, and the total deficit is at least $(q-1)h(h+1)/2>5q^2p$. Both strict comparisons follow from $p\ge2000q^3$ and $q\ge3$.

Let $\sigma'$ be the sum of the first $q-1$ blue points. Then $\sigma'\le2h(q-1)\le p/4$. Translating each other blue point of $[a_p]$ by $\sigma'$ gives distinct red points in $[a_p+\sigma']\subseteq[M]$. There are at least $(q-5/4)p-q+1$ translated points and room for at most $p+\sigma'$. This is impossible.

### Few early blue points

For a mixed prefix with the relation and $1\le b\le q$, set $F=A$ and $c_i=\sum A-a_{p+2-i}$. These distinct blue points, including $Z$, lie between $t_p$ and $t_p+pb$ and exceed $a$. For $2\le b<q$ use $B\setminus\{w\}$ and $q-b$ of the $c_i$ avoiding $Z$ as the common points. For $b=q$ use $q-2$ members of $B\setminus\{w\}$ and one such $c_i$. Then $H>a$ and the larger sum is at most $(q-1)t_p+3pq^2<M$.

For $b=1$ use $q-1$ of the $c_i$ avoiding $Z$. The larger sum is at most $q(t_p+p)$. If $(a,t_p/2]$ contains a blue point, substituting it for one common point saves at least $t_p/2>qp$. At least one large common point remains. Otherwise $[1,\lfloor t_p/2\rfloor]$ has only one hole. The blue sum $W=w+\sum_{i=1}^{q-1}c_i$ is at most $(q-1)(t_p+p)+a<M$, hence red. Its mean is at least $p+1$ and at most $q(p+3)$, so the interval observation makes it a red sum as well.

### Progressions

If the prefix is a progression of step $d>1$, then $d\le2q$. Unless it starts at $d$, the small multiples of $d$ are blue, including the first $q$ and their sum since $d t_q<a$. If $d\ge3$ and it starts at $d$, use $q$ distinct small numbers congruent to 1 modulo $d$. When their sum is divisible by $d$, increase the largest by one. All summands and their sum are blue, as the sum is at most $q+dC(q)+1<a$. For $d=2$ and odd $q$, the first $q$ odd numbers and their sum are blue.

The remaining alternating case has even $q\ge4$. The first break $z_0$ occurs no later than $p(p+1)$ by the even red sum. Take the first $i$ points of its new color, which requires $i$ summands. Replace the second point $r+2$ by $z_0$, where $r$ is the first. The resulting sum $c$ and $z_0-2$ have the other color. Pair each with the first $j-1$ points of that color, which requires $j$ summands. The difference is the sum of the original $i$ points except $r$, all smaller than the lesser sum. For a break to red the larger sum is at most $2p(p+1)-4+(q-1)^2$. For a break to blue it is at most $2p^2+q^2-3$. Both are at most $M$ for even $q\ge4$ in our range.

The consecutive prefix $A=[p+1]$ is treated explicitly in the final prefix argument below.

## When both parameters grow

Suppose a sequence of counterexamples has $u\to\infty$. Passing to a subsequence, $v$ is fixed or tends to infinity. The preceding effective estimate, including the consecutive case below, excludes fixed $v$. Assume now that $v\to\infty$, set $M=N$ and let red be the majority color in $[2u+1]$, renaming the corresponding parameters $p,q$ as necessary. Pass to subsequences on which all ratios used below converge in the extended real line. Take $l=u+1$. Then $a\le2u+1$ and $b\le u$. Every sum of order $O(u^2)$ is eventually in range since $M\ge v t_u$.

The exceptional progressions are $[u+1]$ and the odd numbers through $2u+1$. In the alternating case the first break occurs by $j(j+1)$, where $j$ is the number required of the even color. Use the replacement of the second point by the break as in the preceding alternating argument. Both sums are $O(u^2)$ and the smaller exceeds the terms of the difference. Defer the consecutive case.

### Bounding the number of large common points

In the mixed case use the relation above and choose the set $F$ in $A$. There are at least $q+1$ distinct blue sums from the first $p+\lceil q/p\rceil$ red points. This many points are available since $p+\lceil q/p\rceil\le u+1$. In the ordered index sets of size $p$, moving a single index up by one at a time from the smallest to the largest tuple gives at least $p\lceil q/p\rceil+1$ increasing sums. Each is at most $L+p(\lceil q/p\rceil-1)\le L+q$. Select $q+1$ of these blue numbers as a set $P$.

If $b\ge q$, choose $q-1$ common points from $B\cup P$ avoiding $w,Z$. At most two need come from $P$ outside $B$. If $p$ is comparable with $u$, all of $P$ exceeds $a$, and we include at least one such point to ensure $H>a$. If $p=o(u)$ then $H\ge t_q>a$ anyway. The larger sum is $O(u^2)$, a contradiction.

Let $b<q$ and $m=q-b$. Use $B\setminus\{w,Z\}$ and supplement it from $P\setminus(B\cup\{Z\})$. We need $m$ new points if $Z\notin B$ and $m+1$ otherwise. The size of $P$ suffices in both cases. The smaller sum again exceeds $a$, so the larger satisfies

$$
N<H'\le m L+O(u^2).
$$

If $p=o(q)$ the right side is at most $(1/4+o(1))p q^2$ by $b(q-b)\le q^2/4$ and $p\to\infty$. This contradicts $N\ge p t_q$.

### A forced sum near a dense interval

Now $p$ is comparable with $u$. Let $q/p\to\beta$. If $\beta>0$, then $m L=D_{p,q}(b)+O(u^2)$ must attain the largest leading term among the two orientations. The comparison of the two maxima above forces $\beta\le1$. Strict concavity of the limiting quadratic gives

$$
b/p\longrightarrow\max(0,(\beta-1/2)/2).
$$

In particular $m\to\infty$ and $\limsup m/p\le3/4$. When $\beta=0$, we have $L\sim t_p$, and $N\ge q t_p$ together with the bound on $H'$ gives $m/q\to1$ since $q\to\infty$. The same two conclusions follow.

For the first $p+1$ red points put $U=\sum_{i=1}^{p+1}a_i$, $c_i=U-a_{p+2-i}$ and $Y=c_1$. These are increasing blue values above $a$. Write $e_i=b+i-a_i$ through $u+1$, $E=\sum_i e_i=\sum B-t_b$ and $E_0=\sum_{i=1}^{p+1}e_i$. Since the nonnegative $e_i$ are nonincreasing, $E_0\ge(p+1)E/(u+1)$. We have $c_i=L+i-1-E_0+e_{p+2-i}$. Thus

$$
W=\sum B+\sum_{i=1}^m c_i
\le D_{p,q}(b)+E-(m-1)E_0\le N
$$

eventually. This blue sum is red. In the larger conflicting sum use $B\setminus\{w\}$, $Z$ and the smallest $m$ of the $c_i$ avoiding $Z$. Here $Z>a$, and there are enough points by the bound on $m/p$. We get

$$
N<H'\le W+O(u^2),\qquad W=mY+O(u^2),
$$

since $c_i-Y=O(u)$ and every variable exchanged is $O(u^2)$.

Set $\mu=W/p$ and $X=(\mu+Y)/2$. Since $Y$ is of order $u^2$, $\mu/u\to\infty$ and both $Y-X$ and $X-\mu$ are bounded below by a positive constant times $u^2$. If $(a,X]$ had unboundedly many blue points along a subsequence, we could replace a sufficiently large fixed number of the common $c_i$ by such points avoiding $Z$. Each change saves at least $Y-X$, putting $H'$ in range while at least one large common point remains. Hence the number of holes is bounded. The interval observation in $[a+1,\lfloor X\rfloor]$ now makes $W$ a red sum, a contradiction.

## Consecutive prefixes in both arguments

In the effective range the prefix is $[p+1]$ and $M=D_{p,q}(0)$. In the sequence argument the prefix is $[u+1]$ and $M=N$. In both cases $[t_p,t_p+q]$ is blue, by the interval property and $p(u+1-p)\ge q$.

If $p=o(q)$ the available blue interval actually spans $p(q+1-p)$. Its $q$-term sums include $D_{p,q}(0)$ and $D_{p,q}(0)+C(p)$, because their span is $q(p(q+1-p)+1-q)$. Both sums are below $N\ge p t_q$ eventually. Their difference is the sum of the first $p-1$ red points.

Otherwise $p$ is comparable with $u$. In the sequence case with $\beta>1/2$ the gap $N-D_{p,q}(0)$ has order $u^3$ by the quadratic maximum. If $[2u]$ is red, the same pair of blue sums is available since the blue interval spans $p(2u-p)$. Otherwise the first blue point $w$ lies in $[u+2,2u]$. Then $Z=C(p)+w$ is a red sum, since

$$
t_p\le C(p)+w\le p(w-1)-C(p)
$$

and $[w-1]$ is red. Use the smallest $q-1$ points of $[t_p,t_p+q]$ avoiding $Z$, together with $w$ or $Z$. Here $w<t_p$ eventually. The larger sum is $D_{p,q}(0)+O(u^2)$, again in range.

For $0<\beta\le1/2$ set $X=3t_p/4$ and $e=4$. For $\beta=0$ or the effective range set $X=t_p/3$ and $e=1$. If $[1,X]$ contains $e+1$ blue points, use the first $w$ and form $Z=C(p)+w$ as before. Take $e$ other blue points there, and the least $q-1-e$ points of $[t_p,t_p+q]$ avoiding $Z$. The larger sum is at most

$$
C(p)+(e+1)X+(q-1-e)t_p+C(q)\le D_{p,q}(0).
$$

Indeed $(e+1)X\le e t_p$ and $C(p)\le t_p$. The smaller sum exceeds $p-1$ and the difference is $C(p)$. Thus there are at most $e$ holes. Now $D_{p,q}(0)$ is itself a blue sum, so it is red. Its mean on division by $p$ is at least $3(p+1)/2$. In the sequence case its distance from $X$ is of order $p^2$, since the ratio of this mean to $t_p$ tends to $\beta$. In the effective range the mean is at most $q(p+2)$ and $X-q(p+2)>p/2+6$. Applying the interval observation gives the contradiction in both settings. This completes the two arguments.

## Finite tests and attribution

There is a stronger small-parameter lower construction. If $p(L-1)-C(p)<D_{p,q}(b)$, append a red tail of length $C(p)+(p-1)b$ starting at $D_{p,q}(b)$. The largest sum of low red points cannot reach it. With a tail point the other $p-1$ distinct red points contribute at least $C(p)+(p-1)b$. This length can be added to the lower bound before maximizing over both orientations.

The data array in unequal.cjs gives 51 rows, each listing the larger and smaller summand counts, the original lower bound, the forcing length and the number of recursive calls. Sixteen rows use the stronger bound. In the cited slide table, exact unequal entries with smaller count 3 and larger count 4 through 9, smaller count 4 and larger count 5 through 8, and smaller count 5 and larger count 6 or 7 already appear. These twelve checks reproduce known values. The same table gives lower bounds for thirteen further rows in our tests. Its scope does not establish priority for any remaining value.

The program reconstructs the two lower bounds and checks the upper length in each row. For a color taking $i$ distinct points, store all attainable sums as bits in layer $i$, beginning with the empty sum zero. Insert each point by shifting the preceding layer and taking the union, in descending layer order. This preserves distinctness. Ignore sums above the target by positivity. Layer $p$ for red and layer $q$ for blue force opposite colors. A double demand or a forbidden assignment ends the branch. Otherwise propagate until no point is forced, then try both colors on the first free point. Both initial choices must be allowed because the summand counts differ. The search throws an error if its per-row budget is exceeded. Across the 51 rows there are 4245765 recursive calls. Agreement with the strengthened bound on this list leaves its validity for all small pairs unresolved.

The separate program effective-range.py samples the arithmetic at two values of $p$ for each $3\le q\le10002$. The inequalities for unbounded parameters follow from the proof, independently of these samples.
