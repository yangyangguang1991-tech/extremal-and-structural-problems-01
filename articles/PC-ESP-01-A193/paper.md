# Distance-three supports of eight-qubit states and resistance to three losses

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A193

Let $\psi=\sum_{x\in C}a_x|x\rangle$ be a pure state of eight qubits in a local product orthonormal basis with $a_x\ne0$ for every listed word. Suppose that the minimum Hamming distance in $C$ is three and every four-site marginal is positive under partial transpose (PPT) on every cut. Then $C$ is an affine binary space of dimension four. In the absence of a pure single site, at least 46 of the 56 five-site marginals are separable across a one-versus-four cut, which may vary with the retained set.

Under the stronger hypothesis that all four-site marginals are fully separable, at least three five-site marginals are fully separable when no single site is pure. Consequently even ordinary resistance to three losses is impossible at distance three. Including the larger-distance argument below, any genuinely multipartite entangled pure state of eight qubits with such resistance must have two occupied strings at distance one or two in every local product orthonormal basis.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## A projection test from partial transpose

Identify subsets with their bit masks. For $x,y\in C$ at distance three or four write $D=x\oplus y$. Take any four-set $L$ containing $D$. At least one of the following must hold.

- Some $z\ne x$ in $C$ agrees with $x$ on $L$ and $z\oplus D\in C$.
- The projection onto $L$ contains all $2^{|D|}$ mixtures with the bits outside $D$ fixed as in $x$.

Indeed if the first condition fails, the marginal entry between $x_L,y_L$ is just $a_x\overline{a_y}\ne0$. Partial transposes on subsets of $D$ move it to pairs of mixed strings. Since the diagonal is unchanged and a nonzero entry in a positive matrix requires positive diagonal entries at both ends, every mixture occurs. More generally, whenever the second condition fails the entire entry must vanish, even when there are several contributions. The function **admissible** implements the necessary test. Passing the test gives no guarantee of feasible amplitudes.

## A coordinate with two large slices

Choose a pair at distance three and write $S$ for its difference set. Sort words into eight rows by their projection on $S$. The chosen rows are $u,\bar u$. Put
$$
Y=\{y:uy,\bar u y\in C\},\qquad c_y=a_{uy}\overline{a_{\bar u y}} .
$$
Here $Y$ is a nonempty five-bit code of distance at least three and each $c_y$ is nonzero.

Every other row has at least two entries. We use a finite lemma. Every collection of five-bit vectors of weight at least two and pairwise distance at least three is linearly independent over the reals. The function **five** recursively adds larger integers only, visiting all 426 nonempty collections. It checks strict positivity of each integer Gram determinant by cofactor expansion. Every collection has size at most five by disjoint radius-one balls, so even the bound $5!\,5^5$ on the absolute sum of determinant terms is small.

Suppose row $v$ contains just $z$. The row label $v$ differs in one bit from one of $u,\bar u$, hence $d(y,z)\ge2$ for all $y\in Y$. Retain $S$ and outside site $j$. At $j$ equal to $1-z_j$ the projection for $v$ is missing. The preceding observation gives
$$
\sum_{y\in Y:\,y_j\ne z_j}c_y=0\quad\text{for every }j,\qquad
\sum_{y\in Y}c_y(y\oplus z)=0.
$$
The lemma also gives independence over the complex numbers, a contradiction. If row $v$ is empty choose any $z\in Y$. The same equations apply, and after removing the zero vector they force $c_y=0$ for $y\ne z$. Both choices of the bit at $j$ now have vanishing entries. Adding gives $\sum_y c_y=0$, impossible.

Place any site of $S$ last. Each slice at this site contains one special row and three others, hence at least seven words.

## Enumeration of slices and joins

The two shortened codes on seven sites have distance at least three. Disjoint balls of radius one bound their sizes by 16 and the original size by $\lfloor256/9\rfloor=28$. Starting with a singleton, extend each representative by every legal new word. Deleting one word and transporting the rest to a representative proves coverage by induction. All representatives at one size enter the extension step, including those failing the subsequent projection test.

Equivalence allows coordinate permutations and bit flips. To canonicalize a code of size at least two, try every ordered minimum-distance pair, translate the first word to zero and permute the difference to the lowest $d$ bits. Minimize the sorted integer list lexicographically. Its second entry is $2^d-1$, the least possible nonzero integer of weight at least $d$. Distance profiles only divide the search into buckets. Merging requires an actual isometry into an equal-size representative.

Test every pair of distance three in a completed slice with $L$ its difference set plus the deleted site. Both alternatives then concern only that slice. The counts before and after this test are
$$
\begin{array}{c|rrrrrrrrrr}
\text{size}&7&8&9&10&11&12&13&14&15&16\\
\text{all}&300&376&191&90&27&16&4&3&1&1\\
\text{kept}&1&17&1&5&2&8&2&3&1&1
\end{array}
$$
Flip the last bit if necessary so the left slice is no larger. Normalize it by a common isometry of the other seven sites. Run through every retained right class, all coordinate permutations and all translations. Permuted right codes differing by translation give the same search. Since both contain zero, testing translations taking a codeword to zero suffices to detect duplication. The two slices must be at mutual distance at least two on the seven sites. After the size and distance checks apply the full projection test.

## Five-site cuts

For a retained five-set $T$, fixing the outside string gives a fiber. Its contribution is the rank-one projector onto the unnormalized sum of its retained strings with their given amplitudes. Let $h$ count sets $T$ for which some fiber varies at every site of $T$. For an affine code all nonempty fibers on a given $T$ are translates of the same subspace. Thus their constant positions coincide. When $T$ is not counted, a single site separates from the other four in every fiber, which gives separability on that fixed cut after summation.

Run **node support-eight.cjs**. There are 16,530 permuted right shapes modulo translations, 80,406 admissible size and distance joins and 321 passes of the projection test. The counts include equivalent repetitions. Here $f=1$ means all coordinates vary.
$$
\begin{array}{c|r|r|r|r}
d&|C|&h&f&\text{occurrences}\\
3&16&7&1&88\\
3&16&8&1&64\\
3&16&10&1&152\\
3&16&21&0&8\\
4&14&0&1&1\\
4&16&0&1&8
\end{array}
$$
At distance three the program checks that each joined set contains zero, has size 16 and is closed under XOR. Undoing translations gives the asserted affine space. A constant coordinate forces a pure single site. Excluding it leaves $h\le10$ and at least $56-10=46$ separable cuts. Distance four appears incidentally in these joins. The slice-size lemma used a pair at distance three, so no coverage at distance four is inferred from the table.

## A stronger exclusion for ordinary resistance

Work with a normalized linear representative $R$ having no constant coordinate. For each five-set $T$ write $U$ for its complement and $R_T$ for the subspace of words supported inside $T$. We count two kinds of witnesses, denoted by $a$ and $b$ below.

### A vanishing off-diagonal entry

Count $T$ in $a$ if $U\in R$ as a mask and $R_T=\{0,D\}$ with $|D|\le4$. Only differences $D$ can contribute off the diagonal on $T$. Remove $j\in T\setminus D$ and set $L=T\setminus\{j\}$. Projection onto $L$ has dimension at most three since it kills $U$. For $|D|=4$ it cannot contain all 16 mixtures. For $|D|=3$ the one coordinate in $L\setminus D$ varies, so each of its two fixed slices has at most four projections, fewer than eight. The PPT test forces every entry with difference $D$ on $L$ to vanish.

Projection onto $L$ has kernel exactly $\{0,U\}$. Indeed its kernel is supported on the four sites $U\cup\{j\}$ and two distinct nonzero words there of weight at least three would differ at most twice. Consequently $x_L$ determines $x_j$. In tracing out $j$ each potentially nonzero off-diagonal entry of this type has just one possible value of the traced bit. Its vanishing on $L$ therefore implies vanishing on $T$. The five-site marginal is diagonal.

### A duplicated classical label

Count $T$ in $b$ if two coordinates $i,j\in T$ agree on all of $R$ and every word of $R_T$ vanishes on both. Each fiber over the outside bits has a fixed value at $i,j$, because differences in it belong to $R_T$. Thus the marginal on $T$ has the form
$$
\sum_{\epsilon=0}^1 [|\epsilon\epsilon\rangle]_{ij}\otimes B_\epsilon,\qquad B_\epsilon\ge0,
$$
where brackets denote a vector projector. Tracing out $j$ and conditioning on $i$ recovers $B_\epsilon$. Full separability on four sites makes each such operator fully separable on the other three, since the conditioning is local. Reinserting the two classical labels proves full separability on $T$. This step uses the additional separability hypothesis.

### Certificate counts

The same program checks the two criteria on all 304 relevant joins, using bit masks for subspace membership and equality of coordinate pairs. Its final counts are
$$
\begin{array}{ccc|r}
h&a&b&\text{occurrences}\\
10&4&2&136\\
10&0&4&16\\
7&3&0&88\\
8&4&0&64
\end{array}
$$
A set could meet both tests. Using only $\max(a,b)\ge3$ proves the asserted lower bound without counting any set twice. Bit flips and permutations preserve separability and transport every witness back to the original support. All code decisions are exact. Permutations act by lookup, masks use at most eight bits and even the distance-profile sums are below $16\cdot32^4$. The program asserts the final join and witness totals. The separate check-shortened.py script verifies the ten intermediate size counts against both manuscript formats.

## Completing the distance range

For independence we give the larger-distance argument from [companion note PC-ESP-01-A192](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A192/paper.md) as well. Full separability implies the PPT assumption there. A single supported word gives a product immediately.

## A bound on the support

Let $|\psi\rangle=\sum_{x\in C}a_x|x\rangle$ in a local product orthonormal basis, with every listed amplitude nonzero. Assume $2s$ sites, $s\ge4$, minimum distance at least $s$, and positivity under every partial transpose of every $s$-site marginal. Put $M=|C|$. The real unit vectors $v_x$ with entries $(-1)^{x_i}/\sqrt{2s}$ have Gram matrix $G$ of rank at most $2s$ and off-diagonal entries $1-d(x,y)/s\in[-1,0]$. By Cauchy-Schwarz on the eigenvalues and nonnegativity of the squared norm of the vector sum,
$$
\frac{M^2}{2s}\le\operatorname{tr}(G^2)
\le M-\sum_{x\ne y}G_{xy}\le2M .
$$
Thus $M\le4s$. At equality the sum vanishes and every off-diagonal entry is zero or $-1$. Taking the inner product with each vector gives exactly one antipode. Hence the support contains the bitwise complement $\bar x$ of each word $x$.

## Diagonality at half size

Retain a set $S$ of $s$ sites. Set missing amplitudes to zero and write the retained coordinates first. An off-diagonal entry
$$
(\rho_S)_{u,v}=\sum_y a_{uy}\overline{a_{vy}}
$$
can be nonzero only for $v=\bar u$, by the distance assumption. Transposing an arbitrary subset of $S$ moves this entry to the pair obtained by flipping both endpoints on this subset. It leaves the diagonal unchanged. A nonzero entry in a positive semidefinite matrix requires both corresponding diagonal entries to be positive. Including the empty and full transposes, every one of the $2^s$ projections on $S$ must therefore occur.

For $s\ge5$ this contradicts $2^s>4s$. For $s=4$ it forces $M=16$ and each projection occurs once. But a contributing pair $uy,\bar u y$ also brings $u\bar y$ by antipodal closure. This repeats a projection. All half-size marginals are therefore diagonal.

## The rectangle and its phase constraint

Suppose two words differ on exactly $s$ sites. Write them as $x=uy,z=\bar u y$ on that split. Cancellation of their nonzero contribution requires another $y'$ with $uy',\bar u y'\in C$. The distance between $uy$ and $uy'$ forces $y'=\bar y$, uniquely. Thus both antipodes occur. Multiplying the cancellation equation by $a_z a_{\bar x}$ gives
$$
(a_xa_{\bar x})|a_z|^2+(a_z a_{\bar z})|a_{\bar x}|^2=0 .
$$
The products of amplitudes in the two antipodal pairs have opposite phases.

Any fifth word has distances at least $s$ from $x$ and $\bar x$ with sum $2s$, so both equal $s$. The same holds for $z,\bar z$. Its antipode must then be present too, and three nonzero complex numbers would have pairwise opposite phases. Thus up to bit flips and permutations the support consists exactly of
$$
0^s0^s,\quad 0^s1^s,\quad 1^s0^s,\quad 1^s1^s .
$$
Retaining $s+1$ sites while omitting some site in both groups removes every coherence. If one whole group is retained, the single site from the other group is classical because some other copy of its label has been traced out. The marginal is separable across that single-site cut. There are only $2s$ choices of the latter kind.

## Larger distances

If every distance is at least $s+1$, the same vector-sum argument gives
$$
0\le\left\|\sum_x v_x\right\|^2\le M-M(M-1)/s .
$$
Hence $M\le s+1$. Each nondiagonal marginal of size $s+1$ requires a word pair differing on exactly that set. There are at most $\binom{M}{2}$ such sets. For even $s$, appending a parity bit raises the minimum distance to at least $s+2$. With length $2s+1$, off-diagonal inner products are at most $-3/(2s+1)$, giving the sharper $M\le1+(2s+1)/3$.

In both cases at least one marginal of size $s+1$ is diagonal and hence fully separable, since
$$
\binom{2s}{s+1}=\binom{2s}{s-1}\ge\binom{2s}{2}>
\max\left\{2s,\binom{s+1}{2}\right\}.
$$
At $s=4$ the larger-distance case has $M\le4$ and at most six nondiagonal marginals. The rectangle case has at most eight, none genuinely multipartite entangled.
