# Boundary fluxes and higher-order Sobolev area bounds for conformal balls

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A265

A family of weighted flux identities bounds moments of the boundary conformal factor. We obtain area estimates from several sharp Sobolev inequalities and use the quartic flux to control a higher boundary norm by one in every spherical conformal chart.

## Setting and bounds

Let $B$ be the closed unit ball in dimension $m=n+1\ge4$ with smooth metric $g=e^{2u}\delta$. Write $S^n=\partial B$, $A_0=|S^n|$, $d\sigma=dS/A_0$, $f=u|_{S^n}$, $h=e^f$, $r=|\partial B|_g/A_0=\int h^n\,d\sigma$, $a=r^{1/n}$. We assume $\operatorname{Ric}_g\ge0$ and $\kappa=H_g/n\ge1$, with $H_g$ the sum of outward principal curvatures. The boundary is umbilic with principal curvature $\kappa=e^{-f}(1+\partial_\nu u)$ for the Euclidean outward normal $\nu$. Thus this is the conformal ball case of [Wang, Conjecture 2](https://arxiv.org/pdf/1908.03069#page=5), with target $r\le1$.

We obtain $r\le1$ in dimension four and $r<1.318,1.966$ in dimensions five and six respectively. The latter bounds remain above the conjectured constant. For $n>3$ we also prove

$$
 \|h\|_{L^{n(n-1)/(2(n-2))}(d\sigma)}\le1.
$$

This uses a different part of the flux information. All statements refer to the indicated coordinates, and may be applied again after any ball automorphism.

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

## Plane coordinates and sharp moments

Project from $\zeta$ and write $b(y)=2/(1+|y|^2)$ for the spherical length factor on $\mathbb R^n$. In these coordinates $|x-\zeta|^2=2b(y)$. Set $w^{-1}=b(y)h(x(y))$. Then $w^{-n}dy=h^n dS$ and $|\nabla_y w|=h^{-1}|\nabla f+Z_\zeta|$. Thus with $s=|\nabla_y w|$ and $d\mu=w^{-n}dy/(rA_0)$,

$$
 E_\zeta(h)=a^n\mathbb E_\mu(1+s^2)^{(n-1)/2}.
$$

For $1<p<n$, [the sharp Sobolev inequality of Talenti](https://math.jhu.edu/~js/Math646/talenti.sobolev.pdf#page=1) gives

$$
 \begin{aligned}
 \mathbb E_\mu s^p&\ge C_{n,p}a^{-p},\\
 C_{n,p}&=\frac{np^p}{(n-p)(p-1)^{p-1}}
 \left[\frac{\Gamma(n/p)\Gamma(1+n-n/p)}
 {n\,2^{n-1}\Gamma(n/2)^2}\right]^{p/n}.
 \end{aligned}
$$

Indeed $w^{-(n-p)/p}$ has critical power integral $rA_0$ and gradient power integral $((n-p)/p)^p\int w^{-n}s^p$. For the constant use the equality profile with $w=1+|y|^{p/(p-1)}$. Radial substitution $t=|y|^{p/(p-1)}$ gives mass $|S^{n-1}|(p-1)B(n-n/p,n/p)/p$ and gradient moment $(p/(p-1))^p n(p-1)/(n-p)$. Dividing the mass by $A_0$ and using gamma duplication gives the bracket above. For smooth positive $h$, $w$ grows quadratically and its gradient is $O(|y|)$ at infinity. The cutoff gradient error at radius $R$ is $O(R^{p-n})$ in the power integral. In spherical coordinates the same conclusion is

$$
 \int h^{n-p}|\nabla f+Z_\zeta|^p\,d\sigma\ge C_{n,p}a^{n-p}.
$$

This last estimate uses only the boundary data.

## Two parity cases

Take $C_{n,0}=1$ and note $C_{n,2}=n/(n-2)$. For $n=2j+1$ expansion gives

$$
 \sum_{i=0}^j\binom ji C_{n,2i}a^{n-2i}\le 2^{n-1}.
$$

The left side is strictly increasing. At $n=3$ it gives $a^3+3a\le4$ with rigidity addressed in [companion note PC-ESP-01-A264](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A264/paper.md). At $n=5$ we obtain

$$
 a^5+\tfrac{10}3a^3+C_{5,4}a\le16,\qquad
 C_{5,4}=\frac{1280}{27}\left(\frac{77\sqrt2}{1024}\right)^{4/5}>7.8924.
$$

For $n=2j+4$ define $D(t)=\sqrt{1+t^2}+1/(1+\sqrt{1+t^2})$ on $t\ge0$. This is increasing and convex by composition, with $D-tD'=3/(1+\sqrt{1+t^2})>0$. In $(1+s^2)^{3/2}=1+s^2 D(s)$ replace $D$ by its tangent at $\tau>0$. The intercept and slope are positive, so

$$
 \begin{aligned}
 \mathbb E_\mu s^{2i}(1+s^2)^{3/2}
 &\ge a^{-2i}C_{n,2i}+a^{-2i-2}\big[
 (D(\tau)-\tau D'(\tau))C_{n,2i+2}\\
 &\hspace{42mm}+D'(\tau)C_{n,2i+3}/a\big].
 \end{aligned}
$$

Taking $\tau=C_{n,2i+3}/(aC_{n,2i+2})$ for each term gives

$$
 \sum_{i=0}^j\binom ji
 \left[a^{n-2i}C_{n,2i}+
 a^{n-2i-2} C_{n,2i+2} D\left(\frac{C_{n,2i+3}}{aC_{n,2i+2}}\right)\right]
 \le 2^{n-1}.
$$

This left side is also strictly increasing by $D-tD'>0$. At $n=4$ it becomes

$$
 a^4+2a^2D(C_{4,3}/(2a))\le8,\qquad
 C_{4,3}=27\left(\frac{5\pi}{81\sqrt3}\right)^{3/4}>5.226.
$$

In the code directory run **node 152C-verify.cjs**. The Machin identity and alternating series give $\pi>3.14159265$. Integer powers certify both constants. Substitution of $1.07136$ at $n=4$ and $1.14472$ at $n=5$ violates the respective inequality even with those lower approximations. Their fourth and fifth powers give the reported strict area bounds. These checks cover the numerical comparisons only. For sharper estimates using the whole integrand see [companion note PC-ESP-01-A266](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A266/paper.md).

## A separate family of weighted fluxes

Now take $2\le p\le m$, independent of the Sobolev exponent above. Set $b=(m-p)/2$, $J=R_g/(2(m-1))$ and $P=(\operatorname{Ric}_g-Jg)/(m-2)$. Since $e^{-2v}g$ is flat, the Schouten transformation gives

$$
 \nabla_g^2 v=-P-dv\otimes dv+\tfrac12|\nabla_g v|^2g .
$$

Taking the trace and the component in the unit gradient direction $e$ gives

$$
 \begin{aligned}
 -\operatorname{div}_g(e^{-bv}|\nabla_g v|^{p-2}\nabla_g v)
 &=e^{-bv}|\nabla_g v|^{p-2}(J+(p-2)P(e,e))\\
 &= e^{-bv}|\nabla_g v|^{p-2}
 \left[\frac{m-p}{m-2}J+\frac{p-2}{m-2}\operatorname{Ric}_g(e,e)\right]\ge0.
 \end{aligned}
$$

The terms in $|\nabla_g v|^2$ cancel by the choice of $b$. At critical points keep $e^{-bv}J$ for $p=2$ and take zero otherwise. At the cut of radius $\varepsilon$ the leading flux is

$$
 -\varepsilon^{-2b}e^{-bf(\zeta)}
 (2e^{-f(\zeta)}/\varepsilon)^{p-1}
 e^{nf(\zeta)}\varepsilon^n A_0/2
 =-2^{p-2} A_0 h(\zeta)^b.
$$

Both remaining densities are at worst of order $|x-\zeta|^{2-m}$. Since $\partial_{\nu_g}v=\kappa$, the divergence formula yields for every pole

$$
 2^{p-2} h(\zeta)^b
 \ge\int |x-\zeta|^{-2b}h^{n-b}\kappa
 \big(\kappa^2+h^{-2}|\nabla f+Z_\zeta|^2\big)^{(p-2)/2}d\sigma .
$$

The difference is the integral of the nonnegative right side of the divergence identity divided by $A_0$.

## A boundary scalar curvature potential

For $n>3$ take $p=4$, $b=(n-3)/2$, $\beta=b+1$ and $\gamma=h^2g_{S^n}$. Put $G=|x-\zeta|^{-2b}$, $Z=Z_\zeta$. Then $\nabla G=-bGZ$ and $\Delta G=b(n-|Z|^2)G/2$ by differentiating $\log|x-\zeta|^2$ on the sphere with $\Delta=\operatorname{div}\nabla$. Since $2b=n-3$, the integration by parts errors at a deleted cap are $O(\varepsilon)$ or smaller. We find, with measure $d\sigma$,

$$
 \begin{aligned}
 \int G h^\beta|\nabla f+Z|^2
 &=\int G h^\beta(|\nabla f|^2+n)
 +\left(\frac2{b\beta}-\frac2b\right)\int h^\beta\Delta G\\
 &=\int G h^\beta\big(n-2\Delta f-(n-2)|\nabla f|^2\big)\\
 &=\int G h^{\beta+2}\frac{R_\gamma}{n-1}.
 \end{aligned}
$$

In the second line integrate the $\Delta f$ term once and use $2\beta=n-1$. Replacing $\kappa$ by one in the weighted flux gives

$$
 4 h(\zeta)^b\ge\int G h^{b+3}\left(1+\frac{R_\gamma}{n-1}\right)d\sigma .
$$

The scalar curvature of $\gamma$ need have no prescribed sign here. The Euclidean case gives $\int G\,d\sigma=4/(n+1)$ by equality. Average the last inequality over $\zeta$ and integrate by parts. Writing $M_j=\int h^j d\sigma$ gives

$$
 (n+1)M_{\beta-1}\ge M_{\beta+2}+nM_\beta+\int h^\beta|\nabla f|^2d\sigma .
$$

## Improving the moment exponent

Put $y=M_\beta^{1/\beta}$ and $Y=\|h\|_{\beta n/(n-2)}$. The last estimate first gives $y\le1$, since $y>1$ would imply $M_{\beta-1}<M_\beta<M_{\beta+2}$ by monotonicity of power means. The sharp spherical Sobolev inequality gives

$$
 Y^\beta\le M_\beta+\frac{\beta^2}{n(n-2)}\int h^\beta|\nabla f|^2d\sigma.
$$

For instance take the plane moment inequality at exponent two with boundary factor $h^{\beta/(n-2)}$. Average the pole using $\mathbb E Z_\zeta=0$ and $\mathbb E|Z_\zeta|^2=n/(n-2)$ by a beta integral to get the displayed inequality.

With $\tau=(n-2)/\beta^2\in(0,1]$ and $\beta+2\ge\beta n/(n-2)$ we obtain

$$
 Y^{\beta+2}+n\tau Y^\beta
 \le(n+1)y^{\beta-1}-n(1-\tau)y^\beta\le 1+n\tau .
$$

Indeed the function of $y$ on the right is increasing for $0<y\le1$ since $(n+1)(\beta-1)-n(1-\tau)\beta>0$ for $n\ge4$. Hence $Y\le1$. Equality implies $y=1$ and forces a zero gradient in the averaged estimate, so $h=1$. Conversely the round unit boundary in these coordinates attains the norm. The exponent is strictly below $n$, leaving the area question in these dimensions open here.

## Reduction from umbilic locally conformally flat manifolds

This extension uses [Yan and Zhu, Theorem 1.2](https://arxiv.org/pdf/2605.31477#page=2), which gives finiteness of the fundamental group under completeness, nonnegative Ricci curvature and a uniform positive lower bound on the second fundamental form. Suppose the manifold is smooth, compact and connected, locally conformally flat up to its nonempty smooth umbilic boundary, with the same curvature bounds. Its universal cover is compact by that theorem and inherits the hypotheses. Its boundary is connected. Otherwise a shortest segment between two closest components is interior except at its normal endpoints. The index form summed over parallel unit fields transverse to the segment is minus the integrated Ricci curvature in its direction minus both endpoint mean curvatures. This contradicts minimality.

Double the conformal atlas across the boundary. In flat charts umbilicity is preserved, and Codazzi gives locally constant principal curvature, so the boundary lies in a plane or sphere. A Möbius map straightens each patch to a plane. Choose charts taking the interior to the same half-space locally and extend by reflection. By Liouville's theorem the transition maps are restrictions of Möbius transformations preserving the plane and commuting with reflection. This yields a smooth conformal structure on the double, without requiring an even reflection of the metric to be smooth.

By van Kampen the double is simply connected. Apply the developing map argument of N. H. Kuiper, discussed by [Tadashi Nagano, page 85](https://www.jstage.jst.go.jp/article/jmath1948/10/1/10_1_79/_pdf#page=7). Continuing charts along paths by Möbius transformations gives a single-valued local conformal diffeomorphism to $S^m$ by simple connectivity. Compactness gives a covering onto the sphere and simple connectivity of the target gives a diffeomorphism. The seam maps to one round hypersphere since adjacent patches agree on open sets and the image in that hypersphere is both open and closed. One side is therefore a conformal closed ball. Every deck transformation on this ball has a fixed point by Brouwer's theorem, so the covering is trivial. This proves the reduction. The calculation in global ball coordinates does not require the compactness theorem.
