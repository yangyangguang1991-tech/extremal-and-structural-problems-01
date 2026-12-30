# Explicit potentials and invariant graphs at high momentum

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A086

For the circle equation $\dot x=p,\ \dot p=-V_x$ we construct an analytic potential of space and time periods one, outside the traveling-wave class. For $0<|\epsilon|\le2\cdot10^{-5}$ the construction uses a single contraction. An open invariant union of periodic graphs contains every point with $|p|\ge1.51$. The example $\epsilon=10^{-5}$ fixes all numerical parameters.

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

At frequency $t-2x$ the second-order cosine coefficient is two. For speed $1/2$, the two primary oscillatory terms of the linear momentum response are $2\cos(2\pi r_0)-2\cos(2\pi s_0)$. Half their squared sum with the indicated signs contributes minus two at that same difference frequency. This sign check does not give a global low-speed foliation.

## Checks

The supplied rational program verifies the scalar estimates using $3<\pi<22/7$. It checks an invariant ball and a uniform momentum margin. The construction is defined by the full analytic iteration. The program does not replace the existence proof or approximate it by unverified spectral truncation.
