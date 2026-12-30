# First Lee-Yang zeros under graph suppression and the obstructions at cycle rank five

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A119

We give a closure argument for rooted inversions in the ferromagnetic Ising model. It yields strict first-zero comparison in every nonzero nonnegative direction for every nontrivial finite cover of a graph of cycle rank at most four. It also handles several larger classes. A minimum inversion through rank five would have one of sixteen marked bases. We give additional obstructions on the lift matchings. The general rank-five problem is left open.

## Definitions and provenance

Let $G$ be a finite connected loopless multigraph with couplings $J_e>0$. Count edges with multiplicity. A cover $\pi:H\to G$ assigns one perfect matching of fibers per base edge and copies its coupling. Call the cover nontrivial if some component has at least two sheets. For spins $\sigma_i=\pm1$ set

$$
\begin{aligned}
 F_X(y)&=\sum_\sigma\exp\left(\sum_{e=ij}J_e\sigma_i\sigma_j+i\sum_j y_j\sigma_j\right),\\
 t_X(\lambda)&=\min\{t>0:F_X(t\lambda)=0\},\qquad
 M_{X,j}=-\partial_{y_j}\log F_X .
\end{aligned}
$$

Here $\lambda\ge0$ is nonzero. Put $b=|E|-|V|+1$. [Watanabe, Theorems C and 7.27](https://arxiv.org/pdf/2612.02542#page=79) proves strict comparison for nontrivial covers at $b\le4$ in the uniform direction and weak comparison for general directions. Remark 7.28 explains the barrier at rank five. We use his numbering throughout. [Schubr](https://research.luminaryoddities.org/LO-2026-0437/v/2) studies three-sheeted covers of $K_{3,4}$ in special coupling families, including a fixed-lift fourth-cumulant reduction. That graph has rank six. Our restrictions concern the base graph and permit arbitrary positive couplings and arbitrary sheet number.

We prove

$$
                t_H(\pi^*\lambda)<t_G(\lambda)
$$

for every nontrivial finite cover if $b\le4$, if $G$ is subcubic on seven vertices, or if it is simple, triangle-free and subcubic on eight vertices. The latter case includes the cube and the eight-vertex Mobius ladder, both of rank five. The same holds when successive leaf deletions and degree-two suppressions lead to one of these classes or one in Proposition 7.23. Trivial covers give equality by factorization.

## Inputs from the inversion method

Allow zero couplings in intermediate arguments, equivalently deleting an edge together with its lifts. Let $\mathcal K_X$ consist of $y\ge0$ with $F_X(sy)>0$ for $0\le s\le1$. A rooted inversion is a choice of $y\in\mathcal K_G$, $\pi^*y\in\mathcal K_H$, $y_u=0$ and $\pi x=u$ for which

$$
                     M_{H,x}(\pi^*y)<M_{G,u}(y).
$$

A base is inversion-free if this is impossible for all finite covers and nonnegative couplings. We recall the necessary inputs from [Watanabe, Sections 2 and 7](https://arxiv.org/pdf/2612.02542#page=70).

**Monotonicity.** In the first-zero region each angle is below $\pi/2$. Reducing angles or couplings preserves membership, and weakening couplings cannot increase the magnetizations at fixed angles. We use Lemma 7.1 and the Lee-Yang property for nonnegative directions. For the underlying monotonicity theorem of [Camia, Jiang and Newman](https://arxiv.org/pdf/2207.12247) use the [corrected proof](https://arxiv.org/pdf/2611.09151).

**Descent.** Remark 7.9 allows restriction to the root component. Lemmas 7.10 and 7.11 deduce strict first-zero comparison from absence of inversions. Propositions 7.12, 7.13 and 7.19 and Lemma 7.20 give the following rules. At least three angles are positive. A positive edge from the root to a positive angle can be weakened while retaining an inversion, either reducing the positive support or deleting that edge with support unchanged. If all positive root edges go to one zero-angle neighbor they can be deleted and the root transferred there. Thus minimizing first positive support and then positive edge count on a fixed cover leaves at least two distinct root neighbors, all with zero angle.

**Zero angles.** Lemma 7.14 transfers a root with exactly two positive edges to distinct zero-angle vertices to one of those vertices. By Lemma 7.15 a nonroot zero-angle vertex of degree at most three in the positive graph can be summed out. Each pair of incidences produces an edge between its far ends if distinct. Each new triangle with distinct ends lifts as closed triangles, one per eliminated lift.

**Small bases.** Proposition 7.23 gives inversion-freeness through five vertices, on simple six-vertex graphs, on subcubic six-vertex multigraphs and on triangle-free simple seven-vertex graphs except $K_{3,4}$.

## Suppression with a positive angle

If deleting a leaf or suppressing a degree-two vertex $v$ leads to an inversion-free graph then the original graph is inversion-free. Suppression adds an edge only for distinct ends. Take a minimum inversion on a fixed cover as above. If $v$ is the root, transfer the root first by Lemma 7.14. If $v$ now has zero angle use Lemma 7.15. Missing prescribed edges may be restored with coupling zero and any matching.

Suppose $y_v>0$. There is no positive edge between $v$ and the root. Along $sy$ put $\theta=sy_v$ and let $a,b'$ be the two couplings, using $b'=0$ for a leaf. Define

$$
 f(z)=\arctan(\tanh z\tan\theta),\qquad
 c_\pm=|\cosh(a\pm b'+i\theta)|.
$$

For endpoint spins $\sigma,\tau$ direct substitution gives

$$
\begin{aligned}
 2\cosh(a\sigma+b'\tau+i\theta)
   &=2\sqrt{c_+c_-}\exp(K\sigma\tau+i(p\sigma+q\tau)),\\
 K&=\tfrac12\log(c_+/c_-),\\
 p&=\tfrac12(f(a+b')+f(a-b')),\\
 q&=\tfrac12(f(a+b')-f(a-b')).
\end{aligned}
$$

All three parameters are nonnegative since $f$ is odd and nondecreasing and $|\cosh(z+i\theta)|^2=\sinh^2z+\cos^2\theta$. The real part of $\cosh(z+i\theta)$ is positive. A zero incidence coupling sends no angle to that endpoint, so the root angle stays zero. For distinct ends the matching follows the two-step paths. For identical ends absorb the base loop into a constant but retain edges between different lifts temporarily. Every lift at that site receives both increments, hence fields pull back.

The resulting continuous path $(J'(s),z(s))$ on either graph starts with zero angle and has positive partition function throughout. To check radial positivity, consider

$$
                 \min_{0\le r\le1} F_{J'(s)}(r z(s)).
$$

This continuous minimum starts positive. At its first zero an interior $r$ must be a zero since both endpoints are positive. A small complex disk around it with real diameter inside $(0,1)$ and zero-free boundary would still contain a zero just before that time by Rouche's theorem. All such zeros are real by Lee-Yang, a contradiction. A zero direction gives a positive constant and cannot cause a crossing.

A perturbation of the retained root angle or of its specified lift does not affect the substitution constants. Their logarithmic derivatives are therefore preserved exactly. Removing the temporary intra-fiber edges preserves the region and can only decrease the lifted magnetization. This gives an inversion on a genuine cover of the smaller graph, proving closure.

## Consequences through eight vertices

On six vertices it suffices that at most one vertex have degree over three. In a minimum inversion one of the two distinct root neighbors can be eliminated, leaving at most five vertices.

Consider seven subcubic vertices. A root of positive degree two can be transferred and eliminated, giving at most six subcubic vertices. At degree three with three distinct neighbors, two nonadjacent neighbors can be eliminated successively, since the first elimination does not affect the degree of the second. Pairwise adjacency would close a $K_4$ component. For two edges to $v$ and one to $w$ the nonadjacent case is the same. If adjacent, $v$ has neighbors $u,u,w$ with multiplicity. Eliminating it produces only two further $uw$ edges. Transfer the root by Proposition 7.13 and discard the isolated old root, leaving at most five vertices.

On eight subcubic vertices with no triangles or multiple edges, a degree-two root gives the preceding case. Otherwise its three neighbors are independent and all can be removed. For $b\le4$ repeatedly use suppression. The rank cannot increase and any remaining graph of minimum degree three has

$$
 |V|\le\sum_j(\deg j-2)=2b-2\le6.
$$

Equality at six forces a cubic graph. The small bases theorem and closure prove the claimed results by Lemma 7.11.

For all these bases every lift also satisfies $M_{H,x}(\pi^*y)\ge M_{G,\pi x}(y)$ in the common first-zero region. Lower the corresponding angle and its lifts to zero, then increase them together. The derivative of the base $\arctan M$ is one. The lifted derivative is

$$
  1+\frac{\sum_{x'\ne x,\ \pi x'=\pi x}
       \operatorname{Cov}_{i\pi^*y}(\sigma_x,\sigma_{x'})}{1+M_{H,x}^2}.
$$

The cross terms are nonnegative by Lemma 2.19 and positive within a positive connected component by the two-point term at zero and the nonnegative Taylor series. This uses the argument of Section 11. The comparison is strict at a positive angle on a nontrivial component. Radial integration gives $F_H(\pi^*y)/F_H(0)\le(F_G(y)/F_G(0))^{\deg\pi}$, strictly for nonzero $y$ and a nontrivial cover.

## A minimum inversion at rank five

Suppose an inversion exists at rank at most five. Restrict to positive edges and the root component and minimize $(b,n,|\operatorname{supp}y|)$ lexicographically, with $n=|V|$. We must have $b=5$. Deleting an edge and keeping the root component lowers rank or vertex count, and reducing support without an edge deletion also lowers the tuple. Thus the local minimality rules apply. The suppression proof rules out degrees below three, even if new angles become positive. Hence

$$
      6\le n\le8,\qquad \sum_v(\deg v-3)=8-n .
$$

Every trivalent neighbor $v$ of the root has three distinct neighbors, all of angle zero. Repeated ends would allow elimination of $v$ with at most two new edges and lower the tuple. For distinct ends suppose one has positive angle, say $p$. Eliminating $v$ produces a new triangle containing $up$, increasing rank by one. Apply Proposition 7.12 to that edge. Its deletion restores rank five on fewer vertices, since the other sides still connect its ends. If it remains positive, support decreases. We can then restore the star.

Indeed on a triangle with positive couplings $K_{ij}$ put $k_{ij}=\tanh K_{ij}$ and write $r_{ij}$ for the zero-field pair moment on this isolated triangle. For distinct $i,j,k$,

$$
\begin{aligned}
 r_{ij}&=\frac{k_{ij}+k_{ik}k_{jk}}{1+k_{ij}k_{ik}k_{jk}},\\
 r_{jk}-r_{ij}r_{ik}
 &=\frac{k_{jk}(1-k_{ij}^2)(1-k_{ik}^2)}
          {(1+k_{ij}k_{ik}k_{jk})^2}>0 .
\end{aligned}
$$

A zero-field star with $\tanh J_i=\sqrt{r_{ij}r_{ik}/r_{jk}}\in(0,1)$ has the same three boundary moments. These determine the spin-flip invariant boundary law by expansion in products of spins. The boundary weights thus agree up to a positive scalar for every boundary configuration. Only the three specified edges are replaced. Their triangle closes in each lift and changing couplings or boundary fields did not alter matchings. The new center has angle zero. Restoring the star preserves radial positivity and root derivatives and reduces support at the original rank and size. This contradiction proves the neighborhood restriction.

## The sixteen marked bases

Write $u$ for the root. We show there are exactly three positive sites $p,q,r$. Write $T(a)$ for the edges $ap,pq,pr,qr,qr$. They are forced whenever these three cubic sites have just one external edge at $a$.

**Six vertices.** A trivalent root neighbor could be removed to leave five vertices. Hence the two distinct neighbors $a,b$ both have degree four and all other vertices degree three. The only zero sites are $u,a,b$. Name them so $ua$ occurs twice and $ub$ once. Let $c$ be the multiplicity of $ab$, $A,B$ the multiplicities from $a,b$ respectively to $(p,q,r)$, and $D$ those on $(pq,pr,qr)$. Three digits represent three counts.

$$
\begin{array}{c|ccc}
 c&A&B&D\\ \hline
 0&110&003&200\\
 0&110&102&101\\
 0&110&111&011\\
 0&110&201&002\\
 0&200&021&011\\
 0&200&111&002\\
 1&100&011&111\\
 1&100&020&021\\
 1&100&110&012\\
 2&000&100&112
\end{array}
$$

To reproduce the table take $0\le c\le2$, sums $2-c,3-c$ for $A,B$, and sort the columns $(A_i,B_i)$ in descending lexicographic order. With $(x,y,z)=3\mathbf1-A-B$ nonnegative, require $D=(x+y-z,x+z-y,y+z-x)/2$ integral and nonnegative. Discard the disconnected choice $(1,100,200,003)$.

**Seven vertices.** One site $a$ has degree four. If it were the root, some edge would repeat at a cubic neighbor because there are at most three other zero sites. Hence the root is cubic. With three distinct neighbors there are exactly four zero sites. At least two neighbors are cubic and each must join all three other zero sites. Thus the four sites form $K_4$. To avoid a closed component $a$ is one of those neighbors. Complete by $T(a)$.

With two neighbors the repeated edge must be $ua$. The other neighbor $b$ must also join $a$ and one new zero site $d$. The starting edges are $ua,ua,ub,ab,bd$. If $ad$ occurs add $T(d)$ after that edge. Otherwise the remaining one incidence at $a$ and two at $d$ go to positive vertices. Use the three rows with $c=1$ in the table, with $A,B$ now referring to $a,d$ and no $ad$ edge. This gives five choices in total.

**Eight vertices.** All sites are cubic. The three distinct root neighbors must have zero-angle neighbors only. Without a fifth zero site these four sites close a component. With the fifth site $d$, the induced graph of the three neighbors has minimum degree one and cannot be a triangle. It is a path $a,b,c$. Its endpoints join $d$. The edge list is $ua,ub,uc,ab,bc,ad,cd$ and $T(d)$.

## Restrictions on the matchings

These graphs are necessary candidates only. Three further tests apply to a minimum inversion.

First, two parallel edges cannot induce the same matching on the chosen connected cover, since merging them lowers rank. Nor can a triangle close on every sheet. The triangle-to-star replacement above then reduces rank by one, leaves any fields on the old vertices and preserves the inversion with its original root.

Second, if the root has two edges to $a$ and one to $b$, the two edges to $a$ must have different endpoints already at the specified lift $x$. Otherwise the conditional mean of its spin and that of the base root have identical two-variable formulas. Explicitly, use the summed coupling $J_a$ and the coupling $J_b$, put $t_i=\tanh J_i$ and write the mean as

$$
 \frac{t_a(1-t_b^2)\sigma_a+t_b(1-t_a^2)\sigma_b}
      {1-t_a^2 t_b^2}.
$$

This algebraic identity survives imaginary fields elsewhere. Positivity of both coefficients transfers an inversion to one of the two zero-angle neighbors. The old root can now be eliminated. With repeated ends there are at most two new edges, decreasing the minimal tuple. Coincidence at the other lifts is unnecessary.

Third, in every case containing $T(d)$, using the appropriate attachment site in place of $d$, the cover must be nontrivial on **both** sides of the bridge $dp$. Call the zero side $X$ and the positive side $Y$. If $X$ lifts trivially, eliminating its copies changes the partition function by a constant. Conditional on the spin at $p$, the root has mean $\rho\sigma_p$ with the same positive correlation $\rho$ upstairs and downstairs. An inversion would therefore be a magnetization reversal at $p$ on the cover of $Y$. Lower its angle to zero and use Proposition 7.19 with at most two remaining positive sites. The derivative argument above restores the angle without a reversal.

If $Y$ lifts trivially, sum out the copies of $Y$ including the interaction across the bridge. At a fixed spin $s$ of $d$ this gives

$$
 (\cosh J_{dp})F_Y(y)\left(1+i s\tanh J_{dp}\,M_{Y,p}(y)\right).
$$

The isolated $Y$ is in the first-zero region by deletion. The last factor is a positive modulus times a phase with nonnegative angle at $d$. Along the radial path this yields a continuous one-site field starting at zero on $X$ and its cover. The radial positivity argument in the suppression proof applies. The root differs from $d$ in every listed tail case, so its derivative is unchanged. A one-site field cannot produce an inversion by Proposition 7.19. This proves the third restriction.

## Sufficient fourth-order test

Let $c_X(i,j,k,l)$ be the negative zero-field fourth cumulant. On each remaining case it would suffice to prove

$$
 \sum_{\pi i=p,\ \pi j=q,\ \pi k=r} c_H(x,i,j,k)\ \ge\ c_G(u,p,q,r)
$$

for every relevant choice of positive couplings and specified lift. Indeed in the expansion of Lemma 7.18 used in Proposition 7.19 the only four-point block containing the initial root is the entire set $\{u,p,q,r\}$. Subsequent sets omit $u$ and need only the known two-point inequalities.

A sum over the whole first fiber would suffice only with additional justification, for instance transitivity of the deck action there. The [companion note PC-ESP-01-A117](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A117/paper.md) and [companion note PC-ESP-01-A118](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A118/paper.md) handle some covers by global symmetries. The first-zero comparison alone does not imply a coefficientwise comparison.

## Reproduction

Run the following command in the code directory.

```
python -B rank-five.py
```

The program distributes the excess $8-n$ among all vertices and enumerates edge multiplicities with the resulting degrees. It tests connectedness, the zero-angle root-neighbor conditions and the trivalent neighborhood restriction. Canonical edge lists minimize over permutations preserving the root and the two angle classes. For $n=6,7,8$ the numbers with exactly three positive angles are respectively $10,5,1$. There are none with more. An independent encoding of the displayed lists must agree as sets. No lift matchings or continuous parameters are tested by this enumeration.
