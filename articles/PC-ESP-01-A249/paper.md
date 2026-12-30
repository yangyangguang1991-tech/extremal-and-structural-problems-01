# Cosine paths at maximal tetrahedral radius and an odd-cycle obstruction for five qubits

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A249

In the fixed Pauli model we construct cosine paths from a seed of maximum regular tetrahedral radius, with affine phases in the common eigenbasis, for six sites and for all $n\ge8$. At five sites no such affine path exists, even with arbitrary real slopes. At seven sites we exclude cyclic paths with a common center by an exact quadratic certificate, allowing arbitrary cyclic starting angles. If the phases may vary analytically, all sizes from five on admit such paths.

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

## The stronger starting condition

[Pauwels and Gisin, Section IV](https://arxiv.org/pdf/2607.16020v2#page=5) ask about tuning a prescribed elegant joint measurement. A selector solution for that point appears in [companion note PC-ESP-01-A246](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A246/paper.md). Here we ask a different question within the same group. Can the initial seed maximize the regular radius over the entire orbit model while every local vector is multiplied by $\cos\theta$ on $0\le\theta\le\pi/2$? The phases of $c_x\pm c_{\bar x}$ must be affine in $\theta$ with real slopes. This is the common character basis of the group, so choosing another ordering or fixed phases of its vectors preserves the affine requirement. The stronger starting condition is our own. The radius bound is also attained in every size under discussion by the following constructions or by the analytic paths below.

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

## The obstruction at five sites

For a fixed site add the real and imaginary parts of $S_j$ after multiplying each by its target sign. The result must be $6\cos\theta$. We compare the coefficient at $\cos\theta$ after combining equal real frequencies. Distinct exponentials are independent on any open interval by the Vandermonde determinant of their derivatives.

There are five light edges. Each contributes a signed cosine of $\alpha+d\theta$ plus a signed $C\sin(\alpha+d\theta)$, or the expression with sine and cosine exchanged. The first term contributes to the target coefficient only at $|d|=1$, the second only at $d=0$ or $|d|=2$, with the latter case carrying a factor $1/2$. The coefficient is at most one. Equality requires either $|d|=1$ in the first term or $d=0$ in the second. The contributing sine or cosine then has signed value one at zero, and the other term vanishes there.

Each of the three unordered partitions contributes a single signed $H\sin(\alpha+d\theta)$ or $H\cos(\alpha+d\theta)$. Its coefficient can be nonzero only at $|d|=2$, and is at most $1/2$. If any partition missed that slope condition the total would be at most $5+2/2=6$. Equality would force every light edge to contribute one at zero, giving a total of only five since the partition terms vanish there.

Hence $|l_x-l_y|=2$ for every two disjoint pairs. The sequence $12,34,15,23,45,12$ is an odd cycle of disjoint neighbors. Five increments of $\pm2$ cannot sum to zero. This excludes arbitrary real affine slopes and arbitrary starting phases.

## Even sizes from six on

For $n=2k\ge6$ take $l_x=0$, $u_x=u_j$ and $\epsilon_x=(-1)^{k-1-j}$ on light weight $j$. In the middle layer let $B$ run over the representatives containing the first site. Rotate the other $2k-1$ sites. All orbits have full length by coprimality with $k-1$, and there are $m/(2k-1)\ge2$ of them since consecutive and nonconsecutive subsets occur. Assign to the orbits all roots of unity of this order, writing $\omega_B$ for the assigned root. Put

$$
 c_B=i u_{k-1}e^{i\theta/2}(1+\omega_B)/2,\qquad
 c_{\bar B}=i u_{k-1}e^{i\theta/2}(1-\omega_B)/2 .
$$

Their sums and differences have unit modulus and affine phases. At each site $i$ the weighted sum $\sum_B(2\mathbf1_{\{i\in B\}}-1)\omega_B$ vanishes, because the unweighted coefficient sum is constant across orbits. The middle layer makes no longitudinal contribution. Its coefficients on sets containing $i$, and separately on sets missing $i$, sum to $iL u_{k-1} e^{i\theta/2}$. Edges into and out of this layer thus contribute

$$
 L(i\cos(\theta/2)e^{i\theta/2}+\sin(\theta/2)e^{-i\theta/2})=iLC .
$$

All other edges have opposite signs, so it suffices to arrange

$$
 \sum_{j=0}^{k-2}\binom{2k-1}j\bar u_j u_{j+1}=L .
$$

Their arguments are independent. The attainable resultant lengths of free vectors run from the positive part of the largest length minus the sum of the others to their total, by the triangle inequality and induction combining two vectors. Here the largest length is $m(k-1)/(k+1)\ge L$. Its excess over the next is $4m(k-1)/((k+1)(k+2))\le L$, proving feasibility.

## Odd sizes with a common center

Subtract any common center by a global phase. Then $l_x=0$. For each omitted site $j$ write $P_-$ for the sum of $\bar u_xu_y$ on its light edges with different signs, $P_+$ for that sum on edges of equal signs, and $W$ for the sum of $\epsilon_y\bar u_xu_y$ over all **ordered** top partitions. The edge formulas and independence of $1,C,H$ give the exact test for $S_j=L(1+i)C$,

$$
 P_-=L,\qquad P_+=iL,\qquad W=0 .
$$

## A cut on the top orbits for odd $n\ge11$

Let $n=2k+1$ with $k\ge5$. Use signs constant on each layer and phases constant on each layer below the top. Cyclic translation on $k$-sets has full orbits by coprimality. There are $A=m/(k+1)$ orbits. From one representative of each draw an arc to the orbit of every disjoint $k$-set, retaining loops and multiplicity. The adjacency matrix is symmetric since all orbit lengths agree. Its row sums are $k+1$. For each omitted site, the counts of ordered partitions by orbit pair equal the arc multiplicities, because translation cycles once through every omitted site.

Choose two colors of orbits such that the fraction $p$ of arcs across colors is at least $1/2$. If the first color has proportion $a$, give the two colors a common phase times $1,e^{i\beta}$ respectively, with $\cos\beta=1-1/p$. Then $W$ equals a common sign times $m(1-p+p\cos\beta)=0$. Each orbit contains $k$ sets through any one site. The step into the top layer therefore retains the following fraction $t$ of its original length,

$$
 t=|a+(1-a)e^{i\beta}|,\qquad
 1-\frac1{2p}\le t^2=1-\frac{2a(1-a)}p\le\frac12 .
$$

For the upper bound use $p\le2\min(a,1-a)$ by regularity.

For $k=5,6$ order the orbits by least integer bit mask. Greedily choose the color maximizing the cut against previously colored neighbors, breaking ties with zero. The counts of orbits, vertices of color one, crossing arcs and total arcs are $(42,17,164,252)$ and $(132,68,628,924)$. Thus $p\ge3/5$ and $t>2/5$.

For $k\ge7$ there are at most $2k$ loops counting multiplicity. Indeed a set disjoint from a nonzero translate is independent in the cycles of that shift. With $d$ cycles, all of odd length, the independence number is $(2k+1-d)/2$, forcing $d=1$. On one odd cycle maximum independent sets alternate except for one adjacent pair of vacancies. Thus for each shift at most one translation orbit contributes a loop for that shift.

Delete loops, ignore multiplicities and choose a maximal matching of size $M$. Unmatched vertices are pairwise nonadjacent. At least $A-2M-2k$ had no loop, so all their original arcs go to matched vertices. Symmetry gives $(k+1)(A-2M-2k)\le2M(k+1)$. Color each matched pair oppositely with independent fair orientation and each remaining vertex independently. Matched arcs contribute at least $M$ above half of all nonloop arcs in expectation. Hence there is a cut with

$$
 p\ge\frac12+\frac{M-k}{(k+1)A}\ge\frac12+\frac{1-6k/A}{4(k+1)}>\frac12 .
$$

Here $A=429$ at $k=7$, and the successive ratio is $2(2k+1)/(k+2)>2$. One may fix each random decision by retaining the larger conditional expectation.

## Assigning the layer phases

Scale lengths by $m$ and index the step from weight $k-j$ upwards by $j=1,\ldots,k$. Put

$$
 b_j=\binom{2k}{k-j}/m=\prod_{r=1}^j\frac{k-r+1}{k+r}.
$$

The available lengths are $b_1t,b_2,b_3,\ldots,b_k$. Change the sign between layers precisely at steps 2 and 4. Since all step phases can be chosen independently, we need $b_2,b_4$ to produce $1/2$ on the real axis and the other lengths to produce $1/2$ on the positive imaginary axis.

For the real group, $b_2+b_4\ge1/2$ holds at five and increases. Clearing denominators in $b_2-b_4\le1/2$ gives $k^2(k-7)^2-2k^2+62k+24\ge0$, immediate for $5\le k\le9$ and for $k\ge10$ separately.

In the imaginary group the largest is $b_1t$ or $b_3$. For $k\ge6$ we have $b_1t-b_3\le1/\sqrt2-b_3(6)<1/2$ and at $k=5$ use $b_1=5/6,b_3=5/28$. In the reverse direction $b_3-b_5=b_3(16k+8)/((k+4)(k+5))\le1/2$ by $b_3\le1$ from $k=23$ on and by integer checks at $5\le k\le22$.

For the total length, $(2/5)b_1+b_3\ge1/2$ at $k=5,6$. At $k=7,8,9$ use $t^2\ge(A-6k)/(2(k+1)A+A-6k)$ in $b_1t+b_3+b_5\ge1/2$ and square after moving the rational terms. These three checks are included in the program. Finally $b_3+b_5$ exceeds $1/2$ already at $k=10$ and increases. The resultant-length criterion proves feasibility in both groups.

## Nine sites by an exact existence certificate

At nine sites permit phases and signs to vary across cyclic orbits within each layer. There are 30 orbits of light words of weight at most four, ordered from zero by increasing least integer mask. Rotation makes it enough to check site zero. The data array in **150C-verify.cjs** gives an integer triple $(p_j,q_j,\epsilon_j)$ per orbit, with trial phase $u_j=(p_j+iq_j)^2/(p_j^2+q_j^2)$. Multiply these phases on orbits $9,15,1,23,8,14$ respectively by $e^{iz_r}$ for six real variables $z_r$. Let $F$ be the real and imaginary parts in order of $P_--35,P_+-35i,W$ and $J=F'(0)$.

Squaring the product of the denominators clears $F(0)$ and $J$. The script computes cofactors to verify by integer comparisons

$$
 \|F(0)\|_\infty<10^{-9},\qquad \det J\ne0,\qquad
 \|J^{-1}\|_{\infty\to\infty}<100 .
$$

Each component sums at most 93 nonconstant real trigonometric terms, from 93 light edges or 70 ordered top partitions. The coefficient vector of each phase difference has one-norm at most two, so $\|F'(z)-J\|_{\infty\to\infty}\le372\|z\|_\infty$. On the closed ball of radius $10^{-6}$ the map $z\mapsto z-J^{-1}F(z)$ has Lipschitz constant below $0.038$ and sends zero within $10^{-7}$ of zero. It maps the ball into itself and has a unique fixed point there. This defines exact phases. Uniqueness is only for those six corrections in that ball.

For odd $n$ we may arrange that all three coordinates at each site are positive when they are nonzero. First make $X,Z$ positive by local Paulis. If an odd number of $Y$ signs are negative, conjugate the whole state, making that number even. On the remaining negative sites apply $\operatorname{diag}(1,i)$, sending $(t,-t,t)$ to $(t,t,t)$. An even number of such factors preserves the pair conditions because the ratio of the two multipliers in a complementary pair is real. These operations permute the common phase coordinates up to fixed factors and possible complex conjugation. Conjugation is used to compare feasible values and is not a local unitary.

## A seven-site obstruction for unrestricted cyclic phases

Suppose $n=7$, all centers agree and both $u_x$ and $\epsilon_x$ are invariant under cyclic shift of the sites. No restriction is placed on the initial angles. We show that the preceding test with $L=10$ has no solution. For a cyclic path the initial Bloch vectors coincide. The positive convention can therefore be reached by the same Pauli on every site and, if necessary, global conjugation. These operations preserve cyclicity and the common-center condition. The separate obstruction in [companion note PC-ESP-01-A252](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A252/paper.md) allows noncyclic motion and arbitrary centers under a more restrictive condition on the starting phases.

Represent subsets by bit masks with site zero least significant. The ten light orbits have least masks

$$
 0,1,3,5,7,9,11,13,19,21 .
$$

Reverse all signs if needed to fix the empty sign to $+1$. For site zero there are $22$ light edges and $20$ ordered top partitions. Both light sums have modulus ten, so the count of different-sign light edges must lie between 10 and 12. This excludes 296 of the 512 sign tables.

For each of the 216 remaining tables let $z\in\mathbb C^{10}$ denote the orbit phases. Form the quadratic expressions $P_-,P_+,W$ by replacing every occurrence of $\bar u_xu_y$ by $\bar z_{[x]}z_{[y]}$ with orbit indices starting at zero. Set $T=\sum_j|z_j|^2$ and

$$
 F=(\Re P_--T,\ \Im P_-,\ \Re P_+,\ \Im P_+-T,\ \Re W,\ \Im W).
$$

A solution has $T=10$ and $F=0$. The supplied integer coefficients $(d_0,\ldots,d_8,b_0,\ldots,b_5)$ make the following expression positive definite for every remaining table,

$$
 2\sum_{j=0}^8 d_j(|z_j|^2-|z_9|^2)+2\sum_{j=0}^5 b_j F_j .
$$

It would vanish at the required unit phases, a contradiction.

Run **python -B cyclic-center.py** in the code directory. The dictionary key gives the nine nonempty signs by bits in increasing orbit order, with a set bit meaning negative. The program reconstructs every edge by adding bit zero or taking the complement after addition. For an edge coefficient $\alpha\Re(\bar z_i z_j)+\beta\Im(\bar z_i z_j)$ the doubled Hermitian form adds $\alpha-i\beta$ to entry $ij$ and its conjugate to $ji$. For the resulting matrix $X+iY$ it tests the real symmetric matrix

$$
 \begin{pmatrix}X&-Y\\Y&X\end{pmatrix}.
$$

Fraction-free elimination verifies positive leading principal minors, 4320 in total, and every exact division. Sylvester's criterion completes the proof. The coefficients were located by numerical separation of the Hermitian forms, with the proof using only the supplied integers. This leaves noncyclic paths and differing centers outside the test.

## Analytic motion at five sites

Allow the unit phases $u_x$ in the light-pair formulas to depend real analytically on $\theta$, keeping $l_x=0$. The orthogonality and longitudinal equations still hold. On a five-cycle group the words as empty, singleton, adjacent pair, nonadjacent pair. In that order take signs $(-1,1,1,-1)$ and arguments $(0,t,t+\alpha,t+\beta)$ with $t=\pi/4$. Each omitted site has one adjacent-type partition, one nonadjacent-type partition and one mixed partition. The formulas give

$$
 \begin{aligned}
 \Re S_j&=C/\sqrt2+2\cos\alpha+2C\cos\beta+H\sin(\beta-\alpha),\\
 \Im S_j&=1/\sqrt2+2C\sin\alpha+2\sin\beta .
 \end{aligned}
$$

For $\pi/4\le\alpha\le\pi/2$ put $\beta=\arcsin(((3-2\sin\alpha)C-1/\sqrt2)/2)$. Then $\Im S_j=3C$, $|\sin\beta|<1/2$ and $\cos\beta>\sqrt3/2$. Let

$$
 f(\alpha)=2\cos\alpha+C(2\cos\beta-3+1/\sqrt2)+H\sin(\beta-\alpha).
$$

It is strictly negative at the right endpoint. At the left it is at least $\sqrt2-(3-1/\sqrt2-\sqrt3)C-H>0$ by Cauchy-Schwarz. With $\beta'=-C\cos\alpha/\cos\beta\in(-1,0]$,

$$
 f'=-2\sin\alpha+2C^2\cos\alpha\tan\beta
       +H\cos(\beta-\alpha)(\beta'-1).
$$

If $\beta\ge0$ the last term is nonpositive and the middle one is at most $\sqrt{2/3}$. If $\beta<0$ the middle term is nonpositive and $\cos(\beta-\alpha)\ge\sin\beta>-1/2$, so the last term is less than one. Thus $f'<0$. The unique interior zero depends real analytically on $\theta$ by the implicit function theorem, also at the ends by local extension. It gives $S_j=3C(1+i)$.

## Analytic motion at seven sites

Use all signs positive. The triples have least masks $7,11,13,19,21$. In that order the four neighbors with multiplicity of each orbit under disjointness are

$$
 \begin{array}{c|c}
 7&7,7,11,13\\
 11&7,13,19,21\\
 13&7,11,19,21\\
 19&11,13,19,19\\
 21&11,13,21,21
 \end{array}
$$

Color $11,13$ together and the others oppositely. Twelve of twenty arcs cross. Take the phase difference $\beta=2\arcsin(\sqrt{5/6}\,H)$. Then $W=8+12\cos\beta=20C^2$ and the length contributed by the step into the top layer is

$$
 B=15|3/5+2e^{i\beta}/5|=3\sqrt5\sqrt{1+4C^2}.
$$

The first two steps have lengths one and six. Align them to form length seven. The target for the sum of all light terms is $T=10(C+i(1-HC))$. Indeed taking its real part and $C$ times its imaginary part, then adding $iHW/2$, gives $10C(1+i)$.

We have $|B-7|<|T|<B+7$. For $B<7$ the left side is below one and $|T|\ge5$. For $B\ge7$ convexity in $C$ bounds $B-7$ by its endpoint chord $(3\sqrt5-7)(1-C)+8C\le8C<|T|$. For the upper bound use $|T|\le5\sqrt5<7+3\sqrt5$ up to $C=1/2$ and $|T|\le10\sqrt2<7+3\sqrt{10}$ thereafter.

Define $P=(T/|T|)e^{i\gamma}$ with $\gamma=\arccos((|T|^2+49-B^2)/(14|T|))$. Give the first three layers phases $1,P,P^2$. At the top give every triple the phase

$$
 \frac{P^2(T-7P)}{15(3/5+2e^{i\beta}/5)}
$$

and multiply it on orbits $11,13$ by $e^{i\beta}$. It has unit modulus since $|T-7P|=B$. The strict inequalities ensure analytic dependence on the entire closed interval. Thus analytic paths from a maximizing seed exist in all sizes considered here.

## Reproduction and limits

From the code directory run **node 150C-verify.cjs** for the small cuts, binomial comparisons and exact nine-site contraction bounds. Run **python -B cyclic-center.py** for the separate seven-site test. Neither program uses external libraries. In the affine constructions the individual slopes can be chosen from $\{-1/2,1/2\}$. At seven sites, in the positive convention, signs constant on each layer already rule out common-center motion, since all 15 top incoming edges then belong to one group, leaving at most seven for the other. The quadratic test also allows signs to vary among cyclic orbits. The unrestricted seven-site affine problem remains open in this analysis.
