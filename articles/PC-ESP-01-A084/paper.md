# Integrability at infinity beyond traveling waves

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A084

We construct small doubly periodic analytic potentials for $\dot x=p$, $\dot p=-V_x$ on the circle. An open invariant neighborhood of both ends in momentum is foliated by analytic periodic graphs, with rigid rotation dynamics in suitable coordinates on each graph. The potentials are outside the traveling-wave class even after addition of a function of time alone.

[Bialy's first question in item 3](https://arxiv.org/pdf/1505.07971#page=3), restated as [Question 3](https://arxiv.org/pdf/2602.12896#page=2), asks whether other potentials yield total integrability at infinity. We use the local equations of [Gibbons and Tsarev](https://www.ma.ic.ac.uk/~jgibbons/PAPER2.PDF) and the inverse formulation of [Pavlov and Tsarev](https://arxiv.org/pdf/1306.3737#page=6). The period construction was inspired by [Dave Goel's preprint](https://hexagonmath.org/pdf/2612.00314v3) on a different geodesic problem. We derive the closing conditions for the present equation below.

## Two independent profiles

Let $C_1,C_2$ be nonconstant even real analytic functions of period one, normalized by $C_i(0)=0$. The construction gives
$$
 V_\epsilon(x,t)=\epsilon(C_1(t-x)+C_2(x))+O(\epsilon^2)
$$
for all sufficiently small real $\epsilon$. In particular, $C_i(y)=\cos(2\pi y)-1$ gives two transverse modes. The higher terms are specified implicitly, and the truncated expression alone is not claimed to work.

In auxiliary coordinates $r,s$ of period one use the real Wiener algebra with norm $\sum_{k,l}|\widehat h_{kl}|\exp(\delta(|k|+|l|))$. Take $\delta>0$ small enough to include the first derivatives of both profiles. The one-variable versions use one index. Products are continuous by submultiplicativity, and inversion near a nonzero constant is analytic. Let $M_r$ average in $r$ and let $J_r$ set the zero $r$ frequency to zero and multiply every other by $1/(2\pi i k)$. Then $\partial_rJ_r=1-M_r$ and $M_rJ_r=0$. On odd functions of $r$ put $I_r h=J_rh-(J_rh)(0,s)$. This bounded operator integrates from zero and produces a periodic even function. Use the corresponding operators in $s$.

## Compatibility on the auxiliary torus

For small real constants $A_0,B_0$ and odd functions $f(r),g(s)$ put $A=1+A_0+I_rf$, $B=B_0+I_sg$. Seek $u,v,a,b$ with $d=a-b$ satisfying
$$
 \begin{aligned}
 u&=\epsilon C_1'(r)+I_s(2uv/d^2),& v&=\epsilon C_2'(s)+I_r(2uv/d^2),\\
 a&=A-I_s(v/d),& b&=B+I_r(u/d).
 \end{aligned}
$$
Here $u$ is odd in $r$ and even in $s$, $v$ has the opposite parities, and $a,b$ are even separately. Every $I$ acts on an odd input in its coordinate. At zero parameters the solution is $(0,0,1,0)$. Bringing the right sides to the left gives a derivative in the four unknowns that is block lower triangular with identity diagonal. The analytic implicit function theorem in the fixed Banach space gives a unique nearby solution with $d$ uniformly close to one.

Thus $u_s=v_r=2uv/d^2$, $a_s=-v/d$ and $b_r=u/d$. The form $u\,dr+v\,ds$ is closed and has zero periods by parity. Denote its primitive vanishing at the origin by $W$. To retain the same analytic width solve separately for
$$
 \alpha=f+I_s(v\alpha/d^2-3uv/d^3),\qquad
 \beta=g+I_r(u\beta/d^2+3uv/d^3).
$$
The linear parts have small norm, giving analytic dependence by inversion. Differentiation on a slightly narrower strip shows that $a_r,b_s$ satisfy precisely these equations there. Uniqueness on that strip identifies $\alpha=a_r,\ \beta=b_s$, giving the desired fixed-width regularity.

## Closing both periods

Seek $x_r=bt_r$ and $x_s=at_s$. On the space of functions odd under simultaneous reversal solve
$$
 H=(\beta R-\alpha S)/d,\qquad R=1+J_sH,\qquad S=1+J_rH .
$$
The linear part has small norm. Both $R,S$ are even under simultaneous reversal. To have $R_s=S_r=H$ we need $M_sH=M_rH=0$. These two averages are odd functions of $r,s$ respectively. At zero parameters, varying just $f,g$ gives $\delta H=\delta g-\delta f$. The derivative of the pair of averages is $(-\delta f,\delta g)$, an isomorphism. Apply the implicit function theorem to select $f,g$ solving both equations. For $\epsilon=0$ the selected functions vanish for every sufficiently small pair of constants.

The forms
$$
 dt=R\,dr+S\,ds,\qquad dx=bR\,dr+aS\,ds
$$
are closed, since $(bR)_s-(aS)_r=\beta R-\alpha S-dH=0$. The periods of a closed form on this torus equal the averages of its coefficients. The periods of $dt$ are $(1,1)$. Those of $dx$ at $\epsilon=0$ are $(B_0,1+A_0)$, so the derivative in the constants is invertible. A final implicit function argument sets these periods to $(0,1)$. Choose zero integration constants at the origin. The map is a $C^1$ perturbation of $(x,t)=(s,r+s)$ of order $O(\epsilon)$. It has Jacobian $-dRS\ne0$ and integral period matrix of determinant $-1$. The local diffeomorphism is a one-sheeted covering and therefore a global analytic diffeomorphism.

Define $V(x,t)=W(r,s)$ by the inverse map. The first-order solution for $u,v$ and the normalization at zero give the claimed expansion. A nonzero spatial mode $(k,l)$ of a traveling wave $U(x-\nu t)+f(t)$ must satisfy $l+\nu k=0$, by applying $\partial_t+\nu\partial_x$ to $V_x$. Take a nonzero Fourier mode of each profile. Their leading coefficients persist for small nonzero $\epsilon$ and require $\nu=1$ and $\nu=0$ respectively. Thus no such representation exists.

## Invariant graphs at both ends

For a prescribed $p(0,0)=P$ consider
$$
 p_r=u/(a-p),\qquad p_s=v/(b-p).
$$
Substituting the four differential equations into the difference of mixed derivatives gives $(-dW_{rs}+2uv/d)/((a-p)(b-p))=0$. Thus the equations are compatible away from the poles. With $z=1/p$ they become
$$
 z_r=uz^3/(1-az),\qquad z_s=vz^3/(1-bz).
$$
These equations extend analytically and remain compatible at zero. First solve in $s$ at $r=0$, then in $r$ at each $s$. The residual of the first equation solved satisfies a homogeneous linear equation along the second integration with zero initial value, so both equations hold.

For sufficiently small $|z_0|=|1/P|$, the right sides are uniformly $O(|\epsilon||z|^3)$ on a unit square and their $z$ derivatives are $O(|\epsilon||z|^2)$. Integrating over paths of length at most two and using the scalar variation equations gives $z=z_0+O(|\epsilon||z_0|^3)$ and $\partial_{z_0}z=1+O(|\epsilon||z_0|^2)$. In particular, for large $|P|$ we have $p=P+O(|\epsilon|/|P|)$ and $\partial_P p=1+O(|\epsilon|/P^2)>0$. The family covers a full neighborhood of both ends by monotonicity and uniform displacement.

For fixed other coordinate and fixed dependent variable, each right side is odd and periodic in its own coordinate. It is therefore odd about $1/2$. The solution reflected through that midpoint solves the same initial value problem there. Uniqueness gives return to the starting value at the end of each period. This gives doubly periodic analytic solutions.

In physical coordinates write $p=\pi(x,t;P)$. Inverting the coordinate differentials gives
$$
 \pi_t+\pi\pi_x=\frac{(a-p)p_r/R-(b-p)p_s/S}{d}
 =\frac{u/R-v/S}{d}=-V_x .
$$
The graph is therefore invariant. Since the derivative $\rho=\partial_P\pi$ is positive, these graphs are disjoint. It is their union that is invariant. A set cut out by a fixed momentum threshold need not be invariant.

### Dynamics on a graph

The differentiated equation gives $\rho_t+(\rho\pi)_x=0$. Thus $\rho\,dx-\rho\pi\,dt$ is closed with positive spatial period $m=\int_0^1\rho\,dx$. On the universal cover, divide by $m$ and integrate to a function $\Theta$ with space increment one and time increment $-\omega$. It is constant on a trajectory and $\Theta_x>0$. Hence the time-one map on the graph is analytically conjugate to rotation by $\omega$. Additionally $\pi\,dx-(\pi^2/2+V)dt$ is closed. The identity
$$
 \dot x^2/2-V=(\dot x-\pi)^2/2+\pi\dot x-(\pi^2/2+V)
$$
shows that lifted graph trajectories minimize action between fixed space-time endpoints.

## Scope

This argument is local in inverse momentum and gives existence for each fixed pair of profiles. It provides neither a uniform smallness threshold over arbitrary analytic data nor global integrability of the full phase cylinder. Its reproducible steps are the three invertible linearizations, the zero-period equations and exact reflection in each auxiliary coordinate.
