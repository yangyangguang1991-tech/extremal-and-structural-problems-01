# Equality in binary cube rearrangement at support size eighteen

**Abstract.** We classify all arrangements on a finite binary vector space with exactly eighteen positive weights that maximize the weighted affine cube count. There is one affine orbit except for a specified pattern of equalities in the first sixteen weights. In that case there are exactly two. An exact loss formula reduces the problem to a perfect matching on the first sixteen points. It yields a test on four consecutive blocks of four that allows ties across block boundaries. For nonnegative matched Schmidt states the same count applies to equivalence by local Clifford operations. The classification concerns permutations and does not assume an answer to the unrestricted local unitary optimization problem.

## 1. Statement

Order the vectors of $V=\mathbb F_2^n$, $n\ge5$, as binary integers, with the least significant bit numbered zero. Write $+$ for vector addition, including on integer labels. Ordinary integer indexing is used for consecutive intervals. For $a:V\to[0,\infty)$ put

$$
F(a)=\sum_{L:\mathbb F_2^3\to V\ \mathrm{affine}}\ \prod_{x\in\mathbb F_2^3} a(Lx).
$$

Allow all affine maps in this sum, including ones of deficient rank. We identify two arrangements under an invertible affine change of labels. Fix eighteen positive weights $c_0\ge\cdots\ge c_{17}>0$ and fill the remaining labels with zero. For the sorted arrangement $A$ use $A(i)=c_i$ on the first eighteen labels. Let $B$ exchange the entries of $A$ at labels 16 and 18, counting from zero.

**Theorem.** Divide the first sixteen sorted weights into consecutive blocks of four. Call a block of type I if it is $(a,b,b,b)$ with $a>b$, and of type II if it is $(a,a,a,b)$ with $a>b$. The numbers may differ from block to block. There are exactly two affine orbits of maximizers of $F$ if every block has one of these types and the number of blocks of type II is odd. Representatives are $A$ and $B$. In all other cases $A$ represents the only orbit. The result allows $c_{15}=c_{16}$, $c_{16}=c_{17}$ or both.

For a binary register of size $d$ and a unit vector $f$, the purity for stabilizer entropy of order two is $d^{-1}\sum_P\langle f,Pf\rangle^4$, with one Hermitian representative per Pauli class. A Pauli translates by a vector and multiplies by a binary character up to a fourth root of unity. In a fourth moment, the fourth power of the scalar is one. Summing the characters forces the four input labels to have binary sum zero, so they are $x,x+u,x+v,x+u+v$. Their translates form the other four vertices. For nonnegative amplitudes this gives $F$ divided by the fourth power of the squared norm before normalization. An injective linear embedding preserves $F$ by extension by zero, since only maps with image in the embedded space contribute. In particular this formula applies to the paired state proportional to $\sum_x a(x)|x\rangle|x\rangle$.

[Cao et al., Theorem 4 and Appendix D.1](https://arxiv.org/pdf/2403.07056v4#page=10) give the order-two expression and state the ordering principle for paired labels. [Jaime Nistal, Theorem 1](https://conjectures.nist.al/papers/schmidt-reference-renyi/paper.pdf) treats optimal ordering under simultaneous permutations at integer orders at least two. The [companion article on rank eighteen](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A048/paper.md) gives a specific spectrum with two orbits. We give the argument in full, without using its finite direction table or its leading-amplitude hypothesis. The larger optimization problem is [E27](https://openquantumproblems.com/p/E27), discussed by [Piotr Sierant](https://arxiv.org/abs/2609.13106).

## 2. Which pair exchanges preserve the count?

Fix $h\ne0$. Represent pairs modulo $\langle h\rangle$ using the linear section whose bit at the top set bit of $h$ vanishes. For a representative $y$ let $m_y$ and $d_y$ be the half-sum and half-difference of $a(y),a(y+h)$ in that order. Sorting each pair replaces $d_y$ by its absolute value. Let $E$ be the set of pairs with unequal entries, viewed in the quotient.

An affine map to the quotient has exactly sixteen affine lifts, obtained by choosing an affine Boolean function on the three-cube. In the expansion of the sum over these lifts, a product of differences on a subset survives exactly when that subset has even cardinality and zero vector sum. Indeed, summing over the constant bit forces the first condition and the three linear bits force the second. All surviving products have coefficient sixteen. Each remaining factor is a nonnegative mean. Pair sorting cannot lower $F$.

An exchange mask $s:E\to\mathbb F_2$ taking an already pair-sorted list to a previous list preserves $F$ precisely when

$$
s(y_1)+s(y_2)+s(y_3)+s(y_4)=0
\quad\text{whenever}\quad y_i\in E,\quad \sum_{i=1}^4 y_i=0.\qquad (1)
$$

Indeed, a surviving subset has size zero, four or eight. Size four gives an affine plane, and size eight splits into two planes. On each plane the quotient images sum to zero, even with repeated images. Hence (1) suffices. If (1) fails the four labels are distinct. Map the cube onto their plane, twice over, and take differences on a complementary two-dimensional section of this map and means at the other four vertices. This gives a strictly negative term before sorting, since unequal nonnegative entries have positive mean. All changes under sorting are nonnegative, proving necessity.

Whenever two labels are inverted, sorting along their difference strictly decreases the ordinary weighted sum of the label indices. Only finitely many arrangements exist. Every maximizer can therefore be recovered from $A$ by reversing a sequence of equality steps. At each reverse step (1) applies to the mask of pairs actually exchanged. This description is invariant under affine relabeling, even if the relabeled list no longer looks sorted in integer order. We transport the swap mask on unordered pairs, without choosing a new orientation in each pair. A mask that is the restriction of an affine function on the quotient acts by the invertible affine map $x\mapsto x+s([x])h$. Such a step gives no new orbit.

## 3. Reducing to a four-dimensional space

Two elementary observations about (1) will be useful. On a subset of an affine three-space every function satisfying (1) extends affinely. To see this, augment the points by a leading coordinate one. A minimally dependent set has size at most five and even cardinality, so must have size four. Every dependence splits into such relations. On a subset of a four-space missing at most two points, (1) also suffices. The value $s(x)+s(x+u)$ depends only on $u$ whenever both points are present. For every $u,v$ one can choose $x$ with $x,x+u,x+u+v$ present, since at most six points are excluded. These differences are therefore additive, giving an affine extension.

Let $U$ be the four-space on the labels 0 through 15 and let $p=16$. We shall use representatives with the first sixteen weights fixed on $U$ and the other two weights at $p,p+v$, respectively, with $v\in U$ nonzero. Denote this arrangement by $A_v$. Thus $A=A_1$ and $B$ is affinely equivalent to $A_3$. For the latter, translation of the outer coset by 2 while fixing $U$ is a linear shear. Any common shift of the two exterior labels in $U$ can be removed in this way.

If $h$ lies outside the span of the support, projection is injective there and respects its affine relations. The mask on $U$ extends by (1), a value at $p$ can be prescribed freely, and the relation on $0,v,p,p+v$ fixes the remaining value. If $h$ lies in the span but outside $U$, projection maps $U$ bijectively to a four-space. At most two of its points can be missing from $E$ because only two exterior labels carry positive weight. The dense-set observation gives extension again.

It remains to take $h\in U$ nonzero. Restrict the exchange mask to the unequal pairs in $U$. The quotient $U/\langle h\rangle$ has dimension three. By the first observation its restriction extends to an affine function there, and then to the whole quotient by completing a basis. Compose the exchange with the corresponding shear. This restores every interior weight. On the outer coset the residual operation can only move either of the two weights by $h$ within its own pair. If $h=v$ the two exterior labels form a single pair and their difference stays unchanged. In all cases the two locations remain distinct. A common shift in the outer coset puts the first exterior weight back at $p$.

Starting at $A$ and reversing the sorting sequence, this proves by induction that every maximizer is affinely equivalent to some $A_v$. At each step we transport the next direction and its exchange mask through the affine change of labels. The fact that the relabeled weights may no longer be pair-sorted creates no additional equality assumption. We use only the already proved necessity of (1) for the transported mask.

## 4. An exact loss formula

Let $w_x=c_x^2$ for $x\in U$ and let $S(v)$ be the sum of $w_xw_{x+v}$ over the eight unordered pairs in $U$ of difference $v$. For nonzero $v$ we claim
$$
F(A_1)-F(A_v)=168\,c_{16}^2c_{17}^2\bigl(S(1)-S(v)\bigr).\qquad (2)
$$

To see this, group maps by their image. A fixed affine image of dimension $k$ occurs $2^k\prod_{j=0}^{k-1}(8-2^j)$ times. Choose the translation and $k$ independent linear coordinate forms. Each image point occurs $2^{3-k}$ times. Images of dimensions zero and one depend only on the multiset after summing, since every pair is a line. An affine three-space meeting both $U$ and its exterior has at least four points outside $U$, so cannot contribute. One wholly outside cannot contribute either. A contributing plane leaving $U$ must meet it in a line. Its two exterior points must be the marked pair and its interior line must have the same difference $v$. Conversely every such interior pair gives one plane. Each of these planes has coefficient 168 and each weight occurs twice. This proves (2).

For sorted weights the largest sum of pair products is attained by matching consecutive entries. Indeed, if the first two entries $a\ge b$ are paired separately to $c,d$, replacing these two pairs by $(a,b),(c,d)$ gains $(a-d)(b-c)\ge0$. Iterate on the remaining list. We also need a strictness test. If two pairs cross the same strict drop in the ordered list, joining their two upper members and their two lower members gives a strict gain by the same identity.

Write $m$ for the size of the smallest initial binary subspace containing $v$, so $m$ is a power of two and $m/2\le v<m$. The case $m=2$ gives $v=1$. For $m\ge4$, divide $U$ into consecutive blocks of size $m$. Within each block translation by $v$ pairs the lower half with the upper half. At a cut after $j$ entries in that block exactly $\min(j,m-j)$ pairs cross. In consequence a maximizing $v$ requires all entries except possibly the two endpoints of every block to be equal.

This condition has a precise converse. Write a block of squared weights as $(a,b,\ldots,b,c)$ with $a\ge b\ge c$. If the endpoints are not paired together, the sum of products in that block is the same as for consecutive pairs. If they are paired together, the loss from the consecutive value is $(a-b)(b-c)$. The endpoints are paired together exactly when $v=m-1$. Hence equality holds exactly for blocks of this form, with at most one exceptional endpoint per block when $v=m-1$. The argument is unchanged by ties between blocks.

### Reducing equality to an affine map

Let $e=m-1$ denote the vector of all ones on the low bits in a block. Suppose first that $v\ne e$. The pairs of vectors $(e,v)$ and $(e,1)$ are both linearly independent. Extend them to bases to get an invertible low-bit map fixing $e$ and sending $v$ to 1. It fixes the two endpoints of each block and permutes only equal entries in the middle. Extend it by the identity on high bits. This takes $A_v$ to $A_1$.

Now let $v=e$. Choose a low-bit invertible linear map $L$ sending $e$ to 1. Write a label in $U$ as a block index $j$ and low part $x$. Use a map of the form
$$
(j,x)\longmapsto (j,Lx+b(j)(e+1)),
$$
where $b$ is an affine Boolean function of the high bits. If only the first entry is exceptional require $b(j)=0$. If only the last entry is exceptional require $b(j)=1$. A constant block imposes no constraint. These prescriptions preserve all interior weights. The map is invertible and its linear part takes $v$ to 1. Extend it to the full space and remove any common exterior shift by the shear of Section 3.

For $m=16$ or $8$ there are at most two block indices, so all prescriptions extend. For $m=4$ there are four indices in a binary plane. Any three values can be prescribed. All four can be prescribed exactly when they have even sum, since an affine function on a plane has even parity and three noncollinear points determine it. Failure thus requires four nonconstant blocks and an odd number of exceptional last entries. This is precisely the pattern of the theorem. In that case $v=3$ does give equality by (2). We have obtained at most the two orbits of $A_1$ and $A_3$. It remains to show that these two are distinct.

## 5. Separating the orbits with tied weights

The space $U$ is the unique affine four-space contained in the support. A distinct four-space would meet $U$ in at most eight points and would need at least eight points outside it. Thus any affine equivalence preserves $U$ setwise and carries the difference of the two exterior labels by its linear part.

In each of the four blocks cut the interior list at its unique strict drop. This gives four intrinsic sets in $U$, each consisting of the entries above the corresponding cut. They are odd in size, and their sizes are $4j+1$ or $4j+3$ in block $j$, indexed from zero. Consider the binary sum of the points of all four sets, using multiplicities. The translation part of an affine map cancels because the total size is even. Each completed block sums to zero. A partial block contributes its first point for type I or its last point for type II, since in the latter case the other three points sum to that last point.

The sum of the four block starts is zero. An odd number of type II blocks therefore gives the vector 3. Equality of this intrinsic vector with the exterior displacement is invariant. It holds in $A_3$ and fails in $A_1$. This distinguishes the two orbits even if the weights of the exterior points occur inside $U$.

## 6. Matched states and Clifford equivalence

An affine permutation of binary labels is implemented by a Clifford circuit of bit flips, controlled additions and swaps, by elementary elimination over the binary field. Using it on both registers relates the corresponding matched states. Conversely, if two matched states are related by local Cliffords, one marginal with diagonal equal to the normalized squared weights is carried to the other marginal by a Clifford.

Here is why even a Clifford that mixes a degenerate eigenspace induces an affine equivalence of these two diagonal lists. Expand the first diagonal matrix in the basis of diagonal Paulis $Z^a$. Every nonzero term must go to a signed diagonal Pauli. A nondiagonal term could not cancel, since conjugation permutes distinct Pauli labels. On the linear span of labels with nonzero coefficients, the output label map is injective and linear and the signs form a character. This follows by multiplying the diagonal Paulis, which multiply without phases on both sides. Extend the label map to a linear isomorphism of the two label spaces and extend the character by choosing its values on additional basis elements. On the coordinate labels the resulting change is an affine permutation, by the Walsh expansion of the diagonal. Taking nonnegative square roots recovers equivalence of the weights. Appending zero high bits does not affect the support proof.

Thus the orbit count in the theorem also counts local Clifford classes within the maximizing nonnegative matched states. Statements about all optimizers under arbitrary local unitaries need an additional reduction to matched states. No such hypothesis is used for the binary classification.

## 7. Exact checks and an example

In the list
$$
(200,10,10,10,\ 9,8,8,8,\ 7,6,6,6,\ 5,5,5,4,\ 3,2)
$$
the first three blocks have type I and the fourth has type II. The normalized purity of the two representatives is $320166152309275163/347534329548848642$. The test in Section 5 applies equally when there are ties across block boundaries.

The check in ties.py enumerates all $2^{15}$ patterns of strict drops between successive interior weights. It enumerates functions satisfying (1) and compares them with affine restrictions on the actual quotient sets. Its graph records changes by exchange masks modulo affine functions. Starting at 1, the component is a singleton for 32,704 patterns and contains 1, 2 and 3 for the remaining 64. The graph omits affine moves. It does not enumerate all maximizing displacements. For example, a constant interior permits every nonzero displacement but yields a single orbit. The number of exceptional patterns also follows by choosing an odd subset of four blocks and independently choosing a tie or a drop at each of three boundaries, giving $8\cdot 8=64$.

The separate program values.py computes the example by Walsh moments and by counting images of affine maps. In the latter calculation a fixed image of dimension $k$ has $2^k\prod_{j=0}^{k-1}(8-2^j)$ surjections onto it, by choosing linear coordinate forms and an origin. A three-space is counted by pairs of parallel planes in seven directions. The program also compares displacements 1, 2 and 3 for each of the 64 exceptional interior patterns and the four possible choices of ties at the two remaining boundaries. The proofs in Sections 2 through 6 do not depend on these finite checks.

Finally, matchings.py evaluates all 491,520 pairs of an interior tie pattern and a nonzero displacement. For each pattern the matching at displacement 1 is optimal. Displacement 3 is also optimal for 648 patterns, of which only 64 give a second orbit. The program constructs affine maps or checks the obstruction in Section 5. A direct enumeration by the images of four free vertices checks (2) on 60 arrangements from four different lists. Numerical representatives test the algebra. The strict-drop argument proves the assertions for all real weights with these ties.
