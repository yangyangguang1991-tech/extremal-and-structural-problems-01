# Local rigidity in Wang's boundary area conjecture near the Euclidean ball

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A262

We derive a curvature expansion for the boundary area of the ball, uniform over smooth metrics sufficiently close to the Euclidean metric in any fixed positive Hölder exponent below one. It gives local rigidity under Ricci and shape operator bounds. The estimate permits general perturbations and requires no bounds on higher derivatives. We also describe all first-order equality directions.

## Problem and local estimate

[Xiaodong Wang, Conjecture 2](https://arxiv.org/pdf/1908.03069#page=5) asks for the Euclidean unit sphere bound on boundary area, with rigidity, for compact connected manifolds with nonnegative Ricci curvature and outward shape operator at least the identity. [Wang, Theorem 7](https://arxiv.org/pdf/1908.03069#page=11) treats ambient dimension three. [Xia and Zheng](https://arxiv.org/abs/2612.15076) study the relative isoperimetric profile in that dimension. Under nonnegative sectional curvature the area estimate follows from the Gauss equation and Bishop comparison on the connected boundary. The boundary is connected since a shortest geodesic between closest distinct components would meet them normally and the summed index form on parallel transverse fields would be negative, by the two mean curvatures and the Ricci integral.

[Fagui Li and Yuhang Zhao, version 1](https://arxiv.org/pdf/2608.25391v1#page=11) obtain a first variation obstruction for conformal deformations. This attribution is specific to that version. [Version 2](https://arxiv.org/abs/2608.25391v2) concerns the boundary eigenvalue problem and omits the area section.

Let $B$ be the closed unit ball of dimension $n+1$, $n\ge2$, with Euclidean metric $\delta$, boundary $\Sigma=S^n$ and round boundary metric $\gamma$. Take $S(X)=\nabla_X\nu_g$ with outward normal and $H=\operatorname{tr}S$. Write $A=A(g)=|\Sigma|_g$, $A_0=|S^n|$ and

$$
 \begin{aligned}
 D(g)&=\int_B|\operatorname{Ric}_g|_g\,dV_g+\int_\Sigma|S-I|_g\,dA_g,\\
 E(g)&=\tfrac12\int_B R_g\,dV_g+\int_\Sigma(H-n)\,dA_g .
 \end{aligned}
$$

**Theorem.** For $0<\alpha<1$, let $\varepsilon=\|g-\delta\|_{C^{0,\alpha}(\bar B)}$ in Cartesian coordinates. For smooth $g$ and sufficiently small $\varepsilon$, there is a smooth diffeomorphism $F$ of the ball preserving the boundary as a set such that $h=F_*g-\delta$ satisfies

$$
 \begin{aligned}
 |A_0-A-E(g)|&\le C\varepsilon D(g),\\
 \|h\|_\infty&\le C\varepsilon,\qquad
 \|h\|_{H^1(B,\delta)}^2\le C\varepsilon D(g).
 \end{aligned}
$$

Constants and the smallness threshold depend only on $n,\alpha$. For $\operatorname{Ric}\ge0$ and $S\ge I$, the trace controls the norm on both cones, so $D\le2E$. Thus $A_0-A\ge(1-2C\varepsilon)E\ge0$. Equality in the area bound forces $D=0$ and $h=0$. Conversely any metric isometric to the unit ball has equality. By [Ros's inequality as stated by Wang, Theorem 6](https://arxiv.org/pdf/1908.03069#page=11),

$$
 (n+1)|B|_g\le n\int_\Sigma H^{-1}\,dA_g\le A,
 \qquad |B|_\delta-|B|_g\ge\frac{1-2C\varepsilon}{n+1}E.
$$

## A tensor boundary problem

Put $\nu=x$ on $\Sigma$. We use Euclidean parallel extension of frames on radial lines. Write $u=h_{\nu\nu}$, $B_T=h|_{T\Sigma}$ and let $\mathcal V$ consist of $H^1$ symmetric tensors with $h_{\nu T}=0$ in the trace sense. Unless indicated all derivatives and measures in the proof are Euclidean. We first show that the only $h\in\mathcal V$ satisfying

$$
 \int_B \partial h:\partial\psi=\int_\Sigma
 \big[u\operatorname{tr}_\gamma\psi_{TT}
 +(2\operatorname{tr}_\gamma B_T-nu)\psi_{\nu\nu}\big]
 \qquad(\psi\in\mathcal V)
$$

is zero. For smooth tensors this is the componentwise harmonic problem with $(\partial_\nu h)_{TT}=u\gamma$ and $(\partial_\nu h)_{\nu\nu}=2\operatorname{tr} B_T-nu$ besides the mixed condition.

Testing by $\varphi\delta$ shows that $w=\operatorname{tr}_\delta h$ is harmonic with weak normal derivative $2\operatorname{tr} B_T$. Testing against solid harmonics and denoting degree projections by subscripts gives

$$
 (\operatorname{tr} B_T)_l=(l/2)w_l,\qquad u_l=(1-l/2)w_l.
$$

The sequence $l w_l$ is square summable by the trace formula. Taking $\psi=h$ now yields

$$
 \int_B|\partial h|^2=\int_\Sigma(3u\operatorname{tr}B_T-nu^2)
 =\sum_{l\ge0}(1-l/2)\big(3l/2-n(1-l/2)\big)\|w_l\|_2^2.
$$

For $l=0,1,2$ the coefficients are $-n,(3-n)/4,0$. All later coefficients are negative. For $n\ge3$ this forces constancy. To include $n=2$ observe that the left side is at least $\int_B|\partial w|^2/(n+1)=\sum l\|w_l\|_2^2/(n+1)$. At degree one this contributes $1/3>1/4$, excluding the only possible positive term. In every case the constant tensor has all directions as eigenvectors by the mixed condition and vanishes by the degree-zero term.

Smooth tests suffice here. Approximate each $H^{1/2}$ trace by smooth tensors and project off the mixed components using the smooth normal. Harmonic extension is continuous to $H^1$, and the remaining zero-trace part can be approximated by interior smooth tensors.

## Harmonic coordinates with a free boundary

We construct $F$ near the identity with

$$
 \Delta_g F=0,\qquad |F|=1,\quad\partial_{\nu_g}F\parallel F
 \ \text{on }\Sigma,\qquad
 \|F-\operatorname{Id}\|_{C^{1,\alpha}}\le C\varepsilon .
$$

For boundary data $f$ let $U$ solve the Dirichlet problem with coefficients $a_g^{ij}=\sqrt{\det g}\,g^{ij}$ and let $\Lambda_g f=\nu_i a_g^{ij}\partial_jU$. This conormal derivative equals the metric normal derivative times the positive boundary area density. With $P$ Euclidean harmonic extension and $\Delta_0^{-1}$ the zero Dirichlet inverse,

$$
 U=Pf+\Delta_0^{-1}\operatorname{div}((I-a_g)\nabla U).
$$

The operator on the vector field maps $C^{0,\alpha}$ boundedly to $C^{1,\alpha}$. Indeed solve $\Delta V_j=q_j$ separately with zero data by Schauder theory, then subtract the harmonic extension of the trace from $\sum\partial_j V_j$. A Neumann series gives smooth dependence of $U$ in $C^{1,\alpha}$ and of $\Lambda_g f$ in $C^{0,\alpha}$ on $g,f$ near $\delta,x$ in the indicated spaces.

Let $\Pi_x=I-xx^\top$. For a small tangent field $\xi$ in $C^{1,\alpha}$ set

$$
 f_\xi=\frac{x+\xi}{|x+\xi|},\qquad
 \mathcal R(g,\xi)=\Pi_x(I-f_\xi f_\xi^\top)\Lambda_g f_\xi .
$$

The residual vanishes at $(\delta,0)$. As $\mathcal D=\Lambda_\delta$ has $\mathcal D x=x$, its linearization in $\xi$ is $L=\Pi_x(\mathcal D-I)$ on tangent fields.

**Fredholm property.** On mean-zero scalar data the inverse of $\mathcal D$ is $(\mathcal D+n-1)(-\Delta_\Sigma)^{-1}$ by the harmonic eigenvalues. Schauder estimates make this a bounded inverse from mean-zero $C^{0,\alpha}$ to mean-zero $C^{1,\alpha}$. For $U=Pf$,

$$
 P(x_i f)=x_i U-2\Delta_0^{-1}\partial_i U,\qquad
 [\mathcal D,x_i]f=x_i f-2\partial_\nu\Delta_0^{-1}\partial_i U.
$$

The commutator is bounded on $C^{j,\alpha}$ for every integer $j\ge1$. Thus it is compact from $C^{1,\alpha}$ to $C^{0,\alpha}$ and so is the commutator with $\Pi$. For the componentwise operator the off-diagonal blocks under tangential and normal splitting are consequently compact. The normal block under $b\mapsto bx$ differs from the scalar operator by a compact map, and has index zero. Additivity and invariance under compact perturbations imply the same for the tangent block and $L$.

**Kernel.** If $L\xi=0$, then $\mathcal D\xi=\xi+[\mathcal D,\Pi]\xi$ and iteration gives smoothness. The extension $X=P\xi$ has $(\partial_\nu X)_T=\xi$ and is tangential on $\Sigma$. For $h=\mathcal L_X\delta$ we have

$$
 \Delta h=0,\qquad \operatorname{div}h-\tfrac12 d\operatorname{tr}h
 =\Delta X=0,\qquad h_{\nu T}=0.
$$

The mixed condition uses $\langle\partial_a X,\nu\rangle=-\langle X,e_a\rangle$ on the sphere. The flow preserves the boundary and its pullbacks of $\delta$ have shape operator $I$. Linearization of the shape formula below gives $(\partial_\nu h)_{TT}=u\gamma$. Only the first variation of the mixed components must vanish for this step, since all boundary tangential derivatives of that variation then vanish in adapted components. The normal component of the divergence equation reads

$$
 \tfrac12\partial_\nu u-\tfrac12\operatorname{tr}(\partial_\nu h)_{TT}
 +nu-\operatorname{tr} B_T=0.
$$

Thus $h$ solves the tensor problem and is zero. Differentiating the Euclidean Killing equation and permuting indices gives zero second derivatives of $X$. Tangency excludes translations, so the kernel is exactly $\mathcal K=\{Ax:A^\top=-A\}$, with inclusion of rotations immediate from $\mathcal D(Ax)=Ax$. Symmetry in the $L^2$ pairing and index zero give an isomorphism upon restricting both spaces to $\mathcal K^\perp$.

**Solving and removing the projection.** Solve $\operatorname{proj}_{\mathcal K^\perp}\mathcal R=0$ there by the Banach implicit function theorem. The small solution is unique, depends smoothly on $g$ and has norm at most $C\varepsilon$. For $f=f_\xi$ and $r=(I-ff^\top)\Lambda_g f$, one has $\Pi r=Ax$ with $A$ skew and hence

$$
 r=Ax-\frac{\langle Ax,f\rangle}{\langle x,f\rangle}x.
$$

Integration by parts gives

$$
 \int_\Sigma r\cdot Af=\int_B a_g^{ij}\partial_j U\cdot A\partial_i U=0 .
$$

The left integrand is $|Ax|^2+O(\|f-x\|_\infty|A|^2)$ uniformly. Its leading integral equals $A_0|A|^2/(n+1)$ for the Frobenius norm. Thus $A=0$ for small data.

For smooth $g$ its pullback under rotations $Q$ is smooth in $Q$ as a map to $C^{0,\alpha}$. Equivariance and uniqueness imply $\xi(Q^*g)(x)=Q^{-1}\xi(g)(Qx)$. Smooth local sections of the orbit map give smooth boundary values. Elliptic regularity gives smooth $F=U$. The derivative estimate and convexity imply injectivity and local invertibility. The boundary image is open and closed in the sphere, and the interior maps into the open ball by the maximum principle applied to $|U|^2$. There its image is open and relatively closed by compactness and the boundary condition. This proves the diffeomorphism assertion.

## Curvature and boundary identities

Use invariance to write $F_*g$ again as $g=\delta+h$. Put $\eta=\|h\|_\infty$, $a^{ij}=\sqrt{\det g}\,g^{ij}$. Harmonicity and the normal condition imply $\partial_i a^{ij}=0$ and $h_{\nu T}=0$. The harmonic coordinate formula of [DeTurck and Kazdan](https://www.numdam.org/item/10.24033/asens.1405.pdf) gives componentwise

$$
 \partial_i(a^{ij}\partial_j h)=-2\sqrt{\det g}\operatorname{Ric}_g+Q,
 \qquad |Q|\le C|\partial h|^2 .
$$

Indeed the contraction $g^{ij}\Gamma^k_{ij}=0$ eliminates the other second derivatives from the Ricci formula, leaving principal part $-g^{ij}\partial_i\partial_jh/2$. Derivatives on inverse coefficients give quadratic errors.

At the sphere write $G=I_n+B_T$, $q=1+u$ in a Euclidean orthonormal frame. Primes denote normal derivatives in the radially parallel frame. The metric normal is $\nu/\sqrt q$. The angular metric in polar coordinates has radial derivative $2G+B_T'$ there. The mixed entries vanish identically along the sphere. Hence, with $T=S-I$,

$$
 S=\frac1{\sqrt q}\left(I+\tfrac12G^{-1}B_T'\right),
 \qquad B_T'=2G\left[\sqrt q\,(I+T)-I\right].
$$

At a boundary point rotate Cartesian coordinates so the last axis is $\nu$. Differentiating the zero mixed components in a moving frame gives $(\partial_a g)_{b\nu}=u\delta_{ab}-(B_T)_{ab}$ in the fixed frame since $\nabla^\delta_a\nu=e_a$ and the normal part of $\nabla^\delta_a e_b$ is $-\delta_{ab}\nu$. Thus the normal harmonic equation gives

$$
 u'=q\operatorname{tr}\big[G^{-1}(B_T'-2uI+2B_T)\big].
$$

The conormal flux of $h$ equals $(\sqrt{\det G}/\sqrt q)\partial_\nu h$. Only the two diagonal blocks enter against tests in $\mathcal V$. Expansion gives

$$
 \left|\frac{\sqrt{\det G}}{\sqrt q}(B_T',u')
 -(uI,2\operatorname{tr}B_T-nu)\right|
 \le C(\eta|h|+|T|_g).
$$

The exact formula is affine in $T$, so no pointwise smallness of $T$ enters.

## Energy independent of higher derivatives

In these coordinates we claim $\|h\|_{H^1}^2\le C\eta D$ when $\eta$ is small. Testing the divergence equation with $h$ and integrating by parts bounds the boundary term by $C\int_\Sigma|h|^2+C\eta\int_\Sigma |T|_g\,dA_g$. The interior error is at most $C\eta(\int_B|\partial h|^2+\int_B|\operatorname{Ric}|_g\,dV_g)$. Uniform ellipticity, absorption and the Poincaré inequality with boundary trace give

$$
 \|h\|_{H^1}^2\le C\left(\int_\Sigma|h|^2+\eta D\right).
$$

Otherwise there are examples with $\eta_j\to0$, $a_j=\|h_j\|_{H^1}>0$ and $\eta_jD_j/a_j^2\to0$. The last display and the uniform trace bound give $a_j\le C\eta_j$ and thus $D_j/a_j\to0$. Passing to a subsequence, $b_j=h_j/a_j$ converges weakly in $H^1$ to $b\in\mathcal V$, strongly in boundary $L^2$ by the compact trace embedding. Dividing the display by $a_j^2$ gives a nonzero limiting trace.

For each smooth $\psi\in\mathcal V$ test the divergence equation by $\psi/a_j$. The curvature and shape errors are $O_\psi(D_j/a_j)$ and the interior quadratic part is $O_\psi(a_j)$. The remaining boundary error is bounded by $C_\psi\eta_j\|b_j\|_{L^2(\Sigma)}$. The principal coefficients converge uniformly to the identity. The limit is exactly the weak tensor problem above, first for smooth tests and then by density. Its zero kernel contradicts the nonzero trace.

## Cancellation in the scalar curvature integral

With the convention of positive round scalar curvature put

$$
 V^k=\sqrt{\det g}\big(g^{ij}\Gamma^k_{ij}-g^{ik}\Gamma^j_{ij}\big).
$$

Collecting derivatives of Christoffel symbols gives $R_g\sqrt{\det g}=\partial_kV^k+Q_0$, $|Q_0|\le C|\partial h|^2$. The same fixed boundary frame gives

$$
 V^\nu=\frac{\sqrt{\det G}}{\sqrt q}
 \operatorname{tr}\big[G^{-1}(uI-B_T-B_T')\big].
$$

Adding half this flux to the mean curvature density cancels $B_T'$ exactly. Consequently

$$
 \begin{aligned}
 A+E&=\tfrac12\int_B Q_0\,dx+\int_\Sigma L(q,G)\,dS,\\
 L(q,G)&=\sqrt{\det G}\left[\frac n{2\sqrt q}
 +\frac{\sqrt q}{2}\operatorname{tr}(G^{-1})-(n-1)\right].
 \end{aligned}
$$

At $(1,I)$ the value is one and the $q$ derivative vanishes. The derivative of the bracket in $G$ is $-\operatorname{tr}B_T/2$, canceled by that of the determinant factor. Thus $|L-1|\le C|h|^2$. The trace inequality followed by the energy estimate proves $|A+E-A_0|\le C\|h\|_{H^1}^2\le C\varepsilon D$. This also shows that in the stated harmonic coordinates the error and energy estimates only require small $\eta$.

## First variation and its kernel

Use the normalization of the boundary convexity functional of [Hui-Hsien Wang](https://msp.org/pjm/1999/191-2/pjm-v191-n2-p10-s.pdf#page=2),

$$
 \Lambda(g)=\left(\min_\Sigma\lambda_{\min}(S)\right)(A/A_0)^{1/n}.
$$

Along a smooth family from $\delta$ write $\rho=\dot{\operatorname{Ric}}(0)$, $\tau=\dot S(0)$, $\lambda_*=\min_\Sigma\lambda_{\min}(\tau)$. The endomorphism $\tau$ is round self-adjoint because $S(0)=I$. Uniform expansion on the compact unit tangent bundle gives right derivative $\lambda_*$ for the minimum. Since $D=O(|t|)$, the area estimate yields

$$
 \Lambda'(0+)=-\frac1{nA_0}
 \left(\tfrac12\int_B\operatorname{tr}\rho+
 \int_\Sigma\operatorname{tr}(\tau-\lambda_*I)\right).
$$

For $\rho\ge0$ this is nonpositive and equality requires exactly $\rho=0$, $\tau=\lambda_*I$. Equivalently,

$$
 \dot g(0)=\mathcal L_X\delta-2\lambda_*\delta,\qquad X|_\Sigma\in T\Sigma .
$$

Indeed for $(1+\lambda_*t)^2g_t$ both derivatives vanish, so $D=O(t^2)$ and the transformed perturbation is $O(|t|^{3/2})$ in $H^1$. The implicit construction is differentiable in $C^{1,\alpha}$ along this curve. With $X=\dot F_0$ the pushed metric has continuous first variation $\dot g(0)+2\lambda_*\delta-\mathcal L_X\delta$, which must vanish by the $H^1$ estimate. Differentiation of the boundary condition gives tangency. Smoothness follows from rotation equivariance for the differentiated boundary data and linear elliptic regularity. Conversely a boundary-preserving flow and rescaling realize these derivatives.

All arguments are analytic. The smallness condition is imposed in some fixed identification with the ball. The proof gives no such coordinates from volume closeness or metric space convergence alone and leaves general distant metrics untreated.
