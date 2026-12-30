# Symmetric ideal Prouhet-Tarry-Escott pairs over the dyadic integers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A144

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## Symmetric valuation spectra

For centered reflection over $\mathbb Z_2$ put $h=v_2(C)$. Define $k(1)=k(2)=0$, $k(3)=k(4)=2$, $k(5)=4$ and $k(n)=j+k(j)$ with $j=\lceil n/2\rceil$ for $n\ge6$. The full list of attainable exponents, with every odd unit at each exponent, is

$$
\begin{array}{c|l}
 n & \text{admissible }h\\ \hline
 1 & h\ge1\\
 \text{odd},\ n\ge3 & h\ge k(n)\\
 2 & h=0\ \text{or}\ h\ge2\\
 \text{even},\ n\ge4 & h\ge k(n)+1+{\bf1}_{\{\text{odd part of }n\in\{1,5\}\}} .
\end{array}
$$

For even sizes four through twenty the successive minima are $4,6,8,11,12,14,16,19,21$. We also determine the spectrum for a nonintegral center below. The underlying ordinary tree and lifting lemmas occur in [companion note PC-ESP-01-A143](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A143/paper.md). We include their proofs to keep the symmetry argument independent.

[Filaseta and Markovich (p. 4)](https://people.math.sc.edu/filaseta/papers/PTEProblemPaper2016Submitted.pdf#page=4) discuss local existence and dyadic bounds. For sizes ten and twelve see [Bera and Nair](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/213/1/115521/newton-polygons-and-the-constant-associated-with-the-prouhet-tarry-escott-problem) on integer bounds and [Niedbala Giraudin (p. 17)](https://hexagonmath.org/pdf/2611.00057v1#page=17) on examples centered at $-1/2$. Niedbala Giraudin gives [the symmetric minimum eleven at size eleven](https://hexagonmath.org/pdf/2611.00057v1#page=15), improves [the bounds at 15 and 20](https://hexagonmath.org/pdf/2611.00058v1) and establishes [the exact symmetric dyadic minima at 13 and 15](https://hexagonmath.org/pdf/2611.00571v1), namely 13 and 14. The bound at twenty concerns symmetric integer solutions.

[Coshida (Theorem 1)](https://hexagonmath.org/pdf/2612.03780v3#page=1) obtains the minimum eleven at size eleven without symmetry. [Lemmas 2 and 4](https://hexagonmath.org/pdf/2612.03780v3#page=2) give related residue and sibling conditions. Here the center and the ground ring matter. Local attainment does not bound the gcd of integer constants from above.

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

## Centered trees

Translate an integral center to zero. A central ball $2^d\mathbb Z_2$ has a central child and an odd child in its normalized coordinates. Reflection fixes that odd child and interchanges its two children. If the odd child is nonterminal, its size is $e=2r$ and its two ordinary subtrees are reflected copies. The cost measured from the central parent runs through every integer at least

$$
                    2r+r+k(r)=3r+k(r).
$$

Indeed entering the odd child costs $2r$ and entering either subtree costs $r$. Neither subtree can be a bare terminal of size four because the sibling would also have size four. For $e\ge4$ this threshold equals $e+k(e)$, and for $e=2$ it equals three.

**Odd total size.** Reflection exchanges colors. For a final singleton with remaining valuation $h\ge1$ put the first root at valuation $h-1$ in the central coordinate. The opposite root is its reflection. Size three at cost two and size five at cost four end instead with an odd terminal of size two or four and one central pair. The central first root then has valuation one or three, respectively. The unit will be determined below.

For size three with a larger cost take a central singleton child and a nonterminal odd child of size two. For size five above its minimum take a central child of size three and a nonterminal odd child of size two. For odd $n\ge7$ take the two nearest halves with the odd size central. The central child has size at least three and the odd branch has even size at least four. Their respective thresholds allow every cost from $k(n)$ upwards. The general lower bound applies, and at size one the difference must be twice a root.

**Even total size.** Reflection preserves each color. Each central ball has even size because nonzero centered roots occur in opposite pairs and any zero multiplicity is even. An odd branch cannot be terminal, since reflection would exchange its two monochromatic children. A central terminal must have size two, since a terminal of size four needs an odd sibling. At size two the cost can be zero, two, or any integer from three upwards. Use respectively a central terminal, one central step to a terminal, or only the odd branch. Cost one is impossible. For the whole size-two problem this is also the obstruction to a difference of squares modulo four.

Let $s(n)$ denote the least cost allowed by these rules for even size at a central ball. These are geometric lower bounds on a subtree, with no assumption that its unscaled polynomials have constant difference. At size four, splitting two and two gives costs two or at least four on the central side and at least three on the odd side. The odd branch alone costs at least six. Single central steps never lower the minimum. Thus $s(4)=4$ with all larger costs attainable.

Induct simultaneously on attainable intervals and $k(n)\le s(n)\le k(n)+2$. At $n=4t\ge8$ the balanced children allow every cost from $2t+s(2t)$ up. In an unbalanced split the larger child has size at least $2t+2$ and the ordinary bound gives at least $2t+2+k(2t+2)\ge2t+s(2t)$. The same lower bound works for the odd branch alone. At $n=4t+2\ge6$ take central size $2t$ and odd-branch size $2t+2$. The latter gives the unavoidable cost $2t+2+k(2t+2)$. The central branch can match this and every larger cost by induction. For central size two its internal budget is at least four, avoiding the gap at one.

Hence

$$
 s(4t)=2t+s(2t)\quad(t\ge2),\qquad
 s(4t+2)=2t+2+k(2t+2)\quad(t\ge1).
$$

For $t\ge1$ the two values $k(2t+2)$ and $k(2t+1)$ agree except at $2t+2=6$, where the former exceeds the latter by one. Thus $s-k$ at $4t+2$ is one except for two at size ten. Doubling an even size at least four preserves the gap. Since the gap at four is two, this proves the stated thresholds and closes the induction. It remains to realize the trees for prescribed units.

## Outside roots in disjoint balls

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

## Reflection and the central singleton

Write $H=F-G-C$. It is even in either parity because $G(X)=-F(-X)$ in odd degree and both polynomials are even in even degree. For two disjoint reflected terminals choose a representative and impose the ordinary equation there. Reflect the roots to the other terminal, exchanging colors in odd degree. The divisibility obtained for $H$ in the representative will automatically reflect as well. Reflected roots still enter the outside products.

In odd degree one central first root $\alpha$ remains. Enforce $H(0)=0$ by setting

$$
             \alpha=-\frac{C}{2\prod_{\beta\in A,\ \beta\ne\alpha}(-\beta)} .
$$

Omit exactly the designated occurrence. If the last central ball has depth $d$ and remaining valuation $h$, the exterior roots contribute their shared depths in the product. All other roots in this final ball, if present, lie at depth $d$ from zero. The path rule therefore gives $v_2(\alpha)=d+h-1$. The zero of $H$ at zero counts at least twice.

## Fixed odd branches in odd degree

At the final size-three ball take $X=2^d(1+2z)$. Reflection acts by $z\mapsto-1-z$. Use first roots $0,r$ and second roots $-1,-1-r$ in this coordinate. Since $f(-1)=1+r$, the choice $r=W(-1)-1$ is even and gives a zero of $H$ at $z=-1$. Reflection gives the second zero at $z=0$.

At the final size-five ball put $X=2^d\eta(1+2z)$ with $\eta=\pm1$. In the central coordinate the singleton is eight times a unit. Its factor is the only outside one whose linear scale has valuation one. Expanding the inverse product gives

$$
 W_1\equiv2\pmod4,\qquad W_2\equiv4\pmod8,\qquad 2^j\mid W_j .
$$

Indeed the inverse square term from that one slope is four times a unit and all other quadratic contributions vanish modulo eight. Changing $\eta$ replaces $W(z)$ by $W(-1-z)$, changing the constant by two modulo four. Arrange $W_0\equiv1\bmod4$.

Fix two first roots equal to $r$, where $r=0$ or $2$. Put $w=z-r$, $\xi=-1-2r$ and $T(w)=W(r+w)/w^2$ near the unit $\xi$. Take

$$
 f=w^2(w^2-Lw+K),\qquad
 L=2\xi-T'(\xi),\quad
 K=\xi^2+\frac{3W(r+\xi)}{\xi^2}-\frac{W'(r+\xi)}{\xi}.
$$

These formulas interpolate the value and derivative of $T$ by the monic quadratic at $\xi$. Since the reflected double root lies there, $H$ has a double zero there and another at its reflection. Reduction gives $L\equiv2\bmod4$. For $r=0$ the value of $K$ modulo eight is $1+3W_0-2W_1+W_2$, hence $1+3W_0$. For $r=2$ it is $1+3W_0-4W_1+27W_2$, hence $5+3W_0$. Exactly one choice gives $8\mid K$. Now $u^2-(L/2)u+K/4$ has two distinct simple roots modulo two. Hensel lifting and $w=2u$ give the remaining even roots. Only the two forced double zeros enter the count.

The formulas for the monic factor lose no precision at or above modulus eight, because only units are inverted. Even if $r$ varies, $f\equiv z^4-2z^3\bmod4$ in the chosen orientation, as follows by expansion.

## The even central terminal

Use $X=2^dz$, $f=z^2-r^2$ and $g=z^2-s^2$. The exterior roots occur in opposite pairs, so $W(z)=V(z^2)$ with all nonconstant coefficients of $V$ divisible by four. We need $s^2-r^2=V(s^2)$.

If $V(0)\equiv1\bmod4$, choose $r=0$ or $2$ so $r^2+V(1)\equiv1\bmod8$. The contraction $u\mapsto r^2+V(u)$ has a fixed point congruent to one modulo eight. Take this point for $s^2$. Otherwise choose $s=0$ or $2$ with $s^2-V(s^2)\equiv1\bmod8$ and use this for $r^2$. Either choice is possible since $V(4)\equiv V(0)\bmod8$. Odd units congruent to one modulo eight are squares by lifting $x+2x^2=(u-1)/8$ and using $(1+4x)^2=u$. The equation remains valid at a double zero of $g$ because $V$ is a series in $z^2$. The output squares agree modulo $2^t$ for inputs agreeing to that precision when $t\ge3$, by contraction in the first case and substitution in the second. Modulo four their parities already determine them.

## Simultaneous convergence

Use the coefficients of normalized monic factors as variables for all disjoint terminals, retaining only one representative of a reflected pair. Reflections act by integral affine changes with unit slope, so they preserve precision. For the central singleton use the unit $\alpha/2^{d+h-1}$. Each disjoint exterior ball makes a contribution at zero with the same extra bit as in the outside product formula. Conversely the singleton is at least one level deeper than its last common level with each outside ball. This holds also in the special endings of size three or five. Thus the update of the normalized singleton and its effect on other targets both gain a bit.

Fix first the parities in ordinary terminals of size one or two, the fixed size-two odd branch and the normalized singleton. The unresolved orientations of quartics and the central quadratic have no influence on outside targets modulo four, since their first-color sums are even and higher symmetric functions already carry factors of four. The orientations can therefore all be fixed from these targets before solving.

Start with split factors respecting these residues and update all representatives simultaneously from their current exterior roots. Use the deterministic lifts above and reflect after every update. Successive outputs agree modulo two. Agreement modulo $2^t$ gives target agreement modulo $2^{t+1}$, and all local rules preserve the latter precision on monic coefficients. Hence the coefficients converge. The sets of split factors with the given parities are compact, being continuous images of products of compact balls. The limiting factors split and obey the local equations by passage to each finite precision.

For every ordinary representative $H$ is divisible by the second-color factor there, by multiplying the remainder equation by the outside unit. Reflection supplies the same number of zeros in the other ball. The even central terminal adds two when present. In odd degree the fixed odd branches contribute two or four zeros when used, and the double zero at zero is separate from all these balls. Counting multiplicities gives at least $n$ zeros for even degree and $n+1$ for odd degree. Since $\deg H\le n-1$ unless $H=0$, we obtain $F-G=C$.

## Nonintegral center

If reflection preserves the union of integral root sets its center has integral double. With nonintegral center a translation gives $X\mapsto1-X$. In even degree this exchanges the parity balls and preserves both colors. They are therefore mixed, of size $n/2$ each. Their splitting threshold is

$$
                 h\ge n/2+k(n/2).
$$

A bare four-point terminal is excluded by its even sibling. Ordinary lifting in one half, reflection and the same convergence argument suffice because $H(1-X)=H(X)$. This equals the ordinary threshold $k(n)$ when $n\ge4$ and gives $h\ge1$ when $n=2$. In odd degree mixed children would have equal size, an impossibility. The only odd terminal is size one, where reflection gives precisely the odd units.

The finite computations in [companion note PC-ESP-01-A145](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A145/paper.md) multiply the factors through degree forty for the integral-center construction. They are checks of the construction. The proof here uses no finite cutoff.
