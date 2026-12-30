# Improving the optimal one-pole bound by using all boundary poles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A267

In boundary dimensions $n\ge4$, the variational threshold from one boundary pole cannot be approached under a centered average flux bound. In particular the geometric inequalities at all poles imply a strict improvement by a positive amount depending only on the dimension. The estimate below is explicit but need not affect short decimal approximations.

## Geometric origin

Let $B$ be the closed unit ball in dimension $m=n+1\ge4$ with smooth metric $g=e^{2u}\delta$. Write $S^n=\partial B$, $A_0=|S^n|$, $d\sigma=dS/A_0$, $f=u|_{S^n}$, $h=e^f$, $r=|\partial B|_g/A_0=\int h^n\,d\sigma$, $a=r^{1/n}$. We assume $\operatorname{Ric}_g\ge0$ and $\kappa=H_g/n\ge1$, with $H_g$ the sum of outward principal curvatures. The boundary is umbilic with principal curvature $\kappa=e^{-f}(1+\partial_\nu u)$ for the Euclidean outward normal $\nu$. Thus this is the conformal ball case of [Wang, Conjecture 2](https://arxiv.org/pdf/1908.03069#page=5), with target $r\le1$.

## The flux at a boundary pole

For $\zeta\in S^n$ put $v=u+\log|x-\zeta|^2$ and $Z_\zeta=\nabla_{S^n}\log|x-\zeta|^2$. The metric $k=|x-\zeta|^{-4}\delta$ is flat by inversion and $g=e^{2v}k$. Its conformal Ricci formula is

$$
 \operatorname{Ric}_g=-(m-2)(\nabla_k^2v-dv\otimes dv)
 -(\Delta_k v+(m-2)|dv|_k^2)k .
$$

Evaluating on $\nabla_k v$ cancels the fourth powers. Multiplication by $|dv|_k^{m-4}$ and the volume density of $k$ gives the Euclidean divergence identity

$$
 -\operatorname{div}(|\nabla v|^{m-2}\nabla v)
 =|\nabla v|^{m-4}\operatorname{Ric}_g(\nabla v,\nabla v).
$$

Indeed both density factors cancel the same total conformal weight. The value at a zero gradient is zero. See [Ma and Qing](https://arxiv.org/abs/1810.10561) for the connection with superharmonicity at the dimension exponent.

Excise $|x-\zeta|<\varepsilon$. The inward-facing spherical cut has area $\varepsilon^{m-1}(A_0/2+o(1))$ and flux density $-(2/\varepsilon)^{m-1}+O(\varepsilon^{2-m})$. On the original sphere $\partial_\nu v=\kappa h$ and the tangential gradient is $\nabla_{S^n} f+Z_\zeta$. The remaining boundary density and the volume integrand are $O(|x-\zeta|^{2-m})$, integrable in their respective dimensions. Thus

$$
 \begin{aligned}
 2^{n-1} A_0={}&\int_B|\nabla v|^{n-3}\operatorname{Ric}_g(\nabla v,\nabla v)\,dx\\
 &+\int_{S^n}\kappa h
 (\kappa^2h^2+|\nabla_{S^n} f+Z_\zeta|^2)^{(n-1)/2}dS .
 \end{aligned}
$$

In particular, writing $\nabla$ for the round gradient in boundary integrals,

$$
 E_\zeta(h):=\int h\big(h^2+|\nabla f+Z_\zeta|^2\big)^{(n-1)/2}d\sigma
 \le 2^{n-1}.
$$

Send $\zeta$ to infinity by stereographic projection, using the spherical length factor $b(y)=2/(1+|y|^2)$ in plane coordinates $y\in\mathbb R^n$. Then $|x-\zeta|^2=2b(y)$. Define $w(y)=1/(b(y)h(x(y)))$. We have $w^{-n}dy=h^n dS$ and $|\nabla_y w|=h^{-1}|\nabla f+Z_\zeta|$. Thus

$$
 M(w)=\frac1{A_0}\int_{\mathbb R^n}w^{-n}=r,\qquad
 E(w)=\frac1{A_0}\int_{\mathbb R^n}w^{-n}F(\nabla w)=E_\zeta(h),
 \qquad F(s)=(1+|s|^2)^{(n-1)/2}.
$$

All plane integrals use Lebesgue measure. Here $w$ has a positive quadratic leading term with $O(|y|)$ remainder and gradient $O(|y|)$ at infinity.

## Optimizing at one pole

Let $L=F^*$ be the Legendre transform. For $c>1$ set

$$
 W_c(y)=c+L(y),\qquad
 B(c)=A_0^{-1}\int_{\mathbb R^n} W_c^{-n},\qquad
 D(c)=A_0^{-1}\int_{\mathbb R^n} W_c^{1-n}.
$$

With $|y|=(n-1)s(1+s^2)^{(n-3)/2}$, $s\ge0$, differentiation gives

$$
 L(y)=(1+s^2)^{(n-3)/2}((n-2)s^2-1).
$$

Thus $W_c$ is smooth, strictly positive and convex, of growth order $q=(n-1)/(n-2)>n/(n-1)$. Both integrals converge. The function $B$ is continuous and strictly decreasing from infinity to zero. Near zero $W_c$ is comparable to $c-1+|y|^2$ as $c\downarrow1$, and the other limit follows by domination. Define $B(c_r)=r$. The sharp variational formula is

$$
 E(w)\ge P(r)=c_r r+D(c_r)/(n-1)\quad\text{if }M(w)=r.
$$

For smooth positive $w$ of finite mass and energy this is [Bolley, Cordero-Erausquin, Fujita, Gentil and Guillin, Theorem 1](https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/CBFGG-3.pdf#page=2). For related mass transport techniques see [Cordero-Erausquin, Nazaret and Villani](https://www.math.toronto.edu/mccann/assignments/477/CorderoNazaretVillani04.pdf#page=1). To see the normalization, replace both $w(y)$ and $W_{c_r}(y)$ by their values at $\lambda y$ with $\lambda=(rA_0)^{1/n}$. Both negative $n$th powers integrate to one. The Legendre transform of the scaled comparison function is $F(\cdot/\lambda)-c_r$. The required gradient exponent is $q/(q-1)=n-1$, covered by finite energy. The cited theorem gives $E-c_r r\ge D(c_r)/(n-1)$ after the common scaling cancels.

Equality holds for $W=W_{c_r}$ by convexity. Directly, $F(\nabla W)=y\cdot\nabla W-W+c_r$ and integration by parts on $W^{1-n}$ gives the stated value, the error at infinity being $O(R^{n-q(n-1)})=o(1)$. Differentiation under the integral on compact $c$ intervals in $(1,\infty)$ gives $D'=-(n-1)B$ and $B'<0$. Hence

$$
 P'(r)=c_r>1,\qquad P''(r)=1/B'(c_r)<0.
$$

Also $P(0+)=0$ since $D(c)\to0$ and $cB(c)\le cD(c)/(c-1)$. Consequently there is a unique $r_n$ with $P(r_n)=2^{n-1}$, and each qualifying ball has $r\le r_n$. For $n=3$, $W_c=c-1+|y|^2/4$ and $B(2)=1$, $D(2)=4$, so $r_3=1$.

For $n>3$ the threshold is strictly above one. Take $w_0=(1+|y|^2)/2$. Its mass is one and its energy $2^{n-1}$ by the Euclidean equality. Vary $w_0$ to $w_0 e^{t\phi}$ with $\phi$ smooth and compactly supported. For $d\mu=w_0^{-n}dy/A_0$, integration by parts gives

$$
 \begin{aligned}
 M'(0)&=-n\int\phi\,d\mu,\qquad E'(0)=\int K\phi\,d\mu,\\
 K&=-n(F(y)-y\cdot\nabla F(y))-w_0\Delta F(y)\\
 &=\tfrac12(1+|y|^2)^{(n-3)/2}
 \big[(n-3)|y|^2-n(n+1)\big].
 \end{aligned}
$$

Since $K$ varies, subtract two disjoint bumps of equal $\mu$ integral near different values to get zero mass derivative and negative energy derivative. A second compactly supported variation of nonzero mass derivative restores exact mass by the implicit function theorem, with correction of order $t^2$. Thus $P(1)<2^{n-1}$.

## Centering the area measure

For $|y|<1$ let

$$
 T_y(x)=\frac{(1+2y\cdot x+|x|^2)y+(1-|y|^2)x}
 {1+2y\cdot x+|y|^2|x|^2}.
$$

Direct substitution and differentiation give $T_y^{-1}=T_{-y}$ and length scale $(1-|y|^2)/(1+2y\cdot x+|y|^2|x|^2)$. These maps preserve the ball. As $y\to z\in S^n$, $T_y(x)\to z$ except at $x=-z$.

The map $y\mapsto r^{-1}\int T_y(x)h(x)^n\,d\sigma(x)$ extends continuously to the identity on the sphere by dominated convergence. By the no-retraction theorem it has a zero. Pull back by the inverse of the corresponding $T_y$ to obtain $\int xh^n\,d\sigma=0$. This changes neither area nor geometric assumptions.

For arbitrary positive smooth $h$ on the sphere the same pullback rule is $h\mapsto b_T(h\circ T)$, where $b_T$ is the length scale. The identity $|T(x)-T(\zeta)|^2=b_T(x)b_T(\zeta)|x-\zeta|^2$ follows by substitution. Logarithmic differentiation in $x$ and change of variables show $E_\zeta(b_T(h\circ T))=E_{T(\zeta)}(h)$. Thus an upper bound at every pole is preserved in the centering step. A single average need not be invariant.

## A theorem with only one average

Assume $n\ge4$, $p=n-1$, $Y=2^p$, $C=|S^{n-1}|/|S^n|$. Suppose the following hold **in the same coordinates** for a smooth positive $h$, without any interior assumptions,

$$
 \int xh^n\,d\sigma=0,\qquad
 \int E_\zeta(h)\,d\sigma(\zeta)\le Y .
$$

**Theorem.** There is $\varepsilon_n>0$ such that $r=\int h^n d\sigma\le r_n-\varepsilon_n$. The proof gives constants in terms of the one-variable integrals defining $P$. The geometric case follows from the preceding sections. For the size of the uncorrected threshold see [companion note PC-ESP-01-A266](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A266/paper.md).

Write $M=\int h\,d\sigma$. For a nonnegative multiplier $\phi$ we use the identity

$$
 E_\zeta(h\phi^p)=\int h\left|
 (h\phi^n,\ \phi(\nabla f+Z_\zeta)+p\nabla\phi)\right|^p d\sigma ,
$$

where the first component is orthogonal to the tangent space. For Lipschitz $\phi$ this defines the energy at zeros as well. The lower bound $P(\int h^n\phi^{np}d\sigma)$ follows by positive smooth approximation with uniformly bounded gradients, almost everywhere convergence of gradients and uniform convergence. Such approximations follow by mollification in charts and a partition of unity, adding a positive constant tending to zero. Domination uses integrability of $|Z_\zeta|^p$.

## Changing the factor near each pole

For $0<d_0\le1/(4\sqrt n)$ write $d=|x-\zeta|$. Take $\phi=(d/d_0)^{-1/(2p)}$ inside $d<d_0$, and one outside. The mass increases, so the new energy is at least $P(r)$ at each pole. Indeed truncate $\phi$ from above first. The mass singularity is $O(d^{-n/2})$ and $p\nabla\phi=-(\phi/4)Z_\zeta$ in the untruncated cap. The most singular energy term is $O(d^{-p-1/2})$, integrable as $p=n-1$. The truncations have the same dominating bounds, so the lower estimate passes to the limit.

Conditioned on $x$ and $d$, the direction of $Z_\zeta$ is symmetric. With $U=(h,\nabla f)$ the old conditional mean of the vector norm to power $p$ is at least $|U|^p$ and at least $|Z_\zeta|^p$, by convexity and evenness. In particular $\int h|U|^p\,d\sigma\le Y$. For fixed $x$ the radial probability density of the pole is $C d^{n-1}(1-d^2/4)^{(n-2)/2}$ and $|Z_\zeta|=2(1-d^2/4)^{1/2}/d$. Thus the old energy averaged over poles and restricted to the cap is at least

$$
 CYM\int_0^{d_0}(1-d^2/4)^{(2n-3)/2}\,dd
 \ge \tfrac{63}{64} CY M d_0 ,
$$

where $d_0^2/4\le1/(64n)$. In the cap the new vector is the sum of $(0,3\phi Z_\zeta/4)$ and $(h\phi^n,\phi\nabla f)$. Use Minkowski on the joint space with measure $h(x)d\sigma(x)d\sigma(\zeta)$ restricted to this cap. The first summand has power integral at most $(3/4)^p 2CYM d_0$ since $\int_0^{d_0}(d/d_0)^{-1/2}dd=2d_0$. The second has power integral at most $2CYd_0^n/n$ using $\phi^n|U|$ and the mass singularity. Outside the cap there is no change. Subtracting the averaged energies gives

$$
 Y-P(r)\ge CY M d_0\left[\frac{63}{64}-
 \left(\frac34\,2^{1/p}+\left(\frac{2d_0^p}{nM}\right)^{1/p}\right)^p\right].
$$

The bound used here is only on the old average. The comparison on the deformed side uses a universal variational lower bound.

## Splitting concentrated area

Set $G(r)=2P(r/2)-P(r)>0$ by strict concavity. For uniform $\theta\in S^n$ and $0<b<1$ use the two cutoffs $\phi_\pm=\min(1,(\pm x\cdot\theta)_+/b)$ and masses $r_\pm=\int h^n\phi_\pm^{np}d\sigma$. Their positive sets are disjoint and the gradients are bounded by $1/b$ in the band $|x\cdot\theta|<b$, vanishing elsewhere almost everywhere. This band has probability at most $2Cb$ for fixed $x$, by the density of $x\cdot\theta$.

Minkowski applied jointly over the two copies, $x,\theta$ and an independent uniform $\zeta$ gives

$$
 \big(\mathbb E_\theta [P(r_+)+P(r_-)]\big)^{1/p}
 \le 2+\frac p b(2Cb M)^{1/p}.
$$

Indeed the components with no cutoff derivative have combined power integral at most the original average $Y$, as $0\le\phi_\pm^n\le\phi_\pm\le1$ and the supports have disjoint interiors. Averaging the gradient terms before taking the norm gives the band factor $2Cb$.

Let $t$ be the mass of $x\cdot\theta>0$ for density $h^n$. Interpolation at $0,r/2,r$ gives the lower bound $\ell(s)=(P(r)s+G(r)\min(s,r-s))/r$ for $P(s)$. Its slopes are nonnegative and at most $2P(r/2)/r$. Therefore

$$
 P(r_+)+P(r_-)\ge P(r)+\frac{2G(r)}r\min(t,r-t)
 -\frac{2P(r/2)}r(r-r_+-r_-).
$$

The mean lost mass is at most $2Cbr$. For independent $X,X'$ of law $h^n d\sigma/r$, the probability a uniform hyperplane separates the pair is their angle $\alpha$ divided by $\pi$, by rotation in their span. For $0\le\alpha\le\pi$ one has $1-\cos\alpha\le3\alpha/4$. The only possible interior maximum of $1-\cos\alpha-3\alpha/4$ is at $\pi-\arcsin(3/4)$. It is negative there since $\arcsin(3/4)<0.86$ by the cubic sine bound, $\pi>3.14$ and $\sqrt7<2.65$. At both endpoints the expression is nonpositive. Using the zero first moment gives

$$
 \frac{2\mathbb E_\theta[t(r-t)]}{r^2}
 =\frac{\mathbb E\alpha}{\pi}
 \ge\frac{4(1-|\mathbb E X|^2)}{3\pi}=\frac4{3\pi}.
$$

Since $\min(t,r-t)\ge t(r-t)/r$, we have proved

$$
 P(r)+\frac{4G(r)}{3\pi}-4CbP(r/2)
 \le\left(2+\frac p b(2Cb M)^{1/p}\right)^p.
$$

## A dimension-dependent gap

Take $r\ge1$. Since $G'(r)=P'(r/2)-P'(r)>0$, set

$$
 \begin{aligned}
 g_0&=\frac{G(1)}{3\pi},\qquad
 b=\min\left(\tfrac12,\frac{g_0}{2CY}\right),\\
 M_*&=\frac1{2Cb}\left[\frac b p\big((Y+g_0)^{1/p}-2\big)\right]^p,\\
 \lambda&=(15/16)^{1/p}-\tfrac34\,2^{1/p},\\
 d_0&=\min\left(\frac1{4\sqrt n},\lambda(nM_*/2)^{1/p}\right),\\
 e_*&=\min\left(g_0,\frac{3CYM_*d_0}{64}\right).
 \end{aligned}
$$

Here $\lambda>0$ because $2(3/4)^p\le27/32<15/16$. If $Y-P(r)<g_0$, then $P(r/2)\le Y$ and the splitting inequality gives $M\ge M_*$. The cap inequality now has bracket at least $63/64-15/16=3/64$. In either case $Y-P(r)\ge e_*>0$. As $P'$ decreases, $e_*\le P(r_n)-P(r)\le P'(1)(r_n-r)$. Thus

$$
 \varepsilon_n=\min\{r_n-1,e_*/P'(1)\}>0
$$

works also for $r<1$. The proof requires no numerical optimization. It excludes approach to the one-pole supremum but gives no general exclusion of all $r>1$.
