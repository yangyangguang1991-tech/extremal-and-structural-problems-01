# An interval certificate for five-qubit cosine families with affine phases

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A251

We bound the largest initial regular tetrahedral radius compatible with a cosine deformation whose common eigenphases are affine. An explicit cyclic construction gives the lower bound. The upper bound allows arbitrary real slopes and arbitrary initial phases. We also give a finite reduction of the slope search at fixed size and necessary conditions for seven-site cyclic paths.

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

## Quantitative obstruction at five sites

For five sites write $R$ for the common initial radius of a regular tetrahedral seed. Let $M_5$ be the largest $t=16R/\sqrt3$ for which every local vector of that seed is multiplied by $\cos\theta$ for $0\le\theta\le\pi/2$, with all arguments of $c_x\pm c_{\bar x}$ affine in $\theta$. The seed varies in this optimization. The finite reduction below proves that the maximum is attained. We obtain

$$
 \boxed{4.6308355753205<M_5<5.769294493}.
$$

The prescribed starting point in [Pauwels and Gisin, Section IV](https://arxiv.org/pdf/2607.16020v2#page=5) motivates this separate optimization. For comparison, the static upper bound $t=6$ is attained and allows analytic motion in [companion note PC-ESP-01-A249](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A249/paper.md). Here the positive direction can be fixed throughout the nonzero interval by continuity, using the operations above. The equations are

$$
 \sum_x(-1)^{x_i}|c_x|^2=t\cos\theta,\qquad
 S_i=\tfrac t2(1+i)\cos\theta .
$$

Finite sums of real-frequency exponentials agreeing on this interval agree everywhere, and their coefficients at distinct frequencies agree by the Vandermonde identity.

Suppose $t\ge5.769294493$. Write $\Delta=6-t$, so $0\le\Delta<0.24$. A light subset has size at most two. Its squared-modulus difference from its complement is $\cos(\alpha_x+\nu_x\theta)$, with $\nu_x$ the difference of the two slopes. Write its coefficient at $\cos\theta$ as $1-d_x$. Then $d_x\ge0$, with $d_x=1$ if $|\nu_x|\ne1$. Put $D_j=\sum_{|x|=j}d_x$ and use subscripts $0,i,ij$ for the empty set, a singleton and a pair. Taking coefficients and summing over sites gives

$$
 \begin{aligned}
 \Delta&=\sum_{|x|\le2}(-1)^{x_i}d_x,&5\Delta&=5d_0+3D_1+D_2,\\
 \sum_{j\ne i}d_{ij}&=2\Delta-2d_0-D_1-d_i,\\
 B_i=\sum_{|x|=2,\ i\notin x}d_x&=3\Delta-3d_0-2D_1+d_i\le3\Delta .
 \end{aligned}
$$

The weighted identity bounds $d_0$ by $\Delta$ and each singleton deficit by $5\Delta/3$. Nonnegativity and the incident-pair identity give $d_{ij}\le2\Delta$. Thus every deficit is strictly below one, forcing all differences to be $\pm1$. Thus with $|u_x|=1$, $\epsilon_x=\pm1$ and arbitrary real centers $l_x$,

$$
 \begin{aligned}
 c_x&=u_x e^{il_x\theta}\cos(w_x+\epsilon_x\theta/2),\\
 c_{\bar x}&=iu_x e^{il_x\theta}\sin(w_x+\epsilon_x\theta/2),\qquad d_x=2\sin^2 w_x .
 \end{aligned}
$$

## Sampling and the sign graph

Average $(-1)^k S_i(k\pi)$ over $0\le k<N$ and let $N$ tend to infinity. For site $i$ combine each of the five light edges $x\to x\cup\{i\}$ with its complementary edge. Combine the remaining edges in three pairs $x\to\bar y,\ y\to\bar x$ indexed by partitions of the four other sites into two pairs. Terms with $l_y-l_x\notin\mathbb Z$ disappear by geometric summation on the even and odd subsequences. A combined light edge has modulus at most one by Cauchy-Schwarz. For a partition the bound on either subsequence is

$$
 |\cos w_x\sin w_y|+|\sin w_x\cos w_y|\le\sqrt{d_x+d_y}.
$$

Within each class of centers modulo one subtract a common constant, giving integer centers for the surviving terms. Put $\sigma_x=\epsilon_x(-1)^{l_x}$ and $\sigma_{\bar x}=\sigma_x$. Passing from zero to $\pi$ sends $c_x$ to $i\sigma_x c_{\bar x}$ up to the class phase. At $2\pi$ the class incurs only a common phase. Each retained combined term $A$ therefore contributes $(A-\sigma_x\sigma_y\bar A)/2$ to the alternating mean. Opposite signs give only the real coordinate and equal signs only the imaginary coordinate.

The sum of the partition bounds is at most $\sqrt{3B_i}\le3\sqrt\Delta<1.5$. Losing even one light edge would give $t\le4+1.5$. The light graph is connected, so one common shift now suffices to make all centers integral. Each coordinate requires $t/2>2.88$, forcing a split of three and two light edges. The shortfall on the smaller side exceeds $0.88$. A single partition contributes at most $\sqrt{B_i}\le\sqrt{0.72}<0.85$, so at least two partitions must favor that side.

Normalize $\sigma_\varnothing=1$ by a simultaneous sign reversal if needed. Form a graph on the five sites, with $ij$ an edge when $p_{ij}=\sigma_i\sigma_j\sigma_{ij}=1$. Put $P=\prod_i\sigma_i$. The sum of the five light sign products is $\sigma_i(2\deg i-3)$, of absolute value one, so degrees are one or two. If $a,b,c,d$ are the other sites, set

$$
 Q_i=p_{ab}p_{cd}+p_{ac}p_{bd}+p_{ad}p_{bc}.
$$

The sum of the three partition sign products is $P\sigma_i Q_i$ and has the opposite sign to the light sum. Hence $P=-(2\deg i-3)\operatorname{sgn}Q_i$ for every $i$. Components are paths or cycles with no isolated vertices. The complete table gives the edges, the five $Q_i$ and the five required signs of $P$.

$$
 \begin{array}{c|c|c}
 12,23,34,45,15&(1,1,1,1,1)&(-,-,-,-,-)\\
 12,23,34,45&(1,-1,3,-1,1)&(+,+,-,+,+)\\
 12,23,13,45&(3,3,3,-3,-3)&(-,-,-,-,-)\\
 12,23,45&(3,1,3,-1,-1)&(+,-,+,-,-)
 \end{array}
$$

Only the cycle and the triangle with a separate edge survive. Encode negative singleton signs by $\sum_{\sigma_i=-1}2^{i-1}$. Up to graph automorphisms the odd subsets have masks $1,7,11,31$ for the cycle and $1,7,8,11,25,31$ for the other graph. In the first case distinguish consecutive and nonconsecutive triples. In the second count the chosen vertices in each component.

## Integer upper certificates

At zero let $c$ be the unnormalized column of squared norm 16. Write $J|x\rangle=\sigma_x|\bar x\rangle$, a self-adjoint involution. For each one-site Pauli $T$, the values at zero and $\pi$ imply

$$
 c^*T^-c=t,\qquad T^-=(T-JTJ)/2.
$$

Here $Z_i^-=Z_i$, while $X_i^-$ keeps opposite signs and $Y_i^-$ keeps equal signs. In **150E-verify.cjs** each row contains sixteen diagonal values $b_x$ in increasing light-mask order, then the first fourteen multipliers in site order $X,Y,Z$. Supply the last multiplier so $\sum_T\lambda_T=10^9$. Repeat $b_x$ on its complementary pair to form $B$. Each of the ten matrices

$$
 A=B-\sum_T\lambda_T T^-
$$

is positive definite. The code checks this using Sylvester's criterion on the order-64 real symmetric block matrix with block rows $(\Re A,-\Im A)$ and $(\Im A,\Re A)$. For example the $Y$ contribution at a forward equal-sign edge is $i\lambda_Y$ in $A$. Fraction-free elimination checks positive leading minors and all division remainders.

Consequently $10^9t<\sum b_x$ by the pair equations. The largest of the ten printed sums is 5769294493, on the cycle with all five singleton signs negative. This contradicts the assumed lower threshold. The integers suffice for the proof regardless of how numerical optimization located them.

## A certified cyclic lower construction

Order the light classes as empty, singleton, adjacent pair $A$ and nonadjacent pair $B$ on a five-cycle. Use

$$
 \begin{aligned}
 \epsilon&=(1,1,-1,1),&\arg u&=(0,f,f+g,f+h),\\
 c_x&=u_x\cos(\omega_x+\theta/2),&
 c_{\bar x}&=i\epsilon_xu_x\sin(\omega_x+\theta/2).
 \end{aligned}
$$

These give affine common phases of slopes $\pm1/2$. Write $Z+iU$ for the sum of $e^{2i\omega_x}$ over the four classes with weights $1,3,1,1$. The longitudinal expression is $Z\cos\theta-U\sin\theta$. Every site has two light edges into each pair type and one partition of each type $AA,BB,AB$. Expanding $S_i=X+iY$ gives

$$
 \begin{aligned}
 X={}&\cos f\cos(\omega_0-\omega_1)+2\cos g\cos(\omega_1+\omega_A+\theta)\\
 &+2\cos h\cos(\omega_1-\omega_B)-\sin(h-g)\sin(\omega_A+\omega_B+\theta),\\
 Y={}&\sin f\cos(\omega_0+\omega_1+\theta)+2\sin g\cos(\omega_1-\omega_A)\\
 &+2\sin h\cos(\omega_1+\omega_B+\theta)-\sin(2\omega_A+\theta)\\
 &+\sin(2\omega_B+\theta)+\cos(h-g)\sin(\omega_B-\omega_A).
 \end{aligned}
$$

In variables $(f,g,h,\omega_0,\omega_1,\omega_A,\omega_B)$ let $F$ consist of $2U$ followed by $2X-Z\cos\theta,2Y-Z\cos\theta$ at $\theta=0,\pi/2,\pi$ in that order. These samples determine each expression in the span of $1,\cos\theta,\sin\theta$. A zero of $F$ therefore realizes $t=Z$.

The seven pairs of integers $(p_j,q_j)$ in the two verification programs specify $z$ by $e^{iz_j}=(p_j+iq_j)^2/(p_j^2+q_j^2)$. Let $H_0=F'(z)$. The first program differentiates the displayed formula with common denominator $\prod(p_j^2+q_j^2)^2$ and checks the inverse norm by cofactors and the correction by Cramer's rule. The independent **five-newton.py** multiplies all amplitudes by $e^{i\theta/2}$ and builds the two exponential terms of every bit string. A phase monomial of exponent vector $a$ has derivative given by multiplication by $ia_j$. This computes the values and derivatives from the original correlations on all five sites, without using the reduced transverse formula. Exact elimination gives

$$
 \begin{aligned}
 \|H_0^{-1}\|_\infty&<100,&\|H_0^{-1}F(z)\|_\infty&<9\cdot10^{-15},\\
 4.630835575320627&<Z(z)<4.630835575320628 .
 \end{aligned}
$$

Here the matrix norm is the maximum absolute row sum. For the Hessian of a sine or cosine on two unit directions in the maximum norm use the square of the phase coefficient one-norm. For a product square the sum of the two one-norms. This gives 48 for the first row and at most $2(5\cdot9+16+8)+24=162$ for each other row. Thus the map $y\mapsto y-H_0^{-1}F(y)$ has Lipschitz constant at most $2\cdot10^{-10}$ on the closed ball of radius $10^{-14}$ about $z$. The central displacement bound gives a self-map. Its fixed point is a true zero. The Lipschitz constant of $Z$ is at most twelve, proving the stated strict lower bound.

## A separate cut observation

In every two-coloring of the edges of $K_5$ some four vertices have at most one mixed perfect matching. Otherwise neither a monochromatic nor an alternating four-cycle could occur, since either cycle would give two unmixed matchings. Absence of alternating cycles makes the red neighborhoods of any two vertices comparable by inclusion after removing the two vertices. A red isolated vertex is universal in blue, so exchange colors if necessary. If no red vertex is isolated, a maximum red degree vertex $v$ is universal. Indeed for a red neighbor $w\ne v$ of $u\ne v$, comparison of $w,v$ forces $u$ adjacent to $v$. On the remaining four vertices a red path of two edges would close to a red four-cycle through $v$. The remaining red edges thus form a matching, leaving a blue four-cycle, a contradiction.

At $t=6$ all $w_x$ can be taken zero. Color each two-set by the parity of $\lfloor l_x/2\rfloor$. Differences of absolute value two require unlike colors. By the edge identities below, in the sum of the real and imaginary coordinates each light edge contributes at most one to the cosine coefficient at frequency one. Indeed the two terms have respective frequency shifts zero and $\pm1$, contributing for $|l_y-l_x|=1$ or for $|l_y-l_x|=0,2$, respectively. A partition term can contribute only at difference of absolute value two, with coefficient at most $1/2$ by the product with $\sin\theta$. The cut gives one site with total at most $5+1/2<6$. This qualitative argument uses no matrix certificate.

## A finite set of slopes for fixed size

Take $q=2^n$. In the original common eigenbasis all frequencies in the local equations, after subtraction of the targets, are differences $s_j-s_i$ of slopes or the constants $\pm1$. Within each equality class at a solution impose linear equations retaining all equalities. Further mergers of classes cause no problem since the sum of coefficients in each old class is zero. Each homogeneous row is a difference of two directed incidence vectors, allowing zero vectors. A nonhomogeneous row is a single incidence vector with right side $\pm1$.

Select $r\le q-1$ independent rows and $r$ columns with nonzero minor. Set the remaining variables to zero. Consistency gives every discarded row. If all right sides are zero, use the zero solution. Otherwise let $K\ge1$ be the number of selected nonhomogeneous rows. Every square incidence minor is $0$ or $\pm1$, by expanding along a row of at most one nonzero entry or, if there is none, using the all-ones null vector. Multilinearity gives a common denominator at most $2^{r-K}$. Expanding the Cramer numerators down the replaced column bounds their absolute values by $K2^{r-K}$. Thus both numerator and denominator can be bounded by $2^{q-2}$, since $K\le2^{K-1}$.

With the slopes fixed, use real and imaginary parts of the initial unit phases. Each frequency condition is polynomial over the rationals in these coordinates and the scaled radius. Together with the circle conditions, sign choices and elementary radius bound this gives a finite union of compact real algebraic constraint sets with inequalities. A projection is semialgebraic by real quantifier elimination. Consequently any nonempty feasible set of nonnegative radii has an attained, real algebraic maximum. The bounds are for finiteness only.

For odd $n$, if the initial seed attains the elementary radius bound $\sqrt3 Z_*$, only $2^{n-1}$ centers are needed. This extra hypothesis fails at an optimizer of $M_5$ by the strict upper bound above. The offsets from center differences are $0,\pm1$. A row can now involve two incidence vectors and a nonzero right side of magnitude at most two. The same expansion gives denominator at most $2^r$ and numerators at most $r2^r$ for $1\le r\le 2^{n-1}-1$. The complementary-pair form below gives the offsets. A cofactor is at most $2^{r-1}$ in absolute value, so expansion along the replaced column gives the claimed numerator bound. For rank zero all centers may be taken zero.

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

## Seven-site centers

At seven sites put $L=10$. There are 22 light edges per site and 10 unordered top partitions. Using the edge formulas, consider the alternating mean of $S_j(k\pi)$, that is, the limit of the average after multiplication by $(-1)^k$ for $0\le k<N$. The partitions contribute zero. If $d=l_y-l_x$ is nonintegral, the two parity subsequences of a light term have geometric averages zero. Otherwise the term contributes

$$
 \tfrac12(\alpha-\epsilon_x\epsilon_y(-1)^d\bar\alpha),\qquad \alpha=\bar u_xu_y .
$$

This is purely real or purely imaginary, of modulus at most one. Thus at least twenty edges have integral differences in each direction. At $2k\pi$ the terms are $\alpha e^{2\pi ikd}$. Independence of distinct characters on the integers forces each nonzero residue modulo one to have coefficient sum zero. Consequently the number of nonintegral edges in a direction is zero or two. In the latter case they have equal residues and opposite $\alpha$. The remaining twenty must attain equality, ten contributing one and ten contributing $i$.

If just the centers are cyclic, the exceptional case cannot occur. Quotient the light graph by rotations, keeping edge multiplicities. Every edge orbit occurs once per direction. Delete the at most two nonintegral edges in this quotient. Apart from the empty vertex it stays connected. There are two edges from the singleton orbit to each of the three pair orbits, and the triple $\{0,1,3\}$ has a parent in each pair orbit. If both edges to a pair disappear the triple still connects it to the others. Each triple orbit has three incoming edges, at least one surviving. Hence all nonempty centers agree modulo one and the single empty-to-singleton edge cannot be exceptional on its own. Subtract a common slope so that all centers are integers.

## A restriction on cyclic motion without a common center

Assume now that $u,\epsilon,l$ all respect the same seven-cycle, after the positive gauge has been chosen. Set $s_x=\epsilon_x(-1)^{l_x}$. Let $P_-,P_+$ sum $\alpha$ on light edges of different and equal $s$ respectively. By the alternating mean and the value at zero,

$$
 P_-=10,\qquad P_+=10i .
$$

The following test allows arbitrary initial angles. Use the least masks $0,1,3,5,7,9,11,13,19,21$ for the ten orbits, with bit zero at the first site. Reversing all effective signs leaves the sums unchanged. Fix the empty sign positive and encode the remaining negative signs by nine set bits as applicable, least significant first. The number of opposite-sign edges lies in $[10,12]$ by the triangle inequality. This leaves 216 tables out of 512.

For a vector of orbit variables $z_0,\ldots,z_9$ use $P_\pm(z)$ with $\alpha$ replaced by $\bar z_{[x]} z_{[y]}$ and put $T=\sum|z_j|^2$. The file **cyclic-light.py** supplies integer coefficients for 150 of those tables. They make the form

$$
 \begin{aligned}
 &2\sum_{j=0}^8 d_j(|z_j|^2-|z_9|^2)\\
 &\quad +2b\cdot(\Re P_--T,\Im P_-,\Re P_+,\Im P_+-T)
 \end{aligned}
$$

positive definite. It would vanish on any admissible phase vector. Each row gives $d,b$ followed by two unused zeros. The program adds an edge with coefficients $2a,2b'$ on the real and imaginary parts as $a-ib'$ in the corresponding Hermitian entry and its conjugate in the transpose. It checks the 20 leading minors of the realification of each matrix with integer fraction-free elimination. This proves the exclusions independently of the numerical search for the rows.

The program lists the remaining 66 masks and verifies that each has 10 or 12 opposite-sign edges. Thus the smaller group is saturated. Every term in it must be exactly one on opposite signs or exactly $i$ on equal signs. These are necessary conditions, without a sufficiency claim.

## Reproduction and scope

Run the following commands from the code directory. They use only standard libraries. The interval leaves the exact five-site optimum undetermined. The remaining seven-site sign patterns satisfy necessary tests only. Existence for unrestricted centers and initial phases is unresolved here.

```
node 150E-verify.cjs
python -B five-newton.py
python -B cyclic-light.py
```
