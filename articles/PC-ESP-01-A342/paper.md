# Weighted row inequalities for finite searches with seventeen to twenty terms

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A342

**Result.** A weighted inequality using common remaining positions excludes the missing-pair branch at seventeen and eighteen terms below modulus 1950, and all systems without a complete doubling cycle at nineteen and twenty terms, under the signing hypotheses specified below. This calculation supplies the additional cases of [companion note PC-ESP-01-A341](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A341/paper.md). The smaller and complementary ranges are treated in [companion note PC-ESP-01-A339](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A339/paper.md).

## Row notation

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

## Scope of the larger searches

Use $q$ for the row modulus. In this part F again requires signs on the classes with no nonempty zero sum. For B we allow signs on the inverse classes with no nonempty proper zero sum, even allowing the full sum to be nonzero at a prime modulus. This relaxation can only enlarge the candidate set. We prove the following two exclusions under the row inequalities.

- With seventeen or eighteen terms, no list passing F or B can have a vertex missing both two and three at $35\le q<1950$.
- With nineteen or twenty terms, no list passing F or B can lack a complete doubling cycle.

The separate large-modulus and cycle calculations for seventeen and eighteen use the prime condition on B. They are needed for a statement about all maximal covering groups at those sizes.

If a vertex lacks both successors, scale it to one and exclude two and three. If there are no directed cycles this is always possible. Otherwise, in the absence of a complete doubling cycle, take a shortest cycle on the two labels by anchoring a vertex at one. Normalization neither creates nor removes the signing property. All searches may include extra cycles in completions.

## A joint test for several rows

Let $R$ be the current list, $\ell$ the number of unused places, $M=10^7$, $U_{iy}$ an integer upper bound for the scaled contribution of $y$ to row $i$, and

$$
 s_i=M-\sum_{y\in R,\ y\ne i}U_{iy},\qquad d_i=\max(0,s_i).
$$

A completion $Z$ must have $\sum_{y\in Z}\min(d_i,U_{iy})\ge d_i$. One term reaching the deficit suffices, and otherwise truncation changes nothing. For any nonnegative integers $\lambda_i$ this gives the necessary inequality

$$
 \sum_i\lambda_i d_i\le
 \operatorname{Top}_{\ell}\left(
     \sum_i\lambda_i\min(d_i,U_{iy}): y\text{ available}\right),
$$

where the operator sums the largest $\ell$ scores, padding with zeros. The same places must suffice for every row. A larger upper bound obtained by omitting any truncations is safe.

If $U_{iy}\le T_i+E_{iy}$ with nonnegative terms, subtract $\ell T_i$ from $s_i$ before taking its positive part and apply the same test to $E_{iy}$. Only excesses over the baseline need be stored. The implementations try up to four multiplier vectors, starting from scaled deficits and updating using the shortfalls after taking the current best set. Rounding these heuristic multipliers never decides feasibility by itself. Every rejection uses a strict integer comparison. In the dense implementation the initial coefficients are $\lfloor d_i/10000\rfloor$ and subsequent ones are at most 5000. For deficits at least 5001000 it can omit truncation. With at most twenty rows and twenty places and individual bounds below $2M$, the weighted totals stay below $4\cdot10^{13}$, within signed 64-bit and exact JavaScript integer range.

## Row bounds and extension order

The sparse search rounds up $3q^2/[r(3q^2-5r^2)]$ at scale $M$ and retains prefix minima. It uses the first 64 nonidentity unit distances or all if fewer, with the first omitted bound as baseline and zero if none are omitted. Products involving $q^2M$ use 64-bit arithmetic for $q<165000$. The dense search uses the following majorant.

For fixed $q$ a sharper bound used in the search is

$$
 w_q(r)\le\frac1{r(1-z/6+z^2/130)},\qquad z=10r^2/q^2.
$$

With $t=\pi r/q$, the alternating series bounds $\sin t/t$ below by $1-t^2/6+t^4(1/120-t^2/5040)$. The last coefficient is at least $1/130$ for $t^2\le z\le5/2$. The polynomial $1-u/6+u^2/130$ is decreasing there. Use $\sin(\pi/q)\le\pi/q$. Round the rational bound up at scale $10^7$ with integer division and take prefix minima in order of increasing ratio. This is safe since the true weights decrease.

Choose a row of maximum deficit and order the available points by increasing ratio in this row. This permutes the available units up to sign. Branch on the first new point in this order, marking it unavailable to later siblings and restoring those marks on return to the parent. Every nonempty completion has one first point at this node. A sliding window of at most $\ell$ available bounds suffices to test all suffixes. Stop when the current best window fails to fill the deficit, or too few points remain to reach minimum size. At a qualifying size record a list whose row bounds pass before trying to extend it. This is important when searching two adjacent sizes together.

## Exact multiplicities

For representatives $c_i$ of the direct or inverse classes and negative positions $N$, put $\sigma(I)=\sum_{i\in I}c_i\bmod q$. A signed subset $J$ sums to $\sigma(J\triangle N)-\sigma(N)$. Thus a unique representation of some residue suffices in the corresponding direction. B also allows exactly two representations of $s$ when $2s=\sigma(X)$, since these representations are complementary. Every strict prefix in the relevant direction must still have a unique residue.

Use $H,V$ for the missing residues and those represented once. Adding $a$ updates these sets by

$$
 H'=H\cap(H+a),\qquad V'=(V\cap(H+a))\cup(H\cap(V+a)).
$$

Uniqueness cannot return after it is lost. Once $H$ is empty the next update destroys uniqueness. Before saturation each additional unit increases the number of attained residues by at least one, since a proper nonempty set cannot be invariant under translation by a generator. If another $b=\max(1,n_{\min}-|R|)$ places are needed to extend, F consequently needs at least $b$ missing residues and B needs at least $b-1$. Reject only if both directions fail. The dense program implements cyclic shifts with 64-bit blocks, copying initial bits across the end and masking padding. The sparse version stores sets of residues with at least one and at least two representations as arbitrary precision integers. It skips prefix tests beyond modulus 3500, which only enlarges the search.

At a final record count subsets exactly by $P_0(0)=1$ and zero elsewhere, with

$$
 P_{j+1}(r)=P_j(r)+P_j((r-c_{j+1})\bmod q).
$$

The total $2^j$ is at most $2^{20}$, so unsigned 32-bit counts suffice. A second algorithm evaluates $\prod_i(1+t^{c_i})$ at $t=2^{24}$ modulo $t^q-1$. Folding exponents collects classes. Every digit is at most $2^{20}$, so neither carrying nor an all-maximal-digit ambiguity is possible. Reading the three-byte digits gives the same test by a different computation.

## Excluding a missing pair at large moduli

At $q\ge D=3500$ for size at most twenty, suppose one is present and two and three absent. Only select representatives below $D/2$. In row $x$, an already chosen multiple $y=jx$ contributes at most $1/j+3j/D^2$. Otherwise $rx=mq\pm y$ with $m\ge1$ divisible by $g=\gcd(x,y)$ since $x$ is a unit. Use

$$
 \min\left(\tfrac12+6/D^2,\ x/(gD-y)+3/(2D)\right).
$$

For a new point use $C=3/(2D)$ and $L_x=2x/D+C$ except for an ordinary multiple $jx<D/2$, whose contribution is bounded by $1/j+C$. Indeed in all other cases $rx\ge D/2$. A deficit $s>\ell L_x$ in unscaled units forces a new multiple when $\ell>0$. Some contribution must reach $s/\ell$, so the least new multiplier satisfies $j(s-\ell C)\le\ell$. Branch on this multiplier with the same earlier-choice exclusions. The inequality forces $jx<D/2$. Sum the first $\ell$ available bounds $\max(L_x,1/j+C)$ in increasing multiplier order to test capacity. Taking $\max(L_x,1/65+C)$ as baseline allows the joint inequality to examine only $2\le j\le64$.

All positive bounds are rounded up separately at scale $M$, including $C$. A positive deficit with zero places is impossible. A node with no forced multiple and no contradiction would stop the calculation as unresolved. The search visits 4724158 nodes and uses 2929383 joint rejections. Its largest selected representative is 1344 and no node is unresolved. Each stack of sibling marks has capacity $D$ with a checked limit.

## Fixed moduli with a missing pair

The table records the full interval, the number of moduli with enough units up to sign, visits, joint rejections and hits. The first two rows cover the same moduli by different implementations. The dense versions share their main code.

$$
\begin{array}{l|r|r|r|r|r}
\text{method}&q&\text{eligible}&\text{visits}&\text{cuts}&\text{hits}\\\hline
\text{dense}&35\text{ to }1949&1885&49742000&6436225&0\\
\text{sparse}&35\text{ to }1949&1885&177510646&14638898&0\\
\text{dense}&39\text{ to }3499&3427&198561265&32538021&0
\end{array}
$$

The interval lengths are 1915 for sizes seventeen and eighteen and 3461 for sizes nineteen and twenty. The lower endpoints follow from $\varphi(q)\ge2n$.

## Cycles at nineteen and twenty terms

The growth argument below bounds $q$ by $(4H_{19}+15)4^6<126976$ whenever a doubling successor is absent and $n\le20$. A system with no complete doubling cycle must have a missing successor. We use the larger search interval $39\le q<165000$.

On a shortest cycle with $k$ labels including $b\ge1$ threes, $q$ divides $2^{k-b}3^b\pm1$. Generate binary words up to rotation and test divisors of these two integers. Starting at one, multiply by the labels and take least absolute representatives. A repeated point before closure or an additional edge within the cycle contradicts shortest length. The two labels have different endpoints and neither gives a loop. A label on the cycle is a unit by the product condition. Distinct rotations differ only in starting point and scaling. Complete each existing row separately with its best unused unit ratios and upper bounds $1/r+3/(2q)$. A second generator uses a necklace recursion, tests divisibility by modulus and removes matching ordered records individually.

For the joint filter use $h=\min(72,\lfloor(q-1)/2\rfloor)$ and baseline $1/(h+1)+3/(2q)$, then continue by the sparse search. The successive record counts are

$$
\begin{array}{l|r}
\text{rotation classes of lengths two through twenty}&111300\\
\text{word and modulus pairs after capacity and divisibility}&1048117\\
\text{simple cycles without shortcuts}&759363\\
\text{single-row bounds, 902 moduli}&260725\\
\text{joint bounds, 540 moduli}&63973\\
\text{completion visits}&2218612\\
\text{terminal records, 17 moduli}&4886\\
\text{size nineteen and size twenty}&4003,\ 883\\
\text{passing either subset test}&0
\end{array}
$$

The records need not be distinct. The largest terminal modulus is 391. The separate integer evaluation checks 1227322 residue counts across both directions and also finds no survivor. This completes the two exclusions.

## Checks on the implementation

The dense diagnostic compares 31968 states and 17201616 residue counts, including word boundaries. At 11944 sampled joint rejections it recomputes and sorts all eligible truncated scores. A comparison on twelve fixed moduli gives 110744693 visits without the joint test and 5385365 with it. This is a sample comparison. No second complete implementation for every step at nineteen and twenty is claimed.

## Reproduction of the weighted searches

Use a clean copy of the code directory. The Node programs read the bundled tables. The two generators of large lists write ordered JSON Lines on standard output and a separate JSON summary on standard error. Compare these streams separately with the two corresponding files in the code guide. Output redirection is optional. The following commands use PowerShell 7 for redirection.

```
node 171-words.cjs > words.out 2> words.summary
node 171-wordcheck.cjs
node 171-thin.cjs > seeds.out 2> seeds.summary
python -B reconstruct.py --list
python -B reconstruct.py --all
node 171-end.cjs 171-cycles.jsonl 171-rerun.jsonl
python -B independent-subsets.py
node 171-count.cjs
node 171-sharp.cjs
python -B chain-constants.py
node 171-review.cjs
```

The reconstruction script verifies source hashes, stages inputs separately, runs the eight PowerShell and C# tasks and compares ordered parsed records. The cycle task reads the stored filtered lists. Compare the newly generated streams with those inputs before relying on the final counts. The review script checks interval coverage, capacities, rotation counts, inclusion of the filtered lists, terminal prefixes, sizes and totals. It reruns the final subset test and two auxiliary checks on rotations and the growth example. Its use of saved logs does not itself regenerate the searches.

## Appendix on the modulus bound

For completeness we include the upper bound for any system with one missing doubling successor from [companion note PC-ESP-01-A340](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A340/paper.md). Restore the row notation with modulus $q$. The constant 42 is useful beyond the finite cutoff.

## Contributions from earlier points

Normalize a point without a successor to one. The sorted representatives satisfy $1=x_1<x_2<\cdots<x_n<q/2$ and $x_i\ge i+1$ for $i\ge2$. Write $r=|y/x|_q$ in row $x$ and put $rx=mq\pm y$ with $m\ge0$. After multiplication by $q/x$ the row contributions are at most

$$
 q/(rx)+3/(2x).
$$

The first term is at most $q/y$, with equality for ordinary divisibility $x\mid y$. Otherwise $m\ge1$ and it is less than two.

Let $D$ be the maximum number of points in an interval $[u,2u)$ with $u>0$. The sum of the first terms from all $y<x$ is at most

$$
 B=\min\{2H_{n-1},\,11+40D/127\},\qquad H_t=\sum_{j=1}^t1/j .
$$

Indeed, for each $m\ge1$ there is at most one $r$ on either side of $mq/x$ within distance strictly less than one, and each determines $y$. The bounds are $1/(m-1/2)$ and $1/m$. Merging these lists gives $2/j$ for $j\ge1$.

For the second estimate use $2H_{126}<11$ at $m<64$. In $K\le m<2K$ with $K=2^j$, $j\ge6$, at most $(j+2)D$ earlier points lie in $[x/(4K),x)$. For two of the remaining pairs $(m_1,y_1),(m_2,y_2)$ elimination of $q$ shows that $x$ divides one of $m_1y_2\pm m_2y_1$. The sum of the magnitudes is strictly below $x$, forcing $m_1y_2=m_2y_1$. All these smaller points are proportional to their multipliers and therefore lie within a factor strictly less than two. This adds at most $D$ points. Each term in the block is bounded by $(128/127)2^{-j}$. Summation uses

$$
 (128/127)\sum_{j\ge6}(j+3)2^{-j}=40/127 .
$$

**Refinement for small density.** When $D\le9$ we can also take the minimum with $27/2$. For $j=6,7$ the block starts with index $a_j+1$ in the list $2/i$, where $a_j=2^{j+1}-2$. Use its first $(j+3)D$ terms as an upper bound. For $j\ge8$ the multiplier $128/127$ can be replaced by $512/511$. The resulting bound is at most

$$
 2H_{126}+2\sum_{j=6}^7(H_{a_j+9(j+3)}-H_{a_j})
              +\frac{512}{511}\frac{24}{256}\,9 < 13.276.
$$

Here and below $B$ incorporates this refinement when applicable.

## An estimate skipping the nearest point

Put $a_i=q/x_i$, $v_i=a_i+3/2$, $E=B+15/2$ and $T_i=E+\sum_{j=i}^n v_j$, extending the empty sum through $i=n+2$. Row one gives $q\le\sum_{j=2}^nv_j<T_2$. We prove by forward induction

$$
 a_i\le T_{i+2}-2\qquad(2\le i\le n).
$$

If $i=n$ or $x_i\nmid x_{i+1}$, row $i$ gives at most $B+2$ from the earlier main terms and the possible next one. Their errors total at most $3i/(2x_i)\le3/2$. Use $v_j$ for all remaining terms.

Now let $x=x_i$ divide $y=x_{i+1}$, so $y\ge2x$. For $i=2$ the first row gives $3a_2\le q\le a_2+a_3+3+\sum_{j\ge4}v_j$ and $a_3\le a_2$, proving the estimate. For $i\ge3$ with $x\ge2x_{i-1}$, induction gives

$$
 2a_i\le a_{i-1}\le T_{i+1}-2=a_{i+1}+T_{i+2}-1/2 .
$$

Here $a_i-a_{i+1}\ge a_i/2>2$ since $y<q/2$. Otherwise write $b=x_{i-1}$, so $b<x<2b$, and use row $b$. If $b\nmid y$, the main terms of $x,y$ total less than four. If $b\mid y$, then $y/b$ and $y/x$ are distinct integers and $q/b-q/y\ge q/x$. Subtract the main term $q/y$ from both sides. In either case $a_i$ is bounded by $B+4+3/2+\sum_{j\ge i+2}v_j=T_{i+2}-2$, since $3i/(2b)\le3/2$.

## Three consecutive representatives

For $2\le i\le n-2$ write $(x,y,z)=(x_i,x_{i+1},x_{i+2})$. We obtain

$$
\begin{array}{l|l}
 x\mid y&T_i\le(5/2)T_{i+2}\\
 x\nmid y,\ x\nmid z&T_i\le T_{i+1}+T_{i+3}\\
 x\nmid y,\ z=rx,\ r\in\mathbb Z,\ r\ge3&T_i\le4T_{i+3}\\
 x\nmid y,\ z=2x&T_i\le2T_{i+3}+3T_{i+4}.
\end{array}
$$

In the first case $a_{i+1}\le a_i/2$ and the preceding estimate gives $v_i+v_{i+1}\le(3/2)(T_{i+2}-2)+3$. In the second case use row $x$ and bound the earlier terms and the next two by $B+4$ with error at most $3(i+1)/(2x)\le3/2$. Thus $a_i\le T_{i+3}-2$.

In the third case keep the term $a_{i+2}$ in the same row. This gives $a_i\le T_{i+3}-2+a_{i+2}$, with $a_{i+2}\le a_i/3$. Hence $a_i+a_{i+2}\le2(T_{i+3}-2)$ and $a_{i+1}\le T_{i+3}-2$. Add back $9/2$ for the three errors. In the fourth case $a_i=2a_{i+2}$. Apply the previous estimate at $i+1,i+2$ to get

$$
 T_i\le T_{i+3}+3(T_{i+4}-2)+T_{i+3}-2+9/2 .
$$

Write $\rho=4^{1/3}$. We have $T_n\le2E$ and $T_{n-1}\le3E$ when the latter index is at least two. At $i=n-2\ge2$ the four bounds give at most $5E,4E,4E,5E$ respectively. Using $5/2<\rho^2$, $\rho^2+1<4$, $\rho^3=4$ and $2\rho+3<\rho^4$, backward induction gives

$$
 T_i\le2E\rho^{n-i}\quad(2\le i\le n+1).
$$

This includes $T_{n+1}=E$ and needs only the terminal estimates at $n=3$. In particular $q<(4H_{n-1}+15)\rho^{n-2}$. For $D\le9$ the refinement gives $2E\le42$.

## Dense intervals

If $D\ge10$ take a maximizing interval with points indexed by $s$ through $s+D-1$. Necessarily $s\ge2$. Every $v_i$ in it is at most twice the last, which is below $T_{s+D}$ by the estimate skipping the nearest point. Thus

$$
 T_s\le(1+2D)T_{s+D}\le2E(1+2D)\rho^{n-s-D}.
$$

At $i=s,\ldots,s+3$ this gives $T_i\le2E(1+2D)\rho^{3-D}\rho^{n-i}$. The recurrences reach at most four indices ahead, so the same bound propagates to $i=2$. Finally

$$
 (18.5+40D/127)(1+2D)\rho^{3-D}<21.
$$

At ten use $\rho^7=16\rho>24$. Thereafter the ratio of consecutive products of the first two factors is at most $(11/10)(23/21)<3/2<\rho$. This proves $q<42\rho^{n-2}$.
