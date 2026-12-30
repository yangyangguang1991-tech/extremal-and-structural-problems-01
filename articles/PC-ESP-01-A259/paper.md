# Several simultaneous omissions in stationary polytopes and the optimal rate for separated binary blocks

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A259

A family of disjoint sets of ring sites permits several states to be missing at once. This yields

$$
 \limsup_{d\to\infty} n_d(S_d)^{1/d}\le224^{1/8}<2.
$$

We optimize the exponential rate among the separated blocks with fully specified words defined here and give mixed constructions for the residue classes modulo eight.

## The polytope problem

Write $S_d=\{3,\ldots,d-1\}$. In [Pineda-Villavicencio, Problem 1.10](https://arxiv.org/pdf/2612.14887#page=4), $n_d(S_d)$ is the smallest vertex count of a Minkowski indecomposable $d$-polytope with some triangular two-face and all its proper faces of dimension at least three decomposable. Indecomposability means every summand is a translate of a nonnegative multiple of the polytope. [The source construction in Section 5](https://arxiv.org/html/2612.14887v1#S5) uses Laplacians of a cycle and its complement and has $2^d-d$ vertices. We keep the two outgoing options per state and allow a controlled loss of states. All bounds on the number of vertices of general polytopes below are upper bounds.

## Separated blocks

Take a cycle $P=\mathbb Z/r\mathbb Z$, $r\ge5$, and nonempty disjoint blocks of its sites. Within each block all cyclic distances are at least three. For each block $B$ of size $b$ choose $m\ge1$ distinct binary words on $B$ of weight at least three and mutual Hamming distance at least two. Each word $c_a$ gives an additional state $a$. Denote the set of additional states by $T$, take $N=P\sqcup T$ and put $d=r+|T|$.

At ring site $j$, option zero reaches its two neighbors and option one reaches all other ring sites except $j$ itself. For $j\in B$ add $a$ to the destinations in option $1-c_a(j)$ for each word in that block. At any additional state the two options reach $\{0,1\}$ and $P\setminus\{0,1\}$ respectively. The total union is strongly connected.

Let $b_i$ be the ring word equal to one precisely on the neighbors of $i$. On $B\setminus\{i\}$ the restrictions of $c_a$ and $b_i$ differ in at least two places. Indeed, if $i\in B$, the first has at least two ones left and the second is zero. Otherwise the first has at least three ones and the second has at most one.

On the ring alone any set $J$ of size between two and $r-2$ is seen in both options by at least two outside ring states. For two adjacent points take the two exterior neighbors. At distance two take the nonshared neighbors, and at larger distances take one neighbor of each. In every case each chosen point is adjacent to exactly one of the two. For $|J|\ge3$, at least two outside points touch $J$ since the cycle stays connected on removing one vertex. Neither touches all of $J$. At size $r-1$ the unique outside point has both options into $J$.

In a policy using only the ring arcs, a nonempty closed set thus misses at most one ring site. Its unique terminal class has size at least $r-1$. Each additional state reaches this class in either option. Consequently the full graph still has a unique terminal class containing at least these ring sites.

If ring site $i$ is missing, every other ring site must choose the bit of $b_i$ to avoid it. By the two discrepancies just proved all additional states receive arcs from this class. They must all choose their unique option avoiding $i$. Conversely these choices leave no arc into $i$ and omit exactly this site. There are two such policies for each $i$, differing only at $i$.

With every ring site present, the missing additional states are exactly those with $w|_B=c_a$, at most one per block. The same test holds when a ring site is missing since the discrepancies preclude any match. Thus every state can be omitted.

## The stationary polytope

Let $N$ have $d$ states, with two nonempty sets $A_{j,0},A_{j,1}$ of possible destinations at each $j$, excluding $j$. A policy $w\in\{0,1\}^N$ includes all arcs $j\to i$ with $i\in A_{j,w_j}$. Suppose each policy has a unique terminal strongly connected component, the union of all options is strongly connected, and each state is absent from the terminal component of some policy. Form the columns and rational polytope

$$
 D_{j,s}=\sum_{i\in A_{j,s}}(e_j-e_i),\qquad
 Q=\{x\in\mathbb R_{\ge0}^{2d}:Dx=0,\ \mathbf1^\top x=1\}.
$$

Mix the two columns at each state in arbitrary nonnegative proportions summing to one. The resulting square matrix $M$ has column sums zero. Its positive-arc graph contains a policy graph, so all states can reach the same terminal class of that policy, giving a unique terminal class of the union. For $M^\top f=0$ each value is a weighted average of the values at destinations. The maximum and minimum propagate along arcs to the common class, hence agree. Thus $\operatorname{rank}M=d-1$. The matrix $I-M/d$ is nonnegative and column stochastic. Cesàro averages of iterates of a probability on the terminal class have an invariant limit along a subsequence. Positivity propagates along arcs, so its support is exactly the terminal class. Uniqueness follows by rank.

For $x\in Q$ put

$$
 C=\{j:x_{j,0}+x_{j,1}>0\},\qquad U=\{j:x_{j,0}x_{j,1}>0\}.
$$

Use the proportions of the two coordinates on $C$ and any choices elsewhere. The row masses are the invariant probability. All options of positive mass stay in $C$ and their union is strongly connected there. The positive columns have rank $|C|-1$ since already their mixtures restricted to $C$ have this rank. Adding the mass equation increases the rank by one, as witnessed by $x$. The minimal face is defined by fixing its zero coordinates, so its dimension is

$$
 (|C|+|U|)-|C|=|U|.
$$

In particular pure policies give precisely the vertices, by placing their unique probabilities in the chosen coordinates. Changing choices on missing states preserves that vertex, and choices on positive states can all be read from it. Strict mixing gives a positive point by the union hypothesis, proving $\dim Q=d$.

## Counting vertices

For fixed ring choices, ignore choices at missing additional states. A block contributes

$$
 L(b,m)=(2^b-m)2^m+m2^{m-1}=2^{b+m}(1-m/2^{b+1})
$$

possibilities when summed over its ring bits. These factors multiply, even if several states are absent. With $z$ unused ring sites the only remaining identifications are the $r$ disjoint pairs omitting a ring site. Hence

$$
 f_0(Q)+r=2^z\prod_B L(b_B,m_B).
$$

For a triangular face take a word $c_a$ and a site $j$ of its block. Fix the other sites of this block as in $c_a$, all other ring sites to zero, and all additional rows except $a$ to arbitrary bits. Fixing means setting the opposite coordinate to zero. The choices at $j,a$ are free. A single changed bit cannot remove both discrepancies with any $b_i$ after deletion of $i$. Thus no ring site disappears. Only $a$ can be missing by the weight and distance conditions. Its two choices merge precisely when $j$ matches the word. Every vertex of this face can be completed to a policy obeying the restrictions, since a missing row can be set arbitrarily. This gives exactly three vertices.

## Two tests for decomposability

We use the edge criterion in [Pineda-Villavicencio, Section 2.1](https://arxiv.org/pdf/2612.14887#page=6). A vertex map preserving edge directions has each edge difference a real multiple of the original. A polytope is indecomposable exactly when these maps are translations plus scalar multiples of the identity. The criterion works in the affine span, since after subtraction of a constant the values lie in the parallel linear span by edge paths.

**The whole body.** Subtract one value of such a map $\phi$ on $Q$. Following edges gives $D\phi(v)=0$ and $\mathbf1^\top\phi(v)=0$. For each coordinate $\ell$ the face $x_\ell=0$ is nonempty by choosing the other option. Its graph is connected, so $\phi_\ell$ is constant there, say $h_\ell$. Then $\phi(v)-h$ is supported on the positive coordinates of $v$ and has image $-Dh$ under $D$. At a vertex missing $i$, all supported columns vanish in row $i$. Every state can be missing, so $Dh=0$. The support rank at a vertex forces $\phi(v)-h$ to be a multiple of $v$ with scalar $-\mathbf1^\top h$, independent of $v$. This proves indecomposability.

**A face.** Take $C,U$ at a relative interior point of a face $F$. Call a state in $U$ stable if it has positive mass at every vertex of $F$. Two distinct stable states $a,b$ imply decomposability. For $\delta=e_a-e_b$ define $\Psi(v)$ by

$$
 D\Psi(v)=\delta,\qquad \mathbf1^\top\Psi(v)=0,\qquad
 \operatorname{supp}\Psi(v)\subseteq\operatorname{supp}v.
$$

At each vertex the supported columns span the zero-sum space on its positive states, containing $\delta$. With the mass row they are independent, giving a unique solution. At adjacent vertices the difference solves the homogeneous equations on the support of the midpoint, whose minimal face has dimension one. This gives a direction-preserving map.

If $\Psi(v)=h+\lambda v$, then $Dh=\delta$ and $h$ is supported on coordinates positive at all vertices. For each state in $U$ either option may be set to zero at some vertex by choosing its opposite and completing a policy from the allowed choices elsewhere on $C$. Since $C$ is closed the unique terminal class lies inside it, so the resulting vertex belongs to $F$. Thus $h$ can use only the unique options on $L=C\setminus U$. The square submatrix on these rows and columns is invertible if $L$ is nonempty. Extend a vector in its transpose kernel by zero on $U$. On $L$ it satisfies the averaging equation. Every point of $L$ reaches $U$ along fixed options up to the first hit, by strong connectivity on $C$. A nonzero extreme absolute value would propagate to $U$, impossible. Hence $\delta|_L=0$ forces $h=0$, also immediate for empty $L$. This contradicts $Dh=\delta$.

More generally, $s\ge2$ stable states give at least $s-1$ independent maps modulo translations and scaling. Use the differences to one fixed stable state as the right sides. Linearity and the same argument exclude any nonzero combination from the trivial maps. The dimension of the deformation cone modulo translations is thus at least $s$, counting scaling, since sufficiently small perturbations of the identity have positive edge multiples.

## Stability on proper faces

Let $3\le |U|\le d-1$ and $h=|U\cap P|$. If $C$ omits a ring site, every vertex of $F$ omits exactly this site, and all of $U$ is stable. Otherwise complete each vertex to a policy by respecting the unique choices on $C\setminus U$. The ring words lie in one coordinate cube of dimension $h$.

For $3\le h<r$, if fewer than two free ring states are stable, choose $h-1$ omissible free sites as $J$. Two ring sites outside $J$ see this set in both options. At least one is fixed and points to some $i\in J$. But in a vertex missing $i$ all other ring sites are present, a contradiction.

If $h=r$, some additional state is outside $U$ by properness. If it is outside $C$ no ring state can disappear. Otherwise its fixed option points to at least two ring states, both stable since that row is present whenever a ring state is missing.

For $h=2$, both free ring sites cannot be omissible. An outside fixed site seeing this pair in both options prevents omission of at least one. If the other site $i$ can disappear, then on deleting $i$ the ring words differ in at most one position. One agrees there with $b_i$, excluding any match with a block word. All additional states are stable when free, and at least one is free.

If $h=1$ and the free ring site can disappear, the same discrepancy argument applies and at least two additional states are free. If that site is stable, matches outside its block are fixed throughout the face. A constantly missing state lies outside $C$. Inside its block, the two possible words differ by one bit and can match at most one codeword between them. This leaves at least one stable free additional state. For $h=0$ all matches are fixed. These cases prove the required decomposability.

## The best rate in this class

For fixed $b$ the factor $L(b,m)^{1/(b+m)}$ decreases strictly with $m$. Indeed for $x=m/2^{b+1}$ both $-\log(1-x)/x$ and $m/(b+m)$ increase strictly. At $b=3$ there is only one word. At $b=4$ the four weight-three words are optimal, as the all-ones word precludes all four. At $b=5$ the sixteen words of weight at least three contain five disjoint adjacent pairs. Pair each weight-four word with the result of clearing the cyclic successor of its missing bit. The latter has two consecutive zeros identifying the original word. Thus at most eleven can be used, attained by all odd weights at least three.

For $b\ge6$, pairing along a fixed bit gives $m\le2^{b-1}$, so the rate is at least $2(3/4)^{1/38}$. Comparing the four cases reduces to

$$
 L(b,m)^8>224^{b+m}\qquad
 ((b,m)=(3,1),(5,11),(6,32)).
$$

These integer comparisons and $L(4,4)=224$ give $f_0(Q)+r\ge224^{d/8}$, with equality precisely when there are no unused sites and all blocks have parameters $(4,4)$. Since $r\le d$, this is sharp also at the exponential scale within the stated class. The single-omission estimate of [companion note PC-ESP-01-A258](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A258/paper.md) applies to a different class.

## Explicit dimensions and reproduction

Write $d=8q+u$, $q\ge3$, $0\le u<8$. Take $r=4q+u$ and the $q$ blocks $\{t+kq:0\le k<4\}$ for $0\le t<q$, with all four weight-three words. The cyclic gaps are at least $q$. This proves

$$
 n_d(S_d)\le224^q2^u-(4q+u).
$$

For $4\le u\le6$ take one extra block $(b,m)=(3,1)$, and for $u=7$ take $(4,3)$ with any three weight-three words. Set $r=4q+u-m$. In the original blocks use step $q+1$ in place of $q$, and add $\{q+k(q+1):0\le k<b\}$. The sites are disjoint by residues, the last original site is $4q+2$ and the return gaps are at least $r-3(q+1)\ge q$. This yields the smaller bound

$$
 224^q2^{u-b-m}L(b,m)-r.
$$

The saving before subtracting $r$ is $224^q m2^{u-b-1}>m$. For example at $d=28$ there are $168591345$ vertices.

In the code directory run **python -B mixed-blocks.py** to check the power comparisons and all layouts through dimension 256 starting at 24. Run **node 151CE-verify.cjs** for a separate graph check. The eleven-state example has two triple blocks and $15^2\cdot8-9=1791$ vertices. The program enumerates its fixed and free patterns and counts the vertices of the 24-state example by all $2^{24}$ policies. The latter calculation uses reachability through the ring, with periodic comparisons to full transitive closure, and returns $11239412$. The seven-state test illustrates the separate construction of [companion note PC-ESP-01-A257](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A257/paper.md).
