# Finite exclusions for direct and inverse subset sums

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A339

**Abstract.** We enumerate unit classes that satisfy a necessary reciprocal sine bound together with one of two signing tests. With no complete doubling orbit, only three possible signed direct lists remain through size sixteen, and a cyclotomic congruence excludes them. The inverse test at size sixteen leaves no list. This is the finite part of [companion note PC-ESP-01-A337](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A337/paper.md).

## Setting

Use $|u|_q$ for the least absolute residue, taken nonnegative. Let $X$ consist of $n\ge3$ distinct units modulo $q$ up to sign, represented in $(0,q/2)$, so $q\ge7$. Division inside residue signs uses a modular inverse. Assume

$$
 S_x=\sum_{y\in X\setminus\{x\}}w_q(|y/x|_q)\ge1,\qquad
 w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)} .
$$

This system is motivated by [Graham and O'Bryant, Lemma 4.5 and Conjecture 5.2](https://arxiv.org/pdf/math/0407306#page=19). The authors use Fourier analysis to obtain the row inequalities. In their acknowledgments, they credit Greg Martin with the main idea of Lemma 4.5. The present arguments concern specified variants of the row problem. An admissible row system alone does not supply phases for a covering.

For $1\le r\le q/2$ we use

$$
 w_q(r)\le\frac{3q^2}{r(3q^2-5r^2)}\le\frac1r+\frac{3r}{q^2}\le\frac1r+\frac3{2q}.
$$

Indeed $\sin t\ge t-t^3/6$, $\pi^2<10$ and $(1+3v)(1-5v/3)\ge1$ for $0\le v\le1/4$. Scaling all vertices by a unit preserves the inequalities.

## Direct and inverse signs

For a list $X$ as above consider two tests.

- **F.** The classes themselves admit a signing for which no nonempty subset sums to zero modulo $q$.
- **B.** The inverse classes admit a signing for which no nonempty proper subset sums to zero modulo $q$. In this section at a prime modulus we require the full signed sum to vanish in test B.

These correspond to different necessary conditions. In a denominator sum the exponents themselves are constrained. In a covering the reduced numerators have the subset restriction and their inverses occur as exponents up to sign. For a maximal period that is prime, all nonconstant Fourier coefficients of that group vanish, so it covers constantly and its full numerator sum vanishes modulo that period.

Take representatives $c_i$ in either direction and let $\sigma(J)=\sum_{i\in J}c_i\bmod q$. A signing with negatives at $N$ turns the sum over $J$ into $\sigma(J\triangle N)-\sigma(N)$. Thus F requires a residue of multiplicity one. B can also use a residue $s$ of multiplicity two with $2s=\sigma(X)$, since then its two representations are complements. At prime $q$ only this latter option is used for B.

**Finite lemma.** Exclude lists containing a complete doubling cycle. Up to unit scaling, permutation and the indicated restoration of signs, the only possible F lists through size sixteen are contained in the three rows below. There is no B list of size sixteen. These conclusions extend to sizes seventeen and eighteen if $q\ge1950$ or if there is a cycle using labels two and three, with at least one label three. The prime rule is part of this statement.

$$
\begin{array}{r|l|r|r}
 q&\text{signed residues}&\sum [u_i^{-1}]_q&\text{sum modulo }p\\\hline
 23&1,10,11,16,17,21&72&3\\
 23&1,3,15,17,18,21&68&22\\
 25&1,11,17,18,19,23&43&3
\end{array}
$$

Here $p$ is the unique prime factor of $q$. The table comes from a search with upper bounds and need not certify the true sine inequalities in either direction.

## Large periods

Say a row is missing $2$ through $h$ if no such ratio occurs. Normalize that row to one by unit scaling. For every $q\ge D$ and $r\le q/2$, we have $w_q(r)\le1/r+3r/q^2\le1/r+3/(2D)$. Maintain selected integers $R\subset[1,D/2)$ starting at one. For distinct $x,y\in R$ put $r=|y/x|_q$. When $x\mid y$ use $r=y/x$ and the bound $1/r+3r/D^2$. Otherwise $rx=kq\pm y$ with $k\ge1$, and $g=\gcd(x,y)$ divides $k$ because $x$ is a unit. Use

$$
      w_q(r)\le\min\left(\frac12+\frac6{D^2},
                          \frac{x}{gD-y}+\frac3{2D}\right).
$$

Any unselected $y$ other than a multiple $jx<D/2$ contributes at most $L_x=2x/D+3/(2D)$. In the nonmultiple case $rx\ge q-y>q/2$ and otherwise $rx=y\ge D/2$. With a size cap $n$, let $\ell=n-|R|$ and let $s_x$ be one minus the upper sum of existing contributions. If $s_x>\ell L_x$, a new multiple is necessary. At $\ell=0$ a positive deficit already excludes the node. Otherwise a term contributes at least $s_x/\ell$, so the least added multiplier satisfies

$$
                j(s_x-3\ell/(2D))\le\ell .
$$

Branch over this least multiplier, banning those previously tried until the parent returns. To bound the best possible contribution of $\ell$ additions, take the first $\ell$ available multipliers $j$ and sum $\max(L_x,1/j+3/(2D))$. Even allowing multipliers past the permitted range only enlarges this bound. The distinct ratios $2,\ldots,\ell+1$ give another upper estimate. A branch that cannot be excluded or forced to grow is an error in a proposed certificate. It is never counted as a contradiction.

All uniform runs use upward rounding at scale $10^8$, with the integer quotient checked on both sides. Each ends with no undecided node. The cutoffs are sufficient values.

$$
\begin{array}{r|r|r|r}
 n\text{ cap}&h&D&\text{nodes}\\\hline
18&2&8800&16717991\\
18&3&1950&21879050\\
18&4&840&30003993\\
18&5&540&30190778\\
16&3&1000&1766620\\
16&4&500&2384432
\end{array}
$$

## Starting lists

At $q\ge8800$ the first line supplies every vertex with a doubling successor, forcing a complete doubling cycle. At smaller moduli draw edges from $x$ to $|fx|_q$ when the endpoint belongs to the list and $f=2$ or $3$.

Take a shortest directed cycle if one exists. At least one label is three. The two labels cannot lead to the same class for $q\ge7$, and any additional internal edge would give a shorter cycle. Starting at one after scaling, the product of the labels is $\pm1$ modulo $q$. This ensures all labels are units. Enumerate words of lengths two through eighteen containing a three, retaining a least rotation. Reject repeated vertices before closure and internal shortcuts. Extend the resulting lists without any connectivity requirement.

A separate count assigns each rooted word weight reciprocal to its number of distinct rotations and enumerates divisors of the two values of the product plus or minus one. Multiplication by $12252240$, the least common multiple through eighteen, makes the weights integral. From 524267 rooted words there are 31218 rotation classes and 95927 starts before the capacity test. Removing one start each at eight and ten, with fewer than three classes, leaves 95925 over 590 moduli. The counts agree modulus by modulus.

In the absence of a directed cycle some vertex lacks both outgoing edges. Normalize that vertex to one and forbid two and three. Through size sixteen this requires only $7\le q<1000$. Extensions may acquire cycles and thus overlap the other search. For sizes seventeen and eighteen the large-period estimate alone suffices when $q\ge1950$.

## Extending a fixed list

For fixed $q$ a sharper bound used in the search is

$$
 w_q(r)\le\frac1{r(1-z/6+z^2/130)},\qquad z=10r^2/q^2.
$$

With $t=\pi r/q$, the alternating series bounds $\sin t/t$ below by $1-t^2/6+t^4(1/120-t^2/5040)$. The last coefficient is at least $1/130$ for $t^2\le z\le5/2$. The polynomial $1-u/6+u^2/130$ is decreasing there. Use $\sin(\pi/q)\le\pi/q$. Round the rational bound up at scale $10^7$ with integer division and take prefix minima in order of increasing ratio. This is safe since the true weights decrease.

At any chosen row, sort available extensions by increasing ratio. If the largest $\ell$ remaining bounds cannot fill a deficit, reject. Otherwise branch on the first member of a nonempty extension, forbidding previously tried members until return to the parent. Every extension has exactly one first member in this order, even if a different row will be chosen next. Also reject suffixes too short for the required size. The cycle search favors minimum slack and the single-vertex search favors maximum deficit. All row sums fit signed 32-bit arithmetic.

For each sign direction maintain sets $A,V$ of residues represented at least once and exactly once, initially both $\{0\}$. On adding $a$ use

$$
 A'=A\cup(A+a),\qquad
 V'=(V\setminus(A+a))\cup((V+a)\setminus A).
$$

These are the two disjoint choices for membership of the new term, implemented by cyclic bit shifts. A strict prefix needs uniqueness in the relevant direction. Once lost it cannot return. If $A$ is full the next step destroys uniqueness. For F this prevents any further extension. For B at least sixteen elements are required here, so a full $A$ at size at most fourteen prevents completion. Test a possible final list before pruning longer extensions. Count all subset sums at the final test using unsigned 32-bit counters, with at most $2^{18}$ subsets.

## Search records

$$
\begin{array}{l|r|r|r|r|r|r}
\text{start}&\text{roots}&\text{visits}&\text{leaves}&\text{cycles}&F&B\\\hline
\text{cycle}&95925&473801779&2513&1&5&0\\
\text{single},\,q<1000&990&281516410&13&0&0&0\\
\text{single},\,q<1950&1940&449700631&13&0&0&0
\end{array}
$$

Leaves are visits passing the row upper bounds at a tested size. The cycles column records leaves with complete doubling cycles. The final two columns count records outside that case. The last line includes the preceding one and uses the same size cap of sixteen. Its additional 950 moduli do not test larger lists. At eight, ten and twelve the group lacks three distinct classes.

Restore all signs on the five F records, fixing one positive by overall negation. For each signing normalize at each possible first term, sort, and choose a least encoding. This gives the three displayed rows. A separate signed enumeration through modulus 41, anchored only at one, gives the same table. The checks of rotation counts and small moduli are independent of the main completion order. They do not constitute a second complete traversal of the full search.

## A phase-independent exclusion

Let $q=p^e$ with $p$ prime. For $1\le u_i<q$ coprime to $q$, and any integers $v_i$, a necessary condition for cancellation at a primitive $q$th root is

$$
 \sum_i u_i^{-1}=0\bmod p.
$$

In fact write $H_i(z)=1+\cdots+z^{u_i-1}$, including the constant term once, and reduce all $v_i$ to $[0,q)$. Multiply $\sum_i z^{v_i}/(1-z^{u_i})$ by $(1-z)\prod_iH_i(z)$. If the sum vanishes at a primitive root the integral polynomial $\sum_i z^{v_i}\prod_{j\ne i}H_j(z)$ is divisible by the cyclotomic polynomial $\Phi_q$. Evaluate at one, use $\Phi_{p^e}(1)=p$ and divide modulo $p$ by the product of the $u_i$. This proves the condition. Its truth is invariant under common unit scaling. All three rows of the table violate it, so no shifts can realize any of them.

## Reproducing the search

Use Node.js in the code directory. The code guide identifies the expected outputs and input tables. Leave the supplied tables intact when comparing regenerated results.

```
node 170-gap.cjs
node 170-limit.cjs
node 170-cycles.cjs
node 170-base.cjs
node 170-orbits.cjs
node 170-tiny.cjs
node 169-count.cjs
node 170-count.cjs
node 170-review.cjs
```

The default single-vertex command covers $[7,1950)$. Supply arguments **7 205** and **205 1000** in two calls to reproduce the shorter input tables separately. The review program checks their concatenation, the rotation counts, the surviving signatures and the small enumeration. Its counts for this branch cover the first 990 rows only. The full run has also been repeated and its prefix compared with those tables. The counting programs supply the review's auxiliary checks of binary rotations.
