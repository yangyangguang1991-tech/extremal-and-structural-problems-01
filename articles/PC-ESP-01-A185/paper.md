# Four types of nine-qutrit graph states and strong resistance among stabilizer states

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A185

For $1\le m\le n-2$ a pure qutrit stabilizer state can be strongly resistant to $m$ losses exactly at
$$
(n,m)=(4,1),\ (5,1),\ (7,2).
$$
At each of these parameters the solutions are precisely the absolutely maximally entangled (AME) stabilizer states, meaning that every marginal on at most $\lfloor n/2\rfloor$ sites is maximally mixed. The proof uses the published count of four ternary extremal code classes at length nine. We verify their representatives, distinguish them by an explicit equivalence test and count their separating cuts.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## Local alternating forms

First let the local dimension be a prime $p$. Ignore phases and label a Pauli product by $(x,z)\in\mathbf F_p^{2n}$ using shifts and diagonal phases. The stabilizer labels of a pure stabilizer state form a totally isotropic $n$-dimensional space $L$. Let $L_U$ be the labels supported in $U$ and let $g(U)=\dim L_U$. With the correct phases restored, the stabilizer average and complementary ranks give
$$
\rho_U=p^{-|U|}\sum_{v\in L_U} P_v|_U,\qquad
\operatorname{rank}\rho_U=p^{|U|-g(U)},\qquad
g(U)-g(U^c)=2|U|-n.
$$
Indeed the normalized subgroup average is the projection onto the common invariant space and only the identity has nonzero trace.

On $V=L_U$, let $a_i,b_i$ be the two local coordinate functionals and $W_i$ their span. Define $\beta_i=a_i\wedge b_i$, so $\beta_i(u,v)=a_i(u)b_i(v)-a_i(v)b_i(u)$. The total form is zero. Across a cut with side $D$, separability is equivalent to $\sum_{i\in D}\beta_i=0$. Vanishing gives commuting restrictions on each side and a product eigenbasis across that cut. Nonvanishing gives two restrictions commuting only up to a nontrivial phase. No product across the cut can lie in the support because its local factor would be a simultaneous eigenvector of both restrictions. Every positive term of a pure decomposition belongs to the support, so ruling out every cut rules out even biseparable mixtures. Full separability is equivalent to all one-site forms vanishing by simultaneous sitewise diagonalization. See [Makuta, Kuzaka and Augusiak, Corollary 1](https://arxiv.org/pdf/2203.16902#page=4).

## Minimum support and a length obstruction

Put $s=n-m$ and $r=n-2m$. A nonidentity stabilizer of weight at most $m+1$ would allow us to lose all but one site $i$ of its support and complete the loss set outside the support. Every surviving stabilizer then overlaps that one only at $i$ or nowhere. Its label at $i$ must be symplectically orthogonal to a fixed nonzero vector. In two dimensions this forces all labels onto one line and makes the marginal separable across that site. Thus all marginals through size $m+1$ are maximally mixed. Complementary rank gives $n\ge2m+2$ and $g(S)=r$ for every $s$-set $S$. For $r=2,3$ this already implies AME.

Suppose $r\ge4$. All $W_i$ on $L_S$ are planes, since genuine entanglement forbids a zero one-site form. Removing $i$ restricts to the annihilator of $W_i$. By full separability each other $W_j$ restricts there to dimension at most one. Therefore $W_i\cap W_j\ne0$. Put $U=S^c\cup\{i,j\}$. The rank identity gives
$$
g(U)=4-\dim(W_i+W_j)\ge1.
$$
Every $(m+2)$-set occurs this way. Nonzero labels there have full support on the set, so projection to each local coordinate pair is injective. If $g(U)\ge2$ it is two and gives a nonzero local form, impossible since $m+2\le s-1$ and the marginal is fully separable. Thus each such set has a unique stabilizer line.

When two such sets differ by one exchange, their union has size $m+3\le s-1$. Its marginal is fully separable, making the local directions agree on their intersection. Connectivity under exchanges fixing a site gives a common direction there for all minimum weight labels containing that site. In the resulting scalar coordinates their span is a linear code of distance $m+2$. Fix $m+1$ sites. Extending them by each further site gives $s-1$ independent words because each added coordinate is unique. Puncturing $m+1$ positions is injective, so the dimension equals $s-1$. In a parity-check matrix with $m+1$ rows any $m+1$ columns are independent. Quotient by $m-1$ columns. The other $s+1$ give distinct lines in dimension two, so $s\le p$. This contradicts $s=m+r\ge5$ at $p=3$.

## The two small values of the excess

Assume $p=3$ and $r=2$ or $3$. In an AME stabilizer state $g(S)=r$ and $g(S\setminus\{i\})=r-2$. Thus every local form on $S$ is nonzero, and the next marginal is fully separable since its stabilizer dimension is at most one. The full state is genuinely multipartite entangled by maximal mixing on the smaller sides. This proves ordinary resistance. The strong condition is exactly that the forms on each $S$ have no nonempty proper zero-sum subfamily.

For $r=2$ the forms are nonzero ternary scalars. If $s>3$, two opposite terms or three identical terms give a proper zero sum. Thus $s=m+2=3$ is necessary and sufficient. This gives $(4,1)$.

For $r=3$ the forms are vectors in dimension three. Their radical lines are $L_{S\setminus\{i\}}$. Two equal lines would support a nonzero label on at most $s-2=m+1$ sites. The forms are therefore pairwise nonproportional. At $s=4,5$ every cut has a side of size at most two and no such side can sum to zero. These are $(5,1)$ and $(7,2)$.

For $s\ge7$ the forms must span three dimensions since a plane contains only four lines. Normalize three independent vectors to the coordinate basis. Reserve one other vector as the final negative sum of the prefix and sort the remaining vectors by ternary encoding. Starting with the three basis vectors, keep the set $H$ of all subset sums, including zero. Append a nonzero vector $v$ only if it is new and $-v\notin H$, then replace $H$ by $H\cup(H+v)$. This tests exactly the prohibition of repeated vectors and of a nonempty zero sum in a proper prefix. Opposite vectors are automatically excluded. The numbers of prefixes at lengths three through seven are $1,16,75,51,0$. In every six-term prefix the negative of the total is already present. No seventh distinct completing vector exists. This finite test leaves only $s=6$, or nine sites.

## Checking all four classes at nine sites

The nine-site label space is a self-dual additive code over $\mathbf F_9$ with minimum weight five. The lower bound is AME and a five-site subsystem has stabilizer dimension one. Identify the two ternary coordinates at a site with the two scalar coordinates of a field element. The trace symplectic pairing agrees up to a common nonzero scalar. The equivalence uses permutations and local symplectic changes, preserving all the cut tests. [Danielsen's classification](https://arxiv.org/pdf/1106.2428#page=6) gives exactly four classes. We use the four matrices from [Danielsen's graph representation](https://arxiv.org/pdf/0801.3773#page=14) with zero diagonal and labels $(x,Gx)$. The matrices are supplied in **qutrit-graphs.cjs**, in order.

Each has weight enumerator
$$
1+252y^5+1176y^6+3672y^7+7794y^8+6788y^9.
$$
All 126 five-site subgroups have three elements and all 84 six-site subgroups have 27. Test every one of the 31 unordered cuts of each six-set. For the first two matrices 72 six-sets have no separating cut and twelve have one. For the last two the counts are 18 and 66. Every separating cut is three against three. The following short witnesses specify each side by its binary mask, with site zero the least significant bit. Strings list sites zero through eight from the left.
$$
\begin{array}{rr|ccc}
C&D&x_1&x_2&x_3\\\hline
35&88&220210000&010201000&120000100\\
11&84&012100000&120010000&010000100\\
14&97&121100000&111001000&210000100\\
14&81&101100000&212010000&110000100
\end{array}
$$
In each row the three labels vanish off the union of the masks, span 27 vectors and have zero restricted symplectic products on both masks. This suffices to exclude the strong condition in each representative.

### A direct check of inequivalence

Different failure counts already distinguish the two pairs of classes. Within each pair enumerate all $9!$ permutations and retain those taking the collection of failed unordered cuts to the other collection. This leaves 432 permutations for the first pair and 54 for the second. Write $G$ for the first adjacency and $H$ for the second pulled back by such a permutation. A local label transformation with diagonal blocks $A,B,C,D$ must satisfy
$$
C+DG=H(A+BG),\qquad A_{ii}D_{ii}-B_{ii}C_{ii}=1\quad(0\le i<9).
$$
Indeed the first equation says the transformed graph lies in the target graph, and the determinants make each local transformation symplectic and invertible. Reduce the 81 linear equations in 36 unknowns modulo three. The first pair always gives nullity zero. The second always gives nullity one, and neither nonzero scalar choice satisfies all nine determinant conditions. This checks that the four examples are distinct in the required equivalence. Completeness still uses Danielsen's published class count.

## Positive examples and reproduction

Run **node qutrit-graphs.cjs**. Besides the two finite checks it verifies the four-site matrix with rows $\mathtt{0110},\mathtt{1001},\mathtt{1002},\mathtt{0120}$ and the five- and seven-site circulants with first rows $\mathtt{01001}$ and $\mathtt{0110011}$. Enumerating all $3^n$ labels checks AME and every relevant cut. The numbers of target marginals are four, five and twenty-one respectively, all passing. Thus the three allowed parameter pairs are attained.

The [nine-site comparison in PC-ESP-01-A184](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A184/paper.md) also gives a strong four-dimensional example. The argument here only excludes qutrit stabilizer states for that strong parameter. It cannot exclude a general qutrit pure state.
