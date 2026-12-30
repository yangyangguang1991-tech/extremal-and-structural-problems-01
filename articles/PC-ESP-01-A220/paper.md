# Uniqueness and strong convergence for multivariate L1 Nikolskii extremizers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A220

We prove that the normalized extremizer for evaluation at zero in the multivariate bandlimited $L^1$ problem is unique among all complex-valued competitors. Every normalized minimizing sequence converges in $L^1$, with uniform convergence of derivatives of every fixed order. The argument also permits a small change of the spectral set.

## The problem

Use angular frequency, $\widehat f(\xi)=\int f(x)e^{-ix\cdot\xi}\,dx$. For $d\ge1$ let $B$ be the closed Euclidean unit ball and let $\mathcal P_d$ consist of integrable functions on $\mathbb R^d$ with Fourier support in $B$. Take the continuous representatives and put
$$
 m_d=\inf\{\|f\|_1:f\in\mathcal P_d,\ f(0)=1\}.
$$
This is the reciprocal of the sharp point evaluation constant. [Dai, Gorbachev and Tikhonov](https://arxiv.org/pdf/1907.03832#page=11) proved existence and uniqueness within the radial class. See also the opening discussion of [The Nikolskii Constant in Arbitrary Dimension](https://arxiv.org/pdf/2608.22578#page=1). The distinction between radial and unrestricted uniqueness motivates [Gorbachev's Problem 7](https://arxiv.org/pdf/2609.32072#page=37). Our proof keeps both directions on every line through zero.

Fourier inversion gives an entire extension and
$$
 |f(x+iy)|\le(2\pi)^{-d}|B|\,\|f\|_1 e^{|y|}. \tag{1}
$$
Conversely, if $H$ is entire with $|H(x+iy)|\le C e^{|y|}$ and integrable restriction, it belongs to $\mathcal P_d$. Indeed multiply by the Gaussian with entire extension $\exp(-\eta\sum z_j^2)$, $\eta>0$. For $|\xi|>1$ shift the Fourier integral by $-is\xi/|\xi|$. After rotating axes one moves one contour only. Gaussian decay kills its vertical ends and dominates the other variables. The absolute value is bounded by
$$
 C(\pi/\eta)^{d/2}\exp[-s(|\xi|-1)+\eta s^2].
$$
Choose $s=(|\xi|-1)/(2\eta)$ and let $\eta$ decrease to zero. Dominated convergence on the original real contour gives $\widehat H(\xi)=0$.

## A one-dimensional lemma

Let $w$ be locally integrable and positive almost everywhere on the line. Among entire $g$ with $|g(z)|\le C_g e^{|\operatorname{Im} z|}$, $g(0)=1$ and finite $\int |g|w$, there is at most one minimizer of that integral. For an even weight a minimizer is even.

To see this, a minimizer can be replaced by $(g+g^\#)/2$ where $g^\#(z)=\overline{g(\bar z)}$. Equality of the integrals forces $|\operatorname{Re}g|=|g|$ almost everywhere on the real axis, hence everywhere by continuity. All minimizers are therefore real on the line. If one had a nonreal zero $a+ib$, it would also vanish at $a-ib$. Then
$$
 g(z)\left(1-\eta\frac{z^2}{(z-a)^2+b^2}\right)
$$
would be entire of the required growth, since the poles are removable and the rational factor is bounded off a disk. The fraction is bounded and nonnegative on the real axis, positive away from zero. Sufficiently small $\eta>0$ preserves the normalization and strictly decreases the integral. Thus every minimizer has only real zeros.

Let $g,h$ be minimizers. For every $\lambda>0$, $(g+\lambda h)/(1+\lambda)$ is a minimizer by convexity. Equality in the integral triangle inequality gives $gh\ge0$ on the real axis. The meromorphic quotient $G=g/h$ cannot take a negative real value off the axis, for that would create a nonreal zero of one such combination. It cannot take a negative real value on the axis either, by continuity at removable points. If $G$ were nonconstant, openness in the Riemann sphere would exclude zeros and poles, since every neighborhood of zero or infinity meets the negative real axis. Hence the principal square root is holomorphic and
$$
 (\sqrt G-1)/(\sqrt G+1)
$$
is bounded and entire. Liouville's theorem forces constancy, and $G(0)=1$. Reflection proves the evenness assertion.

## Equality along lines

Use $w(t)=|t|^{d-1}$ and let $M$ be the one-dimensional infimum. For each normalized $f$ the restrictions $g_\omega(t)=f(t\omega)$ have the growth in the lemma by (1). With surface measure on the sphere, including counting measure for $d=1$, Tonelli's theorem gives
$$
 \|f\|_1=\tfrac12\int_{\mathbb S^{d-1}}\int_{\mathbb R}
 |g_\omega(t)|\,|t|^{d-1}\,dt\,d\omega\ge\tfrac12|\mathbb S^{d-1}|M.
$$
Almost every line has finite integral. Conversely replace any admissible $g$ by $h(t)=(g(t)+g(-t))/2$, which cannot increase the integral. The even power series defines
$$
 H(z)=h\left(\sqrt{\sum z_j^2}\right)
$$
globally without any choice of branch. For $z=x+iy$ and $\zeta^2=\sum z_j^2$,
$$
 2|\operatorname{Im}\zeta|^2=\left|\sum z_j^2\right|-|x|^2+|y|^2\le2|y|^2.
$$
Thus $H$ satisfies the growth bound and is integrable by polar coordinates. The converse to (1) gives the required bandwidth. It follows that $m_d=|\mathbb S^{d-1}|M/2$.

Equality forces almost every restriction to attain the same one-dimensional infimum. By the lemma those restrictions are the same even function. The full-measure set of directions is dense, so continuity extends the identity to all directions. This proves radiality and uniqueness, subject only to existence.

## Existence and compactness

A smooth nonnegative nonzero frequency bump supported inside $B$ gives a finite upper bound after normalization. Equation (1) gives $m_d>0$. For a minimizing sequence (1) and normal family compactness give a subsequence converging locally uniformly in $\mathbb C^d$. Its limit takes value one at zero and has the same growth. Fatou's lemma and the Gaussian argument put it in $\mathcal P_d$ with norm at most $m_d$. It is therefore the unique minimizer $f_*$.

On each fixed ball the subsequence converges in $L^1$. Its total norms converge to $\|f_*\|_1$, so its tail norms converge to those of $f_*$ outside each such ball. Choosing the ball large gives global strong convergence. Every subsequence admits this further convergence to the same limit, hence the whole sequence converges. Applying Fourier inversion to the difference and using $|\xi^\alpha|\le1$ in $B$ proves uniform convergence of each fixed partial derivative. Every nonzero extremizer for the ratio of the uniform and integral norms attains its maximum modulus because it tends to zero at infinity. Translation and division by that value reduce it to $f_*$.

## Perturbing the spectral set

For any compact frequency sets $K_j$ with $(1-\eta_j)B\subset K_j\subset(1+\eta_j)B$, $0<\eta_j<1$ and $\eta_j\to0$, the normalized infima are squeezed between $(1+\eta_j)^{-d}m_d$ and $(1-\eta_j)^{-d}m_d$ by scaling. For normalized near minimizers $f_j$ with these supports, $g_j(x)=f_j(x/(1+\eta_j))$ lies in $\mathcal P_d$ and has norm tending to $m_d$. The theorem gives $g_j\to f_*$ in $L^1$. Strong continuity of dilation there, first for compactly supported continuous functions and then by density, gives the same conclusion for $f_j$. All the Fourier supports eventually lie in $2B$, so the derivative conclusion also persists. A fixed invertible linear change gives the analogous result for ellipsoids. This argument supplies no rate and uses convexity at exponent one.
