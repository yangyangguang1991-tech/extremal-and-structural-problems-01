# Three colors and a prescribed number of distinct summands

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A095

Fix $s\ge3$ and consider three-colorings of $[n]=\{1,\ldots,n\}$. A solution consists of $k\ge s$ positive addends and their sum, all of one color. We count distinct values among the addends. Consider three requirements, namely at least $s$ values, exactly $s$ values, or multiplicities $k-s+1,1,\ldots,1$ on $s$ distinct values. We give one lower bound for every $k\ge s$ and prove equality for all sufficiently large $k$ at each fixed $s$. We also give a terminating procedure to determine the least onset. Its cost can be very large.

## Formula and provenance

Put $p=s-1$, $C=\binom{s}{2}$ and $D=\binom{s-1}{2}=C-p$. Define
$$
 t=k+C,\quad M=k+D-1,\quad U=kt+C,\quad T=U+M,\quad
 B=(k-1)t+D,\quad G=kT+C .
$$
For each restriction the eventual least forcing length is
$$
 N=G+2M+B=k^3+(C+2)k^2+(2C+D)k+C+2D-2-p .
$$
For instance, $s=3$ gives $k^3+5k^2+7k+1$. We do not infer equality without a threshold.

[Gaiser, Section 6](https://arxiv.org/pdf/2608.08789#page=12) asks a related three-color question for two values and a two-color threshold question. For two distinct values [trureturing](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/RestrictedSchur/RestrictedSchur.html) gives a seven-block counterexample to the earlier proposed value. Our coloring extends that pattern. [Chang, De Loera and Wesley](https://arxiv.org/pdf/2210.03262#page=12) and, later, [Khamseh and Safareh](https://arxiv.org/abs/2611.01714) use polynomial obstructions for a three-color equation permitting equal addends. Here the polynomial argument uses distinct values, a density restriction by degree and a final configuration of six points.

## Seven intervals

Use the following consecutive inclusive blocks on $[N-1]$.
$$
 \begin{array}{c|c@{\qquad}c|c}
 {}[1,t-1]&\mathrm{red}&[t,U-1]&\mathrm{blue}\\
 {}[U,T-1]&\mathrm{red}&[T,G-1]&\mathrm{green}\\
 {}[G,G+M-1]&\mathrm{red}&[G+M,G+M+B-1]&\mathrm{blue}\\
 {}[G+M+B,N-1]&\mathrm{red}&&
 \end{array}
$$
If $q$ summands are at least $a$ and use at least $b$ values, their sum is at least $qa+\binom b2$. Impose only the broadest requirement. A green sum reaches $G$. Blue terms all in the second block sum into $[U,k(U-1)]$ below $G$. A sixth-block term forces at least $G+M+B$, since deleting it leaves at least $s-1$ values.

Red terms confined to the first block sum into $[t,k(t-1)]$ below $U$. Terms in the first and third with a third-block term sum into $[U+M,k(T-1)]$ below $G$. A last-block term forces $N$. Two fifth-block terms force $2G>N$ since $G-2M-B=(k^2-k+1)t+(k+1)C+(k-2)M-D>0$. Terms in both the fifth and third force at least
$$
 G+U+(k-2)+\binom{s-2}{2}=N+s .
$$
A single fifth-block term with the rest in the first gives a sum from $G+M$ to $G+M-1+(k-1)(t-1)<G+M+B$. Hence no permitted sum has its addends' color.

## The limiting obstruction

For the upper bound use only the prescribed multiplicities. Replace $k$ by $X$ throughout the definitions. If arbitrarily large $k$ were counterexamples, there would be a coloring of the integer polynomials between $1$ and $N(X)$ in eventual order avoiding the identities below. Enumerate this countable domain. Starting with an increasing sequence of counterexamples, at each step discard the finite initial part before the next polynomial belongs to the interval and retain an infinite subsequence with its color fixed. The diagonal subsequence stabilizes every fixed polynomial's color. Any monochromatic polynomial identity with distinct addends would specialize to a forbidden sum for large indices because each difference has finitely many roots.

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

## Two families of quadratic polynomials

Use red, blue and green for $c_0,c_1,c_2$. All positive constants are red. A linear polynomial $aX+b$ with $a>0$ is blue whenever $b+pa$ is the sum of $p$ distinct positive integers avoiding $a$. The repeated addend $a$ rules out red, and the degree argument excludes green. In particular $t+j$ is blue for $j\ge0$, using $1$ repeated and the other values $2,\ldots,s-1,s+j$.

For $0\le i\le p$, $h\ge0$ and $e=0,1$, all integers, let
$$
 L(i,h,e)=U+i+hM+eB .
$$
First we exclude blue. For $e=0$ use $t$ repeated and $t+1,\ldots,t+p-1,t+p+i+hM$ as single addends. The last linear polynomial has leading coefficient $1+h$ and requires a sum of $C+2p+i+h(C-1)$ in the preceding criterion. Take the smallest $p-1$ positive integers avoiding $1+h$ and complete the sum by one integer. The first $p-1$ total at most $C$, so the last exceeds both $p$ and $1+h$.

For $e=1$ put $v=2C+s-2+h$ and $R=i+p(C+s-2)+h(C-1)$. Use $2X+v$ repeated, and $t,t+1,\ldots,t+p-2,t+p-1+R$ singly. Expanding gives exactly $L(i,h,1)$. The repeated addend is blue because $v+2p$ is a sum of the smallest $p-1$ positive integers avoiding two and a final integer larger than all those and two. The single addends are distinct blue linear polynomials of leading coefficient one.

For fixed $i,e$ at most one $h$ gives red. For every positive $u$ the difference
$$
 uM=(X-p)u+2u+3u+\cdots+pu
$$
is forbidden for red on higher degrees. Thus all but at most one point on each chain are green. In particular one of $U,T$ is green. Denote one such point by $x$.

## The six-point contradiction

For fixed $e=0,1$ take $L(1,h_1,e)$ and $L(i,h_i,0)$ for $2\le i\le p$. For each $j=0,1,2$ we can make all these points green with $\sum_i h_i=p+j$. Choose an allowed zero or one for each of the first $p-2$ positions. The remaining sum is at least two and has at least three ordered decompositions into two nonnegative integers. The last two restrictions exclude at most two decompositions. This uses $p\ge2$. These points are distinct from one another and from $x$ by comparing the quadratic coefficient, then $h_i$, then the offset $i$.

Put $Z=(X-p)x+pU+C+pM$. Since $x\le T$, we have $Z\le XT+C=G$. The green sums just constructed exclude green at
$$
 Z+jM+eB,\qquad j=0,1,2,\quad e=0,1.
$$
All six points lie in the domain, since the largest is at most $N$. They are distinct by degree. In each of the two rows at most one point is red by the forbidden difference $uM$. Each column contains at most one blue point because $B=(X-p)t+(t+1)+\cdots+(t+p-1)$ is a forbidden blue difference. This accounts for at most five positions. The contradiction proves the eventual upper bound.

## Determining an onset in principle

There is also an effective, though potentially expensive, consequence. Enumerate larger finite subsets of the polynomial domain by bounding every coefficient in magnitude by $L$, starting with $L$ large enough to include the endpoints. For each set enumerate all forbidden identities by coefficient arithmetic and test all three-colorings. Some finite set must be uncolorable. Otherwise the same diagonal argument on finite colorings would give the impossible coloring of the entire domain. Stop at the first such set. For every $k\ge\max(s,2L+1)$, differences between distinct polynomials keep the sign of their leading coefficient because the lower terms have magnitude at most $2L\sum_{i<h} k^i<k^h$. The finite obstruction thus specializes with distinct addends. Below this cutoff test each $k\ge s$ on $[N(k)]$ for each restriction separately. The lower bound already holds, so the last failure plus one, or $s$ if there is none, gives the least onset. No concrete onset is asserted by this termination argument.

## Checks

The supplied integer program checks the interval endpoints and the two families of quadratic identities on finite grids. It also counts possible sums directly in small colored intervals. The proof for unbounded parameters uses the finite sums theorem and the polynomial argument above.
