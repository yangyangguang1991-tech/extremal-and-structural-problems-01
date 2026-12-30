# A common construction of side lengths for balanced Steinhaus triangles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A031

For all positive $m,k$ a common top-row rule gives balanced triangles modulo $m$ at sides $12km$ and $12km-1$. When $m=2u$ with $u$ odd we give a further rule for $6km$ and $6km-1$. Both constructions are explicit even when three divides the modulus.

A Steinhaus triangle of side $n\ge1$ over $\mathbb Z/m\mathbb Z$ has a top row of $n$ entries. Taking adjacent sums gives each subsequent row, shortening by one each time. Balance means that all $m$ residues occur equally often, so $2m\mid n(n+1)$ is necessary. We call such a side admissible. For the distinction between infinitely many sides and every admissible side see [Chappelon](https://arxiv.org/html/2508.05159v1#S1). All coordinates below start at zero.

[Chappelon, Table 7 and Theorem 5.5](https://arxiv.org/html/2508.05159v1#S5) supplies the seed $X_1$. Compare the block method in [Section 11](https://arxiv.org/html/2508.05159v1#S11) and the results for multiples of $12m$ in [Section 13](https://arxiv.org/html/2508.05159v1#S13). We include both offsets to specify exactly which boundary changes are allowed. For odd moduli denser progressions are available. [Lin's preprint](https://hexagonmath.org/pdf/2612.01894v1#page=2) addresses sufficiently large admissible sides over finite abelian groups. The sides $12km$ are already covered by the cited results. We include them here to specify one construction for both offsets at every positive multiplier.

Let $S$ denote the left shift and $D=1+S$. For a top row cut from an infinite sequence $X$, the entry in row $i$ at position $j$ is $(D^iX)_j$ for $i+j<n$.

## A triangular character sum

If $v,w$ are distinct $d$th roots of unity, neither equal to one, then
$$
\sum_{\substack{a,b\ge0\\a+b<L}}v^a w^b
=\sum_{t=1}^L\frac{v^t-w^t}{v-w}=0
\qquad(L\equiv0,-1\pmod d).
$$
The inner geometric sum on each diagonal gives the equality. Complete periods sum to zero, and omitting the final term of a period makes no difference.

For a side $n=\ell h-\delta$, with $\delta=0$ or $1$, fix $i=i_0+ha$ and $j=j_0+hb$ where $0\le i_0,j_0<h$. The restriction $i+j<n$ becomes $a+b<L$ for $L=\ell$ or $\ell-1$. Indeed $0\le i_0+j_0+\delta\le2h-1$. This also covers an empty block.

## The power of two

Let $m_0=2^e$, $p=12m_0$, and take
$$
\begin{aligned}
A={}&(0,0,1,1,2,3,2,2,4,2,0,3,\\
&-1,-4,0,-2,-6,0,-1,-6,1,1,-4,2),\\
X_{24t+j}={}&A_j+t(A_j+A_{23-j})\qquad(0\le j<24).
\end{aligned}
$$
We prove period $p$ in both directions modulo $m_0$ and balance at sides $p\ell-\delta$ for either offset. Modulus one is immediate. At $m_0=2,4$ the two periods can be checked directly. Each color occurs respectively 288 and 576 times in the full $p$-square, 138 and 282 times in the triangle of side $p-1$, and 150 and 294 times at side $p$. For the horizontal period one checks 48 initial differences, since each subsequence in a fixed class modulo 24 is affine. For the vertical period check cyclic iteration on one word. Tiling gives $\binom\ell2$ full squares and $\ell$ triangles of side $p-\delta$, proving balance.

### Two displacements

For $e\ge3$ set $h=3\cdot2^e$. Extend $U=(1,-2,1)$ and $V=(-1,-1,2)$ with period three. We claim
$$
(S^h-1)X\equiv2^{e-2}U,\qquad
(D^h-1)X\equiv2^{e-2}V\pmod{2^e}.
$$
Let $\mathcal K$ be the integer sequences annihilated by $P(S)=(1+S^8+S^{16})^2$. Both $U,V$ have this property by their zero period sums. To check $X$ it suffices to test the first 48 entries of $P(S)X$, again using affine dependence on each residue class. As $P$ is monic of degree 32 the first 32 entries determine a sequence in the kernel, also after reduction modulo any integer. The supplied program checks the two displacement identities there at $e=3,4$.

In characteristic two one has
$$
S^{48}-1=(S^{16}+1)P(S),\qquad
(1+S)^{48}-1=S^{16}P(S).
$$
Indeed $P(S)=1+S^{16}+S^{32}$ after reduction. For $e\ge4$ the step $h$ is a multiple of 48. Either difference $\Delta=S^h-1$ or $D^h-1$ therefore maps $\mathcal K$ to $2\mathcal K$. The entries are even, and dividing by two preserves the integer kernel. Both differences kill $U,V$ over the integers because $D=-S^2$ on zero-sum three-periodic sequences and $6\mid h$.

If $\Delta X=2^{e-2}W+2^e Z$ for $W=U$ or $V$, then $Z\in\mathcal K$ and $\Delta^2X\in2^{e+1}\mathcal K$. The doubled difference is $2\Delta+\Delta^2$, proving the claim inductively.

### Frequencies

The two shifts commute and fix the corresponding increments, so four steps of length $h$ give both periods $4h=p$. Fixing $i_0,j_0$ modulo $h$, the increments in the two block coordinates are
$$
2^{e-2}(D^{i_0}V)_{j_0},\qquad
2^{e-2}(D^{i_0}U)_{j_0}.
$$
The two unscaled entries are nonzero and distinct modulo four, since $D$ acts by a common signed shift and the three coordinate pairs have this property. At every odd frequency the corresponding character ratios are distinct fourth roots different from one. Each block has $L=4\ell$ or $4\ell-1$, so the character sum vanishes. Nontrivial even frequencies vanish by the preceding modulus with multiplier $2\ell$ and the same offset. Fourier inversion proves balance.

## Adding an odd factor

Write $m=m_0u$ with $u$ odd. Combine $X$ modulo $m_0$ with the following sequence modulo $u$ by the Chinese remainder theorem.
$$
Y_j=(A'_r j+B'_r)/3,\qquad r=j\bmod3,\qquad
A'=(1,-2,1),\quad B'=(0,-1,1).
$$
This is precisely the sequence in [Chappelon, Theorem 3.4](https://arxiv.org/html/2508.05159v1#S3.Thm4). Its consecutive blocks are $(a,-2a-1,a+1)$ for $a\ge0$. Division is exact in the integers before reduction. For these triples, and also those used below, both component sums vanish. Substitution in the recurrence gives
$$
(D^iY)_j=(-1)^i(A'_r j+B'_r-iA'_{r-1})/3,\qquad r=(j-i)\bmod3.
$$
Here subscripts of triples are cyclic. To see the induction, adding neighboring numerators replaces $A'_r+A'_{r+1}$ and $B'_r+B'_{r+1}$ by $-A'_{r-1}$ and $-B'_{r-1}$. The remaining term becomes $(i+1)A'_{r+1}$ as required.

Use blocks modulo $p=12m_0$ on side $12km-\delta$. The value modulo $m_0$ is constant on each block. The two increments modulo $u$ are $(-1)^i(p/3)(-A'_{r-1},A'_r)$. Both and their difference are units for odd $u$, since $p/3$ is a power of two and the entries of $A'$ are a permutation of $1,1,-2$. Each nontrivial character modulo $u$ therefore gives two distinct ratios, neither equal to one. The triangular sum for $L=ku$ or $ku-1$ vanishes. Thus the odd component is balanced within each block. Balance of the power-of-two component over the entire triangle gives equal counts for all pairs of residues, as asserted.

## A shorter step for twice an odd modulus

Let $m=2u$, $N=12ku$ and $n=N-\delta$. For the binary component take the top row $s_{j\bmod12}+L_j$ with $L=\mathtt{0011}$ padded by zeros. The other component uses the preceding formula for $Y$ with these data.
$$
\begin{array}{c|ccc}
\delta&s&A'&B'\\
0&\mathtt{010000100110}&(1,1,-2)&(0,-1,1)\\
1&\mathtt{000101000101}&(-2,1,1)&(0,2,-2)
\end{array}
$$
Direct iteration gives $D^{12}s=s$ periodically and $D^{12}L=L$ with zero padding. Without $L$ the blocks of step twelve again have a fixed binary value and uniform counts modulo $u$.

The correction only affects $j<4$. Temporarily extend each of these columns through rows $0\le i<N$. For each fixed row class modulo twelve the binary change is constant. The odd component advances by a unit, so the change in the number of binary ones is the same for each odd residue. The unneeded cells satisfy $N-j-\delta\le i<N$. Set $z=i-N$ and evaluate the integer formula for the odd component at $z$ in place of $i$, which preserves the residue since $N/3$ is a multiple of $u$. Here a change is the corrected bit minus the uncorrected bit. The tuples below give $(z,j,\text{change in ones},\text{integer value})$ for exactly the nonzero corrections to be removed.
$$
\begin{aligned}
\delta=0:\ &(-3,3,1,1),(-2,2,-1,1),(-2,3,-1,-1),(-1,3,1,-1),\\
\delta=1:\ &(-4,3,1,-1),(-3,3,1,1),(-2,1,-1,0),\\
&(-2,2,1,0),(-2,3,-1,1),(-1,3,-1,-1).
\end{aligned}
$$
At each last value the changes sum to zero. Removing the excess cells preserves equality across the odd residues for each binary value.

Finally put $t=N/12$. The periodic part is $\binom t2$ full squares and $t$ triangles of side $12-\delta$. The corrected columns contribute a net change equal to $t$ times their twelve-row change since the excess terms cancel. The number of ones is therefore a quadratic in $t$ with zero constant. At $t=1,2$ the counts are $39,150$ for offset zero and $33,138$ for offset one. They match $(N-\delta)(N-\delta+1)/4$, hence agree identically. This proves full balance modulo $2u$.

## Reproduction

Run **node code/triangle-blocks.cjs**. The script checks the annihilating recurrence, the initial displacements, the two base moduli and the cancellation by the edge columns. It also counts the 320 triangles with $1\le m\le80$, $k=1,2$ and both offsets in the first construction. It tests the second construction at all positive odd $u\le41$, $1\le k\le3$ and both offsets.
