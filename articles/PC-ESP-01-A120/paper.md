# Repeated marks and degree reduction for rooted Ising cumulants in finite covers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A120

For each fixed ferromagnetic Ising cover the distinct-label comparison of rooted cumulants implies the repeated-label comparison through the same order. Repetition itself forces strictness on a nontrivial component. We prove a second reduction by eliminating leaves and vertices of degree two. It gives all orders for arbitrary covers of cacti and of graphs of cycle rank at most two.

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

## Restoring a deleted vertex

Delete a leaf or suppress a vertex $v$ of degree two, counting multiplicities. For distinct ends add an edge with the matching obtained by following the two steps through $v$. For equal ends add no base edge. Call the resulting cover $H'\to G'$. A comparison on this smaller cover through any given order implies the comparison on the original one through that order, including the strict version if available on every smaller component.

To see this, put $p_i=\tanh J_i$ for the two incidences. For end spins $s,t$,

$$
\begin{aligned}
 2\cosh(J_1 s+J_2 t)&=2\cosh J_1\cosh J_2(1+p_1p_2st),\\
 E(\sigma_v\mid s,t)&=\beta_1s+\beta_2t,\qquad
 \beta_i=\frac{p_i(1-p_{3-i}^2)}{1-p_1^2p_2^2}.
\end{aligned}
$$

Take $J_2=0$ for a leaf. Each actual coefficient is positive. The new interaction is $\operatorname{artanh}(p_1p_2)$. When the base ends coincide the interaction is constant downstairs but upstairs the lifted ends may differ. Keep all such edges provisionally in $\widehat H$ and discard only loops. In the other cases $\widehat H=H'$.

It suffices to treat distinct base marks by the preceding reduction. An absent mark at $v$ requires only marginalization. If present it occurs once. In every moment product defining the cumulant only one factor contains this spin, so it can be replaced by its conditional mean. This yields the same positive linear combination on both graphs. Each incidence maps the fiber bijectively to the neighboring fiber. Thus a fixed root at $v$ maps to a fixed lift for each summand, and a free lift runs over the full new fiber. A resulting repeated list is admissible downstairs by hypothesis. Termwise monotonicity from $\widehat H$ to $H'$ followed by the smaller comparison now proves the claim.

For strictness start with the connected component of $x$ of degree at least two over the base. Suppression preserves connectivity in $\widehat H$, by replacing each transit through a removed vertex with its effective edge or erasing a return step. If $H'$ stays connected use the strict hypothesis. Otherwise in any resulting list choose one nonroot position in a different component from the root, which is possible since each component covers $G'$. Its term is zero on $H'$ and positive on $\widehat H$. This also handles the case of an unmarked removed vertex. Parallel edges may be combined throughout when their matchings coincide. Equal base endpoints alone do not suffice.

## Graph classes and limitations

Any graph reducible to at most three vertices by these operations admits the strict comparison for all its covers. Indeed no four distinct labels remain. For cycle rank $b=|E|-|V|+1\le2$, neither operation increases $b$. A residual graph of minimum degree three would have $|V|\le2b-2\le2$. In a cactus every end block is a bridge or a cycle, possibly of length two. Remove the free end of a bridge, or shorten a cycle to a double edge and eliminate its unattached vertex. Iteration leaves a single vertex. The same argument permits attaching trees or cycles at individual vertices and subdividing any edge of an admissible graph.

[Watanabe, Section 11.4](https://arxiv.org/pdf/2612.02542) treats magnetization and zeros for cacti. Here the comparison is for each Taylor coefficient and each first lift. It gives the magnetization comparison by summing the series in the common first-zero region, by his Lemma 7.1. His Lemmas 7.10 and 7.11 then yield strict first-zero comparison in nonzero nonnegative directions for nontrivial covers of these graphs. The argument does not compare pinned phases after crossing a zero.

Two disjoint negative triangles joined by a bridge in a double cover are allowed, even though their cycles do not intersect as in the global hypothesis of the [companion note PC-ESP-01-A117](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A117/paper.md). The transfer also applies if the reduced cover satisfies a separate all-order theorem component by component. A trivalent marked vertex presents a different problem because the conditional mean can contain a product of three spins. The [companion note PC-ESP-01-A122](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A122/paper.md) treats two residual cubic multigraphs with limited sheet number.

## Direct spin enumeration

Use Node.js in the code directory.

```
node 129A-check-repeated-marks.js
```

The graph consists of two triangles sharing vertex zero, with three sheets and return permutations $(01)$ and $(12)$. They generate a transitive noncommuting action. Set $e^{2J_e}=2$ throughout. The program fixes one spin by symmetry in even products and computes moments with fiber sums. It removes the block containing the leading argument in the moment-cumulant recursion, independently of both reductions above. Raw sums are bounded in absolute term sum by $2^{14}2^{18}3^5<2^{53}$. Subsequent calculations clear denominators with arbitrary-precision integers.

For each of the 15 first lifts, order the remaining marks as a multiset. At orders two, four and six the test counts are $75,525,1890$, including respectively $15,465,1890$ with repetitions. All signed differences are strictly positive. These finite tests check one nonregular example.
