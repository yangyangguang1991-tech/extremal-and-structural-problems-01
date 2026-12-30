# Exponential Markov complexity from three colored forests

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A105

For the higher Lawrence liftings of the complete bipartite graph with parts of size three and $m$, we construct indispensable moves using three colored forests. Writing $\rho$ for the real root of $x^3-x-1$, we obtain, for $m\ge3$,
$$
 \Omega(\rho^m)\le M(3,m)\le G(3,m)=O(m^3 B^m),\qquad B<3.27579.
$$
The degree needed for $3\times m\times h$ tables with all two-dimensional margins prescribed is $2^{\Theta(\min(m,h))}$ as the shorter side grows, uniformly in the longer side. The lower bound uses only four-cycles and an explicit integer recurrence. The [companion note PC-ESP-01-A106](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A106/paper.md) uses a larger computer-verified relation for improved type lower bounds. We include the common volume estimate here for completeness.

## Model

A fiber consists of all nonnegative integer $a\times b\times h$ tables with the same three two-dimensional margins. In particular each horizontal layer has fixed row and column sums, which may vary between layers. Their entrywise sum is fixed as well. This is the higher Lawrence lifting of the vertex-edge incidence matrix of $K_{a,b}$ with $h$ layers. See [Santos and Sturmfels](https://arxiv.org/abs/math/0209326) for the general theory.

A move is an integer table with zero margins. Its type counts its nonzero layers. Its degree is the sum of its positive entries. A Markov basis connects every fiber by moves in either direction, always staying in the fiber. Write $D(a,b,h)$ for the smallest possible maximum degree. The Markov complexity $M(a,b)$ is the least type bound that works for every $h$, allowing the basis to vary. The Graver complexity $G(a,b)$ is the supremum of the types of Graver moves over all $h$. A Graver move is a nonzero move admitting no decomposition into two nonzero moves in the same closed orthant. This is also called conformal indecomposability. Repeated conformal splitting terminates because each summand has smaller one-norm. Applied in sequence the final summands keep each cell between its two endpoint values, so they connect the fiber.

## Comparison with earlier estimates

[Berstein and Onn, Theorem 1.4 and the ensuing discussion](https://arxiv.org/pdf/0709.1500#page=3) give an exponential Graver lower bound with base two and an $O(m^4 6^m)$ upper bound. Their preprint also mentions a Markov consequence. A Graver lower bound by itself does not transfer through $M\le G$. Below the Markov assertion has its own two-point fibers. [Finhold and Hemmecke](https://arxiv.org/abs/1311.3853) improve the lower estimate for $G(3,m)$, and [Kudo and Takemura](https://arxiv.org/abs/1102.4674) treat larger complete bipartite graphs.

[Koyama, Ogawa and Takemura, Propositions 2.2 and 4.11](https://arxiv.org/pdf/1405.2676#page=25) give the zero-subsum criterion for indispensable layers and a Markov type lower bound of $(m^2-1)/4+m-1$ for three rows. Their degree result for configurations formed from a single transportation fiber uses common layer margins. The model here permits distinct layer margins. [Kosta and Thoma](https://arxiv.org/pdf/1809.09932#page=1) record the conjecture $G(3,m)=3^{m-1}$. The bounds proved here leave that equality undecided.

## A relation from three forests

Use $m$ labels $0,\ldots,m-2,*$. Put $w_0=1$ and
$$
 w_i=-w_{i-1}-[i\ge5]w_{i-5}\quad(1\le i\le m-2),\qquad
 w_*=-\sum_{i=0}^{m-2}w_i,
$$
omitting the delayed term before index five. Then $w_i=(-1)^ia_i$ on the ordinary labels, where $a_0=\cdots=a_4=1$ and $a_i=a_{i-1}+a_{i-5}$ thereafter. If $\rho>1$ solves $\rho^3=\rho+1$, then $\rho^5=\rho^4+1$. Comparing the first five entries with constant multiples of $\rho^i$ and inducting gives $a_i=\Theta(\rho^i)$.

Give the block $S_i=\{i,i-1\}$ for $1\le i\le4$ and $S_i=\{i,i-1,i-5\}$ thereafter color $i\bmod 3$, stopping at $m-2$. Distinct indices of intersecting blocks differ by one, four or five, so blocks in the same color are disjoint. Complete each color to a partition with one residual block containing $*$. Every block has $w$-sum zero. Direct each star from the leaves to its center, using center $i$ on $S_i$ and $*$ on residual blocks. A singleton contributes no edge.

For an edge $e:u\to v$ in color $c$, use the four-cycle
$$
 B_e=(f_c-f_{c+1})(e_u-e_v)^\top
$$
with row indices modulo three and unit vectors for rows and labels. For weights $\lambda_e$, the matrix sum vanishes precisely when the three vectors $\sum_{e:u\to v}\lambda_e(e_u-e_v)$, one per color, agree. The coefficient at each leaf must equal that leaf's entry in the common vector. Conversely these assignments work if the common vector sums to zero on each block. The blocks $S_i$ force the recursion and the total sum determines the last entry. Thus the relation space is one-dimensional, with primitive coefficients $\lambda_e=w_u$. Label zero is a leaf in all three colors and carries value one. Every other ordinary label is a leaf exactly twice, while $*$ is never a leaf. All coefficients are nonzero. There are $2m-1$ edges and
$$
 N_m=\sum_e|\lambda_e|=3+2\sum_{i=1}^{m-2}a_i=\Theta(\rho^m).
$$

## Two fibers

Write $C_e=\operatorname{sgn}(\lambda_e)B_e$ and $b_e=|\lambda_e|$. If $\sum_e k_e C_e=0$ with $0\le k_e\le b_e$ integral, then $k=0$ or $k=b$ by one-dimensionality and the unit coefficient.

For type, give each edge $b_e$ separate layers with unit margins on its two rows and two columns and zero elsewhere. Each layer allows exactly $C_e^+$ and $C_e^-$, the two matchings. Fix the entrywise total to be the sum of the positive choices. The counts switched to negative choices satisfy the displayed relation, so only the two uniform choices are feasible. They differ on every layer. Any connecting basis must use their difference up to sign. This proves $M(3,m)\ge N_m$.

For degree, merge each group of $b_e$ layers into one with the two nonzero margins on each side equal to $b_e$. Every such layer has the form
$$
 (b_e-k_e)C_e^++k_e C_e^-,\qquad 0\le k_e\le b_e,\quad k_e\in\mathbb Z.
$$
The same relation again leaves exactly two tables. This gives $D(3,m,2m-1)\ge2N_m$. Taking $p=\lfloor(\min(m,h)+1)/2\rfloor\ge3$ and padding the $3\times p\times(2p-1)$ example with zero margins gives the lower bound $2N_p$ for $D(3,m,h)$. The two values of a suitable cell are zero and $a_{p-2}$.

## Volume loss among six-cycles

We prove a uniform upper bound with a smaller exponential base than the bound obtained by multiplying the individual column norms. Set
$$
 \alpha_k=1-\frac{k}{6(5+k)}\quad(0\le k\le7),\qquad
 B=2\sqrt3\left(\prod_{k=1}^7\alpha_k\right)^{1/9},
 \qquad
 \Delta_m=\frac{B^m}{2\sqrt3\,m\alpha_7}.
$$
In particular $3.27578<B<3.27579$ by raising to the eighteenth power.

Direct positive entries of a layer from row to column and negative ones the other way, with absolute values as multiplicities. Equal indegrees and outdegrees give a decomposition into simple directed cycles. There are no two-cycles. With three rows there are
$$
 s=6\binom m2+12\binom m3
$$
signed four- and six-cycles altogether. Indeed, on three columns a six-cycle omits one perfect matching and has two orientations. Put the signed cycles in a matrix as columns. All lie in the lattice of integer $3\times m$ matrices with zero row and column sums. A basis is
$$
 (f_i-f_2)(e_j-e_{m-1})^\top,\qquad i=0,1,\quad 0\le j<m-1,
$$
using the row and column unit vectors and numbering from zero. The free upper left block gives the coordinates. With $J$ denoting an all-ones matrix, the Gram matrix of this basis is $(I_2+J_2)\otimes(I_{m-1}+J_{m-1})$. Its determinant is $3^{m-1}m^2$.

Complete any square minor in basis coordinates to size $r=2m-2$ by inserting standard unit columns on the missing rows. Its absolute determinant is unchanged. In the original space these added vectors are four-cycles. We may assume the resulting columns independent. The volume there equals the absolute determinant times $3^{(m-1)/2}m$.

**Elimination rule.** With $t$ columns left, call the decrease from six to the squared distance of a column from the span of the others its saving. A four-cycle saves at least two. Two six-cycles with absolute inner product at least two save at least $4/6$ on either by projection. Otherwise all columns are six-cycles with mutual products of magnitude at most one. Join nonorthogonal pairs. At a vertex of degree at least $k$, sign $k$ neighbors to have product one with it. Their sum has squared norm at most $6k+k(k-1)$ and product $k$ with the vertex, saving at least $k/(5+k)$.

After sign normalization each cycle assigns the three roles $f_i-f_{i+1}$ to three labels, contributing two per match and minus one per mismatch on common labels. Partial overlap implies adjacency. On a common triple the assignments must differ by a transposition, since identical columns are dependent and a three-cycle gives product $-3$. Thus at most two columns use a triple. Such a pair is orthogonal. No third column can share exactly two labels with the pair. It would need one match with each assignment. If both shared labels move under the transposition, matching both assignments repeats a role. If one is fixed, matching there forces its role again at the other label to avoid both moved roles, and missing there requires two different matches at the other label.

Fix two labels in a triple. Among columns with distinct supports containing both labels, any two assignments on these labels must agree in exactly one position. Zero or two matches would give inner product $-2$ or $4$. Once two assignments agree in one position and differ in the other, a third must agree in the same position to match both. Only two roles remain for the other position, so there is no third assignment. Thus an unpaired column has at most three neighbors sharing two labels, one for each pair. If all degrees are below $k$, the total overlap of a column with all columns, including itself, is at most $3+(k-1)+3$ for an unpaired column and $6+(k-1)$ for a paired one. Writing $d_j$ for the number of columns using label $j$, we obtain
$$
 9t^2/m\le\sum_j d_j^2\le(k+5)t .
$$
For maximum degree at most one this improves to $9t\le6m$. An unpaired column then contributes at most five to the overlap sum. A paired column can have no outside neighbor, since the neighbor would meet both members and have degree at least two. Its contribution is six.

For $j=2,\ldots,7$ set $(T_j)=(6,8,9,10,11,12)$ and $\beta_1=1,\ \beta_j=\alpha_j$ for $j\ge2$. When $9t>T_j m$ we can attain squared distance at most $6\beta_j$ by the elimination rule. Use the largest available level, or the trivial bound six. At least $r-T_jm/9$ removals attain level $j$ or higher. Multiplying the reverse Gram-Schmidt bounds and telescoping gives the following upper bound on squared volume,
$$
 6^r\prod_{j=2}^7(\beta_j/\beta_{j-1})^{r-T_j m/9}
 =6^r\alpha_7^{-2}
 \left(\alpha_2^2\alpha_3\alpha_4\alpha_5\alpha_6\alpha_7^6\right)^{m/9} .
$$
The product in parentheses is less than $(\prod_{j=1}^7\alpha_j)^2$. Cancellation reduces this to $\alpha_7^4<\alpha_1^2\alpha_3\alpha_4\alpha_5\alpha_6$, which follows by integer multiplication. Taking the square root and dividing by the lattice covolume gives $\Delta_m$.

## Passing from minors to moves

The cycle counts from a Graver move form an indecomposable nonnegative integer relation. Any nonempty proper zero-sum selection of the cycles could be taken from their original layers, giving a conformal split. In a support-minimal nonzero nonnegative real relation the kernel on the support has dimension one. Otherwise move in an independent kernel direction until the first coordinate vanishes. A primitive generator therefore uses at most $r+1$ columns and each coordinate is at most $\Delta_m$ by cofactors of independent rows.

From a nonnegative real relation subtract a maximal multiple of a primitive generator in its support, repeating until nothing remains. Each step deletes at least one coordinate, so there are at most $s$ steps. For an indecomposable integer relation, if any multiple reaches one, the original relation equals that generator. Otherwise one copy could be subtracted leaving a nonzero nonnegative integer relation. The number of cycles is thus at most $s(r+1)\Delta_m$. Each nonzero layer uses a cycle and each cycle contributes at most three to the degree. This proves
$$
 M(3,m)\le G(3,m)\le s(2m-1)\Delta_m,\qquad
 D(3,m,h)\le3s(2m-1)\Delta_m .
$$

Interchanging $m$ and $h$ for the degree estimate and combining with the merged fiber proves the stated uniform order.

## Verification

Run the following command in the code directory.

```
node forests.cjs
```

For sizes through 100 in the test list the program checks the partitions and the signed integer relation. It reports $m$, the number of columns, rank modulo two, type and merged degree. The modular rank is a rational rank lower bound and the relation gives the matching upper bound. For $3\le m\le8$ the final field gives the count of globally valid choices over all local choices. For example, at $m=5$ there are two valid choices among $2^9$. A dash omits this enumeration. The proof for arbitrary size is independent of these tests.
