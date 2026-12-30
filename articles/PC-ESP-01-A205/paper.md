# A finite argument for length eight in ternary Armstrong codes of order four

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A205

Let $f(3,4)$ be the greatest number of columns of a ternary array in which distinct rows agree in at most three places and every triple of columns is an agreement set. The latter condition requires at least one pair for each triple. Three symbols need not all occur in each column. We give a finite verification for the claim $f(3,4)=8$. The upper bound depends on an exhaustive search. For terminology see [Chee, Zhang and Zhang](https://arxiv.org/abs/1906.06070).

## Eight columns suffice

Use representatives $(t,1)$ for $t\in\mathbb F_7$ and $(1,0)$ of the eight projective points. Evaluate each nonzero linear form at them and cube the results. The possible symbols are $0,1,6$. Proportional forms give equal words precisely when their scale factor is a cube root of one. Otherwise proportional forms agree after cubing only at their common zero. Independent forms have a ratio which is a projective bijection. Their cubes agree at the three preimages of the cube roots of one. A fractional linear map carries any ordered triple of distinct points to any other such triple, as is seen by sending a triple to zero, one and infinity. Hence every triple is covered. Removing repetitions leaves $48/3=16$ words.

## Reduction to nine columns

Restriction to any nine columns preserves all required witnesses and distinctness of rows. If a nine-column array has $R$ rows then $\binom R2\ge84$, so $R\ge14$. Maximize the class size over all columns and all symbols. Let $A$ be such a class, let $x$ be its column and put $a=|A|$. Break ties by maximizing the number of distinct triples witnessed by pairs within the class. Delete $x$ temporarily and call the eight remaining positions the residual columns. Two rows in $A$ agree there at most twice. Each residual column has at least $(a^2/3-a)/2$ agreeing pairs inside $A$ by Cauchy-Schwarz. Thus

$$
8(a^2/3-a)/2\le 2\binom a2,\qquad 5\le a\le9.
$$

Representatives may be taken under row and column permutations and independent symbol permutations in each column. All such changes preserve the required conditions.

## Two types of witness

Write $B,C$ for the other classes of $x$, with sizes $a\ge b\ge c$. Each of the $28$ pairs of residual columns, together with $x$, must have a witness lying within a single class. In contrast, the $56$ triples disjoint from $x$ must all be witnessed across classes. Call these the pair and triple targets. Let $d_0$ be the number of distinct pair targets supplied by $A$. By the tie rule every other class of size $a$ contributes at most $d_0$, and a smaller one contributes at most $\binom{a-1}2$. We may require

$$
d_0+2\max\{d_0,\tbinom{a-1}{2}\}\ge28,\quad
d_0+2\tbinom b2\ge28,\qquad a+2b\ge14.
$$

In particular $a=5$ requires $d_0=10$.

## Representatives of the first class

For $a=5,6$ represent each residual column by a partition into at most three cells, with symbols named in order of first appearance. Encode its agreeing row pairs by a bit mask. The minimum number of pairs per column is two for five rows and three for six rows. The total upper bound is $2\binom a2$, leaving respective excess budgets of four and six.

Sort the columns by pair count and mask and extend in that order, forbidding any row pair from appearing a third time. If the excess of a proposed column repeated over the remaining positions exceeds the remaining budget, no continuation in sorted order is possible. Keep only prefixes lexicographically minimal under every row permutation followed by reordering the columns. To justify this pruning, suppose a prefix can be reduced. Apply the same permutation to the complete array. The first columns of the sorted result are at most the sorted images of the prefix, so the complete array could not be minimal either. The enumeration yields $179$ representatives at size five and $298$ at size six. Only two of the former meet the target condition.

For $a=7,8,9$ place any six rows in a retained size-six form and extend by compatible eight-symbol words. Compatibility with every earlier row means at most two agreements. To remove repetitions, find the least possible column under all row and symbol permutations by placing equal symbols consecutively in decreasing order of class size. For each column attaining the least such string, try all permutations within cells and all orders of equal-size cells. Relabel symbols by first occurrence in every column and sort the column codes. The minimum, with the row count, is a complete key. Its first column can be chosen in the described form since every globally minimal table must minimize its first column. Equality of keys always exhibits a permissible equivalence. The retained sizes have $2,298,65,22,9$ representatives, respectively.

## Completing the two other classes

Fix a first class. Generate all eight-symbol words agreeing in at most three places with each of its rows. Precompute the agreement positions of every candidate pair. Select $B$ in strictly increasing candidate order. After a choice, remove from its successors every word with more than two matches and from the prospective $C$ every word with more than three. Remove all newly witnessed targets.

Every prefix meeting the size bounds is tried as a completed $B$. If even all remaining possible pairs inside $B$ and a class $C$ of size $a$ could not cover the missing pair targets, discard the branch. For fixed $B$, with $u,v$ pair and triple targets still missing, require $u\le\binom b2$, $v\le b(a+b)$ and at least $14-a-b$ candidates for $C$. The union of triple targets accessible through one candidate against $A\cup B$ must include every missing triple. The largest number accessible by such a candidate times $b$ must be at least $v$.

In the search for $C$, take one missing triple. Each of its possible witnesses requires a new row paired with a row already fixed in $A\cup B$. Branch over all such new rows, omitting candidates tried earlier in this same branch list. In any feasible completion the earliest witness in the list gives a surviving branch. Retain other rows, even those unable to supply this particular triple. Once all triples have been supplied, continue in candidate order for the remaining pairs. With $c'$ rows selected the respective capacities are $\binom b2-\binom{c'}2$ and $(b-c')(a+b)$. Enforce at most two matches within $C$ at every step. Simultaneous coverage raises an exception carrying the array. Thus the absence of such an exception on a complete traversal is the exclusion test.

## Counts to reproduce

The rows give $a$, the number of first classes, total candidates, calls for $B$, eligible prefixes, calls for $C$, and greatest number of selected rows of $C$. Counts include pruned calls.

$$
\begin{array}{r|rrrrrr}
5&2&2035&10682084&941011&4916&3\\
6&298&130332&301185720&15122553&247362&4\\
7&65&16716&6472002&551833&24995&4\\
8&22&2692&599221&67267&442&3\\
9&9&482&274433&33454&288&1
\end{array}
$$

The totals are $396$ first classes, $319213460$ second-class calls and $278003$ third-class calls. The complete count excludes nine columns and, with the explicit lower example, gives the claimed length. The script accepts optional zero-based start and stop indices for a half-open range of first classes. Only full coverage of the range from $0$ through $395$ gives the conclusion.

## Scope

The result concerns a classical ternary array. The array construction in [Zhang and collaborators, Section IV](https://arxiv.org/abs/2505.06567) motivates a related loss-resistance question. An exclusion for arrays does not exclude arbitrary quantum states. The [bipartite search in PC-ESP-01-A206](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A206/paper.md) treats the same extremal value by a different pruning argument. No priority is claimed.
