# When component ordering fails in a recursive slice

Yang-Guang Yang  /  [PC-ESP-01-A006](README.md)  /  [ORCID](https://orcid.org/0000-0001-9236-7544)


## The issue

Let $E$ be a set of four distinct positive integers. Write $J_{6,E}(H)$ for the number of pairs of ordered six-tuples of positive integers bounded by $H$ whose degree-$e$ sums agree for all $e\in E$. One approach to bounding the contribution from pairs that differ by more than a permutation cuts an algebraic variety by successive auxiliary equations. A component used in a local branch must sometimes be an irreducible component of the entire intersection. Checking proper intersection only among siblings does not supply that property.

We give a counterexample to this step, followed by a sufficient condition. Neither statement supplies the needed height bounds or proves a power saving for $J_{6,E}$.

## A counterexample in affine four-space

Work over any algebraically closed field with affine coordinates $x,y,z,w$. The first equation $xy=0$ has irreducible components $T_1=V(x)$ and $T_2=V(y)$. Process $T_1$ first. The equation $z=0$ cuts each parent properly and gives the two planes

$$
 S_1=V(x,z),\qquad S_2=V(y,z).
$$

In the first branch the additional equation $y=0$ cuts $S_1$ properly. The line $C=V(x,y,z)$ is its only component. But the global ideal satisfies

$$
 (xy,z,y)=(y,z).
$$

The global intersection is the irreducible plane $S_2$. The line $C$ is a proper closed subset of it. Nothing in this example is caused by nilpotents or by field extension. The missed plane belongs to the parent yet to be processed, so discarding points on previously processed siblings cannot fix the failure.

## A sufficient condition

**Proposition.** Let $X$ be a finite union of irreducible closed subvarieties of dimension at most $d$ in an affine variety over an algebraically closed field, with $d\ge1$. Let $C$ be an irreducible closed subset of dimension $d-1$ inside $X\cap V(f)$. If no dimension-$d$ component of $X$ containing $C$ is contained in $V(f)$, then $C$ is an irreducible component of $X\cap V(f)$.

**Proof.** A component $Z$ of $X\cap V(f)$ containing $C$ lies inside some component $T$ of $X$ because $Z$ is irreducible. If $\dim T<d$, then $\dim Z\le d-1$. If $\dim T=d$, then $T$ contains $C$ and the hypothesis makes $T\cap V(f)$ a proper closed subset of $T$. Its dimension is at most $d-1$, again giving $\dim Z\le d-1$. Since $C\subseteq Z$ and both have dimension $d-1$, irreducibility forces equality.

The hypothesis can be checked globally by ensuring that $f$ does not vanish identically on any maximal-dimensional component of the current intersection. Alternatively, the branch can be defined by its own equations before the next cut. The second option requires a bound on the equations used at the restart. The example shows why one cannot charge only for the selected branch while certifying component status against a larger equation set.

## Reproducible check and scope

The accompanying program tests divisibility of monomial generators in both directions, certifying equality of the two ideals in the example. The strict containment is witnessed by $(1,0,0,0)$ on the plane. The proposition uses the dimension characterization by chains of irreducible closed subsets, as in the [Stacks Project, Dimension](https://stacks.math.columbia.edu/tag/0054). This note concerns the logical step in an auxiliary slicing argument. No counterexample to the equal-powers asymptotic is asserted.
