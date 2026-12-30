# Cyclic vertex splittings and pinned phases in multisheeted Ising covers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A118

A cyclic gluing of a single split vertex satisfies strict rooted cumulant comparison in all even orders. For several branches using different permutations, we compute the phase at the central fiber when each branch has at most two types of connections. With arbitrary connections and at least three sheets, every pair of distinct central lifts has phase sum strictly above $2\pi$ at the first base zero.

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

## Cyclic gluing

Split $v$ into two terminals and partition its incidences between them, requiring the split graph to be connected. Glue $m\ge2$ copies in a ring by identifying each right terminal with the next left terminal. Call the result $H_m$. This includes cycling a single nonbridge edge. A general gluing by one permutation separates into components given by its cycles.

The matrix $M_{sr}$ sums weights on one copy with terminal spins $s,r$. Count the field of $v$ only on the left, as $e^{iy_vs}$. Then $\operatorname{tr}M=F_G$ and $\operatorname{tr}M^m=F_{H_m}(\pi^*y)$. The transfer matrix, Chebyshev representation and strict first-zero decrease are due to [Watanabe, Section 3.1](https://arxiv.org/pdf/2612.02542). We need multivariate coefficient signs. Put $d=\det M/F_G^2$. The trace identity for $m=2$ gives $2d=1-F_{H_2}/F_G^2$ with the field pulled back upstairs.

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

## Transfer to every sheet number

Every negative cycle in the two-copy construction passes through $v$, and a path joining the split terminals supplies such a cycle. Thus $2d=R$ has all the signs just proved. At zero the matrix has equal diagonal entries $A>0$ and equal off-diagonal entries $B>0$. Hence $d(0)=(A^2-B^2)/(4A^2)<1/4$. With $c_j=4\cos^2((2j-1)\pi/(2m))$,

$$
 \frac{F_{H_m}(\pi^* y)}{F_G(y)^m}
   =\prod_{j=1}^{\lfloor m/2\rfloor}(1-c_jd).
$$

Indeed the normalized power sums satisfy $P_0=2$, $P_1=1$, $P_m=P_{m-1}-dP_{m-2}$. Eigenvalues $\sqrt d\,e^{\pm i\theta}$ of the normalized matrix have sum one when $2\sqrt d\cos\theta=1$. The zeros of $\cos(m\theta)$ give the displayed distinct roots, exhausting the degree bound. The constant term is one. Therefore

$$
 L_{H_m}(\pi^* y)-mL_G(y)=
 \sum_j\sum_{\ell\ge1}\frac1\ell
 \left(\frac{c_j(d(y)-d(0))}{1-c_jd(0)}\right)^\ell .
$$

Each coefficient of positive even degree is strictly positive. The cyclic shift is transitive on the first fiber and preserves every fiber sum. Differentiate and divide by $m$ to obtain the strict comparison. Towers of these connected covers inherit it by independently expanding every nonroot position at each intermediate level.

## Pinned phases

Use a uniform imaginary field $it$ and let $t_X$ be the first positive zero. Write $P_{X,B}$ for the sum with all spins of $B$ fixed positive, including their field factors. When each connected component meets $B$ this sum is nonzero for real $t$. Denote its continuous argument starting at zero by $\Psi_{X,B}$ and write $\psi_{X,v}$ for a singleton. By [Watanabe, Lemma 2.27](https://arxiv.org/pdf/2612.02542#page=16) these arguments increase strictly. On a connected graph each singleton phase equals $(j-\tfrac12)\pi$ at the $j$th positive zero, which is simple.

For a connected induced subgraph $Y$ containing $v$,

$$
 0\le\psi_{Y,v}(t)\le\psi_{X,v}(t)\le\pi/2
 \quad (0\le t\le t_X).
$$

Indeed weakening couplings cannot advance the first zero. Before that zero the tangent of each phase is $\partial_{y_v}L(t\mathbf1)$ on the corresponding graph. The series converge there by the univariate Lee-Yang theorem. Compare coefficients and use continuity at the endpoint. Components missing the pin give only positive real factors before the first zero.

## Different permutations on different branches

Let $H$ be connected of degree $m\ge2$ and trivial over $G-v$. For each component $C_j$ of $G-v$, number its copies so that its internal edges preserve labels. First assume the incidences from that branch to $v$ use at most two permutations. Relabel that branch to make one the identity and denote the other by $\tau_j$. There is no commutativity assumption.

For $B_j=G[C_j\cup\{v\}]$ split the two sets of incidences into two terminals when both types occur. Otherwise use one terminal. Give the terminals no field. With the two terminals identified the partition function is

$$
    2|P_{B_j,\{v\}}(t)|\cos(\psi_{B_j,v}(t)-t)>0
    \qquad (0\le t\le T=t_G).
$$

Indeed $t\le\psi_{B_j,v}(t)\le\pi/2$ by Lemma 2.27 and the phase comparison. The split part has no earlier zero on this interval. Add a terminal edge and increase its coupling to infinity. The first zero cannot increase and the partition function divided by the leading exponential converges locally uniformly to that of the identified graph. Any zero on this interval before enhancement would give a limiting zero there, a contradiction.

By [Watanabe, Lemma 3.10](https://arxiv.org/pdf/2612.02542#page=25), summing over a two-terminal part gives a boundary weight

$$
    A_j(t)\exp(K_j(t)sr+i\alpha_j(t)s+i\beta_j(t)r),
    \qquad A_j,K_j>0.
$$

The parameters are continuous and the angles start at zero. A one-terminal part has only the first angle and no interaction. Thus $\gamma=t+\sum_j(\alpha_j+\beta_j)=\psi_{G,v}$, with missing angles set to zero. Upstairs each branch gives edges $r\to\tau_j(r)$ on the $m$ lifts, each with coupling $K_j$. Loops give positive factors. The resulting graph $K(t)$ is connected and every lift receives the same field angle $\gamma$. For a central lift $x$ the elimination is still valid with that spin pinned, so

$$
             \psi_{H,x}(t)=\psi_{K(t),x}(\gamma(t)).
$$

The right side uses the continuous phase from zero at the indicated fixed couplings. It is continuous in the parameters by integration of $\Im(P'/P)$ and agrees at zero. There is no winding ambiguity.

For any connected positive $m$-vertex model $K$, $\psi_{K,x}(\pi/2)=m\pi/2$. At that angle each weight has phase factor $i^m\prod_j\sigma_j$. The pinned sum is nonzero on the line $i^m\mathbb R$. Scaling all couplings together preserves its continuous endpoint phase by discreteness. At strong coupling the unique dominant pinned state is all positive. After normalization its contribution $e^{im\theta}$ is the uniform limit on the entire interval. This determines the phase.

At $T$ every central lift therefore has phase $m\pi/2$. For odd $m$ this is a zero, so every vertex has this same phase. For even $m$ the time lies between the $m/2$-th and the next zero. Every vertex then has phase in $((m-1)\pi/2,(m+1)\pi/2)$. For $m\ge3$ all phases are strictly above $\pi$. For two sheets the [companion note PC-ESP-01-A117](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A117/paper.md) gives the all-vertex inequality, since all negative cycles contain $v$.

## Arbitrarily many matchings at a branch

Drop the restriction on the number of matchings, retaining triviality over $G-v$ and connectedness of the $m$-sheeted cover. For $m\ge3$ we claim that **at most one lift of $v$ can have phase at most $\pi$ at $T=t_G$**. In fact for distinct $x,z$ in $S=\pi^{-1}(v)$,

$$
                 \psi_{H,x}(T)+\psi_{H,z}(T)>2\pi .
$$

This strengthens a conclusion based solely on the sum of all tangents. In particular, if every orbit of the deck group on this fiber has size at least two, every lift in the fiber has phase strictly above $\pi$.

Use [Watanabe, Lemmas 2.28 and 2.29 and Proposition 2.30](https://arxiv.org/pdf/2612.02542#page=17). The first zero of $H$ precedes $T$. If $T$ reaches or passes the second zero, each phase is at least $3\pi/2$. Otherwise each lies in $(\pi/2,3\pi/2)$ and the interval $(0,T]$ contains just one zero, in its interior.

For zero-field weights $w_H$ let

$$
 Q_t(u)=\sum_\sigma w_H(\sigma)e^{it\sum_j\sigma_j}
                   u^{|\{x\in S:\sigma_x=1\}|}.
$$

The roots are on the unit circle. The constant and leading coefficients are conjugate, and the continuous argument of the leading one is $m\psi_{G,v}(t)$ by the trivial restriction. For roots $e^{i\theta_j(t)}$ away from one, take $0<\theta_j(t)<2\pi$ with multiplicity. Their sum starts at $m\pi$ by conjugation symmetry at $t=0$, and varies as $m\pi-2m\psi_{G,v}(t)$ up to jumps by multiples of $2\pi$. A jump is possible only at the first zero of $H$. Only one root can reach one there, since $Q'_t(1)$ is the sum of the positive-pin partition functions over $S$, all strictly positive imaginary multiples of one at the first zero. Thus the jump has magnitude at most $2\pi$. At $T$ the continuous formula without jumps gives zero and the actual sum is strictly positive. Consequently

$$
       \sum_j\theta_j(T)=2\pi.
$$

Here is the step that controls individual pins. Fix $t=T$ and denote the roots by $\zeta_j$. Let $Q_x$ be the part of $Q=Q_T$ with spin $x$ positive. Put $f_x=Q_x/Q$. Then $f_x(0)=0$, $f_x(\infty)=1$ and $\Re(2f_x-1)>0$ for $|u|>1$. Indeed if the activity multiplier at $x$ alone is varied from $u$ to $w$, the polynomial becomes $w A+B$ with $uA=Q_x$. The multivariate Lee-Yang boundary theorem forbids a zero for $|w|>1$, since every other multiplier has modulus at least one. The coefficient $A$ is nonzero by the same theorem for a positive pin, or by specializing the reversed polynomial at zero. Hence $|B/A|\le1$ and $(uA-B)/(uA+B)$ has positive real part.

At a boundary pole $\zeta$ the leading term in coordinates $u=\zeta(1+s)$ must be $c/s$ with $c$ positive real. Indeed approaching in any fixed direction $|\arg s|<\pi/2$ preserves exterior positivity, which excludes higher orders and forces this sign. Removing all principal parts and using the values at zero and infinity gives

$$
 f_x(u)=\sum_{\zeta} c_{x,\zeta}\frac{u}{u-\zeta},
 \quad c_{x,\zeta}\ge0,\qquad \sum_{\zeta}c_{x,\zeta}=1.
$$

Since $\sum_x f_x=uQ'/Q$, each column sums to the multiplicity of its root. Divide that column equally among its copies to obtain a matrix $w_{xj}$ with row and column sums one. Evaluating at $u=1$ yields

$$
 \tan\psi_{H,x}(T)=2\Im f_x(1)
                  =\sum_j w_{xj}\cot(\theta_j(T)/2).
$$

For two distinct rows the combined weights add to two and no entry exceeds one. Their weighted sum is at least the sum of the two smallest cotangents. Any two half-angles are positive and sum to less than $\pi$ because $m\ge3$. Their cotangents sum to a positive number by the sine addition formula. Finally $\psi_{H,x}-\pi$ and $\psi_{H,z}-\pi$ are both in $(-\pi/2,\pi/2)$. Positivity of the sum of their tangents forces positivity of the sum of those angles. This proves the claimed bound. The argument does not exclude one exceptional lift in a general nonregular cover.
