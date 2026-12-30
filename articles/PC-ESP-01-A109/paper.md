# Degree and type bounds for tables with an equal-sided base

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A109

Fix $d\ge4$ and prescribe all line sums of a table of shape $n\times\cdots\times n\times h$ with $h\ge n$. As $n$ grows, uniformly in $h$,
$$
 \log_2 D_d=\Theta_d\!\left(n^{d-2}\min(h,n^{d-1})\right),\qquad \log_2 G_d=\Theta_d(\log_2 D_d).
$$
Allowing arbitrary heights, the logarithms of both type complexities have order $n^{2d-3}$. In fact every height $2\le h\le2^{c_d n^{2d-3}}$ admits a two-point fiber requiring a move involving all $h$ layers, for some $c_d>0$. Our three-dimensional starting circuit uses three consecutive moduli for the vertex labels. For general side lengths see [companion note PC-ESP-01-A110](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A110/paper.md).

## Definitions and related work

A fiber is the set of nonnegative integer tables with prescribed sums along every coordinate line. A move is an integer table with all these sums zero. Its degree is its positive mass and its type counts nonzero slices perpendicular to the last axis. A Markov basis connects every fiber by moves in either direction within the fiber. Write $D_d$ for the smallest possible maximum degree, and $G_d$ for the maximum degree of a Graver move, one admitting no decomposition into two nonzero moves in the same closed orthant. Repeated conformal splitting terminates by decreasing one-norm. Applying the summands keeps every cell between its endpoint values, so $D_d\le G_d$. When the base is fixed and the height can vary, write $M^*$ for the least uniform Markov type bound, allowing a different basis at each height, and $G^*$ for the supremum of Graver types.

For higher Lawrence configurations see [Santos and Sturmfels](https://arxiv.org/abs/math/0209326). [Onn, Thoma and Vladoiu](https://doi.org/10.1016/j.jpaa.2023.107589) give bounds for general integer configurations. [Yu (Section 5, Lemma 5.1)](https://optimization-online.org/wp-content/uploads/2026/10/local_threshold_preprint.pdf#page=14) constructs triangular ports in a colored triangulation of a sphere and glues them to study supports and vertex denominators. [Houlberg's preprint](https://aixiv.online/abs/2612.07830) studies the complementary regime of a fixed alphabet and growing dimension. Our implied constants depend on the fixed dimension and do not give uniform estimates in that regime.

## An elementary bound on integer relations

Fix an orthant by changing column signs. A support-minimal nonzero nonnegative real relation has one-dimensional kernel on its support. Otherwise move along an independent kernel vector until a positive entry first vanishes. On the remaining one-dimensional kernel, cofactors of independent rows give an integer generator, which we divide by its content. In any nonnegative real relation we may remove the largest multiple of such a primitive generator that preserves nonnegativity and repeat. Each step deletes a coordinate. For an indecomposable integer relation, any multiple at least one implies that the original relation equals that generator. Otherwise subtracting one copy would leave a nonzero integer relation in the same orthant.

Thus with $s$ columns the one-norm of an indecomposable relation is at most $s$ times the largest one-norm of these generators. For $r$ rows and column norms at most $B\ge1$, a generator uses at most $r+1$ columns and each cofactor is bounded by $B^r$ by Hadamard's inequality. The resulting bound is $s(r+1)B^r$.

## Upper bounds

Put $q=d-1$. When $n\le h\le n^q$, the line matrix has $n^q+qhn^{q-1}$ rows, $hn^q$ columns and column norms $\sqrt{q+1}$. The logarithm of the degree bound is $O_q(hn^{q-1})$.

For all heights first decompose each slice conformally into local Graver moves. There are $qn^{q-1}$ local rows, $n^q$ columns and column norms $\sqrt q$. Thus the local one-norm is at most $B_0=2^{O_q(n^{q-1})}$ and the number of possible signed local moves at most $(1+2B_0)^{n^q}$. Their multiplicities in a global Graver move form an indecomposable nonnegative integer relation because a proper nonempty zero-sum submultiset could be removed in the original slices. Using the local moves as columns in $n^q$ rows bounds their total count by
$$
 (1+2B_0)^{n^q}(n^q+1)B_0^{n^q}=2^{O_q(n^{2q-1})}.
$$
Type is at most this count and the one-norm at most $B_0$ times the count. This proves the asserted upper bounds.

## A three-dimensional circuit with a large ratio

We need only a one-dimensional kernel on the chosen support. That support need not itself define a face. On $(\mathbb Z/9)^2$ take triangles
$$
 U_{a,b}=\{(a,b),(a+1,b),(a,b+1)\},\qquad
 V_{a,b}=\{(a+1,b),(a,b+1),(a+1,b+1)\}.
$$
Color vertices by $a+2b\bmod3$. Each triangle contains all colors and each edge belongs to one triangle of each kind. Take even $t\ge2$ and $N=t(t-1)$ copies, indexed $0\le l<N$. Delete $V_{0,0},V_{4,0}$ except in the last copy, and $U_{0,4}$ except in the first. The first two holes serve as outputs, the third as input. Identify each output with the next copy's input by color.

The three designated vertex sets are separated by cyclic distance at least three in some coordinate for each pair, so they have neither edges between them nor common neighbors. Within a copy the retained triangles are connected through edges with two retained neighbors. In row $b$, the pairs linking $U_{a,b}$ to $V_{a,b}$ and $V_{a-1,b}$ form a cycle before deletions. Rows one through eight remain connected individually since at most one face is missing in each. They connect by pairs $V_{a,b},U_{a,b+1}$. Every remaining $U$ in row zero connects to row eight and every remaining $V$ there to row one.

Use moduli $m_0=t-1,m_1=t,m_2=t+1$, pairwise coprime since $t$ is even. Each pair has product at least $N$. Give an ordinary vertex $v$ of color $s$ label $(v,l\bmod m_s)$. At a deleted input vertex use $(P,l\bmod m_s)$ and at a deleted output vertex use $(P,(l+1)\bmod m_s)$, with $P$ a separate symbol. Sorting the three labels by color defines a cell. In each color at most $24$ ordinary vertices per copy lie outside the three designated triangles. Only three more ordinary labels are needed for the undeleted end triangles. Including the shared labels gives at most $25m_s+3$ labels in that color.

Two ordinary endpoint labels recover the edge and copy by the residue pair. With one ordinary endpoint, its base vertex can neighbor only one designated triangle, and the shared endpoint's color fixes the corresponding vertex. For an output subtract one from its residue before recovering the copy. Two shared endpoints must lie on one hole and identify exactly the intended junction by the pair of residues. Every retained triangle contains an ordinary vertex. An edge involving it recovers the copy and base edge, and the two possible adjacent base triangles have distinct third labels since two different designated holes cannot meet that neighborhood. Thus no cells coincide. There are $159N+3$ cells.

The zero sums at unglued edges force values $x_l$ on $U$ and $-x_l$ on $V$ by connectivity. A shared edge gives $2x_l-x_{l+1}=0$ since the two outputs each expose a $U$ and the input exposes a $V$. These are all equations. Taking $x_0=1$ gives a primitive circuit with coefficient ratio $2^{N-1}$. For side bound $n$ take the largest even $t$ with $25(t+1)+3\le n$. This gives a log ratio at least $n^2/625-O(n)$ in base two.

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

## Dimensions and lower estimates

Induct on $q\ge3$ to construct a $q$-dimensional circuit with all sides bounded by $n$ and a log ratio $\Omega_q(n^{q-1})$. The three-dimensional starting case was proved above. Every nonzero zero-line-sum array has at least $2^q$ cells in its support. At least two slices are nonempty and the same argument applies recursively within each. Thus $q+3$ distinct positions are available.

For the induction step take all $p=q$ axes varying. Use $\lfloor n/2\rfloor$ old labels and $s=\lfloor n/(2(q+2))\rfloor$ fresh labels in each reserved set. Take
$$
 T=\left\lfloor\min\{h/2^q,\ s^q/2^{q-1},\ (s-1)^q\}\right\rfloor .
$$
Then $T-1=\Omega_q(\min(h,n^q))$ uniformly for $h\ge n$ and large $n$. With $h=n$ the unchanged position gives the next circuit with log ratio $\Omega_q(n^q)$, proving the induction. At general $h\ge n$ the forced move gives the log degree lower bound $\Omega_q(n^{q-1}\min(h,n^q))$ after padding unused layers with zeros.

For the type assertion, the lower endpoint of the splitting interval is at most $h$. Its upper endpoint has logarithm at least $(T-1)\log_2|\gamma|=\Omega_q(n^{q-1}\min(h,n^q))$. This exceeds $\log_2 h$ throughout $n\le h\le n^q$ for large $n$, and covers the remaining claimed heights by taking $c_d$ sufficiently small.

For $2\le h$ no larger than the longest base side, put the $h$ four-cycles $(f_0-f_1)(e_i-e_{i+1})^\top$ in separate layers with indices cyclic modulo $h$. The only relation is constant. Unit margins on the two active rows and columns allow just the two matchings per layer. Fixing their total forces all choices alike, so the two endpoints differ in every layer. Additional base axes can be inserted by tensoring the difference $H$ with $e_0-e_1$. Indeed the new cross-slice total is $|H|$ and the two slices have prescribed old margins. The first slice must be one of the two old endpoints, determining the other. Zero margins pad unused labels.

## Exact checks

Run in the code directory.

```
node residue-layers.cjs
node equal-lines.cjs
```

The first check uses even parameters $2,4,6,8,10,14$. It verifies distinct cells, label counts, integer cancellation and rank modulo two. The final example has $182$ copies, label counts $328,353,378$, support size $28941$, rank $28940$ and ratio $2^{181}$. The integer relation gives the matching rational rank upper bound. The second check uses two copies without residue compression and five replacements. For one, two, four and seven groups it intersects the active cross-layer cells with all local projections in each layer to test support exclusion, then checks cancellation and rank. The last case has $19656$ supported cells and degree $263144$.
