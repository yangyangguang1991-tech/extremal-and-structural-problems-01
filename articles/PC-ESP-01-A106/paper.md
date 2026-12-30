# Cyclic relations and exponential bounds for the Graver complexity of three-row tables

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A106

We study higher Lawrence liftings of the incidence matrix of $K_{3,m}$. Repeated substitution in a finite relation of six-cycles gives
$$
 G(3,m)=\Omega(2.634967^m),\qquad
 M(3,m)=\Omega(1.381205^m).
$$
The first estimate uses a template with 40,009 labels. Its certificate needs only 166 signed integers in addition to the template parameters. The second estimate uses a conversion to four-cycles. A common upper estimate for both quantities is $O(m^3B^m)$ with $B<3.27579$. For a smaller construction without large integer verification see [companion note PC-ESP-01-A105](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A105/paper.md). We give the volume proof shared with that note below.

## Model

A fiber consists of all nonnegative integer $a\times b\times h$ tables with the same three two-dimensional margins. In particular each horizontal layer has fixed row and column sums, which may vary between layers. Their entrywise sum is fixed as well. This is the higher Lawrence lifting of the vertex-edge incidence matrix of $K_{a,b}$ with $h$ layers. See [Santos and Sturmfels](https://arxiv.org/abs/math/0209326) for the general theory.

A move is an integer table with zero margins. Its type counts its nonzero layers. Its degree is the sum of its positive entries. A Markov basis connects every fiber by moves in either direction, always staying in the fiber. Write $D(a,b,h)$ for the smallest possible maximum degree. The Markov complexity $M(a,b)$ is the least type bound that works for every $h$, allowing the basis to vary. The Graver complexity $G(a,b)$ is the supremum of the types of Graver moves over all $h$. A Graver move is a nonzero move admitting no decomposition into two nonzero moves in the same closed orthant. This is also called conformal indecomposability. Repeated conformal splitting terminates because each summand has smaller one-norm. Applied in sequence the final summands keep each cell between its two endpoint values, so they connect the fiber.

## Comparison with earlier estimates

[Berstein and Onn, Theorem 1.4 and the ensuing discussion](https://arxiv.org/pdf/0709.1500#page=3) give an exponential Graver lower bound with base two and an $O(m^4 6^m)$ upper bound. Their preprint also mentions a Markov consequence. A Graver lower bound by itself does not transfer through $M\le G$. Below the Markov assertion has its own two-point fibers. [Finhold and Hemmecke](https://arxiv.org/abs/1311.3853) improve the lower estimate for $G(3,m)$, and [Kudo and Takemura](https://arxiv.org/abs/1102.4674) treat larger complete bipartite graphs.

[Koyama, Ogawa and Takemura, Propositions 2.2 and 4.11](https://arxiv.org/pdf/1405.2676#page=25) give the zero-subsum criterion for indispensable layers and a Markov type lower bound of $(m^2-1)/4+m-1$ for three rows. Their degree result for configurations formed from a single transportation fiber uses common layer margins. The model here permits distinct layer margins. [Kosta and Thoma](https://arxiv.org/pdf/1809.09932#page=1) record the conjecture $G(3,m)=3^{m-1}$. The bounds proved here leave that equality undecided.

## A substitution rule

Let $A=f_0-f_1$, $B_0=f_1-f_2$ and $C=f_2-f_0$, where the $f_i$ are row unit vectors. Use $e_i$ for column unit vectors. For three distinct labels set
$$
 T(i,j,k)=A e_i^\top+B_0e_j^\top+C e_k^\top .
$$
This is a signed six-cycle. A conformal submove of a single such layer preserving its row and column sums is either the whole cycle or zero. Each retained edge forces the next one.

Suppose a list of cycles has a one-dimensional rational relation space with primitive integer vector $r$. Discard zero coefficients. Use each cycle, with sign given by its coefficient, in as many layers as the coefficient's magnitude. The sum vanishes. Any conformal submove selects entire layers and gives an integer subrelation bounded in absolute value by the original and agreeing in sign. Every integer relation is an integer multiple of $r$ by primitivity. Thus this is a Graver move of type $\|r\|_1$.

In a template on $n$ labels distinguish a label $u$. The coefficient sums over cycles using $u$ in the first, second and third positions agree, say with common value $S$, because $A+B_0+C=0$ is the only dependence up to scale. Choose a target column of coefficient $b$ with $bS\ne0$ and $\gcd(b,S)=1$.

To replace a cycle $T(i,j,k)$ of coefficient $a$ in another such relation, split label $u$ of the template by position into $i,j,k$ respectively. Rename every other template label with a distinct fresh label. The weighted sum of the modified template columns now equals $S T(i,j,k)$. Projecting these columns onto just the fresh labels preserves the template's one-dimensional kernel. Indeed, before splitting, the block at $u$ was the negative sum of all other label blocks. Thus in any new relation the template coefficients are proportional to $r$. Substitution back into the old relation proves uniqueness up to scale. A solution multiplies the surviving old coefficients by $S$ and the new coefficients by $a$ relative to $r$. The new target coefficient is $ab$.

Start with $T(0,1,2),T(1,2,0),T(2,0,1)$, whose sum is zero and whose first two columns are independent. Keep one column untouched, replacing another and then each new target. After $L$ substitutions the untouched and target coefficients are $S^L,b^L$. Their coprimality guarantees primitivity. Hence
$$
 G(3,3+(n-1)L)\ge |b|^L .
$$
For arbitrary $m$ use $L=\lfloor(m-3)/(n-1)\rfloor$ and pad with zeros. The implicit lower-bound constant may depend on the fixed template.

## A small certificate

Here the rows give $(i,j,k,r)$ in column order, read down the left block and then down the right.
$$
 \begin{array}{rrrr|rrrr}
 6&1&5&-14&6&5&3&17\\
 5&4&0&-36&1&6&5&-45\\
 4&5&6&-76&2&0&1&-7\\
 4&3&2&35&0&4&2&-36\\
 1&4&6&31&3&0&2&-6\\
 5&0&3&-23&6&3&4&-41\\
 6&2&1&-7&&&&
 \end{array}
$$
In the basis $A,B_0$ omit label six and put all first coordinates before all second coordinates. Deleting one column at a time gives determinants
$$
 -14,\ 36,\ -76,\ -35,\ 31,\ 23,\ -7,\ -17,\ -45,\ 7,\ -36,\ 6,\ -41 .
$$
Their alternating signs recover the stated relation. The label two gives $S=-7$ and the third column gives $b=-76$, already yielding $76^{1/6}>2$.

## A cyclic family

Work modulo $n$ with $3\le d<n-1$. Take
$$
 U_j=T(j,j+1,j+d+1),\quad V_j=T(j,j+d+1,j+d)
 \quad(1\le j<n),\qquad W=T(0,2,3).
$$
Adjoin $U_0,V_0$ temporarily and remove $W$. In the basis $A,B_0$ the symbol for cyclic shifts at an $n$th root of unity $z$ is
$$
 \begin{pmatrix}
 1-z^{d+1}&1-z^d\\ z-z^{d+1}&z^{d+1}-z^d
 \end{pmatrix}.
$$
Its determinant is $z^{d+1}(3-z^{-d}-z^{-1}-z^{d+1})$. Vanishing requires three unit complex numbers to sum to three, so $z=1$. There the symbol vanishes identically. The discrete Fourier basis therefore shows that only the two constant sequences generate the kernel. Removing $U_0,V_0$ leaves $2n-2$ independent columns spanning the zero-margin space. Adding $W$ gives a unique relation up to scale.

Write its coefficients as $u_j,v_j,b$ with $u_0=v_0=0$. Equating the three role sums at label $\ell$ gives
$$
 u_\ell+v_\ell+b[\ell=0]
 =u_{\ell-1}+v_{\ell-d-1}+b[\ell=2]
 =u_{\ell-d-1}+v_{\ell-d}+b[\ell=3].
$$
Brackets are indicators. At $\ell=d+1$ the last equality gives $u_d=v_1$. Comparing the last two sums at $i+1$ and the first and third at $i$ gives, for $d+1\le i<n$,
$$
 u_i=u_{i-d}+v_{i-d+1}-v_{i-d},\qquad
 v_i=u_{i-d-1}+v_{i-d}-u_i .
$$
At $i=n-1$ the last two sums at label zero have no $b$ term, so the same rule applies.

## Exact verification and regeneration

Set $b=1$ temporarily. Substitute the recurrence into the three role sums at labels $0,\ldots,d$, equating the first to each of the other two. Solve this rational linear system in
$$
 u_1,\ldots,u_{d-1},v_1,\ldots,v_d .
$$
The rank argument proves existence and uniqueness, since $W$ has nonzero coefficient. Multiply the solution and $b$ by the least common multiple of the denominators. This generates the positive-$b$ certificate without search. The split label is one and the target is $W$. The verified intervals for $|b|^{1/(n-1)}$ are open.
$$
 \begin{array}{rrrcc}
 n&d&\text{digits of } |b|&\text{lower}&\text{upper}\\
 509&22&212&2.60400&2.60410\\
 4099&33&1721&2.62981&2.62982\\
 20011&67&8418&2.634323&2.634324\\
 40009&83&16835&2.634967&2.634968
 \end{array}
$$
Run these commands in the code directory.

```
node seven.cjs
node cyclic.cjs
node cyclic-large.cjs
```

The first program computes the small minors by fraction-free elimination. The second constructs candidates for the first two cyclic templates by modular elimination and Chinese remaindering, allowing an overall sign change. Prime moduli below $10^7+20$ keep modular products and sums below $3\cdot10^{14}$, within exact integer range in binary64. The last program reads the two larger initial vectors embedded as decimal strings in the order above, with $b$ appended. It retains the initial values and a rolling buffer of $d+2$ positions. Both cyclic checks use integer arithmetic for final acceptance. They recover the coefficients, check all three sums at every label, verify nonzero coefficients and $\gcd(b,u_1+v_1)=1$ with $u_1+v_1\ne0$, and compare integer powers after clearing decimal denominators. No bound on the modulus used in reconstruction is needed. In the largest case $b$ starts with 2375821095679525 and ends with 9984713563116971.

## Making a move indispensable

For the cyclic template each substitution increases the cycle count by $2n-2$. Thus at $m=3+(n-1)L$ there are $2m-3$ cycles. Give each cycle a private new label $w$ and replace $T(i,j,k)$ by
$$
 A(e_i-e_w)^\top,\qquad B_0(e_j-e_w)^\top,\qquad C(e_k-e_w)^\top.
$$
At $w$ every relation forces the three coefficients to agree. Combining the three columns then recovers the original relation. This preserves uniqueness and primitivity and triples the one-norm. There are now $3m-3$ labels.

Form one layer per signed copy of a four-cycle. Give its two rows and columns unit margins, all others zero. Only its positive and negative matchings are feasible locally. Fix the total to the sum of the positive matchings. Switching a subset of layers preserves it exactly when that subset gives a zero subrelation. As above, only the empty and full subsets work. Every basis must therefore use the move between the two tables, of type at least $3|b|^L$. Padding, and the rational inequality $(1.381205)^3<2.634967$, give the Markov lower bound.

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
