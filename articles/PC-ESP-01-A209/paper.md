# Exact omission of residue classes under limited independence

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A209

Let $U$ be uniform on $\{0,1\}^n$, let $X$ be Hamming weight, and let $B$ have the binomial law with parameters $n,1/2$. A law $D$ is $k$-wise uniform if every choice of at most $k$ bits has uniform joint distribution. We allow arbitrary probability weights. All logarithms are natural.

[Boppana, Hastad, Lee and Viola, after Theorem 4](https://people.kth.se/~johanh/bhlv.pdf#page=3) conjectured a positive absolute linear order of uniformity on the complement of any prescribed residue class of $X$. They also asked when the residue law is close to uniform. Their Theorems 2 and 3 study support entirely inside a specified class. That requires a separate argument.

**Theorem.** Let $A(n,m,c)$ be the largest possible $k$ with $X$ avoiding $c\bmod m$ almost surely. Uniformly over odd $m\ge3$ and all $c$,

$$
    A(n,m,c)=n\left(1-\sin\frac{\pi}{2m}\right)
              +O\big(n^{1/3}(\log(2n))^{2/3}\big).
$$

For even $m$ the answer is $n-1$ for a nonempty forbidden class by parity, and $n$ for an empty class. Thus the supremum asymptotic uniform fraction is $1/2$, attained as a limiting obstruction at $m=3$. Any smaller positive fraction works for all sufficiently large $n$. Decreasing it if necessary gives a positive absolute constant with the integer part convention for every $n\ge1$.

For fixed odd $m$ and order fraction bounded above the displayed threshold by a positive gap, every residue law is exponentially close to uniform in total variation. We will also characterize the limiting residue laws at all noncritical fractions for fixed $m$, including even moduli. The interpolation estimate below is shared with the [study of character errors PC-ESP-01-A210](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A210/paper.md). The exact one-class support problem is treated in a [separate study PC-ESP-01-A211](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A211/paper.md).

## The one-sided polynomial constraint

Averaging a law over coordinate permutations preserves the law of $X$ and all the required marginals. A symmetric law is $k$-wise uniform exactly when it agrees with $B$ on moments through degree $k$. Indeed $\mathbb E(X)_{\underline j}/(n)_{\underline j}$ is the probability of ones on any $j$ specified coordinates, using falling factorials. Inclusion and exclusion give all other patterns. Conversely one may first sample the weight and then choose a uniform point of that layer.

For $k<n$, put $d=n-k-1$. The possible weight laws are exactly

$$
        \Pr_D(X=j)=2^{-n}\binom nj(1+(-1)^j P(j)),\qquad
        \deg P\le d,\qquad (-1)^j P(j)\ge-1\quad(0\le j\le n)
$$

with $P$ real. Indeed the $n$th finite difference annihilates $P$ times any polynomial of degree at most $k$. The homogeneous moment equations have nullity $n-k=d+1$ by the Vandermonde determinant and the displayed linear perturbation is injective. In particular the constraint is one-sided. Requiring $|P(j)|\le1$ is sufficient in a construction but would restrict the problem in an upper bound.

## Growth from alternating interpolation

For $0\le a\le1$ put

$$
 \rho_a(x)=\frac2\pi\arcsin\min\left(1,\frac{a}{2\sqrt{x(1-x)}}\right),
 \qquad U_a(z)=\int_0^1\log|z-x|\rho_a(x)\,dx .
$$

Endpoint values of the density do not matter. This is a mixture of arcsine laws. With $R_t=\sqrt{1-t^2}/2$, let $\nu_t$ be the law of $1/2+R_t\cos v$ for $v$ uniform on $[0,\pi]$. Its density in the open interval is $2/(\pi\sqrt{4x(1-x)-t^2})$. Integration gives $\rho_a\,dx=\int_0^a\nu_t\,dt$, of mass $a$, with $\rho_1=1$.

The potential of a single such law of radius $R>0$ is

$$
 V_R(z)=\log(R/2)+\log|w|,\quad
 z=\tfrac12+\tfrac R2(w+w^{-1}),\quad |w|\ge1.
$$

Indeed factor the difference from $1/2+R\cos v$ as $R(w-e^{iv})(w-e^{-iv})/(2w)$ and apply the circular logarithmic mean, including the boundary by continuity. In particular $U_a$ takes its real minimum at $1/2$. Also

$$
                V_R(x+iy)-V_R(1/2)\ge\operatorname{arsinh}(|y|/R)
$$

with equality for $x=1/2$, since $|y|\le R\sinh(\log|w|)$.

For $1\le k<n$ set $a=(d+2)/n\le1$. For $0\le j\le d+1$ choose

$$
 n\int_0^{x_j}\rho_a(t)\,dt=j+1/2,\qquad
 h_j=j+2\left\lfloor\frac{nx_j-j}{2}\right\rfloor,\qquad u_j=h_j/n.
$$

The bound $\rho_a\le1$ gives $nx_{j+1}-nx_j\ge1$ and $nx_j\ge j+1/2$. Thus the $h_j$ are strictly increasing integers in the grid with parity $j$. Write $S(z)=\prod_j(z-u_j)$. The coefficient of degree $d+1$ in the Lagrange interpolation of $P(nz)$ vanishes. Since the signs of $S'(u_j)$ alternate, this gives

$$
 \sum_j\frac{(-1)^{h_j}P(h_j)}{|S'(u_j)|}=0,\qquad
 \sum_j\frac{|P(h_j)|}{|S'(u_j)|}\le2\sum_j\frac1{|S'(u_j)|}.
$$

The negative summands in the first sum have numerators of magnitude at most one. The estimate follows by balancing the two signs.

Uniformly on each fixed compact set we have

$$
 \log\left|\frac{S(z)}{z-u_j}\right|\le nU_a(z)+O(\log(2n)),\qquad
 \log|S'(u_j)|\ge nU_a(1/2)-O(\log(2n)).
$$

The quotient denotes a polynomial. The discrepancy of the node count against $n\rho_a\,dx$ on intervals is bounded by an absolute constant by quantile placement and rounding by less than $2/n$. This remains true after deleting one point. Integrate by parts against $\log\max(|z-t|,1/n)$, whose supremum norm and total variation are $O(\log(2n))$. The integral lost by truncation is $O(1)$ after multiplication by $n$, since $\rho_a\le1$. Restoring the discrete logarithm decreases the sum or leaves it unchanged. At $u_j$ with its own factor removed it leaves the sum unchanged by spacing. These observations prove both bounds. Lagrange interpolation therefore gives the uniform estimate

$$
           |P(nz)|\le (2n)^C\exp\{n(U_a(z)-U_a(1/2))\},
$$

where $C$ depends only on the compact set. No bound at the ends of the grid was assumed.

## A quantitative obstruction to exact omission

Let $m\ge3$ be odd and put $s_m=\sin(\pi/(2m))$. If the residue $c$ is omitted, $P(c+jm)=(-1)^{c+j+1}$ at every such weight. We show that for $1\le k<n$ this requires

$$
         a\ge s_m-O\left((\log(2n)/n)^{2/3}\right),\qquad a=(d+2)/n,
$$

uniformly in $m,c$. Suppose $\Delta=s_m-a>0$ and $\Delta\ge K(\log(2n)/n)^{2/3}$ with a sufficiently large absolute $K$. Then $a\le1/2$, $m\le\pi/(2\Delta)$, and $n$ may be assumed large.

Write $z=1/2+x+iv$. For $|x|\le1/6$ and $|v|$ sufficiently small,

$$
 U_a(z)-U_a(1/2)\le |v|(2\arcsin a+C_0 x^2).
$$

In fact the real part of the point lies inside every interval in the mixture, and every radius is at least $\sqrt3/4$. Above that interval the magnitude of the derivative of the complex potential is $|(x+iv)^2-R^2|^{-1/2}\le(R^2-x^2)^{-1/2}$. This follows by differentiating the expression in $w$ above. Integrate vertically, expand the uniform bound $1/R+O(x^2)$, then integrate in $t$.

Choose $C_1>C_0+1$, put $y=\epsilon\sqrt\Delta$ with $\epsilon>0$ a small absolute constant, and integrate

$$
  \frac{\pi n}{m}
  \frac{P(nz)\exp(-C_1 n y(z-1/2)^2)}{\sin(\pi(nz-c)/m)}
$$

around a rectangle at heights $\pm y$. Take its two vertical sides at $1/8\le |x|\le1/6$ on opposite sides of the center and halfway between consecutive poles in real part. This is possible since $m/n=o(1)$. The inverse sine is bounded on the contour by $C\exp(-\pi n|v|/m)$, using $ny/m\ge 2\epsilon n\Delta^{3/2}/\pi$ on the horizontal sides. By the interpolation estimate, apart from a polynomial factor in $n$, the integrand is bounded by the exponential of $n$ times

$$
 -2\Delta |v| -(C_1-C_0)y x^2+C_1 y^3.
$$

Here $\pi/m-2\arcsin a\ge2\Delta$. On the horizontal sides this is at most $-\Delta y$ for $C_1\epsilon^2\le1$. On the vertical sides it is at most $-c_0 y$ with $c_0>0$ by decreasing $\epsilon$ once more. Thus the integral tends uniformly to zero for large $K$.

But the residues all have the same sign $(-1)^{c+1}$, since $m$ is odd. The pole nearest $1/2$ contributes magnitude at least $\exp(-C_1 y m^2/(4n))$, which tends to one since $y m^2/n\ll 1/(n\Delta^{3/2})$. This contradicts the residue theorem. A law with $k=n$ is uniform and cannot omit a nonempty class. Empty classes require $m>n+1$, where the proposed error already covers $n s_m$ on the scale of $k$.

## Approximation on the integer grid

We need a quantitative approximation for frequencies $|\omega|\le\pi/3$ and a fixed-gap version for arbitrary $|\omega|\le\pi$. Use the orthogonal projection for the uniform probability measure on $\{0,\ldots,n\}$. Write $s=\sin(|\omega|/2)$. If $s\le1/2$, $0<\eta<1/4$ and $d/n\ge s+\eta$, projection of $e^{i\omega x}$ to degree $d$ has maximum error at most

$$
              C\sqrt{n+1}\exp(-c n\eta^{3/2})
$$

with absolute constants. For fixed $\eta>0$ the same assertion with constants depending on $\eta$ holds throughout $s+\eta\le d/n\le1$.

In the orthonormal basis of polynomials with positive leading terms, multiplication by $x$ has a real symmetric tridiagonal matrix $J$ with off-diagonal entries

$$
           b_j=\frac{j\sqrt{(n+1)^2-j^2}}{2\sqrt{4j^2-1}},
                    \qquad 1\le j\le n .
$$

For completeness the monic orthogonal polynomials are

$$
 Q_j(x)=\frac{j!}{(2j)!}\Delta^j[(x)_{\underline j}(x-n-1)_{\underline j}],
                 \qquad \Delta f(x)=f(x+1)-f(x).
$$

The bracket vanishes on $0,\ldots,j-1$ and $n+1,\ldots,n+j$. Thus in pairing with $f$ we may move the differences to $f$ as $(-1)^j\nabla^j$ with $\nabla f(x)=f(x)-f(x-1)$, summing the resulting product from $j$ to $n$. This proves orthogonality. Taking $f=Q_j$ gives the unweighted sum of squares

$$
 h_j=\frac{(j!)^4}{(2j)!}\binom{n+j+1}{2j+1}
$$

by the convolution of $\binom xj$ with $\binom{n+j-x}j$. Degree and symmetry give tridiagonality and comparison of leading terms gives $b_j^2=h_j/h_{j-1}$.

By conjugation assume $\omega\ge0$. The coefficient vector of $e^{itx}$ solves $\psi'=iJ\psi$, $\psi(0)=e_0$. Set $L=un$, $F_0=0$ and

$$
           F_j-F_{j-1}=\operatorname{arsinh}(L/(2b_j)),\qquad
           v_j=e^{F_j}\psi_j .
$$

Pair neighboring terms when differentiating the squared norm. The diagonal cancels and we get

$$
 \frac{d}{dt}\sum|v_j|^2\le
 \sum_{j=1}^n4b_j\sinh(F_j-F_{j-1})|v_{j-1}v_j|
          \le2L\sum|v_j|^2 .
$$

For $d<n$ the discarded tail has norm at most $\exp(L\omega-F_{d+1})$. Take $z=s+\eta/2$. For $z\le3/4$, uniformly in $u>0$,

$$
 F_{\lfloor zn\rfloor}\ge 2un\arcsin z-O(u+nu^3).
$$

Indeed $n/(2b_j)=2(1-(j/n)^2)^{-1/2}+O(1/n+j^{-2})$ through that index. Use $\operatorname{arsinh} x\ge x-x^3/6$ for $x\ge0$ and a Riemann sum with bounded derivative. Since $2\arcsin z\ge\omega+\eta$, choose $u$ a small absolute multiple of $\sqrt\eta$ and convert the probability norm to maximum norm at cost $\sqrt{n+1}$. The proof for fixed $\eta$ uses $z\le1-\eta/2$ and constants depending on that gap. For $d=n$ the error vanishes. The projection is linear, so the same estimates hold for mixtures with total variation at most one on the permitted frequencies.

## Exact interpolation on the deleted class

For odd $m$ write $s_m=\sin(\pi/(2m))$, $H_c=\{0,\ldots,n\}\cap(c+m\mathbb Z)$. If $m>n$ there is at most one forbidden weight, so uniform sampling at the opposite parity gives order $n-1$ whenever needed. Otherwise use

$$
 g(x)=(-1)^{c+1}\cos(\pi(x-c)/m),\qquad
 g_h(x)=\frac{m}{2\pi}\int_{-\pi/m}^{\pi/m} e^{it(x-h)}\,dt
                            \quad(h\in H_c).
$$

On $H_c$, $g(j)=(-1)^{j+1}$ and $g_h(j)=\mathbf1_{h=j}$. All functions have magnitude at most one on the real axis. Off $H_c$ at integer arguments $|g|\le\cos(\pi/m)\le1-2/m^2$.

Set $\eta=K(\log(2n)/n)^{2/3}$ and $d=\lceil n(s_m+\eta)\rceil$. For large $n$ and sufficiently large fixed $K$, projection gives real polynomials $P_0,R_h$ approximating $g,g_h$ on the grid with error $E\le n^{-6}$, uniformly in $m$. The matrix $(R_h(j))_{j,h\in H_c}$ differs from the identity by at most $(n+1)E$ in maximum absolute row sum. Solving against the residual $g-P_0$ there gives coefficients $|c_h|\le2E$. Hence

$$
                       P=P_0+\sum_{h\in H_c}c_h R_h
$$

agrees exactly with $g$ on the forbidden class and differs from it elsewhere by at most $E+2(n+1)E(1+E)<2/m^2$. It satisfies the polynomial constraint with order $n-d-1$ and zero mass on $H_c$. This proves the matching quantitative lower bound.

## A frequency estimate by projection

Use the orthonormal Walsh basis $\prod_{i\in S}(2x_i-1)$ under $U$. Multiplication by $X$ connects only levels at distance at most one and has norm at most $n$. Write $\Pi_j$ for projection to degrees at most $j$, $f_t=e^{itX}$ and $q_t=\Pi_j f_t$. For $2(j+1)\le k$,

$$
 (\partial_t-iX)q_t=R_t=i(\Pi_j X-X\Pi_j)f_t,\qquad
 \|R_t\|_{L^2(D)}=\|R_t\|_{L^2(U)}
          \le n\Pr(\operatorname{Bin}(n,\sin^2(t/2))\ge j)^{1/2}.
$$

Indeed the input and output levels of the commutator are $j,j+1$ and the two crossing blocks have orthogonal ranges. The squared energies of $f_t$ have the indicated binomial distribution, by expanding the product with factors $\cos(t/2)+i(2x_i-1)\sin(t/2)$ and the overall phase $e^{int/2}$. Squaring a polynomial of degree at most $j+1$ uses only the prescribed marginals, also for complex absolute squares. Integrating after multiplication by $e^{-itX}$ gives for $0\le t\le\pi$ and $V=U,D$

$$
 \|f_t-q_t\|_{L^2(V)}
       \le nt\Pr(\operatorname{Bin}(n,\sin^2(t/2))\ge j)^{1/2}.
$$

For $0<\omega\le\pi$ take $j=\lfloor k/2\rfloor-1\ge0$, $t=\omega/2$. Both norms of $q_t$ are equal and at most one. The expectations of $q_t^2$ agree as well. Apply Cauchy-Schwarz to the difference of squares for each law to obtain

$$
 |\mathbb E_D f_\omega-\mathbb E_U f_\omega|
       \le 2n\omega\Pr(\operatorname{Bin}(n,\sin^2(\omega/4))\ge j)^{1/2}.
$$

This is exponentially small if $k/n\ge1-\cos(\omega/2)+\epsilon$ for fixed $\epsilon>0$ by the binomial tail bound. Negative frequencies follow by conjugation.

## The limiting polytope

Fix $m\ge2$ and $k_n/n\to\alpha\in(0,1)$. For $1\le j<m$ put

$$
       \omega_j=2\pi\min(j,m-j)/m,\qquad
       \lambda_j=1-\cos(\omega_j/2).
$$

Assume $\alpha$ differs from every $\lambda_j$. The possible limit laws are exactly the probability vectors $p$ satisfying

$$
            \sum_{r=0}^{m-1}p_r e^{2\pi ijr/m}=0
                  \quad\text{for every }j\text{ with }\lambda_j<\alpha.
$$

Necessity follows from the frequency estimate since the uniform cube law has character magnitudes $\cos^n(\omega_j/2)$. For odd $m$ the maximum threshold is $1-\sin(\pi/(2m))$. Fourier inversion now gives the claimed exponential convergence above it.

For sufficiency write $w(x)=m p_{x\bmod m}$. All modes of $w-1$ have $\lambda_j>\alpha$. Multiplication by $(-1)^x$ folds them to frequencies of absolute value $\pi-\omega_j$, whose half-angle sines are $1-\lambda_j<1-\alpha$. Apply the fixed-gap grid estimate with $d=n-k_n-1$ to approximate $(-1)^x(w(x)-1)$ by a real polynomial $Q$ with uniform error $\eta_n\to0$. For $w=1$ take $Q=0$. Then

$$
  1+(-1)^X Q(X)/(1+\eta_n)
       =\frac{\eta_n+w(X)+e(X)}{1+\eta_n},\qquad |e(X)|\le\eta_n
$$

is nonnegative and gives a $k_n$-wise uniform density relative to $U$. Since under $U$ the residue law tends to uniform, this construction tends to $p$.

A zero entry of a limiting vector alone does not imply finite omission. The interpolation correction is essential to the exact assertion. At even modulus, parity can still remove half the residues at order $n-1$. The optimal width of the transition for exact omission and the law at critical fractions remain to be determined.

## Finite certificates

Run the following in the code directory with Node.js and BigInt support.

```
node verify-121.cjs
```

The program checks discrete orthogonality, squared norms and the Jacobi coefficients by integer identities. It interpolates with the finite projection kernel, checks nonnegativity and exact zeros, and verifies all prescribed marginal weights by binomial convolution. The ten parameter triples test every residue in each example, with $n$ up to 120. This finite construction can differ from the asymptotic interpolation.
