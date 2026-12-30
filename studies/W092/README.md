# Two-color weak Schur numbers and finite diagonal checks

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W092 · First edition

General upper bounds and explicit lower constructions give a proposed two-color formula. The accompanying direct calculation checks just the five thresholds from eight to twelve.

## Scope of the combined argument

With exactly $s$ summands, a sum can involve at most $s$ different values. Requiring at least $s$ different values is therefore equivalent to requiring equality. The argument outside the five computed cases uses two general forcing steps.

## Articles and computations

The notation and programs in the main text follow A092. Each article below links to its complete argument, sources and reproduction instructions.

- [A092 · The diagonal case in the two-color Schur argument](../../articles/PC-ESP-01-A092/README.md) · [Full text](../../articles/PC-ESP-01-A092/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A092/code/README.md)
- [A091 · A proposed formula for two-color weak Schur numbers](../../articles/PC-ESP-01-A091/README.md) · [Full text](../../articles/PC-ESP-01-A091/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A091/code/README.md)

## Main text

When every summand must be distinct and the number of summands is $s$, the two restrictions of having exactly or at least $s$ distinct values coincide. We check both endpoints of the proposed formula directly for $8\le s\le12$, without using the structural steps in the general proof.

[Ahmed, Boza, Revuelta and Sanz](https://doi.org/10.1007/s11139-023-00760-y) record the known values $9,24,52,101$ for two through five summands in Table 3. Their Theorems 4.2 and 4.6 give $W_6=166$ and $W_7=253$. Their Lemma 2.1 gives the first of the two lower bounds below. Table 4 lists the resulting lower bounds $365,505,676$ for eight through ten summands. See also [OEIS A365190](https://oeis.org/A365190) for the least forcing length convention. Throughout, the number of colors is two. We make no claim of priority for the general formula.

The [companion manuscript PC-ESP-01-A091](../../articles/PC-ESP-01-A091/paper.md) contains the same general proof. We include that proof here for independent use. The two manuscripts concern a single formula.

## Direct certificates for five lengths

The program weak-direct.cjs checks the following triples of summand count, forcing length and number of recursive calls.

$$
\begin{array}{r|r|r}
s & N & \text{Calls}\\ \hline
8&365&23037\\
9&505&87883\\
10&676&336819\\
11&881&1295343\\
12&1123&4997277
\end{array}
$$

For the lower test let $t=s(s+1)/2$. Within $[N-1]$ use red on $[2,t+s-1]$ and $[N-t+1,N-1]$, blue elsewhere. The program inserts each point once and checks that the sets of attainable sums are disjoint from the respective color classes. The additional bit at $N$ is harmless because neither color class contains it.

For the upper test maintain for each color an array of bit sets. Bit $u$ in layer $i$ represents a sum $u$ of $i$ distinct assigned points. Set bit zero in layer zero, and insert 1 in the red class by symmetry. Upon assigning a new point $x$, update layers from $s$ down to one, adjoining the preceding layer shifted left by $x$. The layers encode all choices by induction on the number of assigned points. Discarding bits beyond $N$ is valid since the summands are positive.

A conflict occurs when a sum at layer $s$ has its own color or is reached by both colors. Otherwise assign the smallest unassigned forced point the opposite color. With no forced point left, branch both ways on the smallest free point. Each step assigns one additional point, so the procedure terminates. It throws an error if it reaches a complete coloring without a conflict. Each call at a split receives separate arrays. This search updates the sum sets incrementally and can be run without the general inequality checks.

## The proposed value and its lower bound

Let $W_s$ be the least $n$ such that every red and blue coloring of $[n]=\{1,\ldots,n\}$ has a monochromatic solution of $x_1+\cdots+x_s=y$ with $x_1<\cdots<x_s$. Positivity gives $y>x_s$. Write $C(j)=j(j-1)/2$, $t=C(s+1)$ and, for $1\le b\le s$, set

$$
m=s-b,\qquad L=t+sb,\qquad D_b=C(b+1)+mL+C(m).
$$

**Claim.** The values for two, three and four summands are $9,24,52$. For $s\ge5$ the value is

$$
N=\max\{D_1+t-1,D_{\lfloor s/4\rfloor}\}.
$$

Indeed $D_b=st+C(s)+(s-1)b((s-2)/2-b)$, and the vertex of this concave quadratic is $(s-2)/4$. Among the allowed integers, $\lfloor s/4\rfloor$ is a nearest one. The first term is the lower bound $(s^3+4s^2-5s+2)/2$ of Ahmed, Boza, Revuelta and Sanz. It dominates through $s=18$ and ties the second at $19$. For $r=\lfloor s/4\rfloor\ge5$ the second wins since

$$
2\{r((s-2)/2-r)-(s-1)\}
=(r-2)s-2r^2-2r+2\ge2r^2-10r+2>0.
$$

Thus the formula gives $W_{20}=4770$ and $W_s\sim9s^3/16$.

For $b<s$, color $[b+1,L-1]$ red in $[D_b-1]$ and all other points blue. Red sums start at $L$. Blue sums need at least $m$ large terms and start no earlier than $D_b$. For $b=s$ the bound $t$ is immediate. At $b=1$ append a red interval from $D_1$ through $D_1+t-2$. The largest sum from the low red interval is

$$
s(L-1)-C(s)=D_1-(s-1)(s-4)/2<D_1.
$$

A red sum using the new interval is at least $D_1+2+\cdots+s=D_1+t-1$. This proves both lower bounds.

Write $D=st+C(s)$ for every $s$. For $s=3,4$ use the following construction. Color $[1,t-1]$ and $[D,D+C(s)-1]$ red and the gap blue. Low red sums lie in the gap, blue sums reach at least $D$ and any sum using the upper red interval and $s-1$ other red points is at least $D+C(s)$. For $s=2$ use the red set $\{1,2,4,8\}$ in $[8]$.

## Forcing two sums

Suppose an avoiding coloring exists for $s\ge8$ on $[N]$. Every sum of $s$ distinct numbers of one color in range has the other color. If two blue sums $H<H'\le N$ differ by a sum of $s-1$ distinct red points below $H$, then $H$ is red, and adjoining the indicated red points to $H$ gives a red sum equal to the red point $H'$. This is impossible. We also use the interval property of sums of a fixed number of distinct points of an integer interval. From the smallest tuple, increasing the rightmost movable coordinate by one at each step reaches the largest tuple without a collision or a skipped sum.

Call the majority color on $[2s+1]$ red. Let $A=\{a_1<\cdots<a_{s+1}\}$ be the first $s+1$ red points, $a=a_{s+1}$, $B=[a]\setminus A$, $b=|B|$, $U=\sum A$. Here $0\le b\le s$ and $a=s+1+b\le2s+1$. For $z\in A$, the points $c(z)=U-z$ are blue, since $a<t\le c(z)\le s(2s+1)<N$. If $x,y,z\in A$, $x\ne y$ and $v=x+y-z$ is blue, then

$$
c(z)-v=U-x-y.
$$

Consequently, a common set of $s-1$ blue points avoiding both $v$ and $c(z)$, with sum $P$, leads to a contradiction whenever $P+c(z)\le N$. Indeed $P+v\ge t>a$.

If no such relation exists with $v\in B$, take a closest pair $u,u+\delta$ in $A$. Adding $\delta$ to any member except $u+\delta$ keeps it in $A$ when in $[a]$, by taking $y=u+\delta$ and $z=u$. Subtracting $\delta$ works except at $u$. In the decomposition into maximal chains of step $\delta$, both exceptions are on the same chain. Any other chain would start at most at $\delta$ and end at least at $a-\delta+1$. There would be no room for a point of the first chain at distance at least $\delta$ from every point of the other one. Hence there is one chain. Its first point is at most $\delta$, by considering $a_1+a_2-a_3$. As $a_1+s\delta\le2s+1$, only two possibilities remain.

**Consecutive prefix.** If $A=[s+1]$ and $[2s-1]$ is red, the blue interval $[t,t+s(s-1)]$ gives blue sums from $D=st+C(s)$ through $D+s(s-1)^2$. Use $D,D+C(s)\le N$, whose difference is the sum of $[s-1]$. Otherwise choose a blue $v\in[s+2,2s-1]$ and take $x=s+1$, $y=v-s$, $z=1$. Use $s-1$ other points of $[t,t+s]$ besides $c(z)$. The larger sum is at most $st+C(s+1)\le N$.

**Alternating prefix.** If $A$ consists of the first $s+1$ odd numbers, the first break $w$ in alternation satisfies $2s+2\le w\le s(s+1)$, since the first $s$ even numbers sum to the upper endpoint. Use the color of $w$ as the first color and take its first $s$ points $r,r+2,\ldots,r+2s-2$ together with $w$, where $r=1$ or $2$. Replace $r+2$ by $w$ in the sum of those first $s$ points. The result $c$ and $v=w-2$ both have the second color. Their difference is the sum of the first $s$ points except $r$. The first $s-1$ points of the second color are below $v$. Their sum $P$ satisfies $P+v>w$ and $P+c=2s^2-s+w-3\le3s^2-3<N$. This is the same contradiction.

## Prefixes containing both colors

We now have $v\in B$ as above. Put $e_i=b+i-a_i\ge0$ and $E=\sum_i e_i=\sum B-C(b+1)$. In increasing order the points obtained by deleting one member of $A$ are

$$
c_i=U-a_{s+2-i}=L+i-1-E+e_{s+2-i},\qquad Y=c_1=L-E.
$$

Use $B\setminus\{v\}$ and the smallest $m$ of these points other than $c(z)$ as the common set. The larger sum $H$ obtained by adjoining $c(z)$ must satisfy

$$
N<H\le(m+1)L+sa,\qquad H\le D_b+L+s-v-(m-1)E.
$$

For the first bound use $c_i\le L+s$ and $b-1$ small points. For the second, the $m+1$ offsets $i-1$ sum to at most $C(m)+s$, and the selected errors $e_i$ sum to at most $E$.

If $b=1$, then $E=v-1$. For $v\ge4$ the second bound gives $H-N\le2s-(s-1)(v-1)\le0$. For $v\le3$ use $x=v+1,y=s+1,z=s+2$, so $c(z)$ is the smallest point. At $v=3$, $H=(s-1)U+1=D_1+t-1$. At $v=1,2$, if $s+3$ is blue, it can replace a common large point, saving at least $t-s-3\ge2s$ and again putting the larger sum in range.

Otherwise $[s+3]\setminus\{v\}$ is red. By omitting two points its sums cover $[L+1-v,L+2s]$. For $v=1$ this follows from the interval property. For $v=2$ the omitted pairs have sums in $[4,s+4]$ and $[7,2s+5]$, covering the whole intervening range. Use $v$ and $s-1$ points of the resulting blue interval. Their sums start at $D_1-(s-2)(v-1)$ and span $(s-1)(s+v+1)\ge t-v$. The first sum and the one $t-v$ further on are within $[N]$. Their difference is the sum of $[s]\setminus\{v\}$.

## Recovering a sum inside an interval

For $b\ge2$ put $Q=D_b+L+s-1-N$. Discard the cases $(m+1)L+sa\le N$ and $m\ge1,\ Q\le0$ using the two bounds on $H$. The arithmetic below ensures $m\ge2$ and $Q>0$ in the remaining cases. Put

$$
u=\max(0,\lceil(Q-m^2)/m\rceil),\qquad X=Y-u.
$$

Take as many blue points in $(a,X)$ as possible, up to $m$, forming $I$ of size $h$. Their sum is at most $hX-C(h+1)$. Let $W$ be the sum of $B$, $I$ and the smallest $m-h$ points $c_i$. Form $H'$ in the same way, replacing $v$ by $c(z)$ and excluding $c(z)$ from the $m-h$ points. Again $H'>N$. The two sets of large points differ by a single extra point, so $H'-W\le L+s-1$. Using $C(m-h)-C(h+1)=C(m)-mh$ and the same offset bounds gives

$$
\begin{aligned}
W&\le D_b-(m+u)h-(m-2)E,\\
H'&\le D_b+L+s-1-(m+u)h-(m-1)E.
\end{aligned}
$$

Thus $(m+u)h+(m-1)E\le Q-1$. Since $m(m+u)\ge Q$, one has $h<m$ and $I$ contains every blue point of $(a,X)$. Also $W\le N$ is red. With $\mu=W/s$ we obtain

$$
\begin{aligned}
\mu-(a+1)-h&>(N-L-s+1)/s-a-m,\\
X-\mu-h&\ge\{bL-C(b+1)-C(m)-(b+2)(Q-1)/(m-1)\}/s-u.
\end{aligned}
$$

The first inequality uses $W>N-L-s+1$. For the second, substitute the upper bound on $W$ and use $(b-u)h+(b+2)E\le(b+2)(Q-1)/(m-1)$.

The two right sides are at least $\lceil s/2\rceil+3$ and $\lceil s/2\rceil+4$, respectively, as verified below. Hence $\mu$ is at distance at least $\lceil s/2\rceil+h+3$ from either end of $[a+1,X-1]$. We show that $W$ is also a sum of $s$ distinct red points there.

If $s$ is odd, first take one red point within $h+1$ of $\mu$. Let $q$ be the number taken, $2g=s-q$, $Z$ the remaining sum, $J=\lfloor Z/g\rfloor$. Use $g$ pairs, the last $Z-gJ$ with sum $J+1$ and the others with sum $J$. Start the left endpoint at $\lfloor(J-1)/2\rfloor$, decrease it after every attempt, and use the prescribed sum to determine the right endpoint. Reject pairs containing a blue point or the reserved red point. Left endpoints decrease strictly below $J/2$, right endpoints increase strictly above it. Thus at most $h+q$ attempts fail. A failed attempt keeps the target sum unchanged. Thus the target sums never decrease. The extremes lie within $g+h+q+1$ of $J/2$, and

$$
|J/2-\mu|\le1/2+q(h+1)/(s-1).
$$

Since $h\le s-3$, every attempted pair lies in the interval. The red sum $W$ contradicts avoidance.

## Arithmetic and finite searches

For $s\ge501$ choosing an integer within $1/2$ of $s/4$ gives $N\ge9s^3/16-s/4$, by retaining only $(s-b)(s^2/2+sb)$ in $D_b$. Also

$$
(m+1)L+sa\le s^3(9/16-(b/s-1/4)^2)+4s^2+2s.
$$

Thus a surviving prefix has $s/10<b<2s/5$ and $m>3s/5$. Then $Q\le L+s-1\le s^2$, $u\le2s$ and $(b+2)(Q-1)/(m-1)\le s^2$. Since $bL\ge s^3/20$ and $C(b+1)+C(m)\le s^2$, the second distance bound is at least $s^2/20-4s$. The first is at least $s^2/2-2s-1$ because $a+m=2s+1$. Both suffice.

For $8\le s\le500$ the program weak-formula.cjs checks every $2\le b\le s$. The coarse bound disposes of 105351 pairs and the test $m\ge1,\ Q\le0$ of 6404 more. It checks both distance bounds by cross multiplication on all remaining 12974 pairs. The smallest margins above the two required bounds are $53/4$ at $(s,b)=(8,3)$ and $1/9$ at $(9,2)$, respectively. All integer operations in this loop are below $2^{53}$ in magnitude. For the quotient defining $u$, a nonintegral value differs from the nearest integer by at least $1/500$, well above the rounding error.

For $2\le s\le7$ the same program fixes the color of 1 by symmetry and computes reachable sums of each color. Starting with the sole empty sum zero, process each point $j$ by adding $j$ to the sums at level $i-1$ and taking the union at level $i$, in descending order of $i$. This ensures distinctness. Truncate above $N$ by positivity. Level $s$ forces opposite colors. Iterate to a conflict or a fixed point, then branch on the first free point. The search raises an error at any complete conflict-free coloring. The six trees have $9,55,211,521,1599,6071$ nodes. This completes the finite part of the argument.

## Attribution within the study

**A091 and A092.** The maximizing construction changes at twenty. The five checks from eight to twelve test the formula on a finite set. The lower bound that dominates through nineteen is Lemma 2.1 of Ahmed, Boza, Revuelta and Sanz. Both component articles prove the general formula and reproduce the lower constructions.
