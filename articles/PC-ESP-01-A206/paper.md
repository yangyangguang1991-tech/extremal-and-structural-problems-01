# A bipartite graph check for ternary Armstrong codes of order four

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A206

Let $f(3,4)$ be the greatest number of columns of a ternary array in which distinct rows agree in at most three places and every triple of columns is an agreement set. The latter condition requires at least one pair for each triple. Three symbols need not all occur in each column. We give a finite verification for the claim $f(3,4)=8$. The upper bound depends on an exhaustive search. For terminology see [Chee, Zhang and Zhang](https://arxiv.org/abs/1906.06070).

## Eight columns suffice

Use representatives $(t,1)$ for $t\in\mathbb F_7$ and $(1,0)$ of the eight projective points. Evaluate each nonzero linear form at them and cube the results. The possible symbols are $0,1,6$. Proportional forms give equal words precisely when their scale factor is a cube root of one. Otherwise proportional forms agree after cubing only at their common zero. Independent forms have a ratio which is a projective bijection. Their cubes agree at the three preimages of the cube roots of one. A fractional linear map carries any ordered triple of distinct points to any other such triple, as is seen by sending a triple to zero, one and infinity. Hence every triple is covered. Removing repetitions leaves $48/3=16$ words.

## Reduction to nine columns

Restriction to any nine columns preserves all required witnesses and distinctness of rows. If a nine-column array has $R$ rows then $\binom R2\ge84$, so $R\ge14$. Maximize the class size over all columns and all symbols. Let $A$ be such a class, let $x$ be its column and put $a=|A|$. Break ties by maximizing the number of distinct triples witnessed by pairs within the class. Delete $x$ temporarily and call the eight remaining positions the residual columns. Two rows in $A$ agree there at most twice. Each residual column has at least $(a^2/3-a)/2$ agreeing pairs inside $A$ by Cauchy-Schwarz. Thus

$$
8(a^2/3-a)/2\le 2\binom a2,\qquad 5\le a\le9.
$$

Representatives may be taken under row and column permutations and independent symbol permutations in each column. All such changes preserve the required conditions.

## First classes and three-row cells

A choice of two symbols in two columns can occur in at most three rows. Indeed, among any four rows sharing the two symbols each of the remaining seven columns gives an agreeing pair, whereas the six pairs may agree at most once more each.

If a column $y$ has a three-row cell in $A$, place those rows first and name their common symbol zero. In the other seven columns each pair can agree at most once. Either $d=0,1,2,3$ columns have precisely one agreeing pair each, all pairs distinct, or one column has all three symbols equal. All other columns have three distinct symbols. Row order, column order and symbol names can normalize each of these five types. Enumerate the $3^8$ residual words. A new row has nonzero symbol in $y$ and at most two agreements with each chosen row. Use increasing ternary word numbers, with $y$ least significant. No two compatible words can differ only there, so exchanging its two nonzero symbols preserves the relative order of a feasible chosen set. The first added word may use symbol one there.

If no three-row cell exists, $a\le6$. At size six each residual column splits $A$ into three pairs. Enumerate multisets of eight perfect matchings of six vertices from the fifteen choices, with each edge used at most twice. Relabeling the six vertices gives eleven classes from $1035$ labeled multisets.

For deduplication normalize each ordered column by first appearance of symbols, convert it to a ternary integer and sort these integers with delimiters. With fixed row count, equal keys exhibit an explicit equivalence. One may minimize keys over orders of additional rows, orders of the initial three rows and choices of the distinguished cell. Even if some equivalences are missed, merging only identical final keys cannot discard a necessary case.

## The boundary case of five rows

If $a=5$, the three class sizes in column $x$ must be $5,5,5$, since $5,5,4$ supply only $26$ internal pairs for the $28$ triples containing $x$. In fact every column has three classes of size five. At least one of the three classes of $x$ must witness ten distinct triples. Choose that class as $A$. All ten of its pairs then have two residual agreements with distinct position sets. Without a three-row cell there would be at most $16$ agreements in all eight residual columns, fewer than the required $20$.

Here is a direct exclusion. The five words are affinely independent in $\mathbb F_3^8$. In a minimal dependence every nonzero coefficient is a sign and the coefficients sum to zero. Two terms would give equal words. Three terms of the same sign or four with two signs each would make two different differences parallel, duplicating agreement sets. For five terms take four positive signs and one negative and translate the negative word to zero. The other four sum to zero. Write $c_j$ for the number of columns with $j$ zeros among them. There are at most two zeros. For $j=0$ the symbols are two ones and two twos, for $j=1$ the nonzero symbols are equal, and for $j=2$ they differ. Including the zero word, the agreement counts are two, four and three. Thus

$$
c_0+c_1+c_2=8,\quad c_1+2c_2=8,\quad2c_0+4c_1+3c_2=20.
$$

It follows that $c_0=c_2=4$ and $c_1=0$. Some pair among the four never shares a zero because only four columns can supply such a pair. Its two agreements are in columns of type zero. In both, the other pair also agrees, a contradiction.

After translation by one of the five words, their span $V$ is totally isotropic for the standard dot product because every pair has Hamming distance six, equal to zero modulo three. By independence $V$ has dimension four, hence $V^\perp=V$. If an outside row agreed with each of the five in zero or three residual positions, each squared distance would equal two in the field. Subtraction puts the row in $V^\perp$ but its squared norm is two. This is impossible.

For each row $i$ let $d_i$ sum its agreement counts with other rows over pairs having one or two agreements in the full table. All agreements involving $i$ total $36$, so $3\mid d_i$. Each of the ten outside rows contributes at least three and also contributes at least one to the sum on $A$. Hence $\sum d_i\ge40$. But at least $84$ pairs agree in three positions, giving $\sum d_i\le15\cdot36-6\cdot84=36$. This contradiction eliminates the case.

## Bipartite relaxation

Forget the first symbol of each row outside $A$. Require at most three residual matches with every row in $A$ and every other outside row. Join two outside rows exactly when they have three matches. Their first symbols must differ. The graph must therefore be bipartite, and each side of each connected component has at most $a$ vertices. We relax the need to orient all components consistently with the two total capacities. We also ignore triples containing $x$. Every one of the other $56$ triples still needs a pair with at least one outside endpoint.

For selected outside rows $R$ and candidates $C$ prune if $|R|+|C|<14-a$. Color the selected components and reject an odd cycle or a side larger than $a$. Reject a candidate adjacent to both sides of a component. Two adjacent candidates that both touch the same side of a component cannot coexist. These tests are invariant under flipping the colors of any component.

Choose an uncovered triple with the fewest surviving witnesses. A witness adds either one candidate paired with a selected row or a row of $A$, or two compatible candidates. Zero witnesses exclude a branch. First branch on every single candidate witness. Every remaining solution avoids all these candidates, so delete them before branching on pairs. Remove words matching a new row in more than three places, update the coverage counts including the new pair itself and restore the counts on return. No more than $2a$ outside rows are possible. A prefix covering all targets triggers a failure of the exclusion test. At every step a feasible array would have at least one surviving branch.

## Certificate and scope

The retained counts for $a=5,6,7,8,9$ are $2,298,65,22,9$. The size-five check tests $13122$ words across the two representatives and finds no compatible word with only zero or three matches against the five rows. For sizes six through nine the respective node totals, including calls pruned immediately, are $22425485,244213,9584,28024$. For size six the three half-open ranges $[0,100),[100,200),[200,298)$ have totals $7553691,6654211,8217583$. The four sizes give $22707306$ nodes. A complete traversal with no covering prefix excludes nine columns even in this relaxation.

The argument zero runs the construction and the first-class generation alone. Omit all arguments for the full verification. A size followed by start and stop indices restricts the traversal to one half-open interval. This search and [the class search in PC-ESP-01-A205](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A205/paper.md) concern a single extremal claim. They use different pruning rules and should be compared at the level of their coverage and conclusion.
