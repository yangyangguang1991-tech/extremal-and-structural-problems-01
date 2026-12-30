# Markov degree of three-way tables with arbitrary side lengths

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A108

For $3\le a\le b\le c$ let $D(a,b,c)$ denote the minimum degree bound on a Markov basis for three-way tables with all two-dimensional margins prescribed. Then, uniformly in the side lengths,
$$
 \log_2 D(a,b,c)=\Theta\!\left(ab\log_2(1+\min(a,c/b))\right).
$$
The same order holds for the logarithm of the maximum Graver degree. The lower bound uses a fiber of exactly two tables. For growing $b$ the difference has a one-dimensional support kernel and a ratio of two nonzero cell magnitudes exponential in the displayed scale. The construction shares its ordinary paths with [companion note PC-ESP-01-A107](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A107/paper.md) and uses an additional parameter to control the third side.

## Model

A fiber consists of all nonnegative integer $a\times b\times h$ tables with the same three two-dimensional margins. In particular each horizontal layer has fixed row and column sums, which may vary between layers. Their entrywise sum is fixed as well. This is the higher Lawrence lifting of the vertex-edge incidence matrix of $K_{a,b}$ with $h$ layers. See [Santos and Sturmfels](https://arxiv.org/abs/math/0209326) for the general theory.

A move is an integer table with zero margins. Its type counts its nonzero layers. Its degree is the sum of its positive entries. A Markov basis connects every fiber by moves in either direction, always staying in the fiber. Write $D(a,b,h)$ for the smallest possible maximum degree. The Markov complexity $M(a,b)$ is the least type bound that works for every $h$, allowing the basis to vary. The Graver complexity $G(a,b)$ is the supremum of the types of Graver moves over all $h$. A Graver move is a nonzero move admitting no decomposition into two nonzero moves in the same closed orthant. This is also called conformal indecomposability. Repeated conformal splitting terminates because each summand has smaller one-norm. Applied in sequence the final summands keep each cell between its two endpoint values, so they connect the fiber.

[Koyama, Ogawa and Takemura, Proposition 4.11](https://arxiv.org/pdf/1405.2676#page=25) bound the Markov complexity below by $(a-2)(b^2-1)/4+b-1$ for $3\le a\le b$. For lower bounds on Graver complexity see [Berstein and Onn](https://arxiv.org/abs/0709.1500), [Kudo and Takemura](https://arxiv.org/abs/1102.4674) and [Finhold and Hemmecke](https://arxiv.org/abs/1311.3853). [De Loera and Onn](https://www.math.ucdavis.edu/~deloera/RECENT_WORK/markov3wayhard.pdf) prove universality for mandatory moves of three-way tables. We track the side lengths in a particular family of two-point fibers.

## An elementary bound on integer relations

Fix an orthant by changing column signs. A support-minimal nonzero nonnegative real relation has one-dimensional kernel on its support. Otherwise move along an independent kernel vector until a positive entry first vanishes. On the remaining one-dimensional kernel, cofactors of independent rows give an integer generator, which we divide by its content. In any nonnegative real relation we may remove the largest multiple of such a primitive generator that preserves nonnegativity and repeat. Each step deletes a coordinate. For an indecomposable integer relation, any multiple at least one implies that the original relation equals that generator. Otherwise subtracting one copy would leave a nonzero integer relation in the same orthant.

Thus with $s$ columns the one-norm of an indecomposable relation is at most $s$ times the largest one-norm of these generators. For $r$ rows and column norms at most $B\ge1$, a generator uses at most $r+1$ columns and each cofactor is bounded by $B^r$ by Hadamard's inequality. The resulting bound is $s(r+1)B^r$.

## An upper estimate independent of the number of layers

Orient positive entries of each layer from row to column and negative ones in reverse, with multiplicities. Balanced degrees yield a conformal decomposition into simple directed cycles of length at most $2a$. Listing alternating vertex sequences gives at most $s=2a(ab)^a$ signed cycle types. In a Graver move the counts of these cycles form an indecomposable nonnegative integer relation among their signed matrices. Any proper nonempty zero-sum submultiset could be removed in the original layers, giving a conformal split.

Each cycle column has $ab$ coordinates and norm at most $\sqrt{2a}$. Hence the number of cycles is at most
$$
 s(ab+1)(2a)^{ab/2}=2^{O(ab\log a)} .
$$
Type is bounded by this number and degree by $a$ times this number. This estimate applies even when the number of layers is much larger than $ab$.

## An upper bound at moderate height

Suppose $b\le c\le ab$. Restrict to the support of a support-minimal relation in a fixed orthant. In each nonempty layer let $p_i,q_i$ count incident vertices on the two sides, $e_i$ the edges and $k_i$ the connected components after discarding isolated vertices. The local kernel dimension is $d_i=e_i-p_i-q_i+k_i$ by the incidence rank formula. Indeed after negating one side, a row dependence is a constant on each component. Every incident vertex has degree at least two, so $q_i\le e_i/2$. With $d=\sum_i d_i$ and $e=\sum_i e_i$ this gives
$$
 d\le ab+1,\qquad e_i\le2a+2d_i,\qquad e\le2ac+2ab+2.
$$
The first bound uses that the $ab$ cross-layer rows leave exactly one kernel dimension.

Complete the local row bases by $d-1$ cross-layer rows. In a maximal minor expand on those rows. Their subdeterminants have magnitude at most one, since each column has at most one nonzero there. The local matrices are block incidence matrices, also totally unimodular. After sign changes expand along any column with at most one nonzero, or use row dependence when every column has both opposite entries. The cofactors are bounded by
$$
 \binom e{d-1}\le\binom{2ac+2ab+2}{ab}
 \le 2^{O(ab\log(1+c/b))}.
$$
The middle inequality follows by enlarging the top index and using monotonicity up to the midpoint. Multiplying by $e$ for the generator size and by $abc$ for the integer relation bound does not alter the order of the logarithm. Together with the height-independent estimate this proves the upper bound.

## Induced matchings with a common numbering

We first give data at scale $N=2^d$ for all sufficiently large $d$. Let $X$ consist of $J\ge1$ copies of the binary $d$-cube and $Y$ of one copy. Write $x$ also for the binary word underlying a vertex on the left. Join $x,y$ when the Hamming weight of $z=x+y$ over the binary field is in $[0.49d,0.51d]$. We construct $g$ edge-disjoint induced matchings of size $r$, with a single numbering $p:X\to\{0,\ldots,r-1\}$ bijective on the left vertices of each matching. For context on dense graphs and induced matchings see [Alon, Moitra and Sudakov](https://arxiv.org/abs/1111.0253).

Put $k=\lfloor d/8\rfloor$, $s_0=\lfloor d/16\rfloor$ and $r=2^{s_0}$. At least $N/2$ differences $z$ qualify by the variance $d/4$ of a uniform word's weight. Inside each qualifying support choose a binary linear code of dimension $k$ with every nonzero weight greater than $d/50$. Indeed a random linear map into this support takes each nonzero input to a uniform word. For its weight $W$, Markov's inequality applied to $4^{-W}$ gives
$$
 \Pr(W\le d/50)\le4^{d/50}(5/8)^{|z|}.
$$
Even multiplied by $2^k-1$ this tends to zero, so a map meeting the weight condition exists and is injective.

Choose one random binary linear map from $d$ to $s_0$ coordinates. Its restriction to any of the codes fails to be onto with probability at most $(2^{s_0}-1)2^{-k}$, by testing the nonzero linear functionals on the target. By expectation some map is onto on at least $N/4$ of the chosen codes. Use this map, with outputs numbered, as $p$ on every copy. For each retained $z$ choose a subspace $U_z$ of its code mapped bijectively onto the target.

For each copy and coset $D$ of $U_z$ take the matching $(x,x+z)$ for $x\in D$. For distinct $x,x'$ in the same coset, $x+x'$ is supported in $z$ and has weight greater than $d/50$. Thus $|x+x'+z|<0.49d$, excluding every cross edge even in the original graph. An edge determines the copy, difference and coset, so these matchings are edge-disjoint. We have
$$
 JN^2/(4r)\le g\le JN^2/r.
$$

## A one-dimensional affine relation

By the [Alon and Vu inverse matrix theorem](https://web.math.princeton.edu/~nalon/PDFS/av1.pdf#page=4), for every sufficiently large $r$ an invertible zero-one matrix $F$ of order $r$ has $u=F^{-1}e_j$ with $|u_i|\ge r^{r/3}$ for some $i,j$. Take $r+2$ words $w_l$ consisting in order of zero, the columns of $F$, and $e_j$. They are distinct since $|u_i|>1$. The first $r+1$ are affinely independent. The unique affine relation up to scale is
$$
 \alpha=(\mathbf1^\top u-1,-u_1,\ldots,-u_r,1),
 \qquad \sum_l\alpha_l=0,\qquad \sum_l\alpha_l w_l=0.
$$
Name the last word $E$ and column $i$ of $F$ the word $D$. Thus $\alpha_E=1$, $A=|\alpha_D|\ge r^{r/3}$, and
$$
 g\log_2 A=\Omega(JN^2\log N).
$$
Only the rational coefficient ratio is needed. No unimodularity assumption on $F$ is involved.

In the three-dimensional construction below use $J=1$. Thus $g(r+2)\le2N^2$.

The finite version uses $N=16$, $r=4$ and words $0000,1000,1100,0110,1011,0001$ in that order. The middle four form an upper triangular matrix with unit diagonal. The affine relation is $(-2,2,-1,1,-1,1)$, with $E$ last and $D$ second. Here $A=2$.

In this version take just two matchings of size four on disjoint sets of vertices with $p$ numbering the edges within each, giving $g=2$. The bound $g\log_2 A\ge c_1N^2\log_2 N$ still holds with a sufficiently small absolute $c_1>0$.

## A family of cycles for each step

We describe six step types with input and output states. Give each type its own graph labels, except for shared state vertices explicitly specified below. Each type has $g$ groups. In group $k$ create one cycle for each $w_l$. Give each cycle a separate third label $z$, including the step type and group in this label. The first two sets of labels form a bipartite graph. On the left take vertices $P_i$ indexed modulo $r+2$. A cycle uses a path from $P_i$ to $P_{i+1}$ for every position. Start each path with a positive edge and alternate signs.

**Ordinary positions.** For $0\le i<r$ choose the unique edge $(x,y)$ of matching $k$ with $p(x)=i$. With $\epsilon=w_l(i)$ use
$$
 P_i,\ S_{x,\epsilon},\ M_{y,\epsilon},\ T_{x,\epsilon},\ P_{i+1}.
$$
Here $M$ lies on the left and $S,T$ on the right. Labels are shared within the type according to their subscripts.

**Internal boundaries.** Group $k$ also uses boundaries $h=k-1,k$ at positions $r+(h\bmod2)$. Give every $1\le h<g$ a distinct pair $(x_h,y_h)$ from two sets of size $N$. Use the same path formula in separate label sets for the two parities, disjoint from the ordinary labels. Set the bit to one only for $D$ in group $h$ and $E$ in group $h+1$.

**External boundaries.** Boundary zero is the input and boundary $g$ the output. Each can be closed or carry a state $\sigma$ in $\{A_0,B_0\}$. Use the path
$$
 P_i,\ R^-_*,\ L^-_*,\ R^-_\sigma,\ L_{\sigma,\epsilon},\
 R^+_\sigma,\ L^+_*,\ R^+_*,\ P_{i+1}.
$$
Letters $L,R$ name the left and right sides. Starred vertices are private to a type and port, distinguished by the signs. Only the middle three vertices are shared by state across ports and types. An open input has bit one only on $E$ and an open output only on $D$. A closed port uses private middle vertices with constant bit zero. No cycle contains both external ports because $g\ge2$.

Use the union graph of these paths. Each cycle is simple and induced. Matched vertices are distinct and the ordinary $S,T$ have unique possible neighbors among the $P_i$ determined by $p$. An extra edge to an ordinary midpoint would give a forbidden cross edge in the matching. Each internal parity has at most one selected path in a cycle and thus admits no extra edge even when other pairs share one coordinate. At a port, private vertices see only the specified neighbors. Among the state vertices only the chosen bit's midpoint is present. Other private neighbors of a shared vertex are absent. These are all possible edges.

## A rectangular path

Let $q=(x,y)$ range through $0\le x<u$, $0\le y<v$, with $u,v\ge1$. A step reads its input at $q$ and writes its output at $q+d$. A dash denotes a closed port.
$$
 \begin{array}{c|cc|c|l}
 \text{type}&\text{in}&\text{out}&d&\text{condition}\\ \hline
 H&-&A_0&(0,0)&q=(0,0)\\
 P&A_0&A_0&(1,0)&x<u-1\\
 R&A_0&B_0&(0,0)&x=u-1\\
 Q&B_0&B_0&(-1,0)&x>0\\
 S&B_0&A_0&(0,1)&x=0,\ y<v-1\\
 T&B_0&-&(0,0)&q=(0,v-1)
 \end{array}
$$
In each row the path visits all $A_0$ states to the right and all $B_0$ states back to the left. It then enters the next row or terminates. Every state and parameter pair has one incoming and one outgoing step, including the steps with closed ports at the ends. There are $2uv+1$ steps. This also holds at $u=1$ or $v=1$.

Give each left vertex $X$ an index $0\le I<u$, each right vertex $Y$ an index $0\le J<v$, and each cycle label $z$ an index $0\le K\le u+v-2$. Shorten the following ranges. For $P_0$ use only $I=u-1$ in type $R$, and only $I=0$ in $H,S,T$. For all ordinary $S_{x,\epsilon},T_{x,\epsilon}$ vertices use only $J=0$ in type $H$ and only $J=v-1$ in type $T$.

On a given cycle the shift $d_X$ or $d_Y$ of a vertex is zero except on the middle three vertices of an open output path, where it equals $d$. Thus the shift is determined by that vertex and $z$. Also $\delta_{XY}=d_Y-d_X$ depends only on the base edge. It is zero within a shared triple, and an edge leaving the triple has a private endpoint specifying the type and port.

## Enforcing the allowed cells by margins

First require that $XY$ be a graph edge and that both vertices belong to cycle $z$. These pair restrictions can be imposed by zero two-dimensional margins. Inducedness leaves precisely the intended cycle edges. Now put $B=-d_{X,1}-d_{Y,2}$ and require
$$
 I+J-K+B=0 .
$$
On the remaining cells its square is a sum of functions of pairs of indexed labels. For the products with $I,J,K$ respectively use
$$
 B=-d_{X,1}-d_{X,2}-\delta_{XY,2}
 =\delta_{XY,1}-d_{Y,1}-d_{Y,2}
 =-d_{X,1}-d_{Y,2}.
$$
Since a step moves along at most one axis, $B^2=d_{X,1}^2+d_{Y,2}^2$. The other products are already pair functions. The weighted sum of this square against any table is therefore fixed by the margins on the restricted cells. A table supported on the allowed cells gives zero, forcing every nonnegative table in its fiber to satisfy the equality wherever positive.

## The restricted kernel

In a fixed $(z,K)$ layer every allowed edge recovers
$$
 x=I-d_{X,1},\qquad y=J-d_{Y,2},\qquad x+y=K.
$$
Sharing a left endpoint fixes $x$ and hence $y$. The same holds from the right. Thus different parameters have disjoint vertex sets in the layer. At a fixed parameter each base vertex has only one possible index. A missing edge breaks a cycle into paths, on which zero row and column sums force zero by elimination from the ends. A complete cycle has just one multiplier for its alternating signs.

Fix a type and parameter and write these multipliers as $\lambda_{k,l}$, using zero for missing cycles. An ordinary middle edge records the matched pair and the bit. Edge-disjointness identifies the group and position. Its indices identify the parameter since the shift is zero. The cross-layer row equations for the two bits therefore give
$$
 \sum_l\lambda_{k,l}=0,\qquad
 \sum_l\lambda_{k,l}w_l=0,\qquad
 \lambda_{k,l}=t_k\alpha_l .
$$
An absent bit gives an empty sum. The internal boundary edge at bit one yields $t_{k+1}=-\alpha_Dt_k$, with the other bit automatic by the group sums. Thus a missing whole group forces the entire step to vanish.

Outside the rectangle the ordinary paths cannot be complete. Failure of a shortened range eliminates all groups for that parameter. If $q+d$ leaves the rectangle the last group lacks its output vertices, so it vanishes. These exclusions implement precisely the start conditions in the array above. Conversely every listed step has every cycle complete with $K=x+y$.

An edge inside an open state triple now records its state and parameter, which is $q$ on input and $q+d$ on output. At bit one the unique predecessor and successor give
$$
 t_1^{\rm next}=-\alpha_D t_g^{\rm prev}.
$$
The other bit follows as before. These equations suffice. For ordinary and internal paths the coefficients at each indexed pair and bit sum to zero, so each entire path cancels. On external paths the middle two edges cancel by the state equations or the closed-port convention. The remaining six edges, including their indices, are independent of the bit and cancel within a group.

There is exactly one free parameter. Clear denominators and divide by the gcd to obtain a primitive integer move $H$. Every table in the fiber of $H^+$ is supported on the allowed cells by the square argument. Its difference from $H^+$ must be an integer multiple of $H$, and nonnegativity permits only $H^+$ and $H^-$. The first and last $E$ cycles give nonzero entries with absolute ratio
$$
 A^{g(2uv+1)-1}.
$$
In particular the degree is at least this number. Restricting further to the exact support of $H$ preserves its one-dimensional kernel.

## Choosing the dimensions

Each side of the base graph uses at most $200N$ vertices. Per type there are $r+2$ common vertices, at most $2N$ left and $4N$ right ordinary vertices, at most $4N$ left and $8N$ right internal vertices, and at most sixteen further vertices for the external paths. There are $6g(r+2)\le12N^2$ cycle labels. The indexed sizes are at most
$$
 200Nu,\qquad 200Nv,\qquad 12N^2(u+v-1).
$$
For $a\ge16000$ let $T_0=\min(a/1000,c/b)$. When $T_0$ is sufficiently large take the largest power of two $N\le T_0$. Otherwise use the finite version with $N=16$. Set $u=\lfloor a/(1000N)\rfloor$ and $v=\lfloor b/(1000N)\rfloor$. Both are positive. The third size is at most $24Nb/1000$, bounded by $c$ in both cases. Pad unused labels by zero margins. We have $uv=\Omega(ab/N^2)$ and $\log N=\Omega(\log(1+\min(a,c/b)))$. The latter holds also for the finite version because then $\min(a,c/b)\le1000T_0$ is bounded. This proves the required coefficient ratio and degree lower bounds for these sizes.

## A narrow construction

Take $m\ge3$ labels $0,\ldots,m-2,*$. For each $1\le i\le m-2$ take the block $\{i,i-1\}$, adjoining $i-5$ when $i\ge5$. Give it color $i\bmod3$. Intersecting distinct blocks have index difference one, four or five, so same-color blocks are disjoint. In each color make all remaining labels one block containing $*$. Direct stars in the blocks from leaves to centers $i$ or $*$ respectively. For each edge $s\to t$ of color $c$ take the four-cycle
$$
 (f_c-f_{c+1})(e_s-e_t)^\top
$$
using row and column unit vectors, with row indices modulo three.

A relation with coefficients $\lambda_{st}$ indexed by colored edges holds precisely when the three sums of $\lambda_{st}(e_s-e_t)$, one per color, equal a common vector $w$. Its sum on every block must vanish and conversely its leaf values uniquely give the coefficients. The ordinary blocks force $w_i=-w_{i-1}$ up to index four, then $w_i=-w_{i-1}-w_{i-5}$. The total sum fixes $w_*$. All remaining blocks then have zero sum. Taking $w_0=1$ gives the primitive generator since zero is a leaf in every color. Signs alternate and magnitudes at least double every five steps. The final ordinary label occurs as a leaf in two colors, as does every ordinary label except zero. Thus the relation has $2m-1$ terms and a coefficient of magnitude $2^{\Omega(m)}$.

Place each cycle in a separate layer with its signed coefficient. The support kernel is one-dimensional because every layer is a four-cycle and the relation is unique. The positive and negative parts give the entire fiber. Only the designated two rows and columns are allowed in each layer, and every table with these margins lies on the same support. Primitivity forces integer multiples of the difference and nonnegativity leaves exactly the two endpoints. Moreover, choosing a color in which both zero and $m-2$ are leaves gives two proportional first-axis vectors whose absolute ratio is $|w_{m-2}|$.

For $3\le a<16000$ and $b\ge5$ use this construction with $m=\lfloor(b+1)/2\rfloor$ and pad to the required dimensions. The target logarithmic order is then $\Theta(b)$. For bounded $b$ the scale is bounded uniformly in $c$ and the checkerboard move on a $2\times2\times2$ subtable forces degree four. Its two parity classes are the only tables with every line sum one on that subtable. This completes the estimate.

## Verification

Run in the code directory.

```
node dimensions.cjs
node forests.cjs
```

The first program builds the finite version with two disjoint matchings, verifies inducedness in the full union and checks the shift and square identities. It includes partial cycles when forming all allowed columns. It checks an integer relation and rank modulo three exactly one less than the column count, proving rational nullity one. The fields are $u,v$, allowed column count, actual support size, modular rank and degree. At $u=3,v=4$ these last four values are $20064,8400,20063,126100789566373776$. The second program verifies the four-cycle construction, its rank modulo two and, for $m\le8$, the count of feasible switch choices.
