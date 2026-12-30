# Five divisors of symmetric ideal Prouhet-Tarry-Escott constants

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A141

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

**Theorem.** For every symmetric ideal integer solution the following divisibilities hold.

$$
 \begin{array}{c|c}
 n&\text{divisor of } C\\\hline
 17&71\\
 19&61\cdot67\\
 20&67\cdot71
 \end{array}
$$

For each indicated pair $(n,p)$, no two completely split monic polynomials with this symmetry over $\mathbb F_p$ differ by a nonzero constant. The minimum valuation over symmetric solutions in $\mathbb Z_p$ is exactly one. This gives no existence assertion over the ordinary integers in these sizes or upper bound on the exponent forced over the integers.

The five candidates come from the last column of [Coppersmith, Mossinghoff, Scheinerman and VanderKam, Table 1 and the discussion below it](https://arxiv.org/pdf/2304.11254#page=7). Their search supplies evidence for these entries. We replace the limited residue ranges by a complete enumeration up to scaling, with multiplicities. For related computations see [Mossinghoff](https://arxiv.org/pdf/2612.08505#page=4) and the distinct dyadic questions treated by [Niedbala Giraudin](https://hexagonmath.org/pdf/2611.00057v1) and [his study of sizes 13 and 15](https://hexagonmath.org/pdf/2611.00571v1).

## A scaling rule with multiplicities

A unit constant difference would persist upon reduction modulo $p$. Work in $\mathbb F_p$. Scaling both multisets by the same nonzero scalar multiplies the difference by its $n$th power. For a nonempty multiset of $m$ elements in a cyclic group of order $N$, multiplication by a common element permits the sorted exponents to satisfy

$$
              0=j_0\le j_1\le\cdots\le j_{m-1},
                     \qquad j_i\le\lfloor iN/m\rfloor .
$$

Indeed let $d_i$ be the successive circular gaps, including zero gaps, with sum $N$. Start immediately after a maximal prefix sum of $d_i-N/m$, with the empty prefix included. Every resulting prefix sum is nonpositive. Translate the starting exponent to zero. The last bound is strictly below $N$, so no duplicate spills across the cut. Several representatives may satisfy the rule, which is harmless for exclusion.

## Odd sizes

Let $n=2k+1$. Then $F_B(X)=-F_A(-X)$ and $F_A$ has only one even term, its nonzero constant. No root can be zero or opposite another. Rescale the polynomial to

$$
                        R(X)=-1+XQ(X^2),\qquad\deg Q=k.
$$

Take a generator $g$ of $\mathbb F_p^\times$, $N=p-1$, and set $q_i=\lfloor iN/n\rfloor$. Enumerate the first $k$ roots $x_i=g^{j_i}$ according to the scaling rule. Since $q_{k-1}<N/2$ the prefix has no opposite pair. Use Newton interpolation

$$
       R(X)=-1+X\sum_{\ell=0}^k d_\ell\prod_{i<\ell}(X^2-x_i^2).
$$

Let $A_r$ be the partial polynomial through $\ell=r-1$ including the constant, divided by $\prod_{i<r}(X-x_i)$. Set $B_r=X\prod_{i<r}(X+x_i)$. Starting at $A_0=-1,B_0=X$, the update is

$$
 d_r=-A_r(x_r)/B_r(x_r),\qquad
 A_{r+1}=(A_r+d_r B_r)/(X-x_r),\qquad B_{r+1}=(X+x_r)B_r.
$$

The denominator evaluated at $x_r$ is nonzero. The removal of previous factors makes this rule valid for repeated roots as well. The remaining $k+1$ roots must be those of $A_k+yB_k$ with $y=d_k\ne0$.

Put $\ell=j_{k-1}$ and $s=\min(k+3,n-1)$. A candidate must have at least one root in exponents $[\ell,q_k]$ and at least $s-k+1$ roots counted with multiplicity in $[\ell,q_s]$. Scan the latter interval and group roots by $y=-A_k(g^j)/B_k(g^j)$. A zero denominator occurs only at a forbidden opposite root. The inverse array maps zero to zero so this case is skipped together with $y=0$. Detect repeated roots by the derivative and use repeated synthetic division to measure their multiplicity.

For each surviving parameter scan the entire remaining range from $\ell$ through $N-1$, removing each factor as often as possible. With $d>0$ roots still needed, the next root has position $n-d$, so a next exponent beyond $q_{n-d}$ is grounds for immediate rejection. Accept only complete splitting within the bounds.

## Even size

For $n=20=2m$ each polynomial has the form $F(X^2)$ with $F$ monic of degree $m$ and roots in $D=\{0\}\cup(\mathbb F_p^\times)^2$. The zero multiplicity in the original polynomial is even by pairing. We need a nonzero $c$ for which $F-c$ has $m$ roots in $D$, counted with multiplicity.

Separate the zero multiplicity $a$ of $F$. Apply the scaling rule to its $m-a$ nonzero roots in the square subgroup of order $h=(p-1)/2$, using a generator $g^2$. Every subgroup scaling is induced by scaling the original roots. The all-zero multiset is checked once. For each $F=\prod_j(X-x_j)$ evaluate $c=F(t)$ at every $t\in D$. Ignore $c=0$. For each nonzero value the multiplicity of $t$ in $F-c$ equals the least positive $s$ with

$$
                        \sum_j (t-x_j)^{-s}\ne0 .
$$

Indeed expand $F(t+Y)/F(t)=\prod_j(1+Y/(t-x_j))$. Since $m<p$, Newton's identities imply that the first nonzero elementary symmetric coefficient occurs at the first nonzero power sum. Such an index occurs by $m$ as the top coefficient is nonzero. The program tracks the first reciprocal sum with each partial product, computing higher sums only when necessary. The zero inverse placeholder is never used to decide a multiplicity at a nonzero level. The alternate calculation expands the product of the unnormalized factors in $Y$ at a vanishing first derivative and reads the first nonzero positive degree directly. Accumulate multiplicities separately at every nonzero level.

For $a=0$ the second root exponent is between zero and $\lfloor h/10\rfloor=3$. The four output segments partition this range. All cases $a>0$ are assigned to the first segment. The recurrence counting sorted prefixes begins with one prefix ending in zero. At position $j$ the count ending in $i$ is the sum of all previous counts through $i$, with the current row truncated at the corresponding cap. This independent count tests the enumeration size for both parities.

## From the finite exclusion to the valuation

For each of the five pairs use the integer set of centers $\{\pm1,\ldots,\pm\lfloor n/2\rfloor\}$ and include zero in odd size. Let $F$ be its root polynomial. All roots are distinct modulo $p$ since $p>n$. In odd size use $F-p,F+p$, and in even size use $F,F-p$. By simple-root Hensel lifting these split completely over $\mathbb Z_p$, with the required symmetries by parity of $F$. The differences are $-2p$ and $p$ respectively. Combined with the finite exclusions below this gives exact local minimum one.

## Reproduction and results

Run in the code directory with Node.js and Python.

```
node five-divisors.cjs
python -B finite-control.py
```

The first program runs the searches twice. The odd columns below are the number of allowed prefixes, the number of parameters admitted by the first short interval summed over prefixes, the number of full splitting checks and the number of successful checks.

$$
 \begin{array}{rrr|rrrr}
 n&p&g&\text{prefixes}&\text{parameters}&\text{full}&\text{hits}\\\hline
 17&71&7&2330445&21892907&47442&0\\
 19&61&2&3998272&30744635&43145&0\\
 19&67&2&6835972&60206102&88969&0\\
 17&71&69&2330445&21892329&764&0\\
 19&61&59&3998272&30742095&686&0\\
 19&67&63&6835972&60209065&1246&0
 \end{array}
$$

The second pass takes the largest generator and $s=\min(k+5,n-1)$. In even size the two values of $g$ in a row give the same aggregate results. The last three columns count calls for multiplicities above one, the maximum size of a nonzero level with multiplicity and the number of levels meeting the target ten.

$$
\begin{array}{r|cc|rrrr}
 p&g&g'&\text{polynomials}&\text{repeated}&\text{maximum}&\text{hits}\\\hline
 67&2&65&58457312&22763646&9&0\\
 71&2&69&96630449&38097590&9&0
\end{array}
$$

For $p=67$ the counts by increasing zero multiplicity are

$$
   (44589181,10969231,2330445,466089,87143,13209,1785,210,17,1,1).
$$

For $p=71$ the counts are

$$
   (76266406,16112057,3372291,749398,109668,18278,2109,222,18,1,1).
$$

Each run checks the dynamic counts. The alternate generators give the same square subgroup orderings in the even cases since the two generators are negatives modulo $p$. The multiplicity routines differ. These are cross-checks of the same reduction. The code uses integer arithmetic in the exact range of binary64. Products in the field routines are reduced at each step, array counters stay below signed 32-bit limits, and even the positive control's sum of seventh powers is at most $9\cdot22^7<2^{53}$. The large enumeration can take several minutes and ends with **OK**.

## Positive controls and a source discrepancy

The first program also requires hits for sizes nine at 23 and ten at 19. In [Mossinghoff, equation (4)](https://arxiv.org/pdf/2612.08505#page=5) the line for size nine modulo 23 displays eleven entries, including 23. This matches the size-eleven list in [Coppersmith and coauthors, equation (16)](https://arxiv.org/pdf/2304.11254#page=10). For the size-nine control we use their equation (15),

$$
                        (1,1,1,3,8,11,11,16,17)\pmod{23}.
$$

The second program independently groups nondecreasing quadruples and quintuples by their odd power sums through seven and joins opposite moment vectors in sorted order. These equations are sufficient by Newton's identities since $23>9$. The entries are nonzero, hence so is the constant difference. This recovers exactly the 22 scalar multiples of the displayed list. The first program has one representative after normalization. The discrepancy concerns the displayed formula alone and does not establish how the published search was implemented.
