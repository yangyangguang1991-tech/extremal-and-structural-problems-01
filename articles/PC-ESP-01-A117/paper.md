# Rooted cumulants and pinned phases in Ising double covers with intersecting negative cycles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A117

We compare all rooted spin cumulants on a double cover when the negative cycles pairwise intersect. For a specified vertex we prove the pinned-phase inequality under a weaker condition applied independently in each component of its complement. Equality is equivalent to triviality off that vertex. These address two refinements of [Watanabe's first-zero problem](https://arxiv.org/pdf/2612.02542#page=128). The first-zero comparison itself for all double covers is his Theorem A.

## Notation and prior results

Let $G$ be a connected finite loopless multigraph. Each edge has a positive coupling $J_e$. A finite cover $\pi:H\to G$ supplies one perfect matching between the appropriate fibers per base edge, with its coupling copied to each lift. Write

$$
 Z_X(h)=\sum_{\sigma\in\{-1,1\}^{V(X)}}
 \exp\left(\sum_{e=ij}J_e\sigma_i\sigma_j+\sum_i h_i\sigma_i\right),
 \qquad F_X(y)=Z_X(iy).
$$

For a nonempty even list $A=(a_1,\ldots,a_{2k})$ let $C_X(A)$ be $(-1)^{k-1}$ times the joint cumulant of the listed spins at zero field. We study the comparison

$$
 R_x(A):=\sum_{x_2,\ldots,x_{2k}} C_H(x,x_2,\ldots,x_{2k})
 \ \ge\ C_G(A),\qquad \pi x=a_1,\quad \pi x_j=a_j .
$$

The first lift is fixed. Each later position ranges independently over its fiber, even for repeated labels. Equivalently each later argument is a spin sum $S_a=\sum_{\pi z=a}\sigma_z$. Components are independent, so one may restrict to the component of $x$. A one-sheeted component gives equality. We call the comparison strict if it is strict whenever this component has at least two sheets.

[Watanabe, Section 12.2](https://arxiv.org/pdf/2612.02542#page=131) proposes this assertion for distinct labels in Conjecture 12.5 and discusses repetitions in Remark 12.7. His Theorem 6.7 gives the two-point comparison including strictness. Theorem 6.22 treats zeros with fields on at most three vertices. We use Shlosman's sign rule as stated in his Theorem 2.10 and [Camia, Jiang and Newman, Theorem 1](https://arxiv.org/pdf/2207.12247) with the [replacement proof in their erratum](https://arxiv.org/pdf/2611.09151). In particular $C_X$ is nonnegative and nondecreasing in every nonnegative coupling, with repetitions allowed. On a single graph, parallel interactions may be added.

Set $L_X(y)=-\log(F_X(y)/F_X(0))$ analytically at zero. Its derivatives there are $C_X$ in positive even orders and zero in odd orders. We write $\succeq$ for coefficientwise comparison of Taylor series. Thus weakening edges decreases $L_X$ in this order. Deleting vertices has the same consequence, since isolating them first leaves a sum of terms $-\log\cos y_i\succeq0$ besides the remaining graph.

**Strict positivity on connected graphs.** Scale all couplings by $s>0$. A vanishing signed cumulant would vanish at all smaller positive scales by monotonicity, then everywhere by real analyticity. As $s\to\infty$ the measure tends to the equal mixture of the two constant configurations. All even signed cumulants of a fair sign are positive, since $(-\log\cos t)'=\tan t$ and $f'=1+f^2$, $f(0)=0$, give positive coefficients at every odd degree. This proves strict positivity, including for repeated marks.

## The double-cover identity

Number the two sheets over each vertex. A parallel matching has sign $\epsilon_e=1$ and a crossed matching has sign $-1$. Cycle signs are independent of numbering. Parallel edges can form a two-cycle. A restriction is trivial exactly when there is no negative cycle there, by numbering along a spanning forest.

For nonempty $U\subseteq V(G)$ define

$$
 D_U=2^{|U|+1}\sum_n\prod_{e\in E(G[U])}\frac{(2J_e)^{n_e}}{n_e!}.
$$

The nonnegative integer multiplicities must have even degrees, connected nonempty support with vertex set exactly $U$, and $\prod_e\epsilon_e^{n_e}=-1$. Thus $D_U>0$ exactly when $G[U]$ is connected and contains a negative cycle. Decompose an even flow into cycles for necessity. For sufficiency give the cycle multiplicity one and attach the remaining vertices along a forest of doubled edges.

Writing $H[W]$ for the full preimage over $W$, [Watanabe, Theorem 4.2](https://arxiv.org/pdf/2612.02542) gives

$$
 Z_G(h)^2=\sum_{\mathcal U}
 \left(\prod_{U\in\mathcal U}D_U\right)
 Z_{H[V(G)\setminus\bigcup\mathcal U]}(\pi^*h).
$$

The sum runs over unordered disjoint families, including the empty family. The empty graph has weight one. In the two-spin representation put $s=(\sigma+\sigma')/2$ and $q=(\sigma-\sigma')/2$. Exactly one of them is nonzero at each site. The interaction becomes $2J_e(s_i s_j+\epsilon_e q_i q_j)$ and the field term $2h_i s_i$. Expand the $q$ interactions and sum over signs to enforce even degrees. For each occupied component of the untwisted expansion split its factor as $1=\chi+2{\bf1}_{\chi=-1}$, where $\chi$ is its sign product. Selecting the second term isolates the component, with two sign choices at each occupied vertex. Resummation of the rest gives the covered graph in the formula. These expansions converge absolutely at every finite complex field.

If no two negative cycles are vertex-disjoint, each nonzero nonempty family has one member and the remaining cover is trivial. Consequently

$$
\begin{aligned}
 1-\frac{F_H(\pi^*y)}{F_G(y)^2}
 &=R(y),\\
 R(y)&=\sum_{U:D_U>0} D_U\frac{F_{G-U}(0)^2}{F_G(0)^2}
 \exp\big(2(L_G-L_{G-U})\big)\succeq0 .
\end{aligned}
$$

The constant $R(0)<1$ by positivity of the zero-field partition functions. For a nontrivial cover $D_{V(G)}>0$. Its term contains a positive multiple of $\exp(2L_G)$. Every quadratic monomial occurs positively in $L_G$ by positivity of the two-point functions. Since every even-degree monomial factors into quadratics, all positive even degrees of $R$ have strictly positive coefficients.

## All orders

Under the intersection hypothesis the strict rooted comparison holds. Indeed

$$
 L_H(\pi^*y)-2L_G(y)=
 \sum_{\ell\ge1}\frac1\ell
 \left(\frac{R(y)-R(0)}{1-R(0)}\right)^\ell .
$$

The inner series has zero constant, so the formal identity is valid degree by degree. Strict positivity follows already from $\ell=1$ for a nontrivial cover. Differentiation yields the sum over the whole first fiber. The simultaneous sheet exchange preserves every $S_a$, so division by two gives the desired fixed lift. For towers of such connected covers, expand the nonroot positions over intermediate lifts independently, apply comparison upstairs, then downstairs. A nontrivial step gives strictness. The [companion note PC-ESP-01-A121](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A121/paper.md) localizes the cumulant hypothesis to individual blocks.

## Pinned phases

Use a uniform imaginary field $it$ and let $t_X$ be the first positive zero. Write $P_{X,B}$ for the sum with all spins of $B$ fixed positive, including their field factors. When each connected component meets $B$ this sum is nonzero for real $t$. Denote its continuous argument starting at zero by $\Psi_{X,B}$ and write $\psi_{X,v}$ for a singleton. By [Watanabe, Lemma 2.27](https://arxiv.org/pdf/2612.02542#page=16) these arguments increase strictly. On a connected graph each singleton phase equals $(j-\tfrac12)\pi$ at the $j$th positive zero, which is simple.

For a connected induced subgraph $Y$ containing $v$,

$$
 0\le\psi_{Y,v}(t)\le\psi_{X,v}(t)\le\pi/2
 \quad (0\le t\le t_X).
$$

Indeed weakening couplings cannot advance the first zero. Before that zero the tangent of each phase is $\partial_{y_v}L(t\mathbf1)$ on the corresponding graph. The series converge there by the univariate Lee-Yang theorem. Compare coefficients and use continuity at the endpoint. Components missing the pin give only positive real factors before the first zero.

## The extra quarter turn

Assume $H$ is connected and fix $v$. It suffices now that each component $C_j$ of $G-v$ separately have no two disjoint negative cycles. Put $S=\pi^{-1}(v)$ and $T=t_G$. We prove for both $x\in S$ that

$$
 \psi_{H,x}(T)\ge\pi,\qquad
 \psi_{H,x}(T)=\pi\ \Longleftrightarrow\
 H[V(G)\setminus\{v\}]\ \text{is a trivial cover}.
$$

This proves [Conjecture 12.1](https://arxiv.org/pdf/2612.02542#page=128) in this class and gives the converse to the equality case in Proposition 12.3 under the same hypothesis.

Let $B_j=G[C_j\cup\{v\}]$ and let $\widehat B_j$ be its full lift. Extract the coefficient of $e^{2h_v}$ in the double-cover identity on this branch, then restore that factor. Only deletion sets avoiding $v$ remain. At most one contributes in each nonempty family. After that deletion the cover off $v$ is trivial, and matchings into two equally pinned spins have no effect. Thus

$$
 P_{\widehat B_j,S}
 =P_{B_j,\{v\}}^2-
   \sum_{\substack{U\subseteq C_j\\D_U>0}}D_U P_{B_j-U,\{v\}}^2.
$$

Set $\phi_j=\psi_{B_j,v}$. Before $T$ the residual component containing $v$ has phase $\theta_U\in[0,\phi_j]$. Multiplying by $e^{-2i\phi_j}$ gives

$$
 \Im(e^{-2i\phi_j}P_{\widehat B_j,S})
 =\sum_U D_U |P_{B_j-U,\{v\}}|^2\sin(2\phi_j-2\theta_U)\ge0 .
$$

Use continuity at $T$. Since the rotated quantity is nonzero and starts positive, its continuous argument stays in $[0,\pi]$. If $C_j$ contains a negative cycle, the term $U=C_j$ leaves only the pin, so $\theta_U(T)=T$. Lemma 2.27 gives $\phi_j'\ge1$. At zero the derivative is the sum of two-point functions from $v$, strictly greater than one. Integrating gives strict inequality at every positive time. Hence $0<T<\phi_j(T)\le\pi/2$. This term makes the endpoint imaginary part positive. If $C_j$ has no negative cycle, the phase difference vanishes identically.

Multiplication over branches counts the pin field repeatedly. The excess factors for $r$ branches are $e^{i(r-1)t}$ and $e^{2i(r-1)t}$, which cancel in

$$
 \Psi_{H,S}-2\psi_{G,v}=\sum_j(\Psi_{\widehat B_j,S}-2\phi_j).
$$

Thus $\Psi_{H,S}(T)\ge\pi$, strictly if any branch contains a negative cycle off $v$. In the equality case $\Psi_{H,S}=2\psi_{G,v}$ throughout. The sum with $x$ positive and the other lift negative is real by global spin flip followed by sheet exchange. Hence $\Im P_{H,\{x\}}=\Im P_{H,S}$. Both continuous phases start at zero and strictly increase, so their first positive times at $\pi$ coincide. This proves the statement without replacing an unwrapped angle by a principal argument.

For a negative cycle without attachments, equality holds at every pin while the cumulant comparison is strict. In the all-crossed $K_5$, negative cycles are odd and intersect pairwise. A triangle remains after every single deletion, so both comparisons are strict. Within one branch two disjoint negative cycles can introduce extra terms. No assertion about the expansion at infinite field follows from the series at zero.
