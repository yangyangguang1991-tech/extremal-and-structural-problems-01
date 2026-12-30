# A direct variance bound through exponent four fifths

## 1. The bound and its scope

Let $P$ be monic of degree $n\ge 2$, with complex roots $z_i$ and critical points $w_j$, counted with multiplicities. Put
$$
h=\max_i\min_j|z_i-w_j|,\qquad S_p(c)=\sum_i|z_i-c|^p,\qquad
\sigma_p=\min_{c\in\mathbb C}\left(S_p(c)/n\right)^{1/p}.
$$

**Theorem.** For every center $c$ and $0<p\le 4/5$,
$$
nh\le S_p(c)^{1/p},\qquad h\le n^{1/p-1}\sigma_p .
$$
The pointwise inequality is strict if two or more indices satisfy $z_i\ne c$. Among polynomials with at least two distinct zeros, equality in the second inequality occurs exactly when some zero has multiplicity $n-1$.

**Context.** The question comes from Borcea's variance problem, discussed by [Khavinson, Pereira, Putinar, Saff and Shimorin](https://arxiv.org/abs/1010.5167). For related estimates see [Eriksson](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/). [Teng Zhang, Theorem 1.4](https://hexagonmath.org/pdf/2612.04066v1#page=2) states the stronger first-deviation bound $nh\le\min_c S_1(c)$. That theorem implies the displayed estimates throughout $0<p<1$ by subadditivity. For the sharp example see [Khavinson et al., p. 5](https://arxiv.org/pdf/1010.5167#page=5) and [Zhang, Remark 1.3](https://hexagonmath.org/pdf/2612.04066v1#page=2).

The purpose here is an independent, computer-assisted proof on a smaller range. We extend the symmetric-mean argument of [A078](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A078/paper.md) and the [two-thirds estimate](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-016/two-thirds.md) by controlling products of critical moduli of every order. The finite part concerns only degrees 4 through 16. Section 9 gives two ways to reproduce it.

**Normalization.** Set $p_0=4/5$. Assume at least two roots differ from $c$. Translate $c$ to zero and scale so that $S_{p_0}(0)=1$. Every nonzero modulus is less than one. Thus
$$
T=\sum_i |z_i|<1 .
$$
We prove $nh<1$ in these coordinates. Section 10 treats the remaining configurations and the exponents below $p_0$.

## 2. Small degrees and a compression estimate

For degree two, $2h$ is the distance between the two roots and hence at most $T$.

**Cubics.** We give a short proof of the cubic case, credited to Borcea in [Zhang, p. 2](https://hexagonmath.org/pdf/2612.04066v1#page=2). Fix a root $\alpha$ and write the other two as $\alpha+u,\alpha+v$. Three times the two critical displacements from $\alpha$ are
$$
u+v\ \pm\sqrt{u^2-uv+v^2}.
$$
With $\omega=\exp(i\pi/3)$ set $A=\omega u+\bar\omega v$ and $B=\bar\omega u+\omega v$. Their sum and product are $u+v$ and $u^2-uv+v^2$. Each has modulus at most $T$, since the coefficient of $\alpha$ in the original coordinates is $-1$. Interchange $A,B$ if necessary so that $|A|\ge |B|$. If $A=0$ both displacements vanish. Otherwise take $q^2=B/A$ with $\operatorname{Re}q\ge0$. On the right half of the unit disk,
$$
|1-q+q^2|\le 1 .
$$
Indeed, the modulus on the arc is $|2\operatorname{Re}q-1|$ and its square on the diameter $q=iy$ is $1-y^2+y^4$. Apply the maximum modulus principle. One displacement times three is $A(1-q+q^2)$, so $3h\le T$.

**Products of critical moduli.** Put $m=n-1$ and let $e_j$ denote the elementary symmetric polynomial of order $j$. Apply [S. M. Malamud, Theorem 4.6](https://arxiv.org/pdf/math/0304158#page=19), with shift zero and the modulus as convex function. For $1\le j\le m$ this gives
$$
e_j(|w_1|,\ldots,|w_m|)\le (1-j/n)e_j(|z_1|,\ldots,|z_n|).
$$
For completeness, compress $D=\operatorname{diag}(z_i)$ to the orthogonal complement of the unit constant vector. The characteristic polynomial of the compression is the corresponding principal cofactor of $\lambda I-D$ in a basis starting with that vector. Away from the roots it equals $P(\lambda)\sum_i(\lambda-z_i)^{-1}/n=P'(\lambda)/n$, hence the identity holds everywhere.

Let the columns of $V$ be an orthonormal Schur basis of the compression, so $V^*DV$ is triangular with diagonal $w_i$. For every set $K$ of $j$ columns, Cauchy-Binet gives
$$
\prod_{k\in K}w_k=\sum_{|I|=j}|\det V_{I,K}|^2\prod_{i\in I} z_i .
$$
Sum the triangle inequalities over $K$. For fixed $I$ the weights sum to the principal minor of $VV^*=I_n-\mathbf{1}\mathbf{1}^*/n$ on $I$. Its eigenvalues are $1-j/n$ and $j-1$ copies of one. This proves the estimate, in particular $\sum |w_i|\le mT/n$.

## 3. A symmetric product at a hypothetical exceptional root

For the rest of the argument $n\ge4$. Suppose some root has every critical point at distance at least $1/n$. It is simple. The bound $\sum|w_i|\le mT/n<m/n$ rules out the root zero. Rotate and relabel so that this root is $z_1=t>0$. Set
$$
x_i=-\frac{w_i}{t-w_i}=1-\frac{t}{t-w_i},\quad y_i=|x_i|,
\qquad c_j(v)=\binom mj^{-1} e_j(v),\quad c_0(v)=1.
$$
Use $b_j=c_j(y)$, $b=b_1$, $B=b_2$, $u=c_1(x)$ and $s=|u|$. Then $|1-u|\le\min(nt,1+s)$ and $s\le b$. Since $y_i\le n|w_i|$, Section 2 yields
$$
b_j\le C_j=\frac{n^j e_j(|z_1|,\ldots,|z_n|)}{\binom n j},\qquad b\le T.
$$
Maclaurin's inequalities give $b_j\le b^j$ and $b_j\le B^{j/2}$ for $j\ge2$. These follow from log concavity of the normalized elementary symmetric coefficients, first for positive variables and then by continuity for zeros.

**The integral.** Define
$$
J=n\int_0^1\prod_{i=1}^m(1-v+vx_i)\,dv=\sum_{j=0}^m c_j(x).
$$
Indeed, the integral of $v^j(1-v)^{m-j}$ is $1/(n\binom mj)$. The product is $P'(t(1-v))/P'(t)$. Since $P(t)=0$ and
$$
|P'(t)|=n\prod_i|t-w_i|\ge n^{1-m},
$$
integration and the arithmetic-geometric mean inequality give
$$
|J|=\frac{n|P(0)|}{t|P'(t)|}
\le n^m\prod_{i>1}|z_i|
\le\left[n\left(\frac{1-t^{4/5}}{m}\right)^{5/4}\right]^m .
$$
In the last step the mean is taken over $|z_i|^{4/5}$ for $i>1$. A second bound on the product, retaining the largest of these terms, will be useful in Section 7.

## 4. When one large root dominates

Suppose $T>9/10$. Let $L$ be the largest root modulus and $a=L^{4/5}$. Writing $T$ as a weighted sum with weights $|z_i|^{4/5}$ gives $T\le a^{1/4}$. Combining all weights except the largest gives
$$
T\le a^{5/4}+(1-a)^{5/4}.
$$
Now $a>(9/10)^4>1/2$. The right side is increasing there and is less than $9/10$ at $4/5$. Thus $a>4/5$, $L>3/4$ and $E=T-L\le(1-a)^{5/4}<134/1000$. In particular $3E<L$. There is a unique largest root $\alpha$, and $E>0$.

**Locating a critical point.** Take the disk about $\alpha$ of radius $\rho=T/n$. We have $2\rho<L-E$ since $n\ge4$. Its closure omits zero and every other root. On the disk, after removing the singularity at $\alpha$,
$$
z(z-\alpha)\frac{P'(z)}{P(z)}
=nz-m\alpha+(z-\alpha)\sum_{z_i\ne\alpha}\frac{z_i}{z-z_i}.
$$
On the boundary the linear part has modulus at least $n\rho-L=E$, while the error has modulus at most $\rho E/(L-\rho-E)<E$. The zero of the linear part lies strictly inside, at distance $L/n$ from $\alpha$. The left side has value $\alpha$ at $\alpha$. By Rouché's theorem there is a critical point $w_*$ in the disk. In particular $t\ne\alpha$, as $\rho<1/n$.

**Excluding a second exceptional root.** We have $t\le E$. For $4\le n\le7$ each of the $n-2$ distances from $t$ to roots other than $t,\alpha$ is at most $E$, and $|t-\alpha|\le T<1$. Thus $|P'(t)|<E^{n-2}<n^{2-n}$, impossible.

For $n\ge8$ we have $|w_*|>L-\rho>0.70L$. Hence $y_*\le |w_*|/(|w_*|-t)<1.35$. By Section 2 the remaining critical moduli sum to less than $mT/n-L+\rho=E$. Therefore
$$
b<\frac{1.35+0.134n}{n-1}<0.35,\qquad
|J|\ge1-\sum_{j=1}^m b^j>1-\frac{0.35}{0.65}>0.46 .
$$
But Section 3 gives $|J|\le[(m+1)/m^{5/4}]^m\le[8/7^{5/4}]^7<0.09$. Here $(m+1)/m^{5/4}$ decreases and is less than one for $m\ge7$.

## 5. A telescoping inequality

It remains to consider $T\le9/10$. Choose any $A$ with $b\le A\le 9/10$. For $2\le j\le m$ set $D_j=uc_{j-1}(x)-c_j(x)$. The identity
$$
mj\binom mj D_j=\sum_{i<k}(x_i-x_k)^2 e_{j-2}(x_{\widehat i,\widehat k})
$$
uses the list omitting indices $i,k$. On both sides a squarefree monomial has coefficient $-j(j-1)$ and a monomial with exactly one repeated index of multiplicity two has coefficient $m-j+1$. All other coefficients vanish.

Write $x_i=y_i\eta_i$ with $|\eta_i|=1$, choosing an arbitrary phase at zero. Taking absolute values uses
$$
|x_i-x_k|^2=(y_i-y_k)^2+y_i y_k|\eta_i-\eta_k|^2.
$$
The first part gives the same identity for $y$. In the second, a fixed $j$-element set $K$ contributes its product of moduli times
$$
\sum_{i<k\in K}|\eta_i-\eta_k|^2=j^2-\left|\sum_{i\in K}\eta_i\right|^2\le j^2.
$$
It follows that $|D_j|\le b b_{j-1}-b_j+(j/m)b_j$. At $j=2$ we can also sum the squared distances exactly before division. The numerator is $m\sum y_i^2-m^2s^2$, so
$$
|D_2|\le\frac{mb^2-s^2}{m-1}-B.
$$
Relative to the preceding estimate at $j=2$, the saving is at least $G=(2B/m-(A^2-s^2)/(m-1))_+$, where $v_+=\max(v,0)$.

Now $1-(1-u)J=\sum_{j=2}^mD_j+u c_m(x)$. In summing the bounds the coefficient of $b_m$ from $D_m$ vanishes. Keeping $s$ in the last term and discarding negative intermediate coefficients gives the necessary inequality
$$
1\le A^2+\sum_{j=2}^{m-1}(A-1+j/m)_+ b_j+s b_m-G+\min(nt,1+s)|J|. \qquad \text{(1)}
$$

## 6. Large degrees and a disk argument

**For $m\ge16$.** Hölder's inequality gives $T\le(\sum |z_i|^{4/5})^{5/6}(\sum|z_i|^2)^{1/6}$. Hence
$$
B\le C_2=\frac{n}{m}\left(T^2-\sum_i |z_i|^2\right)
\le\frac{17}{16}(T^2-T^6)\le\frac{17}{16}\frac{2}{3\sqrt3}<(13/20)^2.
$$
Use $A=9/10$ in (1) and drop the saving. We have $b_j\le q^j$ for $j\ge2$ with $q=13/20$, and $|J|\le(17/32)^{16}$ by Section 3. All comparison coefficients $j/16-1/10$ for $j\ge2$ are positive, and the one at $m$ dominates $s$. Thus the right side of (1) is at most
$$
\frac{81}{100}+\frac{19}{10}(17/32)^{16}
+\frac{1}{16}\left(\frac{q}{(1-q)^2}-q\right)-\frac{q^2}{10(1-q)}
<\frac{981}{1000}.
$$

**A disk lemma for degrees four and five.** Put $v_i=t/(t-w_i)$. Then $J$ is the value at $(v_i)$ of the symmetric multiaffine polynomial $F$ obtained by integrating $n\prod(1-v_i x)$ on $0\le x\le1$. Its diagonal is
$$
g(z)=\frac{1-(1-z)^n}{z}=\sum_{j=0}^{m}(1-z)^j,\qquad g(0)=n.
$$
The Grace-Walsh-Szegő coincidence principle gives $J=g(q)$ for some $|q|\le nt$, because $|v_i|\le nt$. We include the disk argument.

If $g-J$ were zero-free on that closed disk, it would be zero-free on a larger open disk of radius $R>nt$. Fix the variables of $F-J$ one at a time to the $v_i$. With $d$ variables left, the current diagonal $f$ changes to $f(z)+(v_i-z)f'(z)/d$ by symmetry and affinity. For $|z|<R$ the ratio to $f(z)$ is the average of $1+(v_i-z)/(z-\zeta)$ over its roots $\zeta$, counting multiplicities and filling the missing places up to $d$ with ones.

At each step all zeros satisfy $|\zeta|\ge R$. Thus $u=1/(z-\zeta)$ and the filler $u=0$ lie in the closed disk $|1-zu|\ge R|u|$, convex since $|z|<R$. Its image under $u\mapsto1+(v_i-z)u$ omits zero because $|v_i|<R$. The average cannot vanish, so the new diagonal is zero-free on $|z|<R$. Induction until all variables are fixed contradicts $F(v_1,\ldots,v_m)-J=0$.

## 7. Degrees four through sixteen

The zeros of $g$ have modulus at least $2\sin(\pi/n)$. Each radius $R$ below is smaller. By the minimum modulus principle, a lower bound on the circle also holds in the disk. The bounds in the fourth column are proved in Section 9.

$$
\begin{array}{c|c|c|c|c}
n & t & R & \min_{|z|=R}|g(z)|\text{ exceeds} &\text{upper bound on } |J|\\ \hline
4 & t\le 1/5 & 4/5 & 11/10 & 64/3^{15/4}\\
4 & 1/5<t\le 8/25 & 32/25 & 1/3 & 64(73/300)^{15/4}\\
5 & t\le 1/5 & 1 & 2/3 & 625/4^5
\end{array}
$$
The last column uses Section 3, with $(1/5)^{4/5}>27/100$ in the middle row. Each entry is smaller than the lower bound in its row. Since $nt\le R$, Section 6 excludes all three ranges.

**Two masses.** Now let $4\le n\le16$ and $r=m-1$. In the following notation $L=\max_{i>1}|z_i|$, excluding the selected root. Set
$$
a=t^{4/5},\qquad c=L^{4/5},\qquad U=1-a-c,\qquad E=U\min(U,c)^{1/4}.
$$
The remaining $r$ masses are nonnegative, sum to $U$ and are at most $c$. Thus $0\le U\le rc$ and the sum of the remaining moduli is at most $E$. The derivative and integral estimates imply
$$
(t+L)(t+E/r)^r\ge n^{1-m},\qquad |J|\le I=nL\left[n(U/r)^{5/4}\right]^r .
$$
Indeed the distance to the root of modulus $L$ is at most $t+L$. Apply the arithmetic-geometric mean inequality to the other distances for the first claim and to the remaining masses for the second.

Take $A=\min(9/10,t+L+E)$. For $2\le j\le m$ put
$$
K_j=\binom n j^{-1}[X^j] (1+ntX)(1+nLX)(1+nEX/r)^r .
$$
Then $b_j\le C_j\le K_j$. For fixed sum of the remaining moduli, replacing them all by their mean increases each elementary symmetric coefficient weakly by Maclaurin's inequalities. Increasing the mean to $E/r$ preserves the upper bound.

## 8. Bounding a whole box at once

Here is the finite test for the part of the parameter space left by Section 7. It uses no discretization of complex phases or of polynomial roots.

**A band for the second mean.** Enclose $B$ by a closed interval $[l,h_0]\subseteq[0,\min(A^2,K_2)]$. Write
$$
M_j=\min(K_j,h_0^{j/2}),\qquad W=A^2-2rl/m,\qquad
F(V,W)=\sup_{s\ge0}\{sV-(s^2-W)_+/r\}.
$$
Then $b_j\le M_j$ and $G\ge(s^2-W)_+/r$. For $V\ge0$,
$$
F(V,W)=\begin{cases}
V\sqrt W & W\ge0,\ r^2V^2\le4W,\\
W/r+rV^2/4 & \text{otherwise}.
\end{cases}
$$
Indeed the linear part ends at $\sqrt W$ when $W\ge0$, and the quadratic part has vertex $rV/2$. When $W<0$ only the quadratic part occurs. The function is nondecreasing in both arguments by its supremum definition.

Bound the last three terms in (1) twice, using $nt$ and $1+s$ separately. Each bound holds for every $s$ so their minimum does as well. The resulting upper bound on the entire right side is
$$
A^2+\sum_{j=2}^{m-1}(A-1+j/m)_+M_j
+\min\{ntI+F(M_m,W),\, I+F(M_m+I,W)\}. \qquad \text{(2)}
$$

**Closed squares in the mass plane.** Begin with $[0,1]^2$. In a square with lower corner $(a_0,c_0)$ and side $d$, discard only if $a_0+c_0>1$, if $1-a_0-c_0-2d>r(c_0+d)$, or if Section 7 excludes the whole square by its small-$t$ or derivative tests. For these and subsequent upper bounds use
$$
t\le(a_0+d)^{5/4},\quad L\le(c_0+d)^{5/4},\quad U\le1-a_0-c_0.
$$
Use $c_0+d$ in the minimum defining $E$. All upper expressions for $A,I,K_j$ are nondecreasing in the substituted arguments. Cover $[0,\min(A^2,K_2)]$ using the resulting upper endpoints. A square passes if all bands give (2) strictly below one. Otherwise quarter the square and repeat. Every subdivision retains the common boundary.

## 9. Reproducible finite proof

**Circle tests.** For $R=H/K$ and threshold $a/b$ in Section 7, put $d_j=(-1)^j\binom n{j+1}H^j K^{m-j}$. With $T_k(\cos\theta)=\cos(k\theta)$, the polynomial
$$
P(x)=b^2\left(\sum_{j=0}^m d_j^2+2\sum_{k=1}^m T_k(x)\sum_{j=k}^m d_jd_{j-k}\right)-a^2 K^{2m}
$$
equals $K^{2m}(b^2|g(R e^{i\theta})|^2-a^2)$ at $x=\cos\theta$. For $i=-64,\ldots,63$ all coefficients of
$$
64^m(1+v)^m P\left(\frac{i+(i+1)v}{64(1+v)}\right)
$$
are positive. The minimum integer coefficients in table order are $142337638400$, $10724151394304$ and $4259840$. This covers the full interval, including the right endpoints by the leading coefficients.

**Integer calculation.** Run [verify.cjs](verify.cjs) with Node.js. The unit is $10^{-16}$. Multiplication of nonnegative bounds rounds up. A square root returns the smallest lattice point whose square is at least the input. Two such operations enclose a fourth root. Binomial coefficients are exact. In $W$ the subtracted term rounds down. Division of a nonpositive $W$ by $r$ truncates toward zero. Every comparison for the branch of $F$ uses the rounded inputs exactly. A band is accepted only when its upper bound is strictly below $99/100$.

At square depths below 4 the band search allows one bisection, at depths 4 through 6 it allows four, and beyond that six. Failure at square depth 16 aborts. The calculation ends by depth 10, with 1,041 excluded and 5,668 bounded squares across 13 degrees. It tests 49,853 bands including discarded attempts. The largest accepted numerator, in degree four, is $9899955263680418$ over $10^{16}$. The [integer output](node.txt) lists the degree, exclusions, bounded squares, maximum depth, band tests and largest accepted numerator after the circle tests.

**Separate rational calculation.** The [Python program](verify.py) uses a Sturm sequence after $z=R(1+iv)/(1-iv)$ and checks the missing point by the leading coefficient. It expands $K_j$ directly, uses rational arithmetic with radicals enclosed on the lattice $2^{-38}$, and tries 1, 9 or 45 equal bands. For any $0<\lambda\le1$, replacing $(s^2-W)_+$ by $\lambda(s^2-W)$ gives $F(V,W)\le\lambda W/r+rV^2/(4\lambda)$. At $V=0$ zero is an upper bound. The second test uses $199/200$ as its strict cutoff. See the [rational output](python.txt).

## 10. Sharpness and concentration

Sections 2 through 9 exclude a root at distance at least $1/n$ from all critical points when $S_{4/5}(0)=1$ and two or more roots are nonzero. Reversing the translation and scaling proves the strict bound at $4/5$.

**One exceptional zero.** If all roots equal the prescribed center then both sides vanish. If exactly one root differs, normalize the polynomial to $P(z)=z^{n-1}(z-1)$. Its derivative is $z^{n-2}(nz-(n-1))$. Thus $h=1/n$, including $n=2$. For $0<p\le 4/5$ any center $c$ satisfies
$$
(n-1)|c|^p+|1-c|^p\ge (|c|+|1-c|)^p\ge1.
$$
The center zero attains one. This proves sharpness for every degree.

**Lower exponents.** For $0<p<4/5$ and $S_p(c)>0$ write $v_i=|z_i-c|^p/S_p(c)$ and $v=\max_i v_i$. The $v_i$ sum to one. Hence
$$
\frac{nh}{S_p(c)^{1/p}}\le
\frac{S_{4/5}(c)^{5/4}}{S_p(c)^{1/p}}
=\left(\sum_i v_i^{4/(5p)}\right)^{5/4}
\le v^{1/p-5/4}.
$$
This gives strictness whenever at least two indices have positive mass. A minimizing center exists by continuity and growth at infinity. At such a center equality for a nonconstant root list requires exactly one exceptional index, so the example above gives the entire equality class.

**Near equality.** Suppose $0<p<4/5$, $0\le\varepsilon<1$ and $nh\ge (1-\varepsilon) S_p(c)^{1/p}>0$. Then a single index carries at least the fraction
$$
(1-\varepsilon)^{1/(1/p-5/4)}
$$
of the total $p$-mass around $c$. The conclusion applies in particular at a minimizing center.

The next section gives a separate estimate for small deficits that remains valid at $p=4/5$.

## 11. A concentration bound including the endpoint

Let $\kappa=1001/1000$. For every center $c$ we have
$$
nh\le\max\{S_1(c),\,\kappa^{-1} S_{4/5}(c)^{5/4}\}. \qquad \text{(3)}
$$
In particular, suppose $0<p\le4/5$, $0\le\varepsilon<1/1001$ and $nh\ge(1-\varepsilon) S_p(c)^{1/p}>0$. Then
$$
\max_i\frac{|z_i-c|^p}{S_p(c)}
\ge (1-\varepsilon)^{p/(1-p)} .
$$
Indeed, monotonicity of the unnormalized power sums after taking the corresponding roots gives $S_{4/5}(c)^{5/4}\le S_p(c)^{1/p}$. The strict restriction on $\varepsilon$ forces $nh\le S_1(c)$ by (3). With $v_i$ and $v$ as in Section 10, $S_1(c)/S_p(c)^{1/p}=\sum v_i^{1/p}\le v^{1/p-1}$. At the endpoint the exponent in the concentration bound is four.

The stronger first-deviation statement discussed in Section 1 would imply (3) immediately. Here we give a proof with the same inputs as Sections 2 through 9.

**Dominant root.** Normalize the center to zero and $S_{4/5}(0)$ to one. The constant configuration and the one-exception case follow directly. Degrees two and three satisfy $nh\le T$ by Section 2. For $n\ge4$, assume a root $t$, after rotation, has distance greater than $\max(T,\kappa^{-1})/n$ from every critical point. The compression bound rules out $t=0$.

If $T>9/10$, the disk of Section 4 supplies a critical point at distance less than $T/n$ from the largest root. The selected root is therefore another one. In the notation of that section $t\le E<0.134$. For $4\le n\le7$ the derivative at this root would satisfy
$$
\kappa^{-m} n^{1-m}<|P'(t)|<E^{n-2}.
$$
This is impossible since $\kappa^{n-1}(0.134n)^{n-2}<1$ for each of the four degrees. For $n\ge8$ the large critical point still has $y_*<1.35$, while the other critical moduli sum to less than $E$. The inequalities $y_i\le\kappa n |w_i|$ and Section 3 now give
$$
b<\frac{1.35+0.134\kappa n}{n-1}<0.35,\qquad
|J|\le\left(\frac{8\kappa}{7^{5/4}}\right)^7<0.09 .
$$
The upper bound on $J$ uses the derivative bound above and the decreasing base $\kappa(m+1)/m^{5/4}$ for $m\ge7$. The same geometric sum as in Section 4 gives $|J|>0.46$, a contradiction.

**The complementary case.** Suppose $T\le9/10$. Dilate all roots and critical points by $\kappa$. Distances from the selected root now exceed $1/n$. Use the dilated moduli in Sections 3 and 5. The coefficient identity and its proof of (1) only need $b\le A<1$, so we may use $A\le0.9\kappa$. The normalized masses are still those before dilation. In particular the unscaled right side of the product bound for $|J|$ acquires the factor $\kappa^m$.

For $m\ge16$ the bound on $B$ becomes $\kappa^2(17/16)\,2/(3\sqrt3)<(13/20)^2$. Use $A=0.901$ and $q=13/20$ in the infinite sum of Section 6. It bounds the right side of (1) by
$$
0.901^2+1.901(17\kappa/32)^{16}
+\frac{q/(1-q)^2-q}{16}-\frac{0.099q^2}{1-q}<0.984 .
$$

**Finite degrees.** In Section 7 keep the radii and the tests on $t$ with $t$ now the dilated selected modulus. Multiply the last column of the circle table by $\kappa^{n-1}$. The middle row is valid because $(1/(5\kappa))^{4/5}>27/100$. Each adjusted upper bound is strictly below the corresponding circle minimum.

Use the original masses $a,c$ and $U=1-a-c$ for the closed squares. In the remaining tests put
$$
t=\kappa a^{5/4},\qquad L=\kappa c^{5/4},\qquad
E=\kappa U\min(U,c)^{1/4}.
$$
The derivative test is unchanged in these dilated variables. Use
$$
A=\min(0.9\kappa,t+L+E),\qquad
I=nL\left[n\kappa(U/r)^{5/4}\right]^r .
$$
These are exactly the bounds from the arithmetic and geometric means after dilation. The coefficient caps $K_j$ use the new $t,L,E$. The mass constraints and band argument are unchanged. Both verification programs carry out this second pass after the unit-scale calculation. At scale $1001/1000$ the integer test checks 57,884 bands, and the rational calculation checks 110,693 intervals. Both exclude the entire remaining region. This proves (3).
