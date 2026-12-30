# Rooted Ising cumulants through cycle rank three for covers of at most three sheets

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A122

Let a ferromagnetic Ising model have a connected base of cycle rank at most three. We prove strict rooted cumulant comparison at all even orders if the connected component of the specified lift has at most three sheets. The proof reduces to coefficient signs for two cubic multigraphs and uses two integer computations. The other components may have any degree. The reduction from the [companion note PC-ESP-01-A120](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A120/paper.md) is given here in full.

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

## Two cores and one polynomial

Write $b=|E|-|V|+1$. The two reductions do not increase $b$ or the sheet count of a surviving component. With minimum degree at least three, $|V|\le 2b-2\le4$. Three or fewer vertices are covered by the repetitions argument. At four vertices all degrees are three. A simple core is $K_4$. A triple edge would isolate a component. At a double edge the other two incident edges must go to different remaining vertices, since otherwise the fourth vertex cannot have degree three. This forces a second double edge. Call this graph $D$. Both graphs are vertex-transitive. It suffices to use root zero, with the couplings permuted as needed, and to treat four distinct marks.

For base edge $e$ put $Y_e=e^{2J_e}=1+X_e$. On a $d$-sheeted graph let $D_e$ count the lifts of $e$ with equal endpoint spins. Removing spin-independent factors leaves weight $\prod_e Y_e^{D_e}$. Write $[f]$ for a weighted sum with one spin fixed, and set $a=\sigma_x$, $b'=S_1$, $c=S_2$, $f=S_3$. All products below are even, so the selected spin and sign used to halve the sum are immaterial.

$$
\begin{aligned}
 Z_d&=[1],\\
 N_d&=[ab'][cf]+[ac][b'f]+[af][b'c]-[1][ab'cf],\\
 P&= Z_1^2 N_m - Z_m^2 N_1 .
\end{aligned}
$$

Here $N_d/Z_d^2$ is the negative fourth cumulant. Thus strictness follows if $P$ has nonnegative coefficients in $X$ and is nonzero. Every $X_e$ is positive. Each exponent is at most $2m+2$, so six digits of radix $2m+3$ suffice without carries for every intermediate product.

## Enumeration of covers

Label the first lift zero and propagate the labels along a spanning tree. Its matchings are identities. Three free permutations of $m$ letters remain. The first program uses the following edge order, with tree edges first.

$$
\begin{array}{c|ccc|ccc}
 K_4&01&02&03&12&13&23\\
 D&01&02&23&01&13&23
\end{array}
$$

Connectivity is transitivity on sheets. For $K_4$ the program permutes the three nonroot vertices. For $D$ it exchanges the two members of either parallel pair. For both it may permute labels fixing zero at the root. It restores tree labels after each operation and skips a representation only if it finds a strictly smaller word in the same orbit. Each operation only relabels lifts or permutes independent variables. Complete orbit recognition is unnecessary.

The second program keeps all triples. On $D$ it uses tree $01,13,23$ and chords $01,02,23$. It tests connectivity on the actual lifted edges. Of eight triples on two letters only the all-identity triple is disconnected. On three letters intransitivity requires a common fixed point. Inclusion-exclusion counts $3\cdot2^3-3+1=22$ disconnected triples out of 216.

## Integer arithmetic

The first calculation expands in $X$ before summation. The coefficient from one state is at most $3^6$, the observable at most $3^3$ in magnitude and there are at most $2^{11}$ states. Thus even the sum of absolute values is below $2^{53}$. The program checks that raw arrays are nonnegative before convolution. Subsequent products accumulate nonnegative integers and check the safe integer bound. Once a nonnegative partial sum reaches $2^{53}$ it cannot return to the safe range by further additions. The three positive products are checked before subtracting the fourth. Subtractions of two safe nonnegative integers are exact. The last difference is also checked for every coefficient.

The second calculation first works sparsely in $Y$ with one monomial per spin configuration. Before shifting, an upper bound for absolute term sums in the four-copy expression is

$$
 8m^3\,2^6\,2^{2(4m-1)}<2^{53}.
$$

There are eight products of moment sums, two single-sheet factors with three free spins each and two lifted factors with $4m-1$ free spins each. The same bound covers intermediate products. For each variable of degree bound $d$, on passes $r=0,\ldots,d-1$ add $a_{j+1}$ to $a_j$ for $j=d-1,\ldots,r$ in descending order. This is Horner evaluation at $1+X$, leaving one more final low coefficient on each pass. Every such addition has its own safe integer check. Both programs test the full array and require at least one positive term per instance.

## Reproduction

With Node.js run both commands in the code directory.

```
node 129C-verify-ising.js
node 129C-all-rooted-covers.js
```

The graph indices zero and one denote $K_4$ and $D$. For each graph and sheet count the first display reports the number of retained representations, the total number of strictly positive coefficients, the largest coefficient and the maximum checked array entry.

$$
\begin{array}{cc|r r r r}
 m&G& n & n_+ & \max P_\alpha & \max a\\ \hline
 2&K_4&3&296828&3225875456&4476518400\\
 2&D&4&364996&4040234496&4945882112\\
 3&K_4&25&12162693&61439164339200&95626947002368\\
 3&D&37&17328010&84602583948800&106453870723072
\end{array}
$$

The full enumeration reports the numbers of triples and connected triples before the positive count and peak. Its last diagnostic, the maximum magnitude seen during shifting, equals the reported peak in each row.

$$
\begin{array}{cc|r r r r}
 m&G& n & n_{\rm conn} &n_+ & \max P_\alpha\\ \hline
 2&K_4&8&7&674412&3225875456\\
 2&D&8&7&649116&4040234496\\
 3&K_4&216&194&94074104&61439164339200\\
 3&D&216&194&91611872&84602583948800
\end{array}
$$

All 402 connected cases pass. Multiplicities account for the different totals. The agreement of the four peaks is an additional check. The first-zero results in [Watanabe, Theorem C](https://arxiv.org/pdf/2612.02542) do not supply these coefficient signs. The finite computation treats arbitrary positive coupling values but does not extend the sheet bound.
