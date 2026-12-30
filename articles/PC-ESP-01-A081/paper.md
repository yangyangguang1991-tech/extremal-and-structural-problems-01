# Quintic first integrals and the possible root configurations

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A081

For a real quintic first integral polynomial in the momentum, the force vanishes and all coefficients are constant. In fact the same argument applies to every odd degree. We prove this by comparing the inverse branches at infinity, avoiding a subdivision into real and complex configurations of the four critical roots. This is the odd-degree argument underlying the more general polynomial classification in this collection. The shared steps are included in full here.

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

## Odd-degree conclusion

For odd $n$ no two $n$th roots of unity are opposite. Thus no real critical value outside the null set can occur. If an active point existed, its root would be simple, and its local critical-value function would have nonzero spatial derivative. Its range would contain an interval and hence a value outside that set. Consequently every critical point, real or complex, has $F_x=F_t=0$. The cluster estimates now show that every power sum of the critical values has zero differential. Their multiset is constant by Newton's identities.

### Rigidity of a fixed multiset

Along a $C^1$ base path with constant multiset of critical values, the whole normalized polynomial is constant. Indeed, at a critical root $z$ of multiplicity $m$ and value $d$, a small disk contains $m$ critical roots and $m+1$ zeros of $F-d$, counting multiplicity, also for nearby parameters. In this disk every critical value must remain $d$ since the set of possible values is finite. A split into $k$ distinct critical roots would give at least $m+k$ zeros of $F-d$, so $k=1$. Each root is now $C^1$ along the path by the cluster mean formula. Differentiating the factor $(p-z)^{m+1}$ shows that the path derivative of $F$ vanishes to order at least $m$ there. These orders sum to $n-1$, whereas the derivative has degree at most $n-2$ by constancy of the top two coefficients. It vanishes identically.

Apply this to paths joining arbitrary base points. All coefficients of $F$ are constant. Invariance reduces to $V_x F_p=0$ and $F_p$ is a nonzero polynomial, so $V_x=0$. Conversely a free system preserves every constant-coefficient momentum polynomial. The proof includes degeneracies of the quartic derivative when $n=5$. The essential hypotheses for reproduction are periodicity, the two base derivatives and a genuine polynomial of fixed positive degree. No finite root sampling is involved.
