# Squarefree congruences and a logarithmic counting exponent for equal products

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A159

Let $G$ be a simple graph on $N\ge2$ vertices of minimum degree at least $\delta N>0$. Give each edge $e=ij$ an integral affine form

$$
             f_e(z)=u_e^T z+c_e=\pm z_i\pm z_j+c_e .
$$

Signs and offsets may vary by edge. For $H\ge2$ and $b\ge0$, count integer vectors with

$$
 |z_i|\le H,\qquad 1\le|f_e(z)|\le H,\qquad
 \prod_{e\ni i}|f_e(z)|=C D_i,\qquad 1\le D_i\le H^b.
$$

Here $C,D_i$ are positive integers that may depend on the vector. Fix one choice per vector. All bounds are uniform in the offsets. At $b=0$ all incident products are equal. Graph size and all other parameters are fixed before the height tends to infinity.

**Theorem.** Take $b=0$. For every $\varepsilon>0$ the number of such vectors is

$$
 O_{N,\delta,\varepsilon}\left(H^{5(\lceil\log_{6/5}N\rceil+1)+202/\delta+\varepsilon}\right).
$$

For example, one may delete at most one cell in each row and column of an $n$ by $n$ array of absolute sums and differences with offsets, treating missing cells as ones. The bipartite graph has $N=2n$ and $\delta\ge1/4$ for $n\ge2$. A one-part complete graph is also allowed. We give the rank calculation with nonnegative $b$ to make explicit where exact equality is used. See [companion note PC-ESP-01-A160](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A160/paper.md) for the application with variable factors and [companion note PC-ESP-01-A161](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A161/paper.md) for a sharper coefficient obtained by retaining lattice indices.

## Ideal equal sums of powers

Consider ordered lists $x,y\in\{1,\ldots,\lfloor H\rfloor\}^n$ with equal power sums of degrees $1,\ldots,n-1$. The diagonal consists of pairs with identical multisets. Off the diagonal the monic polynomials with these two root lists differ by a nonzero integer constant, by Newton's identities. Evaluating at every root shows that the array $|y_i-x_j|$ has no zero and that every row and column product is the absolute value of this constant. Repetitions within one list cause no problem.

For $n\ge4$ the classical exponent from [Vaughan and Wooley, Theorem 1](https://www.math.purdue.edu/~twooley/publ/1997%20svmt.pdf#page=1) is $\min_{1\le l\le n}(l+n/l)$ over integral $l$, up to an arbitrarily small loss. Their argument already uses the product structure. Small orders can have much sharper individual bounds. Throughout, an estimate for the number of off-diagonal pairs gives no existence result.

The complete bipartite graph on the positions gives $\delta=1/2$, so the exponent here is $5(\lceil\log_{6/5}(2n)\rceil+1)+404+\varepsilon$, logarithmic in $n$. The proof has no need for distinct coordinates, distinct edge values or squarefree products.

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

## Finite checks

Run the following in the code directory with Python 3 and assertions enabled.

```
python -B sum-smoke.py
```

The script groups lists by their retained moments and checks the content and product formulas. For four terms and height eight it finds 288 ordered off-diagonal pairs when the fourth moment is omitted. It also checks signed odd moments, including a single zero, and finds 120 unpaired sextuples at height five for degrees one and three. The program is shared across the product arguments. Its enumerations test the reductions to products. None verifies an asymptotic bound.
