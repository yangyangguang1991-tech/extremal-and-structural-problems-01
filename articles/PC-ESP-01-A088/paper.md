# Phase volume of high energy Newtonian trajectories with conjugate points

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A088

## The finite-volume question

We consider the weakening in [Bialy's second remark on page 3](https://arxiv.org/pdf/1505.07971#page=3). Suppose the initial conditions whose full orbits have conjugate points have finite volume. On a smooth Riemannian torus of dimension at least two with a $C^2$ time-periodic potential, we prove that the metric must be flat and the potential spatially constant. On a flat torus the argument for this implication uses only two continuous derivatives of the potential. A separate argument for smoother data estimates the amount of phase volume occupied by these trajectories.

[Bialy and Polterovich](https://doi.org/10.4310/MRL.1995.V2.N6.A3) obtained Hopf-type rigidity for Newton equations. [Bialy](https://arxiv.org/pdf/1505.07971#page=2) considered rigidity near infinity, and [Yi C. Huang](https://doi.org/10.1007/s00526-025-03130-2) treated the remaining dimension-two case of that theorem. For measure estimates on invariant tori see Biasco and Chierchia on [primary tori](https://arxiv.org/abs/1612.01903) and on [primary and secondary tori in mechanical systems](https://annals.math.princeton.edu/articles/22757). The argument below keeps the time frequency fixed. It uses a closed form to certify minimality wherever a graph is constructed. We make no assertion of priority for the conclusions.

Let $n\ge2$, $x\in\mathbb R^n/\Lambda$, $t\in\mathbb R/\mathbb Z$ and $H=|p|^2/2+V(x,t)$. Use probability Haar measures in $x,t$ and ordinary Lebesgue measure in $p$. Remove the spatial mean of $V$ at each time. Write $\mathcal B$ for the initial conditions admitting a strictly negative second variation on some finite time interval. Thus for some vector field $\eta$ vanishing at both endpoints,

$$
\mathcal I(\eta)=\int (|\dot\eta|^2-\eta^\top V_{xx}(x(t),t)\eta)\,dt<0.
$$

By the Morse index theorem this detects precisely the full orbits containing a conjugate pair. One can lengthen the interval when a conjugate point is at an endpoint. Strict negativity is open in the initial data. Write $B(R)$ for the volume in the ball $|p|\le R$. A subscript $T$ restricts the test to the interval of length $2T$ centered at the initial time.

Choose one sign for each primitive direction $k$ of the dual lattice. Put $e_k=k/|k|$. Averaging over each fiber of $x\mapsto k\cdot x\bmod1$ retains only spatial frequencies in $\mathbb Z k$. Call this potential $V_k$. Define

$$
m_k(x,t)=\int_{\mathbb R}{\bf1}_{\mathcal B(V_k)}(x,t,\sigma e_k)\,d\sigma,\qquad
\mu_k=\int m_k\,dx\,dt.
$$

The transverse motion for $V_k$ is free, and all transverse momenta give the same reduced test. Use $m_{k,T},\mu_{k,T}$ for the restricted tests. Let $\omega_j$ be the Euclidean unit ball volume in dimension $j$.

**Proposed estimates.** For $V\in C^2$ one has

$$
\omega_{n-1}\sum_k\mu_k\le \liminf_{R\to\infty} R^{1-n}B(R).
$$

The left side is positive if there is spatial dependence. For smooth $V$ the corresponding limsup is finite. In the same smooth setting, if each projection is a traveling wave $V_k=U_k(k\cdot x-c_k t)$ the limit exists and equals the displayed lower bound, with

$$
\mu_k=2\int_0^1\sqrt{2(\max U_k-U_k(\theta))}\,d\theta.
$$

This includes every autonomous potential. Smoothness suffices in the upper estimates. The derivative count in the construction also allows $V\in C^{10n+40}$. We do not identify the exact infinite-time coefficient for an arbitrary time-dependent potential.

For $C^2$ data and all but at most countably many $T>0$,

$$
\lim_{R\to\infty} R^{1-n}B_T(R)=\omega_{n-1}\sum_k\mu_{k,T}.
$$

Only finitely many terms contribute for fixed $T$. For real analytic data the conclusion holds for every $T>0$.

## Resonant averaging and a lower bound

Fix $k$ and write $p=Rv+\sigma e_k$ with $v\in k^\perp$, $|v|<1$. For almost every such $v$ the only dual vectors orthogonal to $v$ are in $\mathbb Z k$, since all other conditions remove a countable family of proper hyperplanes. With $u$ denoting time from the initial phase $t_0$, lift the motion and write $x=Rvu+y(u)$. Then

$$
\ddot y=-V_x(y+Rvu,t_0+u),\qquad y(0)=x_0,\quad\dot y(0)=\sigma e_k.
$$

On bounded intervals with bounded $\sigma$ the lifted $y,\dot y$ are uniformly bounded for initial positions in a fundamental domain. Approximate the potential in $C^2$ by a trigonometric polynomial. Each discarded-direction mode $h\notin\mathbb Z k$ in the approximant has a factor $\exp(2\pi\mathrm i R h\cdot v\,u)$. The remaining force coefficient and its first derivative along $y$ are bounded independently of $R$. Integration by parts makes the primitive of this oscillating force tend uniformly to zero. First fix the approximant and then decrease the approximation error. The integral equations and Gronwall's inequality give convergence in $C^1$ to the orbit of $V_k$. For the Hessian term the same integration by parts includes the product of two components of $\eta$. Poincare's inequality and Cauchy-Schwarz bound the error by $o(1)\int|\dot\eta|^2$. Uniform continuity handles the Hessian evaluated on the limiting orbit. Thus the forms converge in operator norm on $H^1_0$.

A strictly negative test on an averaged orbit persists for large $R$. Restrict $|\sigma|\le L$. The momentum Jacobian is $R^{n-1}$ and the ball cutoff tends to one for every $|v|<1$. Fatou's lemma gives the contribution of this direction. Two fixed slabs $|p\cdot e_k|\le L$ in distinct directions intersect inside the ball in volume $O(R^{n-2})$. Add any finite family of directions and then increase the family and $L$. This proves the lower bound even if its series diverges.

## Positivity without a smoothness assumption beyond two derivatives

Here is the one-dimensional Hopf argument underlying the strict conclusion. In a nonzero projection write $\theta=k\cdot x$, $V_k=U(\theta,t)$. The equations are $\dot\theta=|k|\sigma$, $\dot\sigma=-|k|U_\theta$. If there were no conjugate pair anywhere, the scalar Jacobi equation

$$
J''+KJ=0,\qquad K=|k|^2U_{\theta\theta}
$$

would be disconjugate on every orbit. There is then a bounded measurable logarithmic derivative $w$ along the flow satisfying $Xw=-w^2-K$, where $X$ is its generating vector field.

For detail, normalize a solution vanishing at time $-s$ to have value one at zero. It stays positive on $(-s,\infty)$. Its slope at zero decreases as $s$ increases, by the constant Wronskian of two such solutions evaluated at the nearer zero. For $s>1$ the slopes are bounded in both directions uniformly. Indeed write the solution as $A+w_s B$ with initial data $(1,0)$ and $(0,1)$ for $A,B$. On a fixed short interval $[-a,a]$, boundedness of $K$ gives $|A|\le2$ and $B(\pm a)$ of the indicated sign with magnitude at least $a/2$. Positivity gives the bounds. The limit of slopes is measurable. The limiting solution is nonnegative on every compact interval and cannot vanish since an interior zero would have zero derivative as well. Translating the initial phase shifts the remote zero by a fixed amount, so the logarithmic derivative of this limit gives the same slope function along the orbit.

Take $\chi_R(\sigma)=\chi(\sigma/R)$, equal to one on $[-R,R]$ and supported in $[-2R,2R]$, with a smooth fixed cutoff $\chi$. The flow preserves $d\theta\,dt\,d\sigma$. Integrating the Riccati equation along the flow with this weight is legitimate by bounded difference quotients along the flow on compact sets. The term $\int K\chi_R^2$ vanishes by spatial periodicity. Hence

$$
\int w^2\chi_R^2=2\int w\chi_R X\chi_R
\quad\Longrightarrow\quad
\int w^2\chi_R^2\le4\int|X\chi_R|^2=O(R^{-1}).
$$

Thus $w=0$ almost everywhere. Its flow derivative vanishes distributionally and $K=0$ by continuity. Periodicity makes $U$ spatially constant. Consequently any nonconstant projection has an open set of negative tests, so $\mu_k>0$. At least one such projection exists whenever $V$ has a nonzero spatial frequency.

## The finite-time limit

For fixed $T$, approximate the Hessian by finitely many spatial modes with smooth time coefficients, keeping the constant spatial mode zero. Make the form error at most one quarter of the kinetic term by Poincare's inequality. Along an arbitrary orbit write $x=x_0+p u+w(u)$ with $|\dot w|\le T\|\nabla V\|_\infty$. Integration by parts for each retained spatial frequency $h$ bounds its contribution in absolute value by

$$
\frac{C_{h,T}}{|h\cdot p|}\int|\dot\eta|^2.
$$

Away from a finite family of fixed-width slabs the form is therefore strictly positive and coercive. The same estimate works for every projection, as averaging contracts the approximation error. Only the directions of retained modes can contribute.

Inside a slab the indicator of a negative test converges unless the averaged Dirichlet operator has a zero eigenvalue. In fact the potential term is compact relative to the kinetic norm, so a nonnegative form without kernel is coercive. The transverse operator is free. The longitudinal kernel condition is $J(T)=0$ with $J(-T)=0,J'(-T)=1$. For analytic data the endpoint depends analytically on the initial variables and cannot vanish identically since the form is coercive at large $|\sigma|$. Its zero set has measure zero. Dominated convergence and the slab intersection estimate now give the asserted limit.

For $C^2$ data move initial conditions from the midpoint to the left endpoint by the measure-preserving extended flow. For each fixed left endpoint the test for a kernel becomes $J(2T)=0$ with $J(0)=0,J'(0)=1$. Consecutive zeros have spacing at least $\pi/\sqrt{\|K\|_\infty}$ by integration against $J$ and Poincare's inequality, with the free case immediate. In any compact box of initial variables and bounded time range, the sum of the measures of the hitting sets for any finite collection of distinct lengths is therefore bounded by a constant independent of the collection. Only countably many lengths can have a hitting set of positive measure. Take the union over integer boxes, time bounds and directions.

## A closed graph with a prescribed time frequency

The remaining upper estimates require the following invariant graph lemma. The details matter because the time frequency is fixed at one and the spatial frequency is unbounded.

Set $\tau=n+2$ and $\langle h,l\rangle_*=1+|h|+|l|$. On any parameter set of spatial frequencies $\omega$ assume

$$
|h\cdot\omega+l|\ge\gamma\langle h,l\rangle_*^{-\tau},
\qquad (h,l)\in(\Lambda^*\times\mathbb Z)\setminus\{(0,0)\},
$$

with $0<\gamma\le1$. In extended canonical coordinates consider

$$
J+\omega\cdot I+\tfrac12 I^\top A(x,t,\omega)I+W(x,t,\omega).
$$

Here $J$ is conjugate to $t$, $A$ is symmetric uniformly positive definite and $W$ has zero average. Require uniform bounds, including Lipschitz bounds in $\omega$, on angular derivatives through order $r=10n+31$ of $A,W$. Assume for every nonzero coefficient of $W$ the stronger bound

$$
|h\cdot\omega+l|\ge\Gamma\langle h,l\rangle_*^{-\tau}.
$$

For fixed $\gamma$ and coefficient bounds, sufficiently large $\Gamma$ gives a closed graph $I=P(x,t,\omega), J=J_*(x,t,\omega)$ on which the Hamiltonian is constant in the angles. Its spatial component can be made arbitrarily small in angular $C^1$ and parameter Lipschitz norm. The estimates are independent of $\sup|\omega|$. No stronger divisor bound is required for the coefficients of $A$.

### One analytic step

On the complex angular strip of width $s$ use the supremum norm plus the Lipschitz seminorm between pairs of parameters in the given set. Write $D_\omega=\partial_t+\omega\cdot\nabla_x$. For a zero-mean $f$ invert it by the Fourier multipliers $1/(2\pi\mathrm i(h\cdot\omega+l))$. The difference of two reciprocal divisors divided by the parameter distance is bounded by $C_\gamma\langle h,l\rangle_*^{2\tau+1}$. With one angular derivative and the sum over $n+1$ indices this gives, for $0<d<s\le1$,

$$
\|D_\omega^{-1} f\|_{s-d}+\|\nabla_{x,t}D_\omega^{-1} f\|_{s-d}
\le C_\gamma d^{-N}\|f\|_s,\qquad N=2\tau+n+3.
$$

During iteration replace $W$ by $e+b\cdot I$ and discard angle-independent scalar constants. Suppose $A$ and the inverse of its angular average are bounded in the indicated norms. Use the generating function

$$
(x+u)\cdot I'+\alpha\cdot x+S+tJ'
$$

where $S,u$ are periodic and $\alpha$ is independent of angles. Only the differential of the linear term is needed on the torus. Writing $\eta=\alpha+S_x$ gives

$$
y=x+u,\quad I=\eta+(\mathrm{Id}+u_x)^\top I',\quad J=J'+u_t\cdot I'+S_t.
$$

With brackets denoting the full angular average, solve

$$
D_\omega S=-e+\langle e\rangle,\quad
\alpha=-\langle A\rangle^{-1}\langle b+A S_x\rangle,\quad
D_\omega u=-(b+A\eta).
$$

Both right sides to be inverted have mean zero. Up to the constant $\langle e\rangle+\omega\cdot\alpha$, the new coefficients, composed with the inverse $x=x(y,t)$, are exactly

$$
\begin{aligned}
e'&=(b\cdot\eta+\tfrac12\eta^\top A\eta)\circ x,\\
b'&=[u_x(b+A\eta)]\circ x,\\
A'&=[(\mathrm{Id}+u_x)A(\mathrm{Id}+u_x)^\top]\circ x .
\end{aligned}
$$

In particular a large constant $\omega\cdot\alpha$ does not enter any later homological equation.

Let $\varepsilon=\|e\|_s+\|b\|_s$. The inverse estimate bounds $\eta$ on $s-d$ by $Cd^{-N}\varepsilon$, and $u$ and its first derivatives on $s-2d$ by $Cd^{-2N}\varepsilon$. If the latter is sufficiently small compared with $d$, contraction in $x=y-u(x,t)$ gives the inverse on $s-4d$. Its displacement, including its parameter Lipschitz norm, is bounded by $Cd^{-2N}\varepsilon$. In estimating a composition, split a parameter difference into the difference at fixed angle and the change of angle. Cauchy's estimate costs $O(d^{-1})$ on the latter, compensated by the small Lipschitz displacement. For $A\circ x-A$ use the integral of the first derivative along the displacement. The second derivative term in its parameter difference carries two displacements, one bounded by $d$. Thus on $s-6d$,

$$
\varepsilon'\le C d^{-3N}\varepsilon^2,\qquad
\|A'-A\|_{s-6d}\le C d^{-2N-1}\varepsilon .
$$

### Smooth approximation and closure

Take $K_j=2^jK_0$, $s_j=1/K_j$ and Fourier truncations $A^{[j]},W^{[j]}$ at $|h|+|l|\le K_j$. The strip norms at $s_j$ are uniformly bounded. On width $3s_{j+1}$ the difference of adjacent truncations, including first derivatives and parameter Lipschitz bounds, is $O(s_j^{r-n-2})$. Indeed the shell contains $O(K_j^{n+1})$ terms, each bounded by $C K_j^{-r}$ before differentiation, and the complex exponential factor is bounded on this strip. Write $B=3N+4=9n+25$. Then $r-n-2=B+4$.

For fixed large $K_0$, solve $D_\omega S^0=-W^{[0]}$. The stronger divisor bound makes the gradient and its parameter Lipschitz norm arbitrarily small as $\Gamma$ grows. In a difference of coefficients, if one vanishes it suffices to use the divisor at the other parameter. The translation $I=I'+S_x^0,\ J=J'+S_t^0$ gives $b=A^{[0]}S_x^0$ and $e=(S_x^0)^\top A^{[0]}S_x^0/2$. Choose $\Gamma$ so that $\varepsilon_0\le s_0^B$ and the initial translation is as small as needed, also in two angular derivatives. The averaged matrix has a uniform inverse bound.

Assume $\varepsilon_j\le s_j^B$. Apply the step with $d=s_j/20$, retaining width $0.7s_j$ before restriction to $s_{j+1}$. At the new coordinates replace the original truncation by the next one. Write $X_j$ for the cumulative inverse angular map and $\zeta_j+M_j I'$ for the original spatial momentum in these coordinates. The extra Hamiltonian is exactly

$$
\Delta W\circ X_j+
\tfrac12(\zeta_j+M_j I')^\top(\Delta A\circ X_j)(\zeta_j+M_j I'),
$$

where the deltas denote the two changes of truncation.

Here are details of the domain and derivative control. The single-step inverse displacement, momentum translation, and deviation of the momentum matrix from the identity are $O(s_j^{B-2N})$ with Lipschitz bounds. On the spare strip before $s_{j+1}$, Cauchy estimates allow two additional angular derivatives at cost $O(s_j^{-2})$. The estimates use the full angular variable, with the time component unchanged. The derivative product is bounded by $\prod_j(1+C s_j^{B-2N-1})$, which can be made strictly less than two. For parameter differences, the chain rule bounds the accumulated displacement by the sum of the step bounds times that product. Differentiating once more gives a convergent bound controlled by $C\sum_j s_j^{B-2N-2}$, using the same products. For an old affine map $\zeta+M I$ and one new step with inverse angle $Y$, linear part $D$ and shift $q$ in the new angles, the updated pair is $(\zeta\circ Y+(M\circ Y)q,(M\circ Y)D)$. The same estimates follow by the product rule. These estimates apply also to the forward maps on the real torus. Since every inverse is real on real angles, partial compositions from width $s_{j+1}$ stay within twice that width. The last single inverse is defined on $0.7s_j$ and every earlier inverse has available width at least $1.4s_j$. This establishes the required domains without controlling the absolute value of the frequency.

Consequently each coefficient added by changing truncation is $O(s_j^{B+4})$, also for parameter differences. The extra angular derivative in the shell estimate controls composition with $X_j$. The induction closes because

$$
C s_j^{2B-3N}+C' s_j^{B+4}\le s_{j+1}^B
$$

for large $K_0$. The matrix changes sum to at most $C\sum_j(s_j^{B-2N-1}+s_j^{B+4})$, which can be made smaller than the margin in fixed bounds for the matrices and their averaged inverses. Choose these bounds first with room to spare, then $K_0$, then $\Gamma$.

Pull back $I'=J'=0$ after each step and express the graph over the original angles. Each resulting one-form is closed. Its increments are the pullbacks of $\alpha\cdot dx+dS$ by the preceding forward angular maps. The estimates just proved, applied also to $S_t$ and the time derivatives of $u$, give convergence in real $C^1$ and small Lipschitz bounds for the spatial component. The angular derivative of the restricted original Hamiltonian tends to zero because the transformed remainder has derivative $O(s_j^{B-1})$, the angular maps have bounded derivatives and the omitted Fourier tail tends to zero in $C^1$. This last passage is made at fixed $\omega$. It proves constancy on the limiting closed graph.

## The global upper bound

Take all $\omega$ satisfying the strong bound for every $h\ne0$ and every integer $l$. Denote this set by $\mathcal D$. The weak bound holds with $\gamma=1$ when $\Gamma\ge1$, including $h=0,l\ne0$. Translate $p=\omega+I$. Then $A=\mathrm{Id}$ and $W=V$ has no purely temporal terms. The lemma gives, at each base point, momenta $\Psi(\omega)=\omega+u(\omega)$ with $\sup|u|+\operatorname{Lip}u<1/2$.

On each graph $p=P(x,t)$ the extended form, after subtraction of a constant times $dt$, is $P\cdot dx-H(x,P,t)\,dt$. Closedness gives invariance by Hamilton's equations. On the universal cover it has a primitive. Along any path the action minus the endpoint difference of this primitive is

$$
\tfrac12\int|\dot x-P(x,t)|^2\,dt .
$$

Graph trajectories attain equality and have no negative second variation.

For fixed $(x,t)$ extend $u$ without increasing its Lipschitz constant by Kirszbraun's theorem, then project to the closed ball of radius $1/2$. The extension of $\Psi$ is bi-Lipschitz on the whole space, since solving $\omega=p-u(\omega)$ is a contraction. Bad momenta must be images of excluded frequencies. It suffices to consider $|\omega|\le R+1$. The volume of a single excluded slab in this ball is at most

$$
C_n(R+1)^{n-1}\frac{\Gamma}{|h|(1+|h|+|l|)^\tau}.
$$

The series converges because $\tau>n+1$ and the nonzero lattice lengths have a positive lower bound. The Lipschitz volume inequality and integration of the original measurable sections give $B(R)=O(R^{n-1})$. There is no need to choose the extensions measurably in the base point.

For each $\varepsilon>0$ keep finitely many terms of this series with tail below $\varepsilon$ after the fixed volume factors. Bounded displacement puts every retained image in one of finitely many slabs $|p\cdot e_k|\le L$ with $L$ independent of $R$. Outside their union the limsup of the normalized bad volume is at most $\varepsilon$.

## The leading coefficient for traveling projections

Work in one retained direction. Write $e=e_k$, $\theta=k\cdot x-ct$, $d=c/|k|$ and $V_k=U(\theta)$. For a constant projection choose $c=0$. In the moving frame the one-dimensional energy is

$$
E=\tfrac12(p\cdot e-d)^2+U(\theta).
$$

At a regular energy below $M=\max U$, two successive turning points give two zeros of the nonzero Jacobi field obtained from the moving velocity. Critical energies have measure zero by Sard's theorem. Their phase preimage is null by the energy change of variables away from $p\cdot e=d$, itself null. Above $M$ each rotation lies on a closed graph as shown next. Integrating the length of the subcritical momentum interval gives the stated $\mu_k$.

### Straightening the rotations

For either sign define

$$
w(\theta)=\pm\sqrt{2(E-U(\theta))},\qquad
\nu=\left(\int_0^1 w(\theta)^{-1}\,d\theta\right)^{-1}.
$$

On each branch $|\nu|$ increases strictly with $E$ with nonzero derivative. It ranges from zero to infinity. At a maximum, $M-U(\theta)\le C|\theta-\theta_*|^2$ makes the absolute reciprocal integral diverge as $E\downarrow M$. For $\omega=\omega_\perp+e(d+\nu)$ use

$$
P_0=\omega_\perp+e(d+w(\theta)).
$$

The form $P_0\cdot dx-(|P_0|^2/2+U)\,dt$ is closed by $ww'=-U'$ and symmetry of the spatial derivative. Let $h$ have mean zero and $1+h'=\nu/w$. The derivative has mean zero after subtracting one, and the primitive inherits every period of $U$. In particular the following angular change is well-defined in time even for nonintegral $c$, so we may set

$$
y=x+e\,h(\theta)/|k|.
$$

Its longitudinal derivative is $\nu/w>0$ and its transverse derivative is the identity. It is a torus diffeomorphism of degree one. Along the averaged graph $y_t+y_xP_0=\omega$. The canonical transformation

$$
p=P_0+y_x^\top I,\qquad
J_{\rm old}=-|P_0|^2/2-U+J+y_t\cdot I
$$

changes the canonical form by exactly the closed form above. The extended Hamiltonian now has the form of the lemma with

$$
A=(y_xy_x^\top)\circ x(y,t),\qquad W=(V-V_k)\circ x(y,t).
$$

All spatial frequencies of $W$ parallel to $k$, including zero, vanish. Indeed the inverse change shifts each transverse fiber rigidly onto another such fiber, preserving its normalized measure, and $V-V_k$ has zero mean on each one.

### Covering the rotating part of a slab

Treat the two branches separately on $\delta\le|\nu|\le L'$ for fixed $0<\delta<L'$. The matrices are uniformly positive. All derivative and parameter bounds in the lemma hold independently of $\omega_\perp$. For the finite smoothness assertion, the energy stays separated from $M$, $w$ stays away from zero and the angular derivative of the inverse change is bounded. Differentiating the scalar energy relation, the primitive and the inverse relation through $r+2$ orders controls $r$ angular derivatives of $A,W$ and one parameter derivative. This uses fewer than $10n+40$ derivatives of $V$. At any physical base point the map $\omega\mapsto P_0$ is bi-Lipschitz because $dw/d\nu$ has positive upper and lower bounds on the branch. Extend the longitudinal map linearly with positive slope at both endpoints.

Require the weak bound with small $\gamma$ on all nonzero spatial indices parallel to $k$ and the strong bound with $\Gamma'$ on all nonparallel indices. For each fixed $\gamma$ take $\Gamma'$ large. The lemma gives physical momenta differing from $P_0$ by an arbitrarily small bounded Lipschitz function of the parameter. This follows from the first angular derivative estimate on $P$ when evaluating it at the parameter-dependent angle $y$. Extend and truncate this perturbation as above, with Lipschitz bound less than half the lower bi-Lipschitz constant of $P_0$. The perturbed map is a global bi-Lipschitz homeomorphism, by contraction after applying $P_0^{-1}$. Indeed, if a target is inside the unperturbed image of the parameter interval by more than the perturbation amplitude, the unperturbed value at its perturbed preimage must still lie inside that image.

Restrict to $|\omega_\perp|\le R+1$. On the bounded $\nu$ interval the total excluded volume from parallel indices is $O(\gamma(R+1)^{n-1})$, by summing the thicknesses in $\nu$. For nonparallel indices it is $O(\Gamma'(R+1)^{n-2})$. Indeed the projection of the dual lattice to $k^\perp$ is a lattice since $k$ is primitive and extends to a lattice basis. Each nonzero projected length is bounded below. Estimate the transverse slab thickness at fixed $\nu$, then integrate in $\nu$. Both sums converge for the chosen $\tau$. The volume distortion constants are uniform for the fixed compact branch.

For $|p\cdot e|\le L$ and $E\ge M+\zeta$ with $\zeta>0$, choose a slightly larger compact branch than the one needed, providing the fixed margin above. Divide by $R^{n-1}$ and first send $R$ to infinity with $\gamma,\Gamma'$ fixed. Then send $\gamma$ to zero. The normalized contribution of this region vanishes. Finally send $\zeta$ to zero. The layer at the separatrix has vanishing limiting volume by dominated convergence. Thus the slab contributes at most $\omega_{n-1}\mu_k$ in the limsup. Sum over the finite family from the tail estimate and then let $\varepsilon$ tend to zero. The lower bound proves equality.

## Directional distribution

Push forward $R^{1-n}{\bf1}_{\mathcal B}{\bf1}_{\{|p|\le R\}}\,dx\,dt\,dp$ by $(x,t,p)\mapsto(x,t,p/R)$ to obtain $\nu_R$. In the traveling-projection case,

$$
\nu_R\Longrightarrow
\sum_k m_k(x,t)\,dx\,dt\,
\mathcal H^{n-1}\big|_{k^\perp\cap\overline B_1}.
$$

The finite-time version holds at every time covered by the finite-time theorem. For a nonnegative continuous test function, the slab argument gives the lower inequality since $v+\sigma e_k/R$ tends to $v$. This one-sided conclusion also holds for general potentials. Where total mass converges, applying the same lower inequality to the supremum of the test function minus that function gives equality. For the finite-time statement replace $m_k,\mu_k$ by $m_{k,T},\mu_{k,T}$ throughout. The limiting measure gives no mass to zero momentum since $n\ge2$. By polar coordinates, projecting onto direction and integrating out the base gives

$$
\frac1{n-1}\sum_k\mu_k\,
\mathcal H^{n-2}\big|_{k^\perp\cap S^{n-1}}.
$$

For $n=2$ each resonant line contributes two antipodal atoms.

## Nonflat metrics

For a smooth nonflat torus metric, [Burago and Ivanov](https://doi.org/10.1007/BF01896241) imply existence of a geodesic with conjugate points. Lengthen its interval to get a strictly negative test and rescale to a speed between $1/4$ and $1/2$. At initial velocity $Rv$ use time $\tau=R(t-t_0)$. The rescaled geodesic equation has added potential $R^{-2}V(x,t_0+\tau/R)$. On the fixed interval the solutions and the rescaled second variations converge to the geodesic ones, uniformly in the initial phase. Strict negativity persists in a fixed open set of $(x,v,t_0)$ for all large $R$. The metric change from velocity to momentum has Jacobian bounded above and below on the compact base. With the metric momentum norm as cutoff the bad volume is therefore of order $R^n$, the reverse bound following from the whole ball. For a flat metric one can use Euclidean lattice coordinates. This proves the finite-volume rigidity implication in either case.
