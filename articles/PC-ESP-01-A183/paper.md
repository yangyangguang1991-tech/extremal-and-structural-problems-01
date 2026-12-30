# Fully separable majority marginals and global product expansions

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A183

For a pure state of $2s+1$ qubits with $s\ge3$, suppose every marginal on $s+1$ sites is fully separable. We compare two bases on their common $s$ sites. Each overlap component either contains a single ray on each side or is a complete cube in two different product bases. A nonzero transition between distinct rows then forces an impossible family of parity supports. This yields a global product expansion and rules out ordinary resistance to $s-1$ losses.

## Product bases at the two middle sizes

Let $N=2s+1$, $s\ge3$, and let the full state be a pure qubit state. Assume every $(s+1)$-site marginal is fully separable. We prove it is a superposition of product rows, each pair locally orthogonal on at least $s+2$ sites. The converse follows by tracing out any $s$ sites, which removes every cross term.

For $|A|=s+1$ decompose the marginal into unit product vectors $a_j=\bigotimes_{h\in A}u_{hj}$ with positive weights $p_j$, merging equal rays. For $i\in A$ write $T=A\setminus\{i\}$ and let $a'_j$ be the restriction to $T$. The difference of purities on $T$ and $A$ is
$$
\sum_{j,k}p_jp_k(1-|\langle u_{ij},u_{ik}\rangle|^2)
                |\langle a'_j,a'_k\rangle|^2\ge0.
$$
Sum over all such inclusions. Every set on either side is counted $s+1$ times. Complementary purities are equal by purity of the full state, so all differences vanish. Distinct rows are orthogonal at least twice. If there were just one orthogonal site, deleting it would increase the purity strictly. With none, deleting any site where the rays differ does the same.

The restricted vectors are thus orthonormal. The two marginals have the same positive spectrum. Since successive one-site exchanges connect the subsets, all marginals of sizes $s,s+1$ have a common rank $R\le2^s$. The span of the $a_j$ contains only the listed product rays. Indeed any superposition with two nonzero coefficients has a mixed marginal at some site where the rays differ, since the remaining restrictions are orthogonal.

Write $B=A^c$ and expand
$$
\psi=\sum_{j=1}^R\sqrt{p_j}\,a_j\otimes b_j
$$
with orthonormal partners $b_j$, using contraction even when eigenvalues coincide. At this stage the partners need not be products. For $l\in B$ and $M^l_{jk}=\operatorname{tr}_{B\setminus\{l\}}|b_j\rangle\langle b_k|$, the matrix of $\rho_{T\cup\{l\}}$ on the old basis $a'_j$ has one-qubit blocks
$$
H^{i,l}_{jk}=\sqrt{p_jp_k}\,\langle u_{ik},u_{ij}\rangle M^l_{jk}.
$$
We will also use the product decomposition on $T\cup\{l\}$. Its restrictions to $T$ form another orthonormal basis of the same support, possibly different within repeated eigenspaces.

## A cube lemma for restricted product bases

Let $w=\bigotimes_{h\in T}w_h$ be a unit product vector in the span of the $a'_j$. Among the rows with $\langle a'_j,w\rangle\ne0$ there is a set $F\subseteq T$ of varying sites. Off $F$ all rays equal those of $w$. On $F$ there is one fixed orthogonal pair of rays at each site, and the rows realize all $2^{|F|}$ combinations once each. When $F$ is nonempty the deleted label at $i$ takes two orthogonal values according to the parity of the combination. Each ray used on $F$ has overlap with the corresponding $w_h$ strictly between zero and one in modulus.

To prove this, call a pair of complementary qubit rays an axis. For each site and every axis used there, independently choose one ray $v$ with probability $|\langle v,w_h\rangle|^2$. This defines a finite probability space for the proof. Discard deterministic variables. The remaining Boolean cube assigns positive mass to each vertex.

The event that all choices match a given row fixes a set of variables and has probability $|\langle a'_j,w\rangle|^2$. Events of positive probability are disjoint by orthogonality. Their probabilities sum to one, so their subcubes partition the cube. Adjacent vertices assigned to different rows can differ in their ray choices on only one axis. Their rows must be orthogonal there, and nowhere else on $T$. The distance condition on $A$ forces their deleted labels to be orthogonal. Connectivity and uniqueness of the orthogonal complement for qubits put all deleted labels on one axis, unless there is just one row.

Color vertices by these two labels. The monochromatic connected components are exactly the row subcubes. No square face can have three corners of one color and a fourth of the other. Three such corners would be connected and the subcube containing them must contain the fourth. Thus the sum of the four colors modulo two vanishes on each face. The difference along any fixed direction is constant, since it is unchanged by translation in any other direction. The color is consequently a constant plus the sum of a fixed subset of the variables modulo two.

Its monochromatic components fix precisely these variables. Each row fixes at most one variable per site. The variables in the sum therefore lie at distinct sites, forming $F$. At every other site the row uses a deterministic choice, necessarily the ray of $w_h$. All assignments on $F$ occur, proving the assertion. A constant coloring corresponds to $F=\varnothing$.

## Comparing two bases in both directions

For a fixed exchange $i,l$, denote the new restricted basis on $T$ by $\phi_c$, with deleted labels on $l$. Join $a'_j$ and $\phi_c$ when their inner product is nonzero. Every edge connects eigenvectors of $\rho_T$ with equal eigenvalues. Thus the probability is constant on each connected component.

Apply the cube lemma to $\phi_c$ expanded in the old basis, and to $a'_j$ expanded in the new one. On any edge the sites where the two rays differ depend only on either endpoint, because in the varying coordinates the overlaps are strictly between zero and one in modulus. Hence a single set $D$ works throughout each component. All rays off $D$ are fixed along the component. Each vertex has degree $2^{|D|}$, and the corresponding vectors on either side are orthonormal in a space of that dimension. Both sides must therefore consist of exactly that many vertices and the graph is complete bipartite. When $D$ is nonempty the two bases use different axes at every varying site and each has its own parity label.

In such a component write $\lambda$ for the probability. In the new local axes let $R_t$ denote the difference of the ray projectors at $t\in D$, and $R_l$ the corresponding reflection at the added site. Omitting the common outside factors, the marginal on the component is
$$
\frac{\lambda}{2}\left(I_D\otimes I_l+
\epsilon\left(\bigotimes_{t\in D}R_t\right)\otimes R_l\right),\qquad \epsilon\in\{1,-1\}.
$$
This follows by summing the projections of the new parity basis. In old coordinates each $R_t$ has nonzero off-diagonal entries. A flip on an odd number of sites changes the old deleted label, so the block formula forces that off-diagonal block to be zero. Flipping all of $D$ gives a nonzero block by the displayed product. Thus $|D|$ is even. Flipping $D\setminus\{t\}$ now gives a nonempty odd flip, forcing both diagonal entries of $R_t$ to vanish. Hence the only nonzero off-diagonal blocks in the component link opposite corners. Different components cannot couple since each new row lies in just one old component.

## Propagation of one nonzero block

Suppose $H^{i,l}_{jk}\ne0$ for $j\ne k$. The two rows on $A$ differ exactly by complementary rays at the nonempty even set $D\subseteq A\setminus\{i\}$, and $M^l_{jk}\ne0$. For any $h\in A\setminus D$, changing the deletion from $i$ to $h$ keeps this block nonzero because those labels agree. The new component has the very same varying set, since it is determined by where $j,k$ differ. Fix $t\in D$. Flip the old restricted bit $t$ in both opposite corners. Restoring the old parity label at $h$ gives two new rows obtained from $j,k$ by flipping exactly $\{t,h\}$. They too are opposite corners, so their matrix $M^l$ is nonzero and the argument repeats.

Thus all flips across the complete bipartite graph with sides $D$ and $A\setminus D$ are available. Two such flips through a common intermediate site give a flip within one side. Every even flip follows, producing $2^s$ rows in the original $A$ and forcing $R=2^s$.

At that rank every $(s+1)$-site support has a parity basis. To see this for arbitrary $A$, label each pair of orthogonal rays separately by opposite bits at each site. The $2^s$ strings are distinct and form an independent set of half the vertices of the $(s+1)$-cube. Regularity puts all edges across the two halves. Connectivity then makes the set a whole parity class. If two axes were used at a site, reversing the labels on just one would change only a proper nonempty subset of parities. This contradicts the same parity-class property after relabeling. Thus each site uses a single axis.

## Excluding full parity supports

At each $(s+1)$-set $A$ take the tensor product of the differences of its two ray projectors at each site, with the identity elsewhere. Choose the sign so that this reflection $P_A$ fixes $\psi$, possible by parity. For distinct $A,C$ the unitary $(P_AP_C)^2$ is supported on $A\cap C$, a set of size at most $s$. It fixes the pure state and the marginal there is full rank, so it is the identity. Thus the reflections commute, and the square of each overlapping pair of local factors is scalar. For real unit vectors $u,v$, the Pauli identity
$$
(u\cdot\sigma)(v\cdot\sigma)=(u\cdot v)I+i(u\times v)\cdot\sigma
$$
shows their axes must be parallel or perpendicular. We can therefore choose a common local Pauli frame at each site.

Let $G_X$ consist of the elements supported in $X$ of the group generated by these signed Pauli strings. Every element fixes the state, the group excludes $-I$, and the orders are powers of two. A nonidentity element needs at least $s+1$ sites by full rank. If $|X|\ge s+1$, complementary rank gives $\operatorname{rank}\rho_X=2^{N-|X|}$. The group average is a projector whose range contains this support and whose trace is $2^{|X|}/|G_X|$. Hence
$$
|G_X|\le 2^{2|X|-N}.
$$
On an $(s+1)$-set there is exactly one nonidentity element. On an $(s+2)$-set we have at least $s+2$ such distinct generators plus the identity and at most eight elements, forcing $s\le5$.

Weight parity adds under multiplication of commuting Pauli strings, because overlap on unequal nonidentity axes occurs an even number of times. This excludes every remaining case.

- At $s=3$ all generators have even weight. On five sites the identity and the five weight-four elements exhaust the subgroup, contradicting its power-of-two order.
- At $s=4$ a six-set contains six weight-five elements. Weight parity is a surjective homomorphism on that subgroup, requiring at least twelve elements, above eight.
- At $s=5$ all weights are even. An eight-set has 28 elements of weight six and subgroup order at most 32, leaving at most three of weight eight. A nine-set therefore has exactly 84 of weight six and at most 27 of weight eight. Including the identity gives an order from 85 through 112, containing no power of two.

## Recovering the global rows

The full-rank contradiction rules out every nonzero off-diagonal block. Fix $A$. For each $l\in B$, the diagonal blocks of an exchanged marginal are $p_j\operatorname{tr}_{B\setminus\{l\}}[b_j]$, with $[b_j]=|b_j\rangle\langle b_j|$. Their ranks sum to $R$ and there are $R$ nonzero blocks, so every block has rank one. As this holds at each $l$, every Schmidt partner is a product vector.

For every other $(s+1)$-set the restricted global rows span a space containing the marginal support, which has rank $R$. They must therefore be independent and lie in this support. By the initial product-ray description they are exactly its listed rays. Every pair is orthogonal twice in every $(s+1)$-set, so at most $s-1$ sites globally can be nonorthogonal.

## Consequence for loss

At a given site label the two members of every local orthogonal pair by opposite bits. The number of orthogonal row pairs at that site is at most $R^2/4$. Counting over the sites gives
$$
(s+2)\binom R2\le(2s+1)R^2/4,\qquad R\le2(s+2)/3.
$$
If any loss of $m=s-1$ sites is to leave entanglement, there must be a surviving pair for each loss set, or else the marginal is a product mixture. A pair is nonorthogonal on at most $m$ sites and can serve at most one such set. Thus $\binom R2\ge\binom Nm$. This contradicts $R<N$ and $2\le m<N/2$.

## Relation to earlier work

The question concerns loss by partial trace as in [Zhang and coauthors](https://arxiv.org/pdf/2505.06567#page=3). [Han, Zhang and Zhang](https://arxiv.org/pdf/2606.08561#page=8) discuss the scope of graph-state obstructions. [Quinta and Andre](https://arxiv.org/pdf/2610.33160#page=7) study existence with unrestricted local dimension. Here the starting pure state is arbitrary on qubits. The counting proof uses full rank without inferring maximal mixing. It does not invoke the classification of absolutely maximally entangled states. The condition $s\ge3$ is essential for the loss conclusion, as the five-cycle witnesses one-loss resistance.

The proof in the [parallel treatment PC-ESP-01-A182](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A182/paper.md) removes global product terms and uses a weighted sum over partners. The two proofs share the cube lemma and reflection count. See [Neven, Martin and Bastin](https://arxiv.org/abs/1809.00622) for a different regime in which one loss destroys entanglement.
