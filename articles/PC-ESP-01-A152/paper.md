# Local and integral ideal Prouhet-Tarry-Escott constants in sizes three through eight

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A152

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

Let $\mathcal I_n$ be the positive differences realized by roots in $\mathbb Z$. Let $\mathcal L_n$ be the positive integers realized over $\mathbb Z_p$ for every prime $p$, allowing different root lists at different primes. Write $D_n=\gcd\mathcal L_n$. The real place imposes no additional condition. Dilate a monic polynomial with distinct integral roots by taking $R^nF(X/R)$ with $R$ large. In the rescaled variable the required shift tends to zero, preserving simple real roots.

## Classification with multiplicity

Write $C=D_n m$ with $m$ a positive integer. The third column gives the exact local conditions on $m$. The final columns give the least integral value and the first local value with no integral realization.

$$
\begin{array}{r|r|l|r|r}
 n&D_n&m&\min\mathcal I_n&\min(\mathcal L_n\setminus\mathcal I_n)\\ \hline
 3&4&0,3,6,\pm1\bmod9&4&48\\
 4&36&0,\pm1\bmod5&36&216\\
 5&5040&0,\pm1,\pm2,\pm5\bmod11&5040&25200\\
 6&7200&\begin{array}{l}0,\pm2\bmod7\\0,\pm1,\pm2,\pm6\bmod13\end{array}&14400&50400\\
 7&3326400&\text{any}&5145940800&3326400\\
 8&302702400&0,\pm2,\pm4,\pm8\bmod17&1210809600&605404800
\end{array}
$$

Both conditions apply in size six. In every row $D_n$ is also the ordinary integral gcd. For the earlier gcds through seven see [Filaseta and Markovich, p. 3](https://people.math.sc.edu/filaseta/papers/PTEProblemPaper2016Submitted.pdf#page=3). [Caley, Theorems 5.4.1 through 5.4.3](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/15979d95-3eb1-42e3-8101-ef89e4e9bbbe/content#page=57) gives the six-term gcd and the minima for sizes seven and eight. We verify the latter two by enumeration as well. The eight-term gcd uses the witnesses of [companion note PC-ESP-01-A002](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A002/paper.md) and [companion note PC-ESP-01-A009](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A009/paper.md). The triple and sextic arguments overlap [companion note PC-ESP-01-A150](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A150/paper.md) and [companion note PC-ESP-01-A151](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A151/paper.md). We reproduce the proofs and tests needed for the table here.

## Dyadic bounds through size eight

We give a short version of the ball argument for the small sizes. Write $F=F_A$, $G=F_B$. For a ball $a+2^d\mathbb Z_2$ containing both colors of roots, extract $2^m$ from $F(a+2^dz)$, where $m=\sum_{x\in A}\min(d,v_2(x-a))$. The remaining product is $Uf$ with $f$ monic on the normalized roots inside the ball and $U$ the product of normalized exterior factors. Each such factor has odd constant and even slope. The second extraction has the same exponent, since otherwise reduction after the smaller division gives a nonconstant polynomial equal to a constant. Degrees modulo two give equal numbers $r$ inside. A shared child forces $m<v_2(C)$ and equal child counts by reduction. Entering a mixed child of size $s$ increases $m$ by $s$. The tree stops exactly at $m=v_2(C)$, where the residues separate.

At a terminal, $f-g=\operatorname{rem}_g W$ with $W=(C/2^m)/U$, and $2^j\mid W_j$ for its coefficient of degree $j$. Monic reduction preserves this divisibility since higher terms alone can contribute. Reduction modulo two forces $z^r-(z-1)^r$ constant, so $r$ is a power of two by factoring off the largest power of two in $r$. Size eight could only occur along single-child steps, with no external factors. If the roots are $2a_i,1+2b_i$, comparison in degree six modulo four gives $\sum b_i$ even. In degree four the odd-side coefficient is then $\binom84=70\bmod4$ by expansion, impossible.

For size four use even first roots after interchanging colors if necessary. The odd-side quadratic coefficient is $6+6\sum b_i$ modulo four, forcing $\sum b_i$ odd. The linear coefficient of the difference is then two modulo four. Thus $W_1/2$ is odd. In the inverse outside product only roots in the immediate sibling contribute to this parity. The sibling has odd size at most four, since the parent has remaining valuation four. Size three would leave only one unit for its descendants and three cannot fit into two children of size at most one. Hence only a sibling of size one works, and the root cannot be a terminal of size four.

Collapse the exceptional split $4+1$ into a leaf of size five and cost four. Leaves of size one or two have cost zero. Else a split $i+(r-i)$ costs at least the larger of $i+k(i)$ and $r-i+k(r-i)$, with $k$ the preceding lower bounds. A single-child step adds its size. Direct minimization gives the lower bounds

$$
             (k(1),\ldots,k(8))=(0,0,2,2,4,5,6,6).
$$

Balanced splitting realizes every budget at or above these bounds using only terminal sizes one and two, except size five at cost four. A singleton uses single steps until the budget runs out. A pair with positive budget splits into singletons. The size-five exception is supplied by the integral pair $(0,4,8,16,17)$ and $(1,2,10,14,18)$ of absolute difference 5040. Every odd unit is a fifth power by simple lifting, so scaling covers the entire layer.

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

## Remaining small prime tests

Size three is treated separately below. For sizes four to eight the least exponents at primes $p\le n$ are as follows. At each such prime every unit is possible at the indicated exponent and at every higher one.

$$
 \begin{array}{c|cccc}
 n&2&3&5&7\\ \hline
 4&2&2&-&-\\
 5&4&2&1&-\\
 6&5&2&2&-\\
 7&6&3&2&1\\
 8&6&3&2&2
 \end{array}
$$

For odd $p<n$, summing $\binom{x}{n}$ as in size six forces $(n-1)!\mid C$ locally, so the two lists have equal counts in every class. A largest class gives the lower bound $\lceil n/p\rceil$ by the opposite product evaluated at one of its roots. For $n=p=5,7$ a unit difference would force both lists into distinct single classes by the moments through $p-1$ and Vandermonde inversion. In coordinates where they are $1+pa_i$ and $pb_i$, comparing squares and cubes modulo $p^2$ gives $1+2\sum a_i=1+3\sum a_i=0\bmod p$, impossible.

When the largest size is one or two, distribute evenly and use the small terminal lifts above. Smaller children have surplus and can be split further. At three with seven or eight roots, a budget above three allows balanced division and then subdivision into singletons. For the lowest budget three, use the following ordinary integer witnesses.

$$
\begin{aligned}
 n=7:\quad &(0,14,16,45,54,73,83),\quad (3,5,28,34,65,66,84),\\
 n=8:\quad &(0,4,9,23,27,41,46,50),\quad (1,2,11,20,30,39,48,49).
\end{aligned}
$$

Their absolute differences are 5145940800 and 1210809600, both of valuation three at three. Exchange colors to choose the leading unit modulo three. Every unit congruent to one modulo three is an $n$th power by simple lifting since $3\nmid n$ in these two cases. Scaling therefore realizes every desired unit. The seven-term example is Caley's. The second is Tarry's pair up to translation and exchange.

## Primes above the size

The six-term case was settled separately. For the remaining sizes $4,5,7,8$, exhaustive enumeration through seventeen gives the following complete list of restrictions on $C$ for $n<p\le17$. Zero represents allowed multiples of $p$.

$$
\begin{array}{cc|l}
 n&p&C\bmod p\\ \hline
 4&5&0,\pm1\\
 5&7&0\\
 5&11&0,\pm1,\pm2,\pm4\\
 7&11&0\\
 8&11,13&0\\
 8&17&0,\pm1,\pm2,\pm4
\end{array}
$$

A search may stop as soon as all residues have been found. When $p>17$ and the subgroup index $g=1$, a single unit suffices. Use the two witnesses just displayed and the differences 36 and 5040 from the integer search for sizes four and five. Their prime factors are all at most seventeen.

If $n\mid p-1$, the family $X^n-a^n$ gives $|S|\ge p/n$, which ensures all units for $p>(n(n-1)+1)^2$ by the character estimate. For $n=4,5,7$ a nontrivial index implies $n\mid p-1$. For $n=8$ the remaining case is $p\equiv5\bmod8$, where $g=2$. Let $Q$ be the fourth powers including zero. Among $(X^4-u)(X^4-v)$ for $u,v\in Q$, some fixed sum $u+v$ admits at least $|Q|^2/(2p)\ge p/32$ unordered pairs. Their products are distinct. For $p>4096$ the necessary inequality $1/31\le 2\sqrt p/(p-1)$ fails. All primes below the respective cutoffs are covered by the program using differences in these families and explicit supplementary pairs whose factors are multiplied back.

Multiplying the prime powers and transferring the remaining constraints to the multiplier gives the stated table. For example $302702400\equiv9\bmod17$ has inverse two, accounting for the allowed unit multipliers in size eight.

## Exact search at a prescribed integer

Translate the least root to zero and place it in the first list. Sort the other list as $0<y_1\le\cdots\le y_n$. With $G=\prod(X-y_i)$ one has $\prod y_i=C$ in absolute value and the first polynomial must be $G-G(0)$. The root zero is simple because $G'(0)/G(0)=-\sum_i1/y_i$. There is no root in $(0,y_1]$ since the absolute product decreases. Every positive root $x$ must have $x-y_1$ a positive divisor of $C$, and the number of entries $y_i<x$ must be even for the signs to agree.

Enumerate nondecreasing factorizations into $n$ positive factors. Test the remaining root candidates by synthetic division with arbitrary-precision integer coefficients, dividing repeatedly to retain multiplicity. Stop on a list once all roots are accounted for. This is exhaustive modulo translation, the choice of the list containing zero, and within-list order. Factor bounds are tested by capped integer multiplication. The small divisibility calculations use integers below $2^{53}$ and the large polynomial coefficients use arbitrary precision.

## A second product for pruning

The bounded positive intervals in which $G$ can have the sign of $G(0)$ after its first two roots are $(y_2,y_3),(y_4,y_5),\ldots$. In each, $G'/G=\sum_i1/(X-y_i)$ decreases strictly and has at most one zero. At such a zero the second derivative is nonzero. Thus at most two roots of $G-G(0)$ occur with multiplicity in each interval. An unbounded final interval contributes at most one, and only for even degree. To have $n$ roots including zero every indicated bounded interval must contain two with multiplicity. Consequently $y_{2i+1}-y_{2i}\ge2$ for every such pair, and there must be an integer $b\in(y_2,y_3)$ satisfying

$$
                               \prod_i|b-y_i|=C.
$$

Since $b-y_1$ divides $C$, retain every candidate for $b$ and test successive divisibility. From the third factor onwards the distances are nondecreasing, so the residual product must be at least the latest distance raised to the number still to come. A failed test for every $b$ eliminates the prefix.

For a faster check in size seven stop after the first five factors. Write $L$ for the remaining product of factors and $q$ for the remaining product of distances from a retained $b$. The last factors $y,z$ must satisfy

$$
                   yz=L,\qquad y+z=(L+b^2-q)/b .
$$

Test divisibility, an exact square discriminant, parity, order, the last gap and both products. Deduplicate equal completions from different $b$. The integer square root is checked and corrected in both directions using arbitrary-precision comparisons. A final polynomial division still verifies all the roots.

## Reproduction for sizes four through eight

In the code directory use a current Node.js installation. The second command performs the long seven-entry check.

```
node local-73c.cjs
node seven-exact.cjs
node local-73b.cjs
```

The first command prints the finite-field exceptions and all successful root lists for the following tests. Counts in the third column are after the second-product sieve and before synthetic division.

$$
 \begin{array}{r|l|l|l}
 n&m&\text{survivors}&\text{successful lists of pairs}\\ \hline
 4&1,4,5,6&1,1,1,0&1,1,1,0\\
 5&1,2,5&2,4,5&1,1,0\\
 7&1&5&0\\
 8&2,4&57,76&0,1
 \end{array}
$$

The second command enumerates all 1547 multipliers in size seven up to the known minimum. Exactly 74169 completed lists pass the sieve. Only multiplier 1547 succeeds, with the displayed pair and its reflected exchange about 42. These represent one solution modulo reflection and exchange. In size eight the only smaller local candidate than the known minimum has multiplier two and fails.

The last command handles size six. It checks 169 primes from seven to 1024. For the only locally permitted multipliers $2,7,12,14$ through fourteen it checks all $754,1979,2718,3364$ factorizations respectively without the second-product sieve. Only the first and last succeed. For example the first gives $(0,3,5,11,13,16)$ and $(1,1,8,8,15,15)$.

## Gcd checks

The local conditions force divisibility by every displayed $D_n$. The known integral gcds through size seven therefore prove equality of the two gcds there. In size eight [Chen Shuwen's prime lists](https://eslpower.org/eslp.htm) give, by taking both signs and then applying $x\mapsto(1087+x)/2$,

$$
\begin{aligned}
 &(19,67,273,385,702,814,1020,1068),\\
 &(0,130,184,474,613,903,957,1087).
\end{aligned}
$$

Their absolute difference 83288438828277883200 has gcd 302702400 with 1210809600 from Tarry's pair above. This proves the last gcd without inferring it from the minimum alone.

## Making both root lists simple

Over $\mathbb Q_p$ the same common-derivative count gives at least $n+1$ distinct values, even if $n\ge p$. For fixed $C$ the power-sum differences are $0,\ldots,0,-nC$. Their differential has rank $n$ by the same Vandermonde argument in characteristic zero. For every repeated pair, opposite increments are tangent and separate this pair to first order. Finitely many proper linear subspaces cannot cover the tangent space over $\mathbb Q_p$. A tangent vector separating all repeated pairs therefore exists. Use the implicit function theorem on an invertible minor and move the remaining coordinates linearly along that vector's projection. The resulting analytic arc has all coordinates integral and distinct for sufficiently small nonzero parameters. Newton's identities preserve $C$ exactly.

## A full classification in size three

Put $S_3=\{uv(u+v):u,v\in\mathbb Z_{>0}\}$. Then

$$
 \mathcal I_3=S_3 S_3,\qquad
 \mathcal L_3=\{C>0:4\mid C,\quad 3\mid C\ \text{or}\ C\equiv\pm4\bmod9\}.
$$

Here the product set contains all products of two members, and the local density is $5/36$.

**Integral pairs.** After translating the least entry to zero write the lists as $(0,x,y)$ and $0<a\le b\le d$. Coefficient comparison gives $x+y=a+b+d$ and $xy=ab+(a+b)d$. The discriminant $(d-a-b)^2-4ab$ is a nonnegative square. The lower branch $d\le(\sqrt b-\sqrt a)^2$ is impossible since $d\ge b$. Thus there are positive integers $r,s$ with $rs=ab$ and $r+s=d-a-b$, by factoring the difference of squares and using parity. Write $a=ij$, $r=ik$ with $i=\gcd(a,r)$. Then $b=\ell k$, $s=\ell j$ and

$$
             d=(i+\ell)(j+k),\qquad C=abd=i\ell(i+\ell)jk(j+k).
$$

Conversely for any positive $i,j,k,\ell$ use these formulas and $x=a+b+r$, $y=a+b+s$. The polynomial identity also holds over local rings.

**Local necessity.** At two, disjoint residues would force the cubic reductions $X^3,(X-1)^3$, whose difference is nonconstant. Hence the residue counts agree. A class of size at least two gives $4\mid C$ by evaluating the opposite product at a root there. If $3\nmid C$, the disjoint residue counts agree modulo three by the moments of orders zero through two and the invertible three-point Vandermonde matrix. Each list is in one class. After translation and exchange use $3a_i$ and $1+3b_i$. The square sums modulo nine give $1+2\sum b_i\equiv0\bmod3$. Evaluation at zero gives $C\equiv\pm4\bmod9$.

**Local sufficiency.** At two the values $v(v+1)$ for even $v$ cover every even element by simple lifting at zero. Their products cover $4\mathbb Z_2$. At odd primes the same lift with $v\equiv0$ and the other factor two gives every nonunit. At three the choices $2,2u^3$ supply every allowed unit. Indeed $(1+3z)^3=1+9(z+3z^2+3z^3)$ and the bracket lifts uniquely from every residue. Include the negative sign by negating $u$.

At $p\ge5$ the nonzero values of $v(v+1)$ occupy at least $(p-1)/2$ residues, since $p-2$ inputs give nonzero values and each fiber has size at most two. The set of all factors $uv(u+v)$ is stable under nonzero cubes. If the quotient by cubes has order three these values meet at least two cosets and products meet all three. For trivial quotient one nonzero value suffices. Scaling both variables in one factor by a unit congruent to one adjusts every higher digit since the cube map on these units is onto.

**First failures and simple roots.** The locally admissible values through 48 are 4, 12, 24, 32, 36, 40 and 48. The first six occur as $2\cdot2$, $2\cdot6$, $2\cdot12$, $2\cdot16$, $6\cdot6$ and $2\cdot20$ in $S_3 S_3$. The elements of $S_3$ at most 24 are $2,6,12,16,20$. Indeed $u\le v$ forces $2u^3\le24$, and testing $u=1,2$ gives the list. Each factor of a product equal to 48 would be at most 24, and no two listed elements multiply to 48. Thus 48 is the first failure. For any prime $q\ge5$ with $q\equiv\pm1\bmod9$, the local value $4q$ would require factors $2,2q$. If $q\mid uv(u+v)$ then $u+v\ge q$ and $uv\ge q-1$, excluding $2q$.

If both triples must have distinct entries, four is locally realizable at every prime. It is the first admissible difference without a simple integral realization. The least difference realized with distinct entries in each integral triple is twelve. The only factorization of four in $S_3 S_3$ uses $(1,1)$ twice and forces a repeated root on both sides. The next local value, twelve, is attained by $(0,4,5)$ and $(1,2,6)$. Both sums are nine and both sums of squares are 41. At every prime the simplicity argument above preserves the local difference.
