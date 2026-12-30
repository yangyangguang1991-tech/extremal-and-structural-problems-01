# Reflection symmetry for ideal Prouhet-Tarry-Escott solutions over the 3-adic integers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A147

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## Reflection costs no extra ternary digit

We prove that every constant attainable over $\mathbb Z_3$ is attainable with reflection symmetry. Every reflection $X\mapsto b-X$ with $b\in\mathbb Z_3$ is conjugate by integral translation to negation.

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

The result without reflection is also proved in [companion note PC-ESP-01-A146](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A146/paper.md). We share its ordinary tree criterion and give a different proof of the triple lift, needed here with control on the monic coefficients. [Coshida (Theorem 1 and Lemma 2)](https://hexagonmath.org/pdf/2612.03780v3#page=1) gives the unrestricted minimum six at size eleven and a residue count argument. [Corollary 6](https://hexagonmath.org/pdf/2612.03780v3#page=5) imposes no reflection condition. For comparison [Niedbala Giraudin](https://hexagonmath.org/pdf/2611.00057v1) and [the sequel on sizes thirteen and fifteen](https://hexagonmath.org/pdf/2611.00571v1) study symmetric dyadic valuations.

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

## A triple via direct coefficient comparison

For a triple at zero remaining valuation put $z=r+uw$ with $u=\pm1$, so the two sets of roots in the new coordinate are $3a_i$ and $1+3b_i$. Let $A_i,B_i$ denote the elementary symmetric functions of the respective offsets. Put $V(w)=u^{-3}W(r+uw)$. Terms of degree three and higher in $V$ vanish modulo 27. Comparing the constant, linear and quadratic coefficients of the remainder equation gives, modulo 27,

$$
\begin{aligned}
 V_0&=1+3B_1+9B_2,\\
 V_1&=-3-6B_1+9(A_2-B_2),\\
 V_2&=3+3(B_1-A_1).
\end{aligned}
$$

Hence $V_0-V_1\equiv4\bmod9$. Choose $u$ so $V_0\equiv1\bmod3$. Since $V_0-V_1\equiv u^{-3}\eta(1+3\ell(r-u))\bmod9$, the necessary and sufficient condition to arrange this by choosing $r$ is

$$
                     \ell\ne0\quad\text{or}\quad\eta\equiv\pm4\pmod9 .
$$

Both root sums vanish modulo three. To realize the congruences, first determine $B_1\bmod3$ and $A_1\equiv B_1+1\bmod3$. Choose a lift of $B_1$ modulo nine. The equations now determine $A_1\bmod9$ and $A_2,B_2\bmod3$. Increasing the chosen lift by $3b$ changes $B_2$ by $-b$ and $A_2$ by $b$ modulo three. At most one sum vanishes modulo three. For that triple choose $b$ so the second symmetric function equals two, realized by $0,1,2$. For any nonzero sum $s$ translate $0,0,s$ together. Translation by $v$ changes the second symmetric function by $2sv$ modulo three. Thus every requested value occurs. Adjust one offset per triple by a multiple of three to match the sums modulo nine.

Each color has two roots differing by exactly one power of three times a unit. To lift from $3^a$ to $3^{a+1}$ with $a\ge3$, move one root per color by multiples of $3^a$ and two such first-color roots oppositely by multiples of $3^{a-1}$. The latter linear term contains their difference and the quadratic error is divisible by $3^{2a-2}$. The three normalized columns modulo three are unit multiples of $w^2,(w-1)^2,w$. They are independent. The remainder change from moving the divisor gains a further power of three. Iteration gives an exact local solution.

Fix all choices by an ordering of the residue representatives. The output monic polynomials then retain the input precision for agreement modulo $3^a$, $a\ge3$. For $a=2$ the orientation and sums modulo three are fixed, which already determine both cubics modulo nine. The smaller ordinary terminals have the same precision property.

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

## Central configurations

On a central ball use $X=3^ez$. Let $J=F-G-C$, which is even by reflection. Maintain $\ell=0$ at the center. The outside product for the first color need not be even in odd degree.

**Size one.** Put $a=-3^hW(0)/2$ and use its negative for the second color. Then $J(0)=0$, contributing a double zero. The first sum is zero modulo three for $h>0$ and $-\eta/2$ modulo three at $h=0$.

**Size two.** The outside roots are paired so $W(z)=V(z^2)$ with all nonconstant coefficients of $V$ divisible by nine. Take $f=z^2-r^2$, $g=z^2-s^2$ and require $s^2-r^2=3^hV(s^2)$. For $h>0$ set $s=1$ and use $r^2=1-3^hV(1)$. For $h=0$ and $\eta\equiv-1\bmod3$ take $s=0$, $r^2=-V(0)$. Otherwise at $h=0$ take $r=0$ and $s^2$ the fixed point of the contraction $V$. Every required nonzero square is one modulo three and has a square root by Hensel lifting. These equations give full divisibility also at $s=0$.

**Size three at equality.** Here $\eta\equiv4\sigma^3\bmod9$ with $\sigma=\pm1$. Choose first roots $x,y,z$ congruent to $\sigma$ and their negatives for the other color. Impose $J(0)=J(-3^e x)=0$. Since the second point is a second-color root, this gives

$$
 P=yz=-\frac{W(0)}{2x},\qquad
 M=y+z=-x+\frac{W(0)-W(-x)}{2x^2}.
$$

Set $x=\sigma+3t$, $y=x+3u$, $z=x+3v$. Then

$$
 u+v=\frac{M-2x}{3}\equiv-x\bmod3,\qquad
 uv=\frac{W(-x)-2W(0)+4x^3}{18x}.
$$

All nonconstant terms of $W$ are divisible by nine. The numerator for the product is already zero modulo nine. Varying $t$ changes $W(-x)$ by a multiple of 27 and changes $4x^3$ relative to $t=0$ by $36\sigma^2t$ modulo 27. Select the unique residue $t\bmod3$ making the numerator divisible by 27 and fix its representative. The quadratic for $u,v$ then has nonzero sum and zero product modulo three, hence two simple roots that lift. Evenness gives four zeros counting multiplicities, two at zero and one each at $\pm3^e x$.

For input agreement modulo 27 or better, $x$ is fixed and $P,M$ use only unit denominators. Modulo nine we still have $x+M\equiv0$, $P+xM\equiv-3x^2$, $xP=-W(0)/2$. Thus the monic coefficients lose no precision. Size three with positive remaining valuation uses three singleton children instead.

## Allocating a central ball

For $t\ge4$ use child sizes $t_0,r,r$ at $0,1,-1$ respectively, as follows.

$$
\begin{array}{c|cc}
 t & t_0 & r\\ \hline
 3m & m & m\\
 3m-1 & m-1 & m\\
 3m-2 & m & m-1
\end{array}
$$

The central parity is unchanged. Solve an ordinary subtree at $1$ and reflect to $-1$, swapping colors in odd degree. In the child coordinates the reflection is negation. The transfer rule gives

$$
 \ell_0=0,\qquad \ell_+=r-t_0\bmod3,\qquad
 \eta_0\equiv(-1)^r\eta(1+3(S_- - S_+))\pmod9 .
$$

In a side ball of size at least two the two sums agree modulo three, by the next child counts or by the coefficient below the leading term at a terminal. Hence $S_-=-S_+$. This also holds for even degree with $r=1$. For odd degree and $r=1$ the singleton equation gives $S_-\equiv-S_+-3^{h-r}\eta_+\bmod3$. The center has zero sum modulo three in sizes at least two, by equal side counts or the central constructions. The singleton formulas need only $\eta_i\bmod3$, known before choosing the sums. The same observations apply to a triple with positive budget and its three singletons.

With a surplus every child has a surplus. Choose $S_+=0$ and apply the respective constructions inductively. At equality in a nonexceptional size, $m$ is nonexceptional.

For $t=3m$ use $S_+=0$. If $m$ is a positive power of three all child sums are zero, $\eta_0=\eta_+=-\eta\bmod9$ and $\ell_0=\ell_+=0$. Both critical tests hold. Otherwise the full children are unrestricted. For $t=3m-1$ the center has surplus and $m$ cannot be a power of three at least nine. Use $S_+=0$. At $m=3$ the side slope is one, so the triple is admissible.

For $t=3m-2$ the center alone is full. If $m$ is a positive power of three, $r=m-1\ge2$ is prime to three and the side sum is arbitrary. Then $\eta_0\equiv(-1)^r\eta(1-6S_+)\bmod9$ runs through all lifts of its residue modulo three. One is admissible. Otherwise the center has no extra unit condition and $S_+=0$ suffices.

## Joint solution by successive approximations

Fix the tree and sums first, then propagate the two parameters and choose the terminal residues. Start with arbitrary split monic factors in those classes, respecting reflection. Update all central and representative terminal factors from their current exterior inputs and use reflection on the remaining balls. The data modulo nine used in the tests are unchanged.

For disjoint terminals use coordinates $X=a_i+p^{d_i}u_i z$ with unit $u_i$. In $W_i$ include $u_i^{r_i}$ in the denominator since the monic local factor is expressed in $z$. Put $e=v_p(a_i-a_j)<\min(d_i,d_j)$. The outside contribution from the roots $x_{j\ell}$ of the first normalized polynomial in ball $j$ is

$$
 \prod_\ell\left(\frac{a_i-a_j}{p^e}
                  +p^{d_i-e}u_i z-p^{d_j-e}u_j x_{j\ell}\right).
$$

On expanding in elementary symmetric functions of the $x_{j\ell}$, every nonconstant dependence on these functions carries an extra factor of $p$. Thus agreement of the monic coefficients modulo $p^t$ gives agreement of this product and its inverse modulo $p^{t+1}$. For fixed $W_i$, changing $g_i$ by a multiple of $p^t$ changes the remainder by a multiple of $p^{t+1}$ as well. Only terms of positive degree in $W_i$ can depend on the divisor.

Apply this with $p=3$ and $W_i=c/U_i$ in coordinates of unit multiplier one, keeping the factor $3^{h_i}$ separate for any ball closed with positive budget. Monic reflection preserves congruences. The extra digit therefore applies also to an input coming from the reflected partner of the same representative. Successive iterates agree modulo three. Each update improves agreement by at least one power of three since the local solvers preserve precision from modulus nine onwards. Compactness of the images of the assigned root classes gives split limiting polynomials. All required equations are closed under the limit. In the central triple the chosen $x$ stabilizes as soon as the input stabilizes modulo 27.

Unless identically zero the even polynomial $J$ has degree at most $n-1$. Every ordinary representative supplies its size in zeros counted with multiplicity by the remainder equation. Reflection supplies as many in the disjoint partner. An even center contributes two. An odd center contributes two for a singleton or four for a critical triple. Distinct balls have coprime factors. Thus at least $n$ zeros in even degree or $n+1$ in odd degree force $J=0$.

## Removing multiplicity

For completeness the following interpolation argument from [companion note PC-ESP-01-A145](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A145/paper.md) shows that the symmetry and the prescribed difference can be retained with all roots simple.

## Separating repeated roots at fixed difference

Work over $\mathbb Z_p$ and let $F,G$ be monic split polynomials of degree $n$ with $F-G=C\ne0$. Both can be made simply split by one arbitrarily small common perturbation of degree at most $n-2$. This preserves the constant difference. It can also preserve a specified reflection $X\mapsto b-X$ with $b\in\mathbb Z_p$ when both even-degree polynomials are invariant or the odd-degree polynomials are interchanged up to a minus sign.

For each distinct root $r$ let $H_r$ be its polynomial, $e_r$ its multiplicity and $U_r(X)=H_r(X)/(X-r)^{e_r}$. There are no shared roots. The common nonzero derivative is divisible by the product of all $(X-r)^{e_r-1}$, so $M=\sum_r(e_r-1)\le n-1$. If $M=0$ there is nothing to do.

At each repeated root choose $e_r$ distinct $p$-adic integers $\xi_{r,j}$ of sum zero, for instance consecutive opposite pairs starting at one with zero added for odd length. They need not be distinct after reduction. For $\delta=p^N$ put

$$
 T_{r,N}=U_r(X)\left(\prod_j(X-r-\delta\xi_{r,j})-(X-r)^{e_r}\right).
$$

The coefficients are $O_p(\delta^2)$, meaning bounded by a constant times $|\delta|_p^2$ in absolute value. Interpolate over $\mathbb Q_p$ by the Chinese remainder theorem, choosing the unique $Q_N$ of degree less than $M$ with

$$
               Q_N\equiv T_{r,N}\pmod{(X-r)^{e_r-1}}\qquad(e_r\ge2).
$$

This is a fixed linear map from coefficient data, so $Q_N$ also has coefficients $O_p(\delta^2)$ even if its interpolation matrix has denominators. For large $N$ these are integral. Division of the discrepancy by the fixed monic power preserves this estimate. Hence coefficientwise

$$
 \delta^{-e_r}(H_r+Q_N)(r+\delta t)
       =U_r(r+\delta t)\prod_j(t-\xi_{r,j})+O_p(\delta).
$$

The unconstrained term at order $e_r-1$ contributes only $O_p(\delta)$ after scaling. For a simple root use $\xi_{r,1}=0$ and the same estimate follows directly. Each limit has distinct simple roots at the chosen points. Clear any bounded denominators by a fixed scalar. At each point the value tends to zero while the derivative tends to a nonzero limit, so Hensel's inequality gives a root arbitrarily nearby. The neighborhoods can be made disjoint. Scaling back separates the clusters at different old roots, producing all $n$ roots per polynomial and preserving closeness with multiplicity.

For $\iota(X)=b-X$, choose the lists at reflected roots as negatives of one another, with a symmetric list at a fixed point. Then $T_{\iota(r),N}(\iota(X))=(-1)^n T_{r,N}(X)$. Uniqueness of the interpolant gives $Q_N\circ\iota=(-1)^n Q_N$. No averaging by two is needed, even when $p=2$ and $b/2$ is outside $\mathbb Z_2$. The same derivative budget and interpolation work for any finite set of distinct split levels $H-c_i$ of a monic polynomial $H$.
