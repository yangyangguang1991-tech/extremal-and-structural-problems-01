# A large-height expansion for point evaluation in Paley-Wiener spaces

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · ESP-01 · PC-ESP-01-A013

**Abstract.** We give a finite formula for the normalized point evaluation deficit to every algebraic order relative to its leading exponential scale. The estimates are uniform on compact subsets of the positive exponent axis. The proof matches a finite set of moments by modifying both frequency edges of a Hardy extremal. A cutoff and an inner-outer factorization give the reverse estimate even for exponents below one.

## 1. The expansion

For $0<p<\infty$ let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ with finite $p$-integral on the real line. For $y>0$ write
$$
 K_p(y)=\frac{\pi p y}{\sinh(\pi p y)}
 \sup_{0\ne F\in PW_\pi^p}\frac{|F(iy)|^p}{\int_{\mathbb R}|F(u)|^p\,du},
 \qquad T=2\pi y,\quad \alpha=2/p.
$$
The limit $p/2$ follows from [Brevig, Chirre, Ortega-Cerdà and Seip, equation (9.2)](https://arxiv.org/pdf/2210.13922#page=57). We refine the leading correction in [Article A013](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A013/paper.md). Define
$$
 D=1-(1-e^{-pT})\,2K_p(y)/p,\qquad
 A=\frac{e^{-T}(2T)^{\alpha-1}}{\Gamma(\alpha)}.
$$
Use the rising factorial $(a)_r$ and the falling factorial $a^{\underline r}$, both equal to one at $r=0$. For a positive integer $N$ put
$$
 P_{N,a}(t)=\sum_{r=0}^{N-1}\binom{a-1}{r}(2-a)_r\,t^r,\qquad t=(2T)^{-1}.
$$
**Theorem.** For each fixed integer $k\ge1$, as $T\to\infty$,
$$
 \frac{\alpha^2 D}{A^2}=
 \sum_{j=0}^{k-1}
 \left[(\alpha-1)^{\underline j} t^j P_{2k-2j,\alpha-j}(t)\right]^2
 +O(T^{-2k}).
$$
All constants may depend on $k$ and on a chosen compact interval of exponents in $(0,\infty)$. In particular the first two terms are $1+(\alpha-1)(2-\alpha)/T$. At $p=2$ one has $D=e^{-2T}$ exactly by the Hilbert space kernel. At $p=1$ the polynomial on the right for $k\ge2$ equals $1+t^2$. The claim at this exponent is asymptotic.

As a consequence, if $(p-2)T\to u\in\mathbb R$, then $e^{2T}(1-2K_p(y)/p)\to 1-e^{-u}$. Indeed $A/e^{-T}\to1$ and $e^{(2-p)T}\to e^{-u}$. The expansion does not determine the global maximum for $0<p<2$.

## 2. Boundary values and annihilating moments

Let $E(z)=e^{iTz/2}F(yz)$, $X=1-iz$, $Y=1+iz$, $g=X^{-\alpha}$ and $G=E/g$. Use the logarithm real on positive arguments for each power. On the line put
$$
 dP(u)=\frac{du}{\pi(1+u^2)},\qquad
 \xi=\frac{u-i}{u+i}=-\frac{Y}{X},\qquad
 M=e^{-iTu}X^{1-\alpha}Y^{\alpha-1}.
$$
We evaluate boundary expressions at $z=u$ and write disk functions in upper half-plane coordinates, so that $i$ denotes the disk center. Expectation is with respect to $P$, which becomes uniform probability on the circle in the coordinate $\xi$. Since $|g(u)|^p=(1+u^2)^{-1}$ and $g(i)^p=1/4$,
$$
 1-D=\left(\inf_{G(i)=1}\mathbb E|G|^p\right)^{-1}.
$$
Only functions obtained from the indicated Paley-Wiener class are admissible. By the half-plane estimates in the proof of [equation (9.2)](https://arxiv.org/pdf/2210.13922#page=57), $E$ is bounded above the line and $e^{-iTz}E$ is bounded below the line. Indeed the Hardy power means on horizontal lines give a real-axis bound by the subharmonic mean over unit disks, and the exponential type estimate then applies.

In disk coordinates $G$ is a bounded analytic numerator divided by a constant times $(1-\xi)^\alpha$. For a nonzero numerator, regularizing its log modulus by $\log(|E|+\epsilon)$ and taking decreasing limits gives the Poisson majorization and an integrable boundary logarithm. The denominator has equality by the logarithmic series, or by radial approximation in $L^2$. Hence $\log|G|$ has the same majorization. A finite boundary $s$-moment gives membership in disk $H^s$ for every such $s>0$, by exponentiation and Jensen. Bounded boundary values give bounded analytic functions.

Choose an integer $b>\sup\alpha+2$ on the given interval. Put $\phi_R= (1+iu/R)^{-b}$ for $R\ge1$. For every $j\ge0$,
$$
 \mathbb E(G M\bar\xi^j\phi_R)=0,\qquad m_j=\mathbb E(M\bar\xi^j).
$$
The first integrand against $du$ equals $\pi^{-1} E e^{-iTu}Y^{\alpha-2}(-X/Y)^j\phi_R$. Close the contour below, where $|X/Y|\le1$ and the cutoff ensures decay. For bounded $G$ one can remove the cutoff by dominated convergence.

Our intermediate assertion is
$$
 D=\alpha^{-2}\sum_{j<k}|m_j|^2+O(A^2T^{-2k}).
$$
The next three sections prove this assertion before the moments are evaluated.

## 3. A trial with $k$ matched terms

In the Fourier convention $\int f(s)e^{isu}\,ds$, the density of $g$ is $s^{\alpha-1}e^{-s}/\Gamma(\alpha)$ on $s>0$. Set $\beta=1-\alpha$. We construct an admissible normalized trial with
$$
 G_*=1+Z,\qquad \|Z\|_\infty=O(A),\qquad
 Z=-\sum_{j<k}c_j\bar M\xi^j+O(AT^{-k}),\qquad c_j=O(AT^{-j}).
$$
The coefficients below are real. Taylor expansion of $Y^{j+\beta}=(2-X)^{j+\beta}$ with integral remainder gives
$$
 \begin{aligned}
 e^{-iTu}g\bar M\xi^j
 &=(-1)^jY^{j+\beta}X^{-1-j}\\
 &=\sum_{\ell=0}^j(-1)^{j+\ell}
 \binom{j+\beta}{\ell}2^{j+\beta-\ell}X^{\ell-1-j}
 +H_j,\\
 H_j&=-\frac{(j+\beta)^{\underline{j+1}}}{j!}
 \int_0^1(1-v)^j(2-v+ivu)^{-\alpha}\,dv .
 \end{aligned}
$$
The finite sum has density $e^{-s}Q_j(s)$ on $s>0$ with polynomial $Q_j$ of degree $j$ and leading coefficient $(-1)^j2^{j+\beta}/j!$. The remainder has negative frequencies only. Its density $h_j(s)$ at frequency $-s$, $s>0$, is
$$
 -\frac{(j+\beta)^{\underline{j+1}} e^s}{j!\Gamma(\alpha)}
 \int_s^\infty(1-s/r)^j r^{\alpha-2}e^{-2r}\,dr .
$$
This follows by the Gamma integral and $s=rv$. Absolute integrability follows by integrating in $r$ before $v$ in the original positive majorant. For $s\ge1$, putting $r=s+w$ bounds every fixed derivative by $e^{-s}$ times a fixed polynomial in $s$, uniformly on the compact interval.

Choose $c_j$ by the polynomial identity
$$
 \sum_{j<k}c_j Q_j(s)=
 \frac{e^{-T}T^{\alpha-1}}{\Gamma(\alpha)}
 \sum_{r=0}^{k-1}\binom{\alpha-1}{r}(s/T)^r.
$$
The nonzero leading coefficients are bounded away from zero. Solving from the highest degree down proves the claimed bounds on the coefficients. The function $g(1-\sum c_j\bar M\xi^j)$ now has a small density above frequency $T$ and an exponentially smaller density below zero.

## 4. Removing both tails

Let $\theta$ be smooth, zero on $(-\infty,-1]$ and one on $[0,\infty)$. For $T>2$ subtract the following densities, each specified on $s>-1$ and extended by zero elsewhere. Their supports are disjoint.
$$
 \begin{array}{rl}
 \text{Frequency}&\text{Density to subtract}\\[6pt]
 T+s&
 \displaystyle\frac{\theta(s)e^{-T-s}T^{\alpha-1}}{\Gamma(\alpha)}
 \left[(1+s/T)^{\alpha-1}
 -\sum_{r<k}\binom{\alpha-1}{r}(s/T)^r\right]\\[6pt]
 -s&\displaystyle-\theta(s)\sum_{j<k}c_j h_j(T+s)
 \end{array}
$$
On each discarded half-line this agrees with the full density there. Fix an integer $d>\sup\alpha+1$. The two corrections and their derivatives through order $d$ have $L^1$ norms $O(AT^{-k})$. Indeed for derivative order $\ell<k$ the differentiated bracket is a Taylor remainder of order $k-\ell$ times $T^{-\ell}$ and a bounded coefficient. For $\ell\ge k$ the polynomial disappears. The power arguments stay above $1/2$, so the bounds after removing $T^{-k}$ grow at most polynomially in $|s|$. The negative tail follows from the derivative bounds on $h_j$.

By integration by parts the change on the line is at most $C AT^{-k}(1+|u|)^{-d}$. Dividing by $g$ preserves the required uniform error. The remaining integrable density on $[0,T]$ gives an entire function which, after inverse modulation and scaling, has type at most $\pi$. Its quotient $G_0$ by $g$ is bounded on the boundary and hence in the disk. Its boundary bound implies the required real $p$-integrability.

The elementary estimate $m_j=O(AT^{-j})$ proved in Section 6 uses only the integral for $m_j$. It gives $G_0(i)=\mathbb E G_0=1+O(A^2+AT^{-k})$. Dividing by this mean proves the trial assertion of Section 3. Then $\mathbb E Z=\mathbb E Z^2=0$. The functions $\bar M\xi^j$ are orthonormal since $|M|=1$. The moments of $Z$ against them equal $-m_j$ by Section 2. Orthogonal projection and the uniform trial error give
$$
 \mathbb E|Z|^2=\sum_{j<k}|m_j|^2+O(A^2T^{-2k}).
$$
Expanding $|1+Z|^p$ at one, the linear term and the term in $\Re Z^2$ integrate to zero. The coefficient of $|Z|^2$ is $p^2/4$ and the integral of the remainder is $O(A^3)$. This proves the upper estimate for the infimum of the boundary moment.

## 5. A lower estimate uniform in the competitor

Write $H=\mathbb E|G|^p$. It suffices to treat $G(i)=1$ and $H\le1+C A^2$ with $C$ fixed and large enough by the trial. All norms below use $P$. Let $L$ be analytic in the disk with real part the Poisson integral of $\log|G|$ and real center value. Set
$$
 I=G e^{-L},\qquad J=e^{L/\alpha},\qquad B=e^{L/n},
 \qquad n>\max(1,\sup\alpha),\quad n\ \text{integral}.
$$
Poisson majorization gives $|I|\le1$, with equality almost everywhere on the boundary. The center value of $L$ lies between zero and $p^{-1}\log H$. Both $J$ and $B$ belong to $H^2$ by Jensen, with means at least one. In particular
$$
 \|J-1\|_2^2\le H-1,\qquad
 \|B-1\|_2^2\le H^{\alpha/n}-1,\qquad
 \|I-1\|_2^2=2(1-e^{-L(i)}).
$$
For $W=B,J$ use
$$
 2\Re(W-1)-2\log|W|
 =(|W|^2-1-\log|W|^2)-|W-1|^2 .
$$
The terms being subtracted are nonnegative and each has integral $O(A^2)$. Using $n\log|B|=\alpha\log|J|$ and $\Re I\le1$ proves
$$
 V=I-1+n(B-1)-\alpha(J-1),\qquad
 \|V\|_2=O(A),\qquad \|\Re V\|_1=O(A^2).
$$
Fix $R=T^{2k+2}$. For $j<k$ first replace $V$ by $-\bar V$ in its integral against $M\bar\xi^j\phi_R$ at cost $O(A^2)$. For a polynomial in $\xi$, reflect its conjugate into the lower half-plane and shift the integration line to $\Im z=-1/2$. The rational density has no pole in this strip, the powers of $X,Y$ have bounded ratio there, and the vertical sides tend to zero. On the new line, the disk evaluation inequality bounds the reflected polynomial by $C(1+|u|)$ times its $H^2$ norm, since $1-|\xi(u+i/2)|^2=2/(u^2+9/4)$. The exponential contributes $e^{-T/2}$, and $|\phi_R|\le C(1+|u|/R)^{-b}$. Integrating gives a bound $C e^{-T/2}\log(2R)$ times that norm. Density of the polynomials in $H^2$ gives
$$
 |\mathbb E(V M\bar\xi^j\phi_R)|=O(A^2+A e^{-T/2}\log(2R)).
$$

### Controlling the nonlinear terms

Since $E$ has type at most $T$, Bernstein's inequality gives $\|E'\|_\infty\le T\|E\|_\infty$ on the real line. An interval of length $1/(2T)$ around a point of at least three quarters of the supremum has modulus at least half the supremum. Thus $\|E\|_\infty^p\le C T$ by $\int|E|^p=\pi H$. On the boundary,
$$
 |B|^n=|G|\le C T^{1/p}(1+|u|)^\alpha.
$$
Expanding $IB^n$ and using $|I|\le1$ bounds the absolute error after the constant and linear terms by
$$
 C_n\left(|I-1||B-1|+|B-1|^2(1+|B|^n)\right).
$$
Multiply by $|\phi_R|$ and integrate. By Cauchy-Schwarz and the choice of $b$ the error is $O(A^2(1+T^{1/p}R^\alpha))$, which is $O(AT^{-2k-1})$. This controls possible large boundary spikes even when $p<1$. It follows that
$$
 \mathbb E((G-1)M\bar\xi^j\phi_R)
 =\alpha\mathbb E((J-1)M\bar\xi^j\phi_R)+O(AT^{-2k-1}).
$$
By annihilation the left side is the same for the bounded trial $G_*$. There the cutoff can be removed at cost $O(A\log(2R)/R)$ because $|Z|\le C A$ and $|1-\phi_R|\le C\min(1,|u|/R)$. Its uncut value is $-m_j$. Bessel's inequality for $(J-1)\phi_R$ now yields
$$
 \sum_{j<k}|m_j|^2
 \le \alpha^2\|(J-1)\phi_R\|_2^2+O(A^2T^{-2k})
 \le \alpha^2(H-1)+O(A^2T^{-2k}).
$$
The error uses $m_j=O(A)$ and $|\phi_R|\le1$ on the line. Together with the trial this determines the infimum to the stated precision. The reciprocal contributes an additional $O(A^4)$, absorbed by the error term in Section 2. No minimizer was required.

## 6. Evaluation of the moments

Set $a=\alpha-j$ and $c=2-a$. Then
$$
 (-1)^j m_j=\frac1\pi\int_{\mathbb R}e^{-iTu} X^{-a}Y^{-c}\,du .
$$
Choose nonnegative integers $h,l$ so that $a+h,c+l$ are bounded away from zero on the whole parameter interval. First increase the two exponents to these values. By convolution of the two Gamma densities, at $T>0$ the resulting transform is
$$
 \frac{2e^{-T}}{\Gamma(a+h)\Gamma(c+l)}
 \int_0^\infty (T+s)^{a+h-1}s^{c+l-1}e^{-2s}\,ds.
$$
Indeed the positive frequency is $T+s$ and the negative one is $-s$. Fourier inversion applies since the density is continuous at positive $T$ and the product on the line decays as $|u|^{-2-h-l}$.

Apply $(1+\partial_T)^h(1-\partial_T)^l$ to recover the required transform. On the integration side, multiplication by any power of $u$ through degree $h+l$ preserves absolute integrability. Passing through $e^{-T}$ replaces these operators by $\partial_T^h(2-\partial_T)^l$. The first derivative group reduces the power to $a-1$ and the Gamma denominator to $\Gamma(a)$. Use the entire reciprocal Gamma function, so this also covers nonpositive integers $a$.

For any fixed $N\ge1$, expansion of the remaining integral gives
$$
 (-1)^j m_j=
 \frac{e^{-T}(2T)^{a-1}}{\Gamma(a)}
 \left(P_{N,a}(t)+O(T^{-N})\right).
$$
To check the coefficient at $t^r$, choose $d$ derivatives from $(2-\partial_T)^l$ and $r-d$ powers of $s/T$ from the binomial expansion. After extracting $(a-1)^{\underline r}$, the sum is
$$
 \sum_{d=0}^{\min(r,l)}(-1)^d\binom ld
 \frac{(c+l)_{r-d}}{(r-d)!}
 =\frac{(c)_r}{r!},
$$
by multiplying $(1-z)^l$ and $(1-z)^{-c-l}$. For $d<N$, Taylor's remainder is bounded by $C(s/T)^{N-d}(1+s)^C$ after factoring out $T^{a-1-d}$. For $d\ge N$ the derivative already gives the desired power. The exponential weight and $c+l>0$ give uniform integrability.

Dividing by $A$ gives the factor $(\alpha-1)^{\underline j}t^j$ up to sign. This proves the preliminary moment estimate used in Sections 4 and 5. Taking $N=2k-2j$ and squaring gives an error $O(T^{-2k})$ after normalization for each $j$. The theorem follows.
