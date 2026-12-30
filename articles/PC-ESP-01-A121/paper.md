# Changing a double cover one block at a time and comparing marked branches

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A121

For double covers the intersection test on negative cycles can be imposed separately in each block. We also prove a comparison for multibranch covers of arbitrary degree. A substitution in the tangent variables permits unrestricted marks on graph pieces attached trivially at one site.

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

## One block at a time

Give each edge of a double cover sign $+1$ for parallel lifts and $-1$ for crossed lifts. A cycle is negative if its product is negative. Assume no block contains two vertex-disjoint negative cycles. Include bridges as blocks and two parallel edges as a possible cycle. We prove the strict comparison for every even list. This localizes the intersection condition in the [companion note PC-ESP-01-A117](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A117/paper.md).

Change the signs on one block $B$ from all positive to their prescribed values, leaving the other blocks arbitrary. Write $H_0,H_1$ for the old and new covers. For nonempty $U\subseteq V(B)$ put

$$
 D_U^B=2\sum_n\prod_{e\in E(B[U])}\frac{(2J_e)^{n_e}}{n_e!}.
$$

Sum over nonnegative integer edge counts with even degrees, nonempty connected support spanning $U$, and negative sign product with multiplicity. Let $X_U$ be obtained from $H_0$ by deleting the lifts of precisely those edges in $B$ touching $U$. Let $E_a$ denote opposite spins over $a$. For a restriction in brackets sum only configurations meeting it. Suppressing the common pullback of the field, we claim

$$
 Z_{H_0}-Z_{H_1}
  =\sum_U D_U^B\, Z_{X_U}\left[\bigcap_{a\in U}E_a\right].
$$

As in [Watanabe, Theorem 4.2](https://arxiv.org/pdf/2612.02542), write half-sums $s$ and half-differences $q$ of the spins. Only one coordinate per site is nonzero and takes values $\pm1$. Edge terms are $2J_e(s_i s_j+\epsilon_e q_i q_j)$. Expand the exponentials of the $q$ interactions **only within the block**. Each component left after removing all block edges meets at most one block vertex by maximality of the block. Exchanging the sheets separately in these components fixes the field weight and the half-sums. Thus after summation only even degrees of $q$ survive at every block vertex.

An occupied component with negative sign contains a negative cycle by even-flow decomposition. At most one such component is possible by hypothesis. Subtraction therefore gives twice the sum with exactly one negative component. Its vertex set $U$ forces opposite spins and all remaining powers there are even. Half-sums there vanish and no other occupied block edges meet $U$. The remaining block terms may be resummed with the old signs since no disjoint negative component exists. All expansions are absolutely convergent. This proves the identity. The two choices of opposite spins are counted in the restricted sum. Deleting the vertices would lose the contributions of exterior branches.

## Coefficients and strictness

For two distinct sites $j,k$ of any ferromagnetic graph $Y$ add an edge of coupling $t$. Differentiating at zero from the right gives

$$
 \frac{Z_Y(iy)[\sigma_j\ne\sigma_k]}{F_Y(y)}
  =\frac{1-E_{Y,0}(\sigma_j\sigma_k)}2+
    \left.\tfrac12\partial_t L_{Y+t\,jk}(y)\right|_{t=0}\succeq0 .
$$

This is an identity of series. Distinct pairs over $a\in U$ lie in separated parts of $X_U$, so their restricted ratios multiply. With all fields pulled back,

$$
 R=1-\frac{F_{H_1}}{F_{H_0}}
  =\sum_U D_U^B\frac{F_{X_U}(0)}{F_{H_0}(0)}
    \exp(L_{H_0}-L_{X_U})\prod_{a\in U}
       \frac{Z_{X_U}(iy)[E_a]}{F_{X_U}}\succeq0 .
$$

The exponential uses edge monotonicity. Since $R(0)<1$, $L_{H_1}-L_{H_0}$ is the sum over $\ell\ge1$ of $\ell^{-1}((R-R(0))/(1-R(0)))^\ell$, hence nonnegative coefficientwise.

For a nontrivial cover start from two disjoint copies and first treat a block containing a negative cycle. The term $U=V(B)$ is present by doubling edges to extend one negative cycle to connected spanning support. After deletion there are two copies of each exterior branch $Y_a$ rooted at $a$. For marks in different branches the exponential has positive mixed quadratic coefficient by the original positive two-point function. For two marks in the same branch, including equal marks, its restricted ratio is $(1+(\partial_{y_a}L_{Y_a})^2)/2$, with every quadratic coefficient positive on that branch. All remaining factors have positive constants. Thus every quadratic coefficient of $R$ is positive and products of quadratics give strictness at every positive even degree in the log difference. Subsequent changes are nondecreasing. Divide the differentiated comparison by two using simultaneous sheet exchange. This gives the fixed first lift. Independently summing the other positions also proves the comparison for towers of these connected covers.

For example join two all-crossed copies of $K_5$ by a bridge. The negative cycles inside each block intersect, while cycles in different blocks can be disjoint.

## Eliminating repetitions

Fix the cover, the couplings, a subset of base vertices and a maximum length $2h$. If the comparison holds for all even lists of distinct vertices in the subset up to this length and all choices of root and first lift, it holds for all such lists allowing repetitions. Every repeated list satisfies the strict form, even if the distinct-label hypothesis only supplies weak inequalities.

Indeed $\partial_b^2\log Z=1-(\partial_b\log Z)^2$. Apply the derivatives of a nonempty even set of remaining positions $I$ and set all fields to zero. Spin-flip symmetry and the sign convention give

$$
 C_X(b,b,I)=
 \sum_{\substack{D\subset I\\|D|\ {\rm odd}}}
 C_X(b,D)C_X(b,I\setminus D).
$$

Subsets refer to positions even when labels coincide. Both factors are shorter. At length two the repeated case follows by retaining the diagonal term, equal to one.

In the lifted sum retain only choices giving the selected pair the same lift $z$. If the root is in the pair, $z=x$ and induction applies separately to the two sums in each product. Otherwise one factor contains the root. At each fixed $z$ sum the other factor first, using its comparison rooted at $z$. The resulting lower bound is independent of $z$. Sum the factor containing $x$ over its remaining lifts, now including $z$, and use induction again. The base recurrence gives the claim. A discarded choice with unequal lifts and all positions in the component of $x$ exists if that component is nontrivial. Its contribution is positive by connectedness.

The same proof works for any downward closed collection of allowed label sets. In particular, on an arbitrary cover the two-point theorem suffices for lists using at most three different labels, in every order.

## Branches with different permutations

Suppose the cover is trivial over each component $C$ of $G-v$. Label its copies to make internal edges preserve labels. Assume edges from that component to $v$ use at most two matchings, with no relation required between components. For now allow at most one distinct mark per component, as well as $v$. This is the setting of the phase calculation in the [companion note PC-ESP-01-A118](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A118/paper.md), with an additional restriction on marks for the cumulant comparison.

By the repetition reduction, take distinct marks and restrict to the connected component of the first lift. Condition on the spins over $v$. The interiors of the lifted parts are independent. Every two-terminal part has zero-field boundary weight proportional to $\exp(K st)$ with $K>0$ since its two-point function with distinct terminals is $\tanh K>0$. Coincident terminals and one-terminal parts give constants. Thus the marginal on the fiber is a connected ferromagnetic graph $Q$.

In a marked part the conditional mean at $p$ is $\alpha_p s+\beta_p t$ by spin-flip symmetry. The coefficients are nonnegative by ferromagnetic boundary monotonicity. For example, couple the heat-bath updates with the same uniform variables for ordered boundary values. The update probabilities are increasing in each neighbor. Starting ordered and taking stationary limits gives the required comparison. The sum $g_p=\alpha_p+\beta_p$ is the positive correlation to $v$ with terminals identified. Use the one coefficient in a one-terminal part and set $g_v=1$.

Every subset moment can now replace the marks by these means because they are in different parts. Apply the moment formula for the cumulant and expand multilinearly. The base gives $\prod_p g_p$ times the signed cumulant of a fair sign repeated at all positions. For any choice of terminals the root maps to one specified lift and every other position covers the full fiber bijectively. Keep the term where every position is that first lift to recover the same fair-sign value. Other terms are nonnegative and include strictly positive terms when $Q$ has at least two vertices. Sum the terminal weights to obtain strict comparison.

## An attachment lemma for arbitrary numbers of marks

Suppose a cover of a core satisfies strict comparison on a downward closed collection of allowed sets of distinct sites. At each core vertex $v$ attach an arbitrary connected graph $D_v$ by one vertex, also called $v$. A singleton is allowed. Attach a separate identical copy at each lift of $v$. Assign the field at the junction to the attachment. Then comparison holds with arbitrarily many marks per attachment provided their projected core sites form an allowed set.

The distinction between angles and their tangents matters. Define on either core $X$

$$
 P_X(z)=E_{X,0}\prod_j(1+i z_j\sigma_j),\qquad B_X=-\log P_X .
$$

The square-free derivatives of $B_X$ agree with those of $L_X$ at zero, by the moment formula. Since $P_X$ is multiaffine, $\partial_j^2 B_X=(\partial_j B_X)^2$. Thus repeated derivatives of $B_X$ satisfy the preceding positive recurrence, now with diagonal second derivative zero. All even derivatives are nonnegative by induction, and all odd derivatives vanish at zero. The same proof of comparison works, with one detail for strictness. For a repeated pair alone, one distinct lift in the same component gives a strictly positive two-point term. For longer lists the recurrence uses shorter even lists, some with zero base value. At a nontrivial connected component both rooted factor sums are strictly greater than their nonnegative lower bounds by induction. When the root is outside the pair, the free factor has a strictly positive uniform surplus over finitely many choices of the shared lift. The rooted factor also has strictly positive sum. This gives strictness even when a base product vanishes.

On fixing the attachment spin at $v$ to $s$, its partial sum is

$$
     \tfrac12 F_{D_v}(y)(1+i s z_v(y)),\qquad
     z_v(y)=\partial_{y_v} L_{D_v}(y).
$$

Use a separate variable list for every lifted copy until after taking the root derivative. The normalized negative log of the decorated model equals the sum of its attachment terms $L_{D_v}$ and $B_X(z(y))$. On comparing the derivative at one specified lift to that downstairs, the individual attachment derivatives cancel. The remaining difference is the corresponding rooted derivative difference for $B$ evaluated at the pulled-back $z$, multiplied by the derivative of the attachment's $z_v$ with respect to the root field. All substitutions have nonnegative coefficients and zero constant, and that last multiplier has a positive constant by connectedness. Strictness at the requested monomial follows by using the linear terms of $z_v$ for every nonroot position, all of which are positive on its attachment. This proves the lemma, including the case where all marks project to one site.

In particular, the one-matching components in the branch theorem can carry arbitrarily many distinct marks. Apply that theorem after removing them and then attach them at $v$. The restriction to one distinct mark remains on each two-matching component. A single block containing disjoint negative cycles also remains outside the first argument.

## Independent checks of the block identity

Run the following in the code directory.

```
node 129B-check-block-identity.js
```

With integer $K_e=e^{2J_e}$ and $R_a=e^{2h_a}$, normalize each lifted edge to weight $K_e$ for agreement and one otherwise, and each spin to weight $R_a$ for a positive value and one otherwise. Negative field variables test the polynomial identity at complex fields. The left side directly enumerates spin assignments. The right side separates connected currents by subtracting all proper choices for the component containing the least vertex. Its old-minus-new difference on $U$ includes $2^{|U|}\prod_{e\subset U} K_e$ times $D_U^B$, with the product over internal block edges. Restore one $K_e$ per crossing block edge. Multiply both sides by $2^{|V(B)|}$ to clear powers of two.

Two negative triangles joined by a bridge give one contributing set and common value $-3085060718592$. A double edge with two exterior branches gives one and $247955742720$. An all-crossed $K_5$ with two exterior double edges gives sixteen and $-286668620765770199040000$. The three arbitrary-precision checks test normalization and articulation handling.
