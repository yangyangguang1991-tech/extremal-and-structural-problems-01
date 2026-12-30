# Majority marginals of odd qubit states and the nine-party problem

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W184 · First edition

The odd-qubit lemma assumes full separability of each majority marginal. In the nine-party example, ordinary resistance and strong resistance impose different conditions on cuts.

## Scope of the combined argument

For eleven sites the binomial counts at sizes five, six and seven are 462, 462 and 330. The cut classes add up to $154+143+33=330$. A separating cut affects strong resistance. The ordinary equality at dimension three for nine sites leaves the strong threshold between three and four. The eleven-site witness is a separate construction with its own attribution.

## Articles and computations

The notation and programs in the main text follow A184. Each article below links to its complete argument, sources and reproduction instructions.

- [A184 · Nine parties and three losses in local dimensions three and four](../../articles/PC-ESP-01-A184/README.md) · [Full text](../../articles/PC-ESP-01-A184/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A184/code/README.md)
- [A182 · Pure states at the halfway threshold for odd numbers of qubits](../../articles/PC-ESP-01-A182/README.md) · [Full text](../../articles/PC-ESP-01-A182/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A182/code/README.md)

## Main text

At nine sites the minimum dimension of a pure state resistant to three losses is three for ordinary resistance. For strong resistance we obtain the bounds three and four. We include an arbitrary-qubit obstruction and two graph-state witnesses, with a separate comparison at eleven sites.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## A finite-field stabilizer test

For $q=3,4$ use the finite field $\mathbf F_q$. For three elements use reduction modulo three. At four elements encode $0,1,\omega,\omega^2$ by $0,1,2,3$ with $\omega^2+\omega+1=0$. Addition is exclusive-or on two bits, and nonzero products add exponents modulo three. Let $\chi$ be the standard nontrivial additive character obtained from the absolute trace to the prime field. A symmetric zero-diagonal matrix $G$ gives
$$
Q(x)=\sum_{i<j}G_{ij}x_ix_j,\qquad
|\psi_G\rangle=q^{-n/2}\sum_{x\in\mathbf F_q^n}\chi(Q(x))|x\rangle.
$$
Use $X(a)|x\rangle=|x+a\rangle$ and $Z(b)|x\rangle=\chi(bx)|x\rangle$ sitewise. Then $K(u)=\chi(Q(u))X(u)Z(Gu)$ fixes this vector and $K(u)K(v)=K(u+v)$, by $Q(u+v)-Q(u)-Q(v)=u^{\mathsf T}Gv$. The average is a rank-one projection since only the identity has nonzero trace.

On retaining $S$ the surviving labels have zero entries outside $S$ and satisfy $u_S\in L_S=\ker G_{S^c,S}$. Thus $\rho_S=q^{-|S|}\sum_{u_S\in L_S}K(u)|_S$ and its rank is $q^{|S|-\dim L_S}$. The normalized projector description follows by averaging the subgroup. For a cut with side $D\subset S$ form
$$
B_D(u,v)=\sum_{i\in D}(u_i(Gv)_i-v_i(Gu)_i).
$$
If this vanishes identically on $L_S$, the restrictions commute on both sides since the complementary form is its negative. A common eigenbasis on each side diagonalizes the marginal in a product basis across the cut. Otherwise rescale $u$ so that the character of the nonzero value is nontrivial. This rescaling is essential over extension fields. Two restrictions then commute only up to a nontrivial phase and have no common eigenvector. A product vector across the cut in the joint invariant space would require just such a vector. Since every positive term in an ensemble lies in the support, nonvanishing for every cut is equivalent to genuine multipartite entanglement. Full separability is equivalent to vanishing of all the one-site forms by simultaneous local diagonalization. Compare [Makuta, Kuzaka and Augusiak, Corollary 1](https://arxiv.org/pdf/2203.16902#page=4).

## Matrices on nine sites

Read each of the following strings as a row of $G$ from left to right. The two arrays are over three and four elements, respectively.
$$
\begin{array}{c|c}
q=3&q=4\\\hline
\mathtt{001202100}&\mathtt{030220213}\\
\mathtt{000001212}&\mathtt{300210001}\\
\mathtt{100122210}&\mathtt{000133311}\\
\mathtt{201002211}&\mathtt{221010013}\\
\mathtt{002002201}&\mathtt{213102322}\\
\mathtt{212220122}&\mathtt{003020023}\\
\mathtt{122221021}&\mathtt{203030021}\\
\mathtt{011102200}&\mathtt{101122200}\\
\mathtt{020112100}&\mathtt{311323100}
\end{array}
$$
Run **node verify-109.cjs**. The script constructs kernel bases by elimination and substitutes them back into the original equations. Testing the form on basis pairs suffices by bilinearity. Test one side of each nontrivial cut by leaving out the last retained site. The cut counts are independent of the choice of orientation.

All 126 four-site marginals have kernel dimension zero and are maximally mixed. Every cut of the full state therefore has Schmidt rank greater than one. All 126 five-site marginals have kernel dimension one, so all alternating forms vanish there. All 84 six-site marginals have kernel dimension three and each local form is nonzero. Thus they are entangled. For the ternary matrix 72 have no separating cut and twelve have exactly one. With sites numbered from zero the set $\{1,2,3,4,5,6\}$ is separable across $\{1,4,5\}\mid\{2,3,6\}$. For the four-element matrix none of the $84\cdot31=2604$ cuts is separating. This supplies the strong upper bound of four.

## An eleven-site comparison and the general rank argument

The eleven-site circulant over four elements with first row $\mathtt{00012222100}$ is credited to Moritz Firsching and Goran Zuzic in [Formal Conjectures, Open Quantum Problem 35](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/OpenQuantumProblems/35.lean#L784-L797). We check its loss behavior. The program tests 462 sets each of sizes five and six and 330 sets of size seven. The dimensions of $L_S$ are zero, one and three respectively. Among seven-site marginals 154 have no separating cut, 143 have one and 33 have three. They are all entangled. This gives ordinary four-loss resistance.

More generally let $n=2s+1$, $s\ge2$, and assume a finite-field graph state has every $s$-site marginal maximally mixed. Complementary ranks then give the dimensions zero, one and three at sizes $s,s+1,s+2$. At size $s+2$, projection of the kernel to $(u_i,(Gu)_i)$ has kernel of dimension one by deleting $i$, hence image of dimension two. Each local alternating form is nonzero. This proves ordinary resistance to $s-1$ losses but does not decide all cuts.

These graph states are considered for their loss properties. For the construction of absolutely maximally entangled graph states see [Helwig](https://arxiv.org/abs/1306.2879) and for the ternary classification see [Danielsen](https://arxiv.org/pdf/1106.2428#page=6).

## Why the lower bound needs a pure-state argument

We now exclude qubits without assuming graph-state structure. The following general argument is needed at $s=4$.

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

## Consequence for loss

At a given site label the two members of every local orthogonal pair by opposite bits. The number of orthogonal row pairs at that site is at most $R^2/4$. Counting over the sites gives
$$
(s+2)\binom R2\le(2s+1)R^2/4,\qquad R\le2(s+2)/3.
$$
If any loss of $m=s-1$ sites is to leave entanglement, there must be a surviving pair for each loss set, or else the marginal is a product mixture. A pair is nonorthogonal on at most $m$ sites and can serve at most one such set. Thus $\binom R2\ge\binom Nm$. This contradicts $R<N$ and $2\le m<N/2$.

## Relation to earlier work

The question concerns loss by partial trace as in [Zhang and coauthors](https://arxiv.org/pdf/2505.06567#page=3). [Han, Zhang and Zhang](https://arxiv.org/pdf/2606.08561#page=8) discuss the scope of graph-state obstructions. [Quinta and Andre](https://arxiv.org/pdf/2610.33160#page=7) study existence with unrestricted local dimension. Here the starting pure state is arbitrary on qubits. The counting proof uses full rank without inferring maximal mixing. It does not invoke the classification of absolutely maximally entangled states. The condition $s\ge3$ is essential for the loss conclusion, as the five-cycle witnesses one-loss resistance.

At $s=4$ the bound is $R\le4$, giving at most six potential coherences for 84 loss sets. This gives the required lower bound of three. The [qutrit stabilizer analysis in PC-ESP-01-A185](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A185/paper.md) addresses a restricted class for the strong question. Neither the failure of the displayed ternary graph state nor the stabilizer obstruction excludes arbitrary qutrit pure states.

## Attribution within the study

**A182 and A184.** The common odd-qubit lemma assumes separability of every majority marginal. The three-loss witness settles ordinary resistance for nine parties and gives a bound for strong resistance.
