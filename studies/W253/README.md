# Cyclic seeds and transitive finite-order phases on seven sites

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W253 · First edition

The obstruction for fourth-root seeds is a finite case of the problem of phases with finite-order ratios. The latter argument uses a cyclotomic average and transitivity.

## Scope of the combined argument

The fourth roots form one particular group. A finite list of finite orders has a common multiple, but that multiple need not be bounded uniformly over all lists.

## Articles and computations

The notation and programs in the main text follow A253. Each article below links to its complete argument, sources and reproduction instructions.

- [A253 · Finite-order phases and transitive symmetry at maximal radius on seven qubits](../../articles/PC-ESP-01-A253/README.md) · [Full text](../../articles/PC-ESP-01-A253/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A253/code/README.md)
- [A252 · An obstruction to affine tuning from cyclic fourth-root seeds on seven qubits](../../articles/PC-ESP-01-A252/README.md) · [Full text](../../articles/PC-ESP-01-A252/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A252/code/README.md)

## Main text

For a transitive initial seed at maximal radius on seven qubits, phase ratios of finite order preclude affine cosine tuning. There is no bound on the orders. The main step is a classification of exceptional edges by cyclotomic averaging. For independent verification the fourth-root obstruction of [companion note PC-ESP-01-A252](../../articles/PC-ESP-01-A252/paper.md) and its executable checks are included below.

## Complementary coordinates and the radius bound

Work with $\mathcal G_n=\langle Z_jZ_{j+1}\ (1\le j<n),X^{\otimes n}\rangle$ and write

$$
 |\psi\rangle=2^{-(n-1)/2}\sum_x c_x|x\rangle .
$$

Here $x$ is a bit string or its support, $\bar x$ is its complement and $|x|$ is its weight. The orbit is an orthonormal basis precisely when every complementary pair satisfies

$$
 |c_x|^2+|c_{\bar x}|^2=1,\qquad \Re(\bar c_x c_{\bar x})=0 .
$$

Indeed $(|x\rangle\pm|\bar x\rangle)/\sqrt2$ over one representative per pair give the distinct common characters. Orthogonality of the orbit is equivalent by finite Fourier inversion to equal moduli in this eigenbasis, or $|c_x\pm c_{\bar x}|=1$. Each site sees all four Pauli actions up to phase. Equal absolute values of all $3n$ one-site Pauli expectations therefore give regular tetrahedra of common radius when nonzero. The radius is the length of a local Bloch vector. Orientations may differ by site. Set

$$
 S_i=\sum_{x:\ i\notin x}\bar c_x c_{x\cup\{i\}},\qquad
 \langle X_i\rangle+i\langle Y_i\rangle=2^{2-n}S_i .
$$

Local $X$ flips preserve the pair condition. Make all $\langle Z_i\rangle$ nonnegative. If they are equal then

$$
 n\langle Z_i\rangle=2^{1-n}\sum_x(n-2|x|)|c_x|^2
 \le 2^{-n}\sum_x|n-2|x||=n Z_* ,
$$

where

$$
 m=\binom{n-1}{\lfloor(n-1)/2\rfloor},\qquad
 Z_*=m/2^{n-1}=\binom{2k}k/4^k,\qquad k=\lfloor n/2\rfloor .
$$

For the sum use $(n-2j)\binom nj=n(\binom{n-1}j-\binom{n-1}{j-1})$ and telescope. Thus the radius is at most $\sqrt3 Z_*$. Equality forces $|c_x|=1$ for $|x|<n/2$ and $c_x=0$ for $|x|>n/2$. The middle layer for even $n$ is subject to the pair and marginal conditions. An aligned seed attaining this upper bound with all coordinates positive must have $S_i=m(1+i)/2$.

For odd $n$ we may arrange that all three coordinates at each site are positive when they are nonzero. First make $X,Z$ positive by local Paulis. If an odd number of $Y$ signs are negative, conjugate the whole state, making that number even. On the remaining negative sites apply $\operatorname{diag}(1,i)$, sending $(t,-t,t)$ to $(t,t,t)$. An even number of such factors preserves the pair conditions because the ratio of the two multipliers in a complementary pair is real. These operations permute the common phase coordinates up to fixed factors and possible complex conjugation. Conjugation is used to compare feasible values and is not a local unitary.

## The starting point and the symmetry assumption

[Pauwels and Gisin, Section IV](https://arxiv.org/pdf/2607.16020v2#page=5) discuss continuous tuning at a prescribed seed. We use the stronger starting requirement of [companion note PC-ESP-01-A249](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A249/paper.md). Set $n=7$. All three Pauli coordinates must equal $20\cos\theta/64$ at each site for $0\le\theta\le\pi/2$, with affine arguments of $c_x\pm c_{\bar x}$. The gauge is chosen once, by continuity. All symmetry hypotheses refer to the initial vector **after** that normalization. The upper bound is attained statically. Indeed take common unit phases on the light layers of weights $0,1,2,3$ and zero on the other layers. The three step lengths in $S_j$ are $1,6,15$. The first two can be aligned and the last placed to give $10+10i$ since $8<10\sqrt2<22$. Each successive relative angle can be chosen independently. There is no prescribed symmetry of the motion.

An equality of finite real-frequency exponential sums on this interval holds on the real line. This allows samples at multiples of $\pi$, even when the original interval ends at $\pi/2$.

## Edge identities forced by equality

Write $L=m/2$, $C=\cos\theta$, $H=\sin\theta$. Orient the starting $Z$ components positively by local $X$ operations, which permute complementary pairs. For $|x|<n/2$ call $x$ light. At the maximum bound the initial complementary phases agree on every light pair. Their slope difference $d_x$ gives $|c_x|^2-|c_{\bar x}|^2=\cos(d_x\theta)$. Summing the $Z$ expectations gives

$$
 \sum_{|x|<n/2}(n-2|x|)(\cos(d_x\theta)-\cos\theta)=0 .
$$

Combining the value and the second and fourth derivatives at zero shows that the same positive weighted sum of $(d_x^2-1)^2$ vanishes. Hence throughout any such path,

$$
 c_x=u_x e^{il_x\theta}\cos(\theta/2),\qquad
 c_{\bar x}=i\epsilon_xu_x e^{il_x\theta}\sin(\theta/2),\qquad
 |u_x|=1,\quad\epsilon_x=\pm1,\quad l_x\in\mathbb R .
$$

The center $l_x$ is the average of the two phase slopes. For a light edge $x\to y=x\cup\{j\}$ with both ends light put $a=\bar u_xu_y e^{i(l_y-l_x)\theta}$. Its contribution to $S_j$ together with the complementary edge is

$$
 \tfrac12((1+C)a+\epsilon_x\epsilon_y(1-C)\bar a)=
 \begin{cases}
 \Re a+iC\Im a&\epsilon_x=\epsilon_y,\\
 C\Re a+i\Im a&\epsilon_x\ne\epsilon_y .
 \end{cases}
$$

For odd $n=2k+1$ the remaining edges correspond to partitions of the other $2k$ sites into two $k$-sets $x,y$. The two orientations of one such partition together contribute

$$
 \frac{iH}{2}(\epsilon_y a+\epsilon_x\bar a),\qquad
 a=\bar u_xu_y e^{i(l_y-l_x)\theta}.
$$

## Finite orders without a common bound

Suppose all ratios of nonzero initial coefficients are roots of unity. Normalize the empty phase to one and write $\omega=e^{2\pi i/3}$. No symmetry is needed in this section. In one direction the 22 light values $\alpha=\bar u_xu_y$ sum to $10+10i$. Call a value exceptional when $\alpha\notin\mu_4=\{1,i,-1,-i\}$. Then precisely the following possibilities need be considered.

With zero exceptions there is one negative value $-1$ or $-i$, and all others are one or $i$. With two exceptions they are opposites. With four exceptions they split into two pairs $-a\omega,-a\omega^2$, where the two choices of $a\in\{1,i\}$ may differ. In the latter two cases every ordinary value is one or $i$.

To prove the list take a common cyclotomic field containing $i$ and all phases, and average over its automorphisms fixing $i$. Write $T$ for this average. The [Stanford notes on cyclotomic Galois groups](https://virtualmath1.stanford.edu/~conrad/121Page/handouts/cyclotomic.pdf#page=1) give the standard description by coprime power maps. Here the exponents must also be one modulo four. Split the order of a root into a power of two and an odd part $q$. If the two-part is at least eight, an exponent congruent to one plus half that two-part modulo the two-part and to one modulo the odd conductor changes the sign while fixing $i$. Such an odd exponent lifts to a unit by the Chinese remainder theorem. The average is zero. Otherwise write $\alpha=i^a\xi$ with $\xi$ primitive of order $q$. All its primitive conjugates occur equally often, giving

$$
 T(\alpha)=i^a\mu(q)/\varphi(q)
$$

by Möbius inversion on sums of all roots of orders dividing $q$. For an exception the sum of the absolute real and imaginary parts is at most $1/2$. Their signed sum reaches $1/2$ only at $-a\omega^{\pm1}$ with $a=1$ or $i$, since the only odd $q>1$ of totient two is three.

If there are $k$ exceptions then $20\le22-k+k/2$, so $k\le4$. Their sum $U$ is a Gaussian integer fixed by $T$. It satisfies

$$
 |\Re U|+|\Im U|\le k/2,\qquad
 \Re U+\Im U\equiv k\pmod 2,\qquad \Re U+\Im U\ge k-2 .
$$

These conditions exclude one and give $U=0$ for two. For three they imply $U=1$ or $i$. The three values together with $-U$ are unit numbers summing to zero. Their first and third elementary symmetric functions vanish, the third being their product times the conjugate of the first. Their monic quartic is even and they occur in opposite pairs. One of the exceptions would equal $U$, impossible. With four exceptions equality holds throughout the average bound. Write $U=-A\omega-B\omega^2$ where $A,B$ are sums of ones and copies of $i$. Since $\omega\notin\mathbb Q(i)$, we have $A=B$. Comparing both coordinates yields the required pairing. The ordinary counts follow by summing coordinates in the original identity.

## From transitivity to fourth roots

A transitive permutation group on seven sites has order divisible by seven, hence contains a seven-cycle by Cauchy's theorem. Even invariance of the ray gives vector invariance because the empty coefficient is nonzero. Relabel the sites by this cycle. Color phases by their cosets modulo $\mu_4$. The edges crossing colors are precisely the exceptions.

Write $S$ for the singleton orbit and $P,Q,R$ for the pair orbits of least masks $3,5,9$. Each direction has two edges from $S$ to each of $P,Q,R$. Deleting each of the three bits of a triple representative gives the parent multiset. Each orbit of directed edges has one representative in each direction, so the same table counts edges there.

$$
 \begin{array}{c|c}
 \text{triple mask}&\text{parents}\\\hline
 7&P,P,Q\\
 11&P,Q,R\\
 13&P,Q,R\\
 19&P,R,R\\
 21&Q,Q,R
 \end{array}
$$

If the pair colors differ, at least two exceptions issue from $S$ and at least four table rows have mixed parents, forcing more than four exceptions. A common pair color different from $S$ would already give six. Therefore all four orbits share one color.

A triple orbit of a different color gives three exceptions in the same coset. The only possibility by count is four exceptions, the fourth from the empty set. But two must be in $\omega\mu_4$ and two in $\omega^2\mu_4$, a contradiction. The empty set cannot account for just one exception either. This reduces the problem to cyclic fourth roots. Color invariance alone suffices up to this point. The rest of the proof needs actual cyclic phases.

## Reduction to three initial phase tables

Suppose the initial vector is cyclic after relabeling the sites by $0,\ldots,6$ and every nonzero phase ratio is a fourth root. Normalize $u_\varnothing=1$ and write $u_x=i^{h_x}$, $h_x\in\mathbb Z/4$. In each direction write $\delta=h_y-h_x$ on a light edge. Its initial contribution is $i^\delta$. The 22 edges in that direction have

$$
 \sum i^\delta=10+10i.
$$

The ten orbits of light words, labeled by their least bit masks with site zero least significant, are $0,1,3,5,7,9,11,13,19,21$. Of $4^9$ assignments, 24 satisfy the sum. Here are representatives under multiplying the site indices by nonzero residues modulo seven and optionally replacing $h_x$ by $h'_x=|x|-h_x$ modulo four.

$$
 \begin{array}{c|c|r}
 &\text{exponents in orbit order}&\text{size}\\ \hline
 A&0010201110&6\\
 B&0010211111&6\\
 C&0011102111&12
 \end{array}
$$

In each representative the values $0,1,2$ of $\delta$ occur 11, 10 and 1 times per direction. Call these positive real, imaginary and negative real edges. The primed transformation changes $\delta$ to $1-\delta$ and exchanges the coordinate roles. We verify below why it suffices to work with the displayed representatives.

## Integral centers from arbitrary real slopes

Average $(-1)^k S_j(k\pi)$ for $0\le k<N$ and let $N$ tend to infinity. The ten top partitions disappear. With $d=l_y-l_x$, a nonintegral difference gives zero by geometric summation on both parity subsequences. Otherwise the contribution is

$$
 \tfrac12(i^\delta-\epsilon_x\epsilon_y(-1)^d i^{-\delta}).
$$

An edge retains its value $i^\delta$ or contributes zero. Retention is equivalent, also for real slopes, to equality of its endpoint labels

$$
 \lambda_x=\epsilon_x(-1)^{|x|+h_x}e^{i\pi l_x}.
$$

The ten imaginary edges in every direction must all be retained. Contract them simultaneously. In each direction at least two positive real edges of that direction join the same two blocks as the unique negative edge, counting edges in either orientation. This finite incidence fact is checked on the 64 light vertices by **checkGraph** in the verifier. If the blocks had different labels, two positive edges would be lost, leaving at most nine. Thus every negative edge is retained and so are all positive edges. In the primed case use the actual exponents in the labels and exchange the two coordinates in the same proof.

Since the light graph is connected, all labels agree. Subtract $l_\varnothing$ as a global slope. Then

$$
 l_x\in\mathbb Z,\qquad \epsilon_x=\eta(-1)^{|x|+h_x+l_x},\qquad \eta\in\{1,-1\}.
$$

## Separating the two edge types

With $z=e^{i\theta}$ the light expression is $i^\delta F_d$, where

$$
 F_d=\begin{cases}
 C\cos(d\theta)+i\sin(d\theta)&d\text{ even},\\
 \cos(d\theta)+iC\sin(d\theta)&d\text{ odd}.
 \end{cases}
$$

The partition contribution on two triples $x,y$ is

$$
 -\frac{i\eta H}{2}i^{-(h_x+h_y)}
 \left((-1)^{l_y} z^d+(-1)^{l_x} z^{-d}\right).
$$

Under $z\mapsto-1/z$, corresponding to $\theta\mapsto\pi-\theta$, the light terms and target change sign, while the partition terms stay fixed. Thus the partitions sum identically to zero and the light terms give the whole target. Cancel the common nonzero Laurent polynomial factor $-i\eta H/2$ from the partition identity.

Each $F_d$ and each parenthesis now has **real Laurent coefficients**. Separate real and imaginary parts of the coefficients. The primed transformation replaces the light prefactor by $i\overline{i^\delta}$ and the partition prefactor by $-\overline{i^{-(h_x+h_y)}}$ since $|x|+|y|=6$ there. These operations preserve the two required coefficient identities. We can therefore use the three representatives, with no assumption on the symmetry of the integers $l_x$.

## Necessary residues on light edges

In each direction the sum of $F_d$ over imaginary edges and its signed sum on real edges both equal $10C$. The derivative $F'_d(0)=id$ gives

$$
 \sum_{\rm imaginary} d=0,\qquad
 \sum_{\rm positive}d-\sum_{\rm negative}d=0 .
$$

The real **function** part of $F_d$ has nonnegative cosine weights. For odd $d$ all weight lies at $|d|$. For even $d$ it is split equally between $|d-1|$ and $|d+1|$, adding weights when the frequencies coincide. Thus every imaginary edge has $|d|\le1$. Differences two modulo four are absent there and residues one and three have equal counts.

Let $b$ be the absolute difference on the sole negative edge. At frequencies at least three its weights must be accounted for exactly by the positive edges. For $b\le1$ all positive differences have absolute value at most one. For $b=2$ precisely one positive edge must have absolute difference two. For even $b\ge4$ the half unit at $b+1$ must come from absolute difference $b$, since $b+2$ would give a higher frequency. It also supplies the half unit at $b-1$. For odd $b\ge3$ one positive edge of absolute difference $b$ is required, except possibly when $b=3$ and two edges of absolute difference two supply the unit. The latter possibility fails because $C\sin(d\theta)$ for $|d|=3$ has a nonzero fourth sine coefficient that the positive edges cannot supply. Hence the numbers of positive and negative real edges with difference two modulo four agree and are at most one.

## Necessary residues on triples

Write $l_x\equiv p_x+2f_x\pmod4$ with $p_x,f_x\in\{0,1\}$. Within each direction group partitions by the parity of $s=h_x+h_y$ and put $v=(-1)^{\lfloor s/2\rfloor}$. In each group, substitution of $z=1$ **after** cancellation gives

$$
 \sum v(p_x+p_y)=\sum v . \tag{1}
$$

At $z=i$ the parenthesis is $2i^{-(l_x+l_y)}$. Separate the two parities of $p_x+p_y$ within each group. With $w=v(-1)^{p_xp_y}$ we obtain

$$
 \sum w(-1)^{f_x+f_y}=0 . \tag{2}
$$

Each such group must have even size. Reducing modulo four first gives the binary linear equation

$$
 \sum(f_x+f_y)\equiv \tfrac12\sum w\pmod2.
$$

The verifier solves these binary equations and checks (2) exactly on the solutions.

## Exhaustion of the finite possibilities

In the code directory run **node 159-verify.cjs**. The successive counts are

$$
 \begin{array}{l|r|r|r}
 \text{condition or enumeration}&A&B&C\\\hline
 \text{parity solutions of (1)}&2048&3572&0\\
 \text{parity representatives}&74&142&0\\
 \text{binary lifts tested}&18688&598016&0\\
 \text{lifts passing (2)}&768&10496&0\\
 \text{every pair has a choice}&344&4246&0\\
 \text{pair assignments after pruning}&3959218&175180&0\\
 \text{imaginary derivative has a lift}&3959218&88423&0\\
 \text{all derivative tests and imaginary exclusions}&6163&4&0\\
 \text{all residue conditions}&0&0&0
 \end{array}
$$

For (1) split the 35 triples into groups of 17 and 18. Store every preimage of the first partial 14-vector, then match complementary vectors from the second group. Hash collisions merely enlarge a bucket. All equalities are checked exactly. Cases A and B are reflection invariant, verified on the masks. C fails before any symmetry reduction is used. Quotient by shifts and reflection of sites and by complementing every parity, which is addition of one to every center. At fixed parity, adding two flips all high bits and negating all centers flips only the high bits on odd centers. Both preserve the conditions, so each nonempty parity class can have one high bit fixed at zero.

Try all four residues at each pair, excluding difference two on outgoing imaginary edges. Treat first the seven pairs with a negative outgoing edge. Track the directions in which a positive difference two has occurred and those in which the negative edge has already been fixed. Reject a repeated positive occurrence or one incompatible with the assigned negative edge. The remaining unknown singleton and empty-set residues cannot repair either violation.

Tabulate all $4^7$ singleton assignments by their imaginary derivative vector modulo four. For each match the real derivative in direction zero determines the empty-set residue with coefficient $-1$. Check the other derivatives and all difference counts in each direction. No assignment survives. These conditions were necessary for every real affine solution, without any a priori bound on the slopes.

## Cross-check with a second enumeration

Run **node 159-audit.cjs --compare** in the code directory. This reconstructs light edges by deletion and indexes vertices by masks. For (1) it packs each axis separately in base 32. Each digit is a signed sum of at most ten terms, so the difference of two digits has magnitude below 32 and cannot carry. All packed values fit exactly in the integer range used by JavaScript. Only after lifting does this check quotient by rotations, reflection, adding a constant and negating the centers. It compares the **sets** of canonical triple tuples with the first enumeration.

For A the common set has 768 elements. For B it has 9296. The earlier count 10496 precedes removal of stabilizers of a fixed parity pattern acting on its lifts. The second enumeration selects the exact subset of directions where the negative difference is two, then extends to pairs. It stores all $4^8$ assignments for the two bottom layers under all fourteen derivative congruences. It finds 261636 matches for A, 4140 for B and none for C. The full residue tests again leave zero. Both programs use built-in Node.js facilities. The residue implications are proved in the text, separately from the enumeration.

The second program also checks the parent table for every direction. The conclusion does not exclude nontransitive finite-order seeds or transitive seeds with irrational phase differences.

## Attribution within the study

**A252 and A253.** The fourth-root search and its stabilizer calculations test one obstruction. The cyclic seeds and the extension to transitive finite-order phases do not rule out arbitrary irrational phases.
