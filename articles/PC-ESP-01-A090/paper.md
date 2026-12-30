# Two-color restricted Schur numbers and Gaiser's threshold question

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A090

We propose a formula for two restricted Schur numbers whenever the number of summands exceeds the required number of distinct values. It also gives the threshold in [Gaiser's Question 6.4](https://arxiv.org/pdf/2608.08789#page=12). The [companion threshold argument PC-ESP-01-A089](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A089/paper.md) is a specialization. Both manuscripts give the proof and have their own finite checks. The two papers share one mathematical argument.

## Definitions and claims

For $k\ge s\ge3$, color $[n]=\{1,\ldots,n\}$ red and blue. Write $S_{=}(k,s)$ and $S_{\ge}(k,s)$ for the least $n$ forcing a monochromatic solution of

$$
x_1+\cdots+x_k=y
$$

with exactly $s$ or at least $s$ distinct summands, respectively. We always count the left side. Since $y$ exceeds every summand, the corresponding counts on the entire solution are $s+1$ and at least $s+1$. This convention follows the endpoints and the construction in [Gaiser's Section 6](https://arxiv.org/pdf/2608.08789#page=12). A literal requirement of at least $s$ values including the result would lower our second parameter by one.

Put $C(j)=j(j-1)/2$, $d=k-s$ and

$$
\begin{aligned}
 t&=k+C(s),& D&=kt+C(s),\\
 M&=k-1+C(s-1),& T&=D+M=kt+k+s(s-2).
\end{aligned}
$$

For $1\le b<s$ set $m=s-b$, $L=t+kb$ and

$$
D_b=C(b+1)+d+mL+C(m),\qquad F_b(k)=D_b-T.
$$

**Claim.** For $k>s$, both $S_{=}(k,s)$ and $S_{\ge}(k,s)$ equal $N=\max(T,\max_{1\le b<s}D_b)$. Consequently the common threshold for eventual equality with $T$ is

$$
K(s)=\min\{k\in\mathbb Z:k\ge s+\mathbf1_{\{s\ge5\}},\ \max_{1\le b<s}F_b(k)\le0\}.
$$

## Lower bounds and threshold calculation

[Gaiser's block construction](https://arxiv.org/pdf/2608.08789#page=3) gives $T$. Color $[1,t-1]$ and $[D,T-1]$ red and the gap blue. With at least $s$ summand values a blue sum is at least $D$. A low red sum lies between $t$ and $k(t-1)<D$. A sum using an upper red point is at least $D+M$, since the remaining $k-1$ terms have at least $s-1$ values.

On $[D_b-1]$ color $[b+1,L-1]$ red and everything else blue. A red sum is at least $L$. The least possible blue sum uses $[b]$, the $m$ large values starting at $L$, and $d$ further copies of 1. It is at least $D_b$, with no such sum if the interval is too short. Thus $D_b$ is another lower bound, valid for both rules.

At $k=s\ge5$ use $b=1$ and extend the coloring by a red tail from $D_1$ through $D_1+t-2$. The maximum low red sum is $s(L-1)-C(s)=D_1-(s-1)(s-4)/2$. With a tail point the sum is at least $D_1+2+\cdots+s$. This gives the [weak Schur lower bound of Ahmed, Boza, Revuelta and Sanz](https://doi.org/10.1007/s11139-023-00760-y),

$$
D_1+t-1=T+(s-1)(s-2)/2>T.
$$

We need only this strict inequality on the diagonal. For $s=3,4$ the small searches below include $k=s$.

By expansion,

$$
F_b(k)=(s-1)(k-1-s/2)b-(k-1)b^2-(k-s)(k+C(s))-C(s).
$$

Its derivative in $k$ is $b(s-1-b)-2k-C(s)+s<0$ for $k\ge s$, by $b(s-1-b)\le(s-1)^2/4$. Thus the test $\max_b F_b(k)\le0$ stays true once satisfied. The integer maximum occurs at a nearest legal integer to $(s-1)(2k-2-s)/(4(k-1))$. Equivalently, write $F_b(k)=-k^2+P_b k+Q_b$ with

$$
P_b=b(s-1-b)+s-C(s),\qquad Q_b=b^2-(s-1)(1+s/2)b+(s-1)C(s).
$$

For each $b$ with $F_b(s)>0$ take the ceiling of $(P_b+\sqrt{P_b^2+4Q_b})/2$. The maximum of those ceilings and $s+\mathbf1_{\{s\ge5\}}$ is the proposed threshold. It is $19,21,58,118$ at $s=18,19,50,100$, respectively. At $(s,k)=(19,20)$ the competing lower bound is $4181$ while $T=4163$.

Uniformly for $1\le c=k/s\le2$ the normalized maximum of $F_b$ is

$$
\max_{0\le x\le1}(1-x)(1/2+cx)-c/2+O(s^{-1})
=\frac{(2c+1)^2}{16c}-\frac c2+O(s^{-1}).
$$

Indeed each normalized polynomial differs from its leading part by $O(1/s)$ on the grid $x=b/s$. The maximizing real point is interior and rounding costs $O(s^{-2})$. The main term decreases with derivative at most $-1/4$ and vanishes at $(1+\sqrt2)/2$. This gives $K(s)=(1+\sqrt2)s/2+O(1)$ once the upper bound is established.

For the upper bound take $N=\max(T,\max_b D_b)$ when $k>s$ and $N=T$ in the two small diagonal tests. It suffices to find a solution with exactly $s$ distinct summands.

## Sums that force a contradiction

Suppose the target interval $[N]$ admits a coloring avoiding a solution with exactly $s$ distinct summands. Call a sum legal if it uses $k$ summands of one color with exactly $s$ values. Its result, if in range, has the opposite color. Two legal blue sums $H<H'\le N$ give a contradiction if $H'-H$ is the sum of $k-1$ red terms with $s-1$ values, all below $H$. Then $H,H'$ must be red and $H'$ is itself a legal red sum.

Call the majority color on $[2s-1]$ red. Write $A=\{a_1<\cdots<a_s\}$ for the first $s$ red points, $a=a_s=s+b$ and $B=[a]\setminus A$. We first assume $d\ge1$. For $s<8$ the argument is used only above the cutoffs given below.

**Consecutive red points.** If $b=0$ and $d\ge2$, using $[s]$ once and adding $d$ arbitrary terms from it makes every point in $[t,t+d(s-1)]$ blue. Use $d+1$ copies of $t$ and $s-1$ distinct further values in this interval. Their sums start at $D$ and span $(s-1)^2(d-1)$ without gaps. Indeed distinct fixed-size subsets of an interval run from the least tuple to the greatest by increasing one coordinate at a time. The span is at least $M$ for $s\ge4,d\ge2$ by checking $d=2$ and comparing slopes. The small cutoffs take care of $s=3$. Use $D,T$ as the two sums, since $M$ is the sum of $[s-1]$ and $d$ extra ones.

If $d=1$, all $c_i=t+i-1$ for $1\le i\le s$ are blue. If $s+1$ is blue, take $s+1,c_1,\ldots,c_{s-1}$ and duplicate either $s+1$ or $c_2$. The larger sum is at most $T$ and the difference is $t-s=M$. Otherwise omitting a point of $[s+1]$ and repeating a different one shows $t+j$ blue for $0\le j\le2s$ except $j=s$. Use two copies of $t$ and $s-1$ distinct positive offsets, added to $t$. Offsets $1,\ldots,s-1$ give $D$. To obtain $T$, take offsets with sum $s(s-1)+1$ centered at $s$. For even $s$ use deviations $+1$ and $(s-2)/2$ opposite pairs of magnitudes starting at 2. For odd $s$ use $(s-1)/2$ opposite pairs starting at 1 and increase the largest positive deviation by one.

**Alternation.** If $A$ consists of the first $s$ odd numbers, the first break $z$ in alternation satisfies $2s\le z\le s^2-s+2k$, since the first $s$ even numbers with $d$ extra twos have this even sum. Let the first color now be the color of $z$, with first point $r=1$ or 2. Sum the first $s-1$ points of this color, $z$ and $d$ extra copies of $r$. The result $c$ and $v=z-2$ have the second color. Use the first $s-2$ points of the second color together with $v,c$, another $d-1$ copies of $3-r$, and a duplicate of $v$ or $c$. The difference $c-v$ is the sum of the first $s-1$ points of the first color with $d-1$ extra copies of $r$ and one of $r+2$. The larger sum is

$$
\begin{aligned}
&3z-2+2(s-1)(s-2)+2(k-1)r\\
&\qquad +(s-2)(s-3)+(k-3)(3-r)\le6s^2-14s+11k+1.
\end{aligned}
$$

This is at most $T$ for $s\ge8$, by substitution at $k=s+1$ and comparison of derivatives. For smaller $s$ use the cutoffs below.

## A mixed prefix

In all other cases there exist $x,y,z\in A$ with $x\ne a_1$ and $v=x+y-z\in B$. Otherwise take a closest pair $u,u+\delta$ in $A$. Substituting $x=u+\delta,z=u$ shows that translation by $\delta$ preserves membership whenever the result lies in $[a]$. Starting at $a_1$ gives an unbroken chain to within $\delta-1$ of $a$. Minimal spacing excludes all further points. Also $a_1+a_2-a_3$ shows $a_1\le\delta$ by taking $x=a_2$. Since $a\le2s-1$ we get one of the two cases just treated.

Let $b_1=\min B$, $U=\sum A$ and

$$
\begin{aligned}
Y&=U+da_1,\qquad c_i=U+(d-1)a_1+a_i,\\
E&=\sum_{i=1}^s(b+i-a_i)=\sum B-C(b+1).
\end{aligned}
$$

Then $E\ge b(b_1-1)$, $c_1=Y\le L-E$ and $c_i\le L+i-1-E$. Indeed $a_i\le b+i$, and $a_1\le b+1$. All $c_i$ are legal red sums in range, hence blue, and $c_i>a$. With $a_j=y$,

$$
c_j-v=U-x+(d-1)a_1+z.
$$

This has the required $s-1$ red values, since $z\ne x$. When $d=1$ the relation also works for $x=a_1$.

Take $B$, another $d-1$ copies of $b_1$, the point $c_j$ and the least $m-1$ other $c_i$. Duplicate $v$ or $c_j$. Both sums are legal and the smaller exceeds $a$ since $t>a$. Thus the larger satisfies

$$
N<H_0\le(m+1)Y+ka\le(m+1)L+ka.
$$

For $0\le e<m$ remove the largest $e$ of the $m-1$ other $c_i$ from $H_0$ and call the partial sum $H_e$. If $b(m-e)\ge d-1$, then

$$
H_e\le D_b+L+a-2-eL.
$$

Indeed the offsets $i-1$ in the original large terms sum to $C(m)+(j-1)+\max(0,j-m)\le C(m)+2s-m-1$. Removing terms can only reduce this bound. The remaining error is at most $(d-1)(b_1-1)-(m-e)E\le0$. If $e$ distinct blue points in $(a,Y)$ are available, inserting them in both partial sums preserves the conflict whenever their sum plus $H_e$ is at most $N$.

For $b(m-1)\ge d$ the legal blue sum

$$
W=\sum B+d b_1+\sum_{i=1}^m c_i
$$

satisfies $N-L-2a+m+2<W\le D_b\le N$. For the upper estimate use $d(b_1-1)-(m-1)E\le0$. For the lower one,

$$
H_0-W=c_j-b_1+\max(0,c_j-c_m)\le L+2a-m-2
$$

by $c_m\ge Y+m-1$, $c_j\le Y+a-1$. In particular $W$ is red.

## A representation with a prescribed number of values

Suppose $s\ge8$ and an integer interval has at most $e-1$ nonred points, $e\ge1$. If $\mu=W/k$ lies in it at distance at least

$$
R=\lceil s/2\rceil+e+2+\lceil(2e+1)/(s-3)\rceil
$$

from both ends, $W$ is a legal red sum. Choose adjacent red points $u\le\mu<v$, so $v-u\le e$. Distribute $d+2$ terms between them, using each at least once, to get within $e$ of $(d+2)\mu$. The admissible sums have spacing $v-u$ and omit only the two constant choices at the ends. For odd $s$ add a third red value within $e+1$ of $\mu$, possible by the hole count. With $q=2$ or 3 values used, $2g=s-q$ distinct terms remain, with sum $Z$ satisfying $|Z-2g\mu|\le2e+1$.

Put $J=\lfloor Z/g\rfloor$. Take $g$ pairs, the last $Z-gJ$ with sum $J+1$ and all others with sum $J$. Start the left point at $\lfloor(J-1)/2\rfloor$ and decrease it by one after every attempt. The right point, determined by the sum, increases strictly. These sequences lie on opposite sides of $J/2$. Thus the holes and reserved values cause at most $e-1+q$ rejections. The extreme points lie within $g+e+q$ of $J/2$, which is within $1/2+(2e+1)/(s-3)$ of $\mu$. This fits in $R$, and the representation uses precisely $s$ values.

## Two tests for a prefix

After testing $H_0$ with the bounds above, put $F=D_b+L+a-2-N$. The case $F\le0$ is excluded when $mb\ge d-1$. Otherwise try $1\le e<m$ with $b(m-e)\ge d-1$ and $b(m-1)\ge d$. Define

$$
X=\min\{\lfloor (N-ka)/(m+1)\rfloor,\ L-\lceil F/e\rceil\}.
$$

The bound on $H_0$ gives $X<Y$. If $(a,X]$ has $e$ blue points, the bound on $H_e$ gives a contradiction. Otherwise the representation applies as soon as

$$
N-L-2a+m+2\ge k(a+1+R),\qquad N\le k(X-R).
$$

It makes the red point $W$ a legal red sum.

For a specific prefix we may instead verify $W\le N$ directly and search the permitted relations $x+y-z=v$. If $H_0\le N$ we are done. Otherwise use the actual partial sum and $X=\min(Y-1,\lfloor(N-H_e)/e\rfloor)$. Now $k(a+1+R)\le W\le k(X-R)$ suffices, by the same two alternatives. This version needs no product restrictions.

## The unbounded parameter ranges

For $s\ge8$ and $k\ge2s$ the first bound on $H_0$ suffices. At $k=2s$,

$$
\frac{T-(m+1)L-ka}{s}=(s^2-3)/2-(3s+5)b/2+2b^2
\ge (7s^2-30s-73)/32>0.
$$

The derivative of the numerator with respect to $k$ is $2k+C(s)+1-(m+1)(1+b)-a>0$, using $(m+1)(1+b)\le(s+2)^2/4$.

For $s\ge501$ and $s<k<2s$ let $x=b/s$, $c=k/s$, $f(x)=(1-x)(1/2+cx)$ and $x_* =1/2-1/(4c)$. We use $N\ge D_j$ for every legal index $j$. Rounding $s x_*$ to a nearest integer gives $N\ge s^3f(x_*)-cs/4$ because $D_j\ge s^3f(j/s)$. On the other hand $(m+1)L+ka\le s^3f(x)+4ks$ by expansion. Thus a surviving prefix satisfies

$$
(x-x_*)^2<4/s+1/(4s^2)<0.09^2.
$$

In particular $0.16s<b<0.465s$, so $e=10$ satisfies both product conditions. We have $N/k\ge s^2/2$. Put $Y_0=(N-ka)/(m+1)$. Then

$$
L>Y_0\ge1.18N/k-6s,\qquad X\ge0.9Y_0-0.15s-1\ge1.062N/k-6s-1.
$$

Here $k/(m+1)\ge1.18$, $ka/(m+1)<6s$ and $F\le L+a-2$. Also $(N-L-2a+m+2)/k\ge N/k-2s-4$. The two distance tests follow from $0.031s^2-6s-1>R$ and $s^2/2-2s-4\ge a+1+R$.

## The finite ranges

For $s=3,4,5,6,7$ the respective cutoffs are $k_0=9,10,11,12,14$. At $k_0$ the alternating bound and the bound $(m+1)L+ka$ are at most $T$, and their slopes are no larger than the slope of $T$. Both bounds are affine in $k$, while $T$ is convex. The consecutive-prefix span suffices at these cutoffs and increases faster than $M$. The remaining 28 pairs consist of $s+1\le k<k_0$ and the two diagonal cases $s=3,4$. Direct substitution gives $D_b\le T$ for these pairs.

Fix 1 red by symmetry. For each color maintain attainable sums with $i$ distinct values and $j$ repetitions beyond their first uses. The only initial state represents the empty sum. When inserting $y$, retain the old states and at state $(i,j)$ adjoin all sums from $(i-1,j-r)$ shifted by $(r+1)y$, for $0\le r\le j$. Descending order in $i$ prevents using $y$ in two different blocks. Positivity permits truncation above $T$. Sums at $(s,d)$ force the opposite color. Reject a point forced both ways or already assigned its forbidden color. If propagation stops without conflict, branch on the smallest free point. Each avoiding coloring would extend along one branch. All 27182 nodes across these searches close without a complete avoiding coloring.

Run restricted.cjs. It maintains the sum sets incrementally, with the repeated left shifts in the inner loop implementing all choices of $r$. The middle calculation covers $8\le s\le500,\ s<k<2s$. Its variable named T in the prefix tests stores the full target $N$. On 124729 pairs $(s,k)$ the program tests 41541659 triples $(s,k,b)$. The parameter distance test is used on 768918 triples. The direct estimates on $H_0$ leave 54 further triples for explicit prefix inspection. The program generates every $s$-subset of $[s+b]$ containing the last point. The alternating prefix can be omitted by the preceding argument. Among 49169 counted prefixes, 48100 pass the actual $H_0$ test and 1069 pass the distance test.

The finite loops use exact integer bit sets for reachable sums. The ordinary arithmetic for the middle range has integer or half-integer operands of magnitude below $2^{53}$ with all intermediate doubled polynomial values below $10^{12}$. The quotients used for rounding have denominators at most $4000$ and magnitudes below $10^9$. Thus nonintegral quotients are separated from integers by more than the rounding error. The finite checks cover the indicated ranges only. The proof for the remaining parameters uses the estimates above.
