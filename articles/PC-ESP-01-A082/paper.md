# Polynomial first integrals of doubly periodic Newton equations in one dimension

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A082

We propose a classification of polynomial first integrals of a one-dimensional Newton equation with doubly periodic potential. If $V_x\not\equiv0$, the claim is
$$
 V(x,t)=U(x-\mu t)+f(t),\qquad
 F=Q\left((p-\mu)^2/2+U(x-\mu t)\right),
$$
with real constant $\mu$, nonconstant periodic $U$ and a real constant-coefficient polynomial $Q$. In particular the degree is even. For zero force, $F$ has constant coefficients. The converse is immediate under the stated period conditions. We include the argument for all root types and explain why temporal periodicity of the coefficients can be recovered from spatial periodicity alone.

[Michael Bialy](https://arxiv.org/abs/0804.2187) analyzes the three-component reduction of the Benney chain. [Michael Bialy and Andrey Mironov](https://arxiv.org/abs/1706.05175) treat polynomial integrals through specific regimes of the associated quasilinear system. We impose no a priori root type. The question about general integrability at infinity in [Question 3 of the problem collection](https://arxiv.org/pdf/2602.12896#page=2) has a broader hypothesis. A high-energy foliation alone does not supply a polynomial integral.

## Critical values on the space-time torus

Consider $\dot x=p$, $\dot p=-V_x(x,t)$, with real $V$ of class $C^2$ and periods $X,T>0$ in space and time. The coefficients of a real polynomial $F$ of positive degree $n$ in $p$ are $C^2$ on the same torus. Invariance is equivalent to
$$
 F_t+pF_x-V_xF_p=0 .
$$
The top coefficient has zero spatial derivative. Averaging the next equation in space shows that this coefficient is constant and the next coefficient depends only on time. The following equation, averaged in space, makes the latter constant too because the spatial mean of $V_x$ is zero. Degree one now forces $V_x=0$. For $n\ge2$ divide by the leading coefficient and put
$$
 F_b(p)=p^n-n\mu p^{n-1}+\cdots,\qquad P=F_p,\qquad b=(x,t).
$$
Subscript $b$ denotes evaluation at a base point. The roots of $P_b$ are counted with multiplicity. Differentiation in the base holds $p$ fixed unless otherwise specified.

### Moving clusters

Isolate a root $z_0$ of multiplicity $m$ at $b_0$ by a small circle. For $b=b_0+h$ its cluster contains $m$ roots. Each satisfies
$$
 |z-z_0|=O(|h|^{1/m}),\qquad F_b(z)=F_b(z_0)+O(|h|^{1+1/m}).
$$
Indeed $P_{b_0}(z)=O(|h|)$ and $P_b$ is uniformly $O(|h|)$ along the segment from $z_0$ to $z$. Integrating along that segment proves the second estimate. A sum over the cluster of any polynomial expression $R_b(z)$ with $C^2$ coefficients is $C^2$, by integrating $R_b P_b'/P_b$ around the circle and dividing by $2\pi i$. In particular the differential of the sum of critical values is the sum of their fixed-$p$ differentials, even at a collision.

### Nonreal critical points

On the torus use the real one-form
$$
 \omega=\sum_{\Im z>0,\ P_b(z)=0}\Im F_b(z)\ \Re(d_b F_b(z)).
$$
At any upper-half-plane cluster, replace the factors $\Im F_b(z)$ by $\Im F_b(z_0)$. The coefficient error is $o(|h|)$ by the cluster estimate. The remaining sum of differentials is the differential of the sum of the real parts of the critical values. Thus at $b_0$ this cluster contributes $m\,d_b\Im F_b(z_0)\wedge d_b\Re F_b(z_0)$ to the exterior derivative. At a real center, $F_b(z_0)$ is real for nearby real $b$, so even a partial cluster in the upper half-plane contributes $o(|h|)$ to the form. Lower clusters contribute nothing. Using $F_t(b,z)=-z F_x(b,z)$ gives
$$
 d\omega=\left(\sum_{\Im z>0,\ P_b(z)=0}(\Im z)|F_x(b,z)|^2\right)dx\wedge dt .
$$
This proves differentiability pointwise. The displayed curl is continuous, since roots vary continuously as a multiset and each term vanishes at a real crossing.

For clarity, the circulation formula on the fundamental rectangle needs no further smoothness. If the boundary integral differed from the integral of the continuous curl, subdivide into four similar rectangles and keep one whose absolute discrepancy per area is at least the previous one. The nested rectangles shrink to a point. There the differentiable form differs from its affine approximation by little-oh of the diameter. Hence the boundary error is little-oh of the area, and continuity gives the same conclusion for the area integral. The affine formula is exact, a contradiction. Periodicity cancels the outer boundary. Nonnegativity and conjugation now give $F_x=F_t=0$ at every nonreal critical point.

In each cluster disjoint from the real axis the critical-value power sums have zero differential, so the multiset of values is locally constant by Newton's identities. The occurrence set of any nonreal critical value is open and is closed by compactness and uniform root bounds. The base is connected. Every such value therefore occurs at every base point and there are only finitely many. Choose $\varepsilon>0$ so that
$$
 \mathcal S=\{\zeta\in\mathbb C:\ 0<\Im\zeta<\varepsilon\}
$$
contains no critical value at any base point.

### Multiple real roots

At a multiple real critical point approximable by nonreal ones, $F_x=F_t=0$ follows by continuity. Otherwise its cluster is locally all real. The mean root is $C^2$. The sum of squared deviations from that mean is nonnegative and $C^2$, vanishes at the collision and is $O(|h|^2)$. Hence each root moves by $O(|h|)$ and $P_b(z_0)=O(|h|^m)$. For $m\ge2$ this gives $P_x=P_t=0$ there. Differentiating invariance in $p$ yields $P_t+pP_x+F_x-V_xP_p=0$, proving the assertion.

## A closed action identity

Call a critical point active when $F_x\ne0$. Such a point is simple and real. The values taken at inactive real critical points form a null subset of the real line. Indeed, near a root of exact multiplicity $m$ the equation $\partial_p^{m-1}P=0$ defines a $C^2$ graph by the implicit function theorem. It contains the nearby stratum of that multiplicity. On each graph, the composite of $F$ with the graph has zero differential at every inactive critical point on the stratum. Take a countable subcover of each stratum and apply Sard's theorem to these maps from dimension two to one.

Take a real critical value $c$ outside this null set. In the lifted real critical surface consider
$$
 M_c=\{(b,\lambda):P_b(\lambda)=0,\quad F_b(\lambda)=c,\quad\lambda\in\mathbb R\}.
$$
It is compact and locally parametrized by $t$ because $F_xP_p\ne0$. Each component $\gamma_c$ is a closed curve oriented by $dt>0$. Differentiating along it gives $dx=\lambda\,dt$. We work on the lift even if its base projection crosses itself.

Near this component the critical value is a submersion on $P=0$. Flowing a normalized gradient for short time gives an annulus foliated by nearby level curves. The sign of $F_{pp}$ on the component is fixed. Choose a real $\zeta$ close to $c$ above a minimum or below a maximum. Between $\gamma_c$ and the neighboring level $\gamma_\zeta$, take the two real inverse roots $q_-<\lambda<q_+$ near the indicated critical point with $F_b(q_\pm)=\zeta$. Compactness and the nondegenerate extremum allow a uniform choice. The roots coalesce continuously on $\gamma_\zeta$.

Where the roots are separate, implicit differentiation gives $(q_\pm)_t+q_\pm(q_\pm)_x=-V_x$. Consequently the pulled-back forms $\theta_\pm=q_\pm dx-(q_\pm^2/2+V)dt$ are closed. Integrate on smaller closed annuli and pass to the limit at coalescence. The two integrals agree at that end, hence on $\gamma_c$ as well. Substituting $dx=\lambda\,dt$ gives
$$
 \int_{\gamma_c}\big((q_+-\lambda)^2-(q_--\lambda)^2\big)\,dt=0 .
$$

## Continuation to large complex values

On the simply connected strip $\mathcal S$ every $F_b$ has $n$ holomorphic inverse branches. The roots are simple there and stay bounded on compact parameter paths. Label them at the right end by
$$
 q_j(b,\zeta)=\eta_j\zeta^{1/n}+\mu+O(|\zeta|^{-1/n}),
 \qquad \eta_j=\exp(2\pi i j/n),\quad 0\le j<n .
$$
Use the principal root near the positive axis. Substitution of $p=\zeta^{1/n}u$ gives the expansion by the implicit function theorem near each root of unity. Compactness makes it uniform in the base. Continuing from that end labels the branches continuously in $b$.

Fix a real parameter on the allowed side close to $c$ but distinct from it. The two designated roots along $\gamma_c$ are uniformly separated from the other roots and extend to a common complex neighborhood of that parameter. Other roots need not be simple there. On the overlap with the strip the labels $j,k$ are locally constant along the connected lifted curve, hence fixed. They are the two branches coalescing at the indicated critical point as the parameter approaches $c$. The integral is holomorphic in the parameter by compactness. Its vanishing on a real interval extends first locally and then to the whole strip. Along a horizontal ray to the right, compare the coefficients of $\zeta^{2/n}$ and $\zeta^{1/n}$. They give
$$
 (\eta_j^2-\eta_k^2)\int_{\gamma_c}dt=0,\qquad
 2(\eta_j-\eta_k)\int_{\gamma_c}(\mu-\lambda)\,dt=0 .
$$
The labels are distinct and the elapsed time is positive. Hence $\eta_j=-\eta_k$ and the time average of $\lambda$ equals $\mu$.

The opposite-label conclusion holds at every active point even if its value is attained elsewhere at an inactive point. Indeed an active critical root is simple and its critical-value function has nonzero spatial derivative. It is approximated by roots on good levels. In a small disk around the given critical root, nearby target values have just two preimages with multiplicity, also at nearby bases. At a fixed target slightly above the critical value in the strip the two labels in this disk vary locally constantly. Connecting within the upper half of the small target disk identifies these same labels at each nearby merger.

## At most one active root at each base

Fix the base. For a real critical value each strip branch has a unique limit as its argument approaches that value from above. Enclose the finitely many preimages in disjoint disks. In a sufficiently small upper half-disk of targets every inverse branch remains in one of them by connectedness. Shrinking the disks proves the claim.

Suppose two distinct active roots had values $c_1,c_2$. Their opposite pairs of labels are identical or disjoint. If identical, equal values contradict uniqueness of the boundary limit. For unequal values join them by a simple arc with interior in the strip. The two lifts join at both ends to give a Jordan curve. Its polynomial image retraces the same arc, so its winding about any point off the arc is zero. The interior has open image, so one can choose an image point off the arc with a preimage inside, contradicting the argument principle. One can take a smooth arc with square-root parametrization of the lifts at the ends.

For disjoint pairs and $c_1<c_2$, go vertically upward from $c_i$ to heights $0<h_2<h_1<\varepsilon$, then horizontally to the right. The paths are disjoint. If the two values agree use a single path for both pairs. Joining each pair of lifts at its critical point gives two disjoint simple curves with both ends escaping to infinity. The asymptotic directions form two different antipodal pairs and hence alternate on the circle. Truncate each ray at its first intersection with a sufficiently large circle. The first intersections approach the indicated directions because compact initial segments stay bounded. Disjoint arcs in a disk cannot join alternating endpoints by Jordan separation. This rules out the second case.

### Rigidity of a fixed multiset

Along a $C^1$ base path with constant multiset of critical values, the whole normalized polynomial is constant. Indeed, at a critical root $z$ of multiplicity $m$ and value $d$, a small disk contains $m$ critical roots and $m+1$ zeros of $F-d$, counting multiplicity, also for nearby parameters. In this disk every critical value must remain $d$ since the set of possible values is finite. A split into $k$ distinct critical roots would give at least $m+k$ zeros of $F-d$, so $k=1$. Each root is now $C^1$ along the path by the cluster mean formula. Differentiating the factor $(p-z)^{m+1}$ shows that the path derivative of $F$ vanishes to order at least $m$ there. These orders sum to $n-1$, whereas the derivative has degree at most $n-2$ by constancy of the top two coefficients. It vanishes identically.

## Reduction to a moving frame

Along a good level component, at any critical point $\nu$, fixed-$p$ differentiation gives
$$
 (\partial_t+\lambda\partial_x)F_b(\nu)=(\lambda-\nu)F_x(b,\nu)=0 .
$$
For $\nu=\lambda$ the first factor is zero. Otherwise the uniqueness of the active point makes the second factor zero. The cluster estimate differentiates all power sums along the path even at collisions. Their derivatives vanish, so the multiset is constant by Newton's identities. Rigidity gives constancy of the polynomial along this curve. The continuous root $\lambda$ now belongs to a fixed finite set and is constant. Its time average proves $\lambda=\mu$. Approximation by good levels gives this value for every active root.

Along any line of slope $dx/dt=\mu$ the same reasoning applies to all critical roots. Thus $F_t+\mu F_x=0$ and $(p-\mu)F_x=V_x F_p$. Write $F=G(x-\mu t,p)$. Comparing coefficients of $p^{n-1}$ in the second identity shows that $V_x$ is the spatial derivative of the coefficient of $p^{n-2}$ in $G$ divided by $n$. This gives $V=U(x-\mu t)+f(t)$ with the original period conditions. Zero force makes $F$ constant in the base.

For nonconstant $U$ put $h=p-\mu$, $y=x-\mu t$ and $G=\sum g_j(y)h^j$. Then $hG_y=U'G_h$, so $U'g_1=0$ and $g'_{j-2}=jU'g_j$ for $j\ge2$, taking absent coefficients to be zero. A highest nonzero odd coefficient $g_{2l+1}$ would be constant. Downward integration would make $g_1$ a polynomial of exact degree $l$ in $U$, impossible on an interval with $U'\ne0$. Successively subtract constant multiples of powers of $h^2/2+U$ to cancel the top even coefficients. The remaining degree-zero integral is constant. Restoring the original leading factor proves the formula.

## Coefficients defined for all real time

Now retain only spatial periodicity of the coefficients of $F$, keeping both periods of $V$. The difference $F(x,t+T,p)-F(x,t,p)$ is also an integral. If nonzero its leading coefficient is a nonzero constant by the same spatial averaging, including in degree zero.

For any integer $k$, minimize the action of $\dot x^2/2-V$ on $[0,T]$ under $x(T)=x(0)+kX$. Spatial translation bounds the initial point. The kinetic bound on a minimizing sequence gives weak compactness in $H^1$ and a uniformly convergent subsequence, so a minimizer exists. Interior variations give the equation, and equal endpoint variations give equal endpoint velocities. Thus the difference integral vanishes at the initial phase point by invariance and spatial periodicity. Its initial velocity differs from $kX/T$ by at most $T\|V_x\|_\infty$. Taking $k$ arbitrarily large contradicts the nonzero constant leading coefficient and boundedness of all lower coefficients at time zero. This proves the missing temporal period.

The argument is analytical. Its key checks are differentiability at collisions, continuation of the two labeled branches over a lifted curve and separation of alternating lifts in the plane. No computation of finitely many root configurations supplies these steps.
