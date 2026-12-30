# Variable-length words and the sharp leading constant with at most one missing state

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A258

Consider the stationary polytopes defined below with the two-option condition and with every state capable of being omitted. Among them let $a_d$ be the least vertex count for $d\ge5$. We show a strict finite lower bound above $3\cdot2^{d-2}$ and a matching leading constant. A colexicographic order gives an explicit bound on the error from the partly filled weight level.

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

## A packing obstruction in the policy cube

In the preceding class write $E_i$ for the policies omitting state $i$. By the single omission property,

$$
 w\in E_i\quad\Longleftrightarrow\quad
 i\notin A_{j,w_j}\quad(j\ne i).
$$

Indeed if $i$ is missing the remaining class is closed. Conversely a state with no incoming arc cannot belong to that class of size at least $d-1$. Thus $E_i$ is a nonempty coordinate subcube. Its set of fixed bits $R_i$ avoids $i$, with $p_i=|R_i|>0$ since all the other nonempty omission sets are disjoint from it. Two different cubes have distance at least two. Apply the two-option condition to $\{i,l\}$. At each of two witnessing positions neither target can occur in both options since each can be omitted. Thus one choice hits just $i$ from this pair and the other just $l$. The two cubes fix opposite bits in both positions.

Put $E=\bigcup E_i$. Each $x\in E_i$ sends mass $1/p_i$ to each neighbor outside $E_i$. By separation all recipients are outside $E$. For such a recipient $y$ write $J(y)=\{j:y\oplus e_j\in E\}$. If $y\oplus e_j\in E_i$ then $j\in R_i$. A different neighbor indexed by $j'\in J(y)$ is in another cube since it still violates the $j$th bit. These two neighbors differ in exactly two positions, so both positions must be fixed oppositely by the two cubes. Hence $J(y)\subseteq R_i$ for every sending cube. The received mass is at most one. Consequently $|E|\le2^d-|E|$.

Equality would make every $J(y)$ nonempty and equal to the fixed-bit set of every adjacent sending cube. Label a point inside $E_i$ by $R_i$ and one outside $E$ by $J(y)$. Edges meeting $E$ have equal labels at both ends. If $y$ and $y\oplus e_f$ are outside $E$, then $f\notin J(y)$. For any $j\in J(y)$, flipping bit $f$ keeps $y\oplus e_j$ in its subcube, so the other endpoint is also adjacent to this cube. Its label must be the same. Connectivity now makes all $R_i$ equal. Since $i\notin R_i$ for every $i$, they would all be empty. Thus the inequality is strict.

Each omitted policy pair supplies one vertex, and other policies give distinct vertices. Integrality gives

$$
 f_0(Q)=2^d-|E|/2\ \ge\ 3\cdot2^{d-2}+1 .
$$

The mass inequality applies to any family of proper coordinate subcubes at mutual distance at least two. Strictness uses the available omission of every label and the freedom of its own coordinate.

## A ring with additional states

Put $N=P\sqcup T$ where $P=\mathbb Z/r\mathbb Z$, $r\ge5$, $|T|=m\ge1$, $d=r+m$. Assign each $a\in T$ a word $c_a$ of length $r$ with symbols zero, one or an unspecified entry $*$. Write $b_i$ for the binary word with ones precisely at the neighbors of $i$ in $P$. Count disagreements only at mutually specified positions. Require at least two disagreements between any two assigned words and at least two between $c_a$ and $b_i$ even after deleting position $i$.

At ring state $j$, option zero points to the two neighbors and option one to the remaining other ring states. Equivalently $i\ne j$ is hit by option $1-b_i(j)$. Also point to $a$ under option $1-c_a(j)$ whenever that position is specified. From each additional state option zero points to ring sites zero and one, and option one to all remaining ring sites. Neither points to another additional state.

On the ring alone any set $J$ of size between two and $r-2$ is seen in both options by at least two outside ring states. For two adjacent points take the two exterior neighbors. At distance two take the nonshared neighbors, and at larger distances take one neighbor of each. In every case each chosen point is adjacent to exactly one of the two. For $|J|\ge3$, at least two outside points touch $J$ since the cycle stays connected on removing one vertex. Neither touches all of $J$. At size $r-1$ the unique outside point has both options into $J$.

The ring alone, without added states, also supplies a member of the class at each size at least five. To omit a ring site choose the avoiding option in every other row.

For the full two-option condition, a set with no ring points and at least two additional states has two seeing positions by their word distance. With just one ring point $i$ and at least one additional state use the deletion condition. With between two and $r-2$ ring points use the cycle argument. With at least $r-1$ ring points every outside state qualifies, since each additional option has at least two destinations. Every ring point can be omitted by the unique avoiding choices on the other rows. An additional state is omitted exactly when the ring word matches all its specified positions. This last equivalence follows since at most one state is missing, so a missing state has no incoming arcs, and conversely a state with no incoming arcs cannot be in the terminal class.

If $s_a$ entries of $c_a$ are unspecified, its omission involves $2^{m+s_a}$ policies. Each omitted state contributes pairs of identical vertices along its own free policy bit. These pairs are disjoint, and the earlier support argument excludes other coincidences. We obtain

$$
 f_0(Q)=2^d-r-2^{m-1}\sum_{a\in T}2^{s_a}.
$$

There is a triangle. Start at a policy omitting $a$ and fix every choice except at $a$ and a specified ring position $j$ of its word. This means setting the opposite coordinates of fixed rows to zero. The two policies keeping the bit at $j$ merge. Flipping it rules out $a$ and all other omissions by the two distance conditions, giving two distinct further vertices. Every vertex in this coordinate face comes from one of these policies since missing rows may be filled in as prescribed. Exactly three vertices give a triangle.

## Interpolating between two lengths

Take $r=n+1$, and for large $d$ choose the smallest $r\ge8$ for which $2^{r-1}-B_{r-1}\ge d-r$, where $B_j=\sum_{i=0}^5\binom ji$. Thus $r=\log_2 d+O(1)$ and

$$
 2^{n-1}-B_{n-1}\le m=d-r\le 2^n-B_n .
$$

Use prefixes of length $n$ and weight at least six. Select a set $A$ of even prefixes and let $N(A)$ be their odd neighbors among the permitted prefixes. Use every even prefix, giving it final symbol $*$ on $A$ and zero otherwise. Use every odd prefix outside $N(A)$ with final symbol one. Distances within each parity are at least two. Opposite parities at distance one have different specified last symbols. Deleting any one position still leaves at least five specified ones, as needed. The number and weighted number of words are

$$
 M(A)=2^n-B_n-|N(A)|,\qquad W(A)=M(A)+|A|.
$$

Add even prefixes in decreasing weight. Within each weight list the sets in colexicographic order, so those avoiding the largest position come first and the two parts are ordered recursively. Initially $M\ge m$. If this persists at the end, just the even prefixes remain because every permitted odd prefix has a permitted even neighbor. There are at most $B_{n-1}$ excess words. Otherwise use the step immediately before the first drop below $m$. Each step removes at most $n$ odd neighbors, leaving at most $n$ excess words. Deleting excess words loses at most $2(B_{n-1}+n)$ of the weight.

## Controlling the partly filled level

Write $C_j=\binom j{\lfloor j/2\rfloor}$. At a nonempty step let $t$ be the smallest selected even weight, and $D$ the selected initial segment on that level. All larger even levels are complete. Odd neighbors of weight below $t$ are contained in the lower shadow $\partial D$ of $(t-1)$-sets obtained by one deletion. The alternating binomial tail by Pascal's identity gives

$$
 |N(A)|-|A|\le
 \binom{n-1}t +|\partial D|-|D| .
$$

We bound the last difference uniformly by $O(2^n/n)$. For an initial segment on level $t$ of $[n]$, if it avoids the last coordinate recurse on $n-1$. Otherwise it contains the whole level $t$ on $[n-1]$ and the rest corresponds to an initial segment on level $t-1$ there. If $t<n$, the part of the shadow avoiding the last coordinate has size at most $\binom{n-1}{t-1}$, and the remaining part is exactly the shadow in the smaller problem. At $t=n$ one may stop with a difference at most $n$. At $t=0$ the difference is nonpositive. This bounds the total by $n$ plus at most one positive adjacent-binomial difference for each smaller ground set size.

For every $k,j$ the coefficient formula on the unit circle gives

$$
 2^{-k}\left|\binom{k}{j-1}-\binom{k}j\right|
 \le\frac1{2\pi}\int_{-\pi}^{\pi}2|\sin(u/2)|\,|\cos(u/2)|^k\,du
 =\frac4{\pi(k+1)} .
$$

Summing over $k<n$ and splitting at $n/2$ proves the estimate. It follows that

$$
 W\ge 2^n-C_{n-1}-O(2^n/n).
$$

The empty step also satisfies this. Using the vertex formula, Stirling's estimate and $n=\log_2 d+O(1)$ gives the explicit one-sided estimate

$$
 \frac{a_d}{2^d}
 \le\frac34+\frac{1}{4\sqrt{2\pi\log_2 d}}+
 O\!\left(\frac1{\log d}\right).
$$

Indeed $C_{n-1}/2^{n+2}\sim1/(4\sqrt{2\pi n})$ and the relative Stirling error is $O(1/n)$. Thus $a_d/2^d\to3/4$. The correction term is an upper estimate only. For the unrestricted polytope problem the multiple-omission construction in [companion note PC-ESP-01-A259](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A259/paper.md) improves even the exponential rate. The strict mass bound above does not extend to that class.

## Reproduction

The argument is uniform in $d$ and requires no optimization software. The binary specialization above is illustrated by the first case of **node 151CE-verify.cjs** in the code directory. This supplementary test uses only specified symbols. The prefix interpolation and its shadow estimate are proved analytically.
