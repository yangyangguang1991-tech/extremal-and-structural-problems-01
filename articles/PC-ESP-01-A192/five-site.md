# Sharp five-site bounds for sparse eight-qubit states

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · ESP-01 · PC-ESP-01-A192

**Abstract.** We count the five-site marginals of an eight-qubit pure state whose basis support has minimum distance at least four and whose four-site marginals are positive under every partial transpose. At most two of the 56 marginals are genuinely multipartite entangled. At least 48 are fully separable. Both bounds are sharp, with different extremizers. At distances of at least five we determine exactly which marginals are genuinely entangled, including the amplitude condition when two pairs give the same set of five sites.

## 1. Setting and conclusion

Choose one orthonormal basis on each qubit. Write the state as a unit vector $\sum_{x\in C} a_x|x\rangle$ with $C\subseteq\{0,1\}^8$ and $a_x\ne0$. Distance means Hamming distance. A five-site marginal is genuinely multipartite entangled if it is outside the convex hull of pure states that factor across some nontrivial cut of the retained sites. The cut may vary among the summands. Full separability requires a mixture of products of single-qubit states.

**Theorem.** Assume that all distinct words are at distance at least four and that every four-site marginal stays positive semidefinite after transposition on any subset of its sites. Then every four-site marginal is diagonal. If a distance-four pair occurs, exactly eight five-site marginals fail full separability and none is genuinely multipartite entangled. Otherwise at most two five-site marginals are nondiagonal. The criterion in Section 4 decides genuine entanglement for each of them.

The assumptions apply in particular when every four-site marginal is fully separable and the stated basis exists. Thus the strong resistance condition of [Zhang, Han, Shi and Zhang, Definition 2](https://arxiv.org/pdf/2505.06567#page=3) fails at three losses in this class. No restriction on states of smaller support distance follows.

## 2. Vanishing of the four-site coherences

Put $M=|C|$ and $v_x=((-1)^{x_i})_{i=1}^8/\sqrt{8}$. In the Gram matrix $G$ every off-diagonal entry is in $[-1,0]$. The rank bound, the inequality $t^2\le -t$ on this interval and the squared norm of the sum give
$$
 M^2/8\le\operatorname{tr}(G^2)\le M-\sum_{x\ne y}G_{xy}\le 2M.
$$
Hence $M\le16$. Equality requires $\sum v_x=0$ and all inner products of distinct vectors to be zero or $-1$. Pairing with each $v_x$ shows that every word then has its complement in $C$.

Write a word as $uy$ with four visible and four traced bits. A nonzero off-diagonal entry must connect $u$ to $\bar u$, since each contributing pair has a common hidden suffix. Partial transpose on any set of visible sites flips those bits in both indices and preserves the diagonal. A nonzero off-diagonal element in a positive matrix forces both diagonal elements to be positive. All sixteen visible words would therefore occur. This forces equality above and exactly one occurrence per visible word. But a contributing pair $uy,\bar u y$ would also bring $u\bar y$ by complementation, a contradiction.

## 3. A distance-four pair

Suppose $uy$ and $\bar u y$ occur. The corresponding matrix element must cancel. A second contribution must have hidden label $\bar y$, because its first word is at distance at least four from $uy$. Thus all four corners occur. The identity
$$
 a_{uy}\overline{a_{\bar u y}}+a_{u\bar y}\overline{a_{\bar u\bar y}}=0
$$
forces the products of the coefficients in the two complementary pairs to have opposite phases. Any further word is at distance four from each corner, since its distances to complementary words sum to eight. The same cancellation forces its complement to occur. Three nonzero complex products cannot have pairwise opposite phases. This proves that there are just four words.

Up to permutations and bit flips the support is $\{0^4,1^4\}\times\{0^4,1^4\}$. If at least one site of each block is lost, the marginal is diagonal. Keeping a whole block and a single bit of the other yields a mixture indexed by this bit. Each conditional vector on the whole block is a superposition of $0^4$ and $1^4$ with both coefficients nonzero, hence entangled by its Schmidt rank. Projecting the single bit locally could never create such a conditional state from a fully separable one. All eight such marginals are therefore entangled, yet separable across the single-bit cut. Equal magnitudes $1/2$ and one negative sign on the four corners realize the hypotheses. On retaining a block the two cross terms cancel, and every other four-site choice gives a diagonal marginal.

## 4. Distances at least five

For any three words the sum of their three distances is even and at most sixteen, since each bit contributes zero or two. The only possibility is $5,5,6$. With four words, each pair belongs to two triples, so the sum of the six distances is 32. Each bit contributes at most four, forcing two zeros and two ones in every column. Consequently the bitwise sum modulo two is zero. A fifth word is impossible, as completing the same triple would give the same fourth word. Opposite edges on four words have the same difference vector. For two, three or four words there are therefore at most two distinct distance-five difference vectors. For a singleton there are none.

On five sites the restrictions are distinct since only three bits are hidden. A surviving off-diagonal pair differs exactly on the retained set. Its entry is the product of one coefficient and the conjugate of the other. With at most three words this forces genuine multipartite entanglement. Indeed, a product across any cut contributing to this entry requires both crossed words by factorization of its coefficients. These would require four distinct visible words. A positive mixture cannot supply a missing word because its diagonal entry is zero.

For four words and a surviving pair, the opposite pair survives too. Label the pairs $x,y$ and $z,w$ and set $A=|a_xa_y|$, $B=|a_za_w|$. The two pairs have different hidden labels, since a third visible string cannot differ from both complementary strings in all five places. The visible words form a rectangle across the sites where $z$ agrees with $x$ and those where it agrees with $y$. On this split, $x,y$ are opposite corners, as are $z,w$.

**Criterion.** The marginal is genuinely multipartite entangled exactly when $A\ne B$. In any biseparable decomposition absorb the weights into the vectors $c$. A term contributing to the $x,y$ entry requires the other two corners. Factorization gives $|c_xc_y|=|c_zc_w|$ for that term. Thus
$$
 A\le\sum_c |c_xc_y|\le\sum_c |c_zc_w|\le\sqrt{\rho_{zz}\rho_{ww}}=B.
$$
Exchanging the pairs yields equality. Conversely, if $A=B$, choose a unit complex number $\lambda$ with $\lambda^2 a_za_w=a_xa_y$. Across this cut the two coefficient matrices
$$
 \begin{pmatrix}a_x&\pm\lambda a_z\\ \pm\lambda a_w&a_y\end{pmatrix}
$$
have rank one. The equal mixture of their pure-state projectors cancels the cross terms between the pairs and reproduces the marginal.

**Attainment.** Give the words $00000000$, $11111000$ and $11000111$ equal amplitudes $1/\sqrt3$. Their distances are five, five and six. The two distinct five-site differences give genuinely multipartite entangled marginals. All other five-site marginals and every four-site marginal are diagonal.

## Reproduction

Run **python -B supports.py** with Python 3.10 or later. The independent integer check translates a word to zero and enumerates every support at distance at least five without a cardinality cutoff. It also tests all 70 four-site and 56 five-site choices for the signed rectangle. The count of 1,214 supports includes the singleton and keeps the coordinates labelled.
