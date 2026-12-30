# The exact dyadic valuation spectrum of ideal Prouhet-Tarry-Escott constants

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A143

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## Exact local spectrum

For $n\ge1$ let $k(n)$ be the least valuation for split pairs over $\mathbb Z_2$ without any symmetry condition. Every nonzero $C$ with $v_2(C)\ge k(n)$ occurs, including every choice of odd unit. We have $k(1)=0$ and, for $n\ge2$,

$$
 k(n)=v_2((n-1)!)+\lfloor\log_2(n-1)\rfloor
 -{\bf1}_{\{\exists j\ge0:\ 4\cdot2^j<n\le5\cdot2^j\}}.
$$

For example the minima at sizes $8,9,10,11,12,13,14,15,16$ are $6,9,9,11,11,13,13,14,14$. The theorem concerns local arithmetic. See [companion note PC-ESP-01-A144](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A144/paper.md) for the additional constraints imposed by reflection. The ordinary lifting argument is reproduced there so the two papers can be read separately.

[Filaseta and Markovich (p. 4)](https://people.math.sc.edu/filaseta/papers/PTEProblemPaper2016Submitted.pdf#page=4) discuss local existence and dyadic bounds at sizes eight and nine. [Bera and Nair](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/213/1/115521/newton-polygons-and-the-constant-associated-with-the-prouhet-tarry-escott-problem) studied the integer bounds at ten and twelve. [Niedbala Giraudin (Theorems 9.7 and 10.1)](https://hexagonmath.org/pdf/2611.00057v1#page=14) gives the symmetric dyadic minimum eleven at size eleven. See also the papers on [the bounds at 15 and 20](https://hexagonmath.org/pdf/2611.00058v1) and [the exact symmetric dyadic minima at 13 and 15](https://hexagonmath.org/pdf/2611.00571v1).

[Coshida (Theorem 1)](https://hexagonmath.org/pdf/2612.03780v3#page=1) gives the same minimum eleven without symmetry. [Lemmas 2 and 4](https://hexagonmath.org/pdf/2612.03780v3#page=2) contain the residue count rule and the odd-sibling obstruction for a four-root terminal in that setting. [Corollary 6](https://hexagonmath.org/pdf/2612.03780v3#page=5) also implies the full size-eleven dyadic spectrum. Its admissible integer differences are dense in $2^{11}\mathbb Z_2$, and the local root tuples lie in a compact space. The argument here works for arbitrary size. Local attainment does not bound the gcd of integer constants from above.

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

## The exceptional dyadic terminal

Take $p=2$. In a terminal of size four call the even color the first, interchanging the roles locally if needed. Write the roots as $2a_i$ and $1+2b_i$ with $A_j,B_j$ the elementary symmetric functions of the offsets $a_i,b_i$. In $f-g$ the quadratic coefficient is $4(A_2-B_2)-6-6B_1$. Divisibility by four forces $B_1$ odd. The linear coefficient is $4+6B_1+8B_2+8B_3-8A_3$, so $W_1\equiv2\bmod4$. Higher terms of degree at least four cannot affect this congruence. In the inverse product defining $W$, only roots in the immediate sibling contribute to $W_1/2$ modulo two, each contributing one. Hence this sibling has odd size. The root ball itself cannot be such a terminal.

The parent has remaining valuation four. The sibling has size at most four. Size three would leave one unit of valuation, too little to divide three roots between two children of size at most one, and three is not terminal. Thus the only possibility is a split of five into four and one, with three further steps along the singleton.

## The ordinary cost function

Compress this exceptional split into a leaf of size five and cost four. The other leaves have size one or two and cost zero. Define

$$
 k(1)=k(2)=0,\quad k(3)=k(4)=2,\quad k(5)=4,\qquad
 k(n)=j+k(j),\quad j=\lceil n/2\rceil\quad(n\ge6).
$$

This sequence is nondecreasing by induction. Every ordinary split into $i$ and $n-i$ costs at least the larger of $i+k(i)$ and $n-i+k(n-i)$, minimized by balancing. This gives two for sizes three and four and five for an ordinary split of size five. A single child costs its entire size before any further descent. Induction up the finite tree proves the lower bound $k(n)$, also for subtrees after compression. An uncompressed four-point terminal alone is excluded from this last assertion.

Conversely every integer budget $h\ge k(n)$ admits a tree. Use $h$ single steps for size one. For size two stop if $h=0$ and split into singletons otherwise. Use the exceptional split for $(n,h)=(5,4)$. In all remaining cases balance the two children, subtracting each size from $h$ in its own branch. This specifies the tree independently of the unit of the target constant.

To see the closed form, ignore the exceptional saving of one at size five. Repeated upward rounding gives the sum of $\lceil n/2^i\rceil$ over $1\le i\le\lfloor\log_2(n-1)\rfloor$. Each summand equals $1+\lfloor(n-1)/2^i\rfloor$. Legendre's formula gives the first two terms in the assertion. The path passes through five precisely on the stated intervals.

## Dependence on the other terminals

For disjoint terminals use coordinates $X=a_i+p^{d_i}u_i z$ with unit $u_i$. In $W_i$ include $u_i^{r_i}$ in the denominator since the monic local factor is expressed in $z$. Put $e=v_p(a_i-a_j)<\min(d_i,d_j)$. The outside contribution from the roots $x_{j\ell}$ of the first normalized polynomial in ball $j$ is

$$
 \prod_\ell\left(\frac{a_i-a_j}{p^e}
                  +p^{d_i-e}u_i z-p^{d_j-e}u_j x_{j\ell}\right).
$$

On expanding in elementary symmetric functions of the $x_{j\ell}$, every nonconstant dependence on these functions carries an extra factor of $p$. Thus agreement of the monic coefficients modulo $p^t$ gives agreement of this product and its inverse modulo $p^{t+1}$. For fixed $W_i$, changing $g_i$ by a multiple of $p^t$ changes the remainder by a multiple of $p^{t+1}$ as well. Only terms of positive degree in $W_i$ can depend on the divisor.

## Lifting an ordinary terminal

Fix the outside unit series and solve $f-g=\operatorname{rem}_g W$. For sizes one and two choose opposite parities for the two colors. The equation holds modulo two. To lift from $2^t$ to $2^{t+1}$ move one second-color root in size one, or one root of each color in size two, by a bit times $2^t$. After division of the change by $2^t$ the columns modulo two are $1$, or $z,z-1$, respectively. The divisor change does not contribute. These bases give every correction.

For size four we have $W_1\equiv2\bmod4$ from the singleton sibling. If necessary use $z\mapsto1-z$ to arrange $W_0\equiv1\bmod4$. Indeed $W(1)-W(0)\equiv2\bmod4$ and the fourth power of the slope is one. Use even first-color roots in this coordinate. With offsets as above the equations modulo eight are

$$
 \begin{aligned}
 4+6B_1&=W_1,\\
 -1-2B_1-4B_2&=W_0,\\
 4(A_2-B_2)-6-6B_1&=W_2,\\
 4+2(B_1-A_1)&=W_3=0 .
 \end{aligned}
$$

They determine $B_1\bmod4$, $B_2\bmod2$, $A_2\bmod2$, $A_1\bmod4$ in order. Both sums are odd. In each list one or three odd offsets give the two possible parities of the second symmetric function. Add two to one entry if necessary to adjust the sum modulo four.

Within each color choose two roots whose difference has valuation one. For $t\ge3$ change these two by

$$
             (2^t d+2^{t-1}e,\ -2^{t-1}e),\qquad d,e\in\{0,1\}.
$$

Opposite increments introduce the root difference in the linear term. The quadratic error is divisible by $2^{2t-2}$, so the polynomial coefficients change by multiples of $2^t$. After division the four columns over $\mathbb F_2$ are $z^3,z^2,(z-1)^3,(z-1)^2$. They are independent by expansion. The same root pairs work at every later stage since their residues modulo four persist. The roots converge.

Make every initial choice and order of correction deterministic. In fixed orientation agreement of the input modulo $2^t$ implies agreement of the output polynomials modulo $2^t$ for $t\ge2$. For size four and $t=2$ this deserves care. The two sums of actual roots are both two modulo four. Expansion gives $z^4-2z^3$ for the even polynomial and $(z-1)^4-2(z-1)^3$ for the odd polynomial modulo four, regardless of the choices at precision eight. The same conclusion holds after the inverse coordinate change.

## Joint solution and verification

For a tree with prescribed cost $v_2(C)$ choose the terminal balls as disjoint residue classes with the prescribed addresses. The path rule fixes the extracted exponent at each of them for every choice of normalized roots. In sizes one and two set the first color even and the second odd. At each terminal of size four the orientation is initially free. Its first-color sum is even in either orientation, so by the outside product formula the choice does not affect any other target modulo four. Higher symmetric functions already carry a factor of four. Compute all required orientations together.

Start with split polynomials in these fixed residue classes. Replace every terminal pair by its local solution for the current outside inputs. All outputs in successive iterations agree modulo two. If the coefficients agree modulo $2^t$, the outside targets agree modulo $2^{t+1}$ and the next outputs agree to that precision. Hence all coefficients converge. The sets of split polynomials with the assigned parities are compact images of products of closed balls. The limits split, and continuity of monic reduction at each finite precision implies the remainder equations.

Now $F-C$ is divisible by each second-color local factor in the original variable. These are coprime over $\mathbb Q_2$ in different balls. They have total degree $n$ and the same monic product as $G$, so $F-C=G$. This proves realization with the prescribed unit.

## Reproduction

Run in the code directory.

```
node local-70.cjs
```

The program compares all binary splits against the balanced recurrence through size 1000 and checks the halving sum with its exceptional saving. It enumerates all eight possible targets modulo eight for a four-point terminal and tests every nonzero binary correction against the kernel modulo sixteen. The field **pass** must be eight. The infinite lifting assertion uses the proof above.
