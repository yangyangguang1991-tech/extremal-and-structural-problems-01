# Strong paucity for one omitted power and for the odd powers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A160

For $k\ge2$ and $0\le d<k$ let $I_{k,d}(X)$ count ordered pairs of positive integer $k$-tuples up to $X$ with equal sums of powers $1,\ldots,k$ except possibly degree $k-d$. Let $T_k(X)$ count pairs with the same multiset. Also let $V_k^*(X)$ count ordered lists of $2k+2$ integers in $[-X,X]$ whose first $k$ odd power sums vanish and which cannot be partitioned into opposite pairs. Put

$$
                    R(N)=5(\lceil\log_{6/5}N\rceil+1).
$$

**Theorem.** For every $\varepsilon>0$,

$$
 \begin{aligned}
 I_{k,d}(X)-T_k(X)&\ll_{k,\varepsilon}X^{R(2k)+404(1+d)+\varepsilon},\\
 V_k^*(X)&\ll_{k,\varepsilon}X^{R(2k+2)+404+\varepsilon}.
 \end{aligned}
$$

Thus the first exponent is $o(k)$ for $d=o(k)$ and the second is logarithmic. We give the complete graph argument for independent use. It shares the squarefree construction of [companion note PC-ESP-01-A159](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A159/paper.md). The lattice argument in [companion note PC-ESP-01-A161](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A161/paper.md) improves the logarithmic coefficient.

## Comparison with earlier estimates

For the omitted highest power, [Vaughan and Wooley, Theorem 1](https://www.math.purdue.edu/~twooley/publ/1997%20svmt.pdf#page=1) give the exponent $\min_l(l+k/l)$ for $k$ terms per side, minimizing over integers $1\le l\le k$ for $k\ge4$. For $0\le d<k/2$ and $k\ge3$, [Wooley, Theorem 1.1](https://arxiv.org/pdf/2107.12238#page=2) gives the exponent

$$
 \min_{2\le l\le k}\left(l+\frac{k}{l}+
                        \sum_{i=1}^{l}\max(d-i+1,0)\right).
$$

For the signed odd-power system, [Wooley, Theorem 1.1](https://arxiv.org/pdf/2601.05121#page=2) gives in particular $\sqrt{8k+9}-1$. Each comparison allows an arbitrarily small exponent loss. These papers already exploit multiplicative constraints. For the omitted first power [Wooley's subsystem estimate](https://arxiv.org/pdf/2610.05515#page=1) concerns the full moment in a wider range. Our large-order comparisons concern the off-diagonal part with $d$ fixed or small relative to $k$. They do not determine the optimal exponent or the existence of exceptional solutions at any given order.

## The graph estimate

Let $G$ be a simple graph on $N\ge2$ vertices of minimum degree at least $\delta N>0$. Give each edge $e=ij$ an integral affine form

$$
             f_e(z)=u_e^T z+c_e=\pm z_i\pm z_j+c_e .
$$

Signs and offsets may vary by edge. For $H\ge2$ and $b\ge0$, count integer vectors with

$$
 |z_i|\le H,\qquad 1\le|f_e(z)|\le H,\qquad
 \prod_{e\ni i}|f_e(z)|=C D_i,\qquad 1\le D_i\le H^b.
$$

Here $C,D_i$ are positive integers that may depend on the vector. Fix one choice per vector. All bounds are uniform in the offsets. Graph size and all other parameters are fixed before the height tends to infinity.

**Lemma.** The number of vectors is $O_{N,b,\delta,\varepsilon}(H^{R(N)+202(1+b)/\delta+\varepsilon})$.

## Records and exceptional primes

Use a tree of finite candidate sets, starting with all solutions in the box. At each node partition by discrete records, using fixed choices when several records work for one solution. The construction may enumerate an entire candidate set. It is a counting argument with no claim of computational efficiency.

Let $V$ be the real span of differences of vectors at a nonempty node and let $r=\dim V$. Rank zero ends a branch. Otherwise take $r$ independent differences as columns of a matrix $B$. Mark primes dividing a fixed nonzero maximal minor of $B$. For every group of edge forms with independent linear parts on $V$, also mark the primes dividing one nonzero full row rank minor of their matrix on $B$. Make these choices deterministically from the node. Retain earlier marks, including primes already recorded.

The number of steps on any path will be bounded in terms of the fixed parameters. The marked primes then all divide a known integer $M\le H^{O(1)}$, since the entries of $B$ are bounded by $2H$ and each record introduces primes of bounded product on this scale. The number of positive integers at most $H$ supported on those primes is $H^{o(1)}$. Indeed for any fixed $\theta>0$ it is at most

$$
                  H^\theta\prod_{p\mid M}(1-p^{-\theta})^{-1}.
$$

The product is $H^{o(1)}$ since $\omega(M)!\le M$ implies $\omega(M)=o(\log H)$, with $\omega$ counting distinct prime factors. Take $\theta$ arbitrarily small. For the same reason, attaching one of finitely many labels to each prime of a recorded integer costs $H^{o(1)}$ choices. All such estimates are uniform over the earlier records.

Give a recorded positive integer $m$ weight $1/m$. The sum of these weights over $m\le H^{O(1)}$ is $O(1+\log H)$. Use absolute values for signed records, with weight one at zero. Indices, signs and choices of marked-prime parts cost only $H^{o(1)}$ and carry weight one. At bounded depth the sum of products of weights over the leaves is $H^{o(1)}$. We call the negative base-$H$ logarithm of a path weight its cost. A bound $A$ on that cost gives at most $H^{A+o(1)}$ leaves. This avoids recording real numbers.

## A rank estimate for a set of primes

At a fixed node and for one solution, take any set $U$ of unmarked primes. Write $h_p=v_p(C)$, $a_{ep}=v_p(|f_e(z)|)$ and

$$
 L=\sum_{p\in U}h_p\log_H p,\qquad w_e=\sum_{p\in U}a_{ep}\log_H p.
$$

The edge weights lie in $[0,1]$ and sum to between $L$ and $L+b$ at every vertex. Write $P$ for orthogonal projection onto $V$ and $t_e=\|P u_e\|^2\le2$. The matrix $\sum_e w_e u_e u_e^T$ has these incident sums on the diagonal. Its off-diagonal part has squared Frobenius norm $2\sum_e w_e^2\le N(L+b)$ by simplicity. Taking the inner product with $P$ gives

$$
                 \sum_e w_e t_e\ge rL-\sqrt{rN(L+b)} .
$$

For each $p$ view the exponents $a_{ep}$ as edge multiplicities. While some degree exceeds $h_p$, remove a copy incident to such a vertex. Each removal consumes at least one unit of initial excess, so at most $\sum_i v_p(D_i)$ copies are removed. Call the remaining multiplicities $c_{ep}$. The total loss in the preceding trace is at most $2Nb$.

Let $s_p$ be the rank on $V$ of all linear parts of forms divisible at this solution by $p$. The matrix $\sum_e c_{ep}u_eu_e^T$ has operator norm at most $2h_p$ by $(v_i\pm v_j)^2\le2(v_i^2+v_j^2)$. Its compression to $V$ has rank at most $s_p$. Bounding its trace and summing gives

$$
       2\sum_{p\in U}s_p h_p\log_H p
            \ge rL-\sqrt{rN(L+b)}-2Nb.                 \tag{1}
$$

Only a single congruence modulo $p$ per independent form will be recorded. Multiplicities matter in this averaging step even though the recorded moduli will be squarefree.

## Recovering the vector at small remaining weight

Take $U$ to be all remaining unmarked primes. Suppose $rL\le K N(1+b)$. Retain the edges with $w_e\le2(L+b)/(\delta N)$. The incident sums show that each vertex retains degree at least $\delta N/2$, including the case $L+b=0$. There are at most $2/\delta$ connected components. Record the retained graph and one vertex coordinate per component.

These coordinates and all retained affine forms distinguish points, since the signs are units and one can proceed along spanning trees. On the current affine span it therefore suffices to supplement the coordinates by at most $r$ retained forms of suitable rank. Record their signs, marked-prime parts and remaining positive factors. The vector is unique and the cost is at most

$$
          2/\delta+2r(L+b)/(\delta N)\le 2(1+K)(1+b)/\delta .
$$

## Squarefree moduli and dimension descent

Hold $B,V,r$ fixed for one round. Take $U$ to be all unmarked primes. While $rL>100N(1+b)$, the right side of (1) exceeds $4rL/5$. Indeed $L>100(1+b)$, the square root is at most $0.101rL$, and $2Nb<0.02rL$. There is a prime dividing $C$ with $s_p>2r/5$. Select it, mark it and update $U,L$ without changing $V$. End the round when the product $Q$ of selected primes first reaches $H^4$ or when the small-weight condition is reached. Each prime is at most $H$ and there are only finitely many. We have $Q\le H^5$.

Record $Q$ as one integer. For each prime dividing it record $s=\lceil2r/5\rceil$ independent linear parts on $V$ whose affine forms vanish modulo $p$ at the chosen solution. The order of selection is immaterial. This costs at most five plus the negligible label count. If $Q<H^4$, finish at once using the preceding recovery with $K=100$ on the original affine span and the updated marks. Otherwise start a new node with the candidates sharing the record.

Let $B'$ have as columns $r'$ independent differences at this child, with $r'$ the child dimension. Write $B'=BA$. At each $p\mid Q$ the entries of $A$ are integral at $p$ by the chosen coordinate minor of $B$. The $s$ recorded rows $u_e^T B$ are independent modulo $p$ by the marks. Complete them by coordinate rows to an invertible row transformation over $\mathbb Z_p$. Applied to $A$, its first $s$ rows are divisible by $p$, since each column of $B'$ is a difference and the offsets cancel. Thus each maximal minor of $A$ has valuation at least $(s+r'-r)_+$. The same holds for $B'$ by Cauchy-Binet, including after undoing the transformation.

If $r'\ge5r/6$, take a nonzero maximal minor of $B'$. Its absolute value satisfies

$$
          H^{4(s+r'-r)}\le Q^{s+r'-r}\le r'!(2H)^{r'} .
$$

Yet $4(s+r'-r)-r'\ge 3r'-12r/5\ge r/10$, a contradiction for large $H$. Therefore $r'<5r/6$. There are at most $\lceil\log_{6/5}N\rceil+1$ rounds. The small-weight step occurs at most once. This proves the asserted bound by the record weights, absorbing bounded heights in the implied constant.

## A uniqueness fact on the positive axis

Two positive lists of length $a$ with equal sums of any $a$ distinct positive integer powers coincide as multisets. [Melanova, Sturmfels and Winter, Proposition 24](https://arxiv.org/pdf/2106.13981#page=12) prove this also for nonnegative entries. For a direct argument, let $D(t)$ be the difference of the numbers of entries at most $t$. Its total variation is at most $2a$ and it starts and ends at zero. Ignoring intervals where it vanishes, the number $q$ of sign changes is at most $a-1$ if $D$ is nonzero. Each change uses at least two units of variation, and the endpoints cost at least two more.

Choose one positive separator at each sign change, allowing a jump point itself. From any $q+1$ of the given exponents $e$ form a nonzero linear combination of $t^{e-1}$ vanishing at these separators by solving $q$ homogeneous equations. Descartes' rule gives at most $q$ positive roots with multiplicity. Hence all these roots are simple and there are no others. Adjust the sign to obtain a polynomial $P$ with $D P\ge0$ almost everywhere and strict inequality on an interval. Yet $\int_0^\infty D(t)P(t)\,dt=0$ by the moment equalities, a contradiction.

## One omitted power

Let $x,y$ be ordered lists of $k\ge2$ positive integers at most $X$ with equal sums of powers $1$ through $k$ except possibly $m=k-d$, where $0\le d<k$. Suppose the multisets differ. Write $F,G$ for the two monic root polynomials, and put

$$
 \Delta=\sum_i(x_i^m-y_i^m),\qquad a=-\Delta/m,\qquad F^*(t)=t^k F(1/t)
$$

with $G^*$ defined similarly. Newton's identities give $\Delta\ne0$. Formal logarithms give

$$
                  F^*(t)\equiv G^*(t)\exp(a t^m)\pmod{t^{k+1}} .
$$

In particular $a$ is the nonzero integer leading coefficient of $F-G$, of degree $d$. If $C$ is the positive content of $F-G$, then $|a|$ divides $k!C$ by clearing the factorials. Also $|[T^{d-j}]\,(F-G)|\ll_k |a|X^j$ by the same expansion, using $|a|\ll_k X^m$.

No value is shared. Canceling a single common entry would leave $k-1$ moments for lists of length $k-1$, forcing equality by the uniqueness fact. Thus for every root $v$,

$$
               1\le |F(v)-G(v)|/C\ll_k X^d .
$$

When $d=0$ the quotient equals one. These numerators are precisely the products of incident absolute differences on the complete bipartite graph of the $2k$ positions. Take $\delta=1/2$, $b=d$ and $H=A_k X$ with $A_k$ sufficiently large. This handles all $d$ including $m=1$ without a separate count for common roots.

## Odd powers

Consider $n=2k+2$ integers $|z_i|\le X$ with $\sum_i z_i^{2j-1}=0$ for $1\le j\le k$. Let $F$ be their monic root polynomial. Newton's identities kill all odd elementary symmetric functions of index below $2k+1$. Hence

$$
                      F(T)-F(-T)=2aT
$$

with $a=F'(0)$. The list splits into opposite pairs exactly when $a=0$, since then $F$ is even and zero also has even multiplicity if present. Otherwise there are no opposite nonzero roots and at most one zero. Evaluation at the negative of a nonzero root, followed by division by twice that root, gives

$$
                       \prod_{j\ne i}|z_i+z_j|=|a|.
$$

At zero the same formula follows by differentiation. Use the complete graph with no loops, $b=0$, $\delta=1/2$ and $H=2X$.

## Finite checks

Run the following in the code directory with Python 3 and assertions enabled.

```
python -B sum-smoke.py
```

The script groups lists by their retained moments and checks the content and product formulas. For four terms and height eight it finds 288 ordered off-diagonal pairs when the fourth moment is omitted. It also checks signed odd moments, including a single zero, and finds 120 unpaired sextuples at height five for degrees one and three. The program is shared across the product arguments. Its enumerations test the reductions to products. None verifies an asymptotic bound.
