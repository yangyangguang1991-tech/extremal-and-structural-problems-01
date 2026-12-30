# Minimum valuations for ideal Prouhet-Tarry-Escott constants over the 3-adic integers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A146

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## Statement over the 3-adic integers

No symmetry is imposed. The unit at the lowest possible valuation is part of the question.

Write $H=v_3(C)$ and $c=3^{-H}C$. Put $L(1)=0$ and, for $n\ge2$,

$$
 k=\lfloor\log_3(n-1)\rfloor,\qquad
 L(n)=\sum_{i=1}^k\lceil n/3^i\rceil=v_3((n-1)!)+k,\qquad
 d=3^{k+1}-n .
$$

The factorial identity follows by writing each summand as $1+\lfloor(n-1)/3^i\rfloor$. Call $n$ exceptional if $n\ge2$ and

$$
                         d\in\bigcup_{s=0}^{k-2}[3^s,2\cdot3^s).
$$

An empty index range gives no exceptions. The exact criterion for a prescribed nonzero difference is as follows.

$$
\begin{array}{c|l}
 \text{condition} & \text{allowed units }c\\ \hline
 H<L(n) & \text{none}\\
 H=L(n),\ n\text{ exceptional} & \text{none}\\
 H=L(n),\ n=3^j,\ j\ge1 & c\equiv4\text{ or }-4\pmod9\\
 H=L(n),\ \text{all other sizes} & \text{all}\\
 H>L(n) & \text{all}
\end{array}
$$

For example $L(26)=L(27)=12$. At exponent twelve no unit works in size 26, while exactly two classes modulo nine work in size 27. These lower bounds apply also to integral pairs. Attainability over the local ring does not imply attainability over the ordinary integers.

[Filaseta and Markovich](https://people.math.sc.edu/filaseta/papers/PTEProblemPaper2016Submitted.pdf#page=4) discuss local existence, and [Coppersmith and coauthors](https://arxiv.org/pdf/2304.11254#page=7) tabulate divisibility information. [Niedbala Giraudin](https://hexagonmath.org/pdf/2611.00057v1) studies the dyadic symmetric case. See [Crane and Kopp](https://www.lms.ac.uk/sites/lms.ac.uk/files/files/NLMS_492_for_web.pdf#page=25) for stability of simple roots. [Coshida (Theorem 1 and Lemma 2)](https://hexagonmath.org/pdf/2612.03780v3#page=1) gives the minimum six at size eleven and a residue count argument. [Corollary 6](https://hexagonmath.org/pdf/2612.03780v3#page=5) implies the full ternary spectrum there by compactness of the root tuples and density of the admissible integer differences in $3^6\mathbb Z_3$. The ball decomposition also appears in [companion note PC-ESP-01-A143](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A143/paper.md). The tree criterion is shared with [companion note PC-ESP-01-A147](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A147/paper.md), which uses a different terminal calculation and imposes reflection.

For $t\ge4$ write $m=\lceil t/3\rceil$ and $t=3m-j$, $0\le j\le2$. Then $L(t)=m+L(m)$ and $L$ is nondecreasing. The exceptional sizes satisfy

$$
 t\text{ exceptional}\quad\Longleftrightarrow\quad
 m\text{ exceptional}\quad\text{or}\quad
 \big(j=1,\ m=3^r,\ r\ge2\big).
$$

Indeed $k(t)=k(m)+1$ and $d(t)=3d(m)+j$. The intervals with $s\ge1$ descend to those for $m$, and $s=0$ requires $d(m)=0$, $j=1$, $k(t)\ge2$.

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

## The two low-order parameters

Use $p=3$ from now on. On any mixed ball set $W=c/U$, so the remainder target in a ball with remaining valuation $h$ is $3^h W$. Write

$$
 W(z)\equiv\eta(1+3\ell z)\pmod9,\qquad
          \eta\in(\mathbb Z/9\mathbb Z)^\times,\qquad \ell\in\mathbb F_3 .
$$

For $i=0,1,-1$ let $t_i$ be the size of the child at $z=i+3w$ and $S_i$ the sum of its first-color roots in $w$ coordinates modulo three. Empty sums are zero. Passing to the child introduces the inverse factors $(i-j+3w-3x)^{-1}$ for the normalized roots $x$ of its siblings. Consequently

$$
\begin{aligned}
 \eta_i&\equiv\eta(1+3\ell i)
 \prod_{j\ne i}(i-j)^{-t_j}
 \left(1+3\sum_{j\ne i}\frac{S_j}{i-j}\right)\pmod9,\\
 \ell_i&\equiv-\sum_{j\ne i}\frac{t_j}{i-j}\pmod3,\qquad
 S\equiv\sum_i i\,t_i\pmod3.
\end{aligned}
$$

Here $S$ is the parent sum. In particular $\eta_i\bmod3$ is independent of the sums, and $\ell$ refers to the inverse outside product. At the root $\eta=c\bmod9$ and $\ell=0$.

## One or two roots per color

A singleton at any remaining valuation $h\ge0$ can be closed directly. Fix the first root $a$ in any residue and take the second root $b=a+3^h W(b)$ by contraction. For size two and $h=0$ choose both first roots congruent to $a$ and the second roots congruent to $a\pm1$ if $\eta=1\bmod3$. Interchange these choices if $\eta=-1\bmod3$. The first sum $2a$ can be prescribed arbitrarily modulo three. Vary the two roots in distinct classes. The linearized columns of the remainder equation are distinct monic linear polynomials up to unit factors, hence independent. The effect of a change of divisor on the remainder of $W$ has an extra factor of three because the nonconstant terms do. Successive corrections therefore solve to all orders. For size two with $h>0$ use two distinct singleton children with remaining valuation $h-1$, choosing their positions to prescribe the sum.

## A triple via a scaled remainder

At a terminal of size three the two colors each lie in one residue. Put $z=r+\epsilon w$ with $\epsilon=\pm1$, making their roots $3x_i$ and $1+3y_i$ in the new coordinate. Write

$$
\begin{aligned}
 U(r+\epsilon w)/U(r)&=1+3l w+9m w^2+\cdots,\qquad
 c/(U(r)\epsilon^3)=1+3\gamma,\\
 P(w)&=\big(U(r+\epsilon w)/U(r)\big)\prod_{i=1}^3(w-3x_i).
\end{aligned}
$$

The sign $\epsilon\equiv\eta\bmod3$ is forced by reduction. Here $l\equiv-\epsilon\ell\bmod3$. Use $S,R$ for the first two elementary symmetric functions of the $x_i$ and $T,Q$ for those of the $y_i$. Reduce $P(1+3v)-(1+3\gamma)$ modulo $\prod_i(v-y_i)$. The remainder is $3E_0+9E_1v+27E_2v^2$, with integral coefficients after the indicated divisions. Expansion gives

$$
\begin{aligned}
 E_0&\equiv l-S-\gamma+3(m-lS+R)\pmod9,\\
 E_1&\equiv1-2S+l+3(R+l+2m-Q)\pmod9,\\
 E_2&\equiv1-S+T\pmod3 .
\end{aligned}
$$

For the constant term use $P(1)$. For the next two use $P'(1)/3$ and $P''(1)/6$ after normalization. The cubic coefficient before reduction is $27\bmod81$, so reduction contributes $-3Q$ to $E_1$ and $T$ to $E_2$ at these precisions. Degrees at least four vanish at the displayed precisions by the powers of three from substitution.

The combination $E_1-2E_0$ forces $\gamma\equiv1-l\bmod3$. Changing $r$ changes $\gamma$ by $\ell$ times the increment modulo three, by the inverse outside factor. Thus the exact necessary residue test is

$$
                          \ell\ne0\quad\text{or}\quad\eta\equiv\pm4\pmod9 .
$$

To prove sufficiency choose such a residue, set $D=(1-l+2\gamma)/3$ and use $E_0,E_2,(E_1-2E_0)/3$ as equations. They are integral analytic functions of the offsets. Their zero conditions modulo three are

$$
                  S=-1-l,\qquad T=S-1,\qquad R+Q=D+l+2lS .
$$

At least one sum is nonzero. In that triple translating all coordinates by $b$ preserves the sum and changes the second symmetric function by twice the sum times $b$ modulo three. Thus the last equation can always be met. In the same triple at least two entries differ. Opposite changes in two differing coordinates preserve the sums but give a nonzero first variation of the second symmetric function. The three gradients are independent. Successive corrections by multiples of $3^a$ therefore solve to precision $3^{a+1}$ and converge. We must still justify this rank argument for coupled terminals.

## Which ordinary subtrees can occur?

For size $t$, following a largest child at each step until size at most three costs at least $L(t)$. This follows by induction using the terminal bound, or directly because at depth $i$ the selected size is at least $\lceil t/3^i\rceil$. At $h=L(t)$ with $t\ge4$ no child can exceed $m=\lceil t/3\rceil$, since the function $v+L(v)$ is strictly increasing. Some child has size $m$ and is itself at equality. Call these children full.

At $h\ge L(t)+1$ there is no condition on $(\eta,\ell)$. At equality the rule for ordinary subtrees is

$$
\begin{array}{c|l}
 t &\text{condition}\\ \hline
 \text{exceptional}&\text{impossible}\\
 3 & \ell\ne0\ \text{or}\ \eta\equiv\pm4\bmod9\\
 3^r,\ r\ge2 & \ell=0\ \text{and}\ \eta\equiv\pm4\bmod9\\
 \text{otherwise}&\text{unrestricted}.
\end{array}
$$

In the constructions a first sum $S=0$ is available if $3\mid t$, and every $S$ is available otherwise.

**Necessity.** The terminal analysis starts the induction. An exceptional $m$ makes equality impossible by the full child. If $t=3m-1$ and $m=3^r\ge9$, sizes must be $m,m,m-1$. Each full child has $\ell_i\ne0$ by the unequal sibling sizes modulo three, contradicting its power-of-three requirement. For $t=3m$ with $m$ a positive power of three all sizes equal $m$. Each $S_i$ must vanish since a terminal triple has one residue per color and a larger full power splits equally. Hence $\ell_i=0$ and

$$
                      \eta_i\equiv-\eta(1+3\ell i)\pmod9.
$$

Indeed the products of the two differences are $-1$ at zero and $2$ at the two other positions, and $2^m\equiv-1\bmod9$. All three targets must be $\pm4$ with the same sign, as they agree modulo three. This forces $\ell=0$ and $\eta\equiv\pm4\bmod9$.

**Construction.** Size three with $h\ge1$ uses three singletons. Above size three distribute as evenly as possible. The sizes are $m,m,m$ or $m,m,m-1$ or $m,m-1,m-1$. The position of the unequal child gives any requested $S$ when $3\nmid t$. With a surplus of at least one, every child also has a surplus of at least one, and their sums can all be set to zero. At equality outside the exceptional set, $m$ is nonexceptional and every smaller child has surplus.

For $t=3m$ the necessity calculation suffices if $m$ is a power of three. Otherwise there is no restriction. For $t=3m-1$ a full power $m\ge9$ has already been excluded. At $m=3$ both full triples have nonzero $\ell_i$ and are admissible. For $t=3m-2$ the unique full child has $\ell_i=0$. If $m$ is a positive power of three, one smaller sibling has size $m-1$ prime to three and can supply any sum. Its coefficient after division by three in the transfer factor is a unit. Varying the sum runs through all three lifts of the fixed target residue modulo three, one of which is $4$ or $-4$. Other full sizes have no extra restriction. This induction assigns sums and residues first. A simultaneous lift is still required.

## Coupling the terminal equations

Only the balanced trees just constructed are needed. At the critical budget all non-singleton terminals have the same size, two or three, since every path losing even one at any depth has surplus thereafter. At a surplus budget split all small balls further to singletons if necessary. Choose the first roots in all singleton balls at the outset. For these balls solve for the second roots after the other first roots have been fixed.

When the remaining terminals have size two, fix their initial residues and update their monic polynomials simultaneously. Distinct terminal centers $a_i,a_j$ at depths $d_i,d_j$ have $e=v_3(a_i-a_j)<\min(d_i,d_j)$. A first root in the latter enters the outside factor at the former as

$$
              (a_i-a_j)/3^e+3^{d_i-e}z-3^{d_j-e}x .
$$

Thus input root agreement modulo $3^a$ gives outside agreement modulo $3^{a+1}$. The two simple corrections preserve input precision, so fixing the choice of moving roots gives convergence.

For triples, the common initial residue in a ball can be changed without affecting another target modulo nine. Each increment already carries a factor of three in the outside factor and the three equal linear contributions add another factor of three. After fixing these residues the individual fine variables enter with $3^{d_j+1-e}$, divisible by nine. In the constant outside factor modulo 27 the dependence on any other triple therefore uses only its sum $S_j$ modulo three, with equal linear coefficients and no quadratic contribution. The normalized slope $l$ is a sum of reciprocals of units times signed powers $3^{d_i-e-1}$, so its residue modulo nine is unchanged. These conclusions also hold coefficientwise for the series in the fine variables, by expanding inverse units about their fixed parts.

It follows that the first two normalized equations modulo three determine all $S_i,T_i$ locally. In the last equation $D_i$ can depend only on the already determined external sums modulo three. The sum-preserving directions used above affect only the last equation in their own blocks. Thus the combined Jacobian has full row rank. Correct all triples simultaneously one ternary digit at a time. The limiting zero remainders give divisibility with multiplicity, including repeated roots. In either construction the second factors in distinct balls are coprime over $\mathbb Q_3$ and have total degree $n$, proving $F-C=G$ by monicity.

## Simple roots

The same differences occur with simple roots. Indeed the common derivative of the two monic polynomials is nonzero of degree $n-1$ and vanishes to order at least $e-1$ at every root of multiplicity $e$ on either side. Thus there are at least $n+1$ distinct root values in total. The equations fixing the first $n$ power-sum differences to $0,\ldots,0,-nC$ have full rank over $\mathbb Q_3$ by any $n$ columns at distinct values, a scaled Vandermonde matrix. For each repeated pair, opposite coordinate changes give a tangent direction separating it. A finite union of proper subspaces cannot cover the tangent space over this infinite field. Choose a direction separating every repeated pair. Solving for the independent columns by the local implicit function theorem and moving the free variables along the projected direction gives an analytic curve. For sufficiently small nonzero parameters all roots separate and remain integral, with the exact same difference.

## Reproduction

In the code directory run

```
node ternary-units.cjs
```

The first check multiplies the translated polynomials and divides by the second monic cubic for every $l\bmod9$, $m\bmod3$, $\gamma\bmod9$ and both triples modulo three. There are 177147 tests and 81 admissible parameter triples. The second check enumerates possible child sizes and sums directly from the transfer equations, storing the possible parent sums as three bits. It checks all six unit classes at $L(n)$ and $L(n)+1$ for every $3\le n\le250$, giving 2976 tests and 15634 cached states. The exceptional sizes in that range are

$$
                 26,\ 76,77,78,80,\ 226,\ldots,234,\ 238,239,240,242 .
$$

The state search is a finite cross-check of the classification using its terminal test. The proof of the terminal lift and the unrestricted size range is analytic.
