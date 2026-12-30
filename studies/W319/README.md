# Rearrangement and stability for radial events on Gaussian trees

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W319 · First edition

Radial events on a tree can be rearranged component by component after removal of edges with zero correlation. The continuous-time argument passes the inequality to a limit.

## Scope of the combined argument

The joint law factors across the resulting components, so the orientation chosen in one places no restriction on another. A zero edge can have zero weighted loss. The limiting inequality alone does not identify all cases of equality in continuous time.

## Articles and computations

The notation and programs in the main text follow A319. Each article below links to its complete argument, sources and reproduction instructions.

- [A319 · Dimension-free stability on radial Gaussian trees with unequal edge strengths](../../articles/PC-ESP-01-A319/README.md) · [Full text](../../articles/PC-ESP-01-A319/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A319/code/README.md)
- [A317 · Radial rearrangement and uniqueness for several events on a Gaussian Markov tree](../../articles/PC-ESP-01-A317/README.md) · [Full text](../../articles/PC-ESP-01-A317/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A317/code/README.md)

## Main text

We give a two-sided description of the deficit for radial Gaussian events on a tree. It distinguishes a change of orientation across an edge from changes of mass at a single vertex. No lower bound on the positive edge correlations is required.

[Heilman, Conjecture 2](https://arxiv.org/pdf/1511.00382#page=4) asks for a minimum with the first event symmetric. The second event must also be symmetric when the correlation is negative. [Neeman, Theorem 1.4](https://arxiv.org/pdf/1307.8082#page=2) gives a parallel half-space upper bound for several unrestricted events with nonnegative correlations. Here the comparison events are radial, and the dependence has a tree structure.

For independent use this article includes the tree rearrangement from [companion note PC-ESP-01-A317](../../articles/PC-ESP-01-A317/paper.md), the orientation gap from [companion note PC-ESP-01-A318](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A318/paper.md) and the two-radius operator estimates from [companion note PC-ESP-01-A311](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A311/paper.md). We state the weighted estimate first, derive the tree comparisons, and then prove the estimate. The two-radius arguments appear at the end.

## The tree law

Choose a root of a finite tree $T=(V,E)$ and place a standard Gaussian vector of dimension $d$ there. Along an edge $e=uv$ from parent $u$ to child $v$ set

$$
               X_v=\rho_e X_u+\sqrt{1-\rho_e^2}\, Z_e,\qquad
               s_e=\rho_e^2<1 ,
$$

with independent standard Gaussian innovations independent of the root. The correlation of any two corresponding coordinates is the product along their path. Thus the law does not depend on the root. Reflections of all vectors on one side of a cut change only the sign of the cut correlation, with no change in radii. A zero edge separates independent components.

Let $A_v$ have marginal mass $a_v\in(0,1)$ and let $J$ be the probability all events occur. Write $E_+(a)$ and $E_-(a)$ for the centered exterior and interior of mass $a$, and $J_+,J_-$ for the probabilities when every vertex uses the indicated orientation. We assume

$$
                 b_e=1-a_u-a_v\ge0\qquad(e=uv\in E).
$$

This condition only involves adjacent masses. Let $I_a=(1-a,1)$ in the lower marginal quantile coordinate of a radius. In these coordinates the edge operators $P_e$ are conditional averages with symmetric strictly positive density. They preserve increasing functions. For $s_e>0$ they carry every bounded increasing nonconstant function to a continuous strictly increasing one on the open interval, by the strict tail derivative and level integration. Continuity follows also from local dominated convergence for the conditional density. We use increasing in the weak sense unless strictness is specified. Recursive integration from the leaves gives the Markov factorization on the quantile coordinates themselves, since averaging a radial function depends only on the parent radius.

## Weighted deficit and a decomposition

Let $T$ be fixed. Suppose $a_v\in[\varepsilon,1-\varepsilon]$, $0<\varepsilon<1/2$, and $0\le s_e\le s_0<1$. Assume all events are radial, allowing one arbitrary event per independent component. Let

$$
 \begin{aligned}
 D&=J_+-J,\quad d_{v,\pm}=\gamma_d(A_v\triangle E_\pm(a_v)),\\
 d_v&=\min(d_{v,+},d_{v,-}),\qquad \lambda_v=\sum_{e\ni v}s_e .
 \end{aligned}
$$

Choose a nearest orientation $\sigma_v$, taking plus at ties. Then for some positive $c$ depending only on $T,\varepsilon,s_0$,

$$
 \begin{aligned}
 D\ge c\bigg[&
 \sum_v\lambda_v d_v^2+\sum_{uv:\sigma_u\ne\sigma_v}s_{uv}\\
 &+\frac1{\sqrt d}\left(\sum_{e=uv:\sigma_u=\sigma_v=-}s_e b_e+
       \sum_{e\sim f:\sigma|_{e\cup f}=-}s_e s_f\right)\bigg].
 \end{aligned}
$$

Here $e\sim f$ runs through unordered pairs of distinct adjacent edges, and the last sum requires all three signs to be negative.

Fix a sufficiently small $\tau\in(0,\varepsilon)$ depending only on the indicated parameters. Cut every edge joining different orientations or incident to a vertex with $d_v\ge\tau$. Denote these edges by $L$, let $B=\sum_{e\in L}s_e$, and write $C$ for a remaining component. A nontrivial component has common orientation $\sigma_C$. Let $J_C^\sigma$ use that specified sign $\sigma$ everywhere in $C$, and $J_C^{\sigma;v}$ restore the original event only at $v$, with the same marginal tree law. Write

$$
 \begin{aligned}
 Q_{C,v}&=J_C^{\sigma_C}-J_C^{\sigma_C;v},\\
 G_C&=\frac{1_{\{\sigma_C=-\}}}{\sqrt d}
        \left(\sum_{e\in E(C)}s_e b_e+\sum_{e\sim f\text{ in } C}s_e s_f\right).
 \end{aligned}
$$

Set these terms to zero on isolated vertices. Then $Q_{C,v}\ge0$ and

$$
                  D\asymp B+\sum_C\left(G_C+\sum_{v\in C}Q_{C,v}\right).
$$

Single-vertex losses record how far the changed mass lies from the threshold, information not determined by its amount.

## Rearrangement theorem

Suppose at most one event is arbitrary in each component of the positive edges, with all the others radial. Then $J\le J_+$. Within a component with at least three vertices all equality events must be exteriors, modulo null sets. A two-vertex component can also use both interiors if the two masses sum to one. At an isolated vertex any event of the prescribed mass works. The componentwise conclusion follows from independence and positivity of each optimal probability once proved on a tree with all $s_e>0$. We now work on such a tree. The proof for radial functions also applies to the tree obtained by using the real-parameter radial kernels for $d\ge1$, with a common marginal at every vertex.

For a bounded nonnegative function $F$ let $F^\uparrow$ be its equimeasurable increasing rearrangement. Write $F\preceq G$ if $G$ is increasing and

$$
          \int_{I_b}F^\uparrow\le\int_{I_b}G\quad(0\le b\le1).
$$

Total integrals need not agree. The same inequality holds on the full interval against any nonnegative increasing weight, by integrating indicators of its upper level sets. For continuous strictly increasing weights equality forces all the displayed inequalities to be equalities. Indeed the difference is continuous in $b$ and a strict gap on an open interval would be detected by a positive range of levels. Hence $F^\uparrow=G$ almost everywhere in that case.

For functions $F,H$ with positive support masses summing to at most one, the radial two-set theorem gives

$$
          \langle H,P_e F\rangle
                 \le\langle H^\uparrow,P_e F^\uparrow\rangle .
$$

To see this, express each function as the integral over indicators of its upper level sets. Each pair of level-set masses still sums to at most one. Equality requires pairwise equality for almost every pair of levels. For nonempty levels with sum strictly below one only the two upper intervals attain equality, and at sum one the two lower intervals are also possible.

## Rooted recursion

Begin with radial indicators. In any rooted subtree obtained on cutting one edge, or in the full tree, let $F_v$ be the probability of the events below and including $v$, conditional on the quantile at $v$. Let $G_v$ denote the exterior construction. With $D_v$ the original quantile set,

$$
       F_v=1_{D_v}\prod_w P_{vw}F_w,\qquad
       G_v=1_{I_{a_v}}\prod_w P_{vw}G_w ,
$$

where the products run over children. Both positive support sizes are $a_v$ since the kernels are positive. The function $G_v$ is increasing and strictly increasing inside its positive support if $v$ has a child.

We show $F_v\preceq G_v$ by induction. It holds at a leaf. If it holds for a child $w$, then for $|B|=b\le a_v$ the edge inequality and symmetry give

$$
 \int_B P_{vw}F_w
 \le \int_{I_b}P_{vw}F_w^\uparrow
 \le \int_{I_b}P_{vw}G_w .
$$

For the second step use the weight $P_{vw}1_{I_b}$. Taking the supremum over $B$ gives the corresponding upper interval bound for $(P_{vw}F_w)^\uparrow$, since a set of prescribed mass can select the largest values and split a level if needed. Thus

$$
       \int_B F_v\le\int_{I_b}\prod_w(P_{vw}F_w)^\uparrow
                  \le\int_{I_b}\prod_w P_{vw}G_w
                  =\int_{I_b}G_v .
$$

The first inequality follows by integrating level intersections whose measure is at most the smallest constituent measure. For the second, replace one factor at a time using the others times $1_{I_b}$ as an increasing weight. Its positive level sets lie inside $I_b$, so the restricted upper interval bounds suffice. For $b>a_v$ use the support sizes and the bound at $a_v$. This completes the induction, giving $J\le J_+$ at the root.

## Equality on an edge and throughout the tree

Cut any edge $e$. Denote the side functions by $F,H$ and their exterior versions by $G,L$. Then

$$
 \begin{aligned}
 J&=\langle F,P_e H\rangle
    \le\langle F^\uparrow,P_e H^\uparrow\rangle\\
  &\le\langle G,P_e H^\uparrow\rangle
    \le\langle G,P_e L\rangle=J_+ .
 \end{aligned}
$$

At equality both increasing weights $P_e H^\uparrow$ and $P_eG$ are continuous and strictly increasing because both support masses are interior. Hence $F^\uparrow=G$ and $H^\uparrow=L$ almost everywhere.

If there are at least three vertices one side, say the first, has a child at its cut endpoint. Hence $G$ is strictly increasing on its positive support. There is a positive measure of levels for which the upper level set of $F$ has mass strictly between zero and the endpoint mass. With any nonempty level of $H$ the sum is then strictly below one. Fubini and equality in the first step imply that almost every nonempty level of $H$ is an upper interval. Now fix such a typical level. For almost every nonempty level of $F$ the lower-interval alternative is excluded even at a mass sum of one. Thus the positive supports on both ends are upper intervals up to null sets, by taking levels decreasing to zero. Repeating on all edges proves uniqueness. For two vertices the pair theorem gives the stated alternatives directly.

## Relaxed inputs and a free vertex

The same bound holds for functions $0\le f_v\le1$ of the quantile with means $a_v$. Holding the others fixed, maximize the linear objective at one vertex by selecting the highest conditional weights, splitting a level if necessary. Replacing vertices successively by indicators cannot lower the score. At equality all replacements preserve it. Undo them in reverse order. In a nontrivial component the other vertices are by then indicators of the same orientation, and the conditional weight is a product of positive strictly monotone averages in that direction. Its unique linear maximizer is the corresponding interval. By induction no extra equality cases occur.

With one unrestricted event, root its component at that vertex. All other branch probabilities depend only on the root radius. Replacing the unrestricted indicator by its conditional expectation given the radius preserves the objective. If this conditional expectation is an indicator, it coincides almost surely with the original variable. This proves the claimed extension.

## Scalar normal limit

For a scalar standard Gaussian tree with edge correlations $s_e$ the same proof uses ordinary one-dimensional upper and lower rays. On a positive edge the maximizing pairs at all interior masses are exactly both upper or both lower by Borell and the [equality theorem of Mossel and Neeman](https://arxiv.org/pdf/1210.4126#page=4). The conditional tail probabilities have strict monotonicity by the shifted normal law. The support restriction in the rearrangement proof is now unnecessary. At equality fix a typical nonempty level on one side of a cut. Almost all nonempty levels on the other side must have that same orientation. Reversing the roles proves the same for the first side. Connectivity yields one orientation per nontrivial component, and reflection shows that either works.

## Size of the orientation gap

Fix the tree and $0<\varepsilon<1/2$, $0<s_0<1$. Let $a_v\in[\varepsilon,1-\varepsilon]$ and $0\le s_e\le s_0$. Use unordered pairs of distinct adjacent edges in the second sum below. Put

$$
 W(s)=\sum_e s_e b_e+\sum_{e\sim f}s_es_f,\qquad
                    J_+-J_-\asymp_{T,\varepsilon,s_0} W(s)/\sqrt d .
$$

The comparison holds in all integer dimensions $d\ge1$ without restrictions on the relative strengths of edges. In particular a chain of three vertices with endpoint volumes $a$ and middle volume $1-a$ has gap of order $s_1s_2/\sqrt d$. When the positive edges form a matching and their endpoint volumes are complementary, the gap vanishes exactly by independence and the pair comparison.

## Lower bound by changing one edge at a time

Use upper quantile intervals at every vertex. For an edge choose either $P_e$ or its reflected kernel $\widetilde P_e=R P_e R$, where $Rf(u)=f(1-u)$. Both preserve constants and monotonicity. With all reflected kernels the probability is $J_-$ by reflecting every coordinate. Replace kernels one by one by $P_e$ to reach $J_+$. At edge $e=uv$ the increment is

$$
                \langle F,(P_e-\widetilde P_e)G\rangle ,
$$

where $F,G$ are the probabilities on the two sides of the cut given the endpoint quantiles, including their own upper interval indicators. The other kernels may be mixed. By the recursion each side probability is its endpoint indicator times the product of the averaged child probabilities. Thus both functions are increasing, with positive supports the full endpoint intervals. Integrating over level sets expresses the increment as the integral of the two-tail gap for masses $c\le a_u,r\le a_v$. Every layer contributes nonnegatively. On compact interior ranges of $c,r$ that gap is comparable to $s_e(1-c-r)/\sqrt d$ by the orientation estimate proved in the two-radius calculation.

We use two further facts from that calculation. On the square of a fixed compact interior interval the two transition densities have a uniform positive lower bound. For an upper interval of mass there, the increment of either conditional average across two points there is at least a positive constant times $s_e$ times their separation. For the reflected kernel use the corresponding lower tail. These statements include zero strength with the derivative bound then zero.

Every product of child averages is bounded below uniformly on any fixed interior compact interval. Restrict all descendant quantiles in the integrations to $[1-\varepsilon/2,1-\varepsilon/4]$, inside all the upper intervals, and use the kernel lower bound on a compact interval enlarged to contain it. The tree is fixed. By monotonicity the lower bound at the threshold persists on its entire upper interval. Thus both $F,G$ have a range of low levels of uniformly positive length giving the full endpoint sets. This gives a lower bound $c_1s_e b_e/\sqrt d$ for the increment.

Suppose another edge $f=uw$ is present. On $[1-2a_u/3,1-a_u/3]$ the average from that child increases by at least $c_2s_f$. Indeed the child function minus a fixed small positive constant times its own upper interval indicator is still increasing by the preceding lower bound. Use the slope estimate on this subtracted interval term. All other factors are increasing and uniformly positive there. Hence $F$ increases by at least $c_3s_f$. Those levels have masses between $a_u/3$ and $2a_u/3$, so their sum with the full opposite mass $a_v$ stays below one by at least $\varepsilon/3$. The corresponding layers give a lower bound $c_4s_e s_f/\sqrt d$. Apply the same reasoning at the other endpoint. The maximum of these lower bounds controls their sum up to a tree-dependent factor. Summing over the changed edges gives the lower bound.

## A smooth integral for all the vertices

Write $m=|V|$, $h=h_d=(2d)^{-1/2}$ and $Y_v=(|X_v|^2-d)/\sqrt{2d}$. Take nonnegative edge correlations by reflection. For the one-coordinate covariance matrix $\Sigma(s)$ all eigenvalues lie in a fixed positive compact interval. Indeed the innovation transformation is nonsingular everywhere on the compact parameter set. With $\Xi=\operatorname{diag}(\xi_v)$ the joint characteristic function of the $Y_v$ is, by the Gaussian integral in each independent coordinate,

$$
       \phi(h,s,\xi)=
       \exp\left(\frac{-ih\sum_v\xi_v-\tfrac12\log Q}{2h^2}\right),
       \qquad Q=\det(I-2ih\Sigma(s)\Xi).
$$

Continue the logarithm from zero. Although entries of $\Sigma$ involve $\sqrt{s_e}$, $Q$ is polynomial in the $s_e$. Each permutation term on a principal subset uses equally many paths across any cut in either direction, hence only even powers. At zero scale the exponent tends to $-\tfrac12\sum_{uv}\Sigma_{uv}^2\xi_u\xi_v$ by the log determinant expansion. The limit is the scalar standard Gaussian tree with correlations $s_e$. Negative scale reflects all coordinates.

For real $h$, the eigenvalues $\lambda_j$ of $\Sigma^{1/2}\Xi\Sigma^{1/2}$ are real with $\sum_j\lambda_j^2\ge c|\xi|^2$ by the uniform lower singular value bound. Thus

$$
 |Q|^2=\prod_j(1+4h^2\lambda_j^2)\ge1+c' h^2|\xi|^2,\qquad
 |\phi|\le(1+c'h^2|\xi|^2)^{-1/(8h^2)} .
$$

As $\log(1+x)/x$ decreases, the latter has any prescribed integrable power decay after restricting $|h|$ sufficiently. Taylor's integral remainder for $\log Q$ in $h$ beyond the linear term cancels the denominator $h^2$. Its integrand uses only derivatives of the polynomial $Q$ and reciprocal powers of $Q$ at intermediate real scales. Since $|Q|\ge1$, all required fixed orders of mixed derivatives of the exponent in $s,h,\xi$ have polynomial growth, also at zero edge strengths by one-sided continuation. Choose the decay first to dominate those polynomials and all prescribed additional weights. Fourier inversion and integration by parts give the corresponding spatial derivatives and any required finite order of integrable spatial decay uniformly.

Use the same construction for marginals. On compact interior volume ranges the upper quantiles $q_h(a_v)$ are smooth to the required order near $h=0$ by the implicit function theorem and positivity of the limiting normal density at the quantiles. Let $B(h,s)$ be the integral of the inverted joint density above these thresholds. For scales between actual dimensions this can be read simply as a smooth integral, with no positivity assumption on its integrand. Differentiating including the moving faces is justified by the spatial estimates. We have $J_+=B(h_d,s)$, $J_-=B(-h_d,s)$ for all sufficiently large $d$. In particular $D(s)=J_+-J_-$ satisfies for any fixed multi-index $\alpha$

$$
           \sup_{[0,s_0]^E}|\partial_s^\alpha D(s)|
                                    \le C_\alpha/\sqrt d .
$$

For the remaining finitely many $d$ use the original joint Gaussian integrals, real analytic in the edge correlations on the open cube by local Gaussian domination, also for a small complex neighborhood of each real parameter point. Reflection across a cut gives evenness in each correlation. Thus they are smooth in $s_e$ down to zero. The bounds on compact parameter sets are uniform in the events since the dominating density derivatives are integrable.

## Upper bound using subsets of edges

For $H\subseteq E$ let $s_H$ agree with $s$ on $H$ and vanish elsewhere. For $F\subseteq E$ use

$$
      \Delta_F D=\sum_{H\subseteq F}(-1)^{|F|-|H|}D(s_H).
$$

By inversion $D(s)=\sum_F\Delta_F D$ and the empty term is zero. When $F$ contains adjacent edges $e,f$, integrating a derivative in each selected parameter gives

$$
          |\Delta_F D|\le C d^{-1/2}\prod_{g\in F}s_g
                             \le C d^{-1/2}s_es_f .
$$

For a matching, every subset score factors into pair probabilities and isolated masses. Telescoping the difference of the two products at each subset and using the compact-volume pair estimate gives $|D(s_H)|\le C d^{-1/2}\sum_{e\in H}s_e b_e$. Summing over finitely many subsets gives the upper bound. This argument avoids any need for a uniform volume estimate on arbitrarily small level sets in the lower-bound proof.

## Continuity with varying dimensions and inputs

The radial reduction permits $0\le f_v\le1$ with integral $a_v$. Distances to interval indicators are measured in $L^1$, exactly the original distances in the conditional expectation reduction. The two candidate indicators have distance $2\min(a_v,1-a_v)\ge2\varepsilon$. We use the operator and kernel estimates proved in the two-radius sections below, including the ordinary scalar normal limit $d=\infty$. In lower quantile coordinates they give

$$
       P_{d,s}=\Pi_0+sH_{d,s},\qquad
       H_{d,s}=\sum_{j\ge1}s^{j-1}e_{d,j}\otimes e_{d,j}.
$$

Here $\Pi_0$ averages over $(0,1)$ and the $e_{d,j}$ are normalized polynomials in the standardized squared radius, or normal Hermite polynomials in the limit. The operators are compact, positive semidefinite contractions, continuous in operator norm on the compact parameter set. At $s=0$, $H_{d,0}=z_d\otimes z_d$ for a strictly increasing mean-zero, unit-variance variable $z_d=e_{d,1}$.

The functions $H_{d,s}g$ with $\|g\|_2\le1$ have uniformly bounded equicontinuous representatives on each compact interior interval. Indeed $H_{d,s}^2=H_{d,s^2}$. Replace evaluation at a point by averaging on shrinking neighborhoods. The squared $L^2$ distance between the images under $H$ of two normalized neighborhood indicators is a sum of four averages of the kernel of $H_{d,s^2}$ with signs. Uniform boundedness and equicontinuity of this kernel on an enlarged compact square give a uniform limit in $L^2$ for the representing vectors and uniform continuity of the limits. Testing against $g$ proves the assertion, and the averages recover the functions almost everywhere.

Along convergent parameter sequences with weak $L^2$ convergence of all vertex functions, the tree score converges. By the recursion the side functions converge weakly from the leaves up, and compactness after an edge gives strong convergence. Finite products of strongly convergent functions in $[0,1]$ converge strongly. Multiplication by the current weakly convergent input yields weak convergence, first testing with bounded functions then using density. Thus for any cut the pairing $\langle F,H_{d,s}G\rangle$ of the side functions is continuous as well. So are the distances to the intervals since $\|f-1_I\|_1=\int f+|I|-2\int_I f$ and endpoints vary continuously.

## Local expansion on a component

On a fixed subtree let all vertices be near the same orientation $\sigma$. Compute $\lambda_v$ using only subtree edges. Write $g_v$ for the corresponding indicator with threshold $t_v$, $q_v=f_v-g_v$, $m_v=\|q_v\|_1$ and

$$
           R_v=\int_0^1 |u-t_v|\,|q_v(u)|\,du\ge m_v^2/4 .
$$

The bound follows by placing the mass $m_v/2$ on each side next to the threshold. All small errors below are uniform as $\max m_v\to0$.

With all other inputs fixed at $g$, the conditional weight $M_v$ is the product of incident branch averages. It is monotone in direction $\sigma$, with increments in that direction at least $c\lambda_v$ times the distance on a compact interval containing all thresholds in its interior. Indeed each child message dominates a fixed positive multiple of its indicator with a monotone remainder, by the support lower bound in the orientation proof. The slope estimate contributes at least $cs_e$ per edge, and the other factors have positive lower bounds on this interval. For the lower orientation reflect all coordinates. Subtracting the threshold value and using monotonicity beyond the compact interval gives the single-site loss

$$
                  Q_v=-\int q_v M_v\ge c\lambda_v R_v .
$$

For the product $M$ of any subset of undisturbed branch averages, let $c_M$ be the product of their individual means. If $\lambda_v>0$, the family $(M-c_M)/\lambda_v$ is relatively compact in $L^2$ and locally uniformly bounded and equicontinuous. Telescope the product. Each term contains $(s_e/\lambda_v)H_{d,s_e}F_e$ with other factors bounded means or branch averages. Images of the unit ball under the whole compact operator family are relatively compact by finite norm approximation. Products of such images with uniformly bounded relatively compact factors remain relatively compact, by taking almost everywhere convergent subsequences for the bounded factors and applying dominated convergence to the fixed limiting $L^2$ factor. This also treats $M H_{d,s}g$ for $\|g\|_2\le1$.

For any family $\mathcal H$ with these compactness and continuity properties,

$$
                  \sup_{h\in\mathcal H}\left|\int q_v h\right|
                          =o(\sqrt{R_v}).
$$

Subtract $h(t_v)$. Within distance $\eta$ the bound is $\omega(\eta)m_v$ for a common modulus. Farther away the changed mass $r$ is at most $R_v/\eta$ and tends to zero. The far perturbation divided by $\sqrt r$ is bounded in $L^2$ and tends weakly to zero by its vanishing $L^1$ norm. Pairing with a compact family tends uniformly to zero. Omit empty parts and send the perturbations to zero before sending $\eta$ to zero.

Apply this estimate using the two families just described. The identities $P_{d,\sqrt s}^2=P_{d,s}$ and $H_{d,\sqrt s}^2=H_{d,s}$ give for an incident edge $e$

$$
 \begin{aligned}
 \|P_{d,\sqrt{s_e}}(q_vM)\|_2^2
   &=\left(\int q_vM\right)^2+s_e\langle q_v M,H_{d,s_e}q_vM\rangle\\
   &\le o(\lambda_v^2 R_v)+s_e\,o(R_v)=o(\lambda_v R_v).
 \end{aligned}
$$

For the second term take the supremum against the dual unit ball after applying $H_{d,\sqrt{s_e}}$, using the enlarged compact parameter range up to $\sqrt{s_0}$. For $\lambda_v=0$ the product $M$ is constant and the left side vanishes.

Expand the tree probability in the $g_v+q_v$. In each term with two or more perturbations the minimal subtree joining them has two leaves $v,w$, both perturbed. Integrate along their path. The terminal inputs are $q_v M,q_wM'$ because all off-path branches there are unperturbed. Interior factors have modulus at most one even with disturbed branches. Split each terminal edge into two equal transition steps, or give one step to each endpoint if the path has just one edge. Intermediate operators and multipliers are $L^2$ contractions. Cauchy-Schwarz and the preceding estimate bound the term by $o(\lambda_v R_v+\lambda_w R_w)$. Summing gives

$$
               J^\sigma-J=\sum_v Q_v+o\left(\sum_v\lambda_v R_v\right).
$$

If the weighted sum vanishes, perturbed vertices are incident only to independent edges and both sides vanish. Choose $\tau$ small enough that the local loss lies between one half and three halves of $\sum Q_v$ for both orientations and every connected subtree.

## The cost of edges between components

We prove $D\ge cB$. If this failed, take a sequence with $B>0$ and $D/B\to0$. Pass to a subsequence fixing the cut edges, chosen signs and flags $d_v\ge\tau$, with convergent masses, strengths and compactified dimension, and weakly convergent vertex functions. Since $B$ is bounded, equality holds in the limit.

Keep only the strictly positive limiting strengths. Every resulting component is optimal, since the product of the scores reaches the product of their positive upper bounds. On a component with at least two vertices the equality classification above gives same-direction intervals, also in the normal limit. The candidate intervals are separated by at least $2\varepsilon$, so along this subsequence those vertices are eventually near their common direction. Thus every cut strength tends to zero and any flagged vertex becomes isolated.

At an isolated vertex the first moment $\int z_d f$ of the limiting function has the chosen sign if it was unflagged. Indeed the upper and lower interval moments have strict opposite signs with absolute values uniformly separated from zero by monotonicity and compactness. The moment error at distance at most $\tau$ is at most $\sqrt\tau$ by Cauchy-Schwarz. Reduce $\tau$ in advance accordingly. At an endpoint of a nontrivial optimal component the entire side function has the sign of its orientation in this moment, by monotonicity, nonconstancy and the covariance formula.

Start with the cut edges independent and restore them successively. At edge $e$ the deficit changes exactly by

$$
    s_e\big[\langle F_+,H_{d,s_e}G_+\rangle
                  -\langle F,H_{d,s_e}G\rangle\big],
$$

where the two pairs denote the cut-side functions for the exterior and original configurations. By continuity the bracket tends to the difference of two products of first moments, since $H_{d,0}=z_d\otimes z_d$. Other limiting components on either side contribute their common positive optimal factors. The candidate product is strictly positive.

If both endpoints were unflagged, the cut means their signs differ, so the other product is negative. Otherwise a flagged endpoint is isolated in the limit. If the original product is positive, change this isolated input to the interval with moment of the same sign as the opposite moment. The product strictly increases by strict monotonicity of $z_d$ and uniqueness of the two extreme moment intervals, since the original input stays at distance at least $\tau$ from both. The changed product is at most the candidate product. Indeed turn on just this edge in the limiting configuration at strength $t>0$, keeping the remaining zero edges independent. At $t=0$ both scores agree because the isolated mass is unchanged. For $t>0$ the rearrangement theorem bounds the modified score by the exterior score, including at infinite dimension by its scalar version. Right differentiation at zero gives the product comparison. If the original product is nonpositive a strict gap was already present.

All brackets therefore have positive limits, irrespective of order. Summing over the fixed finite cut set starting from a nonnegative deficit contradicts $D/B\to0$.

## Combining the estimates

Let $D_0$ be the deficit with cut edges independent. The operator norm bound gives $|D-D_0|\le2B$. Together with $D\ge cB$ this yields $D\asymp D_0+B$. Each component optimum is at least the product of its vertex masses, using constant relaxed functions. The difference of products is at most the sum of individual component gaps and at least each individual gap times the product of the other optimal values. Since the tree is fixed, $D_0$ is comparable to the sum of component deficits. Each splits into the orientation gap and the local loss. Applying the gap theorem and local expansion proves the two-sided decomposition.

Within each component the single-site losses control the weighted squared distances by $R_v\ge d_v^2/4$. Cut edges contribute at most $2B$ to their global sum. Every sign disagreement is cut, and negative-orientation terms involving a cut edge are bounded in sum by a fixed multiple of $B$. This proves the stated lower bound.

For comparable positive strengths of order $s$ on a tree of at least three vertices the all-negative orientation has loss comparable to $s(\max_e b_e+s)/\sqrt d$. With just one nonzero edge, opposite signs cost order $s_e$ at small strength by the strict moment sign change. On that edge exchanging adjacent intervals of length $t$ at one optimal threshold costs order $s_e t^2$ by the two-sided derivative estimates. The weights and squared distances thus reflect actual losses. The constants are qualitative for a fixed tree, away from extreme masses and absolute correlation one.

## Two-radius comparisons and compactness

## Extremal pairs

Let $R,T$ be the lengths of two standard Gaussian vectors in $\mathbb R^d$ with jointly Gaussian law and cross covariance $\rho I_d$, where $0<|\rho|<1$. Write $E_+(a)$ and $E_-(a)$ for the exterior and interior tails of mass $a$. Fix $0<a,b<1$. Among pairs $A,B$ of events in the respective vectors with these probabilities, require only that $A$ depend on the length. Then the entire list of extremizers of the joint probability, up to null sets, is

$$
 \begin{array}{c|c|c}
   &\text{condition}&(A,B)\\ \hline
 \text{maximum}&a+b\le1&(E_+(a),E_+(b))\\
 \text{maximum}&a+b\ge1&(E_-(a),E_-(b))\\
 \text{minimum}&a\le b&(E_+(a),E_-(b))\\
 \text{minimum}&a\ge b&(E_-(a),E_+(b)).
 \end{array}
$$

Both rows of a given type apply at equality. At zero correlation every pair has value $ab$. At $|\rho|=1$ the bounds are $\max(0,a+b-1)$ and $\min(a,b)$ by intersection, attained by the indicated pairs without a uniqueness assertion.

It suffices to take positive correlation by reflecting the first vector. Conditional on the second vector, the probability of $A$ depends only on its length. Thus replacing $1_B$ by its conditional mean given that length preserves the objective. We prove the table for the larger class of all functions of the two radii valued in $[0,1]$, maximizing or minimizing their expected product with the means fixed. An indicator conditional mean forces the original indicator to coincide with it almost surely. The same reduction works when the first event depends only on the length of a projection onto a fixed nonzero subspace, using its dimension. We prove the result also for the real parameter radial law defined below.

## The radial law

We allow real $d\ge1$. Put $p=d/2$, $\rho=e^{-\tau}$ for time $\tau>0$, $\Delta=1-\rho^2$, $\beta=\rho/\Delta$. The marginal density of each radius is

$$
 c(r)=\frac{2^{1-p}}{\Gamma(p)}r^{d-1}e^{-r^2/2},\qquad r>0 .
$$

For $d>1$ take $\omega$ with density proportional to $(1-x^2)^{(d-3)/2}$ on $(-1,1)$. At $d=1$ take equal masses at $\pm1$. Define

$$
 \begin{aligned}
 M_j(z)&=\mathbb E[\omega^j e^{z\omega}],\\
 K_j(r,t)&=\Delta^{-p}\exp[-\rho^2(r^2+t^2)/(2\Delta)]M_j(\beta rt),
                       \qquad j=0,1 .
 \end{aligned}
$$

The joint density of radii $R,T$ is $c(r)c(t)K_0(r,t)$. For integer $d$ this follows by polar coordinates for jointly standard Gaussian vectors with cross covariance $\rho I_d$. A negative correlation has the same radial law by reflection.

For all these $d$, beta integration gives $M_0(z)=\sum_{k\ge0}(z^2/4)^k/[k!(p)_k]$, where $(p)_k=\Gamma(p+k)/\Gamma(p)$. In particular $M_0'=M_1$ and $M_1'=M_0-(d-1)M_1/z$. In the conditional density $q_r(t)=c(t)K_0(r,t)$ the series gives a Poisson mixture. Given $R=r$, draw $N$ of mean $\rho^2r^2/(2\Delta)$ from the Poisson law, then $T^2/2$ from the gamma law of shape $p+N$ and scale $\Delta$. This proves normalization. The unconditional Laplace transform of $R^2/2,T^2/2$ is

$$
            (1+u+v+\Delta uv)^{-p} .
$$

Indeed the conditional transform in $v$ is $(1+\Delta v)^{-p}\exp[-\rho^2r^2v/(2(1+\Delta v))]$, then integrate in $r$. This is the classical bivariate gamma law of Kibble. See [LMoudden and Marchand, Example 1.1](https://www.usherbrooke.ca/mathematiques/fileadmin/sites/mathematiques/documents/Recherche/Publications/Rapports_de_recherche/rr171.pdf#page=2) for the earlier work and a joint mixture representation.

## Two differential identities

The series identities yield

$$
 \begin{aligned}
 \partial_r q_r(t)&=-\rho\,\partial_t[c(t)K_1(r,t)],\\
 \partial_\tau q_r(t)&=c(r)^{-1}\partial_r[c(r)\partial_r q_r(t)] .
 \end{aligned}
$$

For the first identity the derivative on the left divided by $c(t)$ is $\beta t K_1-\rho^2r K_0/\Delta$. For the second, both sides divided by $c(t)$ are

$$
 \left(-\frac{d\rho^2}{\Delta}+\frac{\rho^2(r^2+t^2)}{\Delta^2}\right) K_0
           -\frac{\rho(1+\rho^2)rt}{\Delta^2}K_1 .
$$

All differentiations under integrals at positive time are justified locally by polynomial times Gaussian bounds. In particular $M_j$ and its first two derivatives are bounded by $e^{|z|}$ on the real line, and the product of marginal densities times the exponential kernel decays at least as fast as a polynomial times $\exp[-(r^2+t^2)/(2(1+\rho))]$.

## Which pair of tails is larger?

Use $E_+(a)$ for the exterior of marginal mass $a$ and $E_-(a)$ for the interior, with boundary radii $r_\pm(a)$. For $0<a,b<1$ put

$$
 C_\pm(\tau,a,b)=\Pr(R\in E_\pm(a),T\in E_\pm(b)),\qquad
 j_\pm(a)=c(r_\pm(a)).
$$

We claim $j_+(a)<j_-(a)$ for $0<a<1/2$. This follows from the decreasing density in dimension one. Otherwise $r_\pm'=\mp1/j_\pm$ gives

$$
              j_\pm j_\pm''=-1-(d-1)/r_\pm^2 .
$$

The two functions agree at one half and both vanish in the limit at zero. At a nonpositive interior minimum of $j_--j_+$ its second derivative would be negative since $r_-<r_+$ and $j_-\le j_+$. This proves the claim.

Write $U_\pm(r)=\Pr(T\in E_\pm(b)\mid R=r)$. By the first identity,

$$
 U_\pm'(r)=\pm\rho\,c(r_\pm(b))K_1(r,r_\pm(b)).
$$

The kernel $K_1$ is strictly positive for positive arguments by pairing $\omega$ with $-\omega$. The boundary terms at zero and infinity vanish by $M_1(0)=0$ and Gaussian decay. Integrate the second identity in the first radius over the chosen tail. Since $cU_\pm'$ vanishes at both ends, endpoint differentiation and exchangeability give

$$
 \begin{aligned}
 C_{\pm,a}&=U_\pm(r_\pm(a)),\qquad
 C_{\pm,aa}=\mp U_\pm'(r_\pm(a))/j_\pm(a)<0,\\
 C_{\pm,\tau}&=j_\pm(a)^2C_{\pm,aa}=j_\pm(b)^2 C_{\pm,bb},\\
 C_{\pm,ab}&=K_0(r_\pm(a),r_\pm(b))>0 .
 \end{aligned}
$$

In particular each branch has strictly negative second derivative along a line of constant $a+b$.

Let $D=C_+-C_-$ on the closed triangle $a,b\ge0$, $a+b\le1$. The difference vanishes on the axes. On the diagonal edge use exchangeability and

$$
           C_-(\tau,a,b)=a+b-1+C_+(\tau,1-a,1-b) .
$$

At time zero both probabilities tend to $\min(a,b)$ since $\mathbb E[(R^2/2-T^2/2)^2]=2p\Delta$ by the transform. The continuous marginals and the bound $|\delta a|+|\delta b|$ for changes in either probability give continuity on the closed cylinder over any finite time interval.

At every spatial interior point at least one volume is below one half. If it is $a$, then

$$
       D_\tau-j_+(a)^2 D_{aa}
               =(j_+(a)^2-j_-(a)^2) C_{-,aa}>0 .
$$

The same holds with $b$ if that coordinate is smaller than one half. If $D\le0$ somewhere in the interior at positive time, a nonpositive global minimum up to that time occurs at a spatial interior point of positive time. There $D_\tau\le0$ even at the final time by the left derivative, and $D_{aa},D_{bb}\ge0$. Using the smaller coordinate gives a contradiction. Thus

$$
        \operatorname{sgn}(C_+-C_-)=\operatorname{sgn}(1-a-b)
$$

by complementation. For each $0<s<2$ the function $F_s(a)=\max_\pm C_\pm(\tau,a,s-a)$ is given by one smooth branch on the whole open segment $\max(0,s-1)<a<\min(1,s)$. The branches agree there if $s=1$. In all cases $F_s''(a)<0$.

## Compactness and the crossing points

Use $P$ for the conditional operator, $(Pf)(r)=\int q_r(t)f(t)\,dt$, on the marginal $L^2$ space. The conditional mixture shows that $P$ preserves polynomials in $r^2/2$ of degree at most $j$ with top coefficient multiplied by $\rho^{2j}$. Indeed the gamma moment of order $j$ is $\Delta^j(p+N)_j$, and the leading term of the Poisson moment of order $j$ is the $j$th power of its mean. These polynomials are dense. If $h$ is orthogonal to all of them, its transform against the gamma law with weight $e^{z r^2/2}$ is analytic for $\operatorname{Re} z<1/2$ by Cauchy-Schwarz. All derivatives at zero vanish, so uniqueness of the Fourier transform gives $h=0$. Self-adjointness now makes the orthonormal polynomials eigenvectors with eigenvalues $\rho^{2j}$ for $j\ge0$. In particular $P$ is compact, injective and strictly positive definite.

For $0\le f\le1$, $U=Pf$ extends to an even entire function. Taking absolute values in the angular integral at a complex radius $z$ bounds it by the real transition integral at $\operatorname{Re}z$ times $\exp(\rho^2(\operatorname{Im}z)^2/(2\Delta))$. The same Gaussian envelope on compact sets permits analytic continuation under the integral. If $f$ is nonconstant then $U$ is nonconstant by injectivity. Every real level set is discrete, hence null. At a prescribed mass $a\in(0,1)$ the unique maximizer of $\langle g,U\rangle$ among $0\le g\le1$ of this mass is the indicator of $\{U>\alpha\}$ of that mass. Indeed the distribution has no atoms and $(1_{\{U>\alpha\}}-g)(U-\alpha)\ge0$, strictly wherever the indicators differ from $g$ off the level.

For such a set count only positive radii where $U-\alpha$ changes sign. After filling in or removing isolated contacts the crossings specify the set up to null sets. There are $O(1+L^2)$ crossings up to radius $L$. Divide out a possible finite-order zero at the origin and apply Jensen's formula to the resulting entire function on a circle of radius between $2L$ and $3L$ avoiding zeros. Each zero up to $L$ contributes at least $\log 2$ and the log maximum is $O(1+L^2)$ for $L\ge1$. There is no accumulation at zero.

## One constraint for two moving volumes

Write $\mu$ for the marginal law. Fix $s\in(0,2)$ and maximize

$$
        \mathcal D(f,g)=\langle f,Pg\rangle-F_s\left(\int f\,d\mu\right)
$$

over $0\le f,g\le1$ with $\int(f+g)\,d\mu=s$. The feasible set is weakly compact in $L^2(\mu)^2$ by boundedness, convexity and norm closure. Compactness of $P$ makes the objective weakly continuous on it. The two endpoints in volume give zero difference and the preferred same-direction pairs also give zero. At interior volumes $a,b$ one has $F_s(a)>ab$ since the first tail indicator and the conditional probability of the second are monotone in the same direction, the latter strictly. This follows by writing twice the covariance as the expected product of differences on independent copies.

It is enough to show that any maximizer with interior volumes is a pair of single tails in the same direction. Then the maximum difference must be zero, and every equality pair at fixed volumes must itself be such a maximizer. Neither function can be constant at an interior maximizer by the strict covariance. Optimizing separately at fixed masses forces both to be indicators of upper level sets of the other potential by the preceding argument. Write $f=1_A$, $g=1_B$, $U=Pg$, $V=Pf$. If either set has a single positive crossing, the strict derivative sign of its conditional probability forces the other set to be a single tail with the same orientation.

Suppose instead there are at least two crossings on each side. Denote them in increasing order by $r_i,t_j$ respectively, with signs $\epsilon_i,\eta_j$ equal to $+1$ for a rightward exit and $-1$ for an entry. Each list alternates. Define

$$
 \begin{aligned}
 p_i&=c(r_i),\qquad q_j=c(t_j),\qquad B^{(l)}_{ij}=p_i q_j K_l(r_i,t_j),\\
 D_i&=p_i|U'(r_i)|,\qquad E_j=q_j|V'(t_j)| .
 \end{aligned}
$$

Use $D,E$ also for the diagonal matrices of these weights. Both kernel matrices have absolutely summable entries by the crossing count and the Gaussian bound on the joint density, since $0<K_1<K_0$ at positive radii. The derivatives at the crossings satisfy $U'(r_i)=-\epsilon_i|U'(r_i)|$ and $V'(t_j)=-\eta_j|V'(t_j)|$, allowing zero derivatives. Thus

$$
             B^{(1)}\eta=\rho^{-1}D\epsilon,\qquad
             (B^{(1)})^\top\epsilon=\rho^{-1} E\eta .
$$

Indeed integrate $\partial_r q_r(t)=-\rho\,\partial_t[c(t)K_1(r,t)]$ over the intervals of $B$. At $r_i$ each endpoint contributes $-\rho\eta_j c(t_j)K_1(r_i,t_j)$ to $U'$. A truncation endpoint at infinity contributes zero in the limit, and so does the origin. Exchange the roles to get the second identity. Both diagonal sums are therefore finite.

## The second variation

In probability coordinates $u(r)=\int_0^r c(t)\,dt$ move the endpoints by

$$
              h\epsilon_i p_i v_i,\qquad h\eta_j q_j w_j ,
$$

where $v,w$ have finite support. For small $|h|$ the order is unchanged and the two mass changes are exactly $h\,p^\top v$ and $h\,q^\top w$, with $p,q$ here denoting the weight vectors. Differentiate the joint probability in each endpoint. Its derivative is the sum of $p_i v_i U_h(r_i(h))$ and $q_j w_j V_h(t_j(h))$ over their indices, with potentials of the moved sets. Differentiating the evaluation points, of initial speeds $\epsilon_i v_i,\eta_j w_j$, gives the two negative diagonal terms below. Differentiating the other set in each potential gives the same mixed term twice, since in probability coordinates the density is $K_0$. Consequently maximality gives

$$
 \begin{aligned}
 Q_l(v,w)&=2v^\top B^{(l)}w-v^\top Dv-w^\top Ew,\\
 Q_0(v,w)&\le F_s''(a)(p^\top v)^2\le0\quad
                \text{if }p^\top v+q^\top w=0 .
 \end{aligned}
$$

## Two positive directions

For $Q_1$ give every positive sign on both sides the value $x$ and every negative sign the value $y$. Let $D_+,D_-$ be the corresponding totals of the diagonal weights from both sides, and put $L=\sum_{\epsilon_i\ne\eta_j}B^{(1)}_{ij}>0$. The two boundary identities give

$$
     Q_1=(\rho^{-1}-1)(D_+ x^2+D_- y^2)+L(x+y)^2 .
$$

For example twice the sum over the positive-positive block minus $L$ is $\rho^{-1}D_+$. If $D_++D_->0$, this quadratic form in two variables is positive definite. Truncate both sign lists to long finite prefixes. All three coefficients converge absolutely, so positive definiteness persists for some finite truncation. No infinite vector needs to be in $\ell^2$. On that truncation add $\delta I$ to each diagonal for small enough $\delta>0$, preserving the two positive directions. Write $R_0=(D+\delta I)^{-1/2}$ and $T_0=(E+\delta I)^{-1/2}$. By congruence the resulting form is represented by

$$
 \begin{pmatrix} -I&R_0 B^{(1)}T_0\\ T_0(B^{(1)})^\top R_0&-I\end{pmatrix}.
$$

Its positive inertia is the number of singular values of $R_0 B^{(1)}T_0$ above one by the singular value decomposition. Thus the second is above one. The kernel comparison proved below applies after this scaling, because all factors outside $M_l$ split into a positive row factor and a positive column factor. Hence

$$
                s_2(R_0 B^{(0)}T_0)>s_2(R_0 B^{(1)}T_0)>1 .
$$

Undoing congruence and the diagonal penalty shows that $Q_0$ is positive definite on some two-dimensional subspace. If instead all diagonal terms vanish, take two crossings on each side. The comparison below gives two positive singular values of the corresponding $B^{(0)}$, so the block matrix with zero diagonal blocks again has two positive eigenvalues.

Such a subspace contains a nonzero vector satisfying the single linear constraint on the sum of volumes. This contradicts the second variation. The maximizers must therefore have one boundary on each side. The heat equation comparison gives exactly the two maximum rows. Complementing the second event changes the volume sum to $a+1-b$ and subtracts the score from $a$, giving the minimum rows.

## Proof of the kernel comparison

For the classical Gantmacher-Krein theory see [Pinkus, Chapter 5](https://www.cambridge.org/core/books/abs/totally-positive-matrices/eigenvalues-and-eigenvectors/934B1F09D83484611D468626096798B9). We give the compound-matrix argument we need, which uses minors only up to order two.

## The two singular vectors

Let $K$ have at least two rows and two columns, positive entries and strictly positive ordered minors of order two. Perron-Frobenius applied to its two Gram matrices gives a simple leading singular value $s_1$ and matched positive unit vectors $u_1,v_1$. The second exterior power of $K$ also has positive entries, indexed by increasing pairs. The singular value decomposition shows that the largest singular value there is $s_1s_2$, with all pairwise products of distinct indices in the list of singular values. Thus $s=s_2>0$ is simple. For matched unit vectors $u,v$,

$$
              Kv=su,\qquad K^\top u=sv .
$$

The matched leading vectors $u_1\wedge u,v_1\wedge v$ have all coordinates strictly of one sign, the same sign on both sides. We can therefore choose $u,v$ so that both $u_i/(u_1)_i$ and $v_j/(v_1)_j$ are strictly decreasing. Orthogonality forces a positive part followed by a negative part on each side, with at most one intervening zero.

## The multiplier and its effect on the second singular value

Let $B$ satisfy these same conditions, of size $m\times n$ with $m,n\ge2$. Let $H$ be nonincreasing in each index and have nonnegative adjacent mixed differences

$$
       H_{ij}-H_{i+1,j}-H_{i,j+1}+H_{i+1,j+1}\ge0\qquad(i<m,\ j<n).
$$

For $A_{ij}=\exp(H_{ij}) B_{ij}$ we claim

$$
             s_2(A)\ge\exp(H_{mn})s_2(B),
$$

strictly if $H$ is nonconstant. Along $K_{ij}=\exp(\theta H_{ij})B_{ij}$, $0\le\theta\le1$, every ordered minor of order two remains positive. Indeed the condition is a strict mixed difference inequality for the entrywise logarithm on a rectangle, and the corresponding difference of $H$ is a sum of adjacent differences.

Let $p$ retain just the first $k$ entries of $u$, and $q$ the first $l$ entries of $v$, setting all others to zero. We show $Q_{kl}=p^\top Kq>0$ for every nonempty pair of prefixes. This holds if both are nonnegative. If $p\ge0$ and $q$ contains a negative entry, then $v-q\le0$, so

$$
           p^\top Kq\ge p^\top Kv=s\|p\|^2>0 .
$$

The transposed case follows in the same way. If both prefixes contain negative entries, put $p=a-b$ and $q=c-d$, with $a=u_+$, $c=v_+$ and $b,d\ge0$. The positive parts are themselves prefixes. Hence $a^\top Kq>0$ and $p^\top Kc>0$. The ratios

$$
           r_i=\frac{(Kq)_i}{(Kc)_i}=1-\frac{(Kd)_i}{(Kc)_i}
$$

are nonincreasing. Cross multiplication gives a nonnegative weighted sum of ordered second minors since the support of $c$ precedes that of $d$. Let $r_*$ be the value at the last index of the support of $a$. If $r_*\le0$ then $b^\top Kq\le0$, which suffices. Otherwise $(a_i-b_i)r_i\ge(a_i-b_i)r_*$, so multiplication by $(Kc)_i$ and summation give $Q_{kl}\ge r_*p^\top Kc>0$.

Adjoin a final row and column of zeros to $H$ and call the resulting adjacent mixed differences $h_{kl}$ for $k\le m,l\le n$. All except possibly $h_{mn}=H_{mn}$ are nonnegative, and $H_{ij}=\sum_{k\ge i,l\ge j}h_{kl}$. By simplicity the positive singular value has local differentiable normalized singular vectors, for example by the symmetric block dilation. Differentiate $Kv=su$ and multiply by $u^\top$. The unit norms cancel the vector derivatives, giving

$$
          s'=u^\top K'v=\sum_{kl}h_{kl}Q_{kl}\ge H_{mn}s .
$$

For nonconstant $H$ at least one other difference is positive. Integration proves the assertion, including equality exactly for constant $H$.

## The two spherical averages

For real $d>1$ let $\omega$ have density proportional to $(1-x^2)^{(d-3)/2}$ on $(-1,1)$, and for $d=1$ put equal masses at $\pm1$. In integer dimension this is the first coordinate of a uniform sphere point by polar integration. Put

$$
 M_j(z)=\mathbb E[\omega^j e^{z\omega}],\quad j=0,1,\qquad
 w(z)=M_1(z)/M_0(z)\qquad(z>0).
$$

Both $\log M_j(e^v)$ are strictly convex in $v$. Their second derivatives are variances of the exponents under the normalized terms of their power series, each with at least two positive terms. We need that $H(v)=-\log w(e^v)$ is positive, strictly decreasing and strictly convex. The ratio is $I_{d/2}(z)/I_{d/2-1}(z)$ by the power series for modified Bessel functions. For context on Riccati comparisons for these ratios see [Segura](https://arxiv.org/abs/2105.02524). Here is a direct proof.

The exponential tilt has mean $0<w<1$ and strictly positive variance $w'$. Beta integration, or direct inspection at $d=1$, gives the even moment ratio $(2j+1)/(2j+d)$ from order $2j$ to $2j+2$. Consequently

$$
 \begin{aligned}
 M_0''+(d-1)M_0'/z&=M_0,\qquad w'=1-w^2-(d-1)w/z,\\
 \eta&=zw'/w,\qquad D=d-1,\qquad \eta+D=z(1/w-w),\\
 L&=z(1/w+w)=\sqrt{4z^2+(\eta+D)^2},\\
 z\eta'&=\eta+D-\eta L .
 \end{aligned}
$$

Near zero the analytic expansion $\eta=1-2z^2/[d(d+2)]+O(z^4)$ gives $\eta'<0$. At a first zero of this derivative differentiation would give $z\eta''=-4z\eta/L<0$, impossible on arrival from negative values. Thus $H'=-\eta(e^v)<0$ and $H''>0$.

Take strictly increasing positive lists $r_i,t_j$ of length at least two each, arbitrary positive weights $a_i,b_j$, and $\beta>0$. Then the matrices

$$
                K^{(l)}_{ij}=a_i b_j M_l(\beta r_i t_j),\quad l=0,1,
$$

have strictly positive ordered second minors by log convexity in the log argument. The log ratio is $H(\log\beta+\log r_i+\log t_j)$, with the required monotonicity and mixed differences by convexity. At the largest pair of indices it is still positive. It follows that

$$
                  s_2(K^{(0)})>s_2(K^{(1)})>0 .
$$

## A smooth extension in the dimension parameter

Use $\Phi,\varphi$ for the standard normal distribution function and density. For $0\le s\le s_0<1$ let $g_s$ be the bivariate normal density with standard marginals and correlation $s$. Write $x=\Phi^{-1}(1-a),y=\Phi^{-1}(1-b)$ and $G_s(a,b)$ for the joint probability above these thresholds. For $h\ne0$ take $p=1/(4h^2)$ and the Kibble pair $G,G'$ with transform $[1+u+v+(1-s)uv]^{-p}$. Put

$$
   Q_h=2h(G-p),\quad Q_h'=2h(G'-p),\quad
   C(h,a,b,s)=\Pr(Q_h>q_h(a),Q_h'>q_h(b)),
$$

where $q_h$ denotes the upper marginal quantile. Take the limiting normal pair at $h=0$. At $h=h_d=(2d)^{-1/2}$ these are the standardized squared Gaussian radii for coordinate correlation of absolute value $\sqrt s$, and at $-h_d$ both are reflected. Thus $C(h_d)$ is the exterior probability and $C(-h_d)$ the interior probability, at fixed volumes.

For real frequencies $u,v$ the log characteristic function is

$$
 D=1-2ih(u+v)-4(1-s)h^2uv,\qquad
 K=\frac{-ih(u+v)-\frac12\log D}{2h^2},
$$

with the logarithm continued from zero. Use the real roots $\alpha,\beta$ of the quadratic with sum $u+v$ and product $(1-s)uv$. Reality follows from $(1-s)(u-v)^2+s(u+v)^2\ge0$. Set $P_j=\alpha^j+\beta^j$. Then

$$
 \begin{aligned}
 K&=-P_2/2-\tfrac{2i}{3}hP_3+h^2P_4+O_{u,v}(h^3),\\
 |D|^2&=(1+4h^2\alpha^2)(1+4h^2\beta^2)
         \ge1+4h^2(1-s_0)(u^2+v^2).
 \end{aligned}
$$

For $|h|\le h_0$ the modulus $|D|^{-1/(4h^2)}$ of the characteristic function is bounded by

$$
           (1+4h_0^2(1-s_0)(u^2+v^2))^{-1/(8h_0^2)}
$$

by monotonicity of $\log(1+x)/x$. Taylor's integral remainder in $h$ after the linear term in $\log D$ cancels $h^{-2}$ in $K$. Its fixed finite derivatives in $h,s,u,v$ have polynomial bounds, since the integrand is rational with denominators powers of $D$ at intermediate scales, where $|D|\ge1$. Thus for any prescribed finite number of derivatives and polynomial weights one can choose $h_0$ small enough for integrability. Fourier inversion and integration by parts in frequency give uniform spatial decay to any prescribed finite order for the required density derivatives. This justifies integrated Taylor expansions and their differentiated forms, including right derivatives at $s=0$. The same proof works for either marginal. On compact volume intervals inside $(0,1)$ the limiting density is bounded away from zero near the quantiles, so the implicit function theorem gives the corresponding quantile derivatives.

## The first coefficient

At zero scale the $h$ derivative of the joint density is

$$
 -\tfrac23(\partial_x^3+\partial_y^3+
               3s\partial_x^2\partial_y+3s\partial_x\partial_y^2)g_s .
$$

The marginal derivative is $-2\varphi'''/3$, so differentiating the upper quantile relation gives $\partial_h q_h(a)|_0=2(x^2-1)/3$. After removing a factor $2/3$, the pure $x$ term in the joint probability, including the moving threshold, is

$$
 \int_y^\infty[\partial_{xx}g_s(x,v)-(x^2-1)g_s(x,v)]\,dv
                     =-sxg_s(x,y)+s\partial_xg_s(x,y).
$$

Use $\partial_x g_s=-xg_s-s\partial_y g_s$ twice. Add the exchanged term and the mixed contribution $-3s(\partial_x+\partial_y)g_s$ to get

$$
       \partial_h C(0,a,b,s)=\tfrac23s\frac{1-s}{1+s}(x+y)g_s(x,y) .
$$

## Size of the orientation difference

For $s=\rho^2\in(0,s_0]$, $s_0<1$, and $a,b\in[\varepsilon,1-\varepsilon]$, $0<\varepsilon<1/2$, let $C_{d,\pm}$ denote the same-direction pair probabilities above, using the exterior for $+$ and the interior for $-$. Uniformly as $d\to\infty$,

$$
 C_{d,+}-C_{d,-}
  =\frac{4h_d}{3}s\frac{1-s}{1+s}(x+y)g_s(x,y)
        +O_{\varepsilon,s_0}(s h_d^3|1-a-b|).
$$

For every $d\ge1$ there are matching upper and lower bounds

$$
      |C_{d,+}-C_{d,-}|\asymp_{\varepsilon,s_0}
            s\,|1-a-b|/\sqrt d .
$$

For the expansion, subtract $2h\partial_h C(0,a,b,s)$ from $C(h)-C(-h)$. Taylor's theorem gives $O(h^3)$ also after one derivative each in $s,b$. The remainder vanishes at $s=0$ by independence and at $b=1-a$ by complementation and exchangeability, since then $x+y=0$. Integrate its mixed derivative from $0$ and $1-a$ to obtain both small factors. The bivariate normal density is bounded below on the compact ranges and $|x+y|\asymp_\varepsilon |1-a-b|$ by the normal quantile derivative. This proves the bounds for large $d$.

## Small correlation at bounded dimension

For fixed $d$ the quotient $(C_{d,+}-C_{d,-})/s$ extends smoothly to $s=0$ with the needed volume derivatives. In the radial kernel use its even series in $\rho$ near zero with the Gaussian bounds on compact correlation intervals. Write $p=d/2$ and let $u_\pm(a)$ be the upper and lower gamma quantiles for shape $p$ with density $f_p$. Set

$$
               T_\pm(a)=u_\pm(a) f_p(u_\pm(a))/\sqrt p .
$$

Expanding $K_0$ at zero gives first coefficient in $s$ equal to the product of the standardized squared radii $(r^2/2-p)/\sqrt p$ and $(t^2/2-p)/\sqrt p$. Integrating by parts gives the tail projections $T_+$ and $-T_-$. Thus $\partial_s C_{d,\pm}|_0=T_\pm(a)T_\pm(b)$.

Let $W=T_+' T_- -T_+ T_-'$. Differentiation gives $T_\pm'=\pm(u_\pm-p)/\sqrt p$, $T_\pm T_\pm''=-u_\pm/p$, and

$$
             pW'=-u_+ T_-/T_++u_- T_+/T_-<0\qquad(0<a<1/2).
$$

Indeed $T_\pm/\sqrt{u_\pm}$ is proportional to $j_\pm$ above. Moreover $W(0+)=0$ as $T_\pm\to0$, $T_-'$ stays bounded, $T_-=O(a)$ and $a u_+\to0$ by integrability of the gamma variable. Hence $R=T_+/T_-$ has strictly negative derivative through half volume and then throughout $(0,1)$ by $R(1-a)=1/R(a)$. The difference of the two products is

$$
              T_-(a)T_-(b)R(a)[R(b)-R(1-a)] .
$$

Dividing by $1-a-b$ gives a strictly positive continuous extension. By compactness the estimates therefore persist for small positive $s$, including across the line $a+b=1$ using the continuous volume derivative.

## The other boundary at bounded dimension

It remains to handle a compact positive time interval $\tau\in[\tau_0,T]$ away from zero, with $\rho=e^{-\tau}$. The upper bound follows from bounded volume derivatives and vanishing difference on the line. For the lower bound use the triangle $a,b\ge\varepsilon/2$, $a+b\le1$ and start at $\tau_0/2$. Write $D=C_{d,+}-C_{d,-}$. On the side $a\le b$ we have

$$
            D_\tau-j_+(a)^2 D_{aa}\ge c(1/2-a)
$$

for some $c>0$. Indeed $-C_{-,aa}$ is uniformly positive there, and $j_-^2-j_+^2$ has a simple zero at one half. To see simplicity, the median radius strictly exceeds the mode $m=\sqrt{d-1}$. This is immediate at $d=1$, and otherwise

$$
 \log\frac{c(m+z)}{c(m-z)}
            =(d-1)\log\frac{m+z}{m-z}-2mz>0\quad (0<z<m)
$$

by the power series, with extra mass to the right. The density derivative is negative at the median and the two quantiles move in opposite directions.

Choose a smooth cutoff $\zeta$ between zero and one, zero at $\varepsilon/2$ and one on $[\varepsilon,1]$. Set $P=(\tau-\tau_0/2)(1-a-b)\zeta(a)\zeta(b)$. For $a\le b$,

$$
               |P_\tau-j_+(a)^2 P_{aa}|\le C(1/2-a) .
$$

Indeed $1-a-b\le2(1/2-a)$ and the spatial derivative terms without this factor occur only at $a\le\varepsilon$. Interchange the variables when $b<a$. The same minimum argument as in the heat comparison gives $D-\delta P\ge0$ for small $\delta>0$ since $P$ vanishes on the spatial and initial boundaries. Restrict to the original volumes and times, then use complements on the other side. This completes the proof for the remaining dimensions. The bounded-dimension argument is uniform also on compact real $d$ intervals in $[1,\infty)$ by continuity of the series, density, quantiles and their derivatives on the indicated compact ranges.

## Compact operators on a common probability interval

Use lower marginal quantile coordinates $U,V$ of the two radii, so the marginals are uniform on $(0,1)$. Write $f(U)=1_A(X)$ and $g(V)=\mathbb E[1_B(Y)\mid V]$. This replacement preserves $J$ as explained above. Each symmetric difference becomes exactly the $L^1$ distance from the corresponding interval indicator, since that indicator is constant at each radius. Allow both functions to range over $[0,1]$. Denote the conditional operator in these coordinates by $P_{d,s}$, and the projection onto constants by $\Pi_0$. The polynomial argument above gives

$$
 H_{d,s}=\frac{P_{d,s}-\Pi_0}{s}
     =\sum_{j\ge1}s^{j-1} e_{d,j}\otimes e_{d,j},
       \qquad \frac{J-ab}{s}=\langle f,H_{d,s}g\rangle ,
$$

where $e_{d,j}$ is the degree $j$ orthonormal polynomial with positive leading coefficient for the standardized squared radius, evaluated at its quantile. At $s=0$ keep just $j=1$. Include $d=\infty$ by taking standard normal quantiles and orthonormal Hermite polynomials. This is the analogous centered operator for a bivariate standard normal with correlation $s$, by conditional Gaussian polynomial moments.

The operators are positive semidefinite and compact, and the family is compact in operator norm. Indeed standardization of the gamma transform gives convergence of every fixed moment to its normal counterpart as $d\to\infty$, by expansion of the moment generating function near zero. The quantiles converge pointwise by distributional convergence and strict increase of the limiting distribution function. Higher moment bounds give $L^2$ convergence of every fixed power by uniform integrability. Gram-Schmidt yields convergence of each $e_{d,j}$. The operator norm after removing the first $m$ summands is at most $s_0^m$, proving continuity on the compactified parameter set.

For $|q|\le1$ and $\|q\|_1\le m$ it follows that $\langle q,H_{d,s}q\rangle=o(m)$ uniformly as $m\downarrow0$. Indeed $q/\sqrt m$ is bounded in $L^2$ with vanishing $L^1$ norm, hence tends weakly to zero by density of bounded tests. Pass to an operator-norm convergent subsequence and use compactness of its limit.

## Control near the two endpoints of the events

On any $I=[\alpha,1-\alpha]$ inside $(0,1)$ the kernels of $H_{d,s}$ are uniformly bounded and equicontinuous on $I^2$. The kernel of $P_{d,s}$ is the joint density divided by the product of its marginals at the two quantiles. The Fourier estimates above give local uniform convergence with one $s$ derivative to the normal limit, with marginal densities separated from zero. For fixed finite dimension the radial series in $\rho$ is even and analytic. Subtracting the constant kernel at zero and dividing by $s$ therefore preserves the assertion, by integrating the $s$ derivative.

Write $e_+(b)=1_{\{u>1-b\}}$, $e_-(b)=1_{\{u<b\}}$. The function $H_{d,s}e_\sigma(b)$ is monotone in the same direction as the indicator. Its absolute derivative on $I$ is bounded above and bounded away from zero uniformly for $b$ in the stated volume range. To see this for finite $d,s>0$, use $\rho=\sqrt s$, let $r$ be the radius at $u$ and $R$ the radius of the endpoint at quantile $v$. The absolute derivative from the heat calculation is

$$
        \frac{c(R)}{c(r)} K_0(r,R)\frac{w_d(\rho rR/(1-s))}{\rho},
        \qquad w_d=M_1/M_0 .
$$

The ratios $r/\sqrt d,R/\sqrt d$ are bounded above and below by positive constants by convergence to one on compact quantile ranges. The radius density is the standardized density times $r\sqrt{2/d}$, so the density ratio has the same bounds. The kernel $K_0$ is uniformly positive and bounded there by convergence and positivity. The calculation with $\eta=zw_d'/w_d$ above gives $z(1/w_d-w_d)\le d$, while the power series gives $M_1(z)\le(z/d)M_0(z)$. Consequently

$$
          \frac{2z}{\sqrt{d^2+4z^2}+d}\le w_d(z)\le z/d ,
$$

which controls the last ratio even at small $\rho$. At $s=0$ take the limit, or use the nonzero projection on the standardized variable. For $d=\infty$ differentiate the ordinary conditional normal probability. The formula becomes the normal density ratio times the normal probability kernel, with final factor one.

## Additional arguments and certificates

### [A317](../../articles/PC-ESP-01-A317/paper.md)

### Continuous time

For a centered continuous Gaussian Ornstein-Uhlenbeck process with $\mathbb E[X_t X_u^\top]=e^{-|t-u|}I_d$, let $A$ be closed and radial of mass $0<a\le1/2$. For every finite $L>0$,

$$
 \Pr(X_t\in A\text{ for every }0\le t\le L)
       \le \Pr(X_t\in\overline{E_+(a)}\text{ for every }0\le t\le L).
$$

Apply the tree theorem to successive dyadic subdivisions of the time interval, since consecutive masses sum to at most one. The grids are nested, the paths continuous and both comparison sets closed, so continuity of probabilities from above gives the assertion. The finite-grid equality classification alone does not give continuous-time uniqueness.

## Attribution within the study

**A317 and A319.** A319 uses radial rearrangement and componentwise uniqueness. The continuous-time consequence in A317 is an inequality with no classification of equality.

## Related material

These articles in the same volume share arguments or background with this study.

- [A308 · Extremal radial pairs for Gaussian and bivariate gamma laws](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A308/paper.md)
- [A310 · Dimension dependence of orientation differences and bivariate quantile asymptotics](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A310/paper.md)
- [A318 · Sharp orientation gaps and products of adjacent edge weights on Gaussian trees](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A318/paper.md)
- [A321 · Finite optimal dimension on Gaussian trees and weak correlation on three vertices](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A321/paper.md)
