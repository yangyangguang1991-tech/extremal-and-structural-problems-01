# Biased binomial moments and covering radii over larger alphabets

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A218

Let $0<p<1$, $q=1-p$ and $1\le k\le n$. Define $R_p(n,k)$ to be the largest integer $a$ for which a probability measure on $\{a,\ldots,n\}$ matches the moments through degree $k$ of $X\sim\operatorname{Bin}(n,p)$. Equivalently the sum of $k$-wise independent Bernoulli variables with common parameter $p$ can be required to be at least $a$. One implication follows by expansion. In the other direction sample the weight and then choose a uniform set of that size. The factorial moments give the required probabilities of ones on prescribed positions, and inclusion and exclusion give all patterns.

For alphabet size $b\ge2$ take $p=1-1/b$. Then this number is the largest covering radius possible for a $k$-wise uniform law on the alphabet, with arbitrary weights. Indeed use coordinate permutations of symbols to send a farthest word to zero and take nonzero indicators. Conversely assign independent uniform nonzero symbols to the ones. No field structure is needed.

[Bazzi's questions](https://arxiv.org/pdf/1707.00552#page=19) concern the binary case. The finite orthogonal arrays studied by [Boyvalenkov, Ozbudak and Stoyanova](https://arxiv.org/pdf/2605.03589) have additional structure. The all-ones probability studied by [Peled, Yadin and Yehudayoff](https://arxiv.org/abs/0801.0059) and [Berend, Ernst, Kontorovich and Kumar](https://doi.org/10.1007/s10959-026-01487-4) is a different functional of feasible moments.

Set $s_0=\min(p,q)$ and

$$
 \begin{aligned}
 f_p(s)&=(\sqrt{p(1-s)}-\sqrt{qs})^2,\\
 \Phi_p(\alpha)&=\begin{cases}
      f_p(\alpha/2),&0\le\alpha\le2s_0,\\
      (p-q)(1-\alpha),&p>q,\quad 2q<\alpha\le1,\\
      0,&p<q,\quad 2p<\alpha\le1.
    \end{cases}
 \end{aligned}
$$

The pieces have matching values and first derivatives. For fixed $p$, if $k/n\to\alpha$ then $R_p(n,k)/n\to\Phi_p(\alpha)$. More precisely for fixed $\epsilon>0$,

$$
 \begin{aligned}
 R_p(n,k)&=n\Phi_p(k/n)+O_{p,\epsilon}(n^{1/3}) &&(\epsilon n\le k\le n),\\
 R_p(n,k)&=pn-(1+o(1))\sqrt{2pqkn} &&(k\to\infty,\ k=o(n)),\\
 R_p(n,k)&=(p-q)(n-k)+O_p((n-k+1)^{1/3}) &&(p>q,\ k\ge2qn).
 \end{aligned}
$$

For $b\ge3$ the threshold in the alphabet interpretation is $2n/b$. The estimates are for fixed marginal probability, with no assertion of uniformity as the alphabet grows. The [endpoint refinement PC-ESP-01-A219](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A219/paper.md) proves a strictly positive correction of cube-root order on the last range when $n-k$ grows. The argument here gives both leading regimes without using that refinement.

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

## Spectral estimates below the transition

Write $s=d/n\le s_0=\min(p,q)$. Subtracting the row sum of absolute off-diagonal entries from the diagonal shows $Z_p(n,d)\ge n f_p(s)-O_p(1)$. Indeed each neighbor at row $j<d$ is at most $\sqrt{pq(j+1)(n-j)}$ since $j\le n/2$. The resulting row bound is $(n+1)f_p((j+1)/(n+1))-q$, and $f_p$ decreases through $p$. The final row has only one neighbor, so its bound is at least $nf_p(s)$ by $n+1-d\le4(n-d)$, with $d=0$ immediate.

For $s$ bounded away from zero the reverse estimate holds with error $O_{p,s_{\min}}(n^{1/3})$. Restrict a trial vector to the last $h=\lfloor n^{1/3}\rfloor$ rows. The entries there differ by $O_{p,s_{\min}}(h)$ from the constant diagonal $np+(q-p)d$ and neighboring entry $\sqrt{pqd(n-d)}$. The alternating sine vector gives diagonal minus twice the neighbor times $\cos(\pi/(h+1))$, costing $O(n/h^2)$ in addition to the entry error. The same proof works within $O(1/n)$ of $s_0$ from above.

For $d\to\infty$ and $d=o(n)$ use the last $\lfloor\sqrt d\rfloor$ rows. The neighbors are uniformly $(1+o(1))\sqrt{pqnd}$ and the diagonal perturbation is $O(d)$. Thus

$$
                    Z_p(n,d)=np-(2+o(1))\sqrt{pqnd}.
$$

At bounded $d$ the lower bound and the constant trial polynomial give $Z_p(n,d)/n\to p$.

## Comparison with the consecutive-pair tests

For $s<s_0$ we claim

$$
              R_p(n,2d+1)\ge Z_p(n,d)-C_p/(s_0-s).
$$

Work first with $a<Z_p(n,d)$ so $M$ is positive definite. We prove

$$
       \langle D_0v,M D_0v\rangle
          \le r_d^2\langle v,Mv\rangle+C_p'\|v\|^2 .
$$

Extend the lowering operator to all indices for the commutator. With $\widetilde M=J-aI$ before compression the left side is

$$
      \langle D_0^*D_0v,\widetilde Mv\rangle+
                      \langle D_0v,[J,D_0]v\rangle .
$$

The commutator on $e_j$ has coefficients $-\sqrt{pq},(p-q)r_j,\sqrt{pq}r_jr_{j-1}$ at $j,j-1,j-2$ respectively, omitting absent indices. These are uniformly bounded through $d$, giving the required norm control. The extension avoids a spurious top boundary term.

Let $L$ be diagonal on the compressed space with entries $l_j=\sqrt{r_d^2-r_j^2}$. The matrix $(L^2 M+ML^2)/2-LML$ has only adjacent entries $J_{j-1,j}(l_j-l_{j-1})^2/2$. They are bounded since $(l_j-l_{j-1})^2\le r_j^2-r_{j-1}^2=O(1/n)$. Now $LML$ is positive semidefinite. Subtracting the diagonal square from $r_d^2 I$ proves the comparison.

Since $\rho^2=s_0/(1-s_0)$ we have $\rho^2-r_d^2\ge s_0-s$. If $Z_p-a\ge C_p'/(s_0-s)$, the right side of the comparison is at most $\rho^2\langle v,Mv\rangle$. Apply the matrix test above and round down, absorbing one unit in $C_p$ or using the trivial zero lower bound.

## Geometric weights at large orders

Assume $p>q$ and put $D=n-k$, $t=q/p$, $h=(1-t)/(1+t)=p-q$. We show, for every $k$,

$$
                    R_p(n,k)\ge hD-O_p((D+1)^{1/3}).
$$

This construction uses geometric weights, related to the Meixner family. For asymptotics of that family see [Wang and Wong](https://arxiv.org/abs/1101.4370). We give the coefficient bounds directly. It suffices to find a sequence $f(x)=t^x P(x)$ on nonnegative integers, $\deg P<D$, equal to $(-1)^x$ for $x<a$ and bounded in absolute value by one elsewhere. Indeed multiplying the binomial probabilities by $1-(-1)^x f(x)$ removes the first $a$ weights and preserves moments. The correction for a polynomial $G$ of degree at most $k$ equals

$$
             -q^n\sum_{x=0}^n(-1)^x\binom nx P(x)G(x)=0
$$

by the $n$th difference since the total degree is below $n$.

Define a real matrix by

$$
             \sum_{x\ge0}U_{xj}z^x=
                \frac{\sqrt{1-t^2}}{1-tz}
                       \left(\frac{z-t}{1-tz}\right)^j,\qquad j\ge0.
$$

Each column is $t^x$ times a polynomial of degree at most $j$, by partial fractions. Multiplying the generating functions at $z,w$ and summing over $j$ gives $1/(1-zw)$ by a geometric series absolutely convergent near zero. Thus the rows are orthonormal.

For $j\ge1$ the coefficients satisfy

$$
 \begin{aligned}
    |U_{xj}|&\le C j^{-1/3} &&(x\ge0),\\
    |U_{xj}|&\le C j^{-1/3}\exp(-c(hj-x)/j^{1/3})&&(0\le x\le hj).
 \end{aligned}
$$

On the unit circle write $\phi$ for a continuous argument of $(e^{i\theta}-t)/(1-te^{i\theta})$. The phase is $j\phi-x\theta$ with smooth bounded amplitude, and $\phi'=(1-t^2)/(1+t^2-2t\cos\theta)$ is monotone on each semicircle with $|\phi''|\asymp_t|\sin\theta|$. There the set $|\phi'-x/j|\le j^{-2/3}$ has length $O_t(j^{-1/3})$ since an interval of length $u$ has sine integral in absolute value at least a constant times $u^2$. On the remaining pieces the phase derivative is monotone and has magnitude at least $j^{1/3}$. Integration by parts proves the first estimate.

For the second take the circle $R=e^{-v}$ with $v=c_0 j^{-1/3}$ and $c_0$ small enough that $R>t$. For $B(z)=(z-t)/(1-tz)$,

$$
        |B(Re^{i\theta})|^2=1-\frac{(1-R^2)(1-t^2)}{1+t^2R^2-2tR\cos\theta}.
$$

Its maximum occurs at $\pi$ and the difference from the maximum is at least $c_t v(1+\cos\theta)$. Thus on $[0,2\pi]$ the logarithm of the modulus is at most $\log((R+t)/(1+tR))-c_t'v(\theta-\pi)^2$. The first term is $-hv+O_t(v^3)$ by oddness in $v$. Gaussian integration contributes $O_t((jv)^{-1/2})$ and the coefficient extraction contributes $R^{-x}$, proving the bound.

Set $a=\lfloor hD-MD^{1/3}\rfloor$ with large fixed $M$ and let $D$ be large. For $K(x,y)=\sum_{j<D}U_{xj}U_{yj}$ we obtain

$$
 \sup_{x\ge0}\sum_{y<a,\ y\ge0}|K(x,y)-\mathbf1_{x=y}|
    \le C\sum_{j\ge D}j^{-1/3}\exp(-c(hj-a)/j^{1/3})
    \le C' e^{-c'M}+o(1).
$$

The geometric sum over $y$ costs $O(j^{1/3})$. Through $2D$ use $hj-a\ge h(j-D)+MD^{1/3}$ and above it use the decay $e^{-c'' j^{2/3}}$. Make the bound less than $1/3$. Solve $\sum_{y<a}K(x,y)c_y=(-1)^x$ on the initial square. The inverse has maximum absolute row sum at most $3/2$. The same expression at every nonnegative $x$ gives a sequence of the required polynomial form and magnitude at most $1/2$ outside the square. This proves the lower bound, enlarging constants for bounded $D$.

## Joining the two regimes

For $p>q$, $k\ge2qn$, put $n'=\lfloor D/(p-q)\rfloor$, $k'=n'-D$. We have $n'\le n$ and $k'\ge1$ for large $D$. Condition $n-n'$ positions to zero. This preserves weight and leaves order $k'$. Pass to odd order if necessary. The new ratio is $2q+O_p(1/n')$, so the Jacobi upper estimate gives

$$
          R_p(n,k)\le n'f_p(q)+O_p((n')^{1/3})
                         =(p-q)D+O_p(D^{1/3}).
$$

At bounded $D$ use $R_p\le D$. This and the geometric projection give the asserted estimate.

When $k/n\ge\epsilon$ pass first to odd order, changing length and order by at most one. For $s\le s_0-n^{-1/3}$ use both spectral estimates and the consecutive-pair comparison. At distance $O(n^{-1/3})$ below $s_0$, retain the spectral upper bound. For the lower bound use the geometric construction when $p>q$ and zero otherwise, since

$$
 f_p(s)=
 \begin{cases}
   (p-q)(1-2s)+O_p((s-q)^2),&p>q,\ s\text{ near }q,\\
   O_p((s-p)^2),&p\le q,\ s\text{ near }p .
 \end{cases}
$$

On the upper side when $p<q$, monotonicity in $k$ allows us to use the largest odd order at most $2pn$ for an upper bound. For $p>q$ the shortened estimate applies. Replacing $s$ by $k/(2n)$ costs $O_{p,\epsilon}(1)$ in the leading term away from zero. This proves the uniform cube-root error.

For $k=o(n)$ the consecutive-pair loss is bounded. The spectral estimates for growing and bounded $d$ now prove the remaining assertions. All length reductions obey the positive-probability condition on the specified coordinates.

## Exact tests

Run the following in the code directory using Python 3 with assertions enabled.

```
python -B biased-moments.py
```

For $p=1/5,1/3,1/2,2/3,4/5$, all lengths one through eleven and all positive admissible orders the program constructs rational weights and checks every prescribed moment. Optimality is checked by a polynomial nonnegative on the next interval with strictly negative expectation, or by the bound $a\le n-k$. The program verifies the Jacobi bounds by exact leading minors and the even reduction on these 330 examples. It also checks rational inequalities for the Airy estimates in the [endpoint study PC-ESP-01-A219](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A219/paper.md).
