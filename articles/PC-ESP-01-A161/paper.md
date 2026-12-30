# Lattice indices and a sharper logarithmic exponent for exceptional power sums

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A161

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

**Theorem.** Choose an integer $J\ge1$ and $0<\eta\le1/4$. Write $\Delta=1/J$, $q=(1-\eta)/2$ and

$$
 \lambda=\log\frac{2+\Delta}{2+\Delta-q},\qquad
 A=1+\frac{\log(2NJ^2)}{\lambda}
       +\frac{2(1+b)}{\delta}\left(1+16J\eta^{-2}\right).
$$

Then the number of vectors is $O_{N,b,\delta,J,\eta,\varepsilon}(H^{A+\varepsilon})$ for every $\varepsilon>0$. Logarithms with no indicated base are natural. For bounded $b$ and $\delta$ bounded away from zero, take $J=\lceil(\log N)^{1/4}\rceil$ and $\eta=1/J$ for sufficiently large $N$. This gives the exponent

$$
            \frac{\log N}{\log(4/3)}
                       +O_{b,\delta}((\log N)^{3/4}).
$$

The proof records squarefree products in order of prime size. Retaining the covolume of the difference lattice allows fractional progress even when the dimension does not drop. The initial reductions overlap with [companion note PC-ESP-01-A159](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A159/paper.md) and [companion note PC-ESP-01-A160](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A160/paper.md). We give them here to specify all hypotheses.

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

## Selecting primes by size

Partition primes up to $H$ by $\log_H p\in(u-\Delta,u]$ for $u=i\Delta$ with $1\le i\le J$. Use (1) in each interval on its own unmarked primes. Call an interval active if its weight satisfies $rL>16\eta^{-2}N(1+b)$. In an active interval the square root in (1) is at most $\eta rL/2$, since $L>1+b$, and $2Nb<\eta rL/2$. Thus at least one unmarked prime dividing $C$ has $s_p>qr$. If no interval is active, finish by the small-weight argument with $K=16J\eta^{-2}$.

Use the first active interval. With $V$ fixed, call an unmarked prime in that interval eligible if it divides $C$ and has $s_p>qr$. Start with the largest eligible prime and extend to an inclusion-maximal subset whose product $Q$ satisfies $w=\log_H Q\le u$. If $w<u/2$, every remaining eligible prime would have logarithm at most $w$ and would fit. Thus either $w\ge u/2$ or all eligible primes have been taken. Record $Q$ and, for each prime dividing it, $\lceil qr\rceil$ independent forms on $V$ vanishing at the solution modulo that prime. Mark these primes. If all eligible primes were taken, (1) implies that the interval is now inactive, even with the old $V$.

Along the path of any one vector the order of the intervals used is nondecreasing. Indeed the witness integers are fixed for this vector, marks persist, and $r$ cannot increase. The product of all recorded $Q$ on this path divides $C\le H^{N-1}$. There are therefore at most $2NJ$ steps with $w\ge u/2$, and at most $J$ others. This proves the bounded-depth property required for counting. For every interval except the first, each nonempty record also has $w>u-\Delta$. For the first we have $w>0=u-\Delta$.

## The index when rank changes

For a node let $\Lambda$ be the integer lattice generated by all its differences. Put $\nu=\log_H\operatorname{covol}(\Lambda)$, using Euclidean volume in its span and covolume one at rank zero. Since $\Lambda$ is integral and contains $r$ independent differences of length at most $2\sqrt N H$,

$$
           0\le\nu\le(1+\rho)r,\qquad \rho=\log_H(2\sqrt N).
$$

Let primes on symbols indicate the child of a record $Q$ and put $d=r-r'$. Adjoin $d$ differences from the parent to a basis of $\Lambda'$ to obtain a basis for a full rank sublattice $\Gamma\subseteq\Lambda$. The added columns are short as above. Hence

$$
       [\Lambda:\Gamma]\operatorname{covol}(\Lambda)
          \le\operatorname{covol}(\Lambda')(2\sqrt N H)^d .
$$

For every $p\mid Q$ the recorded rows retain rank $s=\lceil qr\rceil$ on $B$ modulo $p$. They therefore have this rank on any lattice basis of $\Lambda$, since the columns of $B$ are in $\Lambda$. In parent basis coordinates complete the rows to an invertible matrix over $\mathbb Z_p$. After this transformation the first $s$ rows of the child columns vanish modulo $p$ because the affine offsets cancel in differences. Expanding the determinant with the $d$ extra columns gives $v_p([\Lambda:\Gamma])\ge(s-d)_+$. Since $Q$ is squarefree,

$$
              \nu'-\nu\ge(qr-d)_+w-(1+\rho)d.             \tag{2}
$$

This comparison does not assume that a child lattice is saturated in its span.

## A potential adapted to the current interval

At a step with upper endpoint $u$ use $T_u=(1+u+\rho)r-\nu$. Then $ur\le T_u\le(1+u+\rho)r$. Compute the child's value first with the same $u$. By (2),

$$
      T_u-T'_u\ge ud+(qr-d)_+w\ge qrw .
$$

For positive child rank this yields

$$
 \begin{aligned}
 \log(T_u/T'_u)
     &\ge -\log(1-qw/(1+u+\rho))\\
     &\ge \log\frac{1+w+\Delta+\rho}{1+(1-q)w+\Delta+\rho}
      \ge \lambda_\rho w,\\
 \lambda_\rho&=\log\frac{2+\Delta+\rho}{2+\Delta+\rho-q}.
 \end{aligned}
$$

Indeed $u\le w+\Delta$, and as a function of $w$ the logarithm in the second line vanishes at zero and has positive decreasing derivative. Its chord on $[0,1]$ gives the last bound.

If the next interval has upper endpoint $v\ge u$, the change of potential at the same node multiplies it by at most $v/u$ because $T_u\ge ur$. These factors telescope to at most $J$. The initial potential is at most $(2+\rho)N$ and the final positive one is at least $1/J$. Summing gives total cost of positive-rank steps at most

$$
             \frac{\log((2+\rho)NJ^2)}{\lambda_\rho}
                =\frac{\log(2NJ^2)}{\lambda}+o(1).
$$

A step ending in rank zero costs at most one. Adding the small-weight cost when needed proves the theorem. The choice of parameters in the asymptotic statement uses $\lambda=\log(4/3)+O(\eta+1/J)$. The argument gives no constant exponent independent of $N$.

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

Thus in either application, for fixed $d$ in the first, the exceptional count has an admissible height exponent $(\log k)/\log(4/3)+O_d((\log k)^{3/4})$ as $k$ grows. The count itself always takes $X$ to infinity at fixed $k$.

## Comparison with earlier estimates

For the omitted highest power, [Vaughan and Wooley, Theorem 1](https://www.math.purdue.edu/~twooley/publ/1997%20svmt.pdf#page=1) give the exponent $\min_l(l+k/l)$ for $k$ terms per side, minimizing over integers $1\le l\le k$ for $k\ge4$. For $0\le d<k/2$ and $k\ge3$, [Wooley, Theorem 1.1](https://arxiv.org/pdf/2107.12238#page=2) gives the exponent

$$
 \min_{2\le l\le k}\left(l+\frac{k}{l}+
                        \sum_{i=1}^{l}\max(d-i+1,0)\right).
$$

For the signed odd-power system, [Wooley, Theorem 1.1](https://arxiv.org/pdf/2601.05121#page=2) gives in particular $\sqrt{8k+9}-1$. Each comparison allows an arbitrarily small exponent loss. These papers already exploit multiplicative constraints. For the omitted first power [Wooley's subsystem estimate](https://arxiv.org/pdf/2610.05515#page=1) concerns the full moment in a wider range. Our large-order comparisons concern the off-diagonal part with $d$ fixed or small relative to $k$. They do not determine the optimal exponent or the existence of exceptional solutions at any given order.

## Finite checks

Run the following in the code directory with Python 3 and assertions enabled.

```
python -B sum-smoke.py
```

The script groups lists by their retained moments and checks the content and product formulas. For four terms and height eight it finds 288 ordered off-diagonal pairs when the fourth moment is omitted. It also checks signed odd moments, including a single zero, and finds 120 unpaired sextuples at height five for degrees one and three. The program is shared across the product arguments. Its enumerations test the reductions to products. None verifies an asymptotic bound.
