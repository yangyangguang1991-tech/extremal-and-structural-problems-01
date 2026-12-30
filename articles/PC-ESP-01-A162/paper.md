# A uniform saving for sums of powers with one lower degree omitted

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A162

Let $k\ge4$, $1\le m<k$. Count ordered pairs of lists of $k$ positive integers at most $H$ such that

$$
             \sum_i x_i^j=\sum_i y_i^j
                    \qquad (1\le j\le k,\ j\ne m).
$$

Let $U$ count the pairs with different multisets. Set

$$
     s=\lfloor(k+2)/2\rfloor,\qquad t=k+2-s,\qquad
     g=st/k,\qquad \tau=2/g .
$$

**Theorem.** For every $\varepsilon>0$,

$$
                  U\ll_{k,\varepsilon}H^{k-1+\tau+\varepsilon}.
$$

Here $g\ge9/4$ for $k\ge4$, so the saving before the arbitrarily small loss is at least $1/9$ and tends to one. The full count is $k!H^k+O_{k,\varepsilon}(H^{k-1+\tau+\varepsilon})$, since lists with a repetition give only $O_k(H^{k-1})$ diagonal pairs.

[Wooley, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/2107.12238#page=2) treat an important range of omitted exponents. [Vaughan and Wooley, Theorem 1.3](https://www.math.purdue.edu/~twooley/publ/non.pdf#page=4) treat omission of the penultimate degree. [Wooley's subsystem theorem](https://arxiv.org/pdf/2610.05515#page=1) for omission of degree one bounds the full moment. A full-moment upper bound of size $H^{k+\varepsilon}$ alone does not bound the exceptional part with a power saving. For comparison see [companion note PC-ESP-01-A161](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A161/paper.md) for a sharper large-order estimate near the top degree and [companion note PC-ESP-01-A163](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A163/paper.md) for arbitrary positive powers. The translation argument here uses $m<k$ essentially. The omitted highest degree is the classical setting of [Vaughan and Wooley, Theorem 1](https://www.math.purdue.edu/~twooley/publ/1997%20svmt.pdf#page=1).

## A uniqueness fact on the positive axis

Two positive lists of length $a$ with equal sums of any $a$ distinct positive integer powers coincide as multisets. [Melanova, Sturmfels and Winter, Proposition 24](https://arxiv.org/pdf/2106.13981#page=12) prove this also for nonnegative entries. For a direct argument, let $D(t)$ be the difference of the numbers of entries at most $t$. Its total variation is at most $2a$ and it starts and ends at zero. Ignoring intervals where it vanishes, the number $q$ of sign changes is at most $a-1$ if $D$ is nonzero. Each change uses at least two units of variation, and the endpoints cost at least two more.

Choose one positive separator at each sign change, allowing a jump point itself. From any $q+1$ of the given exponents $e$ form a nonzero linear combination of $t^{e-1}$ vanishing at these separators by solving $q$ homogeneous equations. Descartes' rule gives at most $q$ positive roots with multiplicity. Hence all these roots are simple and there are no others. Adjust the sign to obtain a polynomial $P$ with $D P\ge0$ almost everywhere and strict inequality on an interval. Yet $\int_0^\infty D(t)P(t)\,dt=0$ by the moment equalities, a contradiction.

Consequently the two lists in an exceptional pair share no value. Removing a common entry would leave $k-1$ moments for lists of length $k-1$.

## The content of a polynomial difference

Put $F(T)=\prod_i(T-x_i)$ and $G(T)=\prod_i(T-y_i)$. Write $F^*(t)=t^k F(1/t)$ and likewise for $G$. With $a=-\sum_i(x_i^m-y_i^m)/m$, formal logarithms give

$$
       F^*(t)\equiv G^*(t)\exp(a t^m)\pmod{t^{k+1}} .
$$

Thus $a$ is the nonzero integer leading coefficient of $F-G$. Its positive content $C$ satisfies $C\mid |a|$, $|a|\mid k!C$ and $|a|\ll_k H^m$, by clearing the factorials. For every prime dividing $C$, reduction gives identical root multisets. Take a perfect matching modulo this prime, using positions even when equal values recur. Since no cross difference is zero, every such prime is at most $H$.

Write $\operatorname{rad} C$ for the product of its distinct prime factors. First suppose $\operatorname{rad} C\le H^\tau$. Then $a$ has at most $H^{\tau+o_k(1)}$ possibilities. For each radical, the number of primes is $o_k(\log H)$ since the factorial of that number is at most the radical. The number of possible $C\ll_k H^m$ supported on those primes is bounded, for any $\theta>0$, by

$$
                  O_{k,\theta}(H^{m\theta})\prod_{p\mid C}(1-p^{-\theta})^{-1}
                    \le H^{m\theta+o_k(1)} .
$$

Take $\theta$ arbitrarily small. Each content determines $a$ up to a signed divisor of $k!$.

Fix $a$ and $x_1,\ldots,x_{k-1}$ and put $z=x_k$. Define

$$
   \prod_{i<k}(1-x_i t)\exp(-a t^m)\equiv\sum_{\ell=0}^k b_\ell t^\ell
             \pmod{t^{k+1}},\qquad
   B(T)=\sum_{\ell=0}^{k-1} b_\ell T^{k-1-\ell}.
$$

Then $G(T)=(T-z)B(T)+b_k$. Here $b_k\ne0$ since $z$ cannot be shared. For any root $y$ of $G$,

$$
                   (y-z)k! B(y)=-k! b_k .
$$

Both factors are integers and the known right side has size $O_k(H^k)$. Enumerate its signed divisors as possible values of $k!B(y)$. The monic polynomial $B$ has degree $k-1$, so each such value gives at most $k-1$ choices for $y$ and then determines $z$ and $G$. The divisor bound gives $H^{k-1+\tau+o_k(1)}$ pairs here.

## Recording differences

We may now assume $\operatorname{rad} C>H^\tau$. Merge equal values, retaining multiplicities and signs. If at most $2k-2$ distinct values remain, fix all but at most $k-1$ of them, leaving as many undetermined as possible. For $l\le k-1$ unknowns choose any $l$ equations. Their Jacobian is nonsingular by Descartes' rule on the distinct positive nodes, after removing the row factors $j$ and signed column multiplicities. The points are isolated, even if the system has other positive-dimensional components. Bezout bounds their number by $O_k(1)$. This gives $O_k(H^{k-1})$ in total.

Otherwise the values are all distinct, or exactly one value occurs twice. Choose $s$ positions on one side and $t$ on the other. In the repeated case put the repetition on the first side by interchanging lists, and always select both its positions. The unselected $k-2$ values are distinct. Record all selected values relative to one selected origin, identifying the repeated value. There are $d=k+1$ differences in the distinct case and $d=k$ in the repeated case.

Each such record comes from at most $O_k(1)$ pairs. Indeed the unknowns are the origin and the $k-2$ unselected values. Divide each Jacobian row by $j$. A nonzero left null vector would give a nonzero polynomial $P$ of degree at most $k-1$ missing the term of degree $m-1$. Its values at the unselected nodes vanish, and the column for translation gives zero for the signed sum of $P$ on the selected positions, with multiplicity. Extending the sum to both lists,

$$
            0=\sum_i(P(x_i)-P(y_i))=-ma\,[T^m]P .
$$

Thus the term of degree $m$ is also absent. Descartes' rule allows at most $k-3$ distinct positive zeros, a contradiction. The isolated point bound applies again.

## Choosing the modulus and the positions

Multiply distinct primes of $C$ until the product $R$ first reaches $H^\tau$. Set $\lambda=\log_H R$ and $\mu=\max_{p\mid R}\log_H p$. Since discarding the largest prime leaves a product no larger than the one before the final step,

$$
           \tau\le\lambda\le\tau+1,\qquad \lambda-\mu<\tau.
$$

For each $p\mid R$ write $e_p$ for the number of matching edges retained at both ends and set $G_*=\sum_{p\mid R}e_p\log_H p$. We can choose one block of positions with

$$
                G_*\ge\max\{g\lambda,\ 2\lambda+(s-2)\mu\}.
$$

Indeed fix any allowed first block and choose the second block uniformly. Each matching retains $st/k$ edges on average. Alternatively take the second block containing all $s$ partners for a largest prime. Every other matching retains at least $s+t-k=2$ edges. Use whichever construction gives the larger bound. This argument remains valid for the two positions of a repeated value.

For each prime the retained congruences have rank $e_p$ on the difference variables. Before merging, the edges form a matching. Merging the one possible pair on the same side yields a forest, since their partners are distinct and all other edges are disjoint. The incidence equations of a forest are independent over every field, by removing leaves. Setting the origin to zero preserves the rank because all equations annihilate constant vectors.

## Lattice count and the saving

Let $\Lambda$ be the lattice in $\mathbb Z^d$ defined by these homogeneous congruences, and let $W$ be the real span of its points in $[-H,H]^d$. Put $\ell=d-\dim W$. Then

$$
 \#(\Lambda\cap[-H,H]^d)\ll_d H^{d-B_*},\qquad
 B_*=\ell+\sum_{p\mid R}(e_p-\ell)_+\log_H p
         \ge \ell+\max(0,G_*-\ell\lambda).
$$

In fact $A=W\cap\mathbb Z^d$ is primitive, hence has rank $d-\ell$ modulo every prime. Restriction loses at most $\ell$ independent equations per prime. The Chinese remainder theorem on a basis of $A$ gives index at least $\prod_{p\mid R}p^{(e_p-\ell)_+}$ for $A\cap\Lambda$ in $A$. This also bounds the covolume from below. There are $d-\ell$ independent vectors of length at most $\sqrt d H$ in this intersection. Their parallelepiped gives covering radius $O_d(H)$. The Voronoi cells centered at the counted points have disjoint interiors and fit in a ball of radius $O_d(H)$ in $W$. Comparing volumes proves the estimate, with the zero-dimensional case immediate.

We need $B_*-(1+\lambda)\ge1-\tau$. For $\ell=0$ the left side is at least $(g-1)\tau-1=1-\tau$. For $\ell=1$ it is at least $(g-2)\tau=2(1-\tau)$. For $2\le\ell<s$ it is at least

$$
        (\ell-1)(1-\lambda)+(s-2)\mu
            \ge(\ell-1)(1-\lambda+\mu)\ge1-\tau .
$$

For $\ell\ge s\ge3$ use $2-\lambda\ge1-\tau$. This accounts for all ranks without enumerating the possible spans $W$.

There are at most $(k!)^{\omega(R)}=H^{o_k(1)}$ matching choices for each $R$, and only boundedly many position and multiplicity patterns. Since $d\le k+1$, summing over $R$ costs at most

$$
          H^{k-1+\tau+o_k(1)}\sum_{R\le H^{1+\tau}}\frac1R .
$$

Absorbing the logarithm proves the theorem. This proof uses only the existence of primewise matchings. It does not assume a single matching modulo their product.

## Finite checks

Run the following in the code directory with Python 3 and assertions enabled.

```
python -B sum-smoke.py
```

The calculation at height $32$ tests a lower-degree omission in the theorem. For $k=4$ and $m=3$ it gives $24,480$ ordered pairs with different multisets. For example, $(2,7,21,21)$ and $(1,9,18,23)$ have equal sums in degrees $1,2,4$. Their polynomial difference is $-48T$ plus a constant and has content $48$. Group sorted quadruples by their three retained moments. For each pair of distinct quadruples in a group, multiply the two multinomial counts and double the result for the two orders.

At height eight the fourth-degree omission gives $288$ ordered exceptions. This checks the product identity outside the range $m<k$. The signed tests for degrees one and three give $120$ unpaired sextuples at height five. The finite checks illustrate the algebraic reductions. The lattice and rank arguments hold for arbitrary height.
