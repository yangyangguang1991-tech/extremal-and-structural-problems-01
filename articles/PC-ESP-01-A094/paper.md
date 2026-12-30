# A proposed exact formula for three-color restricted Schur numbers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A094

We give a finite certificate for the three-color restricted Schur threshold with two distinct summands. The same certificate works for every integer $k\ge3$. Its key feature is that two unrelated polynomial vertices may specialize to the same integer. Only the two addends of an edge must remain different.

## Result and attribution

Color $[n]=\{1,\ldots,n\}$ with three colors. A solution has the same color on all $k$ positive addends and their sum. Count distinct values on the left. For every $k\ge3$ the least forcing length is
$$
 N=k^3+3k^2+2k-2
$$
under each of three conditions. One may require at least two distinct addends, exactly two distinct addends, or the fixed pattern $(k-1)x+y=z$ with $x\ne y$.

[Collier Gaiser, Question 6.2](https://arxiv.org/pdf/2608.08789#page=12) asked about a smaller eventual value. The [trureturing seven-block coloring](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/RestrictedSchur/RestrictedSchur.html) refutes that value. Its [problem record](https://www.trureturing.org/research/gaiser-restricted-schur-three-colours/) reports exact computations for the two-value restriction for $3\le k\le9$. We use that construction below and check that it excludes the broader condition. The symbolic polynomial method appears in [Chang, De Loera and Wesley, Lemma 4.5](https://arxiv.org/pdf/2210.03262#page=12). With $m=k+1$, their Theorem 1.2 gives $k^3+2k^2-2$ for the equation allowing equal addends. [Khamseh and Safareh](https://arxiv.org/abs/2611.01714v2) give a 33-polynomial proof of that result. The unrestricted result does not force distinct inputs. Our contribution here is a proposed uniform certificate for the distinct case. No priority claim is made.

## Lower bound

Put $A=k^2+k$, $B=k^2+2k$, $G=kB$ and $H=G+k^2+k-2$, so $N=H+k$. Following the cited seven-block construction, color the following integer intervals in order.
$$
 \begin{array}{c|c@{\qquad}c|c}
 {}[1,k]&\mathrm{red}&[k+1,A]&\mathrm{blue}\\
 {}[A+1,B-1]&\mathrm{red}&[B,G]&\mathrm{green}\\
 {}[G+1,G+k-1]&\mathrm{red}&[G+k,H]&\mathrm{blue}\\
 {}[H+1,N-1]&\mathrm{red}&&
 \end{array}
$$
Suppose at least two addend values occur. A green sum is at least $G+1$. A blue sum using only the first blue interval lies between $A+1$ and $kA<G+k$. With a late blue term the sum is at least $G+k+(k-1)(k+1)=H+1$.

Red terms confined to the first block sum into $[k+1,k^2]$. Using the first and third blocks with at least one term in the third gives a sum in $[B,k(B-1)]$. A last-block term forces at least $N$. Two terms from the fifth block exceed $N-1$, as does a term from the fifth together with one from the third since $G+1+A+1+k-2=N+2$. One fifth-block term and all other terms from the first give a sum between $G+k$ and $G+k^2-1$, entirely blue. These cases exclude a monochromatic sum.

## A single finite hypergraph

Use coefficient vectors for $P=aX^3+bX^2+cX+d$, with $a\in\{0,1\}$ and $b,c,d\in[-3,3]\cap\mathbb Z$. Retain a vertex precisely when $1\le P(k)\le N(k)$ at $k=3,4,5,6,7$. These tests suffice. Both endpoint polynomials are in the initial set. For two different vectors with difference of degree $h$, the leading term at $k\ge7$ has magnitude at least $k^h$ and the remaining terms have total magnitude at most $6\sum_{i<h}k^i\le k^h-1$. Hence order is fixed from seven onward.

Make an edge from $P,Q,R$ when $P$ has degree at most two, $R=(X-1)P+Q$ identically, and $P(k)\ne Q(k)$ for $k=3,4,5,6$. The latter condition implies $P\ne Q$, so the order argument also keeps them distinct for all larger integers. The third value strictly exceeds both. Thus any coloring on $[N(k)]$ avoiding the fixed pattern pulls back to a coloring of the vertices with no monochromatic edge. Coincidences between vertices of different edges merely impose extra equalities on that coloring.

There are $463$ vertices and $6837$ edges. The generator uses coefficient arithmetic. The verifier reconstructs the vertices by a different enumeration. Each number $1,\ldots,502$ has unique three low balanced base-seven digits in $[-3,3]$, obtained by successive reduction modulo seven, and the remaining quotient is zero or one. The number is $P(7)$. This recovers all possible vertices before the other four tests. For the edge identity the verifier evaluates at $1000$. In $(X-1)P+Q-R$ all coefficient magnitudes are at most twelve, including a possible quartic term. A nonzero polynomial of this kind cannot vanish at $1000$, by dividing by its smallest power of $X$ and reducing modulo $1000$. All evaluated integers are below $2^{53}$ in absolute value.

## Exhaustive certificate

Initially each vertex has the three colors as its domain. Whenever two vertices of an edge have the same singleton domain, remove that color from the third. An empty domain closes a branch. A deletion is forced in every extension. After propagation a branch vertex with at least two available colors is selected. Each permitted color is tried in turn, up to permutation of unused colors. The first explicit choice may be fixed to the first color. Until a second color is chosen the two unused colors remain interchangeable, since propagation can remove only the first color. After that the verifier allows all three.

The included tree is in preorder. A nonnegative integer selects the next vertex by zero-based index. A negative one requires an actual contradiction under propagation. The verifier reconstructs the number of children from the domains and the color symmetry. It checks every child and the end of the list, using a stack in place of the generator's queue. It finds $24972$ records, including $12508$ contradictory leaves. By induction on the tree, no proper three-coloring exists. This proves the fixed-pattern upper bound, and inclusion of the three solution classes proves the common threshold.

## Reproduction

The two Node.js programs use built-in modules. Run the verifier against the stored certificate for a short check. Run the generator to reproduce the entire tree. The code directory includes both outputs. The certificate verifies the finite obstruction. The order argument and the seven-block computation give its connection with every positive parameter in the stated range.

## Independent obstruction search

A separate calculation checks the upper bound without using the stored tree. It represents each polynomial by its values at the five consecutive integers $3,4,5,6,7$. For every ordered pair whose values differ at all five points, it forms the five values of $(X-1)P+Q$. If this vector belongs to a retained vertex $R$, then $(X-1)P+Q-R$ has five distinct roots and degree at most four. It vanishes identically. The vanishing of its degree-four coefficient also forces $P$ to have degree at most two. The order argument applies to every such triple.

The search identifies the same 463 vertices and 6,837 triples. The triples stay distinct when their vertices are sorted. Only the initial choice is fixed by color symmetry. Every subsequent split visits all colors left in that domain. When two vertices of a triple have the same forced color, the third loses it. Each new singleton enters the propagation queue. A conflict closes a branch. At every stable node, the next vertex is chosen by weighting the incident triples according to the sizes of the neighboring domains. The weights affect only the order of the branches.

Each recursive step fixes a previously unfixed vertex. If a complete assignment survived propagation, the program would check all triples and stop with an error. Instead, it visits 38,219 internal nodes and finds 38,242 contradictions at a maximum branching depth of 54. Induction from the leaves proves the obstruction independently of the original branching list.

## Scope of the conclusion

The two computations certify a finite statement about colorings of polynomials. The five-point identity test, the bound on coefficient differences and the separation of the two addends are all needed to transfer that statement to arbitrarily large integers. The lower coloring then gives equality. No assertion about the minimum possible number of polynomials or the uniqueness of extremal colorings is required.
