# A lower bound for the difference and an upper bound for the diameter of integral ideal pairs

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A156

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## Diameter and difference

Let $n\ge3$ and let both lists be integral. Write $c=|C|$ and let $D$ be the diameter of their union. After translation and exchange the least root is zero and $F=F_A$ exceeds $G=F_B$ by $c$. For $0\le x\le D$ we prove

$$
 \left|F(x)-c/2\right|\le c\sqrt{\frac14+\left(\frac{x(D-x)}D\right)^2}.
$$

In particular

$$
 c\ge\frac{2}{\sqrt{1+4/D^2}}\left(\frac D4\right)^{n-1},
 \qquad D\le4(c/\sqrt2)^{1/(n-1)} .
$$

If $q+q^{-1}=2+8\mathrm i/D$ with $|q|<1$, a weighted comparison also gives

$$
                         c\ge8|q|(D/4)^{n-1}.
$$

Here $|q|\to1$ as $D\to\infty$. The limiting factor eight is sharp uniformly over $n\ge3$. The fixed-degree problem is studied in [companion note PC-ESP-01-A157](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A157/paper.md), which shares the signed cut identity below.

[Niedbala Giraudin](https://hexagonmath.org/pdf/2611.00618v1) proves $c\le4(D/4)^n$ under real splitting. [Werby, Theorem 1.1](https://hexagonmath.org/pdf/2612.02971v1) bounds the gap between the two maxima by $D\sin^2(\pi/(2n))$ in our size convention, establishing a bound proposed by Chen. Since this gap is a positive integer here, $D\ge\csc^2(\pi/(2n))$. The lower bounds on $c$ below exploit the integrality of the roots.

## A signed integer at each cut

Work with integer roots. Translate the least root to zero and put $D=\max(A\cup B)$, $F=F_A$, $G=F_B$, choosing the order so $F-G=c>0$. We have $D\ge2$ since otherwise the disjoint lists would have different first moments. Take a nonroot $0<x<D$ and write $F=f_L f_R$, $G=g_L g_R$ for the factors to the left and right. Temporarily exchange colors so the two left counts $a,b$ satisfy $a\le b$, and denote the resulting signed difference by $C_0=\pm c$. Then $b\ge1$ and $r=n-a\ge1$.

At the left second-color roots $y_1,\ldots,y_b$, the Hermite interpolant of $C_0/f_R$ of degree below $b$ is

$$
                   P=\begin{cases} f_L,&a<b,\\f_L-g_L,&a=b.\end{cases}
$$

Indeed $f_L-C_0/f_R=g_Lg_R/f_R$, with the denominator nonzero at the nodes. The multiplicities thus prescribe all the requisite derivatives. The interpolant has integer coefficients. For the right first-color roots $z_1,\ldots,z_r$ define $h(T)=\prod_j(z_j-T)^{-1}$. Its divided difference at the left nodes is the coefficient of degree $b-1$ of its interpolant. We obtain

$$
 [T^{b-1}]\,P=C_0(-1)^r[y_1,\ldots,y_b]h,\qquad
 [y_1,\ldots,y_b]h=\sum_\pi\prod_{(i,j)\in\pi}(z_j-y_i)^{-1}>0 .
$$

Here a path goes from $(1,1)$ to $(b,r)$ by increasing one coordinate by one at each step, including both ends. For a single reciprocal the divided difference on any consecutive block is the product of its values, by the difference recursion. The product formula

$$
 [y_1,\ldots,y_b]\,(uv)=
 \sum_{\ell=1}^b[y_1,\ldots,y_\ell]u\,[y_\ell,\ldots,y_b]v
$$

follows by expanding $u$ in the Newton basis for the initial segments. The term with $\ell-1$ linear factors reduces the remaining interpolation to the suffix starting at $\ell$. Successive multiplication by reciprocals yields precisely the path sum, with neighboring columns meeting in one row. Coalescing nodes give the Hermite formula by continuity, since inversion modulo the monic node polynomial is continuous while the poles remain separated.

Positivity rules out $b\ge a+2$ by the degree of $P$. Restore the original colors. At a cut with $i$ roots of each color on the left, write the two lists in increasing order with multiplicities as $a_j,b_j$ and put $S_i=\sum_{j\le i}(b_j-a_j)$. The leading coefficient in the equal-count formula gives

$$
 (-1)^{n-i}S_i=|S_i|
     =c\sum_\pi\prod_{(u,v)\in\pi}(a_{i+v}-b_u)^{-1}\ge1 .
$$

The last step uses integrality. At unequal counts the two products have opposite signs.

## Summing the positive paths

Write $u_i=x-y_i>0$, $v_j=z_j-x>0$ for the distances on either side of the cut. Order each list in decreasing order, possible since divided differences are symmetric in their nodes and the product is independent of the order of poles. Multiply the path sum by $\prod_i u_i\prod_j v_j$. The initial contribution is

$$
                \frac{u_1v_1}{u_1+v_1}\le\frac{x(D-x)}D ,
$$

by monotonicity in both variables. Each step adds precisely one new row or column. At $(i,j)$ the two possible factors satisfy

$$
 \frac{u_{i+1}}{u_{i+1}+v_j}\le\frac{u_i}{u_i+v_j},\qquad
 \frac{v_{j+1}}{u_i+v_{j+1}}\le\frac{v_j}{u_i+v_j}.
$$

Take a missing edge to have weight zero. The sum of outgoing weights is at most one. Starting with one at the last position, backward induction bounds the total product weight of all continuations by one at every position. It follows that

$$
              0<[y_1,\ldots,y_b]h\prod_i u_i\prod_j v_j\le x(D-x)/D.
$$

At an equal-count cut $\prod u_i\prod v_j=|g_L(x)f_R(x)|$. Combining the two estimates gives

$$
 |g_L(x)f_R(x)|\le\frac c{|S_i|}\frac{x(D-x)}D,\qquad
 |f_L(x)g_R(x)|\le\frac c{|S_i|}\frac{x(D-x)}D ,
$$

where the second follows by exchanging colors. Multiplication gives $FG\le c^2(x(D-x)/D)^2$ since $|S_i|\ge1$. At an unequal cut this is automatic from the sign and at a root by continuity. The pointwise result follows from $(F-c/2)^2=FG+c^2/4$.

## Two extremal comparisons

Every monic polynomial of degree $n$ on $[0,D]$ has uniform norm at least $2(D/4)^n$. Compare it with $2(D/4)^n T_n(2x/D-1)$, where $T_n(\cos\theta)=\cos(n\theta)$. A smaller norm would give at least $n$ distinct zeros of the difference between consecutive alternating extrema, impossible for degree at most $n-1$. Apply this to $F-c/2$ to obtain

$$
                     2(D/4)^n\le c\sqrt{1/4+D^2/16}.
$$

Rearrangement and $D\ge2$ give the first two uniform inequalities. Every prime divisor of $c$ is at most $D$ since $c=\prod_{b\in B}|a-b|$ at any $a\in A$.

For the weighted comparison set $y=2x/D-1=\cos\theta$ and

$$
 W(y)=\sqrt{1/4+(D^2/16)(1-y^2)^2},\qquad K=D/(16|q|).
$$

The reciprocal roots in the equation for $q$ are off the unit circle since their sum is nonreal. Thus exactly one has modulus below one. The identity

$$
 1-y^2+2\mathrm i/D=\frac{(1-qe^{2\mathrm i\theta})(1-qe^{-2\mathrm i\theta})}{4q}
$$

gives $W=K|(1-qe^{-2\mathrm i\theta})(1-\overline q e^{-2\mathrm i\theta})|$. Form the real polynomial

$$
 Q(y)=K\big(T_n(y)-2\operatorname{Re}(q)T_{n-2}(y)+|q|^2 T_{|n-4|}(y)\big).
$$

Its leading coefficient is $K2^{n-1}$. Its value is the real part of

$$
             K e^{\mathrm i n\theta}
                   (1-qe^{-2\mathrm i\theta})(1-\overline q e^{-2\mathrm i\theta}).
$$

The last two factors have positive real parts and their continuous arguments sum to zero at both endpoints. Thus the total argument runs from zero to $n\pi$. By choosing successive first hits of $j\pi$ we get $n+1$ points with alternating values $\pm W$, without requiring a monotone argument. A polynomial bounded in absolute value by $W$ cannot have larger absolute leading coefficient. Otherwise scale it strictly down, choosing its sign to match the leading coefficient of $Q$. The difference would have too many zeros. Apply this to $(F(D(y+1)/2)-c/2)/c$ to get $(D/2)^n/c\le K2^{n-1}$, proving the weighted inequality. The roots in the defining equation of $q$ tend to one. Optimality for this weight alone need not imply optimality under integral splitting.

## Low-degree examples

For parametric families and background see [Borwein](https://www.math.ucla.edu/~pak/hidden/Courses/Borwein-TEP.pdf#page=4), [Matsumura and Sawa](https://link.springer.com/article/10.1007/s11139-025-01247-8), [Chen's survey](https://arxiv.org/abs/2506.11429) and [Coppersmith and coauthors](https://arxiv.org/abs/2304.11254). We use the following identities to test the orders of the bounds, with no priority claim for the parametrizations.

In degree three the stronger estimate $c\ge D(D/2-1)$ always holds. The least root must belong to $A$ and the greatest to $B$ by the signs of cubic products. Write $B=(u,v,D)$, $A=(0,D-s,D-t)$. Evaluating at the ends gives $uv=st=c/D$ and the first sums give $u+v+s+t=D$. Apply $u+v\le1+uv$ and $s+t\le1+st$ for positive integers.

**Degree three.** Take

$$
 A=(0,t+1,2t-1),\qquad B=(1,t-1,2t),\qquad t\ge3.
$$

Both sums are $3t$ and both square sums are $5t^2-2t+2$. Thus $D=2t$ and $c=2t(t-1)=D(D/2-1)$.

**Degree four.** For $t\ge3$ take

$$
 A=(1,t,3t+3,4t+2),\qquad B=(0,t+2,3t+1,4t+3).
$$

Centering at $(4t+3)/2$ gives opposite pairs of radii $(4t+1)/2,(2t+3)/2$ on one side and $(4t+3)/2,(2t-1)/2$ on the other. Their squared radii have equal sum. Hence only the constant terms differ, giving $D=4t+3$, $c=6t(t+1)(2t+1)$ and $c/D^3\to3/16$.

**Degree five.** Write $U+V\sqrt2=(3+2\sqrt2)^j$ with $j\ge2$. Take

$$
 A=(1+U,1-U,-2+V,-2-V,2),\qquad B=-A .
$$

The first and third sums on the first side are zero and $6(U^2-2V^2-1)=0$ respectively. Even moments agree by reflection. Since $U-V>1$, we have $D=2(1+U)$ and $c=8V^2(V^2-4)$, giving $c/D^4\to1/8$.

**Degree six.** For $t\ge10$ take

$$
 A=\{\pm(t-5),\pm(2t+4),\pm(3t-1)\},\qquad
 B=\{\pm(t+5),\pm(2t-4),\pm(3t+1)\}.
$$

For $u=(1,2,3)$ and $v=(-5,4,-1)$ the sums of $u_iv_i$, $u_i^3v_i$ and $u_iv_i^3$ vanish. Expanding $(u_it\pm v_i)^j$ gives the required second and fourth moments, and odd moments vanish. The two products of positive radii are $6t^3-20t^2-54t+20$ and $6t^3+20t^2-54t-20$. Subtracting their squares in absolute value gives $c=480t(t^2-1)(t^2-9)$ and $D=6t+2$, hence $c/D^5\to5/81$.

All four families attain order $D^{n-1}$. The cubic gives $c/(D/4)^2=8-16/D$, proving sharpness of the limiting factor uniformly in degree. In degrees three, four and six we can take $t$ prime. Then $t\mid c$ and $D$ has order $t$, so the exponent $1/(n-1)$ for the largest prime divisor is sharp in those degrees.

## Reproduction

Run in the code directory with assertions enabled.

```
python diameter-families.py
```

The program multiplies all factors using integer arithmetic for $6\le t\le199$ in degrees three, four and six, and $2\le j\le51$ in degree five. It verifies all nonconstant coefficients, the absolute differences and the diameters for 632 pairs. Small parameters in degree six can have repeated roots. The identities above prove the results for the full families.
