# Second singular values of rectangular kernels with positive minors of order two

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A307

Consider a positive rectangular matrix whose ordered second minors are strictly positive. We give a sharp lower bound for the effect of a class of entrywise multipliers on its second singular value. The lists indexing rows and columns need not have the same length. The symmetric eigenvalue version appears in [companion note PC-ESP-01-A305](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A305/paper.md), and [companion note PC-ESP-01-A316](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A316/paper.md) gives a different sufficient condition using ratios of minors.

For the classical Gantmacher-Krein theory see [Pinkus, Chapter 5](https://www.cambridge.org/core/books/abs/totally-positive-matrices/eigenvalues-and-eigenvectors/934B1F09D83484611D468626096798B9). We give the compound-matrix argument we need, which uses minors only up to order two.

## The two singular vectors

Let $K$ have at least two rows and two columns, positive entries and strictly positive ordered minors of order two. Perron-Frobenius applied to its two Gram matrices gives a simple leading singular value $s_1$ and matched positive unit vectors $u_1,v_1$. The second exterior power of $K$ also has positive entries, indexed by increasing pairs. The singular value decomposition shows that the largest singular value there is $s_1s_2$, with all pairwise products of distinct indices in the list of singular values. Thus $s=s_2>0$ is simple. For matched unit vectors $u,v$,

$$
              Kv=su,\qquad K^\top u=sv .
$$

The matched leading vectors $u_1\wedge u,v_1\wedge v$ have all coordinates strictly of one sign, the same sign on both sides. We can therefore choose $u,v$ so that both $u_i/(u_1)_i$ and $v_j/(v_1)_j$ are strictly decreasing. Orthogonality forces a positive part followed by a negative part on each side, with at most one intervening zero.

## The multiplier and its effect on the second singular value

Let $B$ satisfy these same conditions, of size $m\times n$ with $m,n\ge2$. Let $H$ be nonincreasing in each index and have nonnegative adjacent mixed differences

$$
       H_{ij}-H_{i+1,j}-H_{i,j+1}+H_{i+1,j+1}\ge0\qquad(i<m,\ j<n).
$$

For $A_{ij}=\exp(H_{ij}) B_{ij}$ we claim

$$
             s_2(A)\ge\exp(H_{mn})s_2(B),
$$

strictly if $H$ is nonconstant. Along $K_{ij}=\exp(\theta H_{ij})B_{ij}$, $0\le\theta\le1$, every ordered minor of order two remains positive. Indeed the condition is a strict mixed difference inequality for the entrywise logarithm on a rectangle, and the corresponding difference of $H$ is a sum of adjacent differences.

Let $p$ retain just the first $k$ entries of $u$, and $q$ the first $l$ entries of $v$, setting all others to zero. We show $Q_{kl}=p^\top Kq>0$ for every nonempty pair of prefixes. This holds if both are nonnegative. If $p\ge0$ and $q$ contains a negative entry, then $v-q\le0$, so

$$
           p^\top Kq\ge p^\top Kv=s\|p\|^2>0 .
$$

The transposed case follows in the same way. If both prefixes contain negative entries, put $p=a-b$ and $q=c-d$, with $a=u_+$, $c=v_+$ and $b,d\ge0$. The positive parts are themselves prefixes. Hence $a^\top Kq>0$ and $p^\top Kc>0$. The ratios

$$
           r_i=\frac{(Kq)_i}{(Kc)_i}=1-\frac{(Kd)_i}{(Kc)_i}
$$

are nonincreasing. Cross multiplication gives a nonnegative weighted sum of ordered second minors since the support of $c$ precedes that of $d$. Let $r_*$ be the value at the last index of the support of $a$. If $r_*\le0$ then $b^\top Kq\le0$, which suffices. Otherwise $(a_i-b_i)r_i\ge(a_i-b_i)r_*$, so multiplication by $(Kc)_i$ and summation give $Q_{kl}\ge r_*p^\top Kc>0$.

Adjoin a final row and column of zeros to $H$ and call the resulting adjacent mixed differences $h_{kl}$ for $k\le m,l\le n$. All except possibly $h_{mn}=H_{mn}$ are nonnegative, and $H_{ij}=\sum_{k\ge i,l\ge j}h_{kl}$. By simplicity the positive singular value has local differentiable normalized singular vectors, for example by the symmetric block dilation. Differentiate $Kv=su$ and multiply by $u^\top$. The unit norms cancel the vector derivatives, giving

$$
          s'=u^\top K'v=\sum_{kl}h_{kl}Q_{kl}\ge H_{mn}s .
$$

For nonconstant $H$ at least one other difference is positive. Integration proves the assertion, including equality exactly for constant $H$.

## The two spherical averages

For real $d>1$ let $\omega$ have density proportional to $(1-x^2)^{(d-3)/2}$ on $(-1,1)$, and for $d=1$ put equal masses at $\pm1$. In integer dimension this is the first coordinate of a uniform sphere point by polar integration. Put

$$
 M_j(z)=\mathbb E[\omega^j e^{z\omega}],\quad j=0,1,\qquad
 w(z)=M_1(z)/M_0(z)\qquad(z>0).
$$

Both $\log M_j(e^v)$ are strictly convex in $v$. Their second derivatives are variances of the exponents under the normalized terms of their power series, each with at least two positive terms. We need that $H(v)=-\log w(e^v)$ is positive, strictly decreasing and strictly convex. The ratio is $I_{d/2}(z)/I_{d/2-1}(z)$ by the power series for modified Bessel functions. For context on Riccati comparisons for these ratios see [Segura](https://arxiv.org/abs/2105.02524). Here is a direct proof.

The exponential tilt has mean $0<w<1$ and strictly positive variance $w'$. Beta integration, or direct inspection at $d=1$, gives the even moment ratio $(2j+1)/(2j+d)$ from order $2j$ to $2j+2$. Consequently

$$
 \begin{aligned}
 M_0''+(d-1)M_0'/z&=M_0,\qquad w'=1-w^2-(d-1)w/z,\\
 \eta&=zw'/w,\qquad D=d-1,\qquad \eta+D=z(1/w-w),\\
 L&=z(1/w+w)=\sqrt{4z^2+(\eta+D)^2},\\
 z\eta'&=\eta+D-\eta L .
 \end{aligned}
$$

Near zero the analytic expansion $\eta=1-2z^2/[d(d+2)]+O(z^4)$ gives $\eta'<0$. At a first zero of this derivative differentiation would give $z\eta''=-4z\eta/L<0$, impossible on arrival from negative values. Thus $H'=-\eta(e^v)<0$ and $H''>0$.

Take strictly increasing positive lists $r_i,t_j$ of length at least two each, arbitrary positive weights $a_i,b_j$, and $\beta>0$. Then the matrices

$$
                K^{(l)}_{ij}=a_i b_j M_l(\beta r_i t_j),\quad l=0,1,
$$

have strictly positive ordered second minors by log convexity in the log argument. The log ratio is $H(\log\beta+\log r_i+\log t_j)$, with the required monotonicity and mixed differences by convexity. At the largest pair of indices it is still positive. It follows that

$$
                  s_2(K^{(0)})>s_2(K^{(1)})>0 .
$$

## Exact numerical examples

Run **node 157V-verify.cjs** in the code directory. The input kernel is $K_{ij}=(c+ij)^p$ for indices from one. The construction selects signed vectors $u,v$ changing sign once, with $Kv,K^\top u$ having the signs of $u,v$. For $C_{ij}=u_iK_{ij}v_j$, the row and column sums give the diagonals of positive matrices $D,E$, respectively. In $D^{-1/2}CE^{-1/2}$ the square roots of these diagonals form a singular vector pair at one, with common squared norm equal to the sum of the entries of $C$. Taking entrywise absolute values of $C$ just changes row and column signs. Thus the upper left rectangular sums of $C$ test the prefix property for the signed vectors of the scaled positive kernel once the singular value is identified as the second.

The positive inertia of $CE^{-1}C^\top-\lambda^2D$ counts singular values above $\lambda$ for the scaled kernel. The program clears positive denominators and performs integer congruence elimination. It checks that exactly one exceeds one and, after multiplying the entries by $1+(m+1-i)(n+1-j)$ with the original $D,E$, at least two exceed two. The run covers 945 instances, 780 nonsquare, with 23,520 rectangular sums. These finite tests are supplementary.
