# Coefficient periods, face indices and periodic functions of convex rational polytopes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A010

We characterize the periodic parts of Ehrhart coefficients of full-dimensional convex rational polytopes after a common positive integer scaling. The leading coefficient must be constant. The next coefficient is constrained by a cone of fractional-part functions, for which we give a finite rational test. All lower periodic parts can be prescribed independently. Compatible face indices and finite lattice symmetries can also be imposed. The ordinary polynomial part is left free. [Luca Blanchi, Theorem 1 and Proposition 5](https://hexagonmath.org/2612.03939v1) gives the period and index classification and a fractional-part realization. Here we study the periodic functions themselves.

## Statement and context

Write $L_P(k)=|kP\cap\mathbb Z^n|$ for positive integers $k$. Ehrhart's theorem writes it as $\sum_{i=0}^n c_i(k)k^i$ with rational periodic coefficients. These are unique by polynomial comparison in each class of a common period. The index of a face is the least positive dilation for which the dilated affine hull meets the lattice. Write $m_i$ for the least common multiple of all indices of $i$-faces.

**Realization theorem.** Fix $n\ge2$, rational periodic functions $f_0,\ldots,f_n$ and $F(k)=\sum_i f_i(k)k^i$. There exist a full-dimensional convex rational polytope $P$, a positive integer $N$ and an ordinary rational polynomial $Q$ such that

$$
                 L_P(k)=N F(k)+Q(k)
$$

if and only if $f_n$ is constant and, for rational $b,r_j$ and positive rational $w_j$ in a finite, possibly empty sum,

$$
                f_{n-1}(k)=b-\sum_j w_j\{kr_j\},
                \qquad \{x\}=x-\lfloor x\rfloor .
$$

If $p_i$ is the least positive period of $f_i$, the possible simultaneous face indices are precisely

$$
 p_n=m_n=1,\qquad m_{i+1}\mid m_i,\quad p_i\mid m_i\ (0\le i<n),
 \qquad p_{n-1}=m_{n-1}.
$$

One may require invariance under any fixed finite subgroup $\Gamma$ of $\mathrm{GL}_n(\mathbb Z)$. Scaling by $N$ and addition of $Q$ preserve the least periods.

[McAllister and Rochais](https://doi.org/10.37236/6059) ask about period sequences and supply convex examples with only the degree-one period potentially nontrivial. See [Section 1 and Theorem 1.3](https://arxiv.org/pdf/2601.22992#page=3). [McAllister, Theorems 1.1 and 1.2](https://arxiv.org/pdf/2002.03257) realizes arbitrary periods at degrees zero and one in the convex case and arbitrary sequences for polytopal balls allowing nonconvexity. [Beck, Sam and Woods, Theorems 1 and 3](https://arxiv.org/pdf/math/0702242) record McMullen's index divisibility and prove equality for the second leading coefficient. The [companion note PC-ESP-01-A003](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A003/paper.md) shares the convex assembly, cancellation devices and period conclusion. Here we extend these arguments to arbitrary periodic coefficient data up to the equivalence above.

## Necessary conditions and the facet formula

For a rational affine subspace $x+V$, the integers $a$ for which $ax+V$ meets the lattice form a nonzero subgroup. Containment of faces therefore gives divisibility of indices in the reverse direction. Every positive-dimensional face has a facet. This gives $m_{i+1}\mid m_i$. Full dimension gives $m_n=1$. The leading coefficient is volume and the other period restrictions follow from the cited theorems.

For a facet $G$ write $a_G\cdot x\le b_G$ with primitive integral outward normal, and $v_G=\operatorname{vol}_{n-1}(G)/\|a_G\|$. The familiar formula, see [Machado and Robins, Theorem 6.3](https://arxiv.org/pdf/1912.08017#page=23), is

$$
             c_{n-1}(k)=\sum_G v_G(1/2-\{kb_G\}).
$$

The kernel lattice of $a_G$ has covolume $\|a_G\|$, since adjoining an integer vector of pairing one gives a lattice basis with transverse height $1/\|a_G\|$. Thus $v_G$ is rational by rational coordinates in that lattice basis.

Here is a direct verification including integral boundary layers. For a uniform random point $W$ of the centered unit cube, tiling gives

$$
 L_P(k)-k^n\operatorname{vol}(P)=
 \sum_{y\in\mathbb Z^n}\big({\bf1}_{y\in kP}-\Pr(y+W\in kP)\big).
$$

Only a bounded boundary band contributes. Fixed-width neighborhoods of faces of codimension at least two contain $O(k^{n-2})$ lattice points by enlarging them by a unit cube. Away from these neighborhoods a contributing cube meets just one supporting constraint locally, since the finitely many nonparallel supporting planes have fixed angles and parallel ones separate linearly. On each of the boundedly many relevant levels $a_G\cdot y=m$, the number of points projecting into the facet is $v_G k^{n-1}+O(k^{n-2})$ uniformly in the translated lattice. Tile that plane by fundamental cells and estimate its bounded boundary band. With $h=kb_G$, summing the half-space errors over integer levels gives

$$
 \lfloor h\rfloor-\mathbb E\lfloor h-a_G\cdot W\rfloor=1/2-\{h\}.
$$

Indeed $a_G\cdot W$ has mean zero and is uniform modulo one by conditioning on all but a nonzero coordinate. Comparing powers on each residue class proves the formula and the necessary condition. In the positive sum the maximum occurs at zero, and recurs precisely at common multiples of the reduced denominators. Their least common multiple is the period.

## Deciding the facet condition

Given one period of $f=f_{n-1}$ of length $q$, put $g(k)=f(0)-f(k)$. Only denominators $d>1$ dividing $q$ can occur, by the maximum argument. For each $d>2$ let $U_d$ contain one representative from each opposite pair of units. Solve the following two systems rationally over $k\bmod q$.

$$
\begin{aligned}
 g(k)+g(-k)&=\sum_{1<d\mid q} W_d{\bf1}_{d\nmid k},\\
 g(k)-g(-k)&=\sum_{\substack{d\mid q\\d>2}}\sum_{a\in U_d}
 B_{d,a}\big(\{ak/d\}-\{-ak/d\}\big).
\end{aligned}
$$

Each system has at most one solution. For the first, $k=1$ gives the total and substitution of the divisors of $q$ recovers the sums over divisors, then the individual weights. For the second use the cotangent independence theorem of Okada, as stated in [Gun, Kandhil and Philippon, Theorem 19](https://arxiv.org/pdf/2212.00366#page=6). For $d>2$, $\xi=\exp(2\pi i/d)$ and $V_b=1/(1-\xi^b)$, the numbers $V_b-V_{-b}=i\cot(\pi b/d)$ for units modulo sign are independent over the rationals.

In a rational dependence choose the largest denominator with a nonzero coefficient. At frequency $\xi^k$ of that exact order only this denominator contributes. The coefficient of $\{ak/d\}$ is $-V_{-a^{-1}}/d$, by permuting the residues and differentiating a geometric sum. Subtracting the opposite function thus gives $(V_{a^{-1}}-V_{-a^{-1}})/d$. Inversion permutes the pairs up to sign, contradicting independence.

The criterion is consistency of both systems together with

$$
                  W_d\ge\sum_{a\in U_d}|B_{d,a}|
$$

for each $d$, using an empty sum for $d=2$. Indeed $W_d$ is total weight and $B_{d,a}$ is the difference of two opposite weights. Conversely assign the positive and negative parts to the corresponding two positions, then distribute any surplus equally on one opposite pair. At two give all the weight to the sole residue. The even and odd parts now agree, recovering $g$ exactly. Omit zero weights.

For example, the period-five list $(0,-1,-7,-13,-19)/25$ has its maximum at zero. It is $-\{k/5\}+\{4k/5\}/5$, so $W_5=4/5$ while the absolute difference is $6/5$. This excludes it despite the maximum condition.

## Convex assembly

A cap in coordinates $(x,z)\in\mathbb R^{n-1}\times\mathbb R$ is a full-dimensional rational polytope defined by $z\ge0$ and finitely many other inequalities $a\cdot(x,z)\le b$. Require a lattice base in $z=0$ of dimension $n-1$ containing zero, and a common strict direction $v$ with $v_z<0$ and $a\cdot v<0$ in all the other inequalities. Write $\equiv$ for equality modulo an ordinary rational polynomial in $k$.

For any finite list of caps $C_s$ one can place disjoint copies at lattice vertices so that their union with a lattice polytope $K$ is convex and $\Gamma$-invariant, meets $K$ exactly along the respective bases and satisfies

$$
                  L_P\equiv |\Gamma|\sum_s L_{C_s}.
$$

To verify the placement, any nonempty open cone defined by strict homogeneous inequalities contains a lattice basis. Take a primitive lattice point in it, extend it to a basis and add sufficiently large multiples of the first vector to the others. The same applies in the dual lattice.

Choose a full-dimensional invariant lattice polytope $S$ with sufficiently many free vertex orbits. Average a positive inner product over $\Gamma$. On its unit sphere take points in distinct free orbits, including $n+1$ affinely independent representatives. Proper fixed subspaces and finitely many points cannot cover an open part of this sphere, since $n\ge2$. Strict convexity exposes every selected point in the finite orbit union. Perturb representatives rationally and propagate by the group, preserving exposure, independence and freeness. Clear denominators and take the hull.

Assign a distinct orbit representative $v_s$ to each cap. The integral covectors strictly positive on all other vertex differences $w-v_s$ can be chosen as a lattice basis by strict exposure and the cone observation. In the dual vector basis all differences have strictly positive coordinates. Let $U_s$ be the unimodular map taking a strict direction basis of the cap to that vector basis. Place the copies by

$$
               T_{s,\gamma}(y)=M\gamma v_s+\gamma U_s y
               \qquad (\gamma\in\Gamma).
$$

In the local coordinates of one placement the other vertices of $MS$ and all vertices of other caps have the form $M U_s^{-1}(w-v_s)+O(1)$ with $w\ne v_s$. For a large common integer $M$ they lie strictly below the base and strictly satisfy every other cap inequality. The vertex at the placement belongs to its base.

Form the hull $P$ of $MS$ and all the copies. In each placement all inequalities other than $z\ge0$ hold on $P$, so its portion at $z\ge0$ is exactly that cap. Remove the portions $z>0$ at every placement to obtain $K$, which contains $MS$. A vertex of $K$ off the cutting planes comes from $MS$. A vertex on one plane belongs to the vertices of its lattice base since the other cuts strictly miss it. Thus $K$ is a lattice polytope. Positive integral dilations respect the decomposition, and the counts for $K$ and the subtracted bases are ordinary polynomials. This proves the assembly assertion.

## Counting the caps

Choose $p\ge2$, a positive $D$ coprime to $p$ and widths $u_j\in\{0,1\}$ for $1\le j<n$. The ordinary cap has nonnegative coordinates and

$$
                     pz+\sum_j(x_j-u_j)_+\le D.
$$

On a zero-width axis one may use $d x_j$ instead of $x_j$ for any positive divisor $d$ of $D$. Also allow one special zero-width axis of cost $x_j/3$, or of cost $(p-1)|x_j|$ with its sign free, requiring $p-1\mid D$ in the latter case. All costs except possibly $x_j/3$ are integral on lattice points of a dilate.

For the strict direction use one on nonnegative horizontal coordinates, zero on a signed coordinate and a sufficiently negative last component. Indeed the piecewise affine budget is a finite maximum of affine expressions each having the same positive coefficient of $z$. With $U=\prod_j[0,u_j]$ the section at height $z$ is $U+(D-pz)R$ where $R$ is the convex hull of zero and the axis endpoints $e_j$ for ordinary coordinates, $e_j/d$ for the modified ones, $3e_j$ or $\pm e_j/(p-1)$ for the special ones. This follows by separating each free width from its excess. The cap is the hull of its lattice base and $U$ at height $D/p$. Every nonempty face of the top has index $p$ by the reduced height and integrality of its horizontal vertices. The top has dimension $\sum_j u_j$.

Put $A_d(t)=1/(1-t^d)$ and $A=A_1$. In a $k$-fold dilate the horizontal costs have generating functions

$$
  u_jk+A,\qquad A_d,\qquad
  B=1+3t/(1-t),\qquad H=\frac{1+t^{p-1}}{1-t^{p-1}}.
$$

An ordinary axis has $ku_j+1$ zero-cost values and one choice per positive cost. The cost $x/3$ may be rounded upward since all other costs and the budget are integral. It gives three choices at each positive rounded cost. The signed coordinate gives two at positive multiples of $p-1$. Denote the chosen functions by $F_j$. Including slack and summing heights gives

$$
 L_C(k)=[t^{Dk}]\frac{A(t)\prod_j F_j(t;k)}{1-t^p}
 \equiv\frac1p\sum_{\substack{\zeta^p=1\\\zeta\ne1}}
       \zeta^{-Dk}A(\zeta)\prod_j F_j(\zeta;k).
$$

For fixed formal $k$ the generating function is proper. Each nontrivial $p$th root gives a simple denominator factor, with its numerator allowed to vanish. The other poles are $D$th roots of unity and give ordinary polynomials since $\rho^{-Dk}=1$. The sums are rational by Galois invariance.

At every nontrivial $p$th root, $B=3A-2$, $H=1-2A$. Hence $B+2H=-A$. More generally if $d'\equiv-d\pmod p$ is positive and $d,d',p-1$ all divide $D$, then

$$
              A_d+A_{d'}=1,\qquad -A_d=A_{d'}+2B+3H.
$$

These identities replace negative occurrences by counts of actual caps with positive integer multiplicities. Use them on only one axis per cap.

## Isolating coefficients and spanning their values

Vary the first $i$ widths over subsets $S\subseteq\{1,\ldots,i\}$ with sign $(-1)^{i-|S|}$, making the axes in $S$ of width one. The product difference contributes exactly $k^i$ by $(k+A)-A=k$. With $D=p-1$ and other axes ordinary, every negative occurrence has a zero-width axis on which to use $B+2H=-A$. The result is

$$
 k^i g_{n-i,p}(k),\qquad g_{\ell,p}(k)=
  \frac1p\sum_{\substack{\zeta^p=1\\\zeta\ne1}}\frac{\zeta^k}{(1-\zeta)^\ell}.
$$

A primitive frequency has nonzero coefficient, so its period is exactly $p$. This already gives arbitrary least periods at all $i<n$ by adding the desired groups. Use no cap at a constant coefficient.

For $i\le n-2$ give the remaining $n-1-i$ axes costs $d_j x_j$ and use the general sign replacement on one of these axes, which is always available. Either sign of the entire expression

$$
 \frac{k^i}{p}\sum_{\substack{\zeta^p=1\\\zeta\ne1}}
       \zeta^{-Dk}A_1(\zeta)\prod_{j=1}^{n-1-i}A_{d_j}(\zeta)
$$

is possible. We choose $D$ only after specifying all necessary divisors. Put $\xi=\exp(2\pi i/p)$. For arbitrary units $a_0,\ldots,a_{n-1-i}$ modulo $p$, choose $d_j\equiv a_j a_0^{-1}$ and $D\equiv-a_0^{-1}\pmod p$. Requiring divisibility by all the $d_j$, the needed complements and $p-1$ is compatible, since their least common multiple is coprime to $p$. The unique root with $\zeta^{-D}=\xi$ is $\xi^{a_0}$. The coefficient of $\xi^k$ in the periodic multiplier of $k^i$ is therefore

$$
                   \frac1p\prod_{j=0}^{n-1-i}(1-\xi^{a_j})^{-1}.
$$

Products of any fixed length $\ell\ge2$ of these reciprocal factors span $\mathbb Q(\xi)$ over $\mathbb Q$. At $p=2$ this is immediate. Otherwise write $V_a=(1-\xi^a)^{-1}$ and $W_a=V_a-V_{-a}$. Okada's theorem above gives $\varphi(p)/2$ independent elements of the negative eigenspace of conjugation. Multiplication by one nonzero $W_b$ interchanges the two eigenspaces bijectively, so both have that dimension. Thus the $W_a$ span the negative space and the $W_aW_b$ span the positive one. Use $V_a+V_{-a}=1$ to pad each product to the required length.

For a rational-valued periodic function $f_i$ of period $q$, the coefficient at frequency $\xi^k$ of order $p\mid q$ is $q^{-1}\sum_{k=0}^{q-1}f_i(k)\xi^{-k}\in\mathbb Q(\xi)$. Its conjugates give every frequency of that order. Work down the divisors of $q$ larger than one, in decreasing order. At each step rational combinations match one primitive coefficient and hence all its conjugates. The only other affected frequencies have orders properly dividing $p$. The remainder at the end is constant. Signs are available and rational multiplicities can be cleared together. All top dimensions used here are at most $i$ and their indices divide $q$.

## Finishing the construction

For $-\{kr_j\}$ let $p>1$ be its reduced denominator, skipping integral $r_j$. Take $D/p\equiv r_j$ modulo one and $p-1\mid D$. Difference all $n-1$ axes. Every negative occurrence still has a zero width and uses $B+2H=-A$. The nonconstant part of the resulting multiplier of $k^{n-1}$ agrees with that of $-\{Dk/p\}$ by the coefficient identity

$$
              [t^{Dk}]\frac{1}{(1-t)(1-t^p)}=\lfloor Dk/p\rfloor+1.
$$

The pole at one contributes an ordinary polynomial. Use the given positive weights and clear all denominators jointly with those of the lower terms. The assembly repeats every contribution $|\Gamma|$ times, absorbed in $N$.

To prescribe $m_j>1$ at $j\le n-2$, add one ordinary cap with $p=m_j$, $D=p-1$ and exactly $j$ positive widths, plus the three caps realizing its negative by the first sign identity. This changes only an ordinary polynomial. The degree $n-1$ construction already has top indices with least common multiple $p_{n-1}$ in dimension $n-1$ whenever that period is nontrivial.

Each cap top remains exposed globally by its own height. Any face meeting $K$ contains a lattice point because its intersection with $K$ is a face of $K$. A face disjoint from $K$ lies in one cap by connectedness and disjointness. All vertices of that face must be on the top, as every other cap vertex lies on the base. Hence the index in dimension $h$ is the least common multiple of top indices of dimension at least $h$, counting an empty list as one. The stated divisibilities give precisely $m_h$. If no caps are needed use an invariant lattice polytope as above. Finally in dimension one the period and index classification alone follows from $[0,1/p_0]$.

## Reproduction

In the code directory run

```
node period-caps.cjs
python -B facet-test.py
python -B period-span.py
```

The first program constructs a polygon from four caps at the corners of $[0,60]^2$. In the coordinates before rotation and translation the map is $(x,z)\mapsto (5x+z,-4x-z)$. Set $p=2$, $D=1$ and use one cap of width one, one with cost $x/3$ and two signed caps. The program stores doubled coordinates, takes the convex hull and counts by horizontal lines. There are thirteen vertices and for $1\le k\le14$ the counts agree with

$$
                  9321k^2/2+(5-\{k/2\})k+1.
$$

All integer products and sums in those line intersections are below $10^8$ in absolute value. Nonzero divisors have absolute value below $10^4$. Integer quotients are exact and nonintegral ones are far enough from the next integer in either direction for binary64 rounding to preserve the floor and ceiling.

A second test in the same file counts the cap groups directly by integer convolution for $2\le n\le6$, $2\le p\le10$ and every $0\le i<n$, giving 180 cases. It recovers $g_{\ell,p}$ by taking the zero-mean solution of

$$
 g_{\ell,p}(k)-g_{\ell,p}(k+1)=g_{\ell-1,p}(k),
 \qquad g_{0,p}(k)={\bf1}_{p\mid k}-1/p.
$$

It checks the least period and subtracts $k^i g_{n-i,p}(k)$ from the count. Vanishing forward differences of order $n+1$ on the first $(n+1)p$ samples suffice here. The residual fits an ordinary polynomial of degree at most $n$ on that interval, hence agrees everywhere by $n+1$ samples in each residue class.

The second file solves the rational systems above, testing 48 feasible inputs and 47 sign reversals along with the period-five obstruction and a mixed-denominator example. The third checks the zero-mean span over the rationals for lengths two through five and periods two through 32. Cyclic differences with unit steps implement the reciprocal factors on nonconstant frequencies. All 124 ranks are the period minus one.
