# The obstruction to resistance to two losses in seven-qubit pure states

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A179

Every pure seven-qubit state with fully separable four-site marginals is a superposition of at most two product rows. In particular it cannot remain entangled after every two-site loss. We derive this from the odd-size product expansion below and give a qutrit example proving that the least dimension is three under either definition.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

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

## Removing a product partner

If any partner $b_j$ is a product with factors $v_l$, the resulting global product term is a Schmidt term at every middle cut. Indeed projection on $a'_j$ on $T$ leaves just that term, so the conditional ray on each outside site $l$ is $v_l$. In the product decomposition of $\rho_{T\cup\{l\}}$ every restricted row overlapping $a'_j$ must have label $v_l$, since a positive mixture with rank one uses only that ray. Expanding $a'_j$ in the new restricted basis now puts $a'_j\otimes v_l$ in the enlarged support. It is a product, so it is one of the listed rows. Contraction with it keeps exactly the original term on the remaining sites. A sequence of exchanges proves the assertion for all cuts.

Remove this term and normalize the remainder if nonzero. At every cut the deletion removes one summand of the marginal, preserving separability and reducing the rank by one. If this process exhausts the state, the original expansion has $R$ global product terms. At each cut their restrictions give the $R$ listed rays, since the successive deletions take subsets of each original orthogonal decomposition. Each pair is orthogonal twice on every $(s+1)$-set and hence can have at most $s-1$ nonorthogonal sites overall. It remains to exclude a nonzero residual pure state with no product partner at any of the cuts. Use the same notation for that residual state.

## A cube lemma for restricted product bases

Let $w=\bigotimes_{h\in T}w_h$ be a unit product vector in the span of the $a'_j$. Among the rows with $\langle a'_j,w\rangle\ne0$ there is a set $F\subseteq T$ of varying sites. Off $F$ all rays equal those of $w$. On $F$ there is one fixed orthogonal pair of rays at each site, and the rows realize all $2^{|F|}$ combinations once each. When $F$ is nonempty the deleted label at $i$ takes two orthogonal values according to the parity of the combination. Each ray used on $F$ has overlap with the corresponding $w_h$ strictly between zero and one in modulus.

To prove this, call a pair of complementary qubit rays an axis. For each site and every axis used there, independently choose one ray $v$ with probability $|\langle v,w_h\rangle|^2$. This defines a finite probability space for the proof. Discard deterministic variables. The remaining Boolean cube assigns positive mass to each vertex.

The event that all choices match a given row fixes a set of variables and has probability $|\langle a'_j,w\rangle|^2$. Events of positive probability are disjoint by orthogonality. Their probabilities sum to one, so their subcubes partition the cube. Adjacent vertices assigned to different rows can differ in their ray choices on only one axis. Their rows must be orthogonal there, and nowhere else on $T$. The distance condition on $A$ forces their deleted labels to be orthogonal. Connectivity and uniqueness of the orthogonal complement for qubits put all deleted labels on one axis, unless there is just one row.

Color vertices by these two labels. The monochromatic connected components are exactly the row subcubes. No square face can have three corners of one color and a fourth of the other. Three such corners would be connected and the subcube containing them must contain the fourth. Thus the sum of the four colors modulo two vanishes on each face. The difference along any fixed direction is constant, since it is unchanged by translation in any other direction. The color is consequently a constant plus the sum of a fixed subset of the variables modulo two.

Its monochromatic components fix precisely these variables. Each row fixes at most one variable per site. The variables in the sum therefore lie at distinct sites, forming $F$. At every other site the row uses a deterministic choice, necessarily the ray of $w_h$. All assignments on $F$ occur, proving the assertion. A constant coloring corresponds to $F=\varnothing$.

## From a mixed partner to all even flips

Orthogonality after deletion implies $\operatorname{tr}_l(\rho_{T\cup\{l\}}^2)=\rho_T^2$, by squaring in the product basis before deleting $l$. Take the diagonal entry at $a'_j$ using the block formula. With $\sigma_{jl}=M^l_{jj}$ one obtains
$$
p_j^2(1-\operatorname{tr}\sigma_{jl}^2)
=\sum_{k\ne j}p_jp_k |\langle u_{ik},u_{ij}\rangle|^2
  \|M^l_{jk}\|_{\mathrm{HS}}^2 .
$$
For fixed $A,j$ choose $l$ making the left side positive. Such a site exists since $b_j$ is not a product. The left side is independent of the deleted site $i$.

Let $K$ consist of $k\ne j$ with $M^l_{jk}\ne0$ and at least one nonorthogonal site with $j$ on $A$. For any such site $i$, the block $H^{i,l}_{jk}$ is nonzero. Hence some product row in the new decomposition on $T\cup\{l\}$ restricts to a vector $w$ overlapping both $a'_j$ and $a'_k$. The cube lemma shows that at every site of $A$ the rays of $j,k$ either coincide or are orthogonal. In particular the deleted labels coincide since they are nonorthogonal. Let $D_k$ be the orthogonal sites. They are contained in the varying set $F$ furnished by the lemma. The parity rule supplies all rows obtained by flipping an even number of sites of $F\cup\{i\}$ from $j$, where a flip replaces a ray by its orthogonal complement. This argument can be repeated for every $i\notin D_k$, with $F$ allowed to change.

Put $c_k=p_jp_k\|M^l_{jk}\|_{\mathrm{HS}}^2$. The displayed identity says $\sum_{k\in K:\ i\notin D_k}c_k$ is the same positive number for all $i$. Hence the complementary sum over $i\in D_k$ is constant as well. It is positive since $K$ is nonempty and each $D_k$ contains at least two sites. Thus the $D_k$ cover $A$.

Given distinct $h,t\in A$, choose $k$ with $h\in D_k$. If $t\notin D_k$ delete $i=t$. If $t\in D_k$ delete any $i\notin D_k$, which exists by the definition of $K$. In either case the available even flips include $\{h,t\}$. The starting row was arbitrary, so all even flips are present. These give $2^s$ distinct rows in fixed local bases. This saturates the rank bound and forces a parity basis on every $A$. We obtain full rank on every $s$-set, without any assertion of equal probabilities.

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

## The seven-site endpoint

Set $s=3$ in the argument above. In fact $R\le2$. Three rows would require at least fifteen local orthogonal pairs counted with multiplicity, since each pair is orthogonal at five or more sites. A qubit supports at most two of the three pairwise orthogonalities, giving only fourteen occurrences. Thus the four-site separability requirement permits at most two global rows. A single surviving coherence cannot serve all 21 possible losses of two sites.

For the upper bound use the rows indexed by $x\in\mathbf F_7$ with entry $(x-t)^3$ in column $t\in\mathbf F_7$. The three values $0,1,6$ label an orthonormal basis. Rows $x\ne y$ agree at $2x-y$ and $2y-x$ by the cube roots of unity modulo seven. This map has determinant three, is invertible and commutes with swapping the indices, so each unordered column pair occurs exactly once. Assign amplitude $1/\sqrt7$ to each row. The equality $f(3,3)=7$ also appears in [Chee, Zhang and Zhang, Proposition 6, p. 815](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf#page=4).

Three losses kill the cross terms. Two losses preserve exactly one pair, whose restrictions are orthogonal at each of the five remaining sites. The larger side of any cut contains at least three sites, so the row restrictions there are orthonormal. In a product vector across that cut in the row span, nonzero coefficients on both witnesses would give two nonzero collinear vectors on projecting onto the two larger-side labels. Their actual smaller-side factors are orthogonal. Every positive term of a biseparable mixture lies in the support, hence would give zero at the witness matrix element. This excludes biseparability. The same projection argument for the full state uses a witness pair differing on any prescribed smaller-side site. Thus the ordinary and strong minima are both three.

## Relation to earlier work

The question concerns loss by partial trace as in [Zhang and coauthors](https://arxiv.org/pdf/2505.06567#page=3). [Han, Zhang and Zhang](https://arxiv.org/pdf/2606.08561#page=8) discuss the scope of graph-state obstructions. [Quinta and Andre](https://arxiv.org/pdf/2610.33160#page=7) study existence with unrestricted local dimension. Here the starting pure state is arbitrary on qubits. The counting proof uses full rank without inferring maximal mixing. It does not invoke the classification of absolutely maximally entangled states. The condition $s\ge3$ is essential for the loss conclusion, as the five-cycle witnesses one-loss resistance.

The proof specializes the [odd-size argument in PC-ESP-01-A182](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A182/paper.md). Its final three-row count improves the rounded general rank estimate at seven sites. Run **python triples-design.py** to check all 21 pairs of columns in the positive example.
