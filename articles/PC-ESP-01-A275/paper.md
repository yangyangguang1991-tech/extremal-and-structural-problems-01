# Simplex and cross-polytope concentration in dimensions seven and eight

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A275

We give quantitative lower bounds for three sharp exponential inequalities with spherical moment constraints. Simplex and cross-polytope concentration give positivity for second moments from dimension seven and third moments from dimension eight.

## Problem

Use uniform probability $\sigma$ on $S^n$, $n\ge2$, and the nonpositive Laplacian. Let $m=1,2,3$ and take $N=2,n+2,2(n+1)$ respectively. On real mean-zero $u\in H^{n/2}(S^n)$ set

$$
 E(u)=\langle u,(-\Delta)^{n/2}u\rangle,\qquad
 J(u)=\log\int e^{nu}\,d\sigma-\frac n{2N(n-1)!}E(u).
$$

Use the spectral power, also in odd dimension. Require the probability proportional to $e^{nu}\,d\sigma$ to agree with $\sigma$ on polynomial restrictions through degree $m$. Write $C_{\rm best}(m,n)=\sup J$ on this class. See [Zhou and Zou, Theorems 1.4 and 1.5](https://arxiv.org/pdf/2610.26691#page=7) for the problem and positive results. The conformally covariant operator in higher dimensions has a different spectrum.

**Theorem.** The best additive constant is strictly positive for $m=1$ and $n\ge5$, for $m=2$ and $n\ge7$, and for $m=3$ and $n\ge8$. The first range is due to [Zhou and Zou, Theorem 4.6](https://arxiv.org/pdf/2610.26691#page=27), who also give the latter two conclusions from dimensions twelve and eighteen. We include the first range to quantify its lower end. No converse is asserted.

## Spectral normalization

Write $\lambda_k=k(k+n-1)$, $P_k=(k)_n$ with rising factorials, $k\ge1$. For a uniform coordinate $t$ let

$$
 M=\mathbb E\log(1-t),\qquad K(x,y)=\tfrac n2(M-\log(1-x\cdot y)).
$$

The eigenvalues of $K$ are zero on constants and $n!/(2P_k)$ in degree $k$. Indeed, with normalized zonal harmonic $Z_k(1)=1$ and $v=(n-2)/2$, Jacobi's Rodrigues formula reads

$$
 (1-t^2)^v Z_k(t)=\frac{(-1)^k}{2^k(v+1)_k}
 \frac{d^k}{dt^k}(1-t^2)^{v+k}.
$$

Integrating by parts $k$ times against $(1-t)^{-s}$ for $s$ near zero leaves a beta integral, with all boundary terms zero. Division by the degree-zero integral gives

$$
 \frac{\mathbb E[(1-t)^{-s} Z_k(t)]}{\mathbb E[(1-t)^{-s}]}
 =\frac{(s)_k}{(n-s)_k}.
$$

Differentiate at zero and use the spherical harmonic addition formula. The degree-$k$ projection kernel is $d_k Z_k(x\cdot y)$ with $d_k=(2k+n-1)(k+n-2)!/[k!(n-1)!]$. Thus $|Z_k|\le1$. With all inverses taken to annihilate constants,

$$
 \begin{aligned}
 \tfrac{n!}{2}(-\Delta)^{-n/2}&=K+R,\\
 R(x,y)&=\sum_{k\ge1}\frac{n(2k+n-1)}{2\lambda_k}
 \left(\frac{P_k}{\lambda_k^{n/2}}-1\right) Z_k(x\cdot y).
 \end{aligned}
$$

This remainder is positive semidefinite and continuous. Pairing factors gives, for $a_n=n(n-1)(n-2)/12$,

$$
 0\le\log\frac{P_k}{\lambda_k^{n/2}}
 =\tfrac12\sum_{j=0}^{n-1}\log\left(1+\frac{j(n-1-j)}{\lambda_k}\right)
 \le\frac{a_n}{\lambda_k}.
$$

The uniform tail after degree $L$, $L^2\ge a_n$, is at most $n a_n/L^2$ by $e^z-1\le2z$ on $[0,1]$, $(2k+n-1)/\lambda_k\le2/k$ and $\sum_{k>L}k^{-3}\le1/(2L^2)$.

## A symmetric concentrating sequence

Let $X=\{\xi_1,\ldots,\xi_N\}$ be an antipodal pair, a regular simplex or all signed coordinate vectors, respectively. For any smooth positive probability density $f$ invariant under the orthogonal symmetries of $X$, set

$$
 u=N(n-1)!(-\Delta)^{-n/2}(f-1).
$$

The normalized exponential inherits those symmetries. Central inversion suffices for the pair. For the simplex, coordinate permutations on the zero-sum hyperplane in $\mathbb R^{n+2}$ force zero mean and a scalar second moment of trace one. For the signed axes all odd moments vanish, with scalar second moment by signed permutations. Thus $u$ is admissible. Moment matching alone by $f$ would not justify this step. For $H(f)=\int f\log f\,d\sigma$, Jensen applied with $f\,d\sigma$ gives

$$
 J(u)\ge n\langle u,f\rangle-H(f)-\frac{nE(u)}{2N(n-1)!}
      = N\langle f,(K+R)f\rangle-H(f).
$$

Take $0<r<1$ and

$$
 b_i(x)=\frac{1-r^2}{1-2r x\cdot\xi_i+r^2},\qquad
 f_i=b_i^n,\qquad f=N^{-1}\sum_i f_i.
$$

The sphere map $T_i(x)=b_i(x)(x-r\xi_i)-r\xi_i$ has inverse obtained by reversing the parameter. Direct subtraction gives

$$
 1-T_i(x)\cdot T_i(y)=b_i(x)b_i(y)(1-x\cdot y).
$$

Its Jacobian is $b_i^n$ by the differential limit. Hence each $f_i$ has mass one and concentrates at $\xi_i$ as $r\uparrow1$. Changing variables in the two-point identity gives $\langle f_i,K f_i\rangle=H(f_i)$. Cross energies converge to $K(\xi_i,\xi_j)$ for $i\ne j$. On disjoint fixed caps around the respective centers use continuity. Off its own cap a density is uniformly $O((1-r)^n)$ and $\sup_y\int |K(x,y)|\,d\sigma(x)<\infty$.

Also $H(f)=H(f_1)-\log N+o(1)$. The error is the average under $f$ of the discrete entropy of $p_i=f_i/\sum f_j$. Under $f_i$, all other ratios $f_j/f_i$ tend to zero in probability by the displayed denominators, and the discrete entropy is bounded by $\log N$. Consequently $E(u)\to\infty$, since $H(f_1)\to\infty$ by concentration, and

$$
 \liminf J(u)\ge B_{m,n}:=\log N+\frac1N\sum_{i\ne j}K(\xi_i,\xi_j)
                         +\frac1N\sum_{i,j}R(\xi_i,\xi_j).
$$

The auxiliary density used to construct $u$ need not be its normalized exponential.

## Evaluation

From one vertex the other inner products with multiplicities are

$$
 \mathcal T_1=\{(-1,1)\},\quad
 \mathcal T_2=\{(-1/(n+1),n+1)\},\quad
 \mathcal T_3=\{(-1,1),(0,2n)\}.
$$

Put $W_k=1+\sum_{(t,b)\in\mathcal T_m} b Z_k(t)$. Then $0\le W_k\le N$ by the addition formula applied to the equal masses. Through degree $L$ the value is

$$
 \begin{aligned}
 B^{(L)}_{m,n}={}&\log N+\frac n2\sum_{(t,b)\in\mathcal T_m} b(M-\log(1-t))\\
 &+\frac n2\sum_{k=1}^L \frac{2k+n-1}{\lambda_k}
 \left(\frac{P_k}{\lambda_k^{n/2}}-1\right) W_k .
 \end{aligned}
$$

These are increasing in the weak sense and converge to $B_{m,n}$. Use $Z_0=1$, $Z_1=t$ and $(k+n-1)Z_{k+1}=(2k+n-1)tZ_k-kZ_{k-1}$. The variable $(1-t)/2$ for a random uniform coordinate has law $\operatorname{Beta}(n/2,n/2)$. Differentiating its beta integral gives, with harmonic numbers $H_j$,

$$
 M=\begin{cases}
 \log 2+H_{n/2-1}-H_{n-1},& n\ \text{even},\\
 -\log 2+H_{n-1}-H_{(n-1)/2},& n\ \text{odd}.
 \end{cases}
$$

For rational log arguments reduce by powers of two to $1\le x\le2$, also treating $\log 2$ this way. With $y=(x-1)/(x+1)$ use

$$
 0\le \log x-2\sum_{j=0}^{17}\frac{y^{2j+1}}{2j+1}
 \le \frac{2y^{37}}{37(1-y^2)}.
$$

**Finite certificate.** Run **node 155-verify.cjs** in the code directory. For $L=30$ the following are strict lower bounds, in order of increasing dimension.

$$
 \begin{array}{c|c|l}
 m&n&\text{lower bounds}\\ \hline
 1&5\text{--}8&0.725,\ 2.785,\ 6.686,\ 13.648\\
 2&7\text{--}11&0.442,\ 2.491,\ 5.974,\ 11.618,\ 20.574\\
 3&8\text{--}12&0.141,\ 2.240,\ 5.679,\ 11.065,\ 19.320\\
 3&13\text{--}17&31.870,\ 50.961,\ 80.191,\ 125.412,\ 196.290
 \end{array}
$$

The program takes the integer square root of $\lfloor10^{32}P_k^2/\lambda_k^n\rfloor$ and divides by $10^{16}$. Each weight is checked to be nonnegative. This is a directed rational computation.

## Covering the tail in dimension

For completeness, the small-perturbation test of Zhou and Zou uses a nonzero harmonic $Y$ of degree $m+1$ and $u=n^{-1}\log(1+tY)$ with its mean removed. The normalized exponential is exactly $1+tY$, and

$$
 J(u)=\tfrac12t^2\|Y\|_2^2(1-1/A_n)+O(t^3),\qquad
 A_n=\frac{N n!}{[(m+1)(n+m)]^{n/2}}.
$$

At $n=9,12,18$, respectively, the same program verifies $A_n>1$ by squaring and $(n+1)^2>3(m+1)(n+m+1)$. The latter persists by monotonicity of $(n+1)^2/(n+m+1)$. Since $N$ is nondecreasing and $(1+1/(n+m))^n<3$,

$$
 A_{n+1}^2/A_n^2\ge\frac{(n+1)^2}{3(m+1)(n+m+1)}>1.
$$

This finishes the argument. The concentration level itself is analyzed in [companion note PC-ESP-01-A276](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A276/paper.md). A negative value of that level cannot prove vanishing of $C_{\rm best}$ in dimensions three and four.
