# Binary words in a construction of indecomposable polytopes and an exact packing number

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A257

A binary word assigned to each additional state controls which policies lose that state. We give a vertex bound for every permissible choice of words and determine the exact maximum number of ordinary binary words at every ring length. The optimum refers to the two stated distance tests.

## The polytope problem

Write $S_d=\{3,\ldots,d-1\}$. In [Pineda-Villavicencio, Problem 1.10](https://arxiv.org/pdf/2612.14887#page=4), $n_d(S_d)$ is the smallest vertex count of a Minkowski indecomposable $d$-polytope with some triangular two-face and all its proper faces of dimension at least three decomposable. Indecomposability means every summand is a translate of a nonnegative multiple of the polytope. [The source construction in Section 5](https://arxiv.org/html/2612.14887v1#S5) uses Laplacians of a cycle and its complement and has $2^d-d$ vertices. We keep the two outgoing options per state and allow a controlled loss of states. All bounds on the number of vertices of general polytopes below are upper bounds.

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

## A condition excluding two missing states

Say that an outside state sees $J\subset N$ in both options if each destination set meets $J$. Suppose that for $2\le|J|\le d-2$ there are at least two such states outside $J$, and at size $d-1$ the only outside state sees $J$ in both options. Suppose also that each state can be omitted by making all other states avoid it. A nonempty closed set of size at most $d-2$ in a policy graph is impossible by applying the condition to its complement. Thus the terminal component is unique and contains at least $d-1$ states. The full union is strongly connected. Indeed any terminal class has at least $d-1$ states and if a single state outside it had no incoming arc from the class, the two-option condition on a pair consisting of that state and any other would fail. Here each individual target can be avoided, so no row is forced to hit the other target alone.

In any proper face of dimension $k\ge3$ there are at least two stable states. If $|C|=d-1$, all vertices have that same support of states. Otherwise $C=N$. If $k-1$ free states could each be absent somewhere, collect them in $J$. At least two outside states see $J$ in both options. One of them is fixed, since only one free state remains outside $J$. Its fixed option reaches some $i\in J$. At a vertex missing $i$ that fixed state must be present and cannot point to $i$, a contradiction.

## A ring with additional states

Put $N=P\sqcup T$ where $P=\mathbb Z/r\mathbb Z$, $r\ge5$, $|T|=m\ge1$, $d=r+m$. Assign each $a\in T$ a word $c_a$ of length $r$ with symbols zero, one or an unspecified entry $*$. Write $b_i$ for the binary word with ones precisely at the neighbors of $i$ in $P$. Count disagreements only at mutually specified positions. Require at least two disagreements between any two assigned words and at least two between $c_a$ and $b_i$ even after deleting position $i$.

At ring state $j$, option zero points to the two neighbors and option one to the remaining other ring states. Equivalently $i\ne j$ is hit by option $1-b_i(j)$. Also point to $a$ under option $1-c_a(j)$ whenever that position is specified. From each additional state option zero points to ring sites zero and one, and option one to all remaining ring sites. Neither points to another additional state.

On the ring alone any set $J$ of size between two and $r-2$ is seen in both options by at least two outside ring states. For two adjacent points take the two exterior neighbors. At distance two take the nonshared neighbors, and at larger distances take one neighbor of each. In every case each chosen point is adjacent to exactly one of the two. For $|J|\ge3$, at least two outside points touch $J$ since the cycle stays connected on removing one vertex. Neither touches all of $J$. At size $r-1$ the unique outside point has both options into $J$.

For the full two-option condition, a set with no ring points and at least two additional states has two seeing positions by their word distance. With just one ring point $i$ and at least one additional state use the deletion condition. With between two and $r-2$ ring points use the cycle argument. With at least $r-1$ ring points every outside state qualifies, since each additional option has at least two destinations. Every ring point can be omitted by the unique avoiding choices on the other rows. An additional state is omitted exactly when the ring word matches all its specified positions. This last equivalence follows since at most one state is missing, so a missing state has no incoming arcs, and conversely a state with no incoming arcs cannot be in the terminal class.

If $s_a$ entries of $c_a$ are unspecified, its omission involves $2^{m+s_a}$ policies. Each omitted state contributes pairs of identical vertices along its own free policy bit. These pairs are disjoint, and the earlier support argument excludes other coincidences. We obtain

$$
 f_0(Q)=2^d-r-2^{m-1}\sum_{a\in T}2^{s_a}.
$$

There is a triangle. Start at a policy omitting $a$ and fix every choice except at $a$ and a specified ring position $j$ of its word. This means setting the opposite coordinates of fixed rows to zero. The two policies keeping the bit at $j$ merge. Flipping it rules out $a$ and all other omissions by the two distance conditions, giving two distinct further vertices. Every vertex in this coordinate face comes from one of these policies since missing rows may be filled in as prescribed. Exactly three vertices give a triangle.

## Exact size of the ordinary binary family

Disallow all stars. Let $M_r$ be the maximum number of words satisfying the two conditions. We claim

$$
 M_5=2,\qquad M_6=10,\qquad M_r=2^{r-1}-r(r-2)+1\quad(r\ge7).
$$

Call a binary word allowed if it passes all deletion tests. Join two allowed words differing at one bit. The required families are precisely independent sets of this graph. The zero word is isolated because all words of weight one fail. For $r\ge7$ each parity contains exactly $2^{r-1}-r(r-2)$ allowed words, including zero on the even side.

To count, deletion at $i$ compares with the pair of neighbors of $i$. All words of weight at least five pass. Among triples, precisely those containing a pair at cyclic distance two fail. The graph of these pairs is 2-regular with no triangle for $r\ge7$. Thus the number of bad triples is $r(r-2)-r$, since the $r$ two-edge paths are counted twice. Including weight one gives $r(r-2)$ forbidden odd words. A pair fails exactly at cyclic distances one and two, accounting for $2r$ words. A four-set fails exactly if it contains three consecutive ring sites. There are $r(r-3)$ choices of such a triple and a further site. A four-set is counted twice exactly for four consecutive sites, and no higher multiplicity occurs. This gives $r(r-4)$ forbidden four-sets and the same total for even words.

Taking all allowed odd words and zero gives the claimed lower bound. For the converse remove zero and match every remaining even word to a different allowed odd neighbor. Such a matching also bounds an independent set by the number of odd words plus one. The cases $7\le r\le18$ are verified directly below. The following proof covers $r\ge19$.

Every remaining vertex has degree at least $r-6$. From an allowed pair, the two deletions are forbidden, and at most four additions create a distance-two pair. From an allowed triple, the three deletions may fail. An addition can fail only by completing a consecutive triple. The existing triple contains no distance-two pair, so it has at most one adjacent pair and at most two such additions. At weight four or five all additions work, and at larger weights all moves work.

Suppose Hall's condition fails on the remaining even side. Choose an inclusion-minimal deficient set $A$. It has $|N(A)|=|A|-1$, where $N$ is the neighborhood in the remaining graph. The odd complement of $N(A)$ is deficient in the reverse direction since the odd side has one more vertex than the even side. Taking the smaller of these two deficient sets gives a set $S$ of size $s\le2^{r-2}$ on one side.

We use the elementary cube bound that $m$ vertices span at most $m\log_2(m)/2$ edges. Split along one coordinate and induct, bounding crossing edges by the smaller part. The required inequality is the binary entropy bound $H_2(p)\ge2p$ on $[0,1/2]$, by concavity between the endpoints. Hence the edge boundary of a set of size $m$ in the full cube has size at least $\min(m,2^r-m)$ by applying the bound to the smaller side.

Let the full neighborhood of $S$ have size $s+c$. It has size at least $s$ by flipping one fixed bit. At most $b=r(r-2)+1$ neighbors were removed, so $c<b$. The union with the full neighborhood has exactly $rc$ boundary edges, by counting the $rs$ internal edges from $S$. Therefore

$$
 rc\ge \min(2s+c,2^r-2s-c)\ge 2s-c,\qquad 2s\le(r+1)b.
$$

But $S\cup N(S)$ has size below $2s$ and spans at least $(r-6)s$ edges. The cube bound yields

$$
 r-6<\log_2(2s)\le\log_2((r+1)b),
$$

impossible at $r=19$ since $20\cdot324<2^{13}$, and thereafter since the cubic on the right inside the logarithm grows by a factor less than two at each step. This proves the matching claim by Hall's theorem.

In the code directory run **node admissible-words.cjs**. It generates the allowed vertices directly by deletion. At lengths five and six it enumerates all subsets as well. At lengths seven through eighteen it constructs a matching and checks every matched pair, both directions of the assignment, distinctness, adjacency and saturation. At the last length it matches 130783 even vertices to 130783 of the 130784 allowed odd ones. The proof needs only the checked matching, irrespective of the search procedure.

## Consequences for ordinary words

For $1\le m\le M_r$ take any $m$ words of a maximum family. Then

$$
 n_{r+m}(S_{r+m})\le 2^{r+m}-r-m2^{m-1}.
$$

The zero and all-ones words suffice for $r=5,m=2$ and give 119 vertices. In general take the smallest $r$ with $r+M_r\ge d$ for sufficiently large $d$ and put $m=d-r$. Minimality gives $m\ge M_{r-1}=2^{r-2}-O(r^2)$. Dividing the bound by $2^d$ gives at most $7/8+O(r^2 2^{-r})$, and along $d=r+M_r$ the bound tends to $3/4$.

Run **node 151CE-verify.cjs** in the code directory for the 119-vertex example. The first case enumerates all $3^7$ fixed or free choice patterns, merging equal coordinate supports and computing dimensions and stability by the stationary argument. The remaining cases illustrate the separate multiple-omission construction of [companion note PC-ESP-01-A259](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A259/paper.md). The sharp ordinary word count does not limit these other constructions.
