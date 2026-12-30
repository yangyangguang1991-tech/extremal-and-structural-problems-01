# A repeated-root argument for the first variance bound

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A079

**Claim.** For $n\ge6$, if one root has multiplicity at least $n-3$, each zero has a critical point at distance at most $\sigma_1$. For positive $\sigma_1$ equality occurs precisely at the isolated root of a polynomial proportional to $(z-c)^{n-1}(z-a)$ with $a\ne c$.

[Khavinson et al.](https://arxiv.org/abs/1010.5167) discuss Borcea's conjecture. [Eriksson (Theorem 6.1(i))](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/ARR-2026-6G4VMGFC1Z9SVA3M-v1.pdf#page=13) uses beta integrals and Grace apolarity to bound the critical distance in terms of the distance to a repeated root. [Zhang (Theorem 1.4)](https://hexagonmath.org/pdf/2612.04066v1#page=2) states the first-deviation bound in all degrees. Our independent proof uses the sum of the distances to the repeated root and determines equality for up to three outliers.

Let $P$ have degree $n$, with zeros counted with multiplicity, and put $\sigma_1=\min_u n^{-1}\sum_{P(\xi)=0}|\xi-u|$. We bound the distance from any zero to the closest zero of $P'$. If all roots agree the distance is zero. A repeated root is itself critical. A root with multiplicity at least $n/2$ minimizes the sum of distances, because moving the center a distance $s$ from that root adds at least $ns/2$ there and saves at most $ns/2$ elsewhere. For a simple target, an affine change places the repeated center at zero and the target at one.

Dropping a constant factor, write $P=z^{n-3}(z-1)(z-b)(z-c_1)$. Put $T=|b|+|c_1|$ and $S=1+T$, so $\sigma_1=S/n$. An additional copy of zero is permitted in either free position.

## The local disk

Write $q=n(1-z)$. When $T=0$ the nearest critical point to one is $1-1/n$, giving equality. Suppose $0<T<1$. Keep the target one fixed and multiply all other roots by a real parameter increasing from zero to one. Keep $T$ and $S=1+T$ at their final values. Initially the derivative has one zero in $|q-1|<T$. We exclude a zero on its boundary throughout the deformation.

Write $q=1+u$, $|u|=T$. Then $|z|\ge1-S/n$, and $z$ is neither zero nor one. A moving root at $z$ cannot be multiple because $2|z|>T$. The logarithmic derivative equation, multiplied by $z$ and simplified, gives
$$
d_0=-nu/(1+u)=\sum_\xi\frac{\xi}{z-\xi},
$$
where $\xi$ ranges over the other roots with their current multiplicities. Choose a largest one in modulus, denoted by $b$. If $|b|<1-2S/n$, all denominators exceed $S/n$ in modulus, so the right side has modulus less than $nT/S$, impossible. Thus $|b|\ge1-2S/n$ and $T\ge(n-2)/(n+2)$. Set
$$
E=(1+d_0)^{-1}=\frac{1+u}{1-(n-1)u}.
$$

Order the two moving roots so $|b|\ge|c_1|$ and use their current values below. For $v=c_1/z$ the bounds $|c_1|\le\min(T/2,T-1+2S/n)$ and $n\ge6$ imply
$$
|v|\le\frac{\min(3T,8T-4)}{5-T},\quad
|E|\le\frac{1+T}{5T-1},\quad
|1+E|\le\frac{2+4T}{1+5T}.
$$
For the last bound the squared modulus is a ratio of affine functions of $\Re u$ with positive denominator. At $u=T$ the modulus is $((n-2)T-2)/((n-1)T-1)$ since $T\ge1/2$. At $u=-T$ it is $(2+(n-2)T)/(1+(n-1)T)$, which is larger by cross multiplication and decreases with $n$.

These estimates give $|E|^2+|1+E||v|\le1$. Indeed, subtract the proposed upper bound from one and multiply by $(5T-1)^2(5-T)(5T+1)$. On $[1/2,4/5]$ the result is
$$
(2T-1)(-460T^3+248T^2+124T-8),
$$
whose cubic factor is concave there and positive at both ends. On $[4/5,1]$ it is $3T(1-T)(140T^2-62T-22)\ge0$. Solving the logarithmic derivative equation gives
$$
b/z=1-E-\frac{E^2v}{1-(1+E)v}.
$$
The denominator has modulus at least $|E|^2>0$. The correction has modulus at most $|v|$. Therefore
$$
T\ge |b|+|c_1|\ge |z||1-E|
=T\frac{|n-1-u|}{|1-(n-1)u|}>T,
$$
where the squared moduli differ by $n(n-2)(1-T^2)$. This contradiction preserves the interior zero count throughout the deformation. In particular the derivative has a zero with $|q|<S$.

## Three critical factors

Now let $T\ge1$. Factor $P'=nz^{n-4}\prod_{i=1}^3(z-w_i)$ and write $q_i=n(1-w_i)$. Suppose each $|q_i|\ge S\ge2$. The integral of $P'$ from zero to one vanishes. With $X=n(1-z)$ and density $(n-3)z^{n-4}$ on that interval this means
$$
\mathbb E\prod_i(1-X/q_i)=0,\quad
a=\mathbb EX=\frac n{n-2},\quad B=\mathbb EX^2=\frac{2n^2}{(n-1)(n-2)},\quad C=\mathbb EX^3=3B.
$$
These moments follow from beta integrals. The [Grace-Walsh-Szegő theorem for disks](https://arxiv.org/pdf/math/0202034#page=16) applies to any selected group of reciprocal variables $1/q_i$ in this identity, since the expression is symmetric and affine in each such variable and the closed disk is convex. We may replace them by one common value $1/Z$ with $|Z|\ge S$. The value zero is allowed and corresponds to $Z=\infty$, interpreted throughout by using the leading coefficients of the homogenized expressions.

Keep $1/q_i$ fixed and merge the other two variables. The identity becomes
$$
q_i=H(Z)=\frac{aZ^2-2BZ+C}{Z^2-2aZ+B}.
$$
The denominator roots form a conjugate pair of modulus $\sqrt B<2$, since $B>a^2$ and $B\le18/5$. We use the following certified estimates.

- For $n\ge7$ we have $|H|<47/20$ on $|Z|\ge47/20$ and $\Re H<9/4$ on $|Z|\ge2$.
- At $n=6$ we have $|H|<49/20$ on $|Z|\ge49/20$. For $2\le S<49/20$ and both $|Z|,|H|\ge S$ we have $\Re H<3-4S^2/27$.

For $n\ge7$ this forces $S<47/20$. The coefficient of degree $n-2$ in $P'$ gives
$$
\frac13\Re\sum_iq_i\ge n-(n-1)S/3=1+(n-1)(3-S)/3>23/10,
$$
contradicting $\Re q_i<9/4$. For $n=6$ we first get $S<49/20$. Hence
$$
|w_i|^2=1-\Re q_i/3+|q_i|^2/36>25S^2/324.
$$
It follows that $\sum|w_i|>5S/6$, contradicting the compression inequality below. This establishes strictness for every $T>0$.

The following comparison is a case of [Malamud, Theorem 4.6](https://arxiv.org/pdf/math/0304158#page=19). For a monic polynomial with zeros $z_i$, the compression of $\operatorname{diag}(z_i)$ to the orthogonal complement of $e=(1,\ldots,1)/\sqrt n$ has characteristic polynomial $P'/n$. Indeed the associated cofactor is $P(z)e^*(zI-\operatorname{diag}(z_i))^{-1}e=P'(z)/n$, first off the zeros and hence identically. In an orthonormal Schur basis $u_j$ of this complement the diagonal entries are the critical points $w_j$ in some order. Thus $w_j=\sum_i|u_{ij}|^2z_i$. The sum over $j$ of the weights for a fixed $i$ is the corresponding diagonal entry of $I-ee^*$, namely $(n-1)/n$. In particular
$$
\sum_j|w_j|\le\frac{n-1}{n}\sum_i|z_i|.
$$

## Verification of the rational estimates

Multiply numerator and denominator of $H$ by $(n-1)(n-2)$ and denote them by $q,p$, respectively. On $Z=r e^{\mathrm i\theta}$ put $x=\cos\theta$. The program forms
$$
(M+Lr^2)|p|^2-L|q|^2-K\Re(q\overline p)=Ax^2+B_0x+C_0.
$$
Positivity gives $K\Re H+L|H|^2<M+Lr^2$. For $L\ge0$ the left side is subharmonic on the exterior including infinity. Apply the maximum principle after inversion. Sufficient conditions for positivity are $A>0$ and $4AC_0>B_0^2$, or $2A\le|B_0|$ and $A+C_0>|B_0|$. The second test places the minimum at an endpoint.

For $n\ge7$ the two triples $(M,L,K)$ are $(0,1,0)$ at radius $47/20$ and $(9,0,4)$ at radius two. At each radius $A$ and $4AC_0-B_0^2$ have degrees at most four and eight in $n$. All forward differences at seven through the respective degrees, including order zero, are positive. Newton interpolation with coefficients $\binom{n-7}j$ proves the inequalities throughout the integer range. At $n=6$ use $(0,1,0)$ at $49/20$, then cover $[2,49/20]$ by $450$ intervals $[r,h]$ of length $1/1000$. At each left endpoint take $K=1$, $M=3-4h^2/27$ and try $L=0,0.01,\ldots,0.09$ in order. The success counts are $260,2,3,3,4,6,11,19,45,97$. When $|H|\ge S\ge r$ the quadratic term can be dropped, giving the claimed upper bound. The program clears positive denominators before each sign test.

## Extension of the local argument

For $n\ge8$ this local argument allows any number of other nonzero roots. Let $\rho$ be the sum of their moduli after omitting $b$, divided by $|z|$, and let $h_0$ be the remaining sum in the logarithmic derivative. Then
$$
\rho\le\frac{(n+2)T-(n-2)}{n-1-T},\qquad |E|\le\frac{1+T}{(n-1)T-1}.
$$
Both upper bounds are convex in $T$ on $[(n-2)/(n+2),1]$ by differentiation. Their sum at the two ends is $2/(n-4)$ and $6/(n-2)$, respectively. Thus $|E|+\rho\le1$. Since $E\ne0$, $\rho<1$ and $|h_0|\le\rho/(1-\rho)$. Solving for $b$ gives
$$
\frac b z=1-E-\frac{E^2 h_0}{1-E h_0}.
$$
The last term has modulus at most $\rho$, because $1-\rho-\rho|E|\ge |E|^2>0$. Consequently
$$
T\ge|b|+\rho|z|\ge|z||1-E|
=T\frac{|n-1-u|}{|1-(n-1)u|}>T.
$$
The difference of the squared moduli in the fraction is $n(n-2)(1-T^2)>0$. The contradiction excludes boundary zeros. The argument principle preserves the interior zero count, giving a critical point with $|q|<S$.

In this extension the origin need not minimize the total distance. The local bound refers to the chosen center. For $T=1$ the non-strict version follows by continuity of the finite set of derivative roots.
