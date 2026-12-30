# Row bounds for twelve-column quaternary Armstrong codes with cell size at most two

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A207

Consider a quaternary Armstrong code of order four and length twelve. Suppose no ordered pair of symbols occurs on three rows in any two columns. Then its number of rows $R$ satisfies
$$
24\le R\le26 .
$$
This is a necessary condition. It leaves existence at these sizes unsettled and does not cover tables containing a cell with at least three rows.

An Armstrong code of order $m+1$ has $N$ columns with at most $q$ symbols in each. Distinct rows agree in at most $m$ positions. Every $m$-set of columns occurs as the entire agreement set of a pair. Let $f(q,m+1)$ denote the largest length. Each column may be relabeled independently. We use the notation of [Chee, Zhang and Zhang](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf).

Here $m=3$. For each column pair, the two symbols partition all rows into the sixteen cells of a four-by-four table. By hypothesis each cell has size at most two.

## Capacity of a symbol class

A class of $h$ rows with a fixed symbol at one column has $h\le8$ by crossing with another column. Thus $R\le32$. Each pair witnesses at most one triple of columns, so $\binom R2\ge220$ and $R\ge22$.

Inside the class, the number of distinct triples through the chosen column witnessed by its pairs is at most
$$
c(h)=\min\left\{\binom h2,\left\lfloor\frac{11\lfloor h/2\rfloor}{2}\right\rfloor,\left\lfloor\frac{5h}{2}\right\rfloor\right\}.
$$
The first count uses pairs. Each further column gives a matching of size at most $\lfloor h/2\rfloor$ and each witness needs two matches, giving the second. Each row can match at most one partner at each further column, hence at most five partners twice, giving the last. For $h=0,\ldots,8$ the capacities are $0,0,1,3,6,10,15,16,20$.

Order the four class sizes in a column from largest to smallest, retaining empty classes. The sum of their capacities must be at least $\binom{11}{2}=55$. Testing the nonincreasing quadruples in $[0,8]$ gives just $8860$ at $R=22$, and $8870,8861,6665$ at $R=23$. The digits denote class sizes.

### The lower endpoint

An eight-row class crosses each other column in four cells of size two. If a column has two such classes, every class in any other column has size at least four. This excludes 22 and forces at least eleven columns of type $6665$ at 23.

A column of type $6665$ contains exactly $3\binom62+\binom52=55$ agreeing pairs. Every one must witness a distinct triple through it. Two such columns have exactly ten cells of size two, since ten possible third columns each need one such pair and duplication is impossible. There are three singleton cells. View them as the edges of a simple bipartite graph on the two sets of four symbols. Precisely the two size-five classes, one per side, have odd degree. With three edges a simple bipartite graph has no cycle. Every nontrivial tree component has at least two odd leaves, so there is one nontrivial component, a path of length three. Its endpoints are the size-five classes. Thus each size-five class has one singleton and two double cells in this table.

Fix one such five-row class. Crossing with ten other $6665$ columns gives twenty agreements among its internal pairs. The eleventh other column gives at least one more since five rows use four symbols. But each of the ten internal pairs can agree at most twice elsewhere. This contradiction gives $R\ge24$.

## Two global counts

Write $t_{ab}$ for the number of agreements of rows $a,b$, and put
$$
E_1=\sum_{a<b}t_{ab},\qquad E_2=\sum_{a<b}\binom{t_{ab}}2 .
$$
For $t=0,1,2,3$ we have $\binom t2\ge2t-3$, hence
$$
E_2\ge2E_1-3\binom R2 .
$$
Each column contributes the sum of $\binom h2$ over its four classes to $E_1$. Let $O_i$ count the odd class sizes of column $i$, and $e_{ij}$ the double cells for columns $i,j$. Since every odd class needs a singleton,
$$
E_2=\sum_{i<j}e_{ij},\qquad e_{ij}\le (R-\max(O_i,O_j))/2 .
$$
Balancing each column minimizes its pair count by convexity. The resulting lower bounds for $E_1,E_2$ conflict with $E_2\le66\lfloor R/2\rfloor$ as follows.
$$
\begin{array}{c|rrr}
R&E_1\text{ lower}&E_2\text{ lower}&E_2\text{ upper}\\
29&1092&966&924\\
30&1176&1047&990\\
31&1260&1125&990\\
32&1344&1200&1056
\end{array}
$$

## Twenty-eight rows

Let $n$ count all-even columns and $k$ all-odd columns. Minimal contributions to $E_1$ are 86 for all-even columns, 85 for two odd classes and 84 for four odd classes, attained by $8866,8776,7777$ respectively. Therefore
$$
E_1\ge1008+2n+(12-n-k).
$$
Each column pair with a non-even column loses at least one double cell from the maximum 14. Each pair meeting an all-odd column loses one more. Thus
$$
E_2\le924-\left(66-\binom n2\right)-\left(66-\binom{12-k}2\right).
$$
The last parenthesis is at least $2k$ for $0\le k\le12$. The lower bound gives
$$
906+2n-2k\le E_2\le858+\binom n2-2k .
$$
This requires $\binom n2-2n\ge48$, whereas the maximum on the allowed interval is 42.

## Twenty-seven rows

A column with one odd class contributes at least 79 to $E_1$, with equality only for $8766$. Other such columns contribute at least 81. A column with three odd classes contributes at least 78. These facts follow by listing the four sizes between zero and eight with sum 27. Let $k$ count the three-odd columns and $b$ the one-odd columns other than $8766$. The deficit $D=\sum_{i<j}(13-e_{ij})=858-E_2$ satisfies
$$
66-\binom{12-k}2\le D\le858-2(948-k+2b)+1053=15+2k-4b.
$$
Only $k=0,1$ are possible. For $k=0$ we have $b\le3$ and $D\le15$. For $k=1$ we have $b\le1$ and the eleven pairs involving that column cost at least eleven units of deficit. In either case select nine columns of type $8766$ with total internal deficit at most 15.

For each selected column let $S_i$ be the union of its two six-row classes. For any selected pair the row and column of the table corresponding to the eight-row classes consist entirely of double cells. Removing both leaves thirteen entries counting multiplicity, with margins $5,4,4$ on each side. If $v$ is the size at the intersection of the two original seven-row classes, then
$$
|S_i\cap S_j|=13-5-5+v=3+v .
$$
At $e_{ij}=13$ there is just one singleton and it must be at the intersection of the odd classes, giving $v=1$. Otherwise $v\le2$. Hence $|S_i\cap S_j|\le4+(13-e_{ij})$. The sum of pairwise intersections is at most $4\binom92+15=159$. But the nine sets have 108 memberships spread over 27 rows. Balancing the multiplicities minimizes the sum at $27\binom42=162$. This excludes 27 and proves the claim.

## Reproducibility

Run **python grid-twelve.py**. It enumerates the column types, checks the capacities and all integer deficit alternatives, and verifies both bounds on the sum of intersections. The graph and incidence arguments above are independent of the script. No classification of actual arrays or unrestricted systems of local vectors is inferred.
