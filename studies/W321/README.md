# Edge orientation estimates and optimal dimension on Gaussian trees

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W321 · First edition

The graph of positive edges determines the matching obstruction. A three-vertex chain with two positive edges has an explicit coefficient that can also be checked by a mixture calculation.

## Scope of the combined argument

In a matching no two positive edges meet. For the chain, comparison at selected even ranks gives an improvement over the limit. It does not identify a particular tested rank as the unique optimizer.

## Articles and computations

The notation and programs in the main text follow A321. Each article below links to its complete argument, sources and reproduction instructions.

- [A321 · Finite optimal dimension on Gaussian trees and weak correlation on three vertices](../../articles/PC-ESP-01-A321/README.md) · [Full text](../../articles/PC-ESP-01-A321/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A321/code/README.md)
- [A318 · Sharp orientation gaps and products of adjacent edge weights on Gaussian trees](../../articles/PC-ESP-01-A318/README.md) · [Full text](../../articles/PC-ESP-01-A318/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A318/code/README.md)
- [A320 · Edgewise asymptotics of orientation gaps and the leading term on a three-vertex chain](../../articles/PC-ESP-01-A320/README.md) · [Full text](../../articles/PC-ESP-01-A320/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A320/code/README.md)

## Main text

We characterize finite attainment of the optimal radial intersection probability on a Gaussian tree. Near nonattainment we determine the maximizing dimension to bounded absolute error in terms of two derivatives. At half masses a weak-correlation formula gives explicit constants and ordered adjacent switches.

[Heilman, Conjecture 2](https://arxiv.org/pdf/1511.00382#page=4) asks for a minimum with the first event symmetric. The second event must also be symmetric when the correlation is negative. [Neeman, Theorem 1.4](https://arxiv.org/pdf/1307.8082#page=2) gives a parallel half-space upper bound for several unrestricted events with nonnegative correlations. Here the comparison events are radial, and the dependence has a tree structure.

The classification and growth law are stated first. The tree comparisons of [companion note PC-ESP-01-A317](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A317/paper.md), [companion note PC-ESP-01-A318](../../articles/PC-ESP-01-A318/paper.md) and [companion note PC-ESP-01-A320](../../articles/PC-ESP-01-A320/paper.md) are included before the main proof. The supporting pair arguments of [companion note PC-ESP-01-A313](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A313/paper.md) and [companion note PC-ESP-01-A314](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A314/paper.md) follow the chain calculation.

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

## Finite attainment on a tree

Let $C_d$ be the largest probability under the radial restriction, with one arbitrary event allowed per independent component, and let $G$ be the probability of simultaneous upper rays of the given masses on the scalar standard normal tree with edge correlations $s_e$. Besides the nonnegative quantities $b_e=1-a_u-a_v$ write

$$
           S=\sum_e s_e,\qquad
           W=\sum_e s_e b_e+\sum_{e\sim f}s_e s_f,
$$

summing over unordered adjacent distinct edges. Then $C_d\to G$ and the classification is as follows.

- If $S=0$, independence gives the same probability in every dimension.
- If $S>0$ and $W=0$, every finite rank has $C_d<G$. The supremum is never attained. These are exactly the nonempty matchings of positive edges with complementary endpoint masses, allowing independent edges elsewhere.
- If $W>0$, every sufficiently large $d$ has $C_d>G$ and the sequence is eventually strictly decreasing. Its supremum is attained in finite dimension.

Thus any tree of at least three vertices with all correlations nonzero has a finite maximizing dimension, including when all adjacent volumes are complementary.

## A uniform law of growth

Fix the tree, $0<\varepsilon<1/2$, $0<s_0<1$ and assume $a_v\in[\varepsilon,1-\varepsilon]$, $s_e\le s_0$ and $S>0$. Write $h_d=1/\sqrt{2d}$, $\delta=W/S$ and use $C(h)$ for the smooth upper-tail integral near zero constructed below, so that $C(h_d)=C_d$ for large $d$. Set

$$
         P(h)=(C(h)-G)/S,\qquad A=P'(0),\qquad B=-P''(0)/2 .
$$

As $\delta\downarrow0$ through positive values, uniformly including paths on which $S\to0$, we have $A\asymp\delta$, $B\asymp1$. Every maximizing dimension $d_*$ satisfies

$$
 \begin{aligned}
 h_{d_*}&=A/(2B)+O(\delta^3),\qquad
 d_*=2B^2/A^2+O(1),\\
 \max_d C_d-G&=S\left(A^2/(4B)+O(\delta^4)\right).
 \end{aligned}
$$

Both coefficients here are at the actual parameters. Replacing them by leading approximations alone need not preserve bounded error in dimension.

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

## An edge integral for the leading term

Let $h=(2d)^{-1/2}$ and $x_v=\Phi^{-1}(1-a_v)$ for the standard normal distribution function $\Phi$. On the scalar limiting Gaussian tree with edge correlations $s_e$, cut $e=uv$ and let $F_{u|e}(x)$ be the conditional probability of all events on the $u$ side exceeding their thresholds given the value $x$ at $u$. Include the endpoint event using its right-continuous representative. This is increasing with Stieltjes measure supported on $[x_u,\infty)$. Define $F_{v|e}$ similarly and write $g_s$ for the standard bivariate normal density with correlation $s$. Then

$$
 \begin{aligned}
 J_+-J_-={}&\frac{4h}3\sum_{e=uv}
       \frac{s_e(1-s_e)}{1+s_e}
       \int (x+y)g_{s_e}(x,y)\,dF_{u|e}(x)\,dF_{v|e}(y)\\
      &+O_{T,\varepsilon,s_0}(h^3 W(s)).
 \end{aligned}
$$

Each integral is nonnegative since $x_u+x_v\ge0$. The two-sided gap estimate gives a uniform relative error $O(1/d)$ when $W>0$. At $W=0$ there is exact equality.

To prove the expansion let $p_h$ be the density in the smooth integral above and $p_{e,h},p_{v,h}$ its edge and vertex marginals. At the actual scales $h_d$ and their negatives, the tree law gives on the interior of its support

$$
                p_h=\prod_e p_{e,h}\prod_v p_{v,h}^{1-\deg(v)} .
$$

Every fixed point is interior at all sufficiently small such scales. Differentiation at zero is valid by taking difference quotients on this sequence, using the smooth extension on each side. At zero the ordinary Gaussian tree has the same factorization and strictly positive density.

The velocity of an upper quantile with limiting value $x$ is $k(x)=2(x^2-1)/3$ by the marginal calculation below. For each of these densities define

$$
             \dot p^{\,c}=\partial_h p_h|_0+
                            \sum_j\partial_j(k(x_j)p_0) .
$$

Integrating this expression over fixed upper rectangles gives the derivative with moving thresholds, since the divergences contribute the negative lower-face terms. For one vertex $\dot p^{\,c}=0$, as its integral on every ray vanishes. Differentiate the log factorization in $h$ and in space. Each $k'$ term has total weight $\deg(v)+1-\deg(v)=1$, so

$$
               \dot p^{\,c}=p_0\sum_e\frac{\dot p_e^{\,c}}{p_{e,0}} .
$$

By the first coefficient in the two-radius expansion, the integral of $\dot p_e^{\,c}$ on $(x,\infty)\times(y,\infty)$ is

$$
             \tfrac23\frac{s_e(1-s_e)}{1+s_e}(x+y)g_{s_e}(x,y).
$$

Condition on each edge in the preceding sum. The integral becomes that of $\dot p_e^{\,c}$ against $F_{u|e}F_{v|e}$. Write both functions as integrals of rays against their Stieltjes measures. Fubini applies since the derivative is polynomial times a Gaussian density. This yields the claimed edge contributions, doubled because the gap compares opposite scales.

## Retaining all small factors in the remainder

Taylor expansion of the smooth integral, subtracting the reflected value and twice the linear term, gives a remainder $O(h^3)$ with every mixed derivative using each edge variable at most once. Use the subset differences above on the remainder. For subsets containing adjacent edges, integration gives $O(h^3\prod_{e\in F}s_e)$. For a matching and each of its subsets, the probability factors into edge probabilities and isolated masses. Telescope the difference of the two products. Each changed factor is an odd difference $h c_e+O(h^3s_e b_e)$ with $|c_e|\le C s_e b_e$ by the two-radius expansion. Take the odd part of this telescoping identity by antisymmetrizing in $h$. Only the even part of the remaining product multiplies each odd difference, and it equals its value at zero plus $O(h^2)$. Thus the error for that matching is $O(h^3\sum_{e\in F}s_e b_e)$. The sum over the finitely many subsets gives the stated remainder, also when edge strengths vanish at unequal rates.

## Three half-mass vertices

For a chain of length two with squared correlations $r,t$ all thresholds are zero. Cutting the first edge gives a unit atom at zero on its leaf side and the function $1_{\{y\ge0\}}\Phi(\alpha y)$ on the other, where $\alpha=t/\sqrt{1-t^2}$. Its jump term contributes zero since $x+y=0$ at the two atoms. With $\varphi=\Phi'$ the first integral is

$$
 \int_0^\infty y g_r(0,y)\alpha\varphi(\alpha y)\,dy
     =\frac{t\sqrt{(1-r^2)(1-t^2)}}{(2\pi)^{3/2}(1-r^2t^2)} .
$$

Exchange $r,t$ for the second edge. Adding gives

$$
 J_+-J_-=
 \frac{8h}{3(2\pi)^{3/2}}\,\frac{rt}{1+rt}
        \sqrt{\frac{(1-r)(1-t)}{(1+r)(1+t)}}+O(h^3rt).
$$

At fixed dimension there is a separate check. Put $p=d/2$ and let $m,f_p$ be the median and density of the unit-rate gamma law of shape $p$. Let $A=m f_p(m)/\sqrt p$ and $z(x)=(x-p)/\sqrt p$. The first kernel coefficient in each edge strength is the product of the standardized variables, and the upper and lower projections are $A,-A$. The mixed derivative of the gap at zero strengths is thus

$$
 A^2\left(\int_m^\infty z^2 f_p-\int_0^m z^2 f_p\right)
                       =2A^3\frac{m-p+1}{\sqrt p}.
$$

Use $(xf_p)'=(p-x)f_p$ to integrate by parts. At $d=2$ this is $(\log2)^4/4$. As $d\to\infty$, $m=p-1/3+o(1)$ by the quantile expansion at zero, and $A\to1/\sqrt{2\pi}$ by Stirling, giving the same weak-edge coefficient.

## Proof of the classification and growth law

The tree rearrangement gives $C_d=J_+$, and the smooth integral gives $C(h_d)=J_+$, $C(-h_d)=J_-$, $C(0)=G$ near zero. Thus

$$
        C'(0)=\lim_{d\to\infty}\frac{J_+-J_-}{2h_d}\asymp W .
$$

This uses the gap bound above. For $W>0$ the smooth integral increases strictly on a small interval to the right of zero, giving eventual strict decrease in dimension from above $G$. A finite rank beats the limit and all but finitely many other ranks, in the sense that only a finite list can improve on that rank. For $S>0$, $W=0$ the score factors into complementary edge scores and isolated masses. The complementary-volume comparison proved below shows that each of the nontrivial factors is strictly below its normal limit for every finite $d$, proving the remaining strict case.

For uniformity set $s_e=S\theta_e$ with $\theta$ in the closed probability simplex. Include $S=0$ in this compact parameter space with $S\theta_e\le s_0$. When all edges are zero the smooth integral is the product of masses even at intermediate real scales, by factorization of the characteristic function and the marginal quantile definition. Integrating the directional derivative in $S$ from zero thus extends $P$ and its required scale derivatives continuously. Extend each fixed-dimensional difference $(C_d-G)/S$ similarly. We have

$$
          \delta=\sum_e\theta_e b_e+S\sum_{e\sim f}\theta_e\theta_f .
$$

At every point with $\delta=0$, $B>0$ and the extended fixed-dimensional difference is strictly negative for every finite $d$. For $S>0$, use the matching argument and the strictly negative quadratic coefficient on complementary edges proved below. First coefficients vanish, and the other factors are positive. The coefficients of the product may be computed along the actual scales tending to zero. For $S=0$, every edge with $\theta_e>0$ has complementary masses. The extended difference is the sum of the individual edge derivative differences at independence times $\theta_e$ and the product of all remaining vertex masses. Each is strictly negative by the normalized complementary pair comparison below. The same calculation for the quadratic coefficient uses the complementary coefficient divided by the edge strength and extended to strength zero, which is strictly negative as well.

Compactness now bounds $B$ above and away from zero near $\delta=0$, and $A\asymp\delta$ follows from $C'(0)\asymp W$. Any finite list of dimensions has uniformly negative extended differences near $\delta=0$ while positive $\delta$ admits a positive excess. Thus maximizing ranks escape every finite list uniformly. The edge expansion gives

$$
          P(h_d)-P(-h_d)=2Ah_d+O(\delta h_d^3).
$$

Taylor expansion on that sequence at each fixed parameter yields $|P'''(0)|\le C\delta$. Uniform fourth derivative bounds therefore give

$$
 \begin{aligned}
 P(h)&=Ah-Bh^2+O(\delta h^3+h^4),\\
 P'(h)&=A-2Bh+O(\delta h^2+h^3).
 \end{aligned}
$$

On a common small interval $P''$ is strictly negative and the continuous maximum is at $A/(2B)+O(\delta^3)$. Strict concavity leaves only the two bracketing grid points or the maximizer itself if on the grid. Since $h_d-h_{d+1}\asymp h_d^3$, the same estimate holds at any discrete maximum. Substitution proves the growth and excess formulas.

## All masses one half

Let $s_e=\lambda c_e$ for fixed nonnegative $c_e$, and put $m=|V|$, $U=\sum_e c_e$ and $V_2=\sum_{e\sim f}c_ec_f>0$. Then $\delta=\lambda V_2/U$. As $\lambda\downarrow0$,

$$
        \lambda^2 d_*\longrightarrow
                \frac{25\pi}{36}\frac{U^2}{V_2^2},\qquad
        \max_d C_d-G\sim
                \frac{2^{3-m}}{5\pi^2}\frac{V_2^2}{U}\lambda^3 .
$$

To verify the constants, $C'(0)$ is smooth in the strengths, and vanishes whenever the active edges are a matching because each pair ties. Thus its first possible nonzero terms at independence use two adjacent edges. Their coefficient is given by the three-vertex formula above divided by $2h$ at zero scale, with a factor $2^{3-m}$ for isolated vertices. For $B$ each single edge at zero strength contributes $5/(9\pi)$ from the complementary coefficient at $z=0$ after normalization by its strength, times $2^{2-m}$. Hence

$$
       A=\frac{4\,2^{3-m}}{3(2\pi)^{3/2}}\frac{V_2}{U}\lambda+O(\lambda^2),
       \qquad B=2^{2-m}\frac5{9\pi}+O(\lambda).
$$

The growth formulas give both limits. For a chain of three vertices with equal squared correlations $\lambda$, the constants are $25\pi/9$ and $1/(10\pi^2)$ respectively. In terms of the absolute original correlation $r$ the maximizing dimension is asymptotic to $25\pi/(9r^4)$.

For sufficiently large $d$ write $\bar h_d=(h_d+h_{d+1})/2$. The divided difference of $P$ from $h_{d+1}$ to $h_d$ increases strictly in $\lambda$ on a common small rectangle because $\partial_\lambda\partial_h P(0,0)$ is the positive linear coefficient of $A$. It is negative at zero strength and positive at a fixed small positive strength for all sufficiently large $d$. Its unique small positive root satisfies

$$
                 \lambda_d=\frac{5\sqrt{2\pi}}6
                      \frac{U}{V_2}\bar h_d+O(\bar h_d^2).
$$

Indeed average the derivative expansion on that interval and solve the linear term with the uniform quadratic error. By strict concavity the divided differences increase in $d$, so $\lambda_{d+1}<\lambda_d$. Since small ranks are excluded, sufficiently weak positive strengths visit each successive rank as $\lambda$ decreases, with exactly two adjacent maximizers at a switch.

## Direct mixture computation for a chain

For positive $r,t$ and integer $p$, condition on the central squared radius divided by two, $X\sim\Gamma(p,1)$. Put $\alpha=r/(1-r)$, $\beta=t/(1-t)$ and $\lambda=1+\alpha+\beta$. Given $X$, take independent Poisson counts $K,L$ of means $\alpha X,\beta X$. The endpoint squared radii divided by two are independent given these latent variables and $X$, with laws $(1-r)\Gamma(p+K,1)$ and $(1-t)\Gamma(p+L,1)$ by the conditional mixture. Integrate out $X$ to find

$$
          \Pr(N=n)=\frac{(p)_n}{n!}\lambda^{-p}
                            ((\lambda-1)/\lambda)^n,\qquad N=K+L.
$$

Given $N=n$, $K$ is binomial with probability $\alpha/(\alpha+\beta)$. Given $K,L$ the middle variable is gamma with shape $p+N$ and rate $\lambda$ by multiplying the Poisson likelihood by the gamma density. Let $S(k,y)=2\Pr(\mathrm{Poisson}(y)<k)-1$, the mean sign of a unit-rate gamma variable of integer shape $k$ relative to $y$. Each unconditional median sign has mean zero. Expanding the products of the three indicators for both orientations therefore gives the gap

$$
           \tfrac14\mathbb E\big[
 S(p+K,m/(1-r))S(p+L,m/(1-t))S(p+N,\lambda m)\big].
$$

For numerical enclosures use integer endpoints with unit $10^{-36}$ and outward rounding. Normalize the negative binomial and Poisson weights at a mode and recurse to both sides. The forward ratios $(p+j)(\lambda-1)/((j+1)\lambda)$ and $y/(j+1)$ are nonincreasing, so after a ratio $u<1$ the right tail is at most the current weight times $u/(1-u)$. Use the first omitted weight times the remaining count on each side of the binomial mode. Bound omitted sign products by one in magnitude. The median is bracketed by bisection using Poisson sums. Integer square roots and Machin's formula with alternating-series bounds enclose the remaining constants.

## Direct test of finite-dimensional gains

For the three-vertex chain at half masses with both squared correlations $s$, write $G^{(2)}_q=1/4+\arcsin(q)/(2\pi)$ for the normal pair probability, obtained by integrating the derivative in correlation. Let $C^{(2)}_{d,q}$ be the corresponding radial pair probability with squared correlation $q$. By expanding the three median signs,

$$
 C_d-G=\tfrac12\big[(J_+-J_-)
          -2(G^{(2)}_s-C^{(2)}_{d,s})
          -(G^{(2)}_{s^2}-C^{(2)}_{d,s^2})\big].
$$

Indeed the scalar normal third sign moment vanishes by reflection, and the squared correlation of the original endpoint vectors is $s^2$. Run **node 160E-verify.cjs** in the code directory. This combines the chain mixture with the common-shape negative binomial mixture below for pairs. It encloses the arcsine by its positive series, bounding the tail by the last retained term since successive ratios are at most $s^2\le1/16$. The test dimensions are the nearest even integers to $25\pi/(9s^2)$. The program checks these choices directly without a search for the actual maximizers.

Let $L=C_d-G$ and $R=10\pi^2L/s^3$. The integers below give $l\le10^{15}L\le l+1$ and $m_0\le10^{10}R\le m_0+1$.

$$
 \begin{array}{r|r|rr}
 s&d&l&m_0\\ \hline
 1/4&140&87654639586&5536746346\\
 1/8&558&15659664308&7913200219\\
 1/16&2234&2238168416&9047997176\\
 1/32&8936&295467085&9555618180\\
 1/64&35744&37827389&9786919999
 \end{array}
$$

Each of the five tested dimensions beats the normal limit. The limiting constants and adjacent switches are analytic conclusions. **158B-mixture.cjs** supplies an additional test of the underlying pair arithmetic at complementary volumes.

## Two-radius results for the tree argument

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

## From the first coefficient to attainment

Here $C_d(a,b,s)$ is the optimal probability at masses $a,b$ and squared correlation $s$ for a radial first event and unrestricted second event. At $s=0$ every score is $ab$. Strict comparisons assume $0<s<1$. The optimizing direction and the first coefficient give, with $x=\Phi^{-1}(1-a)$, $y=\Phi^{-1}(1-b)$,

$$
       C_d=G_s(a,b)+\frac{2s(1-s)}{3(1+s)\sqrt{2d}}
                          |x+y| g_s(x,y)+O(d^{-1}) .
$$

Indeed for the interior use negative $h$. For $0<s<1$ and $a+b\ne1$ some finite score exceeds the limit. All sufficiently late scores are smaller, giving attainment. On the complementary line we need a strict finite-rank inequality. We first record a quantile estimate, using $a,b$ temporarily for distances on the positive ray.

## A normal comparison for the width

Let $G$ have the unit-rate gamma law of shape $p\in\{1/2\}\cup[1,\infty)$, and let $x_p$ be its median. Write $a<b$ for quantiles of $\sqrt G$ with equal left and right tails $u=\Phi(-z)$, $z>0$, for the standard normal distribution function $\Phi$ and density $\varphi$. Write $t=b-a$. We prove

$$
           0<\frac{dt}{dz}<\lambda^{-1/2},
 \qquad \lambda=
 \begin{cases}
  1,&p\ge1,\\
  2e^{-2x_{1/2}},&p=1/2 .
 \end{cases}
$$

Hence $t<z/\sqrt\lambda$. For $p=d/2$ this variable is the Gaussian radius divided by $\sqrt2$. The constant one is sharp uniformly over large shapes. Indeed the standardized gamma variable converges in distribution to the standard normal by its moment generating function, and the square root expansion at $p$ gives $t\to z$ at fixed $z$. The constant at shape one half is sharp even for that single shape, by the limit of the derivative at $z=0$.

## Median estimates and the endpoint coefficient

Write $d_p=p-x_p$. By the Chen-Rubin bounds and [Berg and Pedersen, p. 2 and Theorem 3.3 on p. 7](https://arxiv.org/pdf/math/0411282#page=2), together with their [strict convexity theorem](https://arxiv.org/pdf/math/0609442#page=1),

$$
             0<d_p<1/3,\qquad 0<d_p'<1,\qquad d_p''<0 .
$$

For the positivity of $x_p'$ one can also use strict convexity and increase of the median by independent gamma addition. We compare any $p<q$ in $\{1/2\}\cup[1,\infty)$. Define

$$
       e=\frac{d_q-d_p}{x_q-x_p},\qquad
       H_p=\sqrt{2\pi}\,x_p^{p-1/2}\exp(-x_p)/\Gamma(p).
$$

We show $d_p>27/100$, $e<2/25$, $pe<3/20$ and $H_p>H_q$.

First $x_{1/2}<23/100$. At $b=23/100$ the distribution function is bounded below by

$$
       \frac{2\sqrt b}{\sqrt\pi}(1-b/3+b^2/10-b^3/42)>1/2
$$

using the cubic exponential lower bound and $\pi<22/7$. Also $0.693<x_1=\log2<0.7$ by the series $2\sum_{j\ge0}3^{-2j-1}/(2j+1)$. The largest relevant secant slope of $d$ is bounded by its slope from $1/2$ to one. Indeed for $p\ge1$ use the left secant ending at one and concavity, and for $p=1/2$ use $q\ge1$. That slope is less than $0.037/0.5$, so $e<37/463<2/25$. For $p\ge1$,

$$
 p d_p'\le\frac{p}{p-1/2}(d_p-d_{1/2})<2(d_p-27/100).
$$

Thus $pe\le p(1+e)d_p'<(27/25)2(1/3-27/100)<3/20$. At $p=1/2$ the bound follows directly.

The same elementary bounds give $H_{1/2}^2=2\exp(-2x_{1/2})>\pi\log(2)/2=H_1^2$. For continuous $p\ge1$, write $x=x_p$, $d=d_p$, $\psi=\Gamma'/\Gamma$. We use

$$
 \log p-\psi(p)-\frac1{2p}
 =\int_0^\infty e^{-pt}
       \left(\frac1{1-e^{-t}}-\frac1t-\frac12\right)dt<\frac1{12p^2}.
$$

Differentiate both sides of the identity using $\psi'(p)=\sum_{j\ge0}(p+j)^{-2}$ and use the common limit zero at infinity, by log convexity of $\Gamma$ and its unit-step recurrence. The integrand bracket is below $t/12$ since $\coth v<1/v+v/3$ for $v=t/2>0$, obtained by comparing series after multiplying by $v\sinh v$. Consequently

$$
 \begin{aligned}
 x(\log H_p)'&=x[\log(1-d/p)+\log p-\psi(p)]+(d-1/2)(1-d_p')\\
 &<\frac1p[1/12-d(1-d)/2+(1/2-d)p d_p'] .
 \end{aligned}
$$

Here expanding the logarithm gives $x\log(1-d/p)\le-d+d^2/(2p)+d^3/[6p(p-d)]$, and the last term is below $d/(12p^2)$ since $2pd^2<p-d$. The bracket is negative as

$$
 \frac{d(1-d)}2-\frac1{12}-2(1/2-d)(d-27/100)
 =\tfrac32d^2-\tfrac{26}{25}d+\tfrac{14}{75}>0
$$

by its negative discriminant. This proves the endpoint comparisons. In particular $H_p\downarrow1$ along these shapes by Stirling and boundedness of $d_p$.

## The harmonic mean of the endpoint densities

Let $M=p-1/2$, $f(r)=2r^{2M}e^{-r^2}/\Gamma(p)$, $A=f(a)$ and $B=f(b)$. Put

$$
 \begin{aligned}
 H&=\frac{2AB}{A+B},\qquad \alpha=\frac{B}{A+B},\quad
 \beta=\frac{A}{A+B},\quad \delta=\beta-\alpha,\\
 S&=a+b,\qquad v=(b-a)/S .
 \end{aligned}
$$

We have $A>B$ and $bB>aA$. For the first inequality, $AA_{uu}=-2(1+M/a^2)$ and similarly for $B$. For $M>0$ a nonpositive interior minimum of $A-B$ would have negative second derivative, whereas the difference vanishes at both endpoints of $0<u<1/2$. For $M=0$ use the decreasing density. For the second, write $L=aA$, $R=bB$. Direct differentiation gives $L L_{uu}=-4a^2$, $R R_{uu}=-4b^2$. Both tend to zero at $u=0$ and agree at half, and a nonpositive interior minimum of $R-L$ is impossible by the same argument.

Consequently $0<\delta<v<1$. Since $a_u=1/A,b_u=-1/B$,

$$
 \begin{aligned}
 t_z&=2\varphi(z)/H,\qquad a_t=-\alpha,\quad b_t=\beta,\\
 S_t&=\delta,\qquad (ab)_t=S(\delta-v)/2<0 .
 \end{aligned}
$$

In particular $S>2\sqrt{x_p}$ and $ab<x_p$. For $l_x=1+M/x^2$, $g_x=x-M/x$, define

$$
      Z=\alpha g_a+\beta g_b,\qquad w=1-\delta^2,\qquad q=M/(ab).
$$

Since $A_u=-2g_a$, $B_u=2g_b$, differentiating the harmonic mean gives

$$
 \begin{aligned}
 H_{uu}/H&=\alpha A_{uu}/A+\beta B_{uu}/B
            -2\alpha\beta(A_u/A-B_u/B)^2,\\
 F=-HH_{uu}/4&=2(\alpha^3 l_a+\beta^3 l_b)+2wZ^2 .
 \end{aligned}
$$

Also $\delta=\tanh((\log A-\log B)/2)$, hence

$$
 \begin{aligned}
 \delta_t&=w Z,\qquad
 Z=\frac S2[1-q+(1+q)\delta v],\\
 Z_t&=\beta^2 l_b-\alpha^2 l_a+wZt(1+q)/2 .
 \end{aligned}
$$

## A crossing argument and the sharp one-dimensional constant

Write $J=2\sqrt\lambda\,\varphi(\Phi^{-1}(1-u))$, so $JJ_{uu}=-4\lambda$. At $u=1/2$ both first derivatives vanish, and $H/J=H_p/\sqrt\lambda$ by the median calculation. Thus $H>J$ there if $p\ge1$ and equality holds for $p=1/2$. We will prove

$$
                t>0,\quad F\le\lambda\quad\Longrightarrow\quad F_t>0 .
$$

This forces the sublevel region, if nonempty away from zero, to be an initial interval in $t$. On it $H_{uu}-J_{uu}>0$ as long as $H>J$. Going left from half volume, a positive difference therefore cannot decrease. In the equality case $F(0)=1/2+2x_{1/2}<0.96<\lambda$ since $x_{1/2}<23/100$ and $2e^{-2x_{1/2}}>2(1-46/100)$. The second derivative difference is already positive at the center, initiating the strict comparison. On the remaining interval $F>\lambda$ a nonpositive interior minimum of $H-J$ would have negative second derivative. At zero volume both limits are zero. This proves $H>J$ for $0<u<1/2$, hence the width estimate, with equality in the limiting derivative at half volume when $p=1/2$.

For this latter shape $M=q=0$ gives

$$
  F=(1+3\delta^2)/2+2(1-\delta^2)Z^2,\qquad
  Z>0,\quad Z_t=\delta+wZt/2>0,\quad\delta_t>0 .
$$

If $Z^2\ge3/4$ then $F\ge2>\lambda$. Otherwise both partial derivatives in $\delta,Z$ are strictly positive for $t>0$, proving the implication.

## Reducing the remaining shapes to polynomial signs

For every real $p\ge1$ we have $p-x_p\ge1-\log2>3/10$ by the median estimates. Thus $q>M/x_p>7/10$. Applying the arithmetic-geometric mean inequality to the two terms involving $M$ in $F$ gives

$$
            F\ge (1+3\delta^2)/2+q(1-\delta^2)^{3/2}/2 .
$$

At $q\ge1$ use $(1-x)^{3/2}\ge1-3x/2$ with the coefficient one in place of $q$ to obtain $F>1$ for $t>0$. Consequently $F\le1$ implies

$$
         7/10<q<1,\qquad
         \delta^2\le\frac{1-q}{3-3q/2}\le\frac2{13}<4/25 .
$$

Write $r=\delta/v$, $T=v^2$, $P=SZ$, $U=(1-T)P$. Here $r,T\in(0,1)$ and $P>0$. The density ratio gives

$$
 \begin{aligned}
  \frac{\operatorname{arctanh}\delta}{v}
    &=\frac{S^2}2\left[1-q(1-T)\frac{\operatorname{arctanh}v}{v}\right],\\
  P&=\frac{S^2}2[1-q+(1+q)rT] .
 \end{aligned}
$$

The series gives $2T/3\le1-(1-T)\operatorname{arctanh}(v)/v\le T$. When $r\le1/5$, $(1+q)r\le2q/3$, so $U\le P\le r/(1-\delta^2)<1/4$. When $r\ge11/20$, $(1+q)r\ge q$, hence $P\ge\operatorname{arctanh}(\delta)/v\ge r$, or $U\ge V=r(1-T)$.

Differentiation gives

$$
 \begin{aligned}
 F_t={}&7wZ(\beta^2 l_b-\alpha^2 l_a)
           +4M(\alpha^4/a^3-\beta^4/b^3)\\
        &+2w^2Z^2t(1+q)-4\delta w Z^3 .
 \end{aligned}
$$

With $w=1-r^2T$ this reduces to $S(1-T)^2 F_t/v=A_2 U^2+B_2 U+C_2$ where

$$
 \begin{aligned}
 A_2={}&2w[(1+q)(1-2r^2T)-r(1-q)],\\
 B_2={}&7w[r(1-T)-q(1-r)(1-rT)],\\
 C_2={}&q[3-4r+T(1-12r+18r^2-4r^3)\\
       &\qquad+T^2r^2(6-12r+3r^2)+T^3r^4].
 \end{aligned}
$$

Clearly $A_2>0$ on $0\le r,T\le1$, $7/10\le q\le1$, $r^2T\le4/25$. The following strict positivity checks on that domain suffice.

$$
 \begin{array}{c|l}
   r &\text{polynomials positive on the indicated region}\\ \hline
   {[0,1/5]} & C_2,\quad 4C_2+B_2\\
   {[1/5,11/20]} &4A_2C_2-B_2^2\\
   {[11/20,1]} &2A_2V+B_2,\quad A_2V^2+B_2V+C_2
 \end{array}
$$

In the first region the linear part is positive on $[0,1/4]$, in the second the quadratic has no real roots, and in the last it is positive and increasing for $U\ge V$. This gives the required sign of $F_t$.

## Two exact verifications

In the code directory run **node 158-identities.cjs** to expand the identities for $Z$, its derivative and the reduction of $F_t$. Next run **node 158-verify.cjs**. On each interval $[a/d,b/d]$ substitute $(a+bX)/(d(1+X))$ and clear positive denominators. Nonnegative coefficients with positive coefficients at every corner imply strict positivity on the closed box by homogenizing in each variable. Subdivide cyclically until each test succeeds or $25r^2T-4>0$ excludes the whole box. The tree has 54 leaves including 25 exclusions, with maximum depth 11.

As a separate check run **python -B width-cross.py**. This reconstructs $C_2$ as $q$ times the odd part of $(1-rv)^4(1+v)^3$ divided by $v$. Each test has degrees at most $(8,5,2)$ in $(r,T,q)$ from the formulas above. Exact evaluation on a tensor grid with $(9,6,3)$ nodes and rational inversion of the Bernstein basis matrices therefore reconstruct all coefficients. Their signs are checked after midpoint subdivision in the order $T,r,q$ using scaled de Casteljau interpolation. Strictly positive coefficients suffice by the partition of unity. The three regions require respectively 1, 30 and 14 leaves, with 0, 10 and 9 excluded. Both sign tests are finite proofs of the specified inequalities. Neither certifies the analytic comparison step.

## The joint gamma law

Let $X,Y$ be standard Gaussian vectors in $k$ dimensions with corresponding correlation $\rho$ and independent coordinate pairs. Write $p=k/2$, $s=\rho^2$, $U=|X|^2/2$, $V=|Y|^2/2$. A two-dimensional Gaussian integral for each coordinate gives

$$
 \mathbb E e^{-tU-uV}=[1+t+u+(1-s)tu]^{-p}.
$$

This is the classical Kibble bivariate gamma law. For the negative binomial mixture and the earlier work of Wicksell and Kibble see [LMoudden and Marchand, Example 1.1](https://www.usherbrooke.ca/mathematiques/fileadmin/sites/mathematiques/documents/Recherche/Publications/Rapports_de_recherche/rr171.pdf#page=2). For any real $p>0$, take $J$ with probability generating function $((1-s)/(1-sz))^p$. Given $J=j$, take independent gamma variables of shape $p+j$ and scale $1-s$. Substitution into the generating function gives the displayed transform. Thus the representation holds by uniqueness, and each marginal is a unit-rate gamma of shape $p$. We use $G_p$ for such a variable, and $x_p$ for its median.

## Differentiating the joint probability

Denote the joint density by $f_{p,s}$. For $x,y>0$ the derivative with respect to $s$ of the joint lower probability at $(x,y)$ is

$$
                           p f_{p+1,s}(x,y).
$$

Indeed the Laplace transform of the distribution function is the joint transform divided by $tu$. Differentiating yields $p[1+t+u+(1-s)tu]^{-p-1}$. To justify inversion, integrate this identity between two $s$ values strictly below one, then use uniqueness. The probabilities and integrated densities are continuous on the open quadrant by the mixture, with locally uniform convergence of the density series by its factorial denominators. This gives pointwise identities, then differentiation in the upper endpoint. The same formula holds for joint upper probabilities by fixed marginals.

Let $F_p(s)=\Pr(U\le x_p,V\le x_p)$. For $x=x_p$ summing the mixture gives

$$
 F_p'(s)=\frac{x^p s^{-p/2}\exp(-2x/(1-s))}{\Gamma(p)(1-s)}
               I_p\left(\frac{2x\sqrt s}{1-s}\right),\qquad
 I_p(z)=\sum_{j\ge0}\frac{(z/2)^{2j+p}}{j!\,\Gamma(j+p+1)} .
$$

The same derivative expression works at any common threshold $x$. Introduce the reversed parameter $a=(1-s)/(1+s)$, used here only as a change of variable. Define

$$
 \begin{aligned}
 R_p(a)&=2\pi\sqrt{1-s^2}\,F_p'(s)\\
 &=\frac{2\pi x^p}{\Gamma(p)}a^{-1/2}\exp[-x(1+a)/a]
     \left(\frac{1+a}{1-a}\right)^{p/2}
     I_p\left(\frac{x\sqrt{1-a^2}}a\right).
 \end{aligned}
$$

It is positive, with a positive analytic extension at $a=1$ by the series. At the other end $R_p(0+)=H_p$. Indeed expansion and beta integration give

$$
 I_p(z)=\frac{(z/2)^p}{\sqrt\pi\,\Gamma(p+1/2)}
        \int_{-1}^1 e^{zu}(1-u^2)^{p-1/2}\,du .
$$

With $v=z(1-u)$ the normalized expression $\sqrt{2\pi z}\exp(-z)I_p(z)$ becomes the integral of the rate-one gamma density of shape $p+1/2$ times $(1-v/(2z))^{p-1/2}1_{\{0<v<2z\}}$. Dominated convergence for $p\ge1/2$ gives limit one. The factor $\exp(x/a)$ cancels in $R_p$, leaving the stated endpoint.

From its series $I_p$ satisfies $z^2 I_p''+z I_p'-(z^2+p^2)I_p=0$. With derivatives in $a$, substitution yields

$$
 \begin{aligned}
 M R_p''+N_p R_p'-P_p R_p&=0,\\
 M&=a^2(1-a^2),\\
 N_p&=2a-4a^3-2x_p-2d_p a^2,\qquad
 P_p=d_p^2+2d_p a+(5a^2-1)/4 .
 \end{aligned}
$$

To check, set $z=x_p\sqrt{1-a^2}/a$, $L=x_p/a^2+p/(1-a^2)-1/(2a)$ for the log derivative of the prefactor, and $C=z'/z-z''/z'$. Then $z'/z=-1/[a(1-a^2)]$ and

$$
 N_p=M(C-2L),\qquad
 -P_p=M[L^2-L'-CL-(z^2+p^2)/(a^2(1-a^2)^2)] .
$$

## Complementary thresholds

Return to volume $a\le1/2$, $b=1-a$ by exchangeability. Work first with $a<1/2$. Put $p=d/2$, $m=x_p$, $z=\Phi^{-1}(1-a)$ and $L=z^2/2$. Now $x<y$ denote the lower and upper gamma quantiles at tail mass $a$. Write

$$
       H=\sqrt{xy},\quad A=(x+y)/2,\quad t=\frac{1-s}{1+s},
       \quad k=\frac{2\sqrt s}{1-s},\qquad \sqrt{1+k^2}=1/t .
$$

Let $F=C_d(a,1-a,s)$, $F_m=C_d(1/2,1/2,s)$, $G_z=G_s(a,1-a)$ and $G_0=G_s(1/2,1/2)$. In this section primes on probabilities denote differentiation in $s$. The gamma derivative formula above, summing the same series with thresholds $x,y$, gives

$$
         F'=\frac{H^p s^{-p/2}\exp[-2A/(1-s)]}{\Gamma(p)(1-s)} I_p(kH).
$$

For the normal probabilities use $\partial_s g_s=\partial_{xy}g_s$, verified by differentiation and integrated over the tails. Then

$$
 \begin{aligned}
 G_0'&=\frac1{2\pi\sqrt{1-s^2}},\qquad G_z'=G_0'e^{-L(1+1/t)},\\
 F'&=G_z'R(s)D(s),\qquad R=F_m'/G_0',\\
 D&=\left(\frac Hm\right)^p
      \exp[(m-A+L)(1+\sqrt{1+k^2})]\frac{I_p(kH)}{I_p(km)} .
 \end{aligned}
$$

We show $D$ is strictly increasing. The width theorem gives $H<m$, $\sqrt x+\sqrt y>2\sqrt m$ and $z^2>\lambda(\sqrt y-\sqrt x)^2$. Here we may weaken the rank-one constant to $\lambda=51/50$, and take one for $p\ge1$. Thus $m-H\le(\sqrt y-\sqrt x)^2/4$ and

$$
       m-A+L=m-H+[z^2-(\sqrt y-\sqrt x)^2]/2>(2\lambda-1)(m-H).
$$

For $T(r)=rI_p'(r)/I_p(r)$ we claim

$$
               T'(k\xi)\le (2\lambda-1)k/\sqrt{1+k^2}
                      \qquad(0<\xi\le m).
$$

When $p\ge1$, $m<p-27/100$ gives $m^2<p^2-1/4$. The Bessel equation yields $rT'=r^2+p^2-T^2$ and $rT''+(1+2T)T'=2r$. Put $S(r)=\sqrt{m^2+r^2}-1/2$. We have $T(0+)=p>S(0)$ and

$$
           r^2+p^2-S^2-rS'=p^2-m^2-1/4+m^2/\sqrt{m^2+r^2}>0 .
$$

A first contact is impossible, so $T>S$. For $g(r)=r/\sqrt{m^2+r^2}$ it follows that $rg'+(1+2T)g>2r$. The series gives $T'(r)\sim r/(p+1)<g(r)$ near zero, so comparison in the differentiated equation gives $T'(k\xi)<g(k\xi)\le g(km)$ as desired.

When $p=1/2$, the series gives $I_{1/2}(r)=\sqrt{2/(\pi r)}\sinh r$. Thus

$$
      T'(r)=\coth r-r/\sinh^2r\le\min(2r/3,1).
$$

The latter bound follows from $1-e^{-2r}\le2r$, and the former follows by comparing coefficients in $\sinh(2r)-2r\le(2r/3)(\cosh(2r)-1)$. Consequently

$$
     T'(k\xi)\le\min(2mk/3,1)
       \le\sqrt{1+(2m/3)^2}\,\frac{k}{\sqrt{1+k^2}}
       <\frac{26}{25}\frac{k}{\sqrt{1+k^2}}
$$

since $m<23/100$. In both cases

$$
       \frac{d}{dk}\log D
           =(m-A+L)\frac{k}{\sqrt{1+k^2}}-\int_H^m T'(k\xi)\,d\xi>0 .
$$

## Reweighting the median derivative

As a function of $s$, $R$ is the median derivative ratio $R_p$ above at $t=(1-s)/(1+s)$. Its endpoints satisfy

$$
            R(0)=\frac{2\pi m^{2p}e^{-2m}}{p\Gamma(p)^2}<1,
            \qquad R(1-)=H_p>1 .
$$

For the first use $m<p$ and $\Gamma(p)>\sqrt{2\pi}p^{p-1/2}e^{-p}$, which follows also by integrating the positive digamma remainder in the median proof and using Stirling's limit.

Let $W=\partial_t\log R$. The differential equation above reads

$$
             M(W'+W^2)+N_pW=P_p
$$

in the variable $t$. Here $P_p$ is strictly increasing and positive near one. Treating $W^2$ as part of the coefficient of $W$, an integrating factor $I$ satisfies $I'/I=W+N_p/M$. At one it is a positive continuous nonzero factor times $(1-t)^{p+1}$ by the displayed coefficients and boundedness of $W$. Hence

$$
              W(t)=-I(t)^{-1}\int_t^1 I(u)P_p(u)/M(u)\,du .
$$

The tail integral is positive near one and can cross zero at most once as its lower limit moves left, since the integrand has at most one change from negative to positive. Thus as $t$ increases the signs of $W$ are at most positive then negative. Reversing the parameter and the derivative sign shows that $R$ as a function of $s$ increases and then possibly decreases. By the endpoints, $R-1$ crosses from negative to positive exactly once and $R$ has its minimum at zero.

The identity $\int_0^1 G_0'(R-1)=0$ follows from the common probability endpoints at the median. Multiplying the integrand by the strictly decreasing $G_z'/G_0'$ gives a strictly negative integral for $z>0$. Thus

$$
              R(0)<c=\frac{\int_0^1 G_z' R}{\int_0^1G_z'}<1 .
$$

Then $R-c$ also crosses once from negative to positive. Integrating up to any $s\in(0,1)$ gives

$$
      \frac{\int_0^s G_z' R}{\int_0^1 G_z' R}
         <\frac{\int_0^s G_z'}{\int_0^1 G_z'} .
$$

Multiplying the density in the left fraction by the strictly increasing $D$ and normalizing again decreases the fraction, by comparing its weighted means on the two subintervals. The integrals are finite since $G_z'RD=F'$. The common probability endpoints are $a(1-a)$ and $a$ by independence and convergence to identical variables. This proves $F<G_z$. For $z=0$ use the crossing of $R-1$ alone.

There is also strictness after division by $s$ at zero. For $z>0$ the mean of $D$ under density proportional to $G_z'R$ is $1/c$ by the common endpoints. Thus $D(0)<1/c$ and $F'(0)/G_z'(0)=R(0)D(0)<1$. Here $D(0)$ is its finite limit by the Bessel series. For $z=0$ use $R(0)<1$. This proves the claimed dichotomy and the strict normalized comparison at independence.

## Variables for the complementary coefficient

Write $a=\Phi(-z-w)$, $b=\Phi(z-w)$ for $w\ge0$. Use $g=g_s(z,-z)$, $K=5-s+(1+s)z^2$. On the complementary line $w=0$ it suffices to keep the coefficient of $h^2$ in the following expansion. For the median differential identities run **node 157M-verify.cjs** in the code directory.

## Quadratic coefficient at complementary volumes

Write $\mathcal P(h,w,z,s)=(C(h,a,b,s)-G_s(a,b))/s$ with $C$ the upper-tail extension used above. At $h=h_d$ and $w\ge0$ the numerator is $C_d-G_s$. At zero squared correlation the numerator vanishes by independence. Integrating its $s$ derivative from zero removes the denominator and preserves any fixed number of continuous derivatives for sufficiently small $|h|$. Reflection, complementation and exchangeability give

$$
           \mathcal P(-h,-w,z,s)=\mathcal P(h,w,z,s).
$$

Let $x=z+w$, $y=-z+w$, and write $G$ for the normal survival function in these threshold coordinates. With $D_x,D_y$ denoting the partial derivatives, set

$$
 \begin{aligned}
 P_3&=D_x^3+D_y^3+3s(D_x^2D_y+D_xD_y^2),\\
 P_4&=D_x^4+D_y^4+4s(D_x^3D_y+D_xD_y^3)
                   +(4s+2s^2)D_x^2D_y^2 .
 \end{aligned}
$$

These are the polynomials $\alpha^j+\beta^j$ from the characteristic function with frequencies replaced by derivatives. Expanding the exponential through order two and inverting gives, at fixed thresholds,

$$
           G-\tfrac23 hP_3G+h^2(P_4+\tfrac29 P_3^2)G+O(h^3).
$$

Differentiating in a threshold is equivalent to integrating the corresponding density derivative. In one variable the coefficients at orders one and two are $\tfrac23 H_2(x)\varphi(x)$ and $(H_3(x)+\tfrac29 H_5(x))\varphi(x)$, with probabilists' Hermite polynomials. Taylor expansion in the threshold and cancellation of these terms gives

$$
            q_h(a)=x+\tfrac23(x^2-1)h+\tfrac19(x^3-7x)h^2+O(h^3).
$$

Define $A=(x^2-1)D_x+(y^2-1)D_y$, $B=(x^3-7x)D_x+(y^3-7y)D_y$. Freeze these coefficients in products of operators, differentiating only $G$. Moving both thresholds gives the second coefficient

$$
           \tfrac1{18}[2B+4(A-P_3)^2+18P_4]G .
$$

At $y=-x$ the bracket applied to $G$ reduces to

$$
            -4s\frac{1-s}{(1+s)^2}
                         [5-s+(1+s)x^2]\,g_s(x,-x) .
$$

For verification use $G_{xy}=g_s$, $(1-s^2)\partial_x g_s=(sy-x)g_s$, $G_{xx}=-xG_x-sG_{xy}$ and the exchanged equations. Multiplication by $(1-s^2)^6/g_s$ clears all density denominators. The first derivative terms in $G$ cancel and the numerator becomes $-4s(1-s)^7(1+s)^4[5-s+(1+s)x^2]$. Run **node 158B-verify.cjs** in the code directory to check the six polynomial identities, including the quantile terms.

From the first coefficient, the symmetry under simultaneous sign reversal and $\mathcal P(0,w,z,s)=0$, we obtain

$$
 \mathcal P=\frac{4(1-s)g}{3(1+s)}wh-
               \frac{2(1-s)K g}{9(1+s)^2}h^2+O((|w|+|h|)^4).
$$

The remainder retains its order under one $s$ derivative, and loses one order per $h$ or $w$ derivative through order two by smooth Taylor expansion. At $w=0$ the coefficient of $h^2$ in the normalized difference is $-2(1-s)K g/[9(1+s)^2]$, strictly negative even at $s=0$. This supplies the complementary-pair coefficient used in the tree argument.

## Additional arguments and certificates

### [A320](../../articles/PC-ESP-01-A320/paper.md)

### Eighteen checks

Run **node 160D-verify.cjs** in the [A320 code directory](../../articles/PC-ESP-01-A320/code/README.md). The arithmetic is shared with **158B-mixture.cjs**, which separately tests pair probabilities. Let $D=J_+-J_-$ and let $R$ be $D$ divided by the leading term in the chain formula. The table gives $l\le10^{13}D\le l+1$ and $m_0\le10^9 R\le m_0+1$.

$$
 \begin{array}{r|rr|rr}
 d&r&t&l&m_0\\ \hline
 2&1/4&1/4&26954251175&902102752\\
 2&1/5&1/2&35729571363&984822164\\
 2&1/2&1/2&69892335159&1238374144\\
 8&1/4&1/4&14932057305&999489832\\
 8&1/5&1/2&18543085977&1022214449\\
 8&1/2&1/2&30415956290&1077838757\\
 32&1/4&1/4&7483528215&1001832528\\
 32&1/5&1/2&9136032381&1007274012\\
 32&1/2&1/2&14382402971&1019327565\\
 128&1/4&1/4&3737075569&1000577203\\
 128&1/5&1/2&4543709720&1001914295\\
 128&1/2&1/2&7088746516&1004804933\\
 512&1/4&1/4&1867743017&1000151616\\
 512&1/5&1/2&2268612353&1000484312\\
 512&1/2&1/2&3531654711&1001199314\\
 2048&1/4&1/4&933765757&1000038359\\
 2048&1/5&1/2&1133894759&1000121432\\
 2048&1/2&1/2&1764240703&1000299705
 \end{array}
$$

All intervals enclose finite probabilities or ratios. The error estimate over trees follows from the analytic argument.

## Attribution within the study

**A318 and A320.** Both articles use the two-radius proof and the tree orientation comparison. The edge integrals and the explicit three-vertex coefficient refine the order estimate. Mixture calculations test the refinement.

**A318 and A321.** The orientation estimate supplies edge factors in the dimension argument. The obstruction to finite attainment depends on the positive edges and on the endpoint masses.

**A320 and A321.** Eighteen mixture tests concern the edge expansion. The separate dimension tests concern attainment. The predicted even dimensions give an improvement without identifying an exact optimizer.

## Related material

These articles in the same volume share arguments or background with this study.

- [A308 · Extremal radial pairs for Gaussian and bivariate gamma laws](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A308/paper.md)
- [A310 · Dimension dependence of orientation differences and bivariate quantile asymptotics](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A310/paper.md)
- [A312 · Sharp normal bounds for equal-tail widths of chi distributions](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A312/paper.md)
- [A313 · Attainment across dimensions for radial pairs and the complementary-volume exception](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A313/paper.md)
- [A317 · Radial rearrangement and uniqueness for several events on a Gaussian Markov tree](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A317/paper.md)
- [A319 · Dimension-free stability on radial Gaussian trees with unequal edge strengths](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A319/paper.md)
