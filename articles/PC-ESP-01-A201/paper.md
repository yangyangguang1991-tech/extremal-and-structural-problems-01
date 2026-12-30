# A projective square construction and logarithmic gains for higher-order Armstrong codes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A201

We obtain a logarithmic improvement over length twice the alphabet size along a sequence of alphabets for each fixed agreement count $m\ge4$. The proof combines square evaluations on the affine or projective line with random symbol deletion. The leading lower ratio of two also holds over all sufficiently large alphabets in the limit.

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

## Uniform ratio and a consequence for particle loss

Choosing primes just below $2q-1$ with ratio tending to one and using the ordinary prime number theorem gives $\liminf f(q,m+1)/q\ge2$. The logarithmic improvement here is along the specified sequence only.

Label each symbol by a local orthonormal basis vector. Superpose all code rows with equal positive amplitudes. Assume the length $N\ge3m+1$. By the agreement cap, tracing out any $m+1$ sites removes every coherence and leaves a fully separable mixture of product rows. Tracing out a specified $m$-set preserves the coherence of a witnessing pair, which differs at every retained site. Its two product labels on the survivors are distinct and orthogonal. The marginal is supported in the span of the retained labels and the indicated off-diagonal coefficient is positive.

Across any cut of the survivors the larger side has at least $m+1$ sites, so all row labels restricted there are mutually orthogonal. A product vector across this cut in the span cannot have both witness coefficients nonzero. Contracting on the larger side against the two labels would give collinear vectors on the smaller side, whereas the two smaller labels are orthogonal. Every vector in any positive decomposition of the marginal belongs to its support. The coherence therefore rules out a convex mixture of products even allowing different cuts. The same argument applies to the original pure state by choosing a witness separately for each cut. One can choose the $m$ agreement positions to leave a difference on its smaller side. This proves strong resistance to $m$ losses under [Zhang et al., Definition 2, p. 3](https://arxiv.org/pdf/2505.06567#page=3).

Write $D(N,m)$ for the least common local dimension for strong resistance. Along the above lengths,
$$
D(N,m)\le N/2-\tfrac14(\log N-\log\log N)+O_m(1).
$$
For arbitrary large $N$ choose a prime just above $N$ with ratio tending to one and delete extra columns. Since more than $m$ remain, rows stay distinct, and witnesses for retained sets persist. This gives $\limsup D(N,m)/N\le1/2$.

For the special repair when $m=3$ see [companion note PC-ESP-01-A202](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A202/paper.md). A direct construction in [companion note PC-ESP-01-A199](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A199/paper.md) gives a larger leading ratio at three. The probabilistic argument supplies no deterministic polynomial-time procedure.
