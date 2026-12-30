# Six-term ideal pairs and the first failure of integral realization

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A151

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

Let $\mathcal I_n$ be the positive differences realized by roots in $\mathbb Z$. Let $\mathcal L_n$ be the positive integers realized over $\mathbb Z_p$ for every prime $p$, allowing different root lists at different primes. Write $D_n=\gcd\mathcal L_n$. The real place imposes no additional condition. Dilate a monic polynomial with distinct integral roots by taking $R^nF(X/R)$ with $R$ large. In the rescaled variable the required shift tends to zero, preserving simple real roots.

## Six entries per side

The local set consists of $C=7200m$ for precisely the positive multipliers satisfying

$$
 m\bmod7\in\{0,\pm2\},\qquad m\bmod13\in\{0,\pm1,\pm2,\pm6\}.
$$

Its density is $(1/7200)(3/7)(7/13)=1/31200$. The first local value without ordinary integer roots is 50400. The smallest integral difference is 14400 with multiplicities and 100800 with simple roots. With simple roots required everywhere the first failure is already 14400.

[Caley, Chapter 5, Theorem 5.4.1](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/15979d95-3eb1-42e3-8101-ef89e4e9bbbe/content#page=57) proves the integral gcd 7200, records the 14400 example as previously known and uses enumeration with a prescribed constant. The gcd is distinct from both minima. We include the local and integral arguments for independent use. The general character estimate is also given in [companion note PC-ESP-01-A150](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A150/paper.md), the dyadic tree in [companion note PC-ESP-01-A143](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A143/paper.md) and the combined table in [companion note PC-ESP-01-A152](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A152/paper.md).

## Dyadic bounds through size eight

We give a short version of the ball argument for the small sizes. Write $F=F_A$, $G=F_B$. For a ball $a+2^d\mathbb Z_2$ containing both colors of roots, extract $2^m$ from $F(a+2^dz)$, where $m=\sum_{x\in A}\min(d,v_2(x-a))$. The remaining product is $Uf$ with $f$ monic on the normalized roots inside the ball and $U$ the product of normalized exterior factors. Each such factor has odd constant and even slope. The second extraction has the same exponent, since otherwise reduction after the smaller division gives a nonconstant polynomial equal to a constant. Degrees modulo two give equal numbers $r$ inside. A shared child forces $m<v_2(C)$ and equal child counts by reduction. Entering a mixed child of size $s$ increases $m$ by $s$. The tree stops exactly at $m=v_2(C)$, where the residues separate.

At a terminal, $f-g=\operatorname{rem}_g W$ with $W=(C/2^m)/U$, and $2^j\mid W_j$ for its coefficient of degree $j$. Monic reduction preserves this divisibility since higher terms alone can contribute. Reduction modulo two forces $z^r-(z-1)^r$ constant, so $r$ is a power of two by factoring off the largest power of two in $r$. Size eight could only occur along single-child steps, with no external factors. If the roots are $2a_i,1+2b_i$, comparison in degree six modulo four gives $\sum b_i$ even. In degree four the odd-side coefficient is then $\binom84=70\bmod4$ by expansion, impossible.

For size four use even first roots after interchanging colors if necessary. The odd-side quadratic coefficient is $6+6\sum b_i$ modulo four, forcing $\sum b_i$ odd. The linear coefficient of the difference is then two modulo four. Thus $W_1/2$ is odd. In the inverse outside product only roots in the immediate sibling contribute to this parity. The sibling has odd size at most four, since the parent has remaining valuation four. Size three would leave only one unit for its descendants and three cannot fit into two children of size at most one. Hence only a sibling of size one works, and the root cannot be a terminal of size four.

Collapse the exceptional split $4+1$ into a leaf of size five and cost four. Leaves of size one or two have cost zero. Else a split $i+(r-i)$ costs at least the larger of $i+k(i)$ and $r-i+k(r-i)$, with $k$ the preceding lower bounds. A single-child step adds its size. Direct minimization gives the lower bounds

$$
             (k(1),\ldots,k(8))=(0,0,2,2,4,5,6,6).
$$

Balanced splitting realizes every budget at or above these bounds using only terminal sizes one and two, except size five at cost four. A singleton uses single steps until the budget runs out. A pair with positive budget splits into singletons. At size five use the known pair from [Hardy and Wright (Section 21.10)](https://doi.org/10.1093/oso/9780199219858.001.0001), namely $(0,4,8,16,17)$ and $(1,2,10,14,18)$ of absolute difference 5040. Every odd unit is a fifth power by simple lifting, so scaling covers the entire layer.

## Lifting the small terminal choices

At two take the first roots even and the second odd in each normalized terminal of size one or two. This gives the desired difference modulo two. For odd primes the same ball calculation uses $p$ in place of two. A singleton can realize any nonzero residue difference. For size two choose $z^2-a^2,z^2-b^2$, since $b^2-a^2$ takes every residue by choosing $b-a=1$.

In a singleton the differential of the difference in the root variables has a unit column. At two the columns for a pair include $z,z-1$ modulo two up to sign. At odd primes at least one of the two quadratics has distinct roots and its two columns are independent linear polynomials. These give all corrections of degree below the terminal size. For distinct terminal centers $a_i,a_j$ at depths $d_i,d_j$ and $e=v_p(a_i-a_j)<\min(d_i,d_j)$, an exterior normalized factor is

$$
        (a_i-a_j)/p^e+p^{d_i-e}z-p^{d_j-e}x .
$$

Changing a normalized root $x$ by a multiple of $p^t$ changes each outside target by a multiple of $p^{t+1}$. A divisor change in the remainder of $W$ gains a power too, since the positive-degree terms already contain $p$. Consequently all terminal corrections from precision $p^t$ to $p^{t+1}$ can be made simultaneously for $t\ge1$. Completeness gives the roots. The second factors in disjoint balls divide $F-C$ with their full multiplicities. Coprimality over $\mathbb Q_p$ and the total degree give $F-C=G$.

## Ordinary lifting below the characteristic

Suppose two monic split polynomials $f,g$ of degree $s<p$ over $\mathbb F_p$ differ by a nonzero constant. Their roots are disjoint and $f'=g'$ is nonzero of degree $s-1$. A root with multiplicity $u$ on either side consumes at least $u-1$ degrees of this derivative. Hence the total number of distinct roots is at least $s+1$.

Treat the roots as labeled variables. The differential of the first $s$ power-sum differences has columns $\pm(jx^{j-1})_{1\le j\le s}$. Selecting $s$ distinct values gives an invertible scaled Vandermonde matrix. Newton's triangular change of coordinates has invertible diagonal since $s<p$. Its differential is identical on the two sides since the coefficients below the last elementary symmetric function agree and that last function enters only linearly, with constant multiplier. Thus the differential of the coefficient difference surjects onto all polynomials of degree less than $s$. This applies even at repeated roots.

## Covering the unit classes at large primes

Let $p>n$. If $p\mid C$, start with $n$ distinct residues for the first polynomial. Simple-root lifting splits its constant translate. For a unit $C$, a split pair modulo $p$ with the requested difference is necessary and sufficient. Indeed the labeled power-sum map has full rank modulo $p$ by the common derivative and Vandermonde argument. Correct the roots by multiples of $p^a$ at step $a$ to fix the differences $0,\ldots,0,-nC$ modulo $p^{a+1}$. The limit realizes the prescribed constant.

Let $S$ be any set of constant terms of split monic polynomials of degree $n$ with common nonconstant coefficients. Scaling the roots and exchanging colors allow differences to be multiplied by the subgroup $T=\langle-1,(\mathbb F_p^\times)^n\rangle$. Write $q=|T|$, $g=(p-1)/q\le n$. If $S-S$ misses a nonzero coset $bT$, additive orthogonality gives, with $\psi(x)=\exp(2\pi\mathrm i x/p)$,

$$
 0=\frac1p\sum_{t\in\mathbb F_p}\left|\sum_{a\in S}\psi(ta)\right|^2
                       \frac1q\sum_{u\in T}\psi(tbu).
$$

Let $\rho$ be the largest absolute value of the last average at $t\ne0$. That average is constant on each multiplicative coset of $T$. Parseval gives $q\rho^2\le p/q-1$. Isolating the zero frequency and applying Parseval to the other factor yields

$$
       |S|^2\le\rho(p|S|-|S|^2),\qquad
       \frac{|S|}{p-|S|}\le\rho\le\frac{g\sqrt p}{p-1}.
$$

If $S$ is the entire field coverage is immediate. A violation of the last bound proves coverage of all units.

## The odd primes in size six

For $p=3,5$ the first split is compulsory. Indeed evaluating the difference of the sums of $\binom{x}{6}$ gives $-C/5!$ by Newton's identities, and the binomial polynomial takes integral values by density of nonnegative integers in $\mathbb Z_p$. Thus $p\mid C$ and the lists have equal residue counts. A class of size at least two forces $v_p(C)\ge2$ by evaluating at one of its roots. Conversely use three classes of size two. With budget two each is a terminal pair. With a larger budget split each into two singletons and continue by single steps. The lifting argument just given applies.

For $p>6$ the finite tables at $7,11,13$ give respective unit sets $\{\pm1\}$, all units, and $\{\pm1,\pm2,\pm4\}$. At every prime from 17 onwards all units occur. The finite part through 1024 is verified by the six-term program. It first uses sixth powers when $6\mid p-1$, then the products associated with $s=a^2+ab+b^2$,

$$
 (X^2-a^2)(X^2-b^2)(X^2-(a+b)^2)=X^6-2sX^4+s^2X^2-a^2b^2(a+b)^2 .
$$

For 37 it also checks the extra lists $(0,5,12,16,20,21)$ and $(1,1,24,25,29,31)$. Only full coverage allows a prime past 13 to pass.

For $p>1024$ and $p\equiv1\bmod6$ use $X^6-a^6$, giving $|S|\ge p/6$ with $g\le6$ in the character bound. The required inequality $1/5\le6\sqrt p/(p-1)$ fails. If $p\equiv5\bmod6$ then $g\le2$. The smooth conic $a^2+ab+b^2=1$ has $p+1$ affine points. Lines through $(1,0)$ parametrize the projective conic, the tangent returning the base point. There are no points at infinity because there is no nontrivial cube root of unity. Each constant term has at most twelve preimages. Up to the sign of $ab(a+b)$, the three entries $a,b,-a-b$ are the roots of a fixed monic cubic, so there are at most six permutations per sign. Thus $|S|\ge(p+1)/12$ and $1/11\le2\sqrt p/(p-1)$ would be necessary, again impossible.

Combining primes gives $C=7200m$. Since $7200\equiv4\bmod7$ and $7200\equiv-2\bmod13$, the conditions are $m\bmod7\in\{0,\pm2\}$ and $m\bmod13\in\{0,\pm1,\pm2,\pm6\}$.

## Exact search at a prescribed integer

Translate the least root to zero and place it in the first list. Sort the other list as $0<y_1\le\cdots\le y_n$. With $G=\prod(X-y_i)$ one has $\prod y_i=C$ in absolute value and the first polynomial must be $G-G(0)$. The root zero is simple because $G'(0)/G(0)=-\sum_i1/y_i$. There is no root in $(0,y_1]$ since the absolute product decreases. Every positive root $x$ must have $x-y_1$ a positive divisor of $C$, and the number of entries $y_i<x$ must be even for the signs to agree.

Enumerate nondecreasing factorizations into $n$ positive factors. Test the remaining root candidates by synthetic division with arbitrary-precision integer coefficients, dividing repeatedly to retain multiplicity. Stop on a list once all roots are accounted for. This is exhaustive modulo translation, the choice of the list containing zero, and within-list order. Factor bounds are tested by capped integer multiplication. The small divisibility calculations use integers below $2^{53}$ and the large polynomial coefficients use arbitrary precision.

The only locally admissible $m\le14$ are $2,7,12,14$. The search gives

$$
 \begin{array}{r|r|r|r}
 m &\text{factorizations}&\text{pairs}&\text{simple pairs}\\ \hline
 2&754&1&0\\
 7&1979&0&0\\
 12&2718&0&0\\
 14&3364&1&1
 \end{array}
$$

At $m=2$ the lists are $(0,3,5,11,13,16)$ and $(1,1,8,8,15,15)$. At $m=14$ the search recovers the known example recorded by [Rigo (Example 4)](https://orbi.uliege.be/bitstream/2268/149672/1/prouhet-losange.pdf#page=2), with lists $(0,5,6,16,17,22)$ and $(1,2,10,12,20,21)$. A direct check of the gcd uses the first pair and Caley's $(0,6,8,23,25,31)$ and $(1,3,11,20,28,30)$ of difference 554400. The multipliers two and 77 are coprime.

## Making both root lists simple

Over $\mathbb Q_p$ the same common-derivative count gives at least $n+1$ distinct values, even if $n\ge p$. For fixed $C$ the power-sum differences are $0,\ldots,0,-nC$. Their differential has rank $n$ by the same Vandermonde argument in characteristic zero. For every repeated pair, opposite increments are tangent and separate this pair to first order. Finitely many proper linear subspaces cannot cover the tangent space over $\mathbb Q_p$. A tangent vector separating all repeated pairs therefore exists. Use the implicit function theorem on an invertible minor and move the remaining coordinates linearly along that vector's projection. The resulting analytic arc has all coordinates integral and distinct for sufficiently small nonzero parameters. Newton's identities preserve $C$ exactly.

## Reproduction

Run the following in the code directory.

```
node local-73b.cjs
```

The first stage enumerates all monic split sextics at the three small primes above six by nondecreasing lists. It reports their unit sets and a total of 169 primes from seven through 1024, with certified coverage at all the others. The second stage prints the four multipliers, factorization counts and full successful pairs. The prime cutoff depends on the character estimate above.
