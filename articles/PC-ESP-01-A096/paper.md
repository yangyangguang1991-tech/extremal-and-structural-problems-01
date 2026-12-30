# A recursive lower bound and a three-term expansion for a fixed number of colors

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A096

For fixed integers $r\ge3$ and $s\ge3$, color $[n]=\{1,\ldots,n\}$ with $r$ colors. A monochromatic sum consists of $k$ positive addends and their sum, all the same color. The number of distinct addends is counted on the left. We study the least forcing length $S$ under three alternatives, namely at least $s$ values, exactly $s$ values, or $s$ values of multiplicities $k-s+1,1,\ldots,1$. The same first three asymptotic terms hold in all three cases. We also characterize the full range in which the recursive coloring works.

## Recursion and result

Let $p=s-1$, $C=\binom{s}{2}$ and $D=C-p$. Starting at $A_1=1$, $H_0=0$, set
$$
 B_j=(k-1)A_j+D,\quad U_j=kA_j+C,\quad H_j=2H_{j-1}+B_j,\quad
 A_{j+1}=U_j+H_{j-1}.
$$
For all sufficiently large $k$ we obtain
$$
 A_{r+1}\le S\le A_{r+1}+O_{r,s}(k^{r-3}).
$$
Equivalently $S=k^r+a_rk^{r-1}+b_rk^{r-2}+O_{r,s}(k^{r-3})$, where
$$
 a_d=C+d-1,\qquad b_2=C+D-1,\qquad b_d=b_{d-1}+a_d-1\quad(d\ge3).
$$
For $r=4$ this gives $k^4+(C+3)k^3+(3C+D+2)k^2+O_s(k)$. We make no assertion of zero error for general $r$.

[Gaiser](https://arxiv.org/abs/2608.08789) introduced the restricted counting problem. The recursion extends the type of seven-interval construction used by [trureturing](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/RestrictedSchur/RestrictedSchur.html) for three colors and two distinct values. [Song and Mao](https://arxiv.org/abs/2604.11030) consider different numbers of summands in different colors. [Chang, De Loera and Wesley](https://arxiv.org/pdf/2210.03262#page=12) and, later, [Khamseh and Safareh](https://arxiv.org/abs/2611.01714) use finite polynomial obstructions for a three-color equation allowing equal addends. Here we use slices of a polynomial coloring with distinct values.

## Exact range of the recursive coloring

Fix $k\ge s$. Subtracting the recursions gives
$$
e_j=A_j-H_{j-1}=1+(j-1)p,\qquad L_j=H_{j-1}+B_j=U_j-e_{j+1}.
$$
Starting with the empty word $W_0$, concatenate $W_{j-1}$, a block of $B_j$ copies of color $j$, and another $W_{j-1}$. Index this word $W_j$ of length $H_j$ from zero. In the actual coloring indexed from one, at stage $j$ color $[A_j,U_j-1]$ with $j$ and append $W_{j-1}$ starting at $U_j$. This ends at $A_{j+1}-1$. The two copies inside $W_j$ are separated by a shift of $L_j$.

For the restriction to at least $s$ distinct values put $q=\min(r-3,k-1)$. For either of the other two restrictions use the same $q$ if $k=s$, and $q=\min(r-3,p-1)$ if $k>s$. Write $z_+=\max(0,z)$.

**Criterion.** The coloring through $A_{r+1}-1$ avoids a solution under the chosen restriction if and only if
$$
p\,q(2r-q-3)/2\ \le\ B_1+\binom{(p-q)_+}{2}.
$$
For fixed $r,s$ this holds for all sufficiently large $k$. It characterizes this particular construction. Its failure does not rule out other lower colorings.

### Sufficiency by descent

Assume the inequality and take the first stage $j$ giving a violation. A sum of the new color is at least $U_j$, beyond its last occurrence. Older terms all below $A_j$ sum to at most $k(A_j-1)<U_j$ and cannot give a violation by minimality of $j$. Two terms in the appended word already exceed its last position since $U_j>H_{j-1}$. Hence one term and the target must lie in that word. Their positive difference is a sum of $k-1$ earlier terms of a color $c<j$ with at least $p$ distinct values.

Descend to a difference in $W_l$, starting at $l=j-1$. The right side may include converted terms, which are color-$c$ indices of words $W_f$ with $f\ge l$, and a nonnegative correction $E$, initially zero. Each conversion of an original term at level $i$ adds $e_{i+1}$ to $E$. A converted index may change again without increasing $E$.

For $l>c$ the positions belong to copies of $W_{l-1}$. Within one copy simply descend. Across the copies the difference is in $[B_l+1,H_l-1]$. An original term is below $A_l$, equals $U_l+y$ from the appended word at stage $l$, or is at least $U_{l+1}>H_l$. A converted index is at most $H_{l-1}-1$, equals $L_l+y$, or is at least $L_{l+1}>H_l$. Indeed, $W_l$ is a prefix of each longer word, followed there by a pure block of color $l+1$. In both middle cases $y$ has color $c$ in $W_{l-1}$. Terms above $H_l$ are impossible.

Suppose all terms are in the low cases. Let $I$ be the set of levels at which original terms have been converted and put $h=|I|$. At most one conversion occurs per level since $2L_i>H_i$. Thus $I\subseteq\{l+1,\ldots,r-1\}$, and $h\le\min(k-1,r-3)$. The converted originals were distinct, from separate stages. In the exact-value cases with $k>s$ there were precisely $p$ distinct earlier values, so $h\le p$. Equality would leave at least one original below $A_l$, distinct from all $p$ converted originals. Thus $h\le q$ in every case.

The unconverted terms have at least $(p-h)_+$ distinct values. Each converted index is at most $A_l-1-e_l$. Including $E$ therefore bounds the right side by
$$
(k-1)(A_l-1)-\binom{(p-h)_+}{2}+\sum_{i\in I}(e_{i+1}-e_l).
$$
Here $l\ge2$, so the sum is at most $p\sum_{i=r-q}^{r-1}(i-1)$. By the criterion the whole expression is at most $(k-1)(A_l-1)+B_1=B_l$, impossible.

Thus one middle term occurs, and two cannot. Subtract $L_l$ on both sides. Replace $U_l+y$ by $y$ and add $e_{l+1}$ to $E$, or replace $L_l+y$ by $y$ without a correction. The right side remains positive since either an original positive term remains or $E>0$. The left side is now a positive difference in $W_{l-1}$.

At $l=c$ the difference is at most $B_c-1$. If $h$ original terms have been converted, the rest are at least $A_c$ and retain at least $(p-h)_+$ distinct values. The converted indices are at least $H_{c-1}=A_c-e_c$, and each original conversion contributed at least $e_c+p$. The right side is at least
$$
(k-1)A_c+hp+\binom{(p-h)_+}{2}\ge(k-1)A_c+D=B_c,
$$
since removing one distinct value loses at most $p$ from the triangular correction. This proves sufficiency.

### Necessity by a sum in color one

For $I\subseteq\{3,\ldots,r-1\}$ with $h=|I|\le q$, put
$$
\Phi(I)=p\sum_{i\in I}(i-1)-\binom{(p-h)_+}{2}.
$$
Start with the empty set. Insert $3$ and increase it by units to $r-1$, then insert $3$ and increase it to $r-2$, continuing until the largest $q$ levels have been selected. Each unit move adds $p$ to $\Phi$. An insertion adds at most $3p-1$, and $3p-1\le 2B_1-1$ since $B_1=k-1+D\ge p(p+1)/2$. If the criterion fails, the first crossing of $B_1$ thus gives
$$
1\le \Phi(I)-B_1\le 2B_1-1.
$$

Choose $U_i+B_1-1$ for each $i\in I$. These points have color one since each appended word begins with $W_1$. Take the remaining $k-1-h$ earlier terms from $[1,A_2-1]$, maximizing their sum with at least $(p-h)_+$ distinct values. Use that many consecutive largest values once and fill remaining places with $A_2-1$, also when the required count is zero. The total of these $k-1$ terms minus $\sum_{i\in I}L_i$ equals
$$
R=(k-1)(A_2-1)+\Phi(I)=B_2+\Phi(I)-B_1,
$$
because $U_i+B_1-1-L_i=A_2-1+p(i-1)$.

The possible differences across the two copies of $W_1$ in $W_2$ are precisely $B_2+1$ through $B_2+2B_1-1$. Choose indices of color one realizing $R$. Lift them successively into $W_3,\ldots,W_{r-1}$, keeping the smaller index in the first copy and the larger in the second exactly at levels in $I$. The difference increases by $\sum_{i\in I}L_i$. Add $U_r$ to both indices. The smaller position is the final addend and the larger is the target. This gives at least $s$ distinct values. When $k=s$ all addends are distinct. When $k>s$ and $h\le p-1$, the largest low term occurs $k-p$ times and all other terms once. Thus failure supplies a solution of the indicated type.

For example, at $(r,k,s)=(4,3,3)$ one finds $5+77+287=369$ in color one. At $(5,6,3)$ the coloring excludes sums with exactly three distinct addend values but admits a sum with more. These cases concern the construction alone.

### Coefficients of the bound

For the coefficients, $A_2=k+C$ and $A_3=k^2+(C+1)k+C+D-1$. For $d\ge3$, the first two terms of $H_{d-1}$ are $k^{d-1}+(a_{d-2}+1)k^{d-2}$ by expanding $B_{d-1}+2H_{d-2}$. Substitution in $A_{d+1}$ yields the stated recursion for $a_d,b_d$.

## Upper bound by a limiting coloring

Use only the prescribed multiplicities. Put $F=X^r+a_rX^{r-1}+b_rX^{r-2}$. If the upper bound failed, we could choose increasing $k_n$ with avoiding colorings through $F(k_n)+n k_n^{r-3}$. Take as domain all eventually positive integer polynomials of degree below $r$ and the monic degree-$r$ polynomials whose first three coefficients are lexicographically at most $(1,a_r,b_r)$. Each fixed polynomial eventually belongs to the chosen intervals, including those with the same first three coefficients as $F$. Enumerate them, successively extracting infinite subsequences on which each new point has a fixed color. A diagonal subsequence gives a limiting coloring. A forbidden polynomial identity would specialize to a monochromatic sum for sufficiently large indices, since distinct polynomials eventually take distinct values.

## A degree argument for polynomial colorings

Order integer polynomials by eventual value at positive integers. Thus the sign of the leading nonzero coefficient decides a strict comparison. Suppose a domain contains all eventually positive polynomials of degree below $r$ and is colored with $r$ colors. Additional points of degree $r$ may be present. Assume there is no monochromatic identity
$$
 (X-p)P+Q_1+\cdots+Q_p=Z
$$
with distinct $P,Q_1,\ldots,Q_p$. Only identities with all points in the domain are considered.

In degree $d<r$, let a full box have all $d+1$ coefficients in $[L]$. A slice fixes some leading coefficients and lets the remaining $m$ low coefficients vary in $[L]$. We use only slices wholly in the domain. Full or zero density refers to the limiting proportion as $L\to\infty$. With no free coefficient a slice is a single point.

The colors can be named $c_0,\ldots,c_{r-1}$ so that a point of degree $d<r$ has color in $\{c_0,\ldots,c_d\}$, and $c_d$ has full density in the full degree-$d$ box. Moreover, $c_i$ has zero density on any higher-degree slice with all coefficients of degrees $0,\ldots,i+1$ free, including at degree $r$.

### Disjoint translates

For each $i<r$, one color of positive upper density on the full box contains arbitrarily long finite-sums configurations along integer multiples of one polynomial. To see this, fix a desired length and the bound $J$ from the [finite sums theorem of Folkman](https://faculty.sarkara.wwu.edu/Folkman.pdf). Choose $V$ uniformly in the degree-$i$ box. For $1\le h\le J$, multiplication by $h$ injects this box into the box of side $hL$. The probability that $hV$ belongs to a color of zero upper density tends to zero. Thus all $J$ multiples may be chosen outside those colors. Apply the theorem to the coloring of $[J]$ by the colors of $hV$. We obtain strictly increasing positive integers whose nonempty subset sums, multiplied by $V$, all have one color. By finite pigeonholing one positive-upper-density color $c_i$ works for unbounded lengths, and hence for every length by truncation. The polynomial may vary with the length.

Take $pu$ such multipliers and arrange them in increasing row order in an array $v_{ab}$ of size $u$ by $p$. Form the increments
$$
 D_a=V\left((X-p)v_{a1}+\sum_{b=2}^p v_{ab}\right).
$$
A sum of consecutive increments has the form $(X-p)P+Q_1+\cdots+Q_{p-1}$ with distinct degree-$i$ points of color $c_i$. Indeed the column sums of the selected rows are strictly increasing subset sums. Call such a polynomial a forbidden difference for $c_i$ on higher degrees. Two higher-degree points of that color cannot have this difference, since the smaller would supply the last addend. In any indicated slice of higher degree, translate the $c_i$ points by the $u+1$ prefix sums, including zero. The translates are disjoint, and all shifts affect only free coordinates. They lie in a box of side $L+O_u(1)$ once the configuration is fixed. For $m$ free coordinates the upper density is at most $1/(u+1)$ after division by $L^m$. Letting $u$ grow proves zero density there. This also proves that the $c_i$ are distinct.

### Exclusion below a degree

In the highest full box all earlier colors have zero density, so $c_{r-1}$ has full density. Whenever $c_d$ has full density in the full degree-$d$ box, it cannot occur at a lower-degree point $P$. Choose the $p$ single addends independently in that box. With probability tending to one they are distinct and have color $c_d$. Their sum plus $(X-p)P$ lies in a positive degree-$d$ box of side $pL+O_P(1)$ except with probability $O_P(1/L)$, since only a fixed shift is involved. Conditioning on all but the first single addend makes its map to the sum injective. The probability that the sum lies in that box but has another color is therefore $o(L^{d+1})/L^{d+1}$. This gives a forbidden identity. Descend in $d$, excluding higher colors pointwise and lower colors up to zero density. The asserted restrictions follow even for polynomials with negative low coefficients.

## Fixing the two highest coefficients

A fixed translation aligning two slices with $m\ge1$ free coordinates costs only $O(L^{m-1})$ boundary points. In particular, when the translation is a forbidden difference for a color on those slices, full density at the source forces zero density at the target. For a sum with a fixed repeated point and $p-1$ fixed distinct single addends, varying the last single addend over a full-density slice has the same effect on the target. At most finitely many collisions with fixed addends must be discarded.

For every $1\le d<r$ and positive integer $\beta$, $c_d$ has full density on the slice with leading term $\beta X^d$. Induct on $d$. Take a repeated point of color $c_{d-1}$ with leading term $\beta X^{d-1}$, using the constant $\beta$ at $d=1$. Fix another $p-1$ distinct points of that color and degree, avoiding the repeated point. Vary the last summand over the full degree-$(d-1)$ box. This gives zero density for $c_{d-1}$ on the target slice. All earlier colors have zero density there by the degree argument.

Suppose a $c_{d-1}$ point begins $\beta X^{d-1}+hX^{d-2}$, where $2\le d\le r$. Consider the two slices beginning
$$
 \beta X^d+(h-p\beta+p+e)X^{d-1},\qquad e=0,1,
$$
whenever both are in the domain. Use the given point repeatedly, with $p$ single addends of degree $d-1$ and leading coefficients all one or exactly one two and the rest one. The preceding full-density property excludes $c_{d-1}$ up to zero density. All $c_i$ for $i\le d-3$ also have zero density. A forbidden difference for $c_{d-2}$ beginning with $X^{d-1}$ aligns the two slices. Use a repeated point of degree $d-2$ and leading coefficient one, with $p-1$ other distinct points of that degree and color, using constants for $d=2$. Both slices cannot be full in $c_{d-2}$. Hence for $d<r$ one contains a $c_d$ point, while at $d=r$ this gives a contradiction.

Starting at $X+C$ of color $c_1$, obtained from repeated one and single values $2,\ldots,s$, the second coefficient grows by at most one per step for $\beta=1$. Conversely any monic degree-$d$ point of color $c_d$ must have second coefficient at least $a_d$. If smaller, the same construction reaches two final degree-$r$ slices with second coefficient strictly below $a_r$, giving the contradiction above. Thus each degree $1\le d<r$ has a $c_d$ point with initial coefficients $(1,a_d)$. For leading coefficient two start at $2X+C-s$ by using repeated two and single values $1,3,\ldots,s$. Each step increases the second coefficient by at most $1-p$, giving a $c_d$ point with initial coefficients $(2,h)$ for some $h\le C-s-(d-1)(p-1)$.

In fact, for $q\ge a_d$ the slice with initial coefficients $(1,q)$ has full density in $c_d$. At $d=1$, repeat one and use $2,\ldots,s-1,s+q-C$. For $d\ge2$ and $q\ge a_d-1$, repeat a $c_{d-1}$ point beginning with $(1,a_{d-1})$. Use single addends of the same degree with one leading coefficient $1+q-a_{d-1}$ and the others one. This excludes $c_{d-1}$ up to zero density, and all $c_i$ for $i\le d-3$ have zero density as well. At $q=a_d-1$ we have excluded $c_d$ pointwise, so $c_{d-2}$ has full density there. Align this slice with any $q\ge a_d$ using a forbidden difference in $c_{d-2}$ with repeated leading coefficient $q-a_d+1$. This gives the assertion.

## Third coefficients

There is a $c_2$ point beginning with $(1,a_2,b_2)$. Set $t=X+C$, $U=Xt+C$ and $M=X+D-1$. Both $U$ and $U+M$ exclude $c_1$. For the first repeat $t$ with single addends $t+1,\ldots,t+p$. For the second increase the last addend by $M$. This new point $2X+C+p+D-1$ has color $c_1$ by repeating two and using $1,3,\ldots,s$ with the last value increased by $p+D-1+s$. The difference $M$ is forbidden for $c_0$ by repeating one and using $2,\ldots,p$. Since $U$ has second coefficient below $a_2$, $U+M$ has color $c_2$.

Now suppose a $c_{d-1}$ point $P$ begins with $(1,a_{d-1},b)$ and $b\le b_{d-1}$, where $3\le d\le r$. Consider six degree-$d$ slices beginning with
$$
 \left(1,\ a_{d-1}+e,\ b+e(a_d-3)+j\right),\qquad e=0,1,\quad j=0,1,2 .
$$
They belong to the domain even at $d=r$, because $b+a_d-1\le b_d$.

All six have zero density of $c_{d-1}$. Use $P$ repeatedly. For $e=0$ use $p$ monic single addends of degree $d-1$ with second coefficients $a_{d-1}$ except for one increased by $j$. For $e=1$ fix the auxiliary point beginning with $(2,h)$ from above in degree $d-1$. The other $p-1$ monic addends need second coefficients summing to $p a_{d-1}+a_d-3+j-h\ge(p-1)a_{d-1}$. Choose all at least $a_{d-1}$. Since $p\ge2$ we can vary the last monic addend in a full-density slice. Even for $d=3$ the constant term is free, allowing all required distinctions. Earlier colors $c_i$ with $i\le d-4$ have zero density by the degree argument.

Within each row choose a forbidden difference $\Delta$ for $c_{d-3}$ with leading term $X^{d-2}$ such that $2\Delta$ is also forbidden for that color. For $d=3$ use positive constants beginning with one, then double them. For $d\ge4$ choose distinct degree-$(d-3)$ monic points of color $c_{d-3}$ whose doubles also have that color. They exist by full density on the leading-one and leading-two slices, since doubling is injective and at most doubles the side of the box. Use one repeatedly and $p-1$ singly. Translating the three color sets by $0,-\Delta,-2\Delta$ aligns them as pairwise disjoint sets. Thus the sum of the three proportions of $c_{d-3}$ is at most $1+o(1)$.

In a column use a forbidden difference for $c_{d-2}$ with repeated point beginning with $(1,a_{d-2})$ and $p-1$ other monic points of the same degree and color. Its first terms are $X^{d-1}+(a_{d-2}-1)X^{d-2}=X^{d-1}+(a_d-3)X^{d-2}$. Hence the sum of the two proportions of $c_{d-2}$ is at most $1+o(1)$. All accounted colors cover at most $2+3+o(1)$ of the six units of density. For $d<r$ some slice therefore contains $c_d$. It lies in row $e=1$ by the second coefficient lower bound and has third coefficient at most $b_d$. This continues the induction. For $d=r$ no color remains, a contradiction.

## Finite interpretation and checks

One can recover a valid, possibly very large, error constant by finite search. Bound all coefficients of domain points in magnitude by $L$ and enumerate colorings avoiding the identities. Increase $L$ until this is impossible. If this never happened the diagonal argument would color the whole domain. For $L$ also bounding the coefficients of $F$ and one, $k\ge\max(s,2L+1)$ preserves all polynomial comparisons by the geometric sum bound on lower terms. Every selected point is then at most $F(k)+2Lk^{r-3}$, since the unrestricted tail sums to at most $L\sum_{j=0}^{r-3} k^j$. Use also the explicit lower-coloring condition if needed. This gives an effective search procedure without a practical complexity bound. The supplied tests check the recursion, coefficient identities, explicit violations and exact sumsets of sample colorings. They do not implement the unbounded search.
