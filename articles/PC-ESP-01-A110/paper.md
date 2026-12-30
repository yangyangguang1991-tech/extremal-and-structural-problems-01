# Markov and Graver degrees for prescribed line sums in fixed dimension

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A110

Fix $d\ge3$ and side lengths $3\le n_1\le\cdots\le n_d$. Put
$$
 P_j=\prod_{i=1}^j n_i,\qquad c_*=\min(n_1,n_3/n_2),\qquad
 L_3=P_2\log_2(1+c_*),\qquad
 L_j=\min(n_j,P_{j-1})L_{j-1}\quad(j\ge4).
$$
For tables with all coordinate line sums prescribed the Markov and Graver degrees satisfy
$$
 k_d L_d\le\log_2 D_d\le\log_2 G_d\le K_d L_d
$$
for positive constants depending only on $d$. We also show that every height from two to an exponential in the saturated scale admits a fiber requiring all its layers in one move. A final reduction handles sides of length one or two.

We include the three-dimensional construction from [companion note PC-ESP-01-A108](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A108/paper.md), the narrow case from [companion note PC-ESP-01-A105](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A105/paper.md) and the layer argument of [companion note PC-ESP-01-A109](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A109/paper.md) with its extension to whole vectors. The three-dimensional type argument also appears in [companion note PC-ESP-01-A107](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A107/paper.md). All ingredients needed here are given below.

## Definitions and related work

A fiber is the set of nonnegative integer tables with prescribed sums along every coordinate line. A move is an integer table with all these sums zero. Its degree is its positive mass and its type counts nonzero slices perpendicular to the last axis. A Markov basis connects every fiber by moves in either direction within the fiber. Write $D_d$ for the smallest possible maximum degree, and $G_d$ for the maximum degree of a Graver move, one admitting no decomposition into two nonzero moves in the same closed orthant. Repeated conformal splitting terminates by decreasing one-norm. Applying the summands keeps every cell between its endpoint values, so $D_d\le G_d$. When the base is fixed and the height can vary, write $M^*$ for the least uniform Markov type bound, allowing a different basis at each height, and $G^*$ for the supremum of Graver types.

For higher Lawrence configurations see [Santos and Sturmfels](https://arxiv.org/abs/math/0209326). [Onn, Thoma and Vladoiu](https://doi.org/10.1016/j.jpaa.2023.107589) give bounds for general integer configurations. [Yu (Section 5, Lemma 5.1)](https://optimization-online.org/wp-content/uploads/2026/10/local_threshold_preprint.pdf#page=14) constructs triangular ports in a colored triangulation of a sphere and glues them to study supports and vertex denominators. [Houlberg's preprint](https://aixiv.online/abs/2612.07830) studies the complementary regime of a fixed alphabet and growing dimension. Our implied constants depend on the fixed dimension and do not give uniform estimates in that regime.

[Koyama, Ogawa and Takemura, Proposition 4.11](https://arxiv.org/pdf/1405.2676#page=25) bound the Markov complexity below by $(a-2)(b^2-1)/4+b-1$ for $3\le a\le b$. For lower bounds on Graver complexity see [Berstein and Onn](https://arxiv.org/abs/0709.1500), [Kudo and Takemura](https://arxiv.org/abs/1102.4674) and [Finhold and Hemmecke](https://arxiv.org/abs/1311.3853). [De Loera and Onn](https://www.math.ucdavis.edu/~deloera/RECENT_WORK/markov3wayhard.pdf) prove universality for mandatory moves of three-way tables. We track the side lengths in a particular family of two-point fibers.

## An elementary bound on integer relations

Fix an orthant by changing column signs. A support-minimal nonzero nonnegative real relation has one-dimensional kernel on its support. Otherwise move along an independent kernel vector until a positive entry first vanishes. On the remaining one-dimensional kernel, cofactors of independent rows give an integer generator, which we divide by its content. In any nonnegative real relation we may remove the largest multiple of such a primitive generator that preserves nonnegativity and repeat. Each step deletes a coordinate. For an indecomposable integer relation, any multiple at least one implies that the original relation equals that generator. Otherwise subtracting one copy would leave a nonzero integer relation in the same orthant.

Thus with $s$ columns the one-norm of an indecomposable relation is at most $s$ times the largest one-norm of these generators. For $r$ rows and column norms at most $B\ge1$, a generator uses at most $r+1$ columns and each cofactor is bounded by $B^r$ by Hadamard's inequality. The resulting bound is $s(r+1)B^r$.

## A row basis on the exact support

Let $A_j$ be the line-sum matrix in the first $j$ dimensions. For the exact support $S$ of a nonzero real kernel vector put $s=|S|$ and $t=\dim\ker(A_j|_S)$. We choose a row basis from the given rows on $S$ and write $\Delta(S)$ for the largest absolute maximal minor of that row basis. Put
$$
 E_3=1,\qquad E_j=\begin{cases}
 L_{j-1}&n_j\ge P_{j-1},\\ E_{j-1}&n_j<P_{j-1}.
 \end{cases}
$$
Then $1\le E_j\le L_j$, the $E_j$ are nondecreasing and
$$
 L_j\ge P_{j-1}\log_2(1+c_*),\qquad
 P_j E_j\le n_j L_j.
$$
Indeed $\min(n_j,P_{j-1})\ge n_{j-1}$ for $j\ge4$. For the second inequality equality holds when $E_j$ is set to $L_{j-1}$, and otherwise the preceding inequality propagates using $n_{j-1}\le n_j$. In particular $P_{j-1}E_{j-1}\le L_j$.

We claim that there is a choice of basis satisfying
$$
 s\le C_j c_*(L_j+t E_j),\qquad
 \log_2\Delta(S)\le C_j(L_j+t E_j).
$$
Here $C_j$ depends only on $j$. We will use
$$
 \log_2\binom{s}{r}\le P\log_2(e(1+s/P)),\qquad 0\le r\le\min(P,s),
$$
from the usual $(es/r)^r$ estimate and monotonicity of $x\log(e(1+s/x))$.

**Three axes.** In each nonempty slice perpendicular to axis three the bipartite support graph has $e_i$ edges, $p_i,q_i$ incident vertices on the two sides and $k_i$ components after removing isolated vertices. Its kernel dimension is $d_i=e_i-p_i-q_i+k_i$. Negating the rows on one side gives oriented incidence, whose row dependencies are constants on components. Omit one vertex row per component and complete these local bases by $r\le P_2$ cross-slice rows. Then $\sum_i d_i=t+r$. Each vertex has degree at least two and every active slice has $d_i\ge1$, since its support comes from an actual nonzero slice with zero row and column sums. Hence $q_i\le e_i/2$, $e_i\le2n_1+2d_i$ and
$$
 s\le2n_1\min(n_3,t+P_2)+2(t+P_2).
$$
For $n_3\le P_2$ use $n_1n_3=c_*P_2$. Otherwise use $c_*=n_1$. This gives the support bound.

For $n_3\le P_2$ expand each maximal minor on the cross-slice rows. Their subdeterminants have magnitude at most one since a column meets at most one such row. Local minors also have magnitude at most one by oriented incidence. Expand along a column having fewer than two nonzeros, or use row dependence when all have both. Thus $\Delta\le\binom s r$, with logarithm $O(P_2\log_2(1+c_*)+t)$ by the preceding inequality and $\log(1+t/P_2)\le t/P_2$ for natural logarithms.

For $n_3>P_2$ take any nonzero maximal minor. The selected columns have full rank on the local rows. In each original component they therefore contain a spanning tree. The corresponding local tree determinant has magnitude one by leaf elimination. Eliminate the local entries of each remaining column using its tree. The resulting fundamental cycle has length at most $2n_1$, and distinct edges in its slice project to distinct cross-slice coordinates before restricting to the $r$ chosen rows. The remaining determinant has column norms at most $\sqrt{2n_1}$, yielding $\Delta\le(2n_1)^{P_2/2}$.

**Induction.** In dimension $j\ge4$, take local bases in the nonempty slices with supports $S_i$ and kernel dimensions $t_i$, then complete by $r\le P=P_{j-1}$ cross-slice rows. Then
$$
 \sum_i t_i=t+r,\qquad \ell=\#\{S_i\}\le\min(n_j,t+P).
$$
Write $B=L_j+t E_j$. When $n_j<P$, $\ell L_{j-1}\le L_j$. Otherwise $\ell L_{j-1}\le(P+t)L_{j-1}=B$. Also $(t+P)E_{j-1}\le B$. Thus
$$
 \sum_i(L_{j-1}+t_iE_{j-1})\le2B.
$$
This proves the support bound by addition. Expanding a maximal minor on the new rows gives
$$
 \Delta(S)\le\binom s r\prod_i\Delta(S_i).
$$
A nonzero term needs exactly as many local columns as basis rows in each block. The log of the product is $O_j(B)$ by the sum bound. The binomial contributes at most $P\log_2(e(1+C_jc_*B/P))=O_j(B)$ since $B/P\ge\log_2(1+c_*)\ge1$. Increase the constant after applying the support estimate. This proves the claim.

## From support bounds to all Graver moves

For a minimal relation in an orthant take $t=1$. The cofactor argument and the support bound give one-norm $2^{O_d(L_d)}$ since $E_d\le L_d$ and $\log_2(1+c_*)\le L_d$. When $n_d\le P_{d-1}$ the column count factor is at most $P_{d-1}^2$, absorbed since $L_d\ge P_{d-1}$.

For $n_d>P_{d-1}$ decompose each layer of a Graver move conformally into local Graver moves. Their counts form an indecomposable nonnegative integer relation, since any proper nonempty zero-sum submultiset can be taken from the original decomposition. For $d=3$ these local moves are simple alternating cycles of length at most $2n_1$. Direct positive entries from row to column, negatives in reverse with multiplicities, and decompose the balanced graph into simple cycles. Conversely a conformal summand on a simple cycle is zero or the full cycle. There are at most $2n_1 P_2^{n_1}$ signed possibilities by listing alternating vertices. Hence the count is at most
$$
 2n_1 P_2^{n_1}(P_2+1)(2n_1)^{P_2/2}
$$
by the relation bound. Multiplying by $2n_1$ gives one-norm with log $O(L_3)$.

For $d\ge4$ inductively the local one-norm is at most $M=2^{O_{d-1}(L_{d-1})}$. There are at most $(1+2M)^P$ possible columns in $P=P_{d-1}$ rows. The global one-norm is thus at most
$$
 M(1+2M)^P(P+1)M^P .
$$
Its logarithm is $O_d(P L_{d-1})=O_d(L_d)$. This proves the degree upper estimates. Since every active slice contributes positive mass, the same argument bounds type uniformly in the height by using the maximum of $L_d$ over heights at least $n_{d-1}$. For a smaller height pad with zero slices, which preserves conformal indecomposability.

## What is needed to start the induction

We prove two lower bounds. A circuit, meaning a primitive integer move with one-dimensional kernel on its support, will have a ratio of nonzero magnitudes at least $2^{k_d L_d}$. Also a two-point fiber with disjoint endpoint supports will force degree at least $2^{k_d L_d}$. The two examples may be different. For dimension three write $a=n_1,b=n_2,c=n_3$. The following construction gives the details needed from the three-dimensional argument.

## Induced matchings with a common numbering

We first give data at scale $N=2^{\nu}$ for all sufficiently large $\nu$. Let $X$ consist of $J\ge1$ copies of the binary $\nu$-cube and $Y$ of one copy. Write $x$ also for the binary word underlying a vertex on the left. Join $x,y$ when the Hamming weight of $z=x+y$ over the binary field is in $[0.49\nu,0.51\nu]$. We construct $g$ edge-disjoint induced matchings of size $r$, with a single numbering $p:X\to\{0,\ldots,r-1\}$ bijective on the left vertices of each matching. For context on dense graphs and induced matchings see [Alon, Moitra and Sudakov](https://arxiv.org/abs/1111.0253).

Put $k=\lfloor \nu/8\rfloor$, $s_0=\lfloor \nu/16\rfloor$ and $r=2^{s_0}$. At least $N/2$ differences $z$ qualify by the variance $\nu/4$ of a uniform word's weight. Inside each qualifying support choose a binary linear code of dimension $k$ with every nonzero weight greater than $\nu/50$. Indeed a random linear map into this support takes each nonzero input to a uniform word. For its weight $W$, Markov's inequality applied to $4^{-W}$ gives
$$
 \Pr(W\le \nu/50)\le4^{\nu/50}(5/8)^{|z|}.
$$
Even multiplied by $2^k-1$ this tends to zero, so a map meeting the weight condition exists and is injective.

Choose one random binary linear map from $\nu$ to $s_0$ coordinates. Its restriction to any of the codes fails to be onto with probability at most $(2^{s_0}-1)2^{-k}$, by testing the nonzero linear functionals on the target. By expectation some map is onto on at least $N/4$ of the chosen codes. Use this map, with outputs numbered, as $p$ on every copy. For each retained $z$ choose a subspace $U_z$ of its code mapped bijectively onto the target.

For each copy and coset $D$ of $U_z$ take the matching $(x,x+z)$ for $x\in D$. For distinct $x,x'$ in the same coset, $x+x'$ is supported in $z$ and has weight greater than $\nu/50$. Thus $|x+x'+z|<0.49\nu$, excluding every cross edge even in the original graph. An edge determines the copy, difference and coset, so these matchings are edge-disjoint. We have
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

Let $q=(x,y)$ range through $0\le x<u$, $0\le y<v$, with $u,v\ge1$. A step reads its input at $q$ and writes its output at $q+\tau$. A dash denotes a closed port.
$$
 \begin{array}{c|cc|c|l}
 \text{type}&\text{in}&\text{out}&\tau&\text{condition}\\ \hline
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

On a given cycle the shift $\tau_X$ or $\tau_Y$ of a vertex is zero except on the middle three vertices of an open output path, where it equals $\tau$. Thus the shift is determined by that vertex and $z$. Also $\delta_{XY}=\tau_Y-\tau_X$ depends only on the base edge. It is zero within a shared triple, and an edge leaving the triple has a private endpoint specifying the type and port.

## Enforcing the allowed cells by margins

First require that $XY$ be a graph edge and that both vertices belong to cycle $z$. These pair restrictions can be imposed by zero two-dimensional margins. Inducedness leaves precisely the intended cycle edges. Now put $B=-\tau_{X,1}-\tau_{Y,2}$ and require
$$
 I+J-K+B=0 .
$$
On the remaining cells its square is a sum of functions of pairs of indexed labels. For the products with $I,J,K$ respectively use
$$
 B=-\tau_{X,1}-\tau_{X,2}-\delta_{XY,2}
 =\delta_{XY,1}-\tau_{Y,1}-\tau_{Y,2}
 =-\tau_{X,1}-\tau_{Y,2}.
$$
Since a step moves along at most one axis, $B^2=\tau_{X,1}^2+\tau_{Y,2}^2$. The other products are already pair functions. The weighted sum of this square against any table is therefore fixed by the margins on the restricted cells. A table supported on the allowed cells gives zero, forcing every nonnegative table in its fiber to satisfy the equality wherever positive.

## The restricted kernel

In a fixed $(z,K)$ layer every allowed edge recovers
$$
 x=I-\tau_{X,1},\qquad y=J-\tau_{Y,2},\qquad x+y=K.
$$
Sharing a left endpoint fixes $x$ and hence $y$. The same holds from the right. Thus different parameters have disjoint vertex sets in the layer. At a fixed parameter each base vertex has only one possible index. A missing edge breaks a cycle into paths, on which zero row and column sums force zero by elimination from the ends. A complete cycle has just one multiplier for its alternating signs.

Fix a type and parameter and write these multipliers as $\lambda_{k,l}$, using zero for missing cycles. An ordinary middle edge records the matched pair and the bit. Edge-disjointness identifies the group and position. Its indices identify the parameter since the shift is zero. The cross-layer row equations for the two bits therefore give
$$
 \sum_l\lambda_{k,l}=0,\qquad
 \sum_l\lambda_{k,l}w_l=0,\qquad
 \lambda_{k,l}=t_k\alpha_l .
$$
An absent bit gives an empty sum. The internal boundary edge at bit one yields $t_{k+1}=-\alpha_Dt_k$, with the other bit automatic by the group sums. Thus a missing whole group forces the entire step to vanish.

Outside the rectangle the ordinary paths cannot be complete. Failure of a shortened range eliminates all groups for that parameter. If $q+\tau$ leaves the rectangle the last group lacks its output vertices, so it vanishes. These exclusions implement precisely the start conditions in the array above. Conversely every listed step has every cycle complete with $K=x+y$.

An edge inside an open state triple now records its state and parameter, which is $q$ on input and $q+\tau$ on output. At bit one the unique predecessor and successor give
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

For $a<16000$ and $b\ge100$, take $m=\lfloor(b+1)/2\rfloor$. This gives both logarithmic lower bounds because $L_3=O(b)$ with an absolute constant. In particular, when $n_1=3$ and $n_2\ge100$, the first-axis vectors are proportional with log ratio $\Omega(L_3)$ and at least six vector positions are nonzero.

For $b<100$ the quantity $L_3$ is bounded even as $c$ grows. The parity classes in a $2\times2\times2$ cube give the only two nonnegative integer tables with all cube line sums one, forcing degree four. For a separate circuit in the $3^3$ cube, prescribe on $\{0,1\}^3$ in lexicographic order
$$
 (0,0,-1,1,-1,1,1,0).
$$
Extend uniquely by zero line sums. To see uniqueness on the support, write $x_{ijk}$ for entries on the binary cube. The entries at $000,001,111$ vanish. Zeros at $012,120,210,202$ impose
$$
 x_{010}+x_{011}=x_{100}+x_{110}
 =x_{010}+x_{110}=x_{100}+x_{101}=0 .
$$
These leave exactly the displayed vector up to scale. Entry $221$ is two. The circuit is primitive and its ratio is at least two, enough after decreasing the absolute constant. Zero margins pad any dimensions.

## Replacing cells or first-axis vectors

Call $H$ a circuit if it is a primitive integer array with zero line sums and one-dimensional kernel on its exact support. Here primitive means the nonzero entries have gcd one. Take a circuit in $q\ge3$ dimensions. We may vary all $p=q$ axes, thinking of $H_v$ as a scalar at each position $v$. We will also allow the first axis to stay fixed, with $p=q-1$ varying axes and $H_v$ denoting a whole vector along the first axis. Such a vector has sum zero. Number the varying axes from one to $p$.

Choose distinct nonzero positions $v^-,v^+$ such that $H_{v^+}=\gamma H_{v^-}$ with $|\gamma|>1$. Choose a further $p$ distinct nonzero positions as markers and retain at least one unchosen nonzero position. At each selected $v$ use a tuple of fresh labels $x$ and subtract
$$
 H_v\otimes\bigotimes_{i=1}^p(e_{v_i}-e_{x_i})
$$
from $H$, interpreting the scalar case as multiplication. This preserves line sums. It removes $v$ and puts copies of $\pm H_v$ at the other corners of the box. In a given layer use disjoint sets of fresh labels in each axis for different boxes.

The resulting support kernel is still one-dimensional. In each active component the corners other than the old one are connected by single-coordinate changes, since each can reach the all-new corner without visiting the old one. Along any such edge at least one other coordinate has a fresh label. Only these two endpoints occur on the corresponding line, so their coefficients are opposite. The old component is recovered uniquely, with the sign determined by the corner having just one new label. Absent components remain zero. In the vector case the line sum along the first axis forces the recovered vector to sum to zero. Lines with all transverse labels old now reproduce exactly the old equations, even when several removed positions were on such a line. Thus restoration is injective on kernels and the explicit replacement gives a nonzero solution. Primitivity is preserved because every old magnitude still occurs.

## Coupling layers

On varying axis $i$ reserve $p+2$ disjoint sets of $s_i$ fresh labels, one set for each marker and two more for boundary parity. With available height $h$ use $T$ groups of $2^p$ layers, indexed by $(k,\epsilon)$ for $0\le k<T$ and $\epsilon\in\{0,1\}^p$, where
$$
 T\le\min\left\{\frac h{2^p},\ \frac{\prod_i s_i}{2^{p-1}},\ \prod_i(s_i-1)\right\}.
$$
Replace the same positions in every layer. For marker $i$ choose the tuple from its reserved sets to encode $(k,\epsilon_{\widehat i})$ injectively, omitting the $i$th bit. Exactly two layers share this tuple.

For each boundary $j=0,\ldots,T$ use the label sets of its parity. Fix one reference tuple $o$ per parity. At internal boundaries choose distinct tuples $z_j$ in the corresponding sets differing from $o$ in every coordinate. At the two ends use $z_j=o$. Define $x_j(\epsilon)_i$ to be $o_i$ if $\epsilon_i=0$ and $(z_j)_i$ otherwise. The positions $v^-,v^+$ in group $k$ use $x_k(\epsilon),x_{k+1}(\epsilon)$, respectively. Adjacent boundaries have distinct parities.

Write $H_{k,\epsilon}$ for the primitive layer after replacement. In any relation on these supports each layer is a multiple $\lambda_{k,\epsilon}H_{k,\epsilon}$. The all-new corner of marker $i$, in any active component, forces equal and opposite coefficients for the two layers sharing its tuple. Thus
$$
 \lambda_{k,\epsilon}=(-1)^{|\epsilon|}t_k .
$$
Each entire marker term cancels, as does the repeated original array. By multilinearity the boundary term uses
$$
 \sum_\epsilon(-1)^{|\epsilon|}
 \bigotimes_i(e_{v_i}-e_{x_j(\epsilon)_i})
 =\bigotimes_i(e_{(z_j)_i}-e_{o_i})=:F_j .
$$
The two end terms vanish. The internal $F_j$ are independent because the corner $z_j$ with no reference coordinate occurs only in its own term. Hence the remaining equations are exactly
$$
 t_{j-1}H_{v^+}+t_jH_{v^-}=0,\qquad
 t_j=-\gamma t_{j-1}\quad(1\le j<T).
$$
This proves one-dimensionality. Normalize the full array to a primitive integer circuit. Its layer coefficients are integers by layer primitivity. Comparing an unchanged position in the first and last groups gives ratio $|\gamma|^{T-1}$, including proportional vectors when the first axis stays fixed.

## The entire fiber and the range of forced types

Use the positive and negative parts of the circuit as endpoints. All old-label positions outside the retained support are zero in every layer, by the cross-layer totals. A fresh label specifies its box and axis value within its layer. Its joint counts with any other axis are fixed, since within a layer one can sum a prescribed $(q-1)$-dimensional margin down to any two axes for $q\ge3$. Thus the other varying labels must belong to that box, and a fixed first-axis component must be active there. Fresh labels absent from the layer have marginal count zero. This excludes every other cell. Integer solutions on the remaining support differ by integer multiples of the primitive circuit, leaving just the two endpoints by nonnegativity. Their degree is at least $|\gamma|^{T-1}$.

There is more freedom in the height. Replace each layer with coefficient $\lambda$ by copies whose positive integer weights sum to $|\lambda|$, keeping its sign. Give each copy the local margins of the positive part of its signed, weighted primitive layer and use the corresponding cross-layer totals. The same support restriction applies to every copy. For signed primitive layer $L$ and weight $v$ all local choices on this support are
$$
 (v-j)L^+ + j L^-,\qquad 0\le j\le v,\quad j\in\mathbb Z,
$$
by the one-dimensional primitive layer kernel. Summing switch counts $j$ in each original layer, with signs restored, gives an integral subrelation of the full primitive coefficient vector. That vector has gcd one, since a common divisor would divide the full circuit. The subrelation is proportional and bounded in the same orthant, hence zero or the full relation. Every copy is then at the corresponding endpoint. Splitting weights successively into positive parts realizes every height in
$$
 \left[\,2^pT,\quad 2^p\sum_{k=0}^{T-1}|t_k|\,\right]
$$
with a two-point fiber whose endpoints differ in every layer.

## Uniform choices of side lengths

Suppose the sorted side lengths $n_i$ are reduced to sorted $m_i$ with $\eta n_i\le m_i\le n_i$, $0<\eta\le1$. Then
$$
 L_j(m_1,\ldots,m_j)\ge\eta^{j(j-1)/2} L_j(n_1,\ldots,n_j).
$$
Indeed $P_2$ retains a factor $\eta^2$, the argument $c_*$ retains a factor $\eta$ and $\log(1+\eta c_*)\ge\eta\log(1+c_*)$ by concavity. Each successive minimum retains a factor $\eta^{i-1}$.

Use thresholds $B_3=100$ and
$$
 B_{q+1}=\max(4B_q,16(q+2),16\cdot2^q).
$$
For each varying axis with $n_i\ge8(q+2)$ keep $\lfloor n_i/2\rfloor$ old labels and $s_i=\lfloor n_i/(2(p+2))\rfloor$ labels in each fresh set. Then $s_i\ge4$ and $s_i-1\ge n_i/(4(p+2))$. When $h=n_{q+1}\ge B_{q+1}$ take $T$ to be the floor of the minimum in the layer construction. All three bounds there are at least four, so
$$
 T-1\ge \frac12\min\left\{\frac h{2^p},\
 \frac{\prod_{\text{varying }i} n_i}{2^{p-1}(4(p+2))^p}\right\}.
$$
The only axis we keep fixed in this construction has length three. Thus $T-1=\Omega_q(\min(h,P_q))$.

**The case with first side three.** Strengthen the circuit assertion for $n_1=3$ and $n_2\ge B_q$ to require two proportional first-axis vectors with log ratio $\Omega_q(L_q)$ and at least $q+3$ nonzero vector positions. The narrow construction gives the initial case. If $n_2\ge B_{q+1}$, halve the varying sides with rounding down. They still meet the preceding threshold. The comparison above with $\eta=1/3$ preserves the scale. Apply the vector construction with $p=q-1$. Two proportional positions and $p$ markers leave an unchanged position. The number of nonzero vector positions increases since each box replaces one by $2^p-1$ and the layers are distinct. The unchanged position in the extreme groups supplies proportional vectors with log ratio $\Omega_q(\min(h,P_q)L_q)$. The fiber construction gives the degree assertion at the same time.

**All sides.** Induct on $d=q+1\ge4$. If $n_2\ge B_d$ and $n_1\ge8(q+2)$, vary all $q$ base axes. Use the inductive circuit in the halved base with $\eta=1/3$. Every nonzero array with zero line sums has at least $2^q\ge q+3$ active cells by repeatedly taking two nonempty slices, so enough positions exist. As above, the log ratio and log degree are both $\Omega_d(L_d)$. If $n_2\ge B_d$ but $n_1<8(q+2)$, reduce $n_1$ to three and use the strengthened construction. The comparison applies with $\eta=3/(8(q+2))$ and zero margins restore unused labels.

When $n_2<B_d$, delete the first axis temporarily and denote the resulting scales by primes. Both $L_4$ and $L'_3$ are comparable to $n_3$ with constants depending only on $B_d$, since $n_3\le\min(n_4,P_3)\le P_2 n_3$ and the logarithmic factors are between one and $\log_2(1+B_d)$. At subsequent steps the ratio of the original minimum to the reduced one is between one and $n_1$. Thus $L_d=\Theta_d(L'_{d-1})$ even for unbounded later sides.

For an inductive circuit $H$ in the reduced shape, take $(e_0-e_1)\otimes H$ with all further slices zero. The new support kernel has the same dimension since the first-axis equations force opposite slices. Primitivity and coefficient ratios are preserved. For the fiber of its positive part, the sum across the first axis fixes the absolute values $|H|$ as totals, and all unused slices are zero by their internal margins. No cell outside the new support can occur. This yields precisely the two endpoints with degree at least the original coefficient ratio, even if the old support alone did not force its fiber. The three cases complete the induction.

## Type at a prescribed height

Let $q=d-1$. For all base lengths at least three define the saturated scale
$$
 F_3(n_1,n_2)=n_1n_2\log_2(1+n_1),\qquad
 F_d=P_q L_q\quad(d\ge4).
$$
This is the maximum of $L_d$ over heights at least $n_q$. We claim that for a constant $c_d>0$ all heights $2\le h\le2^{c_d F_d}$ admit a two-point fiber requiring type $h$. By the upper bound already proved this also determines the logarithmic order of $M^*$ and $G^*$ as the base grows.

We give a three-dimensional proof using the same matching data. For $a$ sufficiently large use the largest power of two $N\le a/12$ and $J=\lfloor b/(12N)\rfloor$. Then $JN^2=\Theta(ab)$. Use just one type of ordinary and internal paths. Replace both external paths by ordinary four-edge boundary paths in the respective parity sets, with distinct unused pairs, always taking bit zero. The pair sets now have sizes $JN,N$ and $g+1\le JN^2$. The left side needs $r+2+6N\le a$ vertices and the right side $12JN\le b$. The same inducedness and middle-edge argument gives precisely the one-dimensional relation $t_k\alpha_l$ with $t_{k+1}=-\alpha_D t_k$. In primitive integer form its final $E$ coefficient has magnitude at least $A^{g-1}$. The narrow construction covers bounded $a$ with zero padding. Thus after removing zero terms we have $s'=O(ab)$ induced cycles whose primitive relation has one-norm $N'\ge2^{c_0F_3}$ for some absolute $c_0>0$. For finite exceptions use two opposed four-cycles.

Orient the cycles to make all relation coefficients positive. Split each coefficient into positive integer parts and give each part $v$ a separate layer with margin $v$ on the cycle's vertices, zero elsewhere. Fix the cross-layer total to the sum of the corresponding positive parts. It vanishes outside the graph, so inducedness leaves only the cycle in the allowed vertices. Thus every local choice alternates $v-j,j$ around it. The same primitive switch argument as for boxes gives a two-point fiber for every $s'\le h\le N'$. For $h>b$ and $h\le2^{c_0F_3}$ choose the first pair $(x,y)$ along $(3,3),(3,4),\ldots,(3,b),(4,b),\ldots,(a,b)$ with $c_0F_3(x,y)\ge\log_2 h$. Consecutive scales differ by at most a constant factor. Hence $s'=O(1+\log h)\le h$ for large $h$, and $N'\ge h$. Pad both base axes. Decreasing $c_3$ excludes the finitely many smaller exceptions with $b<h$.

For $d\ge4$ and $h\ge n_q$ in the cases $n_2\ge B_d$, the layer construction at this height has lower splitting endpoint at most $h$. Its upper endpoint has logarithm at least
$$
 (T-1)\log_2|\gamma|=\Omega_d(\min(h,P_q)L_q).
$$
For $h\le P_q$ this covers $\log_2 h$ for all sufficiently large $h$. For $h>P_q$ it covers the asserted interval after choosing $c_d$ small. The bounded exceptions with $h\ge n_q$ have bounded base and can be excluded by one further decrease of $c_d$.

When $n_2<B_d$ the same comparison after deleting the first side gives $F_d=\Theta_d(F'_{d-1})$ by taking heights large enough to saturate both scales. Tensor the lower-dimensional two-point difference with $e_0-e_1$ along the omitted base axis, preserving the height and all active layers as explained below. This proves the induction for these bases.

For $2\le h$ no larger than the longest base side, put the $h$ four-cycles $(f_0-f_1)(e_i-e_{i+1})^\top$ in separate layers with indices cyclic modulo $h$. The only relation is constant. Unit margins on the two active rows and columns allow just the two matchings per layer. Fixing their total forces all choices alike, so the two endpoints differ in every layer. Additional base axes can be inserted by tensoring the difference $H$ with $e_0-e_1$. Indeed the new cross-slice total is $|H|$ and the two slices have prescribed old margins. The first slice must be one of the two old endpoints, determining the other. Zero margins pad unused labels.

## Sides of length one or two

A side of length one fixes each entry by a line sum, so degree zero suffices. Assume henceforth all sides have length at least two. For a side of length two every move is $(H,-H)$ where $H$ is a move on the remaining axes. Conformal decompositions correspond in both directions. For an old Graver move $H$, the tables $(H^+,H^-)$ and $(H^-,H^+)$ therefore form an indispensable pair. Indeed the slice totals fix $|H|$ and the amount subtracted from $H^+$ in the first slice is a conformal submove of $H$. Only zero and $H$ are possible. Hence
$$
 D_d(2,n_2,\ldots,n_d)=G_d(2,n_2,\ldots,n_d)=2G_{d-1}(n_2,\ldots,n_d).
$$
Iterate as needed. In two dimensions simple alternating cycles give $G_2(a,b)=\min(a,b)$, and in one dimension zero-sum atoms are differences of unit vectors so $G_1=1$. In particular all sides two give degree $2^{d-1}$.

## Finite checks

Run in the code directory.

```
node dimensions.cjs
node forests.cjs
node small-array.cjs
node equal-lines.cjs
node unequal-lines.cjs
node mixed-layers.cjs
```

The first two checks test the indexed path and the narrow construction, including ranks modulo three and two respectively. The small cube has 17 supported cells, rank 16 modulo two and entry two at $221$. The next two checks test scalar and whole-vector replacements, intersecting the active cross-layer cells with the local projections and checking all line equations. In the vector case $m=8$ gives a ratio of three. With eight groups there are 2432 supported cells, 362 distinct base positions, rank 2431 modulo two and degree 708480. The last program counts the feasible switches for every intermediate height of two finite induced-cycle examples. It reports two choices in each case. The rank checks combine a modular lower bound and an explicit nonzero integer relation.
