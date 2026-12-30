# A family of potentials and the obstruction to algebraic first integrals

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A083

We propose a one-parameter family of real analytic potentials on the circle, periodic with periods one in space and two in time. For all small positive parameters, both high-momentum ends are foliated by invariant analytic graphs and the potential is not a traveling wave modulo a function of time. Outside an at most countable parameter set there is no nonconstant first integral algebraic in the momentum over the field of periodic analytic fractions.

More precisely, let $K=\operatorname{Frac} C^\omega(\mathbb T^2;\mathbb C)$ on this space-time torus. For $D=\partial_t+p\partial_x-V_x\partial_p$ we show, for the indicated generic parameters, that the constants of $K(p)$ and of every algebraic extension are precisely $\mathbb C$. This includes local analytic branches satisfying a polynomial relation over $K(p)$. The analytic graph coordinate near infinity need not have such a relation.

[Bialy's first question in item 3](https://arxiv.org/pdf/1505.07971#page=3), restated as [Question 3](https://arxiv.org/pdf/2602.12896#page=2), asks whether other potentials yield total integrability at infinity. We use the local equations of [Gibbons and Tsarev](https://www.ma.ic.ac.uk/~jgibbons/PAPER2.PDF) and the inverse formulation of [Pavlov and Tsarev](https://arxiv.org/pdf/1306.3737#page=6). The period construction was inspired by [Dave Goel's preprint](https://hexagonmath.org/pdf/2612.00314v3) on a different geodesic problem. We derive the closing conditions for the present equation below.

## Characteristic data on a fixed bidisk

Let $\kappa=2\pi$ and for unit-period auxiliary coordinates put $y=\epsilon(1-\cos\kappa r)$, $z=\epsilon(1-\cos\kappa s)$. Then $(y')^2=H(y)$, $y''=H'(y)/2$, and likewise for $z$, with $H(w)=\kappa^2(2\epsilon w-w^2)$.

Use the Banach algebra of Taylor series $\sum c_{jk}y^j z^k$ with norm $\sum|c_{jk}|\delta^{j+k}$, and the corresponding one-variable spaces. The radius $\delta>0$ will be fixed independently of $\epsilon$. Products are submultiplicative. Integration from zero in either coordinate, denoted $I_y,I_z$, has norm at most $\delta$. Restriction to an axis has norm at most one. Take $A=A_0+I_yu$, $B=B_0+I_zv$ near the constants $1/2,-1/2$ with $u,v$ small one-variable functions. Put $g=a-b$ and solve
$$
 \begin{aligned}
 R&=1+I_z(2RS/g^2),& S&=1+I_y(2RS/g^2),\\
 a&=A-I_z(S/g),& b&=B+I_y(R/g).
 \end{aligned}
$$
On a small fixed ball about $(1,1,1/2,-1/2)$ inversion of $g$ is bounded. The Lipschitz constant of the update in the four unknowns is $O(\delta)$, so choosing the radius and then the parameter neighborhood sufficiently small gives an analytic fixed point. With $\mathcal V=y+I_z S$ one has
$$
 \mathcal V_y=R,\quad \mathcal V_z=S,\quad R_z=S_y=2RS/g^2,\quad a_z=-S/g,\quad b_y=R/g .
$$
On each axis $\mathcal V$ equals the free coordinate. The derivatives satisfy
$$
 a_y=u+I_z(Sa_y/g^2-3RS/g^3),\qquad b_z=v+I_y(Rb_z/g^2+3RS/g^3).
$$
These linear contraction equations have unique solutions at the fixed radius. Differentiating first on a smaller bidisk and using uniqueness identifies those solutions with the actual derivatives.

## Solving the period equations

Seek $x_r=b t_r$, $x_s=a t_s$. Compatibility requires $t_{rs}=(b_s t_r-a_r t_s)/g$, now composing analytic data with $y,z$. Define
$$
 L=I_z(b_z/g),\quad M=-I_y(a_y/g),\quad C=-(a_y/g)e^{M-L},\quad E=(b_z/g)e^{L-M}.
$$
Writing $t_r=e^L U$, $t_s=e^M W$ makes the two mixed derivative equations $U_s=y' C W$, $W_r=z' E U$. Use $U=U_0+y'z'U_1$, $W=W_0+y'z'W_1$. With $\mathcal L_w=H(w)\partial_w+H'(w)/2$, solve with residuals $c(y),d(z)$
$$
 \begin{aligned}
 U_0&=1+H(y)I_z(CW_1),& W_0&=1+H(z)I_y(EU_1),\\
 \mathcal L_z U_1+c&=CW_0,& \mathcal L_y W_1+d&=EU_0 .
 \end{aligned}
$$
When the residuals vanish these equations suffice by differentiation, since $\partial_s(z'U_1)=\mathcal L_z U_1$ and similarly in $r$.

For a given series $f$, decompose $f=\mathcal L_z h+c(y)$ with $h$ in the stronger norm $\sum(k+1)|h_{jk}|\delta^{j+k}$. At zero parameter $\mathcal L_z z^k=-\kappa^2(k+1)z^{k+1}$, so $c=f(y,0)$ and $h_{jk}=-f_{j,k+1}/(\kappa^2(k+1))$. The inverse has norm $O(1/\delta)$. The perturbation $\kappa^2\epsilon(2z\partial_z+1)$ has norm at most $2\kappa^2|\epsilon|$ from the stronger space to the original one. A Neumann series gives analytic inversion with the same bound when $|\epsilon|$ is a sufficiently small multiple of $\delta$. Use the analogous decomposition in $y$. Substitution into the first two equations gives an affine update in $U_0,W_0$ whose linear part is $O(\delta^2)$, since $H$ has norm $O(\delta^2)$ and integration contributes another factor $\delta$.

At $\epsilon=0$ we have $W_0(y,0)=U_0(0,z)=1$. Hence
$$
 c(y)=-u(y)e^{M(y,0)}/g(y,0),\qquad
 d(z)=v(z)e^{L(0,z)}/g(0,z).
$$
At $u=v=0$ the derivatives in the two functions are invertible multiplication operators. The residual derivatives in the two constants vanish. Impose also
$$
 \int_0^1 b(y(r),0)\,dr=-1/2,\qquad
 \int_0^1 a(0,z(s))\,ds=1/2 .
$$
These left sides at zero parameter are $B_0,A_0$ and the integrals depend analytically on the data for $2|\epsilon|<\delta$. Thus the joint derivative is invertible. The analytic implicit function theorem sets both residuals to zero and enforces both periods. Conjugation and uniqueness give real data for real parameters. Crucially, at zero parameter $A\equiv1/2$ and $B\equiv-1/2$ on the entire fixed disks.

## The physical system and graph coordinate

Integrate $dt,dx$ on the auxiliary plane taking zero constants at the origin. Since $t_r(r,0)=t_s(0,s)=1$, the two period increments of $(x,t)$ are $(-1/2,1)$ and $(1/2,1)$. At zero parameter $(x,t)=((s-r)/2,r+s)$. The derivative stays uniformly close to this invertible linear map. Applying its inverse to a target minus the periodic nonlinear remainder gives a global contraction for the preimage. The map is therefore a global real analytic diffeomorphism. The increment lattice contains $(1,0)$ and $(0,2)$. Set $V=\mathcal V(y(r),z(s))$ in inverse coordinates. Then
$$
 V=2\epsilon(1-\cos(2\pi x)\cos(\pi t))+O(\epsilon^2).
$$
The two frequencies with spatial index one and time frequencies $\pm1/2$ persist. They impose incompatible velocities on a representation $U(x-\nu t)+f(t)$, by applying $\partial_t+\nu\partial_x$ to $V_x$.

For large $|q|$ solve $p(0,0)=q$ and
$$
 p_r=y'R/(a-p),\qquad p_s=z'S/(b-p).
$$
Writing $u_0=y'R$ and $v_0=z'S$ gives $(u_0)_s=(v_0)_r=2u_0v_0/g^2$, $a_s=-v_0/g$ and $b_r=u_0/g$. The difference of mixed derivatives is $(-g(u_0)_s+2u_0v_0/g)/((a-p)(b-p))=0$. Integrate along two coordinate segments. The unused equation has residual satisfying a homogeneous scalar equation with zero initial value. In $1/p$ both right sides for the reciprocal are analytic and $O(|\epsilon||p|^{-3})$ near zero, with derivatives in the reciprocal of order $O(|\epsilon||p|^{-2})$. This gives existence on the unit square, $p=q+O(\epsilon/|q|)$ and $p_q=1+O(\epsilon/q^2)>0$. Each equation is odd in its own coordinate about the midpoint, so reflection and uniqueness close both periods.

In physical coordinates $p_t+p p_x=(u_0/t_r-v_0/t_s)/g=-V_x$. This yields invariant graphs covering both ends and an analytic inverse coordinate in reciprocal momentum. The differentiated equation $(p_q)_t+(p p_q)_x=0$ gives a positive invariant density at time zero for the time-two map. Its normalized cumulative distribution $h_q$ conjugates this orientation-preserving circle map to a rotation. The lifted rotation number is $h_q(T_q(0))-h_q(0)$ for the physical return lift $T_q$. It is analytic on each end and equals $2q+O(1)$ since $T_q(0)=2q+O(1/q)$ and $h_q(x)-x$ is bounded. Thus it is nowhere locally constant. Irrational rotations occur densely, and every corresponding trajectory is dense in its space-time graph by flowing the dense time-zero section to each time.

## A single rational function at infinity

Clear the base denominators of a rational integral and write it as $P/Q$ with analytic periodic coefficient functions and $Q$ not identically zero. The identity $QDP-PDQ=0$ holds globally. Fix a base point $b_*$ where $Q$ is a nonzero polynomial and let $f(q)$ be this ratio on the graph there for sufficiently large $|q|$. Along a dense trajectory starting there we have $P=f(q)Q$ initially and then everywhere by analytic continuation in time, even at zeros of $Q$. Density on the graph and then density in $q$ give
$$
 P(b,p_b(q))=f(q)Q(b,p_b(q))
$$
for all bases $b$ and both ends. Here $p_b(q)$ is the graph momentum at $b$.

At any base point some rational function $F_b^*$ of degree at most $N=\max(\deg P,\deg Q)$ represents $f(q)$ at $p_b(q)$. For a degenerate denominator, approach by regular base points, normalize their joint coefficient vectors to unit norm and take a convergent subsequence. The limiting denominator cannot vanish identically since then the numerator vanishes on an interval as well. At the origin $p_b(q)=q$, so $f$ is one rational function on both ends. Constancy of $f$ would give the same constant everywhere by a polynomial identity.

## Two local reflections

On the first axis the graph equation is $dp/dy=1/(A(y)-p)$ and on the other it has the same form with $B$. Denote either function by $a_*$ and its center by $a_c=a_*(0)$. Reverse the equation locally as $Y'(w)=a_*(Y(w))-w$ with $Y(p)=y$. Near $(0,a_c)$ the curve meets $w=a_*(Y(w))$ once locally, since the derivative of the defining difference is one there. Let $\Phi(y,p)$ be the ordinate at this meeting. It is jointly analytic in the data and parameter by analytic ODE dependence and the implicit function theorem. It is constant along a local solution and satisfies
$$
 \Phi(y,a_*(y))=y,\qquad \Phi(0,q)=(q-a_c)^2/2+O((q-a_c)^3).
$$
Indeed at the meeting $Y'=0$ and $Y''=-1$. Taylor expansion back to $Y(q)=0$ first gives a quadratic displacement, then the stated leading coefficient. Choose the analytic coordinate $\psi(q)=(q-a_c)(1+O(q-a_c))$ with $\Phi(0,q)=\psi(q)^2/2$. The two inverse branches are exchanged by $\tau(q)=\psi^{-1}(-\psi(q))$. Both germ families are analytic on a common small parameter interval. At zero parameter the constant axis data give $\tau_1(q)=1-q$ and $\tau_2(q)=-1-q$.

Fix an actual small $0<y<2\epsilon$. Transport initial momentum $p\ne a_*(y)$ back to parameter zero, obtaining $q_y(p)$. This is analytic on both open half-lines separately. Indeed with reverse time $\sigma=y-Y$ the gap $d=p(Y)-a_*(Y)$ satisfies $d'=1/d+a_*'(Y)$. Thus $(d^2)'=2+2d a_*'(Y)$ is positive near zero. Escape to infinity in finite time is impossible as the speed is bounded away from the singularity. For small initial gap the estimate $d(\sigma)^2\le C(d(0)^2+y)$ follows by integration and Gronwall. The whole segment remains in the local chart. As $p$ approaches the center on its two sides, preservation of the gap sign and $\Phi(0,q_y(p))=\Phi(y,p)$ give the two different roots of $\Phi(0,q)=y$.

The meromorphic identities $F_b^*(p)=f(q_y(p))$ near the two ends now continue along the corresponding half-lines, by cross multiplication. The rational left side has the same limit in the Riemann sphere from either side of $a_*(y)$. Thus $f$ takes the same value on the two roots. Varying $y$ and repeating on the other axis gives $f=f\circ\tau_\ell$ as a germ at each center. No overlap between the two germ neighborhoods is assumed.

## A finite obstruction in each degree

For a nonconstant ratio $P_0/Q_0$ of degree at most $N$ the polynomial
$$
 \Omega(p,q)=P_0(p)Q_0(q)-P_0(q)Q_0(p)
 =\sum_{0\le i<j\le N} w_{ij}(p^i q^j-p^j q^i)
$$
is nonzero. Its coefficients satisfy $w_{ij}w_{kl}-w_{ik}w_{jl}+w_{il}w_{jk}=0$ for $i<j<k<l$. Conversely, extend $w$ by skew symmetry and choose $w_{ab}\ne0$. These relations give $w_{ij}=(w_{ai}w_{bj}-w_{aj}w_{bi})/w_{ab}$, realizing a ratio of independent polynomials. This also handles the small degrees with no quadruples.

Impose the vanishing of Taylor coefficients through order $2N$ for each $\Omega(q,\tau_\ell(q))$ at its own moving center. These homogeneous linear conditions have analytic coefficients on the common parameter interval. At zero parameter the expressions are polynomials of degree at most $2N$, so vanishing gives exact identities. Together with the quadratic relations, a nonzero solution would yield a nonconstant rational function invariant under both affine reflections and hence translation by two. A finite pole would produce infinitely many poles. Without finite poles the function is a polynomial and a nonconstant polynomial has no nonzero period.

At zero parameter the homogeneous equations therefore have only the origin as common complex zero. By Hilbert's Nullstellensatz, a power $w_i^{e_i}$ of each variable lies in their ideal. All monomials of degree $m=1+\sum_i(e_i-1)$ then lie in it. Taking homogeneous parts, the products of the equations by monomials of complementary degree span the entire degree-$m$ space. A full-rank minor of their coefficient matrix nonzero at zero parameter remains an analytic function of $\epsilon$. Any common nonzero solution forces this minor to vanish by evaluation on that solution. Its zeros are discrete. Taking the countable union over $N$ proves the parameter assertion. The fixed analytic disks at the outset ensure a common parameter interval for every jet order.

Finally the derivation extends uniquely over algebraic extensions in characteristic zero. Differentiate the monic minimal polynomial of an algebraic integral. The resulting relation of strictly smaller degree forces all coefficient derivatives to vanish. For parameters outside the exceptional set these coefficients are complex constants. Algebraic closure of $\mathbb C$ proves constancy of the integral. The same reasoning applies in a field of meromorphic germs since analytic uniqueness embeds the global coefficient field there.

This argument does not identify any exceptional parameter. The essential checks are the uniform inverse for the residual equations, continuation across possible denominator zeros and the use of the same analytic family in every degree.
