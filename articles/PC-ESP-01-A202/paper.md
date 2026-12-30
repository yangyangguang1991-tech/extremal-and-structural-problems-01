# Local repairs for a ternary obstruction and randomized symbol deletion

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A202

Random symbol deletion in a square-evaluation code faces a special obstruction for triples. A single banned symbol can remove an entire one-parameter family of witnesses. We repair that obstruction with at most $(\log p)^4$ symbol exchanges while keeping the target alphabet size. The argument gives the same square-construction bound for every fixed $m\ge3$. At $m=3$ a separate cubic construction gives a larger leading length.

An Armstrong code of order $m+1$ has $N$ columns with at most $q$ symbols in each. Distinct rows agree in at most $m$ positions. Every $m$-set of columns occurs as the entire agreement set of a pair. Let $f(q,m+1)$ denote the largest length. Each column may be relabeled independently. We use the notation of [Chee, Zhang and Zhang](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf).

## The alphabet reduction

Fix $m$ and let $p$ tend to infinity through odd prime powers. Put
$$
h=(p+1)/2,\qquad
b=\left\lfloor\frac{\log h-\log\log h-\log(4m+8)}{4}\right\rfloor,
\qquad q=h-b .
$$
All logarithms are natural. For large $p$ we will get
$$
f(q,m+1)\ge\begin{cases}
p+1=2q+2b & m\text{ even},\\
p=2q+2b-1 & m\text{ odd}.
\end{cases}
$$
In particular the lower bound along these alphabets is $2q+\frac12(\log q-\log\log q)-O_m(1)$. For the monic square construction over prime fields see [Alexandrova, Boyvalenkov and Sali, Proposition 8](https://www.researchgate.net/publication/350091029_New_lower_and_upper_bounds_on_Armstrong_codes), with the [conference record](https://doi.org/10.1109/ACCT51235.2020.9383381). The argument below works with families of witnesses so that different symbols can be removed at each coordinate.

## Two families of witnesses

The initial alphabet consists of zero and the $h-1$ nonzero squares in $\mathbb F_p$.

### Even agreement count

For $m=2r$ use the $p+1$ points of the projective line as columns, choosing one nonzero representative of each. Evaluate the squares of all binary homogeneous forms of degree $r$, merging duplicate rows. The difference of distinct squares is a nonzero form of degree $2r$, with at most $2r$ projective zeros. Given a set $S$ of $2r$ points, split it into two halves. Let $A,B$ be products of linear forms vanishing respectively on the two halves, one factor for each point. For each nonzero square $z$ consider the rows
$$
z(A+B)^2,\qquad z(A-B)^2 .
$$
Their difference $4zAB$ vanishes exactly on $S$. They are distinct since there are columns outside $S$. At any column, banning one nonzero symbol can kill at most two parameters $z$ because each row value, when nonzero, determines the scale separately.

### Odd agreement count

For $m=2r+1$ use the $p$ field elements as columns and the squares of all monic polynomials of degree $r+1$ as rows. The leading terms cancel in each difference, giving degree at most $m$. For a prescribed $m$-set $S$ and any $r$-set $T\subset S$, put
$$
B_T(X)=\prod_{y\in T}(X-y),\qquad A_T(X)=\prod_{y\in S\setminus T}(X-y).
$$
Use one parameter per class $c\in\mathbb F_p^\times/\{\pm1\}$ with paired rows
$$
(A_T+cB_T)^2,\qquad (A_T-cB_T)^2 .
$$
Their difference is $4cA_TB_T$. At $x\notin T$, banning a nonzero value $v$ kills at most two parameter classes. Replacing $c$ by $-c$ accounts for the second row, so it suffices to solve $(A_T(x)+cB_T(x))^2=v$. At $x\in T$ the value $A_T(x)^2$ is fixed and nonzero for all parameters. We handle these fixed values separately.

## A bound for sampling without replacement

Independently in each column draw an ordered list of $b$ different nonzero squares uniformly without replacement. Delete the rows hitting any drawn value in its column. Fix one division per even set $S$, or in the odd case fix a family $(S,T)$ and temporarily omit the columns of $T$. Expose the chosen symbols in the remaining columns one at a time.

If $J$ parameters survive before a draw and $D$ are lost, then conditionally on the history
$$
0\le D\le\min(2,J),\qquad \mathbf E D\le(1-\theta)J,\qquad \theta=1-2/(h-b).
$$
Each parameter uses at most two nonzero symbols at this step and at least $h-b$ possibilities remain. The survival events may be dependent.

For $0<u\le1$ and $J\ge2$, convexity on $[0,2]$ bounds $u^{-D}$ by the chord. Bernoulli's inequality then gives
$$
\begin{aligned}
\mathbf E u^{J-D}
&\le u^J\left[1+(1-\theta)J(u^{-2}-1)/2\right]\\
&\le (1-\theta+\theta u^2)^{J/2}.
\end{aligned}
$$
At $J=1$ use $1-\theta+\theta u\le\sqrt{1-\theta+\theta u^2}$. At zero there is equality. Iteration backwards through $L\le(p+1)b$ draws replaces $u^2$ by $1-\theta^L(1-u^2)$. With $J_{\rm end}$ the final number of survivors,
$$
\mathbf E u^{J_{\rm end}}\le[1-\theta^L(1-u^2)]^{(h-1)/2}.
$$
In particular at $u=1/2$,
$$
\Pr(J_{\rm end}<10)\le2^{10}\exp\left(-\tfrac38(h-1)\theta^{(p+1)b}\right).
$$
Since $(p+1)b\log\theta=-4b+O(b^2/h)$, the last expression is at most $h^{-(3/8)(4m+8)+o(1)}$. There are $O_m(p^m)$ families and $(3/8)(4m+8)>m$. With probability tending to one all families retain at least ten parameters outside their fixed positions. This proves the even case.

## Fixed positions for odd counts of at least five

Let $m=2r+1$ with $r\ge2$. If all families for some $S$ are blocked at fixed positions, choose for each $T$ one blocked pair
$$
(x_T,A_T(x_T)^2),\qquad x_T\in T .
$$
Write $w$ for the number of distinct pairs. Their positions meet every $r$-subset, so $w\ge m-r+1=r+2$. A specified pattern of $w$ distinct position and value pairs is banned with probability at most $(b/(h-1))^w$. Within one column each further specified value is at most as likely after the others have been selected. Different columns are independent.

For $w>m$ the union bound over $O_m(p^m)$ labeled assignments and a bounded number of choices per assignment is $o(1)$. For $r+2\le w\le m$ fix the abstract labels of the $m$ points, the choice for each $T$ and the partition into equal pairs. There are only boundedly many such patterns for fixed $m$.

We claim that a pattern has $O_m(p^{w-1})$ assignments. While at least $w$ labels remain, take any $w$ of them. Among their $\binom wr>w$ subsets of size $r$, two distinct ones $T,T'$ specify the same pair. The strict inequality follows from $2\le r\le w-2$ and $\binom w2>w$. Their common chosen label $x$ gives, after canceling the common nonzero factors,
$$
\prod_{y\in T\setminus T'}(x-y)^2
=\prod_{y\in T'\setminus T}(x-y)^2.
$$
No deleted label occurs in this identity. Choose $y_0\in T\setminus T'$ and eliminate it. Given the other current points, the equation permits at most two values for $y_0$. The elimination order depends only on the fixed pattern. Assign the last $w-1$ labels freely and restore the deleted ones in reverse order. This proves the count.

The total probability in this range is therefore
$$
O_m\left(\sum_{w=r+2}^m p^{w-1}(b/(h-1))^w\right)=o(1).
$$
For every $S$ there is consequently a family with all fixed symbols available and a surviving parameter at the variable positions, simultaneously with positive probability. Each final column has at most $h-b$ symbols. The agreement cap is inherited under row deletion.

## Repairing blocked triples

For $m=3$ the preceding strict counting inequality fails because $r=1$. In each column draw $b+1$ symbols without replacement. Ban the first $b$ and keep the last as a reserve. For $S=\{x,y,z\}$ the fixed symbol for $T=\{x\}$ is
$$
F_x(S)=(x-y)^2(x-z)^2 .
$$
Call a triple bad if all three fixed symbols are banned at their respective positions.

### Intersections under the enlarged ban

Temporarily count the reserves as banned too. Two different triples with $\ell\in\{1,2\}$ common points and equal required symbols at $u$ of those points need $6-u$ distinct position and symbol pairs. The probability that both are bad is at most $((b+1)/(h-1))^{6-u}$. For $u<\ell$, summing over $O(p^{6-\ell})$ assignments gives $o(1)$. For $u=\ell$ take a common point and equate the two required symbols there. Cancel any common factors. With all but one variable in the symmetric difference fixed, the remaining variable has at most two choices. Thus there are only $O(p^{5-\ell})$ assignments, again giving $o(1)$. This uses only that the characteristic is odd, including characteristic three. With probability tending to one the enlarged bad triples are disjoint.

### Changes chosen before revealing the reserves

With the first $b$ bans alone, the expected number of bad triples is at most $\binom p3 (b/(h-1))^3=O((\log p)^3)$. By Markov's inequality at most $(\log p)^4$ occur with probability tending to one. Abort if there are more, if they overlap or if any variable-position family has fewer than ten surviving parameters.

For each bad triple pick one of its positions by a fixed ordering. At that position replace the banned fixed symbol by the reserve. This frees a fixed symbol of every previously bad triple. On the event of disjointness under the enlarged ban no new bad triple can appear. Such a triple would be bad under the enlarged ban and contain a changed site. It would coincide with the original triple at that site, which has just been repaired.

### Preserving the parameter witnesses

Condition only on the first $b$ bans with no abort. For each family $(S,T)$ fix ten surviving parameters at its variable positions. These choices and the set of changed columns use no reserve information. The reserves are still independent, each uniform on the remaining $h-1-b$ nonzero squares of its column.

For one family, a changed variable column hits the ten chosen parameters with probability at most $20/(h-1-b)$. Such a hit kills at most two, so losing all ten requires at least five distinct hits. The union bound over all families and choices of five columns is
$$
O\left(p^3\binom{\lfloor(\log p)^4\rfloor}{5}
\left(\frac{20}{h-1-b}\right)^5\right)=o(1).
$$
Disjointness under the enlarged ban involves the reserves. We used its unconditional failure probability separately, avoiding any independence assumption after conditioning on it. With positive probability every triple now has an unblocked family with a surviving pair. Each column still has exactly $b$ bans and the same alphabet bound.

## A projective cubic

Let $R$ be a prime power congruent to one modulo three. In $K=\mathbb F_R$ put $\mu_3=\{1,\zeta,\zeta^2\}$ for the cube roots of unity. Use the $R+1$ points $P$ of $\mathbb P^1(K)$ as columns with fixed nonzero representatives $u_P$. For $v=(a,b)\ne0$ define
$$
L_v(X,Y)=aX+bY,\qquad c_v(P)=L_v(u_P)^3 .
$$
Keep one row per orbit of $\mu_3$ acting by scalar multiplication. For two different orbits,
$$
L_v^3-L_w^3=\prod_{\xi\in\mu_3}(L_v-\xi L_w)
$$
is nonzero and vanishes at most three times on the projective line. Independent vectors give three distinct roots. Proportional vectors from different orbits give just one. Hence no further duplicates occur.

For any ordered triple of distinct points there is a fractional linear map taking it to $1,\zeta,\zeta^2$ in order. Indeed take the first two representatives as a basis and rescale them so that the third has coordinates $(1,1)$. Do the same for the target triple and compose the coordinate maps. Write the resulting map as $L_v/L_w$. The two independent forms give an agreement exactly at the required points, and a common nonzero scaling of both preserves that agreement.

Each column uses zero and the nonzero cubes. Thus
$$
f((R+2)/3,4)\ge R+1 .
$$
By the [prime number theorem in fixed progressions](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2), for any fixed $0<\epsilon<1$ and sufficiently large $q$ there is a prime congruent to one modulo three in $((1-\epsilon)(3q-2),3q-2]$. By monotonicity of the alphabet this gives $\liminf f(q,4)/q\ge3$.

## Comparison and scope

For the cubic parameters $Q=(R+2)/3$ the length is $3Q-1$. This is why the role of the repair at $m=3$ is to complete the random deletion argument itself. The proof uses fixed $m$ throughout, including in the number of equality patterns. It gives no deterministic polynomial-time search guarantee. The family estimates are shared with [companion note PC-ESP-01-A201](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A201/paper.md) and the cubic comparison with [companion note PC-ESP-01-A199](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A199/paper.md). Each argument used here is included in full.
