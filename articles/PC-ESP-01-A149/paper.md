# A recursive test for symmetric ideal Prouhet-Tarry-Escott pairs at primes at least five

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A149

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## A simultaneous test for two kinds of pairs

Fix $p\ge5$, $C=p^H c$ with $c$ a unit. Since two is invertible, translate any integral reflection center to zero. Define

$$
 k(n)=\min\{k\ge0:n\le(p-1)p^k\},\quad L(n)=\sum_{i=1}^{k(n)}\lceil n/p^i\rceil,\quad U_*=\mathbb F_p^\times .
$$

This is the number of successive rounded divisions needed to reach size below $p$, followed by the sum of the sizes reached. In particular $L(n)=0$ for $n<p$, $L(p^2-1)=p+1$, and $L(n)=m+L(m)$ with $m=\lceil n/p\rceil$ when $n\ge p$.

**Theorem.** Neither ordinary nor symmetric pairs occur for $H<L(n)$. Both occur for every $H>L(n)$ and every prescribed unit. At equality only $c\bmod p$ matters. Denote the admissible subsets of $U_*$ by $A_n,B_n$ respectively. Below $p$ take all nonzero constant differences of monic split polynomials over $\mathbb F_p$ of degree $n$, imposing the same reflection for $B_n$. For $n\ge p$ put $j=pm-n$. Choose

$$
 0\le d_a\le m,\qquad\sum_{a\in\mathbb F_p}d_a=j,\qquad
 D(X)=\prod_a(X-a)^{d_a}.
$$

Call $a$ full if $d_a=0$. A unit $u$ belongs to $A_n$ if some such choice gives $uD(a)\in A_m$ at every full position. For $B_n$ require $d_{-a}=d_a$, use the ordinary test at every nonzero full position and require $uD(0)\in B_m$ if zero is full. An empty admissible set raises the corresponding least exponent by exactly one.

[Filaseta and Markovich, p. 4](https://people.math.sc.edu/filaseta/papers/PTEProblemPaper2016Submitted.pdf#page=4) pose local questions. [Coppersmith, Mossinghoff, Scheinerman and VanderKam, Section 2](https://arxiv.org/pdf/2304.11254#page=5) review earlier divisibility and multiplicity arguments, including those of Rees and Smyth. Local necessity transfers to ordinary integer solutions. Local sufficiency does not assert integral solvability.

[Coshida (Theorem 1)](https://hexagonmath.org/pdf/2612.03780v3#page=1) obtains minimum valuations 3, 2, 1, 1, 1 and 1 at the primes 5, 7, 11, 13, 17 and 19, respectively, for the ordinary problem of size eleven. [Corollary 6](https://hexagonmath.org/pdf/2612.03780v3#page=5) gives a simultaneous local criterion for integer differences without a reflection constraint.

The ordinary test also appears in [companion note PC-ESP-01-A148](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A148/paper.md). It starts there with a lower bound one smaller when the leading digit of $n-1$ is $p-1$, together with an empty starting state that forces the same extra digit of valuation. For the prime three see [companion note PC-ESP-01-A147](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A147/paper.md). The fixed-difference perturbation in [companion note PC-ESP-01-A145](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A145/paper.md) gives the simple-root extension. We give the proof with multiplicities here.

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

## Recursion and the surplus case

Every ball of size $t\ge p$ must split. Following a largest child costs at least $L(t)$ by its defining recursion and monotonicity. Single-child steps never decrease cost. At equality the child sizes cannot exceed $m=\lceil t/p\rceil$ since $s+L(s)$ is strictly increasing. Thus the sizes are $t_a=m-d_a$ as stated. There is a full child because the deficit $j<p$. All occupied smaller children have a surplus of at least one after subtracting their size.

With parent unit $\eta=c/U(0)\bmod p$, passing to child $a$ gives

$$
 \eta_a=\eta\prod_{b\ne a}(a-b)^{-t_b}=(-1)^m\eta D(a)
                  \quad\text{at a full position}.
$$

This uses $(X^p-X)'=-1$. Negation preserves both admissible sets by color exchange. In a reflected allocation $D(-a)=(-1)^jD(a)$, so testing one ordinary representative suffices for a pair of full positions. The central child alone inherits the symmetry constraint. This proves the recursive necessity by passing along full children to terminals. The restrictions concern the extracted factors in their balls. We have not assumed that a pair cut out of a global solution still has constant difference.

Given a surplus $h\ge L(t)+1$ at $t\ge p$, take $j$ different positions of size $m-1$ and all others of size $m$. For symmetry use pairs of positions, including zero among the deficits exactly when $j$ is odd. Every occupied child then has $h-t_a\ge L(t_a)+1$. Recur to small sizes. At equality use the admissible allocation and apply the same surplus construction to all smaller children. It remains to lift the resulting low-order choices.

## Ordinary lifting below the characteristic

Suppose two monic split polynomials $f,g$ of degree $s<p$ over $\mathbb F_p$ differ by a nonzero constant. Their roots are disjoint and $f'=g'$ is nonzero of degree $s-1$. A root with multiplicity $u$ on either side consumes at least $u-1$ degrees of this derivative. Hence the total number of distinct roots is at least $s+1$.

Treat the roots as labeled variables. The differential of the first $s$ power-sum differences has columns $\pm(jx^{j-1})_{1\le j\le s}$. Selecting $s$ distinct values gives an invertible scaled Vandermonde matrix. Newton's triangular change of coordinates has invertible diagonal since $s<p$. Its differential is identical on the two sides since the coefficients below the last elementary symmetric function agree and that last function enters only linearly, with constant multiplier. Thus the differential of the coefficient difference surjects onto all polynomials of degree less than $s$. This applies even at repeated roots.

## Lifting a reflected terminal

For a central ball put $X=p^ez$ and write $t$ for its size. Its parity equals that of the whole pair, because all exterior balls are paired. Let $J=F-G-C$. It is even. At a central terminal the required condition is vanishing of $J$ at zero to order at least $t$. After extraction of the fixed valuation, set the coefficients of degrees $0,2,4,\ldots<t$ of the following expression equal to zero, with $c=p^{-H}C$.

$$
 \begin{cases}
     U(z)f(z)-V(z)g(z)-c,&t\text{ even},\\
     U(z)f(z)+U(-z)f(-z)-c,&t\text{ odd}.
 \end{cases}
$$

For even degree the two outside products are even and have the same reduction modulo $p$. Indeed each other terminal contributes the same number of roots of both colors, all at the same normalized residue as viewed from this ball. The two products may differ at higher precision. For odd degree $G(X)=-F(-X)$ and the outside first factor need not be even. Modulo $p$ the equations are exactly the symmetric split condition with difference $c/U(0)$.

Pair the labeled root variables by reflection between colors in odd degree and within each color in even degree. The multiplicity of zero is even in the latter case. Permuting according to the pairing and negating increments gives a linear involution $R$. The differential of $f-g$ intertwines $R$ with $q(z)\mapsto q(-z)$, because in odd degree the color exchange cancels the sign of the monic normalization. For a prescribed even polynomial of degree less than $t$ take a preimage $v$ by ordinary surjectivity. Then $(v+Rv)/2$ is a symmetric preimage. In either parity the differential of the normalized central equations modulo $p$ is this even projection of the coefficient differential times the common exterior unit $U(0)\equiv V(0)\pmod p$. Thus all required even coefficients can be corrected by opposite movements of paired roots at each step.

If a small ball $t<p$ still has positive budget $h$, use $t$ distinct singleton children, paired about zero at a center and including zero for odd $t$. Each has budget $h-1$. Ordinary singletons of budget $b$ can be closed by fixing one root $a$ and solving $z=a+p^bW(z)$ by contraction with $W=c/U$. A central singleton uses roots $-p^bW(0)/2$ and its negative, forcing $J(0)=0$. These formulas include $b=0$.

## Simultaneous lifting

For disjoint terminals use coordinates $X=a_i+p^{d_i}u_i z$ with unit $u_i$. In $W_i$ include $u_i^{r_i}$ in the denominator since the monic local factor is expressed in $z$. Put $e=v_p(a_i-a_j)<\min(d_i,d_j)$. The outside contribution from the roots $x_{j\ell}$ of the first normalized polynomial in ball $j$ is

$$
 \prod_\ell\left(\frac{a_i-a_j}{p^e}
                  +p^{d_i-e}u_i z-p^{d_j-e}u_j x_{j\ell}\right).
$$

On expanding in elementary symmetric functions of the $x_{j\ell}$, every nonconstant dependence on these functions carries an extra factor of $p$. Thus agreement of the monic coefficients modulo $p^t$ gives agreement of this product and its inverse modulo $p^{t+1}$. The estimate applies separately to the outside product of either color, including both products in the even central equations. For fixed $W_i$, changing $g_i$ by a multiple of $p^t$ changes the remainder by a multiple of $p^{t+1}$ as well. Only terms of positive degree in $W_i$ can depend on the divisor.

For an ordinary pair solve the remainder equations at all terminals. Under reflection solve them at one representative per reflected pair and impose the vanishing equations at the center when present. Choose every root increment as a multiple of $p^a$ to pass from precision $p^a$ to $p^{a+1}$. In the symmetric construction reflect the representatives, interchanging colors in odd degree. The extra power just proved applies to reflected partners as well, so the correction systems are independent at this step. The limiting roots exist by completeness.

In the ordinary case all second-color factors divide $J$, giving all $n$ zeros with multiplicity. In the symmetric case each representative gives its size in zeros of $J$ by the same divisibility. Evenness gives as many zeros in its reflected partner. The central order of vanishing supplies its entire size, apart from the case of an empty central branch where none is needed. Thus $J$ has at least $n$ zeros in disjoint balls counted with multiplicity. Its degree is at most $n-1$ unless it vanishes identically. This proves sufficiency.

## A finite set of states

Appending a digit to $m-1$ gives $n-1=p(m-1)+(p-1-j)$. In addition to the two sets only $\min(m,p-1)$ is needed for the caps. Start at size one, allowing leading zeros. If the new size is still below $p$, read the corresponding terminal data directly.

After the first nonzero digit the double empty and double full states are absorbing. There is always a full position. For the double full state distribute single deficits at distinct positions in pairs, adding zero if needed. If a later digit equals $p-2$, the deficit is one. The unique missing position $b$ gives $D(a)=a-b$ running through all nonzero values at full positions. If $A_m$ is proper both next sets are empty. Otherwise choose $b=0$ so the central test disappears and both sets become full.

Consequently a state other than these two can arise only if the digits below the leading nonzero digit of $n-1$ avoid $p-2$. Counting at most $(p-1)^r$ strings of length $r$ gives

$$
 \#\{n\le X:(A_n,B_n)\notin\{(\varnothing,\varnothing),(U_*,U_*)\}\}
                 =O_p\big(X^{\log_p(p-1)}\big).
$$

This bounds exceptional unit restrictions and changes due to reflection. It includes no assertion that the lower bound is usually attained, since the double empty state is excluded from this count.

A further useful rule is that if $A_m=U_*$ then $A_n=U_*$. For $j=0$, $B_n=B_m$ by the central test. For $j>0$ and $m\ge2$, choose $d_0=1$ or $2$ according to the parity of $j$ and distribute the rest in opposite pairs of single deficits. Then $B_n=U_*$.

## Explicit tables at five and seven

Let $E=\{\pm1\}$, $P=\{\pm2,\pm3\}$, $Q=\{\pm1,\pm2\}$ and abbreviate $U_*$ as $T$. At five, sizes one to three have both sets full and size four has $(E,E)$. At seven, sizes one, two and four have both sets full. Size three has $(T,P)$, size five has both empty, and size six has $(E,E)$. The transitions from $(E,E)$ are indexed by the deficit $j$, starting at zero.

$$
\begin{array}{cc|ccccccc}
 p & & 0&1&2&3&4&5&6\\ \hline
 5&A_n&E&\varnothing&E&T&T&-&-\\
 5&B_n&E&\varnothing&E&T&T&-&-\\
 7&A_n&E&\varnothing&\varnothing&E&T&T&T\\
 7&B_n&E&\varnothing&\varnothing&E&T&T&Q
\end{array}
$$

At five the two sets always agree. The state $(E,E)$ arises from four by repeated applications of $m\mapsto5m$ or $5m-2$. At seven let $\mathcal E$ be the closure of six under $m\mapsto7m$ and $7m-3$. This is precisely the set producing $(E,E)$. The complete discrepancies for $r\ge0$ are

$$
 n=3\cdot7^r:\ (T,P),\qquad n=(7m-6)7^r,\ m\in\mathcal E:\ (T,Q).
$$

Thus the least exponent is unchanged even when some lowest units disappear. For instance at $n=36$ the lower exponent is six, but a symmetric pair with unit $\pm3$ modulo seven needs at least seven. Up to $7^k$ there are exactly $2^k-1$ discrepancies. The first family contributes $k$, the second $\sum_{i=0}^{k-2}(k-1-i)2^i$. There are $2^i$ words at depth $i$ in $\mathcal E$, each with $i+1$ digits in $m-1$. The two operations append distinct digits, the discrepancy appends a third, and multiplication by seven appends the maximal digit.

For a direct check at seven with deficit six, write $[x]$ for the representative of $\pm x$ in $\{1,2,3\}$. Evaluate $D=X^{d_0}\prod_{i=1}^3(X^2-i^2)^{d_i}$ on the full positions. For all permutations of the middle column one obtains

$$
\begin{array}{c|c|c}
 d_0 & (d_1,d_2,d_3)&\{[D(a)]:d_a=0\}\\ \hline
 0&(3,0,0)&\{1\}\\
 0&(2,1,0)&\{2,3\}\\
 0&(1,1,1)&\{1\}\\
 2&(2,0,0)&\{1,2\}\\
 2&(1,1,0)&\{3\}\\
 4&(1,0,0)&\{1,3\}\\
 6&(0,0,0)&\{1\}
\end{array}
$$

Only a singleton in the last column can work. No row has just two as its value, excluding $[u]=3$. Without reflection the deficit list $(0,0,1,0,1,1,3)$ gives $[D]=2$ at all three full positions $0,1,3$, supplying the missing class.

## Reproduction

In the code directory run

```
node local-72b.cjs
```

The program enumerates nondecreasing lists of roots and pairs the resulting polynomials by their nonconstant coefficients. It checks symmetry on the lists themselves. Ordered-pair counts for each positive sign representative are given below. Its negative has an equal, separately counted number of pairs.

$$
\begin{array}{cc|l|l}
 p&t&\text{ordinary}&\text{symmetric}\\ \hline
 5&1&(5,5)&(1,1)\\
 5&2&(10,5)&(2,1)\\
 5&3&(5,5)&(1,1)\\
 5&4&(5,0)&(1,0)\\
 7&1&(7,7,7)&(1,1,1)\\
 7&2&(14,14,14)&(2,2,2)\\
 7&3&(14,7,21)&(0,1,3)\\
 7&4&(7,7,7)&(1,1,1)\\
 7&5&(0,0,0)&(0,0,0)\\
 7&6&(7,0,0)&(1,0,0)
\end{array}
$$

The other part enumerates all deficits for transitions from $(E,E)$. The size cap is automatic here because $m\ge p-1$ whenever this state occurs. These computations certify the two finite tables. The lifting and arbitrary-length conclusions use the proof.
