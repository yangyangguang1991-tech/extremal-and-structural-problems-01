# Countably many resonance bands in Bialy's third problem

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A085

## Integrability and the obstruction at infinity

For the time-periodic Newton equation on $\mathbb T=\mathbb R/\mathbb Z$,

$$
\dot x=p,\qquad \dot p=-V_x,\qquad \dot t=1,
$$

the second part of [Bialy's third question](https://arxiv.org/pdf/1505.07971#page=3) asks whether integrability can coexist with failure of total integrability at infinity. The [definition on page 2](https://arxiv.org/pdf/1505.07971#page=2) requires a neighborhood of infinity filled by invariant Lagrangian tori homologous to the zero section for the time-one map. We use the smooth category for those circles and specify the meaning of integrability.

**Proposed construction.** There is a real analytic potential of period one in space and time with a proper smooth first integral $F$ on $\mathbb T^2\times\mathbb R$. Its critical set is a locally finite union of Morse-Bott circles. For every integer $i$ there is a strictly elliptic fixed point of the time-one map near $p=i$, so no neighborhood of infinity is filled by invariant embedded $C^1$ circles. The integral satisfies

$$
F_t+pF_x-V_x F_p=0.
$$

Consequently $F$ commutes with the extended Hamiltonian $e+p^2/2+V$, with $e$ conjugate to time. They are functionally independent on an open dense set of full measure and the connected components of common regular levels are compact. The construction does not give a globally real analytic integral.

We use the equations of [Gibbons and Tsarev](https://www.ma.ic.ac.uk/~jgibbons/PAPER2.PDF) and the inverse and transport formulations in [Pavlov and Tsarev, equations 11 through 13 and 16](https://arxiv.org/pdf/1306.3737#page=6). The fixed analytic strip approach was also inspired by [Dave Goel's geodesic construction](https://hexagonmath.org/pdf/2612.00314v3). The period conditions, uniform estimates and limiting argument for the present potential are given below.

## A system with finitely many phases

Use $S=\{-N,\ldots,N\}$ and independent phases $\xi_j\in\mathbb T$ for $j\in S$. Indices are integers and $\mathrm i$ denotes the imaginary unit. Put

$$
U_i(\xi_i)=\epsilon_i\cos(2\pi\xi_i),\qquad
\epsilon_i=\eta e^{-i^2}.
$$

Choose a small absolute $\delta>0$, then $0<r\ll\delta$ and finally $0<\eta\ll r^3$. All smallness requirements below are uniform in $N$. Write $\partial_j=\partial/\partial\xi_j$. For $i\ne j$ set $C_{ij}=u_j/(a_j-a_i)^2$ and prescribe

$$
\begin{aligned}
\partial_j u_i&=2u_i C_{ij},&
\partial_j a_i&=u_j/(a_j-a_i),\\
\partial_j\phi_{il}&=C_{ij}(\phi_{jl}-\phi_{il}),&
\partial_j w_i&=C_{ij}(w_j-w_i)-\phi_{ij}.
\end{aligned}
$$

On the $i$-axis prescribe row $i$ by

$$
u_i=U_i',\quad a_i=A_i,\quad
\phi_{il}=\delta_{il}+\psi_{il},\quad w_i=0.
$$

The off-diagonal $\psi_{il}(\xi_i)$ are unknown real even functions. With $\delta_{il}$ the Kronecker delta, impose

$$
\psi_{ii}=-\sum_{l\ne i}\psi_{il},\qquad
A_i=i+\sum_{l\ne i}(l-i)\psi_{il}.
$$

### Periodic integration and the free data

For weights $\rho_j\ge2+|j|$ use the analytic Wiener norm

$$
\|f\|_\rho=\sum_{m\in\mathbb Z^S}|\widehat f(m)|
\exp\bigg(\sum_j\rho_j|m_j|\bigg)
$$

with characters $\exp(2\pi\mathrm i m\cdot\xi)$. It bounds the supremum on $2\pi|\operatorname{Im}\xi_j|\le\rho_j$ and is submultiplicative. Setting coordinates to zero and taking means are contractions. Write $M_j$ for the mean in coordinate $j$, $E_{ij}$ for restriction to the $i,j$ plane and $P_{ij}$ for restriction retaining $i$ and all indices at most $j$. Set

$$
I_j f=\int_0^{\xi_j}(f-M_j f)\,d\xi_j .
$$

A nonzero $j$-frequency factor becomes $(\exp(2\pi\mathrm i m_j\xi_j)-1)/(2\pi\mathrm i m_j)$, so $\|I_j\|\le1/\pi$. For each row variable $X_i$ with right side $G_{ij}$ and axis value $X_i^0$ solve

$$
X_i=X_i^0+\sum_{j\ne i} I_j P_{ij} G_{ij}.
$$

Add one condition for each ordered pair,

$$
M_j E_{ij}\big[C_{ij}(w_j-w_i)-\phi_{ij}\big]=0.
$$

Take $u_i$ odd in $\xi_i$ and even in every other coordinate. Take $a_i,\phi_{il}$ even in each coordinate and $w_i$ odd under simultaneous reversal. Integration preserves these requirements. In particular the last right side is even under simultaneous reversal, so its two-coordinate mean is even in $\xi_i$.

Use the sum of the following five norms, writing $\Phi=\phi-\mathrm{Id}$ and omitting the weight subscript,

$$
\begin{gathered}
\sum_i\|u_i\|,\quad\sup_i\|a_i-i\|,\quad\sup_i\|w_i\|,\\
\sup_i\sum_l(1+|i-l|)\|\Phi_{il}\|,\qquad
\sup_i\sum_{l\ne i}(1+|i-l|)\|\psi_{il}\|.
\end{gathered}
$$

Measure the ordered mean constraints in the last norm. Put $\sigma=\sum_i\|U_i'\|$. For $\sup_i\|a_i-i\|<1/4$ the geometric series gives

$$
\|(a_j-a_i)^{-1}\|\le2/|j-i|,\qquad
\|C_{ij}\|\le4\|u_j\|/|j-i|^2 .
$$

The weight $1+|i-l|$ is at most $(1+|i-j|)(1+|j-l|)$. Thus the row sum of the right side for $\phi$ is bounded by a constant times $(\sum_j\|u_j\|)(1+\|\Phi\|_{\rm row})$. The same estimate controls the ordered means, and the off-diagonal row norm controls $\sum_{j\ne i}\|\phi_{ij}\|$ in the equation for $w$. Differentiating the geometric series gives uniform first and second derivative bounds on a fixed smaller ball. The constants are independent of the dimension and the weights.

At zero data the solution is $u=w=\psi=0$, $a_i=i$, $\phi=\mathrm{Id}$. With $\psi$ fixed, the residual of the integral equations has triangular derivative in the order $u,a,\Phi,w$, with identity diagonal and uniformly bounded inverse. If only $\psi$ changes at zero forcing then $\phi_{il}=\delta_{il}+\psi_{il}(\xi_i)$ and $w=0$, because $I_j$ kills a function of $\xi_i$ for $j\ne i$. Thus after solving the first equations the derivative of the mean constraints in $\psi$ is minus the identity. The full inverse is uniformly bounded. Subtracting the residual multiplied by this inverse gives a contraction on a fixed small ball by the second derivative estimate. For small $\sigma$ it preserves that ball and gives a unique small solution of norm $O(\sigma)$.

The factor $u_i$ in its own equations also gives $\|u_i\|\le\|U_i'\|+C\sigma\|u_i\|$, hence $\|u_i\|\le2\|U_i'\|$. At the basic weights $\rho_j=2+|j|$,

$$
\sigma+\sum_j\rho_j\|u_j\|\le C\eta .
$$

### Recovering the differential equations

For distinct $i,j,k$ the formal derivatives specified by the system satisfy

$$
\begin{aligned}
\partial_k C_{ij}
&=\frac{2u_ju_k}{(a_j-a_i)(a_k-a_i)(a_j-a_k)^2}\\
&=C_{ij}C_{jk}+C_{ik}C_{kj}-C_{ij}C_{ik}
=\partial_j C_{ik}.
\end{aligned}
$$

This proves compatibility for $u$. For $\partial_j Z_i=C_{ij}(Z_j-Z_i)$, differentiate once more and collect the three coefficients of $Z_i,Z_j,Z_k$. The displayed identity makes the two orders agree. Both $a$ and every column of $\phi$ satisfy this homogeneous system. Replacing $w_i$ by $w_i+\sum_l\xi_l\phi_{il}$ does the same for the last equation.

Here is the link between formal compatibility and ordered integration. At zero, a derivative of row $i$ with multi-index $\lambda$ is determined by the axis data if purely in $i$. Otherwise choose $j\ne i$ with $\lambda_j>0$ and differentiate $G_{ij}$ to order $\lambda-e_j$. By induction on total order, the differentiated compatibility identities give the same value for two possible choices. Thus a formal solution exists and integrating it from the axis in increasing coordinate order gives the integral equations with ordinary primitives. Conversely these equations determine the coefficients uniquely by total order, since each ordinary integral raises that order. Any analytic solution of the ordinary integral equations therefore satisfies the prescribed differential system, first locally and then by analytic continuation.

The right sides for $u,a,\phi$ are odd in the integration coordinate, even after restriction, so their means vanish. For $w$ with those coefficients fixed, solve the ordinary integral equations separately on $[-2,2]^S$ and a thin complex neighborhood. The uniform bound $\sup_i\sum_{j\ne i}\|C_{ij}\|=O(\eta)$ makes integration on coordinate segments a contraction there. Its analytic solution $\widetilde w$ satisfies the full differential equations by the preceding argument.

On the $i,j$ plane the two rows $i,j$ each retain only one integral. The two ordered mean conditions remove the mean corrections in precisely these two integrals. By uniqueness for the coupled equations on that plane the periodic solution and $\widetilde w$ agree there in those rows. Now compare $\widetilde w(\xi+e_j)$ and $\widetilde w(\xi)$ on the common box. Their difference satisfies the homogeneous system by periodicity of the coefficients. Its $i$-th component vanishes on the $i$-axis, by the axis data if $i=j$ and by the plane agreement otherwise. Ordered integration in this intersection, which contains the origin, is a contraction with zero axis data. Thus $\widetilde w$ extends periodically. The actual derivatives now have zero integral around their coordinate periods, including after restriction. So $\widetilde w$ satisfies the corrected equations as well. For fixed coefficients the corrected equations have a unique solution in the periodic supremum norm, since each mean-subtracted primitive has norm at most two there. Hence $w=\widetilde w$.

## Physical coordinates and the potential

Uniqueness for the homogeneous system and the axis conditions give

$$
\sum_l\phi_{il}=1,\qquad \sum_l l\phi_{il}=a_i.
$$

Set $W_i=\sum_l\xi_l\phi_{il}+w_i$ on the cover. Then $\partial_j W_i=C_{ij}(W_j-W_i)$ for $j\ne i$. Determine

$$
\xi_i=x-it+h_i(x,t),\qquad \phi(\xi)h+w(\xi)=0 .
$$

Here $it$ denotes the integer index times time. On a fixed small complex strip in $(x,t)$ with small $\|h\|_\infty$ one has $2\pi|\operatorname{Im}\xi_i|\le\rho_i/2$. On these half-width strips the Fourier norm gives $\sum_j|\partial_j f|\le C\|f\|_\rho$, since the unused exponential weight absorbs the sum of the frequency magnitudes. Apply this also to the matrix row sums. The map $h\mapsto-\phi(\xi)^{-1}w(\xi)$ is a uniform contraction, as $\phi$ is close to the identity in maximum row sum. The analytic solution is periodic in both variables by integer winding and uniqueness. Shrinking the physical strip once gives $h_i$ and its first derivatives of order $O(\eta)$, in particular $\xi_{i,x}>0$ on the real domain.

The row identities make the equations equivalent to $W_i=x-ta_i$. On this locus the derivative of $W_i+ta_i-x$ in phase $j\ne i$ equals $C_{ij}(W_j-W_i+t(a_j-a_i))=0$. If the remaining diagonal derivative is $D_i$, total differentiation gives $D_i\xi_{i,x}=1$ and $D_i\xi_{i,t}=-a_i$. Thus

$$
\xi_{i,t}+a_i\xi_{i,x}=0 .
$$

Since $\partial_j u_i=\partial_i u_j$ and $u_i$ is odd in its own coordinate, the closed form $\sum_i u_i\,d\xi_i$ has zero periods. Let $B$ be the periodic primitive vanishing at zero and put $V_N(x,t)=B(\xi(x,t))$. Reduce the real parts of the phases modulo one and integrate along coordinate segments. Segment $j$ has length at most $C\rho_j$, so $|V_N|\le C\sum_j\rho_j\|u_j\|\le C\eta$ on the fixed physical strip.

## Transport away from its poles

Consider the phase equations

$$
\partial_j p=L_j=\frac{u_j}{a_j-p},\qquad
D_j^*=\partial_j+L_j\partial_p .
$$

For distinct $j,k$, substituting the prescribed derivatives gives $D_k^* L_j=D_j^*L_k$. Indeed for $x'=a_j-p,y'=a_k-p$ their common expression is

$$
u_j u_k\frac{x'+y'}{x'y'(y'-x')^2}.
$$

Thus the fields commute wherever defined. When solving successively along coordinate directions, the residual of a previously satisfied equation solves a homogeneous linear ordinary differential equation with zero initial value. The resulting solution satisfies every transport equation. For fixed other phases $L_j$ is odd and periodic in $\xi_j$. Reflection about $1/2$ retraces the first half of a period, so the return map is the identity provided the path stays away from the poles. The identity extends to the complex neighborhoods by analyticity.

Here and below all transports can be carried out after reducing real phases to a period. For initial momentum at least $r/3$ from the relevant integers reserve $r/12$ for displacement. Since $a_j-j=O(\eta)$, the denominators are then at least $r/6$ in modulus. On coordinate paths to a point in the half-width strips, or back in reverse order, the differential equations and their variational equations give

$$
|\Delta p|\le(C/r)\sum_j\rho_j\|u_j\|\le C\eta/r,\qquad
|\partial_{p_0}p-1|\le\exp(C\eta/r^2)-1 .
$$

The first estimate is smaller than the reserve, closing the continuation argument. The estimates also hold, with slightly larger constants, for small complex momentum neighborhoods. Coordinate paths can be reordered by commutation on the coordinate rectangles, as the same total length estimate holds for every partial path. For periodicity it suffices to compare real paths on one enlarged period box and then extend holomorphically. This avoids accumulation of path lengths when $|i|$ is large. If one index $i$ is omitted and $|p-i|<1/3$, the denominators for all remaining indices have absolute constant lower bounds and both errors are $O(\eta)$.

### Between consecutive integers

When $i,i+1\in S$ and $i+r/2<p<i+1-r/2$, let $P$ be the momentum transported back to phase zero along every coordinate. Then $P=p+O(\eta/r)$ and $P_p=1+O(\eta/r^2)>0$. Along the physical flow,

$$
\dot\xi_j=(p-a_j)\xi_{j,x},\qquad
\dot p=-\sum_j u_j\xi_{j,x}=\sum_j L_j\dot\xi_j .
$$

The transport label $P$ is therefore a first integral.

### Near one integer

For $|p-i|<1/3$ use all directions except $i$ to return to the $i$-axis and call the momentum there $Q_i$. We have

$$
Q_i=p+O(\eta),\qquad Q_{i,p}=1+O(\eta),\qquad
Q_i(\xi,a_i(\xi))=A_i(\xi_i).
$$

The last identity follows from the equation for $a_i$. Define

$$
\alpha_i=\xi_{i,x}(p-a_i)/(Q_i-A_i).
$$

It extends analytically across $p=a_i$ because $Q_i-A_i$ is $p-a_i$ times the average of $Q_{i,p}$ along the segment. It equals $1+O(\eta)$ there and throughout the real band.

For $j\ne i$ we have $D_j^* Q_i=0$. Commutation makes $D_i^*Q_i$ constant under these same transports. Evaluate on the axis, where $Q_i=p$ identically in $\xi_i,p$. This gives

$$
D_i^*Q_i=U_i'(\xi_i)/(A_i(\xi_i)-Q_i).
$$

First use this equality off the pole. Under transport along $j\ne i$, the difference $p-a_i$ satisfies a homogeneous linear equation, so a nonzero difference cannot vanish along the way. Substitution into the physical equations and continuous extension give

$$
\dot\xi_i=\alpha_i(Q_i-A_i),\qquad
\dot Q_i=-\alpha_i U_i'(\xi_i).
$$

For each fixed time the coordinates $(\xi_i,Q_i)$ have positive Jacobian $\xi_{i,x}Q_{i,p}$ and the first coordinate has degree one in $x$.

## Integrals in a uniform neighborhood

Evenness alone would provide no lower bound on the complex domain when $\epsilon_i$ is tiny. Fix one index $i$ and increase just its weight to $\rho_i^*=\log(\delta/\epsilon_i)$. For sufficiently small $\eta$ this exceeds the basic weight for every $i$. Now $\sigma\le C\eta+2\pi\delta$, still inside the uniform implicit function radius. The stronger solution belongs to the original small ball and agrees with the original solution by uniqueness. Thus $\|A_i-i\|_{\rho_i^*}\le C\delta$ for each individual $i$.

Expand $A_i-i$ in cosines and replace $\cos(2\pi m\xi_i)$ by the Chebyshev polynomial $T_m(U_i/\epsilon_i)$. Its recurrence gives $|T_m(z)|\le(1+2|z|)^m$. For $|U|<\delta/8$, $1+2|U|/\epsilon_i\le\delta/\epsilon_i$ once $\eta$ is small. Therefore

$$
A_i=f_i(U_i),\qquad |f_i(U)-i|\le C\delta
\quad\text{on } |U|<\delta/8 .
$$

Cauchy's estimate gives $|f_i'|\le C$ on the disk of radius $\delta/16$.

For $|p-i|<2r$ start at $(Q,U)=(Q_i,U_i)$ and solve

$$
dU/dQ=f_i(U)-Q
$$

back to $Q=i$. Call the value there $K_i(Q,U)$. We have $|Q_i-i|\le3r$, and the change in $U$ is at most $3r(C\delta+3r)$, so the path remains inside the smaller disk. The argument applies on uniform slightly larger complex neighborhoods, since $U_i$ there is bounded by a constant times $\eta e^{-i^2+(2+|i|)/2}$. Taking $r$ sufficiently small gives $|K_i|<1/4$. The variational equation and differentiation along characteristics give

$$
e^{-Cr}\le K_{i,U}\le e^{Cr},\qquad
K_{i,Q}=(Q-f_i(U))K_{i,U},
$$

with the inequalities on the real domain. The reduced flow now shows $K_i(Q_i,U_i)$ is a local first integral. Critical points require $\xi_i=0$ or $1/2$ modulo one and $Q_i=A_i$. At each one the Hessian in $(\xi_i,Q_i)$ is $K_{i,U}\operatorname{diag}(U_i'',1)$ and is nonsingular. As time varies these points give two closed critical curves.

## Transitions, passage to the limit and smooth gluing

On the overlap $r\le|P-i|\le3r/2$, start the full transport with the $i$-axis. Its momentum at the end of this first step is $Q_i$. Along the axis $dQ_i/d\xi_i=U_i'/(A_i-Q_i)$, so

$$
K_i(Q_i,U_i)=k_i(P),\qquad k_i(P)=K_i(P,\epsilon_i).
$$

This holds on an open neighborhood of the overlap, since the transport estimates leave positive clearance at both ends. The derivative $k_i'$ has the sign of $P-i$ and magnitude bounded away from zero there, by the derivative formula and $f_i(\epsilon_i)=A_i(0)=i+O(\eta)$.

Let $N$ tend to infinity. Use Montel's theorem and a diagonal subsequence on functions of fixed numbers of variables. Take $V_N$ on the physical strip, $h_i$ and the physical evaluations of $a_i-i$, and for each fixed $i$ the functions $A_i-i,f_i-i,Q_i-i,\alpha_i,K_i$ on their respective domains. Include $P-p$ for every fixed gap. Use slightly smaller strips, $|p-i|<1/4$ for the partial transports and $i+2r/3<p<i+1-2r/3$ for the gap label. The disks and rectangles for $K_i,f_i$ can be shrunk with the transition domains still inside. The preceding uniform bounds on these domains give convergence locally with derivatives. No normal family assertion is needed for the increasing-dimensional phase spaces.

The limit $V$ is real analytic and doubly periodic. The reduced equations, integral equations along the physical flow, derivative bounds and transitions pass to the limit. Each fixed $\epsilon_i$ remains positive. In particular the strict bounds for $\xi_{i,x},Q_{i,p},\alpha_i,P_p$ and $K_{i,U}$ are preserved.

Let $s_i=(-1)^i$ and $b_i=|i|-2s_i$. Then $s_i(b_{i+1}-b_i)\ge3$. Use

$$
F_i=b_i+s_iK_i(Q_i,U_i),\qquad
G_i(P)=(b_i+b_{i+1})/2+s_i(P-i-1/2)
$$

in the center and the gap to its right, respectively. On $r\le P-i\le3r/2$ switch from $F_i$ to $G_i$ by $(1-\chi)F_i+\chi G_i$, with a smooth nondecreasing function of $P$ constant at zero and one near the respective endpoints. Both functions are functions of $P$ here. Their derivatives multiplied by $s_i$ are positive, and $s_i(G_i-F_i)>0$ by the bounds on $b_i$ and $K_i$. Hence the cutoff derivative does not create a critical point. On the right overlap $r\le i+1-P\le3r/2$ switch in increasing $P$ from $G_i$ to $F_{i+1}$. Now $s_{i+1}=-s_i$, $k_{i+1}'<0$ and $s_i(F_{i+1}-G_i)>0$. The same conclusion follows. The estimate on $P-p$ ensures the overlaps lie in both domains and the formulas cover all momenta.

The resulting smooth first integral is Morse-Bott by the transverse Hessians, and is proper since $F=|p|+O(1)$. Its critical circles are locally finite. On a joint level of the extended system the energy determines $e$ continuously, giving compact regular components. Local finiteness and codimension two of the critical circles give the stated full-measure regular set.

## Why invariant circles cannot fill the ends

At $\xi_i=1/2$ and $Q_i=A_i(1/2)$ the coordinate bounds give a unique physical point for each time. Indeed the phase map is a degree-one diffeomorphism and the momentum coordinate is increasing with range containing $A_i(1/2)$. These conditions are periodic and stationary in the reduced equations, hence give a period-one orbit near $p=i$. Here $A_i'=0$ and $U_i''=4\pi^2\epsilon_i$. The linearization is

$$
\alpha_i(t)\begin{pmatrix}0&1\\-4\pi^2\epsilon_i&0\end{pmatrix}.
$$

The coordinate change repeats after one unit of time. The two multipliers are therefore

$$
\exp\bigg(\pm 2\pi\mathrm i\sqrt{\epsilon_i}\int_0^1\alpha_i(t)\,dt\bigg).
$$

Since $1/2\le\alpha_i\le2$ the positive angle lies strictly between zero and $\pi$ for every fixed $i$. No uniform lower bound in $i$ is required. The derivative has no invariant real line. An invariant embedded $C^1$ circle through this fixed point would supply one. These fixed points occur at arbitrarily large momenta of either sign.

## Reproducing the algebraic checks

The program flatness.py checks the differentiated coefficient, the three coefficients of the homogeneous row and the commuting transport identity over rational numbers. Divide out the common symbolic factor $u_j u_k$ before evaluation. The two gaps are $x'=a_j-a_i,y'=a_k-a_i$ for the row system and the gaps from $p$ for the transport. All compared expressions are homogeneous. Normalize $y'=1$ and clear the common denominator $x'^3y'^3(y'-x')^2$. The resulting polynomials in $x'$ have degree at most five. The eight distinct nonsingular evaluations therefore test polynomial identities. The check covers the algebra, leaving convergence, periodicity and the regularity of the gluing to the analytic argument.
