# Character errors under limited independence through the critical window

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A210

Let $U$ be uniform on $\{0,1\}^n$, let $X$ be Hamming weight, and let $B$ have the binomial law with parameters $n,1/2$. A law $D$ is $k$-wise uniform if every choice of at most $k$ bits has uniform joint distribution. We allow arbitrary probability weights. All logarithms are natural.

[Boppana, Hastad, Lee and Viola, after Theorem 4](https://people.kth.se/~johanh/bhlv.pdf#page=3) conjectured a positive absolute linear order of uniformity on the complement of any prescribed residue class of $X$. They also asked when the residue law is close to uniform. Their Theorems 2 and 3 study support entirely inside a specified class. That requires a separate argument.

For fixed $0<\theta<\pi$ let $b=\cos(\theta/2)$, $s=\sin(\theta/2)$, $p_*=(1-b)/2$ and

$$
 M_{n,k}(\theta)=\sup_D|\mathbb E_D e^{i\theta X}-\mathbb E e^{i\theta B}|,
 \qquad D(x\Vert p)=x\log(x/p)+(1-x)\log((1-x)/(1-p)).
$$

The supremum runs over all $k$-wise uniform laws. We use $D$ for a law and $D(x\Vert p)$ for binary relative entropy with the continuous endpoint convention.

**Theorem.** Uniformly in $0\le k<n$,

$$
             M_{n,k}(\theta)\asymp_\theta
             \exp\{-n D(\max(k/(2n),p_*)\Vert p_*)\}.
$$

Both constants may depend on the fixed angle. At $k=n$ the error is identically zero. For $k<n$ and $k/n\to\lambda$, the logarithmic rate per bit is zero below and at $1-b$, and $-D(\lambda/2\Vert p_*)$ above it. For $k<n$ the error tends to zero exactly when $(k-n(1-b))/\sqrt n\to+\infty$, by the quadratic behavior of entropy at its minimum. This identifies the scale of the transition without computing a limiting profile. Below threshold by a fixed fraction we also prove $\liminf M_{n,k}\ge1/2$.

The upper bound tapers the Walsh levels over a number of indices depending on the distance from the critical fraction. The lower bound uses a weighted Hahn polynomial and a discrete energy identity. The final sections give the implications for residues and the separate interpolation needed to omit one of them exactly.

For historical context on discrete orthogonal polynomials see [Dette](https://arxiv.org/abs/math/9406223) on Hahn bounds and [Pan and Wong](https://arxiv.org/abs/1302.7118) on asymptotics of discrete Chebyshev polynomials. The recurrence, normalization, multiplier estimate and conversion to a character discrepancy are proved here.

## The one-sided polynomial constraint

Averaging a law over coordinate permutations preserves the law of $X$ and all the required marginals. A symmetric law is $k$-wise uniform exactly when it agrees with $B$ on moments through degree $k$. Indeed $\mathbb E(X)_{\underline j}/(n)_{\underline j}$ is the probability of ones on any $j$ specified coordinates, using falling factorials. Inclusion and exclusion give all other patterns. Conversely one may first sample the weight and then choose a uniform point of that layer.

For $k<n$, put $d=n-k-1$. The possible weight laws are exactly

$$
        \Pr_D(X=j)=2^{-n}\binom nj(1+(-1)^j P(j)),\qquad
        \deg P\le d,\qquad (-1)^j P(j)\ge-1\quad(0\le j\le n)
$$

with $P$ real. Indeed the $n$th finite difference annihilates $P$ times any polynomial of degree at most $k$. The homogeneous moment equations have nullity $n-k=d+1$ by the Vandermonde determinant and the displayed linear perturbation is injective. In particular the constraint is one-sided. Requiring $|P(j)|\le1$ is sufficient in a construction but would restrict the problem in an upper bound.

## Two tapered Walsh multipliers

Use the orthonormal Walsh basis $\prod_{i\in S}(2x_i-1)$ under $U$. Multiplication by $X$ connects only levels at distance at most one and has norm at most $n$. For $f_t=e^{itX}$ the squared norms of the levels form the binomial law with parameter $p(t)=\sin^2(t/2)$, by expansion of the product with factors $\cos(t/2)+i(2x_i-1)\sin(t/2)$ and overall phase $e^{int/2}$.

Put $g=k/(2n)-p(\theta/2)$. It suffices to treat $g\ge K/\sqrt n$ with a sufficiently large constant $K=K_\theta$. Below this range the bound $M_{n,k}\le2$ suffices by Taylor expansion of the entropy at its minimum. Take

$$
       r=\lfloor k/2\rfloor,\quad w=\lceil1/g\rceil,\quad
       l=r-2-2w,\quad q=l/n .
$$

Then $q-p(\theta/2)\ge g/2$ since $k/(2n)-q\ll1/(ng)$. Also $q\le1/2$. The entropy exponent $nD(q\Vert p(\theta/2))$ differs from $nD(k/(2n)\Vert p(\theta/2))$ by $O_\theta(1)$, since the first derivative on the intervening segment is $O_\theta(g)$.

Let $T_j$ multiply each level by one through level $j$, decrease the multiplier linearly to zero at $j+w$ and vanish above. These are tapered versions of the orthogonal projections. Use $j=l$ and $j=l+w+1$. In each case $Q_t=T_j f_t$ satisfies

$$
     (\partial_t-iX)Q_t=R_t=i(T_jX-XT_j)f_t,\qquad Q_0=1.
$$

The commutator uses only input and output levels $j,\ldots,j+w$. Its norm is at most $2n/w$ by separating the raising and lowering blocks. In each direction distinct inputs have orthogonal outputs and neighboring multipliers differ by at most $1/w$. The $L^2$ norms of $Q_t,R_t$ under either $V=U,D$ equal their norms under $U$, since absolute squares have degree at most $2r\le k$. In particular $\|Q_t\|_{L^2(V)}\le1$. Write

$$
        B(t)=\Pr(\operatorname{Bin}(n,p(t))\ge l).
$$

We have $\|R_t\|_{L^2(V)}\le2ng\sqrt{B(t)}$ and

$$
      \|f_v-Q_v\|_{L^2(V)}
          \le\min\left(2,\ 2ng\int_0^v\sqrt{B(u)}\,du\right)
$$

by integrating the equation after multiplication by $e^{-itX}$.

Use the larger $j$ in the evolution equation up to $\theta$. Expectations of $Q_\theta$ agree. The error is therefore at most the sum over the two laws of the integrals of $|\mathbb E_V R_t f_{\theta-t}|$. Here we can subtract $T_l f_{\theta-t}$ from $f_{\theta-t}$. Their subtracted product has mean zero under $U$ by level separation and under $D$ by the degree bound. This gives a product of two errors at times $t$ and $\theta-t$.

## Bounds through the transition

Define $I(t)=D(q\Vert p(t))$ when $p(t)<q$, and zero otherwise. On $[0,\theta]$ the Chernoff bound gives $B(t)\le e^{-nI(t)}$. In the active range $I$ is a constant plus $-2q\log\sin(t/2)-2(1-q)\log\cos(t/2)$, with second derivative at least $1/2$. It joins the zero part with slope zero and is convex. Write $t_0=\theta/2$. Then

$$
 \frac{I(t)+I(\theta-t)}2\ge I(t_0)+c(t-t_0)^2 .
$$

Indeed the argument at or below the midpoint stays in the active interval and the other term is convex. At zero interpret the bounds by limits.

When $v$ is active the integral up to $v$ in the projection estimate is at most $C n^{-1/2}e^{-nI(v)/2}$ by the quadratic lower bound about $v$ and $I'(v)\le0$. Otherwise use the trivial norm bound two. Thus the product at times $t,\theta-t$ is at most

$$
             C n^{3/2}g^2 e^{-n(I(t)+I(\theta-t))/2}.
$$

Outside $|t-t_0|\le c_\theta g$ this integrates to at most $C_\theta e^{-nI(t_0)}$, since $ng^2 e^{-c'_\theta ng^2}$ stays bounded. Here $c_\theta>0$ can be arbitrarily small and fixed.

Within the interval choose $c_\theta$ so that $q-p(t)\ge g/4$ and $-I'(t)\ge c'_\theta g$. For all $0\le u\le t$ the binomial tail obeys

$$
                  B(u)\le \frac{C_\theta}{g\sqrt n}e^{-nI(u)}.
$$

Indeed the probability at $l$ satisfies this bound without $1/g$ by Stirling's inequalities, since $q$ stays in a compact subset of $(0,1)$. Successive ratios above it are at most $(1-q)p(u)/(q(1-p(u)))\le1-g/4$. The residual norm at $t$ is therefore at most $C_\theta n^{3/4}\sqrt g\,e^{-nI(t)/2}$. Integrating the corresponding bound up to $v=\theta-t$ costs a further factor $C_\theta/(ng)$ by convexity and the derivative bound there. The product is at most $C_\theta\sqrt n$ times the same exponential as before. Gaussian integration removes this final factor. This proves the upper estimate uniformly, including sequences approaching the critical fraction.

## Orthogonal polynomials and the matching lower bound

Write $Q_h$ for the Hahn polynomial of degree $h$ orthogonal on $0,\ldots,n$ with counting weights and normalized by $Q_h(0)=1$. If it vanished at zero, division by $x$ would contradict orthogonality. For the classical recurrence framework see [DLMF, Section 18.22](https://dlmf.nist.gov/18.22). We derive the needed formulas. With $L_h$ the Legendre polynomial normalized at one,

$$
 \begin{aligned}
  \sum_{j=0}^n\binom nj p^j(1-p)^{n-j}Q_h(j)&=L_h(1-2p),\\
  \|Q_h\|_2^2=\sum_{j=0}^n Q_h(j)^2&=
               \frac{(n+h+1)!(n-h)!}{(2h+1)(n!)^2}.
 \end{aligned}
$$

For the first identity the polynomial on the left has leading coefficient that of $Q_h$ times $(n)_{\underline h}$ by binomial factorial moments. Integrating each binomial basis term against $p^r$ on $[0,1]$ gives $(j+1)^{\overline r}/((n+1)(n+2)^{\overline r})$ using rising factorials. This gives orthogonality to lower degrees and the value at zero is one. Integrating against the polynomial itself and comparing leading terms gives

$$
 \frac1{2h+1}=\frac{(n)_{\underline h}}{(n+1)(n+2)^{\overline h}}\|Q_h\|_2^2 .
$$

The Legendre norm follows, for example, by integrating the Rodrigues formula for $L_h(1-2p)$ by parts $h$ times.

For $h\le d$ the unit vector $u_j=Q_h(j)/\|Q_h\|_2$ obeys $|u_j|\le1$ and gives a feasible perturbation. With $p=-e^{i\theta}/(1-e^{i\theta})$, multiply its character error by $e^{-in\theta/2}$ to remove the central phase. Up to a constant phase independent of $\theta$ the result is

$$
 Z_h(\theta)=\frac{s^{n-h}}{\pi\|Q_h\|_2}
              \int_0^\pi (b+\cos v)^h\,dv .
$$

Indeed the transformed Legendre argument is $i b/s$. The integral representation follows by expanding the generating function $(1-2xz+z^2)^{-1/2}$ or integrating the geometric series in $z(x+\sqrt{x^2-1}\cos v)$. The integral is positive by expansion in even powers of $\cos v$. For fixed $\theta$ it is comparable to $(1+b)^h/\sqrt{h+1}$ by bounding near zero with Gaussians, since the negative part has magnitude at most $(1-b)^h$. More explicitly $\cos v\le1-2v^2/\pi^2$ on the interval, and $\cos v\ge1-v^2/2$ on $[0,1/\sqrt{h+1}]$. Finitely many small $h$ are covered by positivity.

Put $t=h/n$. Uniformly for $0\le t\le b$ the factorial formula and Stirling's bounds give

$$
 \begin{aligned}
 \|Q_h\|_2&\asymp_\theta
 \sqrt{\frac n{h+1}}\exp\left(\frac n2[(1+t)\log(1+t)+(1-t)\log(1-t)]\right),\\
 Z_h(\theta)&\asymp_\theta n^{-1/2}
             \exp\left(-nD((1-t)/2\Vert(1-b)/2)\right).
 \end{aligned}
$$

In the second line use $s^2=1-b^2$. Taking $h=\min(d,\lfloor bn\rfloor)$ already gives the required lower exponential rate including the critical fraction and $k/n\to1$.

## Removing the square-root loss in the construction

A quadratic multiplier suffices. Let $a_j=(j+1)(n-j)/n^2$, $a_{-1}=a_n=0$ and $\lambda_h=h(h+1)/n^2$. The unit vector above solves

$$
    \lambda_h u_j=a_j(u_j-u_{j+1})+a_{j-1}(u_j-u_{j-1}) .
$$

Terms at nonexistent neighbors vanish. Indeed the symmetric operator on the right preserves polynomial degree and its coefficient on $x^h$ when applied to $x^h$ is $\lambda_h$, by binomial expansion. Orthogonality gives the equation. We claim the absolute bound

$$
                 \max_j |(4j(n-j)/n^2-\lambda_h)u_j|\ll n^{-1/2}.
$$

It is immediate at $h=0$. Otherwise define $E_j=a_j^2(u_{j+1}-u_j)^2+\lambda_h a_j u_j u_{j+1}$, with zero at $j=-1,n$. Subtract consecutive terms and use the recurrence to get

$$
       E_j-E_{j-1}=\lambda_h(a_j-a_{j-1})u_j^2 .
$$

Thus $|E_j|\le\lambda_h/n$. Completing the square gives $E_j\ge\lambda_h(a_j-\lambda_h/4)u_j^2$. This proves the required bound wherever $4j(n-j)/n^2\ge\lambda_h$, since $j(n-j)/n^2\le a_j$ and the multiplier is bounded.

For the opposite region put $r_j=(\lambda_h-2a_j-2a_{j-1})_+$. Multiply the recurrence by $r_j u_j$ and sum. Bounding the cross terms by $2|uv|\le u^2+v^2$ gives

$$
       \lambda_h\sum r_j u_j^2
        \le\sum 2(a_j+a_{j-1})r_j u_j^2+O(1/n),
$$

since the extra coefficient at $u_j^2$ is $(a_j(r_{j+1}-r_j)+a_{j-1}(r_{j-1}-r_j))/2=O(1/n)$. Hence $\sum r_j^2u_j^2\ll1/n$. The positive part of $\lambda_h-4j(n-j)/n^2$ differs from $r_j$ by at most $2/n$. This proves the claim.

For $d\ge2$ take $h=\min(d-2,\lfloor bn\rfloor)$. The values

$$
          P(j)=c\sqrt n\,(4j(n-j)/n^2-\lambda_h)u_j
$$

are those of a real polynomial of degree at most $d$ and are bounded by one for an absolute $c>0$. In the centered character sum the multiplier acts by $1-\lambda_h+4n^{-2}\partial_\theta^2$ because the frequencies are $j-n/2$. In differentiating, hold $h$ fixed. The positive quantity $Z_h$ is a sum of terms with positive coefficients times $s^{n-h}b^{h-2j}$, by expanding the integral. Each term has logarithmic second derivative bounded below by $-C_\theta n$, so $Z_h''\ge-C_\theta n Z_h$. As $1-\lambda_h\ge1-b^2-O(1/n)$, the absolute character error is at least $c_\theta\sqrt n Z_h$ for large $n$.

Now $(1-h/n)/2$ is within $O(1/n)$ of $\max(k/(2n),(1-b)/2)$, where the derivative of entropy is bounded. This proves the uniform lower bound. At $d=0,1$ use $P=1$, giving $s^n$ and the same comparison by the bounded derivative near $1/2$. Finitely many remaining small $n$ are covered by this nonzero construction.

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

## A contour interpretation of the rate

The preceding result also admits a potential-theoretic upper estimate at exponential scale. This explains the link with exact omission. For $k/n\to\lambda>1-b$ put $\alpha=1-\lambda$, and use the alternating interpolation bound above with $a\to\alpha$. Write $G(z)=\prod_{j=0}^n(z-j/n)$. For a positively oriented rectangle enclosing the grid, residues give

$$
 \mathbb E[(-e^{i\theta})^B P(B)]
 =\frac{(-1)^n n!}{(2n)^n}\frac1{2\pi i}
        \oint\frac{e^{i\theta nz}P(nz)}{G(z)}\,dz.
$$

Off the grid on a fixed contour, $\log|G|=nU_1+O(1)$ by quadrature and $\log(n!/(2n)^n)=nU_1(1/2)+O(\log(2n))$ by Stirling. Since $U_1-U_a$ is the integral of the remaining arcsine potentials, the horizontal sides at height $\pm y$ give an upper logarithmic rate of

$$
           -\int_\alpha^1\operatorname{arsinh}
                   \frac{2y}{\sqrt{1-t^2}}\,dt+\theta y .
$$

The vertical sides may be placed far enough away since the remaining mass tends to $1-\alpha>0$. The endpoint singularity at $t=1$ is integrable. The minimum occurs at $y=(b-\alpha)/(2s)$, as differentiation gives the equation

$$
   2\left(\arcsin\frac1{\sqrt{1+4y^2}}-
          \arcsin\frac{\alpha}{\sqrt{1+4y^2}}\right)=\theta .
$$

The negative of the minimum vanishes at $\alpha=b$ and has derivative $\operatorname{artanh}\alpha-\operatorname{artanh} b$, so it equals $D((1-\alpha)/2\Vert(1-b)/2)$. The tapered multipliers avoid the polynomial factors lost in discrete logarithmic interpolation.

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

For odd $m\ge3$ write $s_m=\sin(\pi/(2m))$, $H_c=\{0,\ldots,n\}\cap(c+m\mathbb Z)$. If $m>n$ there is at most one forbidden weight, so uniform sampling at the opposite parity gives order $n-1$ whenever needed. Otherwise use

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

## Modular errors and the choice of reference law

Below threshold by a fixed fraction the grid estimate at frequency $\pi-\theta$ gives a real polynomial of degree $d$ approximating $\cos((\pi-\theta)j)$ to error $o(1)$. Divide by one plus the maximum error. The perturbation $(-1)^j P(j)$ then equals $\cos(\theta j)+o(1)$ uniformly. Its character contribution tends to $1/2$ since $\mathbb E e^{2i\theta B}$ tends to zero. This proves the asserted lower limit.

Fix an odd $m\ge3$ and set $p_m=(1-\sin(\pi/(2m)))/2$. The largest angle of a nontrivial character up to conjugation is $\pi-\pi/m$. It gives the largest half-angle parameter $p_*$, hence the smallest cost at fixed $k$. By Fourier inversion the supremum total variation distance to $B\bmod m$ and the maximum single-class absolute error over laws and residues are each comparable, with constants depending only on $m$, to

$$
                     \exp\{-n D(\max(k/(2n),p_m)\Vert p_m)\}.
$$

Indeed each character discrepancy is bounded by twice the variation distance and by $m$ times the largest class discrepancy, and inversion gives the reverse comparisons up to fixed factors.

For comparison with the uniform residue law, the maximum variation distance is comparable to the larger of this expression and $\cos^n(\pi/m)$. The latter is the order for $B$ by its first nonzero frequency. Use the triangle inequality and the feasibility of the binomial law, which also bounds the first expression by a constant times the maximum distance to uniform. All these statements about the maximum use $k<n$.

For fixed odd $m\ge3$ the limiting threshold for exact omission is $k/n=2p_m=1-\sin(\pi/(2m))$. Indeed the construction gives $k=n-d-1$ with $d/n\to s_m$, while for $k/(2n)>p_m$ by a fixed margin the error tends to zero exponentially and each class has limiting mass $1/m$. The construction is uniform in the odd modulus. The [companion study PC-ESP-01-A209](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A209/paper.md) gives an obstruction uniform in $m$ and a narrower window for exact omission. For even $m$ the parity distribution of order $n-1$ can miss any one designated class.

Finally, concentration entirely on one class is a different constraint. In that case $P(x+m)-(-1)^mP(x)$ vanishes at all non-designated integers from zero to $n-m$. For fixed $m\ge3$ and large $n$ it cannot vanish identically. A periodic polynomial is constant and an antiperiodic one zero, whereas two adjacent non-designated weights require opposite unit values. Counting roots gives $k\le n/m+O_m(1)$. See the [single-class study PC-ESP-01-A211](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A211/paper.md) for the more restrictive positivity problem.

## Exact checks

Run both commands in the code directory with Python 3 and Node.js, leaving assertions enabled.

```
python -B hahn-weights.py
node verify-121.cjs
```

The first program tests the norm, the energy identity, the marginals after quadratic multiplication and the centered character computation on 24 rational examples. At $\theta=\pi/2$ it verifies agreement of the phases before and after multiplication. The second program checks projection kernels for exact omission by integer arithmetic. Neither computation establishes the uniform constants.
