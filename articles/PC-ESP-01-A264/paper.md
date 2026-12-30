# A boundary pole flux identity for Wang's problem in dimension four

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A264

Averaging a boundary pole identity proves the sharp area bound and Euclidean rigidity for conformal four-balls. A weighted scalar curvature deficit survives the averaging. We record an additional boundary energy estimate using a recent sharp inequality and explain the extension to locally conformally flat manifolds with umbilic boundary.

## Setting and conclusion

Let $B$ be the closed unit ball in dimension $m=n+1\ge4$ with smooth metric $g=e^{2u}\delta$. Write $S^n=\partial B$, $A_0=|S^n|$, $d\sigma=dS/A_0$, $f=u|_{S^n}$, $h=e^f$, $r=|\partial B|_g/A_0=\int h^n\,d\sigma$, $a=r^{1/n}$. We assume $\operatorname{Ric}_g\ge0$ and $\kappa=H_g/n\ge1$, with $H_g$ the sum of outward principal curvatures. The boundary is umbilic with principal curvature $\kappa=e^{-f}(1+\partial_\nu u)$ for the Euclidean outward normal $\nu$. Thus this is the conformal ball case of [Wang, Conjecture 2](https://arxiv.org/pdf/1908.03069#page=5), with target $r\le1$.

**Theorem.** For $m=4$, $A_0=2\pi^2$ and $A=|\partial B|_g$,

$$
 \begin{aligned}
 4|B|_g&\le A\le A_0,\\
 A_0(4-a^3-3a)&\ge
 \int_B(1-|x|^2)e^{2u}R_g\,dx+
 \int_{\partial B}(\kappa^3-1)\,dA_g.
 \end{aligned}
$$

Equality in either Euclidean upper bound characterizes the Euclidean unit ball up to isometry. The result needs neither smallness nor nonnegative sectional curvature.

[Xiaodong Wang, Conjecture 2](https://arxiv.org/pdf/1908.03069#page=5) asks for the Euclidean unit sphere bound on boundary area, with rigidity, for compact connected manifolds with nonnegative Ricci curvature and outward shape operator at least the identity. [Wang, Theorem 7](https://arxiv.org/pdf/1908.03069#page=11) treats ambient dimension three. [Xia and Zheng](https://arxiv.org/abs/2612.15076) study the relative isoperimetric profile in that dimension. Under nonnegative sectional curvature the area estimate follows from the Gauss equation and Bishop comparison on the connected boundary. The boundary is connected since a shortest geodesic between closest distinct components would meet them normally and the summed index form on parallel transverse fields would be negative, by the two mean curvatures and the Ricci integral.

[Fagui Li and Yuhang Zhao, version 1](https://arxiv.org/pdf/2608.25391v1#page=11) compute the first variation in Proposition 5.2 and derive the obstruction in the proof of Theorem 1.3, equation (43). See also Remark 6.2. This attribution is specific to that version. [Version 2](https://arxiv.org/abs/2608.25391v2) concerns the boundary eigenvalue problem and omits the area section.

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

## Exact averages in dimension four

Let $n=3$. For fixed $x\in S^3$, average over the uniform pole $\zeta$. Symmetry gives $\mathbb E Z_\zeta=0$. For $s=x\cdot\zeta$ one has

$$
 |Z_\zeta|^2=\frac{1+s}{1-s},\qquad
 d\mathbb P(s)=\frac2\pi\sqrt{1-s^2}\,ds .
$$

Putting $s=\cos\theta$ gives $\mathbb E(1-s)^{-1}=2$, so $\mathbb E|Z_\zeta|^2=3$.

For $|x|<1$ write $U_\zeta=2(x-\zeta)/|x-\zeta|^2$. The average of $|x-\zeta|^{-2}$ is smooth, radial and harmonic in four dimensions and equals one at the origin. Since $\Delta\log|x-\zeta|^2=4|x-\zeta|^{-2}$, the mean logarithm is $|x|^2/2$ by the same uniqueness. Differentiating on compact interior subsets and using $\nabla U_\zeta=2|x-\zeta|^{-2}I-U_\zeta\otimes U_\zeta$ gives

$$
 \mathbb E U_\zeta=x,\qquad \mathbb E(U_\zeta\otimes U_\zeta)=I.
$$

Thus the average volume integral is

$$
 \begin{aligned}
 \mathcal R&=\int_B\big[\operatorname{Ric}_g(\nabla u+x,\nabla u+x)
 +\operatorname{tr}_\delta\operatorname{Ric}_g-\operatorname{Ric}_g(x,x)\big]dx\\
 &\ge\int_B(1-|x|^2)e^{2u}R_g\,dx ,
 \end{aligned}
$$

using $I-xx^\top\ge(1-|x|^2)I$ and positivity. Tonelli's theorem applies to the original nonnegative integrands. The averaged identity is

$$
 4A_0=\mathcal R+\int_{S^3}
 \big[\kappa^3h^3+\kappa h(3+|\nabla f|^2)\big]\,dS.
$$

## The sharp coefficient and equality

For $z=\sqrt h$ the sharp spherical Sobolev inequality reads

$$
 \int_{S^3}(4|\nabla z|^2+3z^2)\,dS
 \ge3A_0^{2/3}\left(\int_{S^3}z^6\,dS\right)^{1/3}.
$$

For normalization let $b(y)=2/(1+|y|^2)$ and put $q=b^{1/2}\tilde z$ in stereographic coordinates, where $\tilde z$ is the pullback of $z$. Since $-\Delta b^{1/2}=(3/4)b^{5/2}$, integration by parts identifies the left side with $4\int_{\mathbb R^3}|\nabla q|^2$. The boundary error at radius $R$ is $O(R^{-1})$. The sixth power integral is unchanged. [Talenti's sharp Euclidean inequality](https://math.jhu.edu/~js/Math646/talenti.sobolev.pdf#page=1) has equality at $b^{1/2}$, fixing the constant by $z=1$.

Since $4|\nabla z|^2=h|\nabla f|^2$, the last two terms with factor $\kappa$ in the average contribute at least $3A_0 a$. The cubic contributes $A_0a^3+\int(\kappa^3-1)dA_g$. This proves the deficit estimate. Monotonicity of $a^3+3a$ gives $a\le1$. Keeping $k=\min\kappa>0$ gives the rescaled statement $(ka)^3+3ka\le4$ under positive boundary curvature. [Ros's inequality in Wang, Theorem 6](https://arxiv.org/pdf/1908.03069#page=11) gives $4|B|_g\le3\int_{\partial B}H_g^{-1}dA_g\le A$ under the original normalization.

At $a=1$ the deficit forces $\kappa=1$ and $R_g=0$, hence $\operatorname{Ric}_g=0$. The trace-free Ricci equation for $w=e^{-u}>0$ gives $\nabla^2w=(\Delta w/4)\delta$. Differentiating and interchanging indices gives constant $\Delta w$. The trace equation and $\kappa=w-\partial_\nu w$ now give

$$
 w=A_1+b_1\cdot x+c_1|x|^2,\qquad
 4A_1c_1=|b_1|^2,\quad A_1-c_1=1 .
$$

If $c_1=0$ then $w=1$. Otherwise $A_1=w(0)>0$, $c_1>0$, and $w=c_1|x-x_*|^2$ with $x_*=-b_1/(2c_1)$ and $|x_*|^2=A_1/c_1>1$. The inversion $(x-x_*)/(c_1|x-x_*|^2)$ is an isometry to a Euclidean ball of radius $1/(c_1(|x_*|^2-1))=1$. This also settles equality at the Euclidean volume.

## Centering the area measure

For $|y|<1$ let

$$
 T_y(x)=\frac{(1+2y\cdot x+|x|^2)y+(1-|y|^2)x}
 {1+2y\cdot x+|y|^2|x|^2}.
$$

Direct substitution and differentiation give $T_y^{-1}=T_{-y}$ and length scale $(1-|y|^2)/(1+2y\cdot x+|y|^2|x|^2)$. These maps preserve the ball. As $y\to z\in S^n$, $T_y(x)\to z$ except at $x=-z$.

The map $y\mapsto r^{-1}\int T_y(x)h(x)^n\,d\sigma(x)$ extends continuously to the identity on the sphere by dominated convergence. By the no-retraction theorem it has a zero. Pull back by the inverse of the corresponding $T_y$ to obtain $\int xh^n\,d\sigma=0$. This changes neither area nor geometric assumptions.

In these coordinates [Wei, Yan and Ye, version 2, Theorem 1.1](https://arxiv.org/pdf/2610.23069v2#page=2) applies to $z$ because the critical density $z^6=h^3$ has zero first moment. It gives

$$
 3A_0a\le\int_{S^3}(3z^2+4\cdot 2^{-2/3}|\nabla z|^2)\,dS.
$$

Consequently the deficit estimate holds with the additional term

$$
 4(1-2^{-2/3})\int_{S^3}|\nabla\sqrt h|^2\,dS
 +\int_{S^3}(\kappa-1)h(3+|\nabla f|^2)\,dS
$$

on the right, with all terms evaluated after the same pullback. This refinement depends on the cited preprint. The area estimate and rigidity above use only the classical coefficient.

## Reduction from umbilic locally conformally flat manifolds

This extension uses [Yan and Zhu, Theorem 1.2](https://arxiv.org/pdf/2605.31477#page=2), which gives finiteness of the fundamental group under completeness, nonnegative Ricci curvature and a uniform positive lower bound on the second fundamental form. Suppose the manifold is smooth, compact and connected, locally conformally flat up to its nonempty smooth umbilic boundary, with the same curvature bounds. Its universal cover is compact by that theorem and inherits the hypotheses. Its boundary is connected. Otherwise a shortest segment between two closest components is interior except at its normal endpoints. The index form summed over parallel unit fields transverse to the segment is minus the integrated Ricci curvature in its direction minus both endpoint mean curvatures. This contradicts minimality.

Double the conformal atlas across the boundary. In flat charts umbilicity is preserved, and Codazzi gives locally constant principal curvature, so the boundary lies in a plane or sphere. A Möbius map straightens each patch to a plane. Choose charts taking the interior to the same half-space locally and extend by reflection. By Liouville's theorem the transition maps are restrictions of Möbius transformations preserving the plane and commuting with reflection. This yields a smooth conformal structure on the double, without requiring an even reflection of the metric to be smooth.

By van Kampen the double is simply connected. Apply the developing map argument of N. H. Kuiper, discussed by [Tadashi Nagano, page 85](https://www.jstage.jst.go.jp/article/jmath1948/10/1/10_1_79/_pdf#page=7). Continuing charts along paths by Möbius transformations gives a single-valued local conformal diffeomorphism to $S^m$ by simple connectivity. Compactness gives a covering onto the sphere and simple connectivity of the target gives a diffeomorphism. The seam maps to one round hypersphere since adjacent patches agree on open sets and the image in that hypersphere is both open and closed. One side is therefore a conformal closed ball. Every deck transformation on this ball has a fixed point by Brouwer's theorem, so the covering is trivial. This proves the reduction. The calculation in global ball coordinates does not require the compactness theorem.

The argument is analytic. In higher dimensions the exponent in the flux need no longer be one, so the two second moments do not suffice. The proof also leaves open the general four-dimensional problem without the conformal and boundary hypotheses.
