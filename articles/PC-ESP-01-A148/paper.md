# A digit criterion for ideal Prouhet-Tarry-Escott constants at primes at least five

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A148

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## A finite-state decision at primes at least five

Fix $p\ge5$. We determine exactly which nonzero $C\in\mathbb Z_p$ admit a split pair of size $n$ without a symmetry condition. In size one all differences occur. For $n\ge2$ write

$$
 n-1=(e_L\ldots e_0)_p,\quad r_i=1+\lfloor(n-1)/p^i\rfloor=\lceil n/p^i\rceil,\quad
 N=\sum_{i=1}^L r_i=v_p((n-1)!)+L .
$$

The last equality is Legendre's formula. Read the digits from the left to compute subsets $T_L,\ldots,T_0$ of $U_*=\mathbb F_p^\times$. At the first digit take $r=e_L+1$. If $r=p$ use the empty set. Otherwise use all nonzero differences of two monic split polynomials of degree $r$ over $\mathbb F_p$ with the same nonconstant coefficients. For each subsequent digit retain $t\in U_*$ in $T_i$ precisely if some polynomial

$$
 P(X)=\prod_{a\in\mathbb F_p}(X-a)^{c_a},\qquad
 \sum c_a=p-1-e_i,\qquad 0\le c_a\le r_{i+1}
$$

satisfies $tP(\mathbb F_p)\subseteq T_{i+1}\cup\{0\}$. The cap is automatic after the second digit. Thus for fixed $p$ the membership calculation uses finitely many states.

**Criterion.** With $h=v_p(C)$, a pair exists exactly when

$$
              h>N\qquad\text{or}\qquad h=N,\quad\overline{p^{-N}C}\in T_0 .
$$

In particular the minimum $K_p(n)$ is $N+{\bf1}_{T_0=\varnothing}$. All sets are closed under negation. The empty and full sets are absorbing because $\deg P<p$ and because a deficit of at most $p-1$ can be distributed among distinct residues.

[Filaseta and Markovich, p. 4](https://people.math.sc.edu/filaseta/papers/PTEProblemPaper2016Submitted.pdf#page=4) pose local questions. [Coppersmith, Mossinghoff, Scheinerman and VanderKam, Section 2](https://arxiv.org/pdf/2304.11254#page=5) review earlier divisibility and multiplicity arguments, including those of Rees and Smyth. Local necessity transfers to ordinary integer solutions. Local sufficiency does not assert integral solvability.

[Coshida (Theorem 1)](https://hexagonmath.org/pdf/2612.03780v3#page=1) obtains minimum valuations 3, 2, 1, 1, 1 and 1 at the primes 5, 7, 11, 13, 17 and 19, respectively, for the ordinary problem of size eleven. [Corollary 6](https://hexagonmath.org/pdf/2612.03780v3#page=5) gives a simultaneous local criterion for integer differences without a reflection constraint.

The common ball argument also appears in [companion note PC-ESP-01-A143](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A143/paper.md). The recursion with a symmetry constraint in [companion note PC-ESP-01-A149](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A149/paper.md) uses a different starting bound. When $e_L=p-1$ its bound is $N+1$ since one more step takes size $p$ to one. In that case the empty initial state here already forces this extra step. Otherwise its bound is $N$.

## Reduction to balls with disjoint residue classes

Write $F=F_A$, $G=F_B$ and give their roots two different colors. Count every root with multiplicity. A ball $D=a+p^d\mathbb Z_p$ is mixed if it contains both colors. Mixed balls form a finite tree, since the valuation of each cross difference is finite. Write

$$
 m_A(D)=\sum_{x\in A}\min(d,v_p(x-a)),\qquad
 F(a+p^dz)=p^{m_A(D)}U(z)f(z).
$$

Here $f$ is monic on the normalized roots $(x-a)/p^d$ inside the ball. For each outside root divide its factor by $p^{v_p(a-x)}$ to form the product $U$. Thus $U(0)$ is a unit and $p^j$ divides its coefficient of degree $j$. Write $V,g$ for the second color. On a mixed ball $m_A=m_B=m$, since otherwise division by the smaller power and reduction would make a nonconstant polynomial equal to a constant. We obtain

$$
                   Uf-Vg=C/p^m.
$$

Comparison of degrees and leading terms modulo $p$ gives a common number $r=\deg f=\deg g$ of roots per color, called the size. If a child is mixed then $C/p^m$ reduces to zero by evaluation there. Now $f,g$ coincide modulo $p$, so every occupied child is mixed. Conversely if $C/p^m$ reduces to zero there must be a mixed child. A terminal ball therefore has $m=v_p(C)$ and the colors occupy disjoint sets of residues. For a mixed child of size $s$ the truncated sum increases by $s$. Thus from the remaining valuation $v_p(C)-m$ we subtract $s$ on moving to this child, reaching zero at every terminal.

In a terminal ball put $W=(C/p^m)/U=\sum W_j z^j$. Then

$$
 f-g=\operatorname{rem}_g W,\qquad v_p(W_j)\ge j,\qquad
 v_p([z^j]\,(f-g))\ge j\quad(0\le j<r).
$$

The inverse series has the asserted bounds by geometric expansion. Reduction modulo monic $g$ is defined term by term because the integral remainders of $z^i$ are multiplied by coefficients tending to zero. Only $i\ge j$ can contribute in degree $j$. Consequently the first $\ell$ elementary symmetric functions agree modulo $p^{r-\ell}$ for $\ell<r$, as do the power sums through degree $\ell$ by Newton's identities.

## Bounds on terminal size

For any residue $a$ modulo $p$ its indicator $I_a$ on $\mathbb Z_p$ agrees modulo $p^H$ with a polynomial over $\mathbb Z_p$ of degree at most $(p-1)H$. Indeed for $j\ge1$ its forward differences satisfy

$$
 \Delta^j I_a(0)=\frac1p\sum_{\zeta^p=1}\zeta^{-a}(\zeta-1)^j,\qquad
 v_p(\Delta^j I_a(0))\ge\lceil j/(p-1)\rceil-1.
$$

The nontrivial roots have $v_p(\zeta-1)=1/(p-1)$ by the Eisenstein polynomial of $\zeta-1$, and the differences are rational integers. This bound is at least $v_p(j!)$ by Legendre's formula. Truncate the Newton expansion in $\binom zj$ at the stated degree. Its coefficients in ordinary powers are integral and the omitted terms vanish modulo $p^H$ on nonnegative integers. Density proves the assertion.

If $r\ge pH$, the preceding power sums now give equal counts modulo $p^H$ in every residue. This is impossible for $H=1+\lfloor\log_p r\rfloor$ since $p^H>r$ and the colors are separated. Hence $r\le5$ at two and $r<2p$ at odd primes. Indeed for $H\ge4$ at two or $H\ge3$ at odd primes, $p^{H-1}\ge pH$. Already $H=1$ forces every occupied count to be divisible by $p$ when $r\ge p$. Thus at two only $1,2,4$ remain. At an odd prime $r\le p$, and equality puts each color in a single residue.

When $p\ge5$ equality is impossible. Normalize the residues to $1,0$ by an integral affine transformation with unit slope, which preserves the required power-sum congruences by the binomial theorem. For the first set of roots $1+pa_i$, degrees two and three modulo $p^2$ now give $1+2\sum a_i\equiv1+3\sum a_i\equiv0\bmod p$, a contradiction.

## A largest-child path

At depth $i$ the largest-child rule gives size at least $r_i$. Before depth $L$ this exceeds $p$, so the path continues. Hence $h\ge N$. At equality call a ball critical if the sizes on its entire path equal the corresponding $r_i$. Every child of a critical ball above depth $L$ has size at most $r_{i+1}$. A larger child followed by largest children would exceed the budget. At least one child reaches the cap, and critical balls at depth $L$ must terminate.

Write the sizes as $s_a=r_{i+1}-c_a$. Then $\sum c_a=pr_{i+1}-r_i=p-1-e_i$. A smaller occupied child has saved at least one unit. Distribute its descendants as evenly as possible through depth $L$, with size then at most $p$. Split these into singleton children and extend each singleton by single steps until the remaining valuation is zero. The same construction works everywhere if $h>N$.

At a critical ball set $t=\overline{p^{-N}C/U(0)}$ with $U$ the outside product. Passing to a critical child at $a$ introduces $\prod_{b\ne a}(a-b)^{s_b}$ into the denominator. Since $\prod_{b\ne a}(a-b)=-1$ by differentiation of $X^p-X$, the new target is $(-1)^{r_{i+1}}tP(a)$. Exchanging colors at the starting table and inducting gives closure under negation, so the sign does not change the criterion. Exactly the noncritical positions give zero in $P$. All transitions use only these first residues. This proves the necessity of the finite-state test and constructs candidate residue trees for sufficiency.

## Ordinary lifting below the characteristic

Suppose two monic split polynomials $f,g$ of degree $s<p$ over $\mathbb F_p$ differ by a nonzero constant. Their roots are disjoint and $f'=g'$ is nonzero of degree $s-1$. A root with multiplicity $u$ on either side consumes at least $u-1$ degrees of this derivative. Hence the total number of distinct roots is at least $s+1$.

Treat the roots as labeled variables. The differential of the first $s$ power-sum differences has columns $\pm(jx^{j-1})_{1\le j\le s}$. Selecting $s$ distinct values gives an invertible scaled Vandermonde matrix. Newton's triangular change of coordinates has invertible diagonal since $s<p$. Its differential is identical on the two sides since the coefficients below the last elementary symmetric function agree and that last function enters only linearly, with constant multiplier. Thus the differential of the coefficient difference surjects onto all polynomials of degree less than $s$. This applies even at repeated roots.

## Simultaneous correction

For disjoint terminals use coordinates $X=a_i+p^{d_i}u_i z$ with unit $u_i$. In $W_i$ include $u_i^{r_i}$ in the denominator since the monic local factor is expressed in $z$. Put $e=v_p(a_i-a_j)<\min(d_i,d_j)$. The outside contribution from the roots $x_{j\ell}$ of the first normalized polynomial in ball $j$ is

$$
 \prod_\ell\left(\frac{a_i-a_j}{p^e}
                  +p^{d_i-e}u_i z-p^{d_j-e}u_j x_{j\ell}\right).
$$

On expanding in elementary symmetric functions of the $x_{j\ell}$, every nonconstant dependence on these functions carries an extra factor of $p$. Thus agreement of the monic coefficients modulo $p^t$ gives agreement of this product and its inverse modulo $p^{t+1}$. For fixed $W_i$, changing $g_i$ by a multiple of $p^t$ changes the remainder by a multiple of $p^{t+1}$ as well. Only terms of positive degree in $W_i$ can depend on the divisor.

Use $u_i=1$. All terminal equations $f_i-g_i=\operatorname{rem}_{g_i} W_i$ hold modulo $p$ by the prescribed residue pairs. From modulus $p^t$ to $p^{t+1}$ correct the labeled roots by multiples of $p^t$. The preceding extra power makes the linear equations independent between balls. Surjectivity supplies every required correction, and the root sequences converge by completeness. Then $F-C$ is divisible by every second-color factor in the original variable. The factors in different balls are coprime over $\mathbb Q_p$ and have total degree $n$, so monicity gives equality with $G$.

## Making both root lists simple

Over $\mathbb Q_p$ the same common-derivative count gives at least $n+1$ distinct values, even if $n\ge p$. For fixed $C$ the power-sum differences are $0,\ldots,0,-nC$. Their differential has rank $n$ by the same Vandermonde argument in characteristic zero. For every repeated pair, opposite increments are tangent and separate this pair to first order. Finitely many proper linear subspaces cannot cover the tangent space over $\mathbb Q_p$. A tangent vector separating all repeated pairs therefore exists. Use the implicit function theorem on an invertible minor and move the remaining coordinates linearly along that vector's projection. The resulting analytic arc has all coordinates integral and distinct for sufficiently small nonzero parameters. Newton's identities preserve $C$ exactly.

## Two checks on the transitions

For $r=p-1$ the initial state is exactly $B=\{1,-1\}$. The derivative count forces the roots to cover the whole field and their excess multiplicities exhaust the common derivative. Leading coefficients give $fg=-(X^p-X)f'$. Comparing the first nonzero term at any root shows that all multiplicities on the first side are $a=-C$ modulo $p$, and all on the second side are $b=C$ modulo $p$, with $C=f-g$. Thus $a+b=p$ and both divide $p-1$. One must exceed $(p-1)/2$, hence equals $p-1$. The pair $X^{p-1},X^{p-1}-1$ realizes the claim.

If the current state is $B$ and $0<2\deg P<p-1$, no unit survives. Otherwise $\sum_x(tP(x))^2=0$ in the field by the degree bound, although the number of nonzero values counted with multiplicity lies strictly between zero and $p$ and each contributes one.

## Examples and counts on complete digit ranges

Use $A=U_*$, $B=\{\pm1\}$ and $E=\varnothing$. The middle column is indexed by leading digits $1,\ldots,p-1$. The right column is indexed by subsequent digits $0,\ldots,p-1$ from state $B$.

$$
\begin{array}{c|l|l}
 p & \text{initial states}&\text{successors of } B\\ \hline
 5&A,A,B,E&A,A,B,E,B\\
 7&A,A,A,E,B,E&A,A,A,B,E,E,B
\end{array}
$$

For instance $19-1=(33)_5$ and $20-1=(34)_5$. Thus $K_5(19)=5$ whereas $K_5(20)=4$, with only $\pm1$ permitted at the minimum in size twenty. Also $K_7(5)=1$ and $K_7(6)=0$. The minimum need not be monotone in the size.

One can count all instances where the extra valuation is forced. Put $a=1$ for five and $a=2$ for seven. For digit length $j$ exactly $2^{j-1}$ strings end in $B$. Exactly $a$ leading digits enter $E$ and $a$ subsequent digits take $B$ to $E$. Hence the number ending in $E$ is

$$
           a p^{j-1}+a\frac{p^{j-1}-2^{j-1}}{p-2}.
$$

Summing from $j=1$ through $q$ counts the sizes $2\le n\le p^q$ with $K_p(n)=N+1$. Along these complete ranges the proportions tend to $1/3$ and $2/5$ respectively. This assertion concerns the indicated endpoints.

## Reproduction

Run in the code directory.

```
node local-72.cjs
```

The program enumerates nondecreasing root multisets, groups the monic polynomials by nonconstant coefficients and computes the differences. It enumerates the deficit polynomials for each transition and prints the two tables and the first thirty minima. Bit masks are used only for five and seven.
