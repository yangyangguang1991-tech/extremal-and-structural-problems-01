# Attainment and strict bounds for Onofri stability on real and CR spheres

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A281

The best global stability ratio in the Onofri energy distance is attained away from the extremal family. We give two strict bounds and prove that the gap between squared energy distance and deficit grows at most logarithmically, with a matching example in order.

## The two energy spaces

In both models $\sigma$ denotes uniform probability and $Q$ is a quadratic form vanishing on constants. Its polarization is written $Q(F,G)$.

**Real sphere.** On $S^{d-1}$, $d\ge3$, take real $F\in H^{(d-1)/2}$ and $Q(F)=\langle F,PF\rangle/[2(d-1)!]$, where the degree-$k$ multiplier of $P$ for $k\ge1$ is $\Gamma(k+d-1)/\Gamma(k)$.

**CR sphere.** On $S^{2d-1}\subset\mathbb C^d$, $d\ge2$, use real CR pluriharmonic functions of finite energy. These are real sums of constants and pure holomorphic and antiholomorphic homogeneous components with $Q(F)=\langle F,A'F\rangle/(2d!)<\infty$, where $A'$ on either pure degree $k\ge1$ has multiplier $\Gamma(k+d)/\Gamma(k)$.

The Jacobians of the respective automorphisms are parametrized by the open unit ball. In the real and CR cases, respectively, they are

$$
 J_z(x)=\left(\frac{\sqrt{1-|z|^2}}{1-z\cdot x}\right)^{d-1},\qquad
 J_z(x)=\left(\frac{1-|z|^2}{|1-\langle x,z\rangle|^2}\right)^d ,
$$

where $\langle x,z\rangle=x\cdot\bar z$ in complex coordinates.

Write $\mathcal M=\{c+\log J_z\}$, $L(F)=\log\int e^{F-\bar F}$ with $\bar F=\int F$, and set

$$
 D(F)=Q(F)-L(F),\qquad R(F)=\inf_{h\in\mathcal M}Q(F-h),\qquad
 \gamma=\inf_{F\notin\mathcal M}D(F)/R(F).
$$

**Theorem.** Every minimizing sequence has a strongly convergent subsequence in energy after automorphisms and addition of constants. The infimum is attained outside $\mathcal M$. With $b=3/(d(d+5))$, $T=4(d-1)/(d^2(d+1)^2(d+5))$, we have

$$
 \begin{aligned}
 \tfrac12<\gamma&<1-\tfrac1d-\frac{2(d-2)}{3d^2(d+4)}&&\text{on the real sphere},\\
 \tfrac12<\gamma&<1-\tfrac1{d+1}-\frac{d T}{20(1+b^2/2)}&&\text{on the CR sphere}.
 \end{aligned}
$$

Moreover $D/R\to1$ uniformly as $R\to\infty$ in each fixed dimension. The order $\log R/R$ in this convergence cannot be improved.

## Literature and normalization

The sharp centered exponential input in dimension two is due to [Gui and Moradifam, Theorem 1.2](https://arxiv.org/pdf/1605.06481#page=5), in the normalization of [Carlen, equation (52)](https://arxiv.org/pdf/2312.00614#page=14). In higher real dimensions use [Gui, Li, Wei and Ye, Theorem 1.2](https://arxiv.org/pdf/2608.13497#page=4). For the CR case use [Chen and Lu, Theorems C and 1.1](https://arxiv.org/pdf/2610.29877#page=4) and [their automorphism formulas](https://arxiv.org/pdf/2610.29877#page=8), with their $n=d-1$. For the CR inequality see also [Li and Sun, Corollary 1.2](https://arxiv.org/pdf/2610.31092#page=4), which permits omission of degree one from the energy. These results give

$$
 L(F):=\log\int e^{F-\bar F}\le Q(F)/2\quad
 \text{if }\int x e^F=0,\qquad \bar F=\int F .
$$

Equality requires a constant. The unrestricted bound is $L(F)\le Q(F)$, with equality on constants plus the log Jacobians.

[Chen and Lu, Theorem 1.3 and Section 6](https://arxiv.org/pdf/2610.29877#page=27) already give the CR inequality with coefficient $1/2$ and its equality classification. The abstract of version 1 describes the stability constant as best. In [equation (6.5)](https://arxiv.org/pdf/2610.29877v1#page=28) the last inequality replaces the energy of a centered representative by the infimum over the extremal family. Sharpness of the centered inequality alone gives no reverse comparison for a sequence approaching its best coefficient. The strict lower bound proved here for the optimized ratio addresses this distinction. Here the denominator minimizes over the entire extremal family. Strictness at each nonextremal point alone would not give a strict inequality for the infimum. [Chen, Lu and Tang, Theorem 1.5](https://arxiv.org/pdf/2210.06727#page=9) use an $L^2$ distance after an exponential change of variables. Their nonexistence result for that distance does not address $R$ here.

## Geometry and the dual kernel

Use the following distances, volume exponents and mean-zero kernels, respectively,

$$
 \begin{array}{c|c|c|c}
 &\rho(x,y)&N&K(x,y)\\ \hline
 \mathrm{real}&|x-y|&d-1&\tfrac{d-1}2(M-\log(1-x\cdot y))\\
 \mathrm{CR}&|1-\langle x,y\rangle|^{1/2}&2d&-d\log|1-\langle x,y\rangle|
 \end{array}
$$

Here $M=\int\log(1-x\cdot y)\,d\sigma(y)$. Both kernels are $-N\log\rho$ plus a constant. In the CR triangle inequality expand about an intermediate point $p$ and bound the mixed term by $|x-p||y-p|\le2\rho(x,p)\rho(y,p)$. In both cases $\sigma(B_\rho(x,r))\asymp r^N$ for $0<r\le1$, with constants depending on the dimension. In the CR case take $x$ at the first coordinate pole and write $y=(e^{i\theta}\sqrt{1-|w|^2},w)$. The small ball is sandwiched between boxes $|\theta|<c r^2$, $|w|<c r$ with two choices of $c$, and the smooth volume density is comparable to one there.

In real degree $k\ge1$ the eigenvalue of $K$ is $n!\Gamma(k)/(2\Gamma(k+n))$, $n=d-1$. Indeed the normalized zonal harmonic $Z_k(1)=1$ satisfies

$$
 \frac{\mathbb E[(1-t)^{-s}Z_k(t)]}{\mathbb E[(1-t)^{-s}]}
 =\frac{(s)_k}{(n-s)_k}
$$

for a uniform coordinate $t$, $s$ near zero and rising factorials. This follows by inserting Jacobi's Rodrigues formula for $(1-t^2)^{(n-2)/2}Z_k$, proportional to the $k$th derivative of $(1-t^2)^{k+(n-2)/2}$ with factor $(-1)^k/[2^k(n/2)_k]$, integrating by parts and using the beta integral. Differentiate at zero and apply the addition formula.

In the CR case the eigenvalue is $d!\Gamma(k)/(2\Gamma(k+d))$ on both pure components and zero elsewhere. The holomorphic projection kernel is $\binom{k+d-1}k\langle x,y\rangle^k$ by orthogonality and $\int |x^\alpha|^2=\alpha!(d-1)!/(|\alpha|+d-1)!$, obtained by polar integration of independent complex Gaussians. Multiplying by the asserted eigenvalue and adding the conjugate gives the logarithm series. Abel factors tending to one justify summation, since squared multipliers times multiplicities are summable and the Abel limit is pointwise correct off the diagonal.

In particular $\mathcal K(g)=\langle g,Kg\rangle$ is nonnegative and for mean-zero $g\in L^2$,

$$
 |\langle F,g\rangle|^2\le4 Q(F)\mathcal K(g).
$$

This follows componentwise by Cauchy, and any components in the kernel of $K$ other than constants are orthogonal to $F$.

## Nearest Jacobians

Set $h_z=\log J_z$, $H_z=-\bar h_z$. Differentiate equality in the unrestricted inequality in the direction $F$. This gives

$$
 2Q(h_z,F)=\int F(J_z-1),\qquad Q(h_z)=H_z=\int h_z J_z .
$$

The derivative follows first for smooth directions and then by approximation at fixed $z$. As $|z|\uparrow1$, $H_z\to\infty$. In the real case $\int\log(1-z\cdot x)$ is bounded by symmetry and integrability at the pole. In the CR case $\int\log|1-\langle x,z\rangle|=0$ by the power series. Thus the triangle inequality and interior continuity give a nearest point in the energy seminorm.

Under $F^\tau=F\circ\tau+\log J_\tau$, both $D$ and $R$ are invariant. Indeed composition is an isometry for $Q$ modulo constants. This can also be seen from the dual kernel above. The two-point transformation of its logarithm adds a sum of one-variable terms, hence preserves $\mathcal K$ on zero-mass densities under pushforward. The spectral inequality above gives the exact dual norm. Indeed, for the reverse bound test against the finite harmonic sums with coefficients equal to those of $F$ multiplied by the corresponding energy multipliers, and let the cutoff tend to infinity. Taking the dual norm gives the composition isometry. CR automorphisms preserve pluriharmonicity and the isometry extends by completion. For the deficit, the polar identity above and change of variables give the assertion directly. The Jacobian chain rule gives invariance of the family. Centering $e^{F^\tau}$ by an automorphism then gives $D(F)>R(F)/2$ off the family since $Q(F^\tau)=Q(F-\log J_{\tau^{-1}})\ge R(F)$. For centering use the ball maps in the cited formulas, composing with the antipodal map when necessary to fix the sign of the limiting pole. As the parameter approaches a boundary point the maps sending that parameter to zero collapse almost every point to the opposite pole. The negative barycenter extends as the identity on the closed ball boundary and must take the value zero.

By sending a nearest member to a constant and adjusting the mean, we may impose

$$
 \bar F=0,\qquad Q(F)=R(F)=E,\qquad
 \int F J_z\le H_z\quad(|z|<1).
$$

The inequalities characterize this normalization by the polar identity. Differentiating at $z=0$ shows the degree-one component is zero.

## The centered CR example in the distance quotient

The sharpness example of [Chen and Lu, equation (5.1)](https://arxiv.org/pdf/2610.29877v1#page=26), is $U_r(x)=-2d\log|1-r^2x_1^2|$ for $0<r<1$. It has zero mean by holomorphic expansion. The pure holomorphic coefficient at degree $2j$ is $dr^{2j}/j$, and the monomial with its conjugate has energy $2j/d$ per squared coefficient. Hence

$$
Q(U_r)=-2d\log(1-r^4),\qquad L(U_r)=-d\log(1-r^2)+O(1)\quad(r\uparrow1).
$$

For the second estimate factor the denominator on $\operatorname{Re}x_1\ge0$, where $1\le|1+rx_1|\le2$. The integral of $|1-rx_1|^{-2d}$ on the whole sphere is $(1-r^2)^{-d}$ by the Jacobian formula, and its integral on the opposite hemisphere is at most one. Reflection covers both hemispheres for $e^{U_r}$.

By the holomorphic mean-value formula after a ball automorphism, $\int U_r J_z=U_r(z)$. For fixed $s=|z|^2$ this is largest on the real first axis. Since $H_z=-d\log(1-s)$, the polar identity gives

$$
Q(U_r)-R(U_r)=d\log\max_{0\le s<1}\frac{1-s}{(1-r^2s)^2}.
$$

For $r^2>1/2$ the derivative changes sign from positive to negative at $s=2-r^{-2}$ and the maximum equals $1/[4r^2(1-r^2)]$. Thus $R(U_r)=-d\log(1-r^2)+O(1)$. The centered quotient $D(U_r)/Q(U_r)$ tends to $1/2$, whereas $D(U_r)/R(U_r)$ tends to one.

## A logarithmic bound at large distance

Here is a distribution-function proof using averages with exactly the weights from the nearest-point constraint. For $0<r\le1$ put $t=1-r^2$ and

$$
 A_r F(x)=\int F(y)J_{t x}(y)\,d\sigma(y).
$$

The operator is a self-adjoint Markov contraction on $L^2$ by symmetry. It preserves each real harmonic degree by zonality. In the CR case it acts on pure degree $k$ by $t^k$, by the holomorphic mean-value formula after composition with a ball automorphism sending zero to $t x$. Self-adjointness then preserves the orthogonal complement too. Thus $A_r$ commutes with $K$ and

$$
 \mathcal K((I-A_r)g)\le2\langle g,(I-A_r)K g\rangle.
$$

Indeed $(1-a)^2\le2(1-a)$ on $[-1,1]$. The kernel of $(I-A_r)K$ has the pointwise upper bound

$$
 [(I-A_r)K]\,(x,y)\le C\log(1+C r^2/\rho(x,y)^2)\le C' r/\rho(x,y).
$$

For the real case write $M(t)=\int\log(1-t x\cdot y)\,d\sigma(y)$. The averaged kernel is $n[M(t)-\log(1-t x\cdot y)]/2$, $n=d-1$. This follows from $KJ_{t x}=(h_{t x}-\bar h_{t x})/2$ by the polar and spectral identities. Now $M(1)\le M(t)$ by symmetry and concavity, and $1-t x\cdot y\le1-x\cdot y+r^2$. In the CR case the averaged kernel is $-d\log|1-t\langle x,y\rangle|$ by the same identities, and the triangle inequality gives the bound.

By the nearest-point normalization $A_r F\le N\log(1/r)+C_0$, using the explicit $H_z$. For $s\ge1+C_0$ choose $r=\exp(-(s-1-C_0)/N)$, and let $U=\{F>s\}$ have mass $p>0$. Then

$$
 \begin{aligned}
 p^2&\le|\langle F,(I-A_r)1_U\rangle|^2
 \le8 E\langle1_U,(I-A_r)K1_U\rangle\\
 &\le C E r p^{2-1/N}.
 \end{aligned}
$$

In the last step, $\int_U\rho(x,y)^{-1}\,d\sigma(y)\le C p^{1-1/N}$ by splitting at $p^{1/N}$ and summing dyadic annuli inside, since $N>1$. Therefore $\sigma\{F>s\}\le C E^N e^{-s}$. For $E\ge1$ integrate this tail against $e^s$ up to $4E+1+C_0$. Beyond this cutoff use $\int e^{2F}\le e^{4E}$ from unrestricted Onofri. This proves

$$
 0\le L(F)\le(N+1)\log(1+E)+C,\qquad
 0\le R(F)-D(F)\le(N+1)\log(1+R(F))+C .
$$

The second statement is invariant under the normalization. The argument controls the whole high-frequency tail without a differentiability assumption on $F$.

## The order cannot be reduced

Fix a pole $e$ and set $t=1-r^2$ with $r\downarrow0$. Take the mean-zero function

$$
 F_r=\tfrac12(h_{te}+h_{-te})+H_{te}.
$$

Near either pole, writing $u$ for $\rho$-distance to it, the formulas give $F_r=N\log(1/(r+u))+O(1)$ uniformly. In the real case $1-t e\cdot x=r^2+t u^2/2$. In the CR case $|1-t\langle x,e\rangle|\asymp r^2+u^2$ by nonnegative real part of $1-\langle x,e\rangle$. The opposite denominator stays bounded above and below. Away from both poles $F_r=O(1)$. Hence $\int e^{F_r}\asymp\log(1/r)$, by summing shells between $r$ and a fixed radius. For the lower bound take a fixed shell ratio large enough that the inner ball costs at most half the lower volume bound of the outer one.

Also $Q(F_r)=H_{te}/2+O(1)\asymp\log(1/r)$. Indeed $2Q(h_{te},h_{-te})=\int(h_{te}+H_{te})J_{-te}$ is bounded by pole separation and uniform integrability of the logarithm against uniform measure off the opposite cap. For every $w$ in the open ball, $\sup J_w\le C\exp H_w$ by the explicit formulas. The pointwise pole estimate gives $\sigma\{F_r>s\}\le C e^{-s}$ for $s\ge0$ uniformly in $r$. Consequently

$$
 \int F_r J_w\le\int_0^\infty\min(1,C e^{H_w-s})\,ds\le H_w+C'.
$$

By the polar identity $Q(F_r)-C'\le R(F_r)\le Q(F_r)$. Thus $R(F_r)-D(F_r)=\log R(F_r)+O(1)$, proving the claimed sharp order without assuming a constant is a nearest point for this family.

## Local limit and strict tests

In the nearest-point normalization and as $E\downarrow0$,

$$
 L(F)=\tfrac12\|F\|_2^2+O(E^{3/2}),\qquad
 \limsup L(F)/E\le
 \begin{cases}1/d&\mathrm{real},\\1/(d+1)&\mathrm{CR}.\end{cases}
$$

The Taylor remainder follows uniformly from the unrestricted inequality applied to $\pm 2F/\sqrt E$. Use the degree-two eigenvalue since degree one vanishes. We next give functions satisfying the full nearest-point inequalities and strictly improving on the local ratio.

**Real sphere.** Take $\Phi=d x_1^2-1$, $t=1/d$ and $F=t\Phi$. Put $S=-\tfrac12\log(1-|z|^2)$ and $A=-\int\log(1-z\cdot x)$. The even terms of the series and $\int x_1^{2j}\le1/d$ for $j\ge1$ give $A\le S/d$. Thus $H_z=(d-1)(S-A)$ and, since $\Phi$ is orthogonal to constants and linears,

$$
 \left|\int\Phi h_z\right|
 \le\|\Phi\|_\infty(d-1)\int[-\log(1-z\cdot x)-z\cdot x]
 \le\|\Phi\|_\infty H_z/(d-1).
$$

Now $J_z-1-h_z\ge0$ with integral $H_z$, so $|\int\Phi J_z|\le d H_z$, proving the required condition. Uniform coordinate moments $\int x_1^{2k}=(1/2)_k/(d/2)_k$ give

$$
 U=\tfrac12\int\Phi^2=\frac{d-1}{d+2},\qquad
 V=\tfrac16\int\Phi^3=\frac{4(d-1)(d-2)}{3(d+2)(d+4)},\quad Q(F)=d U t^2 .
$$

The cubic Taylor polynomial minorizes the exponential on the entire line. Using $\log(1+s)\ge s-s^2/2$ for $s\ge0$ gives

$$
 L(F)\ge Ut^2+Vt^3-\tfrac12(Ut^2+Vt^3)^2>Ut^2+\tfrac12 Vt^3,
$$

where the last comparison is $(U+V/d)^2<dV$.

**CR sphere.** Write $\zeta=x_1\in\mathbb C$ and take $F=2\operatorname{Re}(t\zeta^2+b t^2\zeta^4)$, $t=1/2$, $b=3/(d(d+5))$. The mean-value formula after a ball automorphism gives $\int F J_z=F(z)\le2(t+b t^2)|z|^2\le d|z|^2\le H_z$. With $M_k=\int|\zeta|^{2k}=k!(d-1)!/(k+d-1)!$ we get $Q(F)=(2t^2+4b^2t^4)/d$. Retain degrees zero, two and four in the squared holomorphic norm of $\exp(t\zeta^2+b t^2\zeta^4)$ to obtain

$$
 \int e^F\ge1+M_2t^2+W t^4,\qquad W=M_4(1/2+b)^2 .
$$

Since $T=W-M_2^2/2-2M_2 b^2=4(d-1)/(d^2(d+1)^2(d+5))$, the same logarithmic estimate gives

$$
 L(F)\ge\frac{Q(F)}{d+1}+t^4(T-M_2 W/4-W^2/32)
 >\frac{Q(F)}{d+1}+\tfrac25 Tt^4 .
$$

Here $M_2 W/4+W^2/32<3T/5$. These two tests give the strict upper bounds in the theorem. In both cases smaller $t>0$ retain the nearest-point property and approach the respective local limits.

**Integer checks.** In the code directory run **node 155F-verify.cjs**. After clearing positive denominators the two strict numerical comparisons amount to positivity of

$$
 \begin{aligned}
 &12d^3(d+2)(d+4)(d-2)-(d-1)(3d(d+4)+4(d-2))^2,\\
 &96(d-1)d^4Y^3-120d^2 X Y^2-45 X^2,
 \qquad X=(d+2)(d+3),\quad Y=d+5.
 \end{aligned}
$$

Substitute $d=3+x$ and $d=2+x$ respectively. All coefficients are nonnegative with constant terms 2362 and 38448. The program checks these polynomials only. For a second check run **python -B local-tests.py** from the article directory. It starts from the two moment comparisons, computes exact forward differences and converts the resulting binomial expansions to ordinary powers.

## Compactness of minimizing sequences

Normalize a minimizing sequence at nearest points. The large-distance bound, small-energy limit and strict tests allow passage to a subsequence with $E_j\to E_*\in(0,\infty)$. Take a weak limit $F$ in the mean-zero energy Hilbert space. Since the positive multipliers in $Q$ diverge with degree, we have strong $L^2$ convergence and, along a further subsequence, almost everywhere convergence. The unrestricted inequality bounds $e^{F_j}$ in $L^2$, whence $L(F_j)\to L(F)=(1-\gamma)E_*>0$.

For each fixed $z$ the nearest-point inequalities pass to the limit, giving $R(F)=Q(F)>0$. Lower semicontinuity gives

$$
 \gamma\le1-L(F)/Q(F)\le1-L(F)/E_*=\gamma .
$$

Thus $Q(F)=E_*$ and convergence is strong. The pointwise strict lower bound at this nontrivial minimizer gives $\gamma>1/2$. This argument leaves the exact value of $\gamma$ and the symmetry and uniqueness of its minimizers undetermined.
