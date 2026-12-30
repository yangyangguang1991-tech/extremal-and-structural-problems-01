# Prescribing the difference in the ideal Prouhet-Tarry-Escott problem

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A150

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

Let $\mathcal I_n$ be the positive differences realized by roots in $\mathbb Z$. Let $\mathcal L_n$ be the positive integers realized over $\mathbb Z_p$ for every prime $p$, allowing different root lists at different primes. Write $D_n=\gcd\mathcal L_n$. The real place imposes no additional condition. Dilate a monic polynomial with distinct integral roots by taking $R^nF(X/R)$ with $R$ large. In the rescaled variable the required shift tends to zero, preserving simple real roots.

## Main results

For every $n\ge3$ the set $\mathcal L_n$ is effectively periodic and contains all positive multiples of a fixed integer. The number of positive integral differences up to $X$ satisfies

$$
       \#(\mathcal I_n\cap[1,X])\ll_n X^{1-1/n}(1+\log X)^{2n-3}.
$$

The same bound counts pairs modulo translation, permutations within the lists and exchange of lists. Thus a proportion tending to one of the locally admissible integers fail integral realization. We give explicit infinite families even with prescribed minimal valuations at all relevant small primes. In size three the first failure is 48 when multiplicities are allowed. Sizes one and two realize every positive difference already over the integers, as seen for degree two from $X(X-C-1)$ and $(X-1)(X-C)$ after exchange.

For background see [Caley, Chapter 5](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/15979d95-3eb1-42e3-8101-ef89e4e9bbbe/content#page=57) on fixed-constant searches, [Filaseta and Markovich, p. 4](https://people.math.sc.edu/filaseta/papers/PTEProblemPaper2016Submitted.pdf#page=4) on local questions and [Coppersmith and coauthors](https://arxiv.org/abs/2304.11254) on ideal pairs. The elementary parametrization of triples is used as a tool. No priority claim is made for that parametrization.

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

There are $\binom{p+n-1}{n}$ monic split polynomials, indexed by root multisets, and at most $p^{n-1}$ possible lists of internal coefficients. Some set $S$ therefore has size at least $p/n!$. In particular for $p>n!$ at least one unit occurs. For $p>B_n=(n(n!-1)+1)^2$ the character estimate would require

$$
             \frac1{n!-1}\le\frac{n\sqrt p}{p-1}.
$$

But $\sqrt p-1/\sqrt p>n(n!-1)$, a contradiction. This is an effective cutoff for arbitrary units.

## A finite periodic test

Put $a_p=v_p((n-1)!)$, $b_p=v_p(n)$. For $v_p(C)>2a_p$ take $F(X)=\prod_{i=0}^{n-1}(X-i)$. Since $F'(i)=\pm i!(n-1-i)!$, strong Hensel lifting gives a root of $F-C$ closer to $i$ than its distance to any other center. The $n$ roots are distinct. At a fixed lower valuation, multiplication of the unit by any $n$th power of a unit is permitted by scaling. All units congruent to one modulo $p^{2b_p+1}$ are such powers by the same lemma at one. Membership therefore depends only on

$$
                          C\bmod p^{2a_p+2b_p+1}.
$$

This is a decision procedure. For each low representative run two searches in parallel. First enumerate pairs modulo increasing powers with the required coefficient differences. Failure at any level certifies impossibility. Nonempty levels at every precision yield a genuine solution by nested compactness. Second enumerate integral approximations and square minors of order $n$ of the power-sum Jacobian. If the minimum residual valuation $a$ exceeds twice the determinant valuation $b$ of a nonzero minor, fix the other variables. The adjugate formula gives a Newton correction divisible by $p^{a-b}$. The minor retains valuation $b$, and the new residual valuation is at least $2(a-b)>a$. Iteration converges. At any actual characteristic-zero solution a nonzero minor exists by the derivative count, so a sufficiently close approximation passes this test. Thus exactly one search gives its certificate.

Apply these tests at the finitely many primes up to $B_n$. The Chinese remainder theorem gives periodicity, and the all-zero residue gives positive density. Equivalently, solving the coefficient identity modulo every positive integer, with lists allowed to vary, suffices for membership in $\mathcal L_n$ by compactness at every prime.

## Making both root lists simple

Over $\mathbb Q_p$ the same common-derivative count gives at least $n+1$ distinct values, even if $n\ge p$. For fixed $C$ the power-sum differences are $0,\ldots,0,-nC$. Their differential has rank $n$ by the same Vandermonde argument in characteristic zero. For every repeated pair, opposite increments are tangent and separate this pair to first order. Finitely many proper linear subspaces cannot cover the tangent space over $\mathbb Q_p$. A tangent vector separating all repeated pairs therefore exists. Use the implicit function theorem on an invertible minor and move the remaining coordinates linearly along that vector's projection. The resulting analytic arc has all coordinates integral and distinct for sufficiently small nonzero parameters. Newton's identities preserve $C$ exactly.

## Counting the integral pairs

Translate the least root to zero and place it on the first side, using the absolute difference $C$ here. Sort the other roots as $1\le y_1\le\cdots\le y_n$. Then $C=\prod y_i$ and $P=\prod_{i<n}y_i\le X^{1-1/n}$. There is a nonzero first-side root $z$ by equality of first moments. Fix the first $n-1$ second-side roots and form

$$
        A(Z)=\prod_{i<n}(y_i-Z),\qquad B(Z)=\frac{A(Z)-P}{Z}.
$$

The second monic polynomial takes the same value at zero and $z$, so $A(z)(y_n-z)=P y_n$ and $B(z)(y_n-z)=P$. The integer $B(z)$ is a signed divisor of $P$. For $n\ge3$ the polynomial $B$ has degree $n-2$, so each such divisor permits at most $n-2$ values of $z$. Each fixes $y_n$, and then the entire first polynomial is fixed.

Let $d_r(P)$ count ordered positive factorizations into $r$ factors and $\tau=d_2$. We have $\tau(P)d_r(P)\le d_{2r}(P)$ by multiplicativity. For a prime exponent $a$ distributed as $a_1+\cdots+a_r$, each choice has $\prod(1+a_i)\ge1+a$ refinements into two parts per component. Summing and bounding $2n-3$ harmonic sums gives

$$
 2(n-2)\sum_{P\le X^{1-1/n}}\tau(P)d_{n-1}(P)
          \le 2(n-2)X^{1-1/n}(1+\log X)^{2n-3}.
$$

## Explicit obstructions preserving the minimal valuations

Let $k=\lceil n/2\rceil$, $R=C^{1/k}$. The product of all opposite-color distances from any root is $C$. Fewer than $k$ distances can exceed $R$, since each is a positive integer. Every root therefore has more than half the opposite list within $R$, counting labels. Two roots of one color share such a neighbor and are at most $2R$ apart. One further step bounds the diameter by $3R$. Every prime divisor of $C$ appears in a row product and so is bounded by the diameter. [Niedbala Giraudin](https://hexagonmath.org/pdf/2611.00618v1) proves a Chebyshev bound in the other direction under real splitting. A sharper upper bound for integral diameter is proved in [companion note PC-ESP-01-A156](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A156/paper.md).

Let $M$ be the product of the membership moduli $p^{2a_p+2b_p+1}$ over $p\le B_n$. Then $Mq$ is locally admissible for every prime $q>B_n$. When $q^{k-1}>3^kM$ integral realization is impossible. More precisely, write $K_p(n)$ for the local minimum. Then

$$
                        D_n=\prod_{p\le n!}p^{K_p(n)} .
$$

For $p\le B_n$ put $e_p=\max\{2a_p+2b_p+1,K_p(n)+1\}$ and $M_*=\prod_{p\le B_n}p^{e_p}$. Choose one admissible local difference of minimum valuation at each prime and use its residue modulo $p^{e_p}$. The first exponent in the maximum preserves membership. The second fixes the valuation exactly, even in a class that is zero modulo the membership modulus. The Chinese remainder theorem gives one class $a\bmod M_*$ with all these properties. Every positive member belongs to $\mathcal L_n$, and no prime above $B_n$ divides all of them. For $p>n!$ the minimum is already zero, giving the formula for $D_n$. For any prime $q>B_n$ choose $1\le b\le M_*$ with $bq\equiv a\bmod M_*$. If $q^{k-1}>3^kM_*$ then $q>3(bq)^{1/k}$, so the diameter estimate rules out integral realization of $bq$. There are infinitely many such primes. This construction does not decide whether the two gcds differ.

For the individual factors see [companion note PC-ESP-01-A143](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A143/paper.md), [companion note PC-ESP-01-A146](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A146/paper.md) and [companion note PC-ESP-01-A148](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A148/paper.md). Multiplying the baseline terms $p^{v_p((n-1)!)+\lfloor\log_p(n-1)\rfloor}$ gives $(n-1)!\operatorname{lcm}(1,\ldots,n-1)$. Divide by two on the dyadic exceptional intervals and multiply by each odd prime whose minimum exceeds its baseline by one. The preceding periodicity and counting proofs are independent of those formulas.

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

For simple roots, four is the least positive difference realizable over every $\mathbb Z_p$ but missing over the integers. The least positive integral difference is twelve. The only factorization of four in $S_3 S_3$ uses $(1,1)$ twice and forces a repeated root on both sides. The next local value, twelve, is attained by $(0,4,5)$ and $(1,2,6)$. Both sums are nine and both sums of squares are 41. At every prime the simplicity argument above preserves the local difference.

## A sharper count for triples

For $u\le v$ with $uv(u+v)\le Y$, one has $u\le Y^{1/3}$ and $v\le(Y/u)^{1/2}$. Summing over $u$ gives $O(Y^{2/3})$ ordered pairs. In a dyadic interval $Z\le uv(u+v)<2Z$ the first factor has $O(Z^{2/3})$ representations and the other has $O((X/Z)^{2/3})$. Summing over the intervals bounds the number of normalized integral solutions of size three by $O(X^{2/3}(1+\log X))$. The local and integral gcds are both four in this example.
