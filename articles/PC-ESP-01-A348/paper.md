# Four approximate reciprocal sine configurations under a numerator sum bound

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A348

**Theorem.** For fixed $\epsilon>0$ take an integer $W>2\log2/\epsilon$ and $0\le\eta\le3^{-W}/64$. Suppose $n$ is sufficiently large, $q\ge e^{\epsilon n}$ and the $p_i$ are distinct positive integers coprime to $q$ with sum at most $q$. Assume

$$
 \sum_{i\ne k}\frac{\sin(\pi/q)}{|\sin(\pi p_k p_i^{-1}/q)|}\ge1-\eta
 \quad\text{for each }k .
$$

With $D_n=\{2^j:0\le j\le n-2\}$ the possibilities are $D_n\cup\{b\}$ in the following table, subject to the given modulus and row cutoffs.

$$
\begin{array}{r|r|r|r}
 q&b&\text{sum}&\text{off-diagonal row}\\\hline
 2^n-1&2^{n-1}&q&1\\
 2^n-1&2^{n-1}-1&q-1&1\\
 2^n+1&2^{n-1}&q-2&2\cos(\pi/q)-1\\
 2^n+1&2^{n-1}+1&q-1&2\cos(\pi/q)-1
\end{array}
$$

[Graham and O'Bryant, Conjecture 5.2](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=20) imposes an upper bound on the numerator sum and suggests an ordinary residue set. The [public trureturing counterexample](https://www.trureturing.org/research/graham-obryant-inverse-sine-conjecture52-refutation/) replaces the largest power by its negative residue. Its family and the telescoping check are prior work. The question here is which other choices can occur. The sign issue concerns a necessary row test. A counterexample to that test's proposed conclusion does not supply a Beatty covering.

The proof includes the upper bound of [companion note PC-ESP-01-A345](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A345/paper.md). It gives an asymptotic route independent of the finite classification in [companion note PC-ESP-01-A349](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A349/paper.md).

## The extremal problem

Represent the units modulo $q$ up to sign by their least positive absolute residues $|u|_q$. For $n\ge3$ take $n$ distinct classes $X$, so $q\ge2n+1$. Set

$$
 r_{xy}=|yx^{-1}|_q,\qquad w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\qquad
 S_x=\sum_{y\ne x}w_q(r_{xy}).
$$

For $0\le\eta<1$ let $N_\eta(n)$ be the maximum modulus with $S_x\ge1-\eta$ in every row and no complete doubling cycle in $X$. Set the maximum to zero if empty. A complete cycle consists of all successive doubles of a unit class through its first return. No such cycle exists at even modulus. Other cycles are allowed. The question is motivated by [Graham and O'Bryant's reciprocal sine inequalities](https://arxiv.org/pdf/math/0407306#page=22), with no bound here on the sum of representatives.

Finiteness follows from $w_q(r)\le\pi/(2r)$ by concavity of sine. Each row admits a ratio at most $\pi(n-1)/(2(1-\eta))$. Choosing one edge per vertex gives a directed cycle. The product of its labels exceeds one and is $\pm1$ modulo $q$, bounding $q$ in terms of $n,\eta$ only. We use natural logarithms except where a base is indicated.

## An orbit exhausts the sum budget

Put $X=\{|p_i^{-1}|_q\}$. There is no complementary pair because $n\ge3$ and the total is at most $q$. Hence the unit classes are distinct. The inequalities in the statement are exactly the row inequalities on $X$. Under the exponential modulus assumption, absence of a complete doubling cycle for unbounded $n$ would contradict the upper bound below, since $2/W<\epsilon/\log2$. Inversion reverses the cycle, so some complete doubling cycle occurs among the numerator classes.

The modulus is odd. Let this cycle have length $s\ge3$, with positive least absolute representatives of sum $S\le q$. Under doubling a point $r$ goes to $2r$ if $r<q/4$ and to $q-2r$ otherwise. Start a new segment just after each occurrence of the second operation. There is at least one. With $h$ cyclic segments, first terms $c_j$ and lengths $\ell_j$, one has

$$
 2^{\ell_j}c_j+c_{j+1}=q,\qquad S=hq-2\sum_jc_j,\qquad 3\sum_jc_j\le hq .
$$

Indeed each segment sums to $(2^{\ell_j}-1)c_j$. Thus $S\ge hq/3$ and $h\le3$. At three, equality would force all lengths to be one. Iteration of $c_{j+1}-q/3=-2(c_j-q/3)$ would make all the $c_j$ equal, impossible.

For $h=1$, $(2^s+1)c_1=q$ forces $c_1=1$ by coprimality. Thus $q=2^s+1$ and the representatives sum to $q-2$. Any extra numerator must be at most two, yet both these classes are taken. For $h=2$ put $A=2^{\ell_1}$ and $B=2^{\ell_2}$. Then $c_1=(B-1)q/(AB-1)$ and $c_2=(A-1)q/(AB-1)$. The budget gives $(A-2)(B-2)\le1$, so one power is two. A segment starts at $q/(2^s-1)$, which must be one. These representatives sum to $q-1$ and include one. Again there is no room for an extra numerator. Thus $s=n$.

Changing a representative $r$ to $q-r$ costs $q-2r$ in the sum. In either case only the largest representative can change, at cost one. All four sets consist of distinct units and satisfy the sum restriction. Each row has ratios equal up to sign to the powers $2^j$, $1\le j<n$, so for $t=\pi/q$ telescoping the identity $\csc v=\cot(v/2)-\cot v$ yields

$$
 S_x=\cos t-\sin t\cot(2^{n-1}t)
 =\begin{cases}1&q=2^n-1,\\2\cos t-1&q=2^n+1.\end{cases}
$$

In particular the plus modulus is admitted exactly when $\eta\ge2-2\cos(\pi/q)$, provided the lower bound on $q$ holds.

## Finite checks

Use these commands in the code directory.

```
node 172-orbits.cjs
node 172-places.cjs
python -B block-rows.py
```

At odd moduli from seven through 4096 the first program visits 11294 orbits with 1699473 vertices. Just nineteen orbits meet the representative sum budget, yielding 38 positive lifts. Separately, through modulus 100, it enumerates 11509695 positive unit sets under the sum bound and tests the exact threshold one using the following estimate.

For fixed $q$ a sharper bound used in the search is

$$
 w_q(r)\le\frac1{r(1-z/6+z^2/130)},\qquad z=10r^2/q^2.
$$

With $t=\pi r/q$, the alternating series bounds $\sin t/t$ below by $1-t^2/6+t^4(1/120-t^2/5040)$. The last coefficient is at least $1/130$ for $t^2\le z\le5/2$. The polynomial $1-u/6+u^2/130$ is decreasing there. Use $\sin(\pi/q)\le\pi/q$. Round the rational bound up at scale $10^{13}$ with integer division for each ratio. This is safe since the true weights decrease.

Eight sets pass the upper test and all attain equality by the preceding exact formula. The second program tests local height inequalities. The third checks gap estimates and a related construction in the unrestricted row problem. These checks do not locate the asymptotic threshold.

## Proof of the upper bound used above

## Keeping a connected set of rows

**Upper bound.** For each fixed positive integer $W$ and $0\le\eta\le3^{-W}/64$ we prove

$$
 \limsup_{n\to\infty}\frac{\log_2\max(1,N_\eta(n))}{n}\le\frac2W .
$$

Set $\tau=3^{-W}/256$, so $\eta\le4\tau$. It suffices to consider any sequence with $q\to\infty$ and $n\le C\log q$ for fixed $C>0$, as a violation would supply one. The bound

$$
 w_q(r)\le\frac{3q^2}{r(3q^2-5r^2)}\le\frac1r+\frac{3r}{q^2}\le\frac1r+\frac3{2q}
$$

follows from $\sin u\ge u-u^3/6$, $\pi^2<10$ and $(1+3z)(1-5z/3)\ge1$ on $[0,1/4]$. Thus each reciprocal sum is at least $1-5\tau$ eventually. Keep the directed edge $x\to y$ with label $r_{xy}$ exactly when

$$
 \sum_{z\ne x:\ r_{xz}\ge r_{xy}}1/r_{xz}\ge\tau .
$$

The deleted tail has sum below $\tau$. Each retained sum is at least $1-6\tau$ and every retained label is at most $(n-1)/\tau$. Any label with reciprocal at least $\tau$ is retained. Choose a strongly connected component $V$ with no outgoing edges to other components. It contains a cycle, and its rows retain this same lower bound.

## Short products representing vertices

On all of $X$ give each ordered pair a separate edge usable in either direction with cost $(\log r_{xy})^2$. Multiply by the label in the forward direction and divide in reverse. Both orientations of each ordered pair are available regardless of the preceding deletion. From $o\in V$ let $f(x)$ be the least cost of reaching $x$. Then $|f(z)-f(x)|\le(\log r_{xz})^2$.

For a retained edge $x\to y$ and any $t$ between $f(x)$ and $f(y)$, every $z$ in the defining tail has $|t-f(z)|\le2(\log r_{xz})^2$. Along a retained path from $o$ to $v\in V$, the intervals between successive values cover $[0,f(v)]$. Thus throughout this interval

$$
 \sum_{z\in X}\exp(-\sqrt{|t-f(z)|/2})\ge\tau .
$$

Each summand has integral eight on the whole line, by the substitution $u=\sqrt{|t-f(z)|/2}$. Integration gives $f(v)\le8n/\tau$. No disjointness of the tails is required.

Choose a shortest path in the cost graph to represent $x\in V$ by a positive rational $a_x\equiv\pm x/o\bmod q$. Write $B(z)=\sum_p |v_p(z)|(\log p)^2$. This function is subadditive on products, invariant under inversion and bounded by $(\log r)^2$ for an integer $r>0$. Hence $B(a_x)\le f(x)$. Each retained edge of $V$ supplies

$$
 b_e=a_xr_{xy}/a_y\equiv\pm1\pmod q,\qquad
 B(b_e)\le16n/\tau+(\log((n-1)/\tau))^2=O_{C,W}(\log q).
$$

All numerator and denominator factors are coprime to $q$. By the weighted height lemma proved below, all pairs $b_e,b_{e'}$ are multiplicatively dependent for sufficiently large $q$. The threshold is uniform over the pairs because the height constant is uniform.

## The common integer base

The product of the $b_e$ along a directed cycle equals the product of its labels and exceeds one. Thus the prime-exponent vectors lie on a common rational line and generate a nonzero cyclic group. Indeed take a primitive integral vector on the line and multiply by the gcd of the integer coordinates along that vector. Choose the corresponding positive rational generator $P>1$. A positive power is a cycle product and therefore an integer, so $P$ is an integer. Being a product of signed integer powers of the $b_e$, it satisfies $P\equiv\pm1\bmod q$ and $P\ge q-1$. Every retained edge of $V$ belongs to a directed cycle. Its label has no prime divisor outside those of $P$.

Take the largest prime $p\mid P$ and maximize over $x\in V$ the quantity

$$
 F(a_x),\qquad F(z)=\log z-\frac{\log P}{v_p(P)}v_p(z).
$$

For every retained outgoing label $r$ at this vertex, $F(r)=F(a_y)-F(a_x)\le0$. Hence $p\mid r$. If $p\ge5$ the distinct labels give a reciprocal sum at most

$$
 \frac1{p-1}\prod_{\ell<p,\ \ell\text{ prime}}(1-1/\ell)^{-1}\le3/4 .
$$

At five the expression is $3/4$, and at successive primes $p,p'$ its ratio is $p/(p'-1)\le1$. This contradicts the retained lower bound. With only the prime three the sum is at most $1/2$. With only two some row must lack a double, again giving at most $1/2$. It follows that $P=2^\alpha3^\beta$ with $\alpha,\beta\ge1$. Every retained label in $V$ is of the form $2^d3^j$, $d,j\ge0$.

## A bound on the sum of the gaps

Write $c=\log_2 3$, $L=\lceil cW\rceil+2$, and take $q>6\cdot2^L$. For $x\in V$ let $g_x$ be the least $d$ with $1\le d<L$ and retained label $2^d$, or $L$ if none exists. Call the latter vertices terminal. There is a terminal vertex, since otherwise the selected pure powers of two would give a cycle whose product cannot be a power of $P$.

Fix $x$ and abbreviate $g=g_x$. The potential labels divisible by three have total reciprocal sum $\sum_{j\ge1,d\ge0}3^{-j}2^{-d}=1$. The possible pure powers of two start no earlier than $2^g$ and sum to $2^{1-g}$ in reciprocals. Thus the total missing reciprocal mass from these two particular lists satisfies

$$
 \sum_{\substack{j\ge1,\ d\ge0\\3^j2^d\text{ absent}}}3^{-j}2^{-d}
 +\sum_{\substack{d\ge g\\2^d\text{ absent}}}2^{-d}
 \le 2^{1-g}+6\tau .
$$

Absence means that the indicated integer is not a retained label, including values beyond the range of the row. In particular at a terminal vertex all $3^j$ for $1\le j\le W$ occur, since $2^{1-L}+6\tau<3^{-W}$.

Let $u_x$ count the retained labels $3\cdot2^d$ with $0\le d<g_x$. The targets of all these labels over all vertices are distinct. Indeed a collision with $d>d'$ implies $x'=|2^{d-d'}x|_q$. This is a pure power with exponent strictly between zero and $g_x$, whose reciprocal is above $\tau$, forcing its retention. Equal exponents force equal sources. Consequently $\sum_x u_x\le |V|$.

**Accounting for two missing labels.** Multiply the missing-mass inequality by $2^g$. The budget is $2+6\tau 2^g<2+1/3$ since $2^L<8\cdot3^W$. Among the $g$ labels just counted the costs of missing terms in increasing order are $2/3,4/3,8/3,\ldots$. At most two can be missing. If two are absent, their total cost is exactly two. The remaining budget is strictly below $1/3$, so the labels

$$
 2^g,\quad 2^{g+1},\quad 3\cdot2^g
$$

are all present, with respective costs $1,1/2,1/3$. At $y=|2^gx|_q$ the second and third of those targets supply labels two and three, both automatically retained. Thus $g_y=u_y=1$.

The assignment of such $x$ to $y$ is injective. A collision with $g_x>g_{x'}$ forces a retained power $2^{g_x-g_{x'}}$ at $x$, contradicting minimality or terminal status. Equal gaps give equal sources. No image is itself a source missing two labels. In the sum of $g_x-u_x$ each value two can therefore be paired with a distinct zero. All other values are at most one. We obtain

$$
 \sum_{x\in V}g_x\le |V|+\sum_{x\in V}u_x\le2|V|.
$$

## Covering a real period

Set $T=\log_2 P$. Place vertex $x$ at every position $\log_2 a_x+kT$ for integer $k$, and draw the half-open interval $[s,s+g_x)$ from each position $s$. Following an edge of label $r$ adds $\log_2 r$ and lands on a position of its target since $b_e$ is a power of $P$.

Fix real $t$. Among terminal positions no greater than $t-cW$ take the last, say $s$. Such a maximum exists by periodicity and finiteness. The forced powers of three give $W$ initial positions $s+cj\le t$, $1\le j\le W$. Move from each position along the chosen power of two to the right endpoint of the current interval whenever the interval does not contain $t$. At a terminal position strictly beyond $s$ and at most $t$, the choice of $s$ implies that the position exceeds $t-cW$. Its interval has length $L>cW$ and contains $t$. Otherwise every step advances by at least one without passing $t$, so each walk stops. The final positions differ modulo one because the advances are integral and $c$ is irrational.

Every real point is therefore covered at least $W$ times. Integrating over one period gives

$$
 W\log_2(q-1)\le WT\le\sum_{x\in V}g_x\le2n.
$$

This proves the upper bound. For $\eta=0$ we may first take the limit in $n$ with $W$ fixed, then let $W$ tend to infinity. No uniform effective threshold in $W$ is needed.

## A weighted height lemma

For a positive rational $z$ define

$$
 B(z)=\sum_p |v_p(z)|(\log p)^2.
$$

Logs are natural. The function is subadditive under multiplication, invariant under inversion and at most $(\log r)^2$ on positive integers $r$.

**Lemma.** For fixed $K>0$ and sufficiently large $q$, let $u,v$ be positive rationals with numerators and denominators coprime to $q$. If $u\equiv v\equiv1\bmod q$ and $B(u)+B(v)\le K\log q$, then $u^a v^b=1$ for some integers $a,b$ not both zero. Each congruence may independently have sign minus, by applying the lemma to the squares with $2K$.

This is an application of the Subspace Theorem. Related general results on greatest common divisors appear in [Corvaja and Zannier](https://arxiv.org/abs/math/0311030) and in [Xiao on almost units](https://arxiv.org/abs/2110.01751). We give the reduction with the exceptional sets included. We do not claim a new form of the underlying theorem.

## Normalizations

Use the usual absolute value and $|p|_p=p^{-1}$. Write $\|Y\|_w=\max_i|Y_i|_w$, $h(Y)=\sum_w\log\|Y\|_w$ and $h(z)=h(1,z)$ for scalars. For fixed finite $S$ containing infinity and $m\ge2$ independent rational forms $L_{w,i}$ in $m$ variables at each $w\in S$, put

$$
 \mathcal D(Y)=\sum_{w\in S}
 \left(m\log\|Y\|_w-\sum_{i=1}^m\log|L_{w,i}(Y)|_w\right).
$$

By the [Subspace Theorem as stated by Xiao, Theorem 2.1](https://arxiv.org/pdf/2110.01751#page=8), with projective dimension $m-1$, the condition $\mathcal D(Y)\ge(m+\epsilon)h(Y)$ for fixed $\epsilon>0$ puts the nonzero rational vectors in finitely many proper rational subspaces. For the finite-place version compare [Schlickewei's theorem in Evertse's notes](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1). Scale to primitive integral coordinates, so the norms at finite places are one. Use a smaller positive exponent to accommodate a strict inequality, treating bounded projective height separately. A vanishing form itself supplies a hyperplane. Finitely many choices of bases can be handled by taking a union.

Suppose there is a sequence of multiplicatively independent counterexamples with $q\to\infty$. Take $S$ to include all primes up to $R$. Write

$$
 H=h(u)+h(v),\quad E=\sum_{p\notin S}(|v_p(u)|+|v_p(v)|)\log p,\quad A=K/\log2.
$$

Then $H\le A\log q$ and $E\le K\log q/\log R$. Thus we can fix $S$ before passing to the limit so that $E$ is any prescribed small fraction of $\log q$.

## Obtaining a polynomial relation

Fix $d\ge2$ and list $z_j=u^i v^k$ for $0\le i,k\le d$ with $z_0=1$, $m=(d+1)^2-1$. All values are distinct. For $Y=(z_j-1)_{j=1}^m$ we have $h(Y)\le dH+\log2$ by bounding each monomial locally, paying a factor two for subtraction at infinity. Factor $q=q_S q_o$ according as its prime powers are in $S$ or outside. For $p\mid q$ every difference of the monomials has absolute value at most $|q|_p$. Estimating outside $S$ gives

$$
 \sum_{w\in S}\log\|Y\|_w\ge h(Y)+\log q_o-dE .
$$

At each $w\in S$ choose $\ell$ minimizing $|z_\ell|_w$ and take the $m$ forms $z_j-z_\ell$ for $j\ne\ell$. They are an invertible change from differences based at zero. The absolute value of each is bounded by $|z_j|_w$ at finite places and $2|z_j|_w$ at infinity. At $p\mid q_S$ we gain the extra factor $|q|_p$ since all monomials are units there. Consequently

$$
 \sum_{w\in S}\sum_{j\ne\ell(w)}\log|z_j-z_{\ell(w)}|_w
 \le -m\log q_S +m\log2+(m+1)dE+dH.
$$

Indeed the product formula bounds the sum of the logs of all monomials on $S$ by $(m+1)dE$. Omitting the smallest at each place costs at most $dH$ by summing the positive parts of the logs of $1/u$ and $1/v$. Hence

$$
 \mathcal D(Y)\ge m h(Y)+m\log q-dH-(2m+1)dE-m\log2 .
$$

This uses both factors of $q$. Choose $d$ so large that $dA\le m/4$, then choose $R$ so large that $(2m+1)dK/\log R\le m/4$. For large $q$ the excess over $mh(Y)$ is at least $(m/3)\log q$. The height bound permits a fixed positive $\epsilon$. On an infinite subsequence there is therefore a fixed nonzero rational relation on the differences, hence a fixed nonzero polynomial relation on $u,v$.

## Eliminating the exceptional relation

Among all such relations valid on an infinite subsequence choose one with as few monomials as possible. Combine equal powers and write $\sum_{i=1}^k t_i=0$ with $t_i=c_i u^{a_i}v^{b_i}$ and $c_i\in\mathbb Q^\times$. For $k=2$ a ratio of distinct monomials is constant and congruent to one modulo unbounded $q$. The difference of its reduced numerator and denominator must vanish, contradicting independence.

Otherwise take $D\ge1$ bounding all exponents and put $T=(t_1,\ldots,t_k)$, $Y'=(t_1,\ldots,t_{k-1})$, $m'=k-1$. We have

$$
 \log q-O(1)\le h(T),\qquad h(Y')\le h(T)\le DH+O(1).
$$

For the lower bound the ratio of two distinct monomials is unequal to one yet congruent to it. Its reduced numerator and denominator differ by at least $q$. Fixed coefficients change this height by a bounded amount, and the height of a coordinate ratio is bounded by the vector height.

Enlarge $S$ to include all primes of the $c_i$ and ensure $2kDE\le(\log q)/4$. At each place omit a term of maximum absolute value. The remaining $m'$ terms are independent forms on $Y'$ because $t_k=-\sum_{i<k}t_i$. The product formula and the bounds outside $S$ give

$$
\begin{aligned}
 \sum_{w\in S}\sum_i\log|t_i|_w&\le kDE,\\
 \sum_{w\in S}\log\|T\|_w&\ge h(T)-DE,\\
 \sum_{w\in S}\log\|Y'\|_w&\ge h(Y')-DE.
\end{aligned}
$$

Subtract the second sum from the first to estimate the forms. Thus $\mathcal D(Y')\ge m'h(Y')+h(T)-2kDE$. For large $q$ the excess is at least $(\log q)/2$. Applying the theorem again gives a fixed relation on at most $k-1$ terms along an infinite subsequence, contradicting minimality. The lemma follows without a squarefree restriction or a lower bound on the least prime of $q$. This proof supplies no effective starting modulus.
