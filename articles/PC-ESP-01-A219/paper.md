# A positive cube-root correction for biased binomial moments and a binary central band

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A219

Let $0<p<1$, $q=1-p$ and $1\le k\le n$. Define $R_p(n,k)$ to be the largest integer $a$ for which a probability measure on $\{a,\ldots,n\}$ matches the moments through degree $k$ of $X\sim\operatorname{Bin}(n,p)$. Equivalently the sum of $k$-wise independent Bernoulli variables with common parameter $p$ can be required to be at least $a$. One implication follows by expansion. In the other direction sample the weight and then choose a uniform set of that size. The factorial moments give the required probabilities of ones on prescribed positions, and inclusion and exclusion give all patterns.

For alphabet size $b\ge2$ take $p=1-1/b$. Then this number is the largest covering radius possible for a $k$-wise uniform law on the alphabet, with arbitrary weights. Indeed use coordinate permutations of symbols to send a farthest word to zero and take nonzero indicators. Conversely assign independent uniform nonzero symbols to the ones. No field structure is needed.

[Bazzi's questions](https://arxiv.org/pdf/1707.00552#page=19) concern the binary case. The finite orthogonal arrays studied by [Boyvalenkov, Ozbudak and Stoyanova](https://arxiv.org/pdf/2605.03589) have additional structure. The all-ones probability studied by [Peled, Yadin and Yehudayoff](https://arxiv.org/abs/0801.0059) and [Berend, Ernst, Kontorovich and Kumar](https://doi.org/10.1007/s10959-026-01487-4) is a different functional of feasible moments.

**High-order theorem.** Fix $p>1/2$, put $D=n-k$, $h=2p-1$, $t=q/p$ and $L=(hpq D)^{1/3}$. For sufficiently large $D$, uniformly in $n,k$,

$$
                R_p(n,k)\ge \left\lfloor hD+\frac L2\right\rfloor.
$$

On the range $k\ge 2qn$ along any sequence with $D\to\infty$ this implies

$$
 \frac12\le\liminf\frac{R_p(n,k)-hD}{L}
       \le\limsup\frac{R_p(n,k)-hD}{L}\le4^{1/3}|a_1|,
$$

where $a_1$ is the negative zero of $\operatorname{Ai}$ closest to zero. The asymptotic second constant is undetermined. The proof keeps a triangular sum in the interpolation estimate. This gives a positive correction to the leading term in the [two-regime estimate PC-ESP-01-A218](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A218/paper.md). For individual Fourier coefficients of powers of a Blaschke factor, including the Airy regime, see [Borichev, Fouchet and Zarouf](https://arxiv.org/abs/2107.00405). We need a bound for all consecutive coefficient sums as well.

**Small-bias theorem.** For $0<p\le1/2$ and every odd $k=2d+1\le n$,

$$
 \lfloor Z_p(n,d)\rfloor-1\le\lfloor Z_p(n+1,d)\rfloor-1
 \le R_p(n,k)\le\lfloor Z_p(n,d)\rfloor,
$$

where the least Jacobi eigenvalue $Z_p$ is defined below. Even orders reduce exactly to odd orders. In particular $R_p(n,k)=0$ for $k\ge2pn$. We also give an all-parameter center-band consequence at $p=1/2$.

## Finite moment tests

For a candidate interval $[a,n]$ containing at least $k+1$ integers it suffices to test nonnegativity of the target expectation on the extreme rays of polynomials of degree at most $k$ nonnegative on that grid. Indeed the desired moment vector must lie in the convex hull of the grid moment vectors. Separation is exactly the stated test, subtracting a constant from the separating functional as needed. Normalizing by the sum on the grid gives a compact polytope by interpolation. Each extreme polynomial has at least $k$ independent active zeros. Otherwise one could perturb it in both directions preserving the normalization and zeros, hence nonnegativity on the finite grid. The $k$ roots are therefore distinct grid points.

By sign alternation, between successive roots bounding a negative interval there can be no grid point. Thus the factors consist of consecutive pairs $(x-i)(x-i-1)$ with possible unpaired endpoint factors $x-a$ and $n-x$ and a positive scalar. For odd degree just one endpoint is unpaired. A product with the right endpoint then has nonnegative expectation automatically. The only remaining type has the form

$$
                          (x-a)Q(x)Q(x-1).
$$

We have $R_p(n,k)\le n-k$ by forcing $k$ specified bits to be zero, an event of positive probability. For even $k$,

$$
                         R_p(n,k)=R_p(n-1,k-1).
$$

Conditioning one bit to be zero gives the upper bound. For the converse use the right side as $a$, so the allowed interval has enough points. Extreme polynomials with no unpaired endpoint are nonnegative on all integers. With both endpoints present use $\mathbb E(n-X)P(X)=nq\,\mathbb E P(X')$ for $X'\sim\operatorname{Bin}(n-1,p)$, which removes the right factor and leaves an admissible test of degree $k-1$.

## The Jacobi matrix

For $k=2d+1$ put

$$
     Z_p(n,d)=\min_{0\ne Q,\ \deg Q\le d}
                       \frac{\mathbb E X Q(X)^2}{\mathbb E Q(X)^2}.
$$

The test $(x-a)Q(x)^2$ gives $R_p(n,k)\le\lfloor Z_p(n,d)\rfloor$. Set $u=\sqrt{q/p}$ and

$$
    F(x,z)=(1+uz)^x(1-z/u)^{n-x},\qquad
    e_j(x)=\binom nj^{-1/2}[z^j]F(x,z).
$$

The polynomials $e_j$ form an orthonormal basis since $\mathbb E F(X,z)F(X,w)=(1+zw)^n$. The matrix $J$ of multiplication by $X$ is tridiagonal with entries

$$
     J_{jj}=np+(q-p)j,\qquad
     J_{j-1,j}=J_{j,j-1}=\sqrt{pqj(n+1-j)} .
$$

This follows by comparing coefficients in $np(1+uz)(1+uw)(1+zw)^{n-1}$ for the expectation with $X$ inserted. The least eigenvalue of the leading block on $0,\ldots,d$ is $Z_p(n,d)$. The characteristic polynomial of this block is a nonzero multiple of $e_{d+1}$ by the three-term recurrence.

On the degree subspace define $D_0e_j=r_j e_{j-1}$ with $r_j=\sqrt{j/(n+1-j)}$ and $D_0e_0=0$. For any polynomial $Q$ of degree at most $d$ there exists a common coordinate vector $v$ with

$$
                 Q(X)=v+uD_0v,\qquad Q(X-1)=v-u^{-1}D_0v.
$$

Indeed expand $Q$ in the triangular basis obtained by multiplying the generating function by $1+uz$ before coefficient extraction. Replacing $X$ by $X-1$ changes this multiplier to $1-z/u$.

Let $M$ denote the compression of $J-aI$ and $\rho=\min(u,u^{-1})$. If

$$
                         D_0^\top M D_0\preceq\rho^2 M,
$$

then $M$ is positive semidefinite by iteration and nilpotence. Applying Cauchy-Schwarz in this semidefinite form gives

$$
  \mathbb E(X-a)Q(X)Q(X-1)\ge
      (1-|u-u^{-1}|\rho-\rho^2)\langle v,Mv\rangle=0.
$$

When the matrix condition holds for every real $a\le a_0$, any positive integer candidate in this range must be at most $n-k$. Otherwise use $a=n-k+1$ and pair the other $k-1$ roots through $n$. The resulting monic degree-$k$ polynomial vanishes on the interval and is strictly negative at all lower weights, a contradiction. Hence every such positive candidate is feasible by the finite moment test.

## Interpolation using a triangular coefficient matrix

For this and the next sections $p>1/2$. Write

$$
 B(z)=\left(\frac{z+t}{1+tz}\right)^D=\sum_{j\ge0} b_j z^j,\qquad
 S_j=\sum_{i=0}^j b_i,\quad S_{-1}=0,\qquad
 a=\lfloor hD+L/2\rfloor .
$$

We prove below that for sufficiently large $D$

$$
 0<b_0\le\cdots\le b_{a-1}=O_p(L^{-1}),\qquad M=S_{a-1}<0.55,\qquad
                   \sup_{j,\ell\ge-1}|S_j-S_\ell|<1.53 .
$$

Take $T_{ij}=b_{i-j}$ for $0\le i,j<a$, with negative indices interpreted as zero. Both $T$ and its transpose have maximum absolute row sum $M$. Define

$$
                  u=(I-TT^\top)^{-1}\mathbf1,\qquad v=T^\top u.
$$

The Neumann series shows $u_i\ge1$. Since the initial coefficients are increasing and positive, $v_i=\sum_{\ell=i}^{a-1} b_{\ell-i}u_\ell$ decreases weakly to $v_a=0$. The equation $u=\mathbf1+Tv$ gives $u_i\le1+S_i v_0$. Consequently

$$
      v_0\le M+v_0\sum_{i<a} b_i S_i
                =M+\frac{v_0}2\left(M^2+\sum_{i<a}b_i^2\right).
$$

The last sum of squares is at most $M b_{a-1}=o(1)$. Since $1.53\cdot0.55<1-0.55^2/2$, this proves $1.53v_0<1$ eventually. Replacing every $S_i$ by $M$ here would lose the needed margin.

Let $U,V$ be the polynomials with coefficient vectors $u,v$ and put $Y=U-BV=\sum y_j z^j$. The first $a$ coefficients are $u-Tv=\mathbf1$. For $j\ge a$, summation by parts gives

$$
        |y_j|=\left|\sum_{i<a}(v_i-v_{i+1})\sum_{\ell=0}^i b_{j-\ell}\right|
                 \le1.53v_0<1.
$$

Since $1/B(z)=B(1/z)$, $V$ is precisely the polynomial part of $U/B$ at infinity. Thus $Y=O(1/z)$ there and has denominator $(1+tz)^D$ and numerator of degree below $D$. Partial fractions show $y_j=(-t)^j Q(j)$ for a polynomial $Q$ of degree below $D$. The probabilities

$$
                    \mu_j=\binom nj p^j q^{n-j}(1-y_j)
$$

are nonnegative and vanish for $j<a$. For any polynomial $H$ of degree at most $k$ the subtracted moment is $q^n\sum_j(-1)^j\binom nj Q(j)H(j)=0$ by the $n$th difference, since $\deg(QH)<n$. This proves the construction, including exact normalization.

## All consecutive sums

Choose the phase $B(e^{i\theta})=e^{iD\phi(\theta)}$ with $\phi(0)=0$. We have

$$
      \phi'=\frac{1-t^2}{1+2t\cos\theta+t^2},\qquad
      \phi(\theta)=h\theta+\frac{hpq}3\theta^3+O_p(\theta^5).
$$

The derivative increases on $[0,\pi]$ and $\phi''>0$ inside. The half-integer Dirichlet kernel gives

$$
      S_j=\frac12-\frac1{2\pi}\int_0^\pi
                  \frac{\sin(D\phi(\theta)-(j+1/2)\theta)}{\sin(\theta/2)}\,d\theta .
$$

For a monomial $z^\ell$ the integral is $\pi\operatorname{sgn}(\ell-j-1/2)$, by summing cosines. The series may be integrated termwise by analyticity beyond the closed disk and $B(1)=1$.

Put $\Delta=j+1/2-hD$. When $\Delta/L\to x$ is finite we have

$$
         S_j\to F(x)=\frac12-\frac1\pi I(x),\qquad
         I(x)=\int_0^\infty\frac{\sin(s^3/3-xs)}s\,ds .
$$

When the ratio tends to $-\infty$ or $+\infty$ the limits are respectively zero and one. Here are the uniform tail details. A monotone phase derivative of magnitude at least $\lambda$ gives an integral bound $O(1/\lambda)$ on each subinterval by integration by parts. For second derivative at least $\lambda$ remove the portion with first derivative below $\sqrt\lambda$ in magnitude, of length at most $2/\sqrt\lambda$, then use the first bound. With decreasing positive amplitude multiply by a constant times its left endpoint value by partial integration.

For fixed small $\delta>0$ the middle interval $[\delta,\pi-\delta]$ costs $O_{p,\delta}(D^{-1/2})$ and the terminal one costs $O(\delta)$. Near zero $\phi'-h\asymp_p\theta^2$ and $\phi''\asymp_p\theta$. For bounded $\Delta/L$ scale $\theta=s/L$ through $A/L$ to obtain the truncated integral. From there to $\delta$ the derivative is at least a constant times $D(A/L)^2$ for large $A$, giving $O_p(A^{-3})$.

If $|\Delta|/L\to\infty$, scaling through $A/|\Delta|$ instead gives the limit $-2\operatorname{sgn}(\Delta)\int_0^A\sin(s)\,ds/s$ for the integral before the factor $-1/(2\pi)$. For $\Delta<0$ the rest near zero costs $O(1/A)$. For $\Delta>0$ take $\theta_0=\min(\delta,c_p\sqrt{\Delta/D})$ with small $c_p$. Through $\theta_0$ the derivative magnitude is at least $\Delta/2$ and the same bound applies. Beyond it up to $\delta$ the second derivative estimate costs $O_p((D\theta_0^3)^{-1/2})=o(1)$ when the interval is nonempty. Let $D$ and then $A$ tend to infinity and finally $\delta$ to zero. The Dirichlet integral gives the stated limits.

Write $J_0=\int_0^\pi\sin y\,dy/y<1.9$ by the alternating Taylor upper bound through $y^9$ for the sine. Every partial sine integral from zero is in $[0,J_0]$. More generally a decreasing nonnegative weight bounded by $c/y$ gives an integral against $\sin y$ between zero and $cJ_0$ by alternating half-periods. For $x\le0$ substitute $y=s^3/3-xs$ to get a decreasing weight $1/(s(s^2-x))\le1/y$, so $0\le I(x)\le J_0$.

For $x>0$ split at $\sqrt x$ and $\sqrt{3x}$. In the first part $y=xs-s^3/3$ gives $ds/s=dy/y+(2s/3)ds/(x-s^2/3)$. Its contribution is a negative partial sine integral with error at most $\log(3/2)$. The middle part costs at most $\log\sqrt3$. In the last part $y=s^3/3-xs$ gives a decreasing weight at most $1/(3y)$ and hence a contribution in $[0,J_0/3]$. Since $\log(3\sqrt3/2)<1$, we have $-2.9<I(x)<1.9$. Including both infinite limits the range of possible limiting prefix sums has width at most $4.8/\pi<1.53$. A violating sequence would give two subsequences of scaled indices converging simultaneously in the extended real line, a contradiction.

## Monotonicity through half a transition length

For $(j-hD)/L\to x$ finite, Cauchy integration gives the following limits, uniformly in the sense of convergence along all such sequences,

$$
 \begin{aligned}
 F(x)&=\frac1{2\pi i}\int_{1-i\infty}^{1+i\infty}
                       e^{u^3/3+xu}\frac{du}{u},\\
 L b_j&\longrightarrow F'(x),\qquad
 L^2(b_j-b_{j-1})\longrightarrow F''(x).
 \end{aligned}
$$

Indeed set $z=e^{-u/L}$ on $|z|=\rho=e^{-1/L}$. The phase expansion gives $B(z)z^{-j}\to e^{u^3/3+xu}$ locally uniformly. For $|\theta|\le\pi$,

$$
      |B(\rho e^{i\theta})|/B(\rho)
              \le\exp(-c_pD(1-\rho)\theta^2),
$$

by subtracting the squared modulus of one factor from its value at zero angle, using $1-(1-\rho^2)(1-t^2)/(1+2t\rho\cos\theta+t^2)$. Since $B(\rho)\rho^{-j}$ is bounded, this gives a uniform Gaussian in $\operatorname{Im}u$. Use $L|1-z|\asymp1+|\operatorname{Im}u|$ on that contour. Taking coefficients of $B/(1-z)$, $B$ and $(1-z)B$ proves the claims by dominated convergence.

From the sine integral at zero $F(0)=1/3$. Integration by parts on the vertical line gives $F'''=-xF'$. Rotating the two ends to arguments $\pm\pi/3$ yields

$$
 F'(0)=\frac{\sqrt3}{2\pi}\int_0^\infty e^{-r^3/3}\,dr,\qquad
 F''(0)=\frac{\sqrt3}{2\pi}\int_0^\infty r e^{-r^3/3}\,dr.
$$

On the connecting large arcs $\operatorname{Re}(u^3)\le-c|u|^2$, and the integrands for these derivatives are entire. In particular

$$
                0<F'(0)<0.36,\qquad 1/12<F''(0)<0.27 .
$$

For the lower bound integrate through one, using $e^{-1/3}>2/3$. For the upper bounds on $[0,3]$ use the Taylor polynomial through power 40 in $-r^3/3$ with the signed remainder. Beyond three bound either amplitude by $r^2$, giving tail $e^{-9}<1/8000$. The code checks the resulting rational sums with $\sqrt3<1.733$ and $\pi>3.14$.

On $[0,1/2]$ we have $F''>0$. Up to a possible first zero, $F'$ is positive and $F''$ is decreasing. Hence $F'\le0.36+0.27/2$ and $F''\ge F''(0)-(0.36+0.27/2)/8>0$, ruling out that zero. Consequently

$$
                 F(1/2)\le1/3+0.36/2+0.27/8<0.55 .
$$

The uniform limits give $S_{a-1}<0.55$, $b_{a-1}=O_p(1/L)$ and $b_j>b_{j-1}$ from $hD$ through $a-1$ for large $D$. For the earlier part use $(z+t)(1+tz)B'=D(1-t^2)B$ to get

$$
   (j+1)(b_{j+1}-b_j)=
       \frac{(1+t)^2}t(hD-j)b_j+(j-1)(b_j-b_{j-1})\qquad(j\ge1).
$$

Since $b_0=t^D>0$ and $b_1/b_0=D(1-t^2)/t>1$ eventually, induction covers the remaining indices. This proves all three coefficient assertions.

## An Airy upper bound after shortening

Suppose $k\ge2qn$. Let $m\le D/h$ be the largest integer such that $m-D$ is odd. Then $m=D/h+O(1)\le n$ and $m-D=2d+1\ge1$ for large $D$, with $d=qm+O_p(1)$. Conditioning $n-m$ coordinates to zero leaves this order. Therefore $R_p(n,k)\le Z_p(m,d)$.

Use the Jacobi entries $c_j=mp+(q-p)j$ and $A_j=\sqrt{pqj(m+1-j)}$. Alternating signs in the trial vector gives the Rayleigh numerator

$$
    \sum_{j=0}^d(c_j-A_j-A_{j+1})w_j^2+
               \sum_{j=1}^{d+1}A_j(w_j-w_{j-1})^2,\qquad w_{d+1}=0 .
$$

Put $B_0=pqm$, $\sigma=(B_0/(2h))^{1/3}$. Take $w_j=g((d+1-j)/\sigma)$ for a smooth nonzero compactly supported function on the half-line with $g(0)=0$. Where $d+1-j=O_g(\sigma)$,

$$
       A_j=B_0+O_{p,g}(\sigma),\quad
       c_j-A_j-A_{j+1}=hD+2h(d+1-j)+O_{p,g}(1).
$$

Indeed $p+(q-p)s-2\sqrt{pqs(1-s)}$ has value $h^2$ and derivative $-2h$ at $s=q$. Since $2h\sigma=B_0/\sigma^2$ and $2h\sigma/L\to4^{1/3}$, Riemann sums give

$$
   \limsup\frac{Z_p(m,d)-hD}{L}
     \le4^{1/3}\frac{\int_0^\infty(g'(x)^2+xg(x)^2)\,dx}
                        {\int_0^\infty g(x)^2\,dx}.
$$

Approximate $g(x)=\operatorname{Ai}(x+a_1)$ by smooth cutoffs. The differential equation and integration by parts give quotient $|a_1|$. See [DLMF, Section 9.9](https://dlmf.nist.gov/9.9) for the zeros and [Section 9.7](https://dlmf.nist.gov/9.7) for decay of the function and derivative.

## Small bias and the one-unit bound

Let $0<p\le1/2$ and $N=n+1$. Splitting a binomial variable of length $N$ into $X$ and an independent Bernoulli bit, then applying the quotient bound at length $n$ to $Q(X)$ and $Q(X+1)$, gives $Z_p(N,d)\ge Z_p(n,d)$. Write $\alpha_j=pN-j$. If $\alpha_d<1$, the ratio of values at one and zero of the degree $d+1$ orthogonal polynomial for length $N$ is $1-(d+1)/(pN)<0$ by the generating function. Hence $Z_p(N,d)<1$ and the lower bound is trivial.

Suppose $\alpha_d\ge1$. Use the matrix test with $\rho^2=p/q$ and set $U=\rho^2 M-D_0^\top M D_0$. Normalize with the positive diagonal matrix

$$
               H_{jj}=\rho^2-\frac{j}{N-j}=\frac{\alpha_j}{q(N-j)}.
$$

After conjugation by alternating signs, $H^{-1/2}U H^{-1/2}$ has entries

$$
 \begin{aligned}
    &np+(q-p)j+\frac{q(q-p)j}{\alpha_j}-a &&\text{on the diagonal},\\
    &-\sqrt{pqj(N+1-j)}\frac{\alpha_j+q}{\sqrt{\alpha_j(\alpha_j+1)}}
                                          &&\text{at }j-1,j .
 \end{aligned}
$$

Comparing the diagonal and products of opposite adjacent entries shows that this is similar by a positive diagonal change to $\mathcal L-aI$, where

$$
 (\mathcal L w)_j=qj(1+q/\alpha_j)(w_j-w_{j-1})+
                 p(N-j)(1-p/\alpha_j)(w_j-w_{j+1})
$$

with $w_{d+1}=0$ and the missing left term omitted. Let $\mathcal C$ use coefficients $1+1/\alpha_j$ and $1-1/\alpha_j$ in place of the two parentheses. With both parentheses replaced by one denote the matrix by $\mathcal J$. It is diagonally similar to the sign-changed length-$N$ Jacobi matrix on this block. Direct substitution gives

$$
        \mathcal C=\operatorname{diag}(\alpha)^{-1}
                       \mathcal J\operatorname{diag}(\alpha)-I .
$$

Thus its least eigenvalue is $\lambda=Z_p(N,d)-1$. All interior links in both directions are strictly positive in the difference representation, and the boundary coefficient is nonnegative. Perron's theorem applied to a large multiple of the identity minus $\mathcal C$ gives a positive eigenvector $w$ for $\lambda$. At its maximum we see $\lambda\ge0$. From the first row onward the eigenvalue equation implies inductively $w_0\ge\cdots\ge w_d>0$. Therefore

$$
 ((\mathcal L-\mathcal C)w)_j=
     \frac{pqj}{\alpha_j}(w_{j-1}-w_j)+
     \frac{pq(N-j)}{\alpha_j}(w_j-w_{j+1})\ge0 .
$$

Multiply by the positive left eigenvector of $\mathcal L$ for its least eigenvalue to get $\lambda_{\min}(\mathcal L)\ge\lambda$. This proves $U\succeq0$ whenever $a\le Z_p(N,d)-1$. The matrix test and rounding prove the assertion including the possible zero boundary coefficient. In dimension one the same argument is scalar.

For odd $k\ge2pn$ we have $d+1>pn$, so the same sign test at length $n$ gives $Z_p(n,d)<1$. For even order use the odd reduction and $k/2>p(n-1)$. This proves the exact zero assertion.

## A binary central band for every order

At $p=1/2$ we verify [Bazzi's Theorem 1.6 and second question](https://arxiv.org/pdf/1707.00552#page=19) with half-width $\sqrt{kn}$ for all $1\le k\le n$. The [binary coverage study PC-ESP-01-A215](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A215/paper.md) also discusses the extremal band. If $n\le4k$ the band contains every weight. For $k=1$ use the central layer or the two central layers with equal probabilities. Otherwise assume $n>4k$ and $k\ge2$.

Put $d=\lfloor k/2\rfloor$ and $k'=2d+1$. For the length-$n$ Jacobi block both neighbors at row $j<d$ are at most $\sqrt{d(n+1-d)}/2$, and the last row has only one. Thus $Z_{1/2}(n,d)\ge n/2-\sqrt{d(n+1-d)}$. Choose $a=\lfloor Z_{1/2}(n,d)\rfloor-1$ or zero if negative. For $d\ge2$,

$$
             n/2-a\le\sqrt{d(n+1-d)}+2\le\sqrt{kn}
$$

since $(1-1/\sqrt2)\sqrt{kn}>2$. At $d=1$ use the exact two-by-two eigenvalue $n/2-\sqrt n/2$, giving $n/2-a\le\sqrt n/2+2\le\sqrt{2n}$ for $n\ge9$.

The symmetric interval $[a,n-a]$ contains at least $k'+1$ integers. Indeed for $a>0$ test the last two coordinates of the Jacobi matrix with equal opposite entries to get $n/2-a\ge1+\sqrt{d(n+1-d)}/2>d+1/2$ since $n>4k\ge8d$. The case $a=0$ is immediate. The odd-order extreme rays on the central interval with left factor are nonnegative on $[a,n]$ at integer nodes. The right factors are handled by reflection. The one-sided result therefore gives nonnegative expectations for every extreme ray. By separation the central interval supports a matching rule through degree $k'\ge k$, which implies the polynomial sign conclusion.

## Exact tests

Run the following in the code directory using Python 3 with assertions enabled.

```
python -B biased-moments.py
```

For $p=1/5,1/3,1/2,2/3,4/5$, all lengths one through eleven and all positive admissible orders the program constructs rational weights and checks every prescribed moment. Optimality is checked by a polynomial nonnegative on the next interval with strictly negative expectation, or by the bound $a\le n-k$. The program verifies the Jacobi bounds by exact leading minors and the even reduction on these 330 examples. It also checks rational inequalities for the Airy estimates above.
