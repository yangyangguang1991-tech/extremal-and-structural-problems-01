# The first variance bound with at most four outliers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A080

**Claim.** If a complex polynomial has degree $n\ge8$ and one zero has multiplicity at least $n-4$, every root has a critical point at distance at most $\sigma_1$. In the nonconstant-root case equality is possible only at the isolated root of a multiple of $(z-c)^{n-1}(z-a)$ with $a\ne c$, where it is attained.

[Khavinson et al.](https://arxiv.org/abs/1010.5167) discuss Borcea's conjecture. [Eriksson (Theorem 6.1(i))](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/ARR-2026-6G4VMGFC1Z9SVA3M-v1.pdf#page=13) uses beta integrals and Grace apolarity to bound the critical distance in terms of the distance to a repeated root. [Zhang (Theorem 1.4)](https://hexagonmath.org/pdf/2612.04066v1#page=2) states the first-deviation bound in all degrees. Our independent proof uses the sum of the distances to the repeated root and determines equality for up to four outliers.

Let $P$ have degree $n$, with zeros counted with multiplicity, and put $\sigma_1=\min_u n^{-1}\sum_{P(\xi)=0}|\xi-u|$. We bound the distance from any zero to the closest zero of $P'$. If all roots agree the distance is zero. A repeated root is itself critical. A root with multiplicity at least $n/2$ minimizes the sum of distances, because moving the center a distance $s$ from that root adds at least $ns/2$ there and saves at most $ns/2$ elsewhere. For a simple target, an affine change places the repeated center at zero and the target at one.

Take $P=z^{n-4}(z-1)\prod_{i=1}^3(z-b_i)$ and put $T=\sum|b_i|$, $S=1+T$. Some $b_i$ may vanish. The normalized mean deviation is $S/n$.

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

## Moment reduction for larger sums

Assume $S\ge2$. Write $P'=nz^{n-5}\prod_{i=1}^4(z-w_i)$, $q_i=n(1-w_i)$ and suppose every $|q_i|\ge S$. Since $P(0)=P(1)=0$, the integral of $P'$ from zero to one vanishes. For $Y=n(1-z)$ with $z$ of density $(n-4)z^{n-5}$ on $[0,1]$, this gives
$$
\mathbb E\prod_{i=1}^4(1-Y/q_i)=0,\qquad
D\,\mathbb E(1,Y,Y^2,Y^3,Y^4)=(D,a,b,c,d)
$$
with the beta integral values
$$
D=(n-1)(n-2)(n-3),\quad a=n(n-1)(n-2),\quad b=2n^2(n-1),\quad c=6n^3,\quad d=24n^3 .
$$
The [Grace-Walsh-Szegő theorem for disks](https://arxiv.org/pdf/math/0202034#page=16) applies to any selected group of reciprocal variables $1/q_i$ in this identity, since the expression is symmetric and affine in each such variable and the closed disk is convex. We may replace them by one common value $1/Z$ with $|Z|\ge S$. The value zero is allowed and corresponds to $Z=\infty$, interpreted throughout by using the leading coefficients of the homogenized expressions.

The following comparison is a case of [Malamud, Theorem 4.6](https://arxiv.org/pdf/math/0304158#page=19). For a monic polynomial with zeros $z_i$, the compression of $\operatorname{diag}(z_i)$ to the orthogonal complement of $e=(1,\ldots,1)/\sqrt n$ has characteristic polynomial $P'/n$. Indeed the associated cofactor is $P(z)e^*(zI-\operatorname{diag}(z_i))^{-1}e=P'(z)/n$, first off the zeros and hence identically. In an orthonormal Schur basis $u_j$ of this complement the diagonal entries are the critical points $w_j$ in some order. Thus $w_j=\sum_i|u_{ij}|^2z_i$. The sum over $j$ of the weights for a fixed $i$ is the corresponding diagonal entry of $I-ee^*$, namely $(n-1)/n$. In particular
$$
\sum_j|w_j|\le\frac{n-1}{n}\sum_i|z_i|.
$$

## Two variables kept separate

First take $2\le S\le2.46$. Use one of the 23 intervals $[r,h]$ with $r=2,2.02,\ldots,2.44$ and $h=r+0.02$ containing $S$. Order the $w_i$ by decreasing modulus. The compression bound implies
$$
|w_3|\le u=(n-1)h/(3n),\qquad |w_4|\le v=(n-1)h/(4n).
$$
Merge the first two reciprocals. After multiplying the moment equation by $DZ^2q_3q_4$, set
$$
A=n^2(DZ^2-2aZ+b),\quad B=n(aZ^2-2bZ+c),\quad C=bZ^2-2cZ+d,
$$
$$
G=A-2B+C,\qquad J=B-A .
$$
The resulting equation is $G+J(w_3+w_4)+Aw_3w_4=0$. Direct expansion shows that $G$ is a nonzero multiple of $Z^2-2nZ/(n-1)+2n/(n-1)$. Both roots have modulus $\sqrt{2n/(n-1)}<2$.

On $|Z|=r$ the integer certificate below verifies positivity of $p_0,R,W_0$, where
$$
p_0=|G|^2-u^2|J|^2,\quad q_0=|J|^2-u^2|A|^2,\qquad
R=p_0+v^2q_0,\qquad W_0=R^2-4v^2|\overline GJ-u^2\overline JA|^2.
$$
Thus $|G|>v|J|$, and on $|w_4|=v$,
$$
|G+Jw_4|^2-u^2|J+Aw_4|^2\ge R-2v|\overline GJ-u^2\overline JA|>0.
$$
Apply the maximum modulus principle in $w_4$ to $(J+Aw_4)/(G+Jw_4)$, whose denominator has no zeros on the closed disk. We obtain $|G+Jw_4|>u|J+Aw_4|$ throughout. On the circle for $Z$, add $Jw_4$ to $G$ and then add $w_3(J+Aw_4)$. Both additions preserve the two interior zeros by Rouché's theorem. The polynomial has degree at most two, so it has no exterior zero, even at infinity. This contradicts $|Z|\ge S$.

## One variable kept separate

For $S\ge2.46$ define
$$
p=DZ^3-3aZ^2+3bZ-c,\qquad q=aZ^3-3bZ^2+3cZ-d,\qquad U=np-q,\qquad F=Zp-q.
$$
The Schur tests below put all zeros of $U$ inside radius $2.46$ and all zeros of $F$ inside radius $3.5$. Merging all four variables gives $F(Z)=0$, hence $S<3.5$. Keeping $1/q_i$ and merging the other three gives $q_i p(Z)=q(Z)$. Since $U$ does not vanish, neither $p(Z)$ nor $w_i$ can vanish. We have
$$
K(Z)=np(Z)/U(Z)=1/w_i,\qquad |K(Z)-1|=|q_i||K(Z)|/n.
$$

Choose a containing interval $[r,h]$ with $r=2.46,2.48,\ldots,3.48$ and $h=r+0.02$. Round $((h-1)/3)^{3/2}$ upward to four decimal places and call the result $H_h$. Use $L=0$ for $r<3$, $L=3$ for $3\le r<3.2$ and $L=5$ otherwise. On $|Z|=r$ the program proves
$$
W=n|U|^2-(n-2)H_h\left((n^2-Lr^2)|p|^2+L|q|^2\right)>0 .
$$
The function
$$
\Phi=(1-Lr^2/n^2)|K|^2+L|K-1|^2
$$
is subharmonic on the exterior including infinity. Indeed its combined coefficient of $|K|^2$ is $1+L(1-r^2/n^2)>0$ and the rest is harmonic. The circle bound and inversion give $\Phi<1/((1-2/n)H_h)$ on the closed exterior. At the point obtained for each $q_i$ we have $\Phi\ge |K|^2$, so all four $|w_i|^2>(1-2/n)H_h$. Since $(1-2/n)^2>1-4/n$ we get
$$
\prod_i|w_i|>(1-4/n)((S-1)/3)^3.
$$
But comparison at degree $n-5$ in the derivative gives $\prod_i|w_i|=(1-4/n)\prod_j|b_j|$, contradicting the arithmetic-geometric mean inequality. This completes the proof subject to the following finite sign checks.

## How the certificate covers all degrees

All terminating decimals above are exact rationals. Write $Z=r e^{\mathrm i\theta}$ and $X=\cos\theta$. For a product with one conjugated polynomial the real part is a sum of cosines of angle differences. The imaginary part for the quadratic products has a factor $\sin\theta$, leaving a linear polynomial in $X$. Its square contributes the factor $1-X^2$. These expansions account for the real and skew products in the code.

The degree bounds in $n$ for $A,B,C$ are $5,4,3$. Clearing denominators gives degrees at most $12,14,28$ for $n^2p_0,n^4R,n^8W_0$, with degree at most four in $X$. For the other intervals $p,q$ have degree at most three in $n$, $U$ at most four, so $W$ has degree at most nine in $n$ and three in $X$. The integer defining the upward rounding is tested by squaring both it and its predecessor after scaling by $10^4$.

For each polynomial the program checks every forward difference at eight, including order zero, up to its degree in $n$. Strict positivity of those differences on $[-1,1]$ implies positivity at every integer $n\ge8$ by Newton interpolation with nonnegative coefficients $\binom{n-8}j$. To check the interval, replace $X$ by $2z-1$. For power coefficients $a_j$ through degree $d_0\le4$, the Bernstein coefficients are $\sum_{j=0}^k a_j\binom kj/\binom{d_0}j$. Positivity of all of them suffices because the basis is nonnegative and sums to one on $[0,1]$. Midpoint subdivision by de Casteljau's rule, with positive common factors cleared, succeeds within ten levels.

Finally apply the real Schur recursion to $U(2.46z)$ and $F(3.5z)$. In a descending coefficient vector $v_0,\ldots,v_k$ let $A_0=v_0$ and $B_0=v_k$. Check $A_0\pm B_0>0$ and pass to $A_0v_j-B_0v_{k-j}$ for $0\le j<k$. If $f$ is the current polynomial, the new one is $(A_0f-B_0z^kf(1/z))/z$. An interior-root certificate for the new polynomial excludes unit-circle zeros of $f$, since real coefficients would give a common boundary zero. On the circle the reflected polynomial has the same modulus as $f$, so Rouché's theorem proves the backward induction. The starting degrees in $n$ are at most four and three, and each step at most doubles the degree. The same forward differences verify the required signs. The script performs two Schur tests and the 23 and 52 interval tests.
