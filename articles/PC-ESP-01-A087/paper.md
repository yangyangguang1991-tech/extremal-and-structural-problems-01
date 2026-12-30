# Partitioning phase space and measuring trajectories with conjugate points

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A087

For the circle equation $\dot x=p,\ \dot p=-V_x$ we study one explicit analytic family with $0<\epsilon\le2\cdot10^{-5}$. Let $\mathcal M$ consist of phase points without conjugate points along the complete trajectory, as in [Bialy's formulation](https://arxiv.org/pdf/1505.07971#page=2). A conjugate pair means two distinct zeros of a nonzero solution of $\ddot J+V_{xx}(x(t),t)J=0$. We identify $\mathcal M^c$ with the interiors of two resonance regions near speeds zero and one, including their centers and excluding their boundaries. With volume $dx\,dt\,dp$ over one period of space and time, we obtain
$$
 \operatorname{Vol}(\mathcal M^c)=\frac{16}{\pi}\sqrt\epsilon-
       \frac{32}{3\pi}\epsilon^{3/2}+O(\epsilon^{5/2}).
$$
The proof includes the construction of the potential. The cancellation of the leading displacement of the two boundary branches is used to control the remainder.

[Bialy's first question in item 3](https://arxiv.org/pdf/1505.07971#page=3), restated as [Question 3](https://arxiv.org/pdf/2602.12896#page=2), asks whether other potentials yield total integrability at infinity. We use the local equations of [Gibbons and Tsarev](https://www.ma.ic.ac.uk/~jgibbons/PAPER2.PDF) and the inverse formulation of [Pavlov and Tsarev](https://arxiv.org/pdf/1306.3737#page=6). The period construction was inspired by [Dave Goel's preprint](https://hexagonmath.org/pdf/2612.00314v3) on a different geodesic problem. We derive the closing conditions for the present equation below.

## A quantitative construction

Let $0<|\epsilon|\le2\cdot10^{-5}$, put $e=|\epsilon|$, and set $C(y)=\cos(2\pi y)-1$. Both auxiliary coordinates $r,s$ have period one. In the real Wiener algebra use $\|w\|=\sum_{k,l}2^{|k|+|l|}|\widehat w_{kl}|$, and the corresponding one-variable norm. The weight is submultiplicative. Write $M_s$ for the average in $s$ and $\langle\cdot\rangle$ for total average. The operator $J_s$ deletes the zero $s$ frequency and multiplies other coefficients by $1/(2\pi i l)$. Set $I_s w=J_sw-(J_sw)|_{s=0}$ and use the analogous operators for $r$. We have $\|J\|<1/6$, $\|I\|<1/3$ and $\|M\|\le1$. The $I$ operators act on functions odd in the indicated coordinate, hence integrate from zero. Also $\|C'\|=4\pi<13$.

Start the variables $(u,v,a,b,\alpha,\beta,H)$ at $(0,0,1,0,0,0,0)$. The pair $u,\alpha$ is odd in $r$ and even in $s$, while $v,\beta$ has the opposite parities. Both $a,b$ are separately even. The function $H$ is odd under simultaneous reversal. Use the maximum norm with the $H$ component divided by four and measure displacements from the indicated center. In each step first compute from the old variables
$$
 \begin{aligned}
 d&=a-b,\qquad R=1+J_sH,\qquad S=1+J_rH,\\
 A_*&=I_s(v\alpha/d^2-3uv/d^3),\qquad B_*=I_r(u\beta/d^2+3uv/d^3),\\
 E&=(d^{-1}-1)(\beta-\alpha)+d^{-1}(\beta J_sH-\alpha J_rH),\\
 f&=M_s(E-A_*),\qquad g=-M_r(E+B_*),\\
 a_*&=I_r f-I_s(v/d),\qquad b_*=I_s g+I_r(u/d).
 \end{aligned}
$$
Then update simultaneously by
$$
 \begin{aligned}
 u^+&=\epsilon C'(r)+I_s(2uv/d^2),&v^+&=\epsilon C'(s)+I_r(2uv/d^2),\\
 a^+&=1+a_*-\langle a_*S\rangle,&b^+&=b_*-\langle b_*R\rangle,\\
 \alpha^+&=f+A_*,&\beta^+&=g+B_*,\\
 H^+&=\beta-\alpha+E .
 \end{aligned}
$$
The parities are preserved. In particular $E$ is odd under simultaneous reversal, so $f,g$ are odd in their respective variables.

### Contraction

On the closed ball of radius $h_0=10^{-3}$, $\|d-1\|\le2h_0$. The geometric series bounds $\|d^{-1}\|\le1.003$, $\|d^{-1}-1\|\le0.0021$ and $\|d^{-2}\|,\|d^{-3}\|\le1.01$. In unit directions $\|\delta d\|\le2$, so derivative bounds for these three inverse powers are $2.02,4.1,6.1$. Each $JH$ has norm at most $4h_0/6$ and derivative at most $4/6$. Writing $h=h_0$ just in the following estimates, the product rule gives
$$
 \begin{aligned}
 \max(\|\delta A_*\|,\|\delta B_*\|)&\le(2.02h+4.1h^2+3(2.02h+6.1h^2))/3<0.0028,\\
 \|\delta E\|&\le4.04h+0.0042+1.003(16h/6)+2.02(8h^2/6)<0.011,\\
 \max(\|\delta f\|,\|\delta g\|)&<0.014,\\
 \max(\|\delta a_*\|,\|\delta b_*\|)&\le(0.014+1.003+2.02h)/3<0.34 .
 \end{aligned}
$$
Since $a_*,b_*$ vanish at the center, both have norm at most $0.34h$. Their normalized updates have derivative at most $0.34(2+4h/6)+0.34h(4/6)<0.681$. For $u,v$ use $2(2.02h+4.1h^2)/3<0.0014$. For $\alpha,\beta$ use $0.014+0.0028<0.017$. For $H$ use $(2+0.011)/4<0.503$. A common contraction constant is $0.7$.

The center moves by at most $13e$ and $13e+0.7h_0<h_0$. Thus there is a unique fixed point in the ball, at distance at most $44e$. After $j$ complete steps the error is at most $44e(0.7)^j$. These are full function iterations. Truncating Fourier series requires separate tail estimates. The equations are analytic in the parameter near zero by the Banach implicit function theorem, since the derivative in the variables of the update has norm below one.

### Coordinates and the potential

At the fixed point
$$
 u_s=v_r=2uv/d^2,\qquad a_s=-v/d,\qquad b_r=u/d .
$$
Also $a_r=\alpha$ and $b_s=\beta$. For instance, on a narrower analytic strip differentiation gives $a_r=f+I_s(va_r/d^2-3uv/d^3)$. Its linear part has norm below one, so uniqueness identifies $a_r$ with $\alpha$. The equation for $b_s$ follows in the same way. Thus the derivatives have the required original width.

The form $u\,dr+v\,ds$ is closed with zero periods by parity. Its primitive $W$ vanishing at zero satisfies $W(r,0)=\epsilon C(r)$ and $W(0,s)=\epsilon C(s)$. The definitions of $f,g$ and the odd parities give $M_sH=M_rH=0$. Hence $R_s=S_r=H=(\beta R-\alpha S)/d$, and
$$
 dt=R\,dr+S\,ds,\qquad dx=bR\,dr+aS\,ds
$$
are closed since $(bR)_s-(aS)_r=\beta R-\alpha S-dH=0$. Their periods are the averages of their coefficients. The first has periods $(1,1)$. The two mean subtractions and $\langle R\rangle=\langle S\rangle=1$ give $(0,1)$ for the second. Fix $x=t=0$ at the origin. The Jacobian is $-dRS$ and $d,R,S>0$. The period matrix has determinant $-1$, so the induced local diffeomorphism between tori is a one-sheeted analytic covering.

Set $V(x,t)=W(r,s)$ via the inverse map. Integrating along two coordinate segments in a unit square gives
$$
 |t-r-s|\le59e,\qquad |x-s|\le118e,\qquad
 |W-\epsilon(C(r)+C(s))|\le2700e^2.
$$
Indeed $R,S$ differ from one by at most $4(44e)/6$ and $a-1,b$ have norm at most $44e$. The nonlinear corrections in $u,v$ are at most $0.68(44e)^2$ each. Consequently
$$
 \|V-\epsilon(C(t-x)+C(x))\|_\infty\le(2700+2\pi(59+236))e^2<4600e^2 .
$$
The modes $(1,0)$ and $(-1,1)$ have magnitudes at least $e/2-4600e^2>0$. If $V=U(x-\nu t)+f(t)$, every nonzero spatial frequency $(k,l)$ must satisfy $l+\nu k=0$ by differentiating $V_x$ along speed $\nu$. The two modes require $\nu=0,1$ respectively. Thus $V$ cannot be of this form.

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

In fact take any $|P|>3/2$ and use the original momentum equations. On the region $|p|\ge1.49$ both denominators exceed $0.488$ in magnitude, so a path of length at most two changes $p$ by at most $2\cdot10^{-3}/0.488<0.005$. A first exit is impossible, proving uniform existence on the square. Initial-value variations solve scalar homogeneous equations and stay positive. Thus the family covers every $|p|\ge1.51$ by the displacement bound and monotonicity. For the two ends the reciprocal equations give analytic coordinates at zero inverse momentum.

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

### Low-order expansion

Writing $S_0(y)=\sin(2\pi y)$, the linearized equations give $\alpha,\beta,H=O(\epsilon^2)$, $a=1-\epsilon\cos(2\pi s)+O(\epsilon^2)$ and $b=\epsilon\cos(2\pi r)+O(\epsilon^2)$. Thus
$$
 t=r+s+O(\epsilon^2),\qquad
 x=s+\epsilon(S_0(r)-S_0(s))/(2\pi)+O(\epsilon^2).
$$
With $r_0=t-x$ and $s_0=x$, the coefficient of $\epsilon^2$ in $V$ is
$$
 2C(r_0)C(s_0)-(S_0(r_0)-S_0(s_0))^2 .
$$
Indeed the mixed derivative $W_{rs}=2uv/d^2$ and the axis data supply the first term, while the inverse coordinate shift supplies the second.

## From the two resonances to scalar levels

Hereafter $h=44\epsilon$. A point with momentum at distance at least $1/8$ from both zero and one lies on a global invariant graph. Indeed, integrate the two momentum equations from that point on a period square. While the denominators exceed $0.1$ in magnitude the displacement is at most $20h$. Since $1/8-21h>0.1$, there is no first exit. The period return based at any point is the identity, either by conjugating the return from zero or by reflecting the two subintervals about successive half-period centers. Solutions extend over the square by compatibility. The action identity implies absence of conjugate points, since a minimizing segment cannot contain a conjugate point strictly before its endpoint and the segment can always be lengthened.

Write $U(y)=\epsilon C(y)$. In the band near $c=1$ set $y=r,z=s$, $A(y)=a(r,0)$ and solve $B_s=v/(b-B)$ with $B(r,0,q)=q$. Near $c=0$ set $y=s,z=r$, $A(y)=b(0,s)$ and solve $B_r=u/(a-B)$ with $B(0,s,q)=q$, using $r,s$ for the arguments in this last initial condition. In both cases we write $p=B(y,z,q)$ in the reordered coordinates. For $|q-c|\le1/4$ the denominator exceeds $1/2$ in magnitude by the first-exit estimate $1-1/4-3h>1/2$. We have $|B-q|\le2h$ and $B_q>0$. Reflection and uniqueness give both periods. Setting $q=A(y)$ recovers $a$ in the first band and $b$ in the second by their differential equations. Each point with $|p-c|\le1/8$ therefore has a unique inverse with $|q-c|\le1/8+2h<0.127$.

In the first band compatibility gives $B_r+B_q U'(r)/(A-q)=u/(a-B)$ off $q=A$. Indeed the residual solves a homogeneous linear equation in $s$ and vanishes at $s=0$. The sign of $a-B$ is fixed for $q\ne A$. In the second band the corresponding identity is $B_s+B_q U'(s)/(A-q)=v/(b-B)$ in the original coordinates. The physical velocities satisfy
$$
 \dot r=(a-p)/(dR),\qquad \dot s=(p-b)/(dS),\qquad
 \dot p=(u/R-v/S)/d .
$$
Substitution gives $(\dot y,\dot q)=\sigma\gamma(q-A(y),-U'(y))$, where $\sigma=-1$ near one and $+1$ near zero. The positive multiplier is $(a-B)/(dR(A-q))$ near one and $(B-b)/(dS(q-A))$ near zero. Both extend through $q=A$ by $B_q>0$ and are bounded above and away from zero on compact subbands. At fixed time $y_x$ is $-1/(dR)$ or $1/(dS)$, respectively. Thus vertical tangent vectors correspond to vertical tangent vectors.

### Bounds on a first integral

The even analytic periodic function $A$ can be written $A(y)=\phi(U(y))$ for $-2\epsilon\le U\le0$. Even Taylor expansions at zero and at $1/2$ justify the representation at the endpoints. The fixed-point formulas give $\|A'\|\le7h^2$, since on the axes these derivatives are $f,g$, the norm of $E$ is at most $(4.02+1.003\cdot8/6)h^2$, and the two starred derivative terms have norm at most $1.35h^2$. The Fourier weight gives $\|A''\|_\infty\le7\pi h^2$ by $j/2^j\le1/2$ for integers $j\ge1$. Using $|\sin(2\pi y)|\ge4\operatorname{dist}(y,\tfrac12\mathbb Z)$ yields
$$
 \|\phi'\|_\infty\le7h^2/(8\epsilon)<0.034 .
$$
Extend $\phi$ outside the interval by its endpoint tangent lines, retaining this derivative bound.

Put $q_0=\phi(0)$. Define $K(w,q)$ as the value transported from $(q,w)$ back to $q_0$ by $dw/dq=\phi(w)-q$. Then $K_w>0$, $K_q=(q-\phi(w))K_w$ and $K(0,q_0)=0$. Thus $K(U(y),q)$ is invariant. The minimum at fixed $w$ is $m(w)=K(w,\phi(w))$ with $m'(w)=K_w(w,\phi(w))>0$. On $|q-c|\le1/4$ the scalar variation equation and $0.034\cdot0.251<0.009$ give
$$
 0.99<K_w<1.01,\qquad
 0.495(q-\phi(w))^2\le K(w,q)-m(w)\le0.505(q-\phi(w))^2 .
$$
The second estimate integrates $K_q$ and $|m(w)|\le2.02\epsilon$ on the physical range. Therefore $K<0.01$ when $|p-c|\le1/8$ whereas $K>0.03$ on $|q-c|=1/4$. The relevant level sets remain inside the coordinate chart.

## Conjugate points on the trapped levels

For $0<K<0.01$, both branches are smooth periodic graphs over $y$. Since at fixed time $y$ runs once around the circle and $B_q>0$, each branch gives a global invariant graph in physical coordinates. The action argument applies. The two boundary branches at $K=0$ are limits of positive-level graphs. The minimizing property passes to the limit on each finite lifted segment by convergence of the trajectories and continuous endpoint corrections of comparison paths.

For $m(-2\epsilon)<K<0$ the allowed $y$ form a closed interval strictly inside $(0,1)$, and the branches join smoothly at $q=A(y)$ at both ends. The resulting oval carries a nonzero vector field times a speed bounded above and below in magnitude. The trajectory repeatedly visits both turning points. Vary the initial point tangentially to the oval at fixed time. Invertibility of the flow gives a nonzero transported tangent at all later times. At each turn $\delta y=0$ and hence $\delta x=0$. The resulting Jacobi field is nontrivial and has repeated zeros.

At the center $y=1/2$, $q=A(1/2)$, the vanishing of $A'(1/2)$ makes the linearization the matrix with rows $(0,1)$ and $(-4\pi^2\epsilon,0)$ times $\sigma\gamma(t)$. After a time change this is a harmonic oscillator, again giving repeated zeros. Negative levels have $|q-A|<0.01$ by the preceding estimates, hence $|p-c|<1/8$. This proves both directions of the claimed partition.

## Volume and a uniform remainder

Write $q_\pm(y)$ for the two solutions of $K(U(y),q)=0$. The absolute Jacobian from $(y,z,q)$ to $(x,t,p)$ is $dRS B_q$. Each band's volume equals the integral of this expression over the unit $y,z$ square and $q_-<q<q_+$. It also equals the fixed-time area by area preservation and invariance.

Write $w(l)$ for the solution starting at $w(0)=0$ with $l=q-q_0$, so $w'=-l+\phi(w)-\phi(0)$. Since $\|\phi'\|=O(\epsilon)$, integration and Gronwall give
$$
 w(l)=-l^2/2+O(\epsilon|l|^3),\qquad
 w(l)+w(-l)=-l^2+O(\epsilon^2 l^4).
$$
For the second estimate integrate $\phi(w(t))-\phi(w(-t))$ from zero to $l$ and use the first estimate on both signs.

Let $L=2\sqrt{\epsilon}\sin(\pi y)$ and $r_\pm=\pm(q_\pm-q_0)$. We have $w(\pm r_\pm)=-L^2/2$ and $r_\pm=L+O(\epsilon L^2)$ uniformly, by factoring the difference of squares in the first estimate. Put $g(l)=w(l)+l^2/2$. Since $g'(l)=O(\epsilon l^2)$, replacing $\pm r_\pm$ by $\pm L$ in $g$ costs $O(\epsilon^2L^4)$. Adding the two squared equations now gives $r_+^2+r_-^2=2L^2+O(\epsilon^2L^4)$. Expand about $L$ to obtain
$$
 q_+-q_-=2L+O(\epsilon^2 L^3),\qquad
 (q_++q_-)/2=q_0+O(\epsilon L^2).
$$
At $L=0$ these equalities hold directly. This use of both signs prevents an order-$\epsilon^2$ error in the width.

Uniformly on the band, $R,S=1+O(\epsilon^2)$ and $d=1-\epsilon(\cos(2\pi y)+\cos(2\pi z))+O(\epsilon^2)$. Variation of the scalar transport for $B$ integrates either $v/(b-B)^2$ or $u/(a-B)^2$. At $q=c$ its first-order contribution to $B_q$ is $\epsilon C(z)$. The denominator stays away from zero, so the expansion has uniform $q$ derivatives on the compact subband, by analytic dependence. Thus
$$
 B_q=1+\epsilon C(z)+\epsilon b_1(y,z)(q-c)
          +O(\epsilon^2+\epsilon(q-c)^2)
$$
with bounded $b_1$. The midpoint differs from $c$ by $O(\epsilon)$ and the width is $O(\sqrt\epsilon)$. Integrating the linear term contributes only $O(\epsilon^{5/2})$, as does the remainder. The remaining Jacobian through first order is $1-\epsilon(1+\cos(2\pi y))$. The integrals of $\sin(\pi y)$ and $\sin(\pi y)(1+\cos(2\pi y))$ over $[0,1]$ are $2/\pi$ and $4/(3\pi)$. Substitution of the width and addition of the two bands gives the claimed expansion.

The accompanying scalar checker verifies the contraction, chart margins and elementary bounds. Classification of levels and the cancellation in the integral are analytical arguments.
