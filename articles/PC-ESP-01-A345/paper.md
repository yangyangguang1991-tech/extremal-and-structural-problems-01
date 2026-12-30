# Subexponential moduli and the small-error growth rate without doubling cycles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A345

**Theorem.** Among systems of $n$ reciprocal sine inequalities without a complete doubling cycle, the maximal modulus $N_0(n)$ at threshold one satisfies $\log N_0(n)=o(n)$. It grows faster than every power of $n$. At threshold $1-\eta$, $\eta>0$, the modulus can grow exponentially. The upper and lower exponential rates have the same leading term as the error tends to zero. More precisely, for $z=\log_3(1/\eta)$ both the upper and lower limits of $n^{-1}\log_2 N_\eta(n)$ are $2/z+O(z^{-2})$. The limit in $n$ is taken in each direction before the small-error asymptotic.

This differs from requiring just one missing successor, a case treated in [companion note PC-ESP-01-A340](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A340/paper.md). We include the height argument of [companion note PC-ESP-01-A346](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A346/paper.md) and the lower construction of [companion note PC-ESP-01-A347](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A347/paper.md). The upper bound uses a count of absent mixed ratios, and the lower construction keeps every second position in most of each block.

## The extremal problem

Represent the units modulo $q$ up to sign by their least positive absolute residues $|u|_q$. For $n\ge3$ take $n$ distinct classes $X$, so $q\ge2n+1$. Set

$$
 r_{xy}=|yx^{-1}|_q,\qquad w_q(r)=\frac{\sin(\pi/q)}{\sin(\pi r/q)},\qquad
 S_x=\sum_{y\ne x}w_q(r_{xy}).
$$

For $0\le\eta<1$ let $N_\eta(n)$ be the maximum modulus with $S_x\ge1-\eta$ in every row and no complete doubling cycle in $X$. Set the maximum to zero if empty. A complete cycle consists of all successive doubles of a unit class through its first return. No such cycle exists at even modulus. Other cycles are allowed. The question is motivated by [Graham and O'Bryant's reciprocal sine inequalities](https://arxiv.org/pdf/math/0407306#page=22), with no bound here on the sum of representatives.

Finiteness follows from $w_q(r)\le\pi/(2r)$ by concavity of sine. Each row admits a ratio at most $\pi(n-1)/(2(1-\eta))$. Choosing one edge per vertex gives a directed cycle. The product of its labels exceeds one and is $\pm1$ modulo $q$, bounding $q$ in terms of $n,\eta$ only. We use natural logarithms except where a base is indicated.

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

## Sparse interiors and complete boundary intervals

**Lower bound.** For fixed $W\ge2$ and $3^{-W}<\eta<1$, we show that the lower limit of $\log_2 N_\eta(n)/n$ is at least $2/(W+1)$. Choose an even integer $K\ge2$ with $3^{-W}+2^{-K}\le\eta$. For a sufficiently large even $a$ let

$$
 q=3\cdot2^a-1,\qquad B=Wa .
$$

Use the classes of $2^t$ for selected integer indices $0\le t\le B$. Include every even index and all of $[0,a)$. In every block $[ja,(j+1)a)$ include all positions whose remainder modulo $a$ lies in $[0,K]$ or $[a-K,a)$. The number of indices is

$$
 n_a=(W+1)a/2+(W-1)K+1 .
$$

Indeed in each block after the first, exactly $K$ of the odd positions are added to the even ones. Choose $a$ largest even with $n_a\le n$ and add any $n-n_a\le W$ unused indices. These exist for all large $n$.

There is no relation $2^k\equiv\pm1\bmod q$ for $1\le k\le B+1$ once $a$ is sufficiently large. Writing $k=ba+r$ with $0\le r<a$ would give $2^r\equiv\pm3^b\bmod q$, with both positive numbers strictly below $q/2$ and $b\le W$. Equality forces $b=r=0$. Thus the indices are distinct up to sign, and no complete doubling cycle occurs because the full orbit has length greater than $B+1$.

For row $t$, the label $3^i2^d$ leads to index $t-ai+d$ by the defining congruence. Whenever that index is selected and differs from $t$, its contribution is at least $3^{-i}2^{-d}$ by the sine multiple inequality. We only use $0\le d\le K<a$, so the indicated indices for distinct pairs are distinct.

First take $t\le B-K$ and write $t=ja+r$ with $0\le r<a$. For $j=0$ the next $K$ positions are present, including any that cross into the next block. This gives $1-2^{-K}$. For $j\ge1$ use $0\le i\le j$. At $i=j$ every $0\le d\le K$ is available because $r+d$ is in the first block or at the beginning of the next. For $0\le i<j$ use only $d$ of the same parity as $t$, giving an even target, and omit the diagonal. Extending the geometric sums formally to infinity first, the resulting totals for even and odd $t$ respectively are

$$
\begin{aligned}
 &\tfrac13+\tfrac43\sum_{i=1}^{j-1}3^{-i}+2\cdot3^{-j}=1,\\
 &\tfrac23+\tfrac23\sum_{i=1}^{j-1}3^{-i}+2\cdot3^{-j}=1+3^{-j}.
\end{aligned}
$$

For the parity-restricted sums the tail beyond the even cutoff $K$ is at most $(2/3)2^{-K}$ before the factor $3^{-i}$. The unrestricted last sum loses $2^{-K}$ before its factor. Since $(2/3)\sum_{i=0}^{j-1}3^{-i}+3^{-j}=1$, truncation costs at most $2^{-K}$. This argument covers any extra odd indices used for padding.

For $B-K<t<B$ the next position is present and contributes at least $1/2$. All $1\le i\le W-1$ and $0\le d\le K$ lead into the complete right or left boundary of a block. They contribute at least $1-3^{1-W}-2^{-K}$. Since $W\ge2$ this suffices. At $t=B$ use all $1\le i\le W$ with the same $d$ range, obtaining at least $1-3^{-W}-2^{-K}$. Therefore the construction works for every sufficiently large $n$. The asserted limit follows from $n=(W+1)a/2+O_{K,W}(1)$ and $\log_2 q=a+O(1)$.

## The small-error constant

Write $\lambda_-(\eta)$ and $\lambda_+(\eta)$ for the lower and upper limits of $\log_2\max(1,N_\eta(n))/n$ as $n\to\infty$. With $z=\log_3(1/\eta)$, take $W=\lfloor z-\log_3 64\rfloor$ for the upper bound and $W=\lfloor z\rfloor+1$ for the lower bound, for sufficiently small $\eta>0$. Thus

$$
 \lambda_-(\eta)=\frac{2}{z}+O(z^{-2}),\qquad
 \lambda_+(\eta)=\frac{2}{z}+O(z^{-2}).
$$

This determines the common leading constant as the error decreases. It does not assert that the lower and upper limits coincide at each fixed positive error.

## Superpolynomial growth at zero error

For every fixed $0<c_0<0.3368\log 2$ and all sufficiently large $n$ we prove

$$
 N_0(n)\ge\exp\left(n^{c_0/\log\log n}\right).
$$

In particular $c_0=0.233$ works. We detail the size quantifier in the arithmetic input.

**Choosing the modulus.** The older route uses [Adleman, Pomerance and Rumely, Theorem 3](https://math.dartmouth.edu/~carlp/PDF/paper37.pdf#page=24) and [Pelikan, Pintz and Szemeredi, equation (1.4)](https://publi.math.unideb.hu/paper/603/download/10_5486_PMD_2000_2339.pdf#page=2). For large integers $Y$ there is a $D$ with $\log D\le2.302\log\log Y\log\log\log Y$ and $\prod_{p-1\mid D}p>\sqrt Y$, over primes $p$. With $A=n^{c_0/\log\log n}$ and $Y=\lceil e^{4A}\rceil$ this gives $D^2=o(n)$ for $c_0<1/4.604$. The construction below then applies after omitting two and three.

For the sharper exponent use the unconditional proof of [Fan and Pollack, Section 3, pages 7 to 9](https://arxiv.org/pdf/2510.14167#page=7). Their Theorem 1.1 states an infinitely-often result. We need the estimate **before** the change from the auxiliary size parameter to the particular integer produced by averaging. In their notation let $\theta=0.4736$, let $u$ maximize their (3.12) and put $Y=x^{u+1-\theta}$. Write $f=f_\theta(u)>0.6736\log2$. For each sufficiently large real $x$, the comparison immediately after their (3.15) gives an integer $D$ with

$$
 D\le Y^{1+o(1)},\qquad
 \#\{p\text{ prime}:p-1\mid D\}
 \ge\exp((f+o(1))\log Y/\log\log Y).
$$

For clarity, their admissible divisors are constructed at the prescribed $x$ in (3.13) through (3.18). The exceptional prime is removed at that scale. The pairs counted there produce multiples of a common integer $k$, with size bounded by $Y x^\epsilon\exp(O(\log x/(\log\log x)^2))$, where $\epsilon=(\log\log x)^{-1/2}$. The lower bound for the total number of pairs has factor $Y x^\epsilon/k$ times the exponential in the display, with smaller logarithmic errors absorbed in $o(1)$. Division by the number of possible multiples cancels the factor $Y x^\epsilon/k$. At a fixed product $m(p-1)$ the prime determines $m$ and the divisor in their count is determined by the gcd condition. This is the averaging step on [page 8](https://arxiv.org/pdf/2510.14167#page=8). It makes no selection of a sparse subsequence of the initial scales.

Choose $c_0/(0.6736\log2)<\alpha<1/2$ and set $Y=n^\alpha$ using the corresponding $x$. Then $D^2=o(n)$. The product $q$ of all primes $p\ge5$ with $p-1\mid D$ satisfies $\log q>n^{c_0/\log\log n}$ for all large $n$ by the strict inequality in the exponent. This grows faster than every fixed multiple of $\log n$.

## Breaking every doubling cycle

In $G=(\mathbb Z/q\mathbb Z)^\times/\{\pm1\}$ let $H$ be generated by two and three, $h=|H|$, and $b$ the order of two in $G$. The modulus is squarefree. Fermat's theorem at each prime and the Chinese remainder theorem show that all orders divide $D$, whence $h\le D^2=o(n)$. Also $b\ge\log_2(q-1)\to\infty$. As $p-1\ge\sqrt p$ for $p\ge5$, $|G|\ge\sqrt q/2$, enough to choose the following cosets.

Take $k=\lceil n/(h-h/b)\rceil$ distinct cosets of $H$ with union $U$, $m=kh$. Then $m(1-1/b)\ge n$ and $m<n/(1-1/b)+h$, so $m/n\to1$. Let

$$
 F=\{2,3,4,6,8,9,12\}.
$$

For $q>24$ these are distinct nonidentity classes and $xF\subset U$ for every $x\in U$. Choose deletions whose pairwise ratios avoid $FF^{-1}$. This ensures that at most one point of each $xF$ is lost.

First remove one point from each of the $m/b$ doubling orbits. At an unprocessed orbit $O$, for each $a\in FF^{-1}$ only a deletion in $a^{-1}O$ can forbid a position through multiplication by $a$. At most one such deletion has been made there. Thus at most 49 positions are forbidden and $b>49$ eventually. Next remove any further admissible points until exactly $n$ remain. Each deletion forbids at most 49 positions including itself and $m-n=o(m)$. No deletion can restore a complete orbit.

Each surviving row contains all but at most one of the indicated contributions. Using $|\sin(rt)|\le r|\sin t|$ gives

$$
 S_x\ge\sum_{r\in F}1/r-1/2=(113-36)/72=77/72.
$$

This gives the asserted lower bound without any phase or subset restriction.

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

## Verification

Run the following in the code directory.

```
node 172-places.cjs
node 172-construct.cjs
node 172-check.cjs
python -B block-rows.py
```

The local arithmetic program checks 3096 height examples by integer products. The construction program deletes points from seven unions of cosets and then verifies the surviving rows and all maximal doubling paths. The next program reads the stored construction table and checks local estimates and sixteen periodic interval examples. Its coarser gap bound and examples with consecutive exponents are auxiliary checks.

The Python program checks the sparse construction for 104 choices including padding, with 23748 rows and 1280364 distinct terms counted within rows. It checks 2991 gap budgets by rational arithmetic. The proof of injectivity, the application of the Subspace Theorem and the uniform size quantifier in the prime estimate are analytic steps.
