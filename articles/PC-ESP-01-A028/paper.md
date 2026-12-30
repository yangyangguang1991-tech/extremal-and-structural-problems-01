# An infinite class of balanced triangles modulo eight

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A028

For every integer $k\ge0$ we construct a balanced triangle modulo eight of side $32+48k$. This single residue class illustrates how three boundary corrections can preserve a constant second difference.

A Steinhaus triangle of side $n\ge1$ over $\mathbb Z/m\mathbb Z$ has a top row of $n$ entries. Taking adjacent sums gives each subsequent row, shortening by one each time. Balance means that all $m$ residues occur equally often, so $2m\mid n(n+1)$ is necessary. We call such a side admissible. For the distinction between infinitely many sides and every admissible side see [Chappelon](https://arxiv.org/html/2508.05159v1#S1). All coordinates below start at zero.

[Hanfeng Lin, electronic supplement, Proposition S1](https://hexagonmath.org/pdf/2612.01894v1#page=70) gives complete classifications for moduli six, eight, ten and twelve using periodic words. We give explicit certificates for the indicated modulus here. We do not claim priority for the classification.

## Four superposed arrays

Let $D$ take adjacent sums cyclically on a word. Let $E$ shift a four-entry vector left and fill its last position with zero. Extend vectors by zero beyond their four entries. Use
$$
s=\mathtt{730057154673},\quad L=(7,4,6,7),\quad R=(7,0,7,2),\quad T=(7,6,6,4).
$$
At nonnegative coordinates $i+j+h=n-1$ assign the residue
$$
(D^i s)_{j\bmod12}+((I+E)^i L)_j+((I+E)^i R)_h+((E-I)^j T)_i\pmod8 .
$$
Here $i$ numbers rows and $j,h$ count positions from the left and right. The parents are $(i-1,j,h+1)$ and $(i-1,j+1,h)$. The first three summands satisfy the required rule by their shift definitions. For the last term adding the two parent vectors applies $I+(E-I)=E$, changing the selected entry from $i-1$ to $i$.

Direct adjacent sums give $D^{48}s=s$. In the 48 by 12 period rectangle each residue occurs 72 times. Since $E^4=0$ and the first three positive-order binomial coefficients of order 48 are divisible by eight, both $(I+E)^{48}$ and $(E-I)^{48}$ equal the identity modulo eight.

## Differences of the counts

Consider a residue indicator $F(i,j)$ for the first summand alone, extended by zero at negative coordinates. The backward differences of step 48 in both coordinates give
$$
F(i,j)-F(i-48,j)-F(i,j-48)+F(i-48,j-48).
$$
This is supported on $[0,47]^2$ and equals $F$ there. Summing over $i+j<n+96$ gives a second difference of 288, the count in four period rectangles.

The other terms affect only strips of depth four adjacent to the three sides. For each strip separately compare the indicators with and without the correction. At fixed $j<4$ or $h<4$ sum along $i$. At fixed $i<4$ sum along $j$. Increasing the side by 48 adds one full period on each line, leaving the previous values fixed. In the right strip the formula $j=n-1-i-h$ changes by a multiple of twelve. Each single-strip correction therefore has constant first difference.

For each pair of strips subtract the two single effects from the effect of using both. This interaction is confined to their corner, where the two small coordinates are fixed and the third increases by 48. Its sum stays constant. There is no triple intersection for $n\ge32$. Thus the corrected count $H$ satisfies
$$
H(n+96)-2H(n+48)+H(n)=288.
$$
The target $n(n+1)/16$ satisfies the same identity. At sides 32 and 80 each residue occurs 66 and 405 times respectively, proving the progression by induction.

Run **node code/triangle-06.cjs**. It verifies the tile and counts triangles through side 320 in this progression. The packed integers 4007, 1479 and 2487 store $L,R,T$ in base eight with the first entry least significant. This is exactly the seed for side 32 in the four-progression construction. Indeed $(E-I)^8T=T$ modulo eight, since $(E-I)^8=I+4E^2$ and the last two entries of $T$ are even. The first-coordinate sequence of $(E-I)^jT$ starts with $\mathtt{77153351}$ and repeats. Thus the two presentations give the same top row and consequently the same triangle. The full residue classification is treated separately in [companion note PC-ESP-01-A029](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A029/paper.md).
