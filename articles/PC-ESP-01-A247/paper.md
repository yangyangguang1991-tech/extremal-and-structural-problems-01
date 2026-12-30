# Tetrahedral radii of Pauli orbits and asymmetric seeds with matching marginals

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A247

Within the fixed Pauli orbit model the maximal regular tetrahedral radius is $\sqrt3\binom{2k}k/4^k$, $k=\lfloor n/2\rfloor$, for $n\ge2$ except at three sites, where an algebraic maximum gives a smaller radius. For every $n\ge5$ there is a continuum of inequivalent maximizing bases with identical one-site marginals of the seed. We distinguish equality of those marginals from permutation invariance of the state.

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

## Attribution and interpretation

[Pauwels, Branciard, Pozas-Kerstjens and Gisin, Section V.A](https://arxiv.org/pdf/2509.01851v2#page=7) derive the odd-site restriction for permutation-invariant seeds and discuss relaxing this to equal marginals. In Section V.B.1 they report a three-site numerical regular radius near $0.785$. Their [journal article](https://doi.org/10.1103/ltz4-vx18) supplies the orbit framework. A four-site counterexample to the proposed even-site exclusion under equal marginals already occurs in [Pauwels and Gisin, Appendix C, Example 1](https://arxiv.org/pdf/2509.01852v2#page=9). Their Example 2 already attains the four-site bound with different orientations. We check both printed states below. The optimization here ranges over all seeds in this orbit model without a phase-precision restriction. The [prescribed measurement in the tunable-family paper](https://doi.org/10.1103/z4gv-ppkv) selects a particular seed.

## Attainment with identical marginals for $n\ge5$

Retain the lighter member of every unequal-weight pair with unit amplitude. For odd $n=2k+1$ start with $c_x=u_j$ on weight $j\le k$, $|u_j|=1$. At each site the step from weight $j$ to $j+1$ contributes $\binom{2k}j\bar u_j u_{j+1}$ to $S_i$. Arrange the sites on a circle. Multiply the coefficients of cyclic intervals of size $k$ by $e^{i\eta}$ for any $0<\eta\le\pi/6$. This breaks permutation invariance. Each site belongs to exactly $k$ such intervals, changing only the last binomial coefficient to

$$
 \binom{2k}{k-1}-k+k e^{i\eta}.
$$

Rotating by $-\eta/2$ and taking real parts shows the new length is at least the old one times $\cos(\pi/12)$. The loss is less than $m/20$ since $\binom{2k}{k-1}<m$ and $\cos(\pi/12)>19/20$. The $Z$ coordinates already agree by the uniform layer moduli.

For even $n=2k$, $k\ge3$, use common unit coefficients $u_j$ on layers $0$ through $k-1$. Represent each middle pair by the set $B$ containing site one. The other $2k-1$ sites act by cyclic shift. Each orbit has length $2k-1$ since $\gcd(k-1,2k-1)=1$. There are $a=m/(2k-1)\ge2$ orbits, as consecutive and nonconsecutive subsets both occur. Give them all the $a$th roots of unity multiplied by an arbitrary common factor $e^{i\eta}$, writing $\omega_B$ for the assigned value. Take

$$
 c_B=u_k(1+\omega_B)/2,\qquad c_{\bar B}=u_k(1-\omega_B)/2,\qquad |u_k|=1 .
$$

The pair equations hold. The sum over one orbit of $2\mathbf1_{\{i\in B\}}-1$ is $2k-1$ at site one and $-1$ elsewhere. Thus its weighted sum over all representatives with weights $\omega_B$ vanishes at every site. The middle layer contributes zero to each $Z$ coordinate since the squared modulus difference is $\Re\omega_B$. The sum of middle coefficients on sets containing a fixed site is $mu_k/2$. The step lengths in $S_i$ are therefore $\binom{2k-1}j$ for $0\le j\le k-2$ and $m/2$ for the last step. The unequal orbit values break permutation invariance.

Let $A$ and $B$ be the sums of step lengths over even and odd $j$, respectively. Before the odd modification the total is $(2^{n-1}-m)/2\ge5m/6$, since $Z_*\le3/8$. The absolute difference is $m/2$ for odd $n$ and $m/(2(2k-1))$ for even $n$, by $\sum_{j=0}^r(-1)^j\binom Nj=(-1)^r\binom{N-1}r$. After any modification we still have $|A-B|<m/\sqrt2<A+B$. Choose

$$
 \varphi=\arccos\frac{m^2/2-A^2-B^2}{2AB},\qquad
 \gamma=\pi/4-\arg(A+B e^{i\varphi}).
$$

Make the even steps point at $\gamma$ and the odd steps at $\gamma+\varphi$. This determines $u_{j+1}$ successively from $u_0=1$, subtracting the argument of the modified coefficient in the last step for odd $n$. The result is $S_i=m(1+i)/2$ at every site.

## The exceptional three-site optimum

For odd $n$ we may arrange that all three coordinates at each site are positive when they are nonzero. First make $X,Z$ positive by local Paulis. If an odd number of $Y$ signs are negative, conjugate the whole state, making that number even. On the remaining negative sites apply $\operatorname{diag}(1,i)$, sending $(t,-t,t)$ to $(t,t,t)$. An even number of such factors preserves the pair conditions because the ratio of the two multipliers in a complementary pair is real. These operations permute the common phase coordinates up to fixed factors and possible complex conjugation. Conjugation is used to compare feasible values and is not a local unitary.

Write the common vector as $(D/2,D/2,D/2)$. It suffices to analyze $D>9/10$, since the construction below exceeds this. After a scalar phase write

$$
 c_{000}=a,\quad c_{111}=ib,\quad
 c_{e_j}=re^{i\theta_j},\qquad c_{\bar e_j}=i\sigma_j s e^{i\theta_j}.
$$

The difference of the $i$th and $j$th longitudinal coordinates is $|c_{e_j}|^2-|c_{e_i}|^2$, so all three singleton moduli agree. Thus $a,r,s\ge0$, $b$ is real, $\sigma_j=\pm1$ and $a^2+b^2=r^2+s^2=1$. Direct summation gives $D=a^2+r^2-1=(ar+bs)(ar-bs)$. Put $U=ar+bs$, $V=ar-bs$. Their product is positive and their sum $2ar$ is nonnegative. Both are therefore positive, and Cauchy-Schwarz bounds each by one. Consequently both exceed $9/10$. Also $a^2,r^2>9/10$ and $2rs<0.6$. For distinct $i,j,k$ the transverse equations are

$$
 D(1+i)=ar e^{i\theta_i}+\sigma_i bs e^{-i\theta_i}
 +irs\left(\sigma_k e^{i(\theta_k-\theta_j)}+\sigma_j e^{i(\theta_j-\theta_k)}\right).
$$

Here $i$ in a complex factor denotes the imaginary unit. With all signs negative the real parts give $\cos\theta_i=U$. Thus $\cos(\theta_j-\theta_k)>0$ and the imaginary part is at most $U\sqrt{1-U^2}<9/10$. For signs $(+,+,-)$ the third real part and the first two imaginary parts give $\cos\theta_3=\sin\theta_1=\sin\theta_2=U$. Then $\sin(\theta_3-\theta_2)\le1-2U^2<0$ and the first real part $U\cos\theta_1+2rs\sin(\theta_3-\theta_2)$ is too small. For $(-,-,+)$ these three equalities have $V$ in place of $U$. The third imaginary part becomes $V\sin\theta_3-2rs\cos(\theta_1-\theta_2)<9/10$.

Only the all-positive case remains up to permutation. Now $\cos\theta_i=V$ and $2rs<D$ forces positive sines, so all three phases coincide. Write $a=\cos u,b=\sin u,r=\cos v,s=\sin v$ with $|u|,v<\arccos\sqrt{9/10}$ and $v\ge0$. Set $X=u+v,Y=u-v$. Thus $V=\cos X$, $U=\cos Y$ and

$$
 D=\cos X\cos Y=\cos X|\sin X|+\sin(X-Y).
$$

Replacing $X$ by $|X|$ in the last sine can only increase it, since $\cos Y>0$. For $t=\tan|X|\le\sqrt{19}/9<1/2$ it follows that

$$
 (1-t)U-\sqrt{1-U^2}\le(1-t)\cos Y+\sin Y\le t/\sqrt{1+t^2}.
$$

The left expression increases strictly in $U$, and $1-t>t/\sqrt{1+t^2}$ throughout $[0,1/2]$. Solving the equality between the outer expressions gives $D\le f(t)$ where

$$
 f(t)=\frac{t(1-t)+\sqrt{1+(1+t^2)(1-t)^2}}{(1+t^2)(1+(1-t)^2)}.
$$

Conversely for any $t$ in that interval take $X=\arctan t$, the unique equality value $U\in(0,1)$ and $Y=-\arccos U$. Here $0\le X<\pi/4$ and $-\pi/2<Y<0$, so $u=(X+Y)/2$ and $v=(X-Y)/2$ have $|u|<\pi/2$ and $0<v<\pi/2$. With these angles, $\theta_j=X$ and $\sigma_j=1$ solve the transverse and longitudinal equations with $D=f(t)$.

## The exact three-site radius

$$
 R_3=\frac{\sqrt3}2\max_{0\le t\le1/2} f(t).
$$

To prove uniqueness write $Q(t,D)=A D^2-BD-1$ with $A=(1+t^2)^2(1+(1-t)^2)$, $B=2t(1-t)(1+t^2)$. We have $Q(t,f(t))=0$, $Q_D(t,f(t))>0$ and $Q_{tt}>0$ for positive $D$. Indeed $A''=10-24t+48t^2-40t^3+30t^4>0$ by bounding $40t^3\le20t^2$, and $B''=-4+12t-24t^2<0$. Each stationary point is a strict local maximum. The endpoint values are below $9/10$ and $f(2/5)>9/10$, so the maximum is interior and unique.

At a stationary point $A'D=B'$. At $402658303612108/10^{15}$ and $402658303612109/10^{15}$ the polynomial $AB'^2-BA'B'-A'^2$ has opposite signs in that order, positive then negative, and both derivatives are positive. Thus a root gives the unique maximizer, and $B'/A'$ decreases on this interval since $A''>0>B''$. Comparing $3B'^2/(4A'^2)$ at the endpoints with rational squares yields

$$
 0.785354893422080<R_3<0.785354893422089 .
$$

## Small-site examples and the published four-site vectors

Use lexicographic order, with the physical normalization included. For two sites $(2,1+i,-1+i,0)/\sqrt8$ attains the radius bound. Identical nonmaximally mixed marginals would have simple spectrum, so the Schmidt vectors on the two sites would agree up to phases. The state would be symmetric, incompatible with the complementary weight-one pair. For identical maximally mixed marginals $(1,1,-i,i)/2$ works.

For three sites $(2,1+i,1+i,1+i,1-i,-1+i,-1+i,0)/4$ satisfies the pair equations and gives $(1,1,1)/4$ at each site. It is asymmetric and has smaller radius than the optimum. We make no claim to priority for three-site examples.

To reconstruct both four-site examples in the cited Appendix C put $z=(a,b,c,d)$. Their quarter-turn phase polynomials are

$$
 \begin{aligned}
 f_1&=ac+ad+bc+3cd+abd+acd+bcd+3abcd,\\
 f_2&=bc+3cd+2abc+abd+3acd+abcd .
 \end{aligned}
$$

For output $x$, put $k=(x_1\oplus x_2,x_2\oplus x_3,x_3\oplus x_4,0)$. Then $\sqrt{32}\psi_x=i^{f(k)}+(-1)^{x_4}i^{f(k+e_4)}$ by the Hadamard and CNOT circuit. In both examples the complementary conditions hold. In the first, each Bloch vector times 32 equals $(4,4,4)$, but the scaled amplitudes at $0000,0001,0010$ are $2,1+i,2i$. Thus a swap changes the vector even up to scalar phase. The label of full permutation invariance in that example cannot hold for the printed vector under the vector definition in equation (29) of the orbit paper. Equality of marginals does hold. The second yields the four scaled vectors $(12,-12,-12),(12,12,12),(12,-12,12),(12,12,12)$ and attains the four-site bound with differing orientations.

## Equivalence of entire bases

Assume $n\ge3$. Consider two orbit bases whose seeds each have identical one-site marginals. Let $m_1$ and $m_2$ be their respective one-site Bloch vectors, each with three nonzero coordinates. Suppose the bases are equivalent by site permutation, local unitaries, column permutation and individual column phases. Compose with a group element on the target to send the source seed to the target seed as a ray. The local rotations all send $m_1$ to $m_2$.

For distinct sites $i,j$ consider columns retaining $m_1$ at $j$. At $i$ their vectors are exactly $m_1,R_Zm_1$, with $R_Z$ the half-turn around $Z$. Indeed the group elements have form $(X^{\otimes n})^a\prod Z_k^{b_k}$ with even $\sum b_k$. Retaining the $j$th vector forces $a=b_j=0$, and a third site allows either value of $b_i$. The same description on the target forces each rotation also to send $R_Zm_1$ to $R_Zm_2$. Two noncollinear vectors determine the rotation, so all the local unitaries agree up to scalars. A common tensor power and a site permutation preserve the symmetric subspace. This excludes equivalence of our asymmetric seeds to any permutation-invariant seed basis in this model for $n\ge3$. Permutation invariance up to phase gives no further cases there, as the only other one-dimensional character is the sign and $\bigwedge^n\mathbb C^2=0$.

For the maximizing families with $n\ge5$ we have $m_1=m_2$. Each rotation must therefore be the identity. Once the empty coefficient is fixed to one, equivalence can identify only finitely many seeds by site permutations. For odd $n$ the ratio between interval and noninterval coefficients recovers $e^{i\eta}$. For even $n$ $(c_B-c_{\bar B})/(c_B+c_{\bar B})$ recovers each assigned root with its common rotation. As $\eta$ varies we thus obtain a continuum of inequivalent bases.

## Reproduction

Run **python -B radii.py** from the code directory. The standard-library program uses rational endpoint comparisons for the stationary maximum. It also reconstructs the published four-site states from the two polynomials and checks every small example by Gaussian integer arithmetic, including the pair conditions and all marginal coordinates.
