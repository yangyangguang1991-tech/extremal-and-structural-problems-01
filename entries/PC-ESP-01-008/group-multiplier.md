# A common multiplier for a block of projective coordinates

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](group-multiplier.pdf) · [TeX](group-multiplier.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/group-multiplier.md)

## Estimate

Let $k=d+r$ be fixed. Write $\nu_r(k,q)$ for the least total nonnegative integer weight on the projective points of $\mathbb F_q^k$ with spanning support and distinct sums over all vector $d$-spaces. For the growing-field part of [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24), put $a=\min(d,r)$ and $b=\max(d,r)$. For $a\ge6$ we propose

$$
 q^{(d+1)r}\ll_k \nu_r(k,q)
 \ll_k q^{(d+1)r+\lfloor(a-4)^2/4\rfloor-1}.
$$

The excess in the upper exponent is zero at six and one at seven. The extra exponent measures the gap in this bound and need not be necessary. For the matching order when $a\ge7$, see the [general construction](sharp.md). The lower estimate follows by summing the distinct nonnegative integers over the $\asymp_k q^{dr}$ spaces, then dividing by the $\asymp_k q^{(d-1)r}$ incidences at each point.

We use the point labels and the digit argument from the accompanying [polynomial separation](polynomial-separation.md) and [transfer](orthogonal-transfer.md) notes. The [paired multiplier note](paired-multipliers.md) treats $a=6$ separately. Here several coordinate multipliers are shifts of a single polynomial. The intervals of coefficients in this group are allowed to overlap. An absent coordinate then leaves space for a different polynomial.

## Labels and multiplier ranges

Work in dimension $b$ and codimension $a$. Set $\epsilon=0$ for the direct construction when $d=b$, and $\epsilon=1$ for the transfer construction when $r=b$. Either works at equality. Write $n=a-1$ and define

$$
 G_j=\left\lfloor\frac{\max(j-3,0)^2}{4}\right\rfloor-{\bf1}_{j=n},
 \qquad P_j=bj+G_j\quad(0\le j\le n),\qquad D_*=P_n.
$$

The successive differences of $P_j$ are at least $b$ since $n\ge5$. For $4\le j\le n$ the two-step difference is

$$
 P_j-P_{j-2}=2b+j-4-{\bf1}_{j=n}.
$$

For $h=b+c$ with $3\le c\le a-2$ require

$$
 w_{b+c}(X)=X^{P_{c-1}}W(X),
 \qquad \operatorname{supp}W=[0,D_*-P_{a-3}].
$$

For all other columns $h$ let the support of $w_h$ be

$$
 [P_{\max(0,h-b-1)}-\epsilon{\bf1}_{h\le b},D_*].
$$

These are intervals of integer exponents. All independent coefficients will be positive integers fixed in terms of $a,b$. At $h=b+j$ the initial power is $P_{j-1}$, also for the shared multipliers.

For completeness, normalize the leading coordinate of a point to $v_i=1$. In the auxiliary $b$-space the terms for $h>i$ have the form

$$
 w_h(q)\lambda_{ihS}q^{|S|}{\bf1}_{v_S=0}D(v_h),
 \qquad S\subseteq\{i+1,\ldots,h-1\},\quad |S|\le b-1 .
$$

Here $D$ is the integer digit bijection from a fixed prime-field basis. For each pair $i,h$ the coefficients are all one in characteristic $p>2^k$, and distinct successive powers of $p$ starting with one otherwise. In the direct version only, multiply the single term $i=k-1,h=k,S=\varnothing$ by $q^b$. The ordinary total is $O_k(q^{k+D_*})$ by counting the $q^{k-i-|S|}$ points on each support. The shifted term costs $O_k(q^{D_*+b+2})$, within that bound.

In the transfer version apply this unshifted formula to the orthogonal complement of the space whose sum is required. Put $B=\{1,\ldots,i-1\}\cup S$. On the original points with $x_h=1$ supported in $B\cup\{i,h\}$ use instead

$$
                 w_h(q)\lambda_{ihS}q^{b-i}D(-x_i).
$$

For $h\le b$, the extra negative power is canceled since $i\le b-1$. For $h>b$ the initial multiplier power is at least $i-b$. This point label is integral. There are $q^{i+|S|}$ representatives, giving total $O_k(q^{D_*+2b})$. If $M$ generates the orthogonal complement, the representative equation is $M_Bx_B+x_iM_i=-M_h$. On a constant nonempty dual slice $x_i$ is forced to the negative of that constant. The number of completions times $q^{b-i}$ is $q^{b-1+|S|-\operatorname{rank} M_B}$. The remaining discrepancies are determined by ranks, as proved in the transfer note. This equality of differences allows rational auxiliary sums.

## The identity to be separated

Use the bounded auxiliary labels of those notes. The zero-coordinate counts recover ranks by successive differences that are zero or powers of $q$. Residues at distinct bounded primes avoiding $p$ also recover coarse digit intervals on constant slices, since the slice counts are powers of $q$. On varying slices uniformity determines the full sums. Chinese remainder combination, multiplication of the main weight by the product of the primes and addition of one at every point permit exact subtraction of auxiliary sums and guarantee spanning support.

Let $h_1<\cdots<h_a$ be the nonpivot positions of the reduced matrix on the $b$-space. Set $m_j=h_j-j$. The nonterminal indices $m_j<b$ form a prefix of length $u$. Equality of two weight sums forces the integer polynomial identity

$$
                         \sum_{j=1}^a w_{h_j}Z_j=0.
$$

Indeed the constant-slice digit differences from row $t$ and subset $S$ in $Z_j$ occur at degree $b-t+|S|-\rho$ before any special shift, where $\rho$ is the rank on rows below $t$ of the selected columns. For $h_j\le b$ these degrees are positive, so no product has negative powers. Choose the number of coarse intervals larger than the sum of coefficient bounds. All coefficients of the difference then have magnitude below $q$. Vanishing at $q$ gives the identity by successive division.

In the prefix, write $t_j=b-m_j$. Define $\delta_j$ to be one at the first nonterminal column with nonzero first entry, if any, and zero elsewhere. We have

$$
               \operatorname{supp}Z_j\subseteq[t_j,C_j],
               \qquad C_j=b+j-3+\delta_j.
$$

The upper estimate follows from $|S|-\rho\le j-1$. A larger than ordinary degree requires row one and all earlier nonpivots selected with their lower parts spanned by the selected pivots. Feasibility forces every earlier first entry to vanish, and a nonzero constant requires the current one to be nonzero. The special shift cannot affect the prefix. With earlier columns known, vanishing of the first $b$ coefficients of an ordinary $Z_j$ suffices for recovery. Descend through the rows at degrees $b-t$. Only $|S|=\rho$ enters after subtracting lower rows. Selecting the intervening pivots supplies a term. At the first unequal digit the translations preserve the nonzero difference residue. In large characteristic fewer than $p$ identical residues cannot cancel. In small characteristic the distinct coefficient valuations separate them.

For the grouped prefix columns use one unknown polynomial

$$
            Y=\sum_{3\le c\le a-2,\ b+c=h_j,\ j\le u}
                         X^{P_{c-1}} Z_j .
$$

Its coefficient positions are the union of the shifted intervals, taken without multiplicity. Once $Y=0$ and the preceding ungrouped columns agree, the group can be read in order because the gaps between the shifts are at least $b$. There is no ungrouped column between two grouped ones. A group with zero terms needs no test.

## Interval placement for a proper prefix

If $u<n$ retain degrees below $P_u$. For $u=n$ retain degrees through $D_*-\epsilon$. We exhibit choices of single powers for the independent multipliers that put all required coefficients in the retained region with no overlap between independent polynomials. This is a test of a minor, so other coefficients may temporarily vanish. The argument works for any assignment of the $\delta_j$ with at most one unit. At $u=0$ there is nothing to do. At $u=1,2$ choose exponents zero and, if needed, $C_1$. The last degree is at most $b-1$ or $2b-2$, respectively.

Now suppose $3\le u\le n$. Let $J$ count prefix columns up to $b+2$, and set $T=J-2$. We have $J\ge3$ because $h_3\le b+2$, and $t_j\ge T$ for $j\le J$ since $h_J\le b+2$. Call a position $c$ in $3,\ldots,u-1$ present if $b+c$ is a nonpivot. These are exactly the grouped columns in the prefix. The other positions in this range are missing. Their number is $T-1$.

Place the three ungrouped columns indexed $T,T+1,T+2$ first. In the larger intervals $[T,C_j]$ their lengths are $b-2+\delta_T,b-1+\delta_{T+1},b+\delta_{T+2}$. Place them consecutively starting at $T-\epsilon$. The multiplier exponents are $-\epsilon,b-2+\delta_T-\epsilon,2b-3+\delta_T+\delta_{T+1}-\epsilon$. These are allowed since the respective column positions are at most $b,b+1,b+2$. Define

$$
 z=b-3-\epsilon+\delta_T+\delta_{T+1}+\delta_{T+2}.
$$

Choose $W=X^z$, which is permitted since $0\le z\le b-2$ and $D_*-P_{a-3}\ge2b$. For $3\le c\le u$ let $v_c$ be $T$ minus the number of missing positions strictly before $c$, and put

$$
                         B_c=P_{c-1}+z+v_c .
$$

The first three placed intervals end at $B_3-1$. If $c$ is present, its index is $j=c+v_c$, so its actual interval starts at $B_c$. Its end is $P_{c-1}+z+b+j-3+\delta_j$. These ends increase strictly through the present positions.

Assign the $T-1$ remaining ungrouped columns $j=1,\ldots,T-1$ to the missing positions in order. At a missing $c$, place the interval $[T,C_j]$ by a shift that makes it end at $B_{c+1}-1$. Its length is at most $b-3+\delta_j$. As $B_{c+1}-B_c\ge b-1$, this fits between $B_c$ and $B_{c+1}-1$. Its nonnegative shift is allowed since $h_j\le b-1$ and the end is at most $D_*$. Indeed $v_u=1$ and $B_u=P_{u-1}+z+1<P_u$.

We must check that the end of a preceding present interval cannot cover this placement. For a missing $c$ with $c-1$ present, put $i=c-1+v_c$. The earlier end is $E=P_{c-2}+z+b+i-3+\delta_i$. The space after it through $B_{c+1}-1$ has length

$$
            B_{c+1}-1-E=b-2-\delta_i .
$$

Here $v_{c+1}=v_c-1$, $4\le c\le n-1$ and $P_c-P_{c-2}=2b+c-4$. This length is at least $b-3+\delta_j$ since at most one exceptional index exists. If the preceding position is also missing, the prior placement already excludes all earlier present ends. At a missing first position the initial three intervals end before $B_3$. This proves disjointness by induction. Later present positions start at or after $B_{c+1}$.

If the last position $u-1$ is present, its index is $u$ and the end is bounded by

$$
 P_{u-2}+z+b+u-3+\delta_u
 \le P_{u-2}+2b+u-5-\epsilon
 = P_u-1-\epsilon+{\bf1}_{u=n}.
$$

In this case $u\ge4$. When the last position is missing the end is below $B_u$. At $u=3$ only the initial three intervals occur. Thus all required positions are retained.

## Full prefix and the simultaneous choice

If $u=a$, use every degree. If $h_a=b+a-1$, set that ungrouped multiplier equal to $X^{D_*}$. The first $n$ columns fit through degree $D_*-\epsilon$ by the proper-prefix placement. The remaining interval begins above $D_*$.

Otherwise $h_a\le b+a-2$, so $t_j\ge2$ throughout. Remove the first nonpivot and reindex all others down by one. The new formal counts $m'_j=m_{j+1}+1$ are still below $b$. With $\delta'_j=\delta_{j+1}$ the new intervals are exactly the old intervals shifted down by one. The proof for length $n$ requires only the ordered positions, those counts and at most one exception. The multiplier ranges depend on column positions and are unchanged. Restoring the one unit puts the retained columns through $D_*+1-\epsilon$. The omitted position $h_1\le b-1$ is ungrouped and can use $X^{D_*}$. Its interval begins at least at $D_*+2$.

For each pattern the resulting map on the independent coefficient lists has a permutation minor. Its determinant is a nonzero polynomial in the independent multiplier coefficients. Multiply one witness per pattern together with all those coefficient variables. The product is nonzero and has a nonvanishing positive integer specialization by the univariate root bound applied repeatedly. Fix this specialization for all fields. No assertion about nonvanishing modulo a field characteristic is needed.

## Terminal recovery and conclusion

For $u<n$ the terminal contribution starts at $P_u$ or higher. For $u=n$ the last pivot is $k-1$ and the only terminal column is $k$. In the transfer case that term starts at $D_*$. In the direct case the only degree-zero entry in $Z_a$ has been shifted up by $b$, so the product starts above $D_*$. Thus in all cases the retained identity first determines the entire prefix by the tested minor and the digit argument.

Ordinary terminal columns decode successively using $P_j-P_{j-1}\ge b$. For the one shifted terminal column the last row vanishes before its pivot. If its final entry is nonzero every constant slice from an earlier row must impose that pivot as a zero. If the entry is zero it has no effect. The ranks distinguish these cases. Hence the first $b-1$ rows decode in descending order at degrees one through $b-1$. Subtract them and read the last shifted digit. This is the same terminal argument as in the paired note.

Finally $k+D_*=(b+1)a+G_n$ and $2b+D_*=(a+1)b+G_n$. Inserting $n=a-1$ gives the proposed estimates. The accompanying program check-group.py tests the placements on finite parameter ranges. The interval argument, including the reindexing at the full prefix, is independent of these computations.

## Numerical scope

For the first five values of the smaller parameter the estimates take the following form. The table gives upper bounds on the exponent beyond the incidence count.

$$
 \begin{array}{c|ccccc}
 a&6&7&8&9&10\\ \hline
 G_{a-1}&0&1&3&5&8
 \end{array}
$$

The program enumerates every nonpivot list at $(a,b)=(6,6),(6,9),(7,7),(7,9),(8,8)$ in the two orientations, trying no exception and each possible exceptional index. It performs 552,618 such tests. A further 196,480 tests vary the high positions and use the rightmost compatible low positions at $6\le a\le13$, with $b=a$ and $b=2a+11$. Each run checks multiplier ranges, the transfer exponent, the retained rows, and whether every overlapping pair belongs to the shared polynomial. These counts include tests repeated across the two families.
