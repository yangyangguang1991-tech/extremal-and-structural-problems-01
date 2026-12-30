# A sharper volume bound for the six-cycle matrix

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article](paper.md)  /  [Exact checks](six-cycle-check.py)  /  [Output](six-cycle-check.txt)

## Statement

For $m\ge 3$ consider the lattice of integral $3$ by $m$ matrices with zero row and column sums. In coordinates given by the first two rows and first $m-1$ columns, form the matrix whose columns are the signed simple cycles of the complete bipartite graph. Define

$$
a_j=1-\frac{j}{6(j+5)},\qquad
C=2\sqrt{3}\left(a_2^2a_{10}^3\prod_{j=3}^{9}a_j\right)^{1/18}.
$$

Every square minor has absolute value at most

$$
\frac{C^m}{2\sqrt{3}\,m a_{10}},
\qquad 3.259003<C<3.259004 .
$$

The last section of the [article](paper.md) that passes from minors to moves therefore applies with this bound in place of $\Delta_m$. In particular $G(3,m)=O(m^3 C^m)$ and the same bound holds for $M(3,m)$.

## Overlap and projection

Complete the square minor to size $r=2m-2$ by inserting the coordinate vectors corresponding to unused rows. Each inserted vector is a signed four-cycle. If the determinant is nonzero, the $r$ columns are independent. Measure volumes in the original $3m$ coordinates. The lattice basis of four-cycles has Gram matrix $(I_2+J_2)\otimes(I_{m-1}+J_{m-1})$, where $J$ has every entry one. Its covolume is $3^{(m-1)/2}m$.

At a step with $t$ remaining columns, choose one and measure its squared distance to the span of the other $t-1$ columns. A four-cycle gives at most four. If two six-cycles have absolute inner product at least two, projecting one onto the other gives at most $6-4/6=6a_{10}$. In the remaining case all columns have squared norm six and all distinct inner products have absolute value at most one.

Reverse signs if necessary so that a six-cycle assigns the three roles $f_i-f_{i+1}$, with subscripts modulo three, bijectively to its three labels. Here the $f_i$ are the row unit vectors. A shared label contributes two for agreement and minus one otherwise. Join nonorthogonal pairs. A column with at least $j$ neighbors has squared distance at most $6a_j$. Indeed, give $j$ of its neighbors signs making their inner products with the column one. Their sum has squared norm at most $6j+j(j-1)$ and inner product $j$ with the column. The resulting projection removes at least $j/(5+j)$ from the squared norm.

Two distinct supports sharing two labels must agree in exactly one role on these labels. A family of two-letter words which agree pairwise in exactly one position must be constant in one position. Once two words have been chosen, matching both forces their common position. Since the two letters of each word differ and there are three roles, at most two such words occur. On the very same support, different columns must differ by a transposition. There are at most two, since the product of two distinct transpositions on three letters is a three-cycle. This pair is orthogonal. An outside column cannot meet both members in two labels. If both labels change roles, matching one of each assignment would repeat a role. If just one changes, matching at the unchanged label would force its role to be repeated and missing there would require two different values at the other label.

Suppose every degree is below $j$. An unpaired column has at most three neighbors sharing two labels, one per pair of labels. Its total overlap, counting itself and counting labels with multiplicity, is at most $3+(j-1)+3$. A paired column has total overlap at most $6+(j-1)$. At maximum degree one these bounds improve to five and six, since an outside neighbor of a pair has degree at least two. If $d_i$ counts columns using label $i$, the sum of all overlaps is $\sum_i d_i^2\ge 9t^2/m$. Thus for

$$
T_2=6,\qquad T_j=j+5\quad(3\le j\le10)
$$

the condition $9t>T_jm$ guarantees a column with squared distance at most $6a_j$. The two immediate cases above suffice at every one of these levels. At level eleven the projection using only one pair of absolute inner product two would give too little.

## Multiplying the distances

Use the largest applicable level at each removal, or the trivial bound six if no level applies. For each $j$ the count of steps attaining level $j$ or higher is at least $r-T_jm/9$. A negative lower bound is harmless because the successive ratios are below one. With $b_1=1$ and $b_j=a_j$ for $2\le j\le10$, Gram-Schmidt in reverse removal order bounds the squared volume by

$$
6^r\prod_{j=2}^{10}(b_j/b_{j-1})^{r-T_jm/9}
=6^r a_{10}^{-2}\left(a_2^2 a_{10}^3\prod_{j=3}^{9}a_j\right)^{m/9}.
$$

The exponents follow by differencing $18-T_j$, ending with $18-T_{10}=3$. Taking the square root and dividing by the covolume proves the minor bound. Compare eighteenth powers after clearing denominators to obtain the displayed interval.

## A boundary example

On four labels take the three ordered role lists $(0,1,2)$, $(0,2,3)$ and $(0,3,1)$, with the same three roles in order on each list. Their Gram matrix has diagonal six and off-diagonal one. Its eigenvalues are eight, five and five. The columns are independent, the graph has degree two and each total overlap is seven. This explains why the overlap bound five for unpaired columns requires maximum degree one.

Run the following command here with Python 3.11 or newer.

    python -B six-cycle-check.py

The finite check tests the role restrictions, the example and the rational comparisons for levels seven and ten. The bound for arbitrary $m$ follows from the argument above.
