# Markov and Graver complexity of complete bipartite graphs with growing parts

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A107

Let $3\le a\le b$. For the incidence matrix of $K_{a,b}$, the logarithms of both Markov and Graver complexity have order $ab\log a$ with absolute constants. More precisely, there is $c>0$ such that for every integer $2\le h\le 2^{c ab\log_2 a}$ some fiber in $h$ layers has exactly two points differing in every layer. We also obtain indispensable moves of degree $2^{\Omega(ab\log a)}$ using $O(ab)$ layers. The corresponding degree problem with a prescribed third side is treated in [companion note PC-ESP-01-A108](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A108/paper.md).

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

## Realizing every intermediate layer count

Let a subgraph of $K_{a,b}$ contain induced even cycles with signed alternating matrices $C_j$ whose rational relation space is one-dimensional. Remove zero coefficients from a primitive relation, orient the cycles accordingly and write $\sum_j b_j C_j=0$ with $b_j>0$ integers of gcd one. If $\sum_j k_j C_j=0$ with integers $0\le k_j\le b_j$, then $k=0$ or $k=b$.

Partition each $b_j$ into arbitrary positive integer parts. For every part $v$ introduce a separate layer with margin $v$ on the vertices of that cycle and zero on the other vertices. Fix the total to the sum of all $v C_j^+$. The negative choices give the same total. Outside the graph this total vanishes, so every layer there is zero by nonnegativity. On its allowed vertices the graph is exactly the cycle. The row and column equations force alternating entries $v-t,t$ with $0\le t\le v$ integral. The total of the values $t$ within each group gives the vector $k$ above, leaving just the two endpoints. Every layer changes between them.

Consequently if there are $s'$ nonzero coefficients and $N'=\sum_j b_j$, every integer $h$ in $[s',N']$ occurs as the type of an indispensable move in exactly $h$ layers. Start with one part per group and split a nonsingleton part into two until all parts are units. The degree is at least $N'$ throughout.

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

## Encoding words by cycles

Take $N$ the largest power of two at most $a/12$, with $a$ sufficiently large, and $J=\lfloor b/(12N)\rfloor$. Thus $N>a/24$ and $J\ge b/(24N)$. Use the matching data above. Create left vertices $P_0,\ldots,P_{r+1}$ and $M_{f,y,\epsilon}$, and right vertices $S_{f,x,\epsilon},T_{f,x,\epsilon}$, with $f\in\{0,1,2\}$ and $\epsilon\in\{0,1\}$. The part sizes are $r+2+6N\le a$ and $12JN\le b$. Pad with isolated vertices. The graph contains the edges of the paths
$$
 P_i,\ S_{f,x,\epsilon},\ M_{f,y,\epsilon},\ T_{f,x,\epsilon},\ P_{i+1}
$$
as specified below, with the subscripts of $P$ cyclic modulo $r+2$. Each path carries signs $+,-,+,-$ on successive edges.

At positions $0\le i<r$ take $f=0$ and allow every graph edge $(x,y)$ with $p(x)=i$, and either bit. At positions $r,r+1$ take $f=1,2$ respectively and allow all pairs and either bit. Order the matchings as groups $1,\ldots,g$. Choose distinct pairs in $X\times Y$ for boundaries $h=0,\ldots,g$, possible since $g+1\le JN^2$. Boundary $h$ uses position $r+(h\bmod2)$. Each group $k$ uses its matching at the ordinary positions and the pairs of boundaries $k-1,k$ at the remaining positions.

There is a cycle for every word $w_l$ in each group. At ordinary positions the bits are its entries. At an internal boundary $h$, the bit is one only for word $D$ in group $h$ and word $E$ in group $h+1$. At boundaries zero and $g$ it is always zero.

Every cycle is simple and induced. Ordinary matched endpoints are distinct on each side. The other two positions have separate labels. An $S$ or $T$ has a unique possible neighbor among the $P_i$, determined by $p$ or by its class $f$. An extra edge to an ordinary $M$ would give a cross edge of the induced matching. Each other class has only one selected $M$ and one selected pair $S,T$, with both required edges already present.

## Computing the kernel

In a relation on cycles let $\lambda_{k,l}$ be the coefficient of word $l$ in group $k$. A middle edge of an ordinary path contains both $x,y$, identifying the group and position by edge-disjointness. Summing separately on the two bits, including an empty sum if necessary, gives
$$
 \sum_l\lambda_{k,l}=0,\qquad \sum_l\lambda_{k,l}w_l=0.
$$
Thus $\lambda_{k,l}=t_k\alpha_l$. A middle edge at bit one of internal boundary $h$ gives $t_{h+1}=-\alpha_D t_h$. The bit-zero equation follows by total sum zero. The end boundaries give no further equation. These conditions suffice since each path with fixed pair and bit now has zero total coefficient. Shared outer edges only add sums that already vanish.

This proves one-dimensionality. In the primitive integer relation $t_1$ is a nonzero integer by $\alpha_E=1$. Thus $|t_g|\ge A^{g-1}$ regardless of any common factor removed during normalization. The number of nonzero coefficients is at most $g(r+2)=O(ab)$, while
$$
 \log_2 |t_g|\ge (g-1)\log_2 A=\Omega(ab\log a).
$$
The induced-cycle construction yields both a type lower bound with unit parts and a degree lower bound with only $O(ab)$ layers.

## A narrow construction

Take $m\ge3$ labels $0,\ldots,m-2,*$. For each $1\le i\le m-2$ take the block $\{i,i-1\}$, adjoining $i-5$ when $i\ge5$. Give it color $i\bmod3$. Intersecting distinct blocks have index difference one, four or five, so same-color blocks are disjoint. In each color make all remaining labels one block containing $*$. Direct stars in the blocks from leaves to centers $i$ or $*$ respectively. For each edge $s\to t$ of color $c$ take the four-cycle
$$
 (f_c-f_{c+1})(e_s-e_t)^\top
$$
using row and column unit vectors, with row indices modulo three.

A relation with coefficients $\lambda_{st}$ indexed by colored edges holds precisely when the three sums of $\lambda_{st}(e_s-e_t)$, one per color, equal a common vector $w$. Its sum on every block must vanish and conversely its leaf values uniquely give the coefficients. The ordinary blocks force $w_i=-w_{i-1}$ up to index four, then $w_i=-w_{i-1}-w_{i-5}$. The total sum fixes $w_*$. All remaining blocks then have zero sum. Taking $w_0=1$ gives the primitive generator since zero is a leaf in every color. Signs alternate and magnitudes at least double every five steps. The final ordinary label occurs as a leaf in two colors, as does every ordinary label except zero. Thus the relation has $2m-1$ terms and a coefficient of magnitude $2^{\Omega(m)}$.

Place each cycle in a separate layer with its signed coefficient. The support kernel is one-dimensional because every layer is a four-cycle and the relation is unique. The positive and negative parts give the entire fiber. Only the designated two rows and columns are allowed in each layer, and every table with these margins lies on the same support. Primitivity forces integer multiples of the difference and nonnegativity leaves exactly the two endpoints. Moreover, choosing a color in which both zero and $m-2$ are leaves gives two proportional first-axis vectors whose absolute ratio is $|w_{m-2}|$.

## Forcing all layers at a prescribed height

Write $F(a,b)=ab\log_2 a$. We have shown with uniform constants $C,c_0>0$ that on every rectangle with $3\le a\le b$ there is a primitive relation of induced cycles with $s'\le Cab$ and $N'\ge2^{c_0F(a,b)}$. For bounded $a$ use the narrow construction with $m=b$, padding by zero margins. Finite exceptions can use two oppositely oriented four-cycles with unit coefficients, decreasing $c_0$ as necessary.

For each $2\le h\le b$, use $h$ labels cyclically and columns $(f_0-f_1)(e_i-e_{i+1})^\top$ with indices modulo $h$. The only relation is the constant vector, so height $h$ is forced. For $h>b$ with $h\le2^{c_0 F(a,b)}$, move through the nested rectangles
$$
 (3,3),(3,4),\ldots,(3,b),(4,b),\ldots,(a,b)
$$
and stop at the first $(x,y)$ with $c_0F(x,y)\ge\log_2 h$. Successive values grow by a bounded factor, so $xy=O(1+\log h)$. Hence $s'\le Cxy\le h$ for all $h$ above an absolute threshold, and $N'\ge h$. Partitioning as above attains exactly $h$, then pad the first two axes. When $b<h$ lies below the threshold, both sides are bounded. Reducing the exponent constant to an absolute $c>0$ excludes those finitely many triples. We conclude that every height
$$
 2\le h\le 2^{c ab\log_2 a}
$$
admits a two-point fiber requiring a move of type $h$. No larger type is possible at that height.

## Finite checks

The finite version uses $N=16$, $r=4$ and words $0000,1000,1100,0110,1011,0001$ in that order. The middle four form an upper triangular matrix with unit diagonal. The affine relation is $(-2,2,-1,1,-1,1)$, with $E$ last and $D$ second. Here $A=2$.

Use $d=4$ and join vertices at distance two. Take $p(x)$ to be the bitwise exclusive or of the upper and lower two bits. For each difference $3,6,9,12$ take the cosets of words supported on that difference. This gives sixteen induced matchings. Run in the code directory.

```
node bipartite.cjs
node mixed-layers.cjs
```

The first program checks inducedness in the union graph, exact cancellation and rank modulo two, reporting group count, cycle count, edge count, rank and the forced type with unit parts. A final field counts feasible choices among local choices for one or two groups. The second program tests every intermediate height for one and two groups, splitting earlier coefficients first. For each coefficient it convolves the local counts by the aggregate switch value and enumerates those aggregate values with their multiplicities. The final field is two in every test, including the case of 24 layers with $2^{24}$ possible local choices. This checks the finite mechanism independently of the asymptotic inverse matrix theorem.
