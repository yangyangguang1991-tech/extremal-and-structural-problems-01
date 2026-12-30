# Reciprocal sine margins, unit scaling and constant coverings

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W351 · First edition

A one-percent margin in the reciprocal sine estimate yields an application to maximal periods under a bound on the scaled inverse sum.

## Scope of the combined argument

Multiplication by a unit permutes residue classes but can change the sum of their positive representatives. The inverse budget is evaluated after scaling. A bound on the direct sum by itself gives no such estimate.

## Articles and computations

The notation and programs in the main text follow A351. Each article below links to its complete argument, sources and reproduction instructions.

- [A351 · Scaling by units in cancellation identities and constant coverings](../../articles/PC-ESP-01-A351/README.md) · [Full text](../../articles/PC-ESP-01-A351/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A351/code/README.md)
- [A349 · Reciprocal sine inequalities at all moduli with a one-percent margin](../../articles/PC-ESP-01-A349/README.md) · [Full text](../../articles/PC-ESP-01-A349/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A349/code/README.md)

## Main text

**Result.** A bound on the sum of the scaled inverse exponents forces all phases of a vanishing sum and gives cancellation at every nonidentity root of the same order or a divisor of it. The same criterion on a maximal period group forces a binary constant covering. We include the row classification of [companion note PC-ESP-01-A349](../../articles/PC-ESP-01-A349/paper.md) with its computations. The applications only need its threshold-one case.

## Cancellation under a scaled inverse sum bound

Let $q\ge3$ and $u_i$ be distinct units modulo $q$ without complementary pairs. Take integers $v_i$ and let

$$
 f(z)=\sum_{i=1}^n\frac{z^{v_i}}{1-z^{u_i}},\quad \zeta=e^{2\pi i/q},\qquad
 L=\min_{(t,q)=1}\sum_i|tu_i^{-1}|_q .
$$

Under $L\le1.01q$, $f(\zeta)=0$ if and only if $q=2^n-1$ and, after permutation, some unit $c$ and integer $\gamma$ satisfy

$$
 u_i\equiv c\,2^{i-1},\qquad v_i\equiv\gamma+u_i/2\pmod q.
$$

Here division by two is modular in the odd modulus of the conclusion. A single term cannot vanish. With two terms equality of magnitudes requires complementary exponents, excluded here. Assume $n\ge3$.

Choose a minimizing $t$. Conjugate the cancellation by $\zeta\mapsto\zeta^{h}$ for $h=u_i^{-1}$, and divide by term $i$. Each other magnitude is $w_q(|u_j/u_i|_q)$ in the notation of the row theorem below. The numbers $a_i=|tu_i^{-1}|_q$ have $|a_i/a_j|_q=|u_j/u_i|_q$. The triangle inequality gives row sums at least one. The theorem forces $q=2^n-1$ and a complete orbit, with every sum exactly one. Taking inverses reverses this orbit.

Each other normalized term is negative real since their sum is minus one. For a successor $u_j\equiv\pm2u_i$ and $\Delta=v_j-v_i$ the ratio is

$$
 \zeta^{h\Delta}\frac{1-\zeta}{1-\zeta^{\pm2}}
 =\frac1{2\cos(\pi/q)}
 \begin{cases}
  \exp(\pi i(2h\Delta-1)/q)&+2,\\
  -\exp(\pi i(2h\Delta+3)/q)&-2 .
 \end{cases}
$$

The negative sign would require the odd integer $2h\Delta+3$ to be divisible by $2q$. The positive sign requires $2h\Delta-1\equiv q\bmod 2q$, or equivalently $2\Delta\equiv u_i\bmod q$ since $q$ is odd. Therefore $v_i-u_i/2$ is constant around the cycle.

Conversely at any nonidentity $q$th root the denominators are nonzero by the unit condition. Use $w=z^{u_i/2}$ and $w/(1-w^2)=1/(1-w)-1/(1-w^2)$. The second term cancels against the next first term and $z^\gamma$ is common. In particular the exponents sum to zero modulo $q$. Complementary pairs already give a nonempty zero sum. Thus with the stated inverse sum bound we get the positive-exponent lower bound of [Graham and O'Bryant, Conjecture 5.1](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=20), and the antecedent in their [Conjecture 6.1](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=21) is impossible under its subset restriction. A small direct sum of exponents does not establish our inverse sum hypothesis.

## Application to a maximal period group

Adopt [Graham and O'Bryant's covering hypotheses](https://arxiv.org/pdf/math/0407306#page=7). Let $m,Q\ge3$, distinct integers $0<a_i<Q$ have $\gcd(Q,a_1,\ldots,a_m)=1$, and assume no nonempty proper subset of the numerators sums to zero modulo $Q$. For integer shifts $r_i$ put

$$
 B_i=\{\lfloor jQ/a_i\rfloor+r_i:j\in\mathbb Z\},\qquad
 g_i=\gcd(Q,a_i),\quad d_i=Q/g_i,\quad b_i=a_i/g_i .
$$

Suppose every integer belongs to the same number of sets. Let $q$ be an occurring reduced period with no proper multiple among the $d_i$, and $I=\{i:d_i=q\}$. If $\min_{(t,q)=1}\sum_{i\in I}|tb_i|_q\le1.01q$, then $Q=q=2^m-1$ and for a unit $\delta$ and integer $\gamma$,

$$
 a_i\equiv\delta\,2^{m-i},\qquad r_i\equiv\gamma-\delta^{-1}2^{i-1}\pmod Q
$$

after permutation. Conversely these parameters give a constant covering.

Indeed the support modulo $d_i$ is $r_i-b_i^{-1}j$ for $0\le j<b_i$, by testing whether the interval $[b_i(x-r_i),b_i(x-r_i+1))$ contains a multiple of $d_i$. In the Fourier sum on the group of order $Q$ at frequency $Q/q$, repetition gives zero unless $q\mid d_i$, leaving precisely $I$. Summing the geometric series and cancelling $(Q/q)(1-\zeta^{-1})$ gives

$$
 \sum_{i\in I}\frac{\zeta^{r_i}}{1-\zeta^{-b_i^{-1}}}=0 .
$$

At $q=2$ there could be only one distinct reduced numerator and no cancellation. At larger $q$ the group has distinct reduced numerators without complementary pairs. Apply the preceding result to $u_i=-b_i^{-1}$ and $v_i=r_i$. It gives $q=2^{|I|}-1$ and positive doubling in reverse order for the $b_i$, so $\sum_{i\in I}b_i\equiv0\bmod q$. This forces $I$ to be the full covering. The equal $g_i$ must then be one. Substitution of $\delta=-2c^{-1}$ gives the claimed formulas.

Conversely the same telescoping identity at each nonzero frequency makes the covering constant by Fourier inversion. A proper nonempty sum of the unscaled powers is strictly between zero and $Q$, and unit scaling preserves nonvanishing. Any counterexample must therefore violate the scaled budget in every maximal period group. We have not shown the budget to be automatic.

## Classification of reciprocal sine rows

Let $A$ consist of $n\ge3$ distinct integers coprime to $q$ with $1\le a<q/2$ and $\sum_{a\in A}a\le1.01q$. For the least absolute residue $|\,\cdot\,|_q$ define

$$
 r_{ab}=|ab^{-1}|_q,\qquad
 w(r)=\sin(\pi/q)/\sin(\pi r/q),\qquad
 S_a=\sum_{b\ne a}w(r_{ab}),\qquad F(A)=\min_a S_a.
$$

The numerator $a$ indexes the row. There is no exponential lower bound on $q$ in this result. Put $D_n=\{2^j:0\le j\le n-2\}$.

**Theorem.** The complete list at $F(A)\ge0.967$ is

$$
\begin{array}{c|l|c}
 q&A&F(A)\\\hline
 2^n-1&D_n\cup\{2^{n-1}-1\},\ n\ge3&1\\
 2^n+1&D_n\cup\{2^{n-1}\},\ n\ge5&2\cos(\pi/q)-1\\
 11&\{1,2,3,4\},\ \{1,2,3,5\}&T
\end{array}
$$

Here $T=w_{11}(3)+w_{11}(4)+w_{11}(5)$ with the subscript specifying the modulus. The integer interval check below gives

$$
 0.967136742208932617\le T\le0.967136742208932620.
$$

Hence among all sets outside the two displayed families the largest minimum is exactly $T$ and only the two sets at eleven attain it. At threshold one only the first family remains. The budget factor 1.01 is sufficient. No optimality of that factor is claimed.

[Graham and O'Bryant, Conjecture 5.2](https://mathweb.ucsd.edu/~ronspubs/05_02_fraenkel_tiling.pdf#page=20) imposes an upper bound on the numerator sum and suggests an ordinary residue set. The [public trureturing counterexample](https://www.trureturing.org/research/graham-obryant-inverse-sine-conjecture52-refutation/) replaces the largest power by its negative residue. Its family and the telescoping check are prior work. The question here is which other choices can occur. The sign issue concerns a necessary row test. A counterexample to that test's proposed conclusion does not supply a Beatty covering.

For $n\ge3$ distinct positive representatives with sum at most $q$, a complementary pair leaves no room for the third term. Replacing each representative by its least absolute residue preserves the absolute sines. Removing the diagonal one leaves our threshold one. The least representatives in the first family sum to $q-1$. Changing $r$ to $q-r$ costs $q-2r$, so only the largest may change. This proves the two-choice correction at every modulus.

**Method and attribution.** [Tan and Zhang, Theorem 4.2 and Sections 5 to 7](https://arxiv.org/pdf/2609.01570v2#page=10) establish a deficient row for the subcritical range $3a<q$ and total at most $q$. We use their organization by divisors in the smallest row and by the least element that is not a power of two. Here elements near half the modulus are allowed. The proof accounts for both the excess in the sum and the deficit in the row threshold. It uses new finite searches at these parameters.

## Concentration in the smallest row

Every row has distinct ratios at least two. For $1\le r\le q/2$, with $z=r^2/q^2$,

$$
 1/r\le w(r)\le\frac1{r(1-5z/3+10z^2/13)}
 \le1/r+\frac{5r}{2q^2}\le1/r+\frac5{4q}.
$$

The lower bound is the sine multiple inequality. For $t=\pi r/q$ the alternating series gives $\sin t/t\ge1-t^2/6+t^4(1/120-t^2/5040)\ge1-t^2/6+t^4/130$. This last polynomial in $t^2$ decreases through $10z\le5/2$. For the next step use

$$
 (1+5z/2)(1-5z/3+10z^2/13)-1=z(65-265z+150z^2)/78\ge0 .
$$

The quadratic decreases on $[0,1/4]$ and is positive at its right endpoint.

Suppose every row reaches $0.967$. Write $s=\min A$, $m=n-1$, $H_a=\sum_{b\ne a}1/r_{ab}$. Let $G$ consist of those $b>s$ in $A$ dividing $q-s$ or $q+s$, and $B=A\setminus(G\cup\{s\})$, $W=\sum_{b\in B}b$. For $b>s$ write $r_{sb}b=kq\pm s$ with $k\ge1$. For $b\in B$ we have $k\ge2$, whence

$$
 (q-s)(1-H_s)=q-\sum_{a\in A}a+
 \sum_{b\ne s}\left(b-\frac{q-s}{r_{sb}}\right)\ge-0.01q+W/2 .
$$

The left side is below $0.033q+5m/4$. Also $(q-s)H_s\le\sum_{b\in G}b+W/2$. Thus

$$
 W<0.086q+2.5m,\qquad s+\sum_{b\in G}b>0.924q-2.5m,\qquad
 S_a\le H_a+5m/(4q).
$$

The sum budget gives $n(n+1)\le2.02q$. Two searches below settle $7\le q\le2047$. From now on $q\ge2048$, so $m/q<0.0315$, $W/q<0.165$ and the sum on $\{s\}\cup G$ exceeds $0.845q$. As $s\le1.01q/3$, the set $G$ is nonempty.

## Eliminating a minimum above one

Suppose $s>1$ and put $x=\min G$. No element of $A$ properly divides $x$. Such a divisor larger than $s$ would belong to $G$, and $s\mid x$ would imply $s\mid q$. Thus $r_{xb}b=kq\pm x$ with $k\ge1$ for every $b\ne x$. If $b\in G$ is larger than $x$ and $k=1$, then $b$ divides $x-s$ or $x+s$, forcing $b=x+s$. Allowing also $s$ and all of $B$ to have $k=1$, we get

$$
 H_x\le\frac{1.01q-x}{2q-x}+\frac{q(W+x+2s)}{(q-x)(2q-x)} .
$$

This charges every term first at denominator $2q-x$ and adds the difference for possible exceptions.

Let $u=x/q\le1/4$. For $s\le q/16$, the facts $(1-u)/(2-u)\le1/2$ and $1/((1-u)(2-u))\le16/21$ give

$$
 S_x\le29/42+0.01\cdot4/7+(0.165+1/8)16/21+1.25\cdot0.0315<0.967 .
$$

For $s>q/16$ we have $n\le16$. Writing $Dx=q\pm s$ gives $\gcd(s,x)=1$ and $3\le D<17$. If $s\mid q\pm x$ then $s\mid D\pm1$, impossible for $s>128$. We can replace $x+2s$ by $x+s\le2x$. Since $(1+u^2)/((1-u)(2-u))\le17/21$, we have

$$
 S_x\le17/21+0.01\cdot4/7+(0.086+37.5/2048)16/21+18.75/2048<0.967.
$$

If $x>q/4$, then $|G|\le4$, so $m\le4+\sqrt{2W}<0.015q$ and $W<0.1235q$. For $b\in G$ the quotients $(q\pm s)/b$ when integral are below $q/2$ and give the distinct ratios in row $s$. Four such points would force $s<0.01q$ and all quotients below 4.04, leaving just two, three and four. With three points and quotient two, the budget implies $s+(q-s)/2+q/2<1.01q$, hence $s<0.02q$. Again the quotients must be two, three and four, costing at least $13(q-s)/12>1.01q$. Therefore the reciprocal sum over $G$ is at most $5/6$, including the case of three quotients all at least three. It follows that

$$
 S_s\le5/6+0.1235/(2-1.01/3)+1.25\cdot0.015<0.967 .
$$

This proves $s=1$.

## The first divisor that is not a power of two

Take the smallest such $y$ in $G$ if one exists, $Dy=q+\sigma$ with $\sigma=\pm1$. First suppose $D\ge3$. For $b\in G$, $tb=q+\epsilon$ with $\epsilon=\pm1$ gives $r_{yb}=|ty|_q$. If $b=2$, either available sign is valid.

Write $y=2^vh$ with odd $h\ge3$. The sum $p$ of one and the smaller elements of $G$ dividing $y$ is at most $2^{v+1}-1\le2y/3-1$. Their reciprocal contribution is $p/y$. Terms with $b>y$ in $G$ and $ty\le q/2$ contribute at most $b/[y(q-1)]$ each. The combined bound is

$$
 \frac py+\frac{1.01q-y-p}{y(q-1)}\le\frac23+\frac{0.01}{y},
$$

by monotonicity in $p$ and its upper bound. A point of $B$ cannot divide $y$ and costs at most $b/(q-y)$. With

$$
 X=\{b\in G:b<y,\ b\nmid y\},\qquad C=\{b\in G:b>y,\ ty>q/2\},
$$

we obtain the inequality used in the middle range,

$$
 S_y\le\frac23+\frac{0.01}{y}+
 \frac{0.086q+2.5m}{q-y}+\frac{5m}{4q}+\sum_{b\in X\cup C}1/r_{yb}.
$$

For $2048\le q<65536$ the first integer bound below has maximum $0.954197699$. We now take $q\ge65536$.

For $b\in X$ we have $r_{yb}\ge(q-y)/b>q/y-1$. Write $y=\rho b+r$ with $1\le r<b$. Then $t=\rho D+j$ with $j=(Dr+\epsilon-\sigma)/b$ an integer strictly between zero and $D$ since $D\ge3$. The number $ty$ is congruent to $jy+\rho\sigma$. This last integer and its complement $(D-j)y-(\rho+1)\sigma$ are at least $y-\rho-1\ge(y-1)/2$, since $b\ge2$ and $r\ge1$. Thus

$$
 r_{yb}\ge\max(q/y-1,y/2-1)\ge\sqrt{q/2}-1.
$$

For $b>y$ in $G$ we have $t<D$, or $tb-Dy\ge D>2$. Hence $ty<q$. In $C$,

$$
 r_{yb}=q-ty=(D-t)y-\sigma=t(b-y)-\epsilon .
$$

The $t$ are distinct, as a repetition forces $t\mid2$ and only $t=2,\ b=(q-1)/2$ is possible there. Among the first $i$ points ordered by increasing distance, at least one has $D-t\ge i$ and at least one has $b-y\ge i$. Each $t>q/(2y)$, so the $i$th distance is at least $i\max(y,q/(2y))-1\ge i(\sqrt{q/2}-1)$. Since $X$ contains only powers of two, the total exceptional contribution is at most

$$
 \frac{\log_2 q+1+\tfrac12\log(2.02q)}{\sqrt{q/2}-1}<\frac{23}{180}.
$$

The numerator has logarithmic derivative below $2/(16q)$ and the denominator above $1/(2q)$ in this range. At the starting point use $\log\sqrt{2.02\cdot65536}<6$ and $\sqrt{32768}>181$. With $y\ge3$, $y\le(q+1)/3$, $m/q<0.0056$ we have

$$
 S_y<0.67+1.501(0.086+2.5\cdot0.0056)+1.25\cdot0.0056+23/180<0.967 .
$$

This leaves only the possible exceptional divisor $y=(q-1)/2$.

## The point near half the modulus

Let $Z$ be the largest power of two in $\{1\}\cup G$. For $b\in G$, $r_{1b}\le(q+1)/b$ and $\sum_{b\in G}1/b\le1+2/(q-1)$. Consequently

$$
 (q-1)\sum_{b\in G}(w(r_{1b})-1/r_{1b})
 \le\frac{5(q^2-1)}{2q^2}(1+2/(q-1))<4 .
$$

For $B$ use $5/4$ per term in the scaled error. Put $h=|B|\le\sqrt{2W}<\sqrt{0.33q}$. The smallest-row estimate gives

$$
 W/2-0.01q\le(q-1)(1-H_1)\le0.033q+4+1.25h .
$$

Combining this with $(q-1)H_1\le\sum_{b\in G}b+W/2$ yields

$$
 W/q\le0.086+8/q+2.5\sqrt{0.33/q}<0.122,\qquad
 1+\sum_{b\in G}b>0.887q .
$$

For the second bound use $0.967q-4-1.25h-W/2$ as a lower bound. If all these points are powers of two, $2Z-1>0.887q$ and $Z\mid q\pm1$, forcing $q=2Z+1$. Otherwise the exceptional point $y=(q-1)/2$ occurs and is not a power of two. Now $2Z-1+y>0.887q$, hence $Z>0.193q$ and $q=dZ\pm1$ for $d=2,3,4,5$. The choices $2Z+1$ and $4Z+1$ would make $y$ a power of two. The choice $2Z-1$ violates $Z<q/2$.

For $d=3,5$ examine row $y$. At a power of two $b\le Z/2$, $r_{yb}=|(2b)^{-1}|_q$ since $2y\equiv-1$. As $2b\mid Z$, the inverse up to sign is $dZ/(2b)$ before taking the least representative. For $b=1$ the least representative is $(q-1)/2$ and for $b>1$ the quotient is below $q/2$. Thus $1/r_{yb}\le2b/(q-1)$. At $Z$ the distance is $(q-d)/2$ since $Z^{-1}\equiv\pm d$ and $d$ is odd. No term of $B$ divides $y$. Therefore

$$
 S_y\le\frac{2Z}{q-1}+\frac2{q-5}+\frac W{q-y}+\frac{5m}{4q}
 <0.668+0.001+0.244+1.25\cdot0.0315<0.967.
$$

We are left with $2Z+1$ or $4Z-1$, both of the form $q=2^k\pm1$ with $k\ge10$. The subgroup $P$ generated by two up to sign has order $k$ since $1<2^j<q-1$ for $0<j<k$. It contains $\{1\}\cup G$.

## Excluding outside points

If $A\setminus P$ is nonempty take its least member $x$. All outside points belong to $B$, so $x<0.122q$. Other outside points are larger and give reciprocal sum at most $W/(q-x)$. Even using all of $P$, the ratios $x/b$ form a disjoint doubling orbit. Write $R\ge3$ for its smallest representative. If $R\ge4k/3$, the reciprocal sum is at most $3/4$. Otherwise consider $r_j=|2^jR|_q$ for $0\le j<k$. Terms before $2^jR$ reaches $q/2$ contribute less than $2/R$. For the rest $\ell=k-j\ge1$ gives

$$
 2^\ell r_j\equiv\pm R\pmod q,\qquad 2^\ell r_j>R,\qquad
 2^\ell\le2R\,2^k/q<2R+1 .
$$

Thus $r_j\ge(q-R)/2^\ell$. The distinct powers of two here sum to less than $4R$. Since $2^k-1\ge96k$ for $k\ge10$, $R<q/72$ and the complete reciprocal sum is below $2/3+4/71<3/4$. This gives $S_x\le3/4+0.122/0.878+1.25\cdot0.0315<0.967$, impossible.

Within $P$, telescoping $\csc t=\cot(t/2)-\cot t$ with $z=\pi/q$ gives the full off-diagonal sum

$$
 \sin z\sum_{j=1}^{k-1}\csc(2^jz)=\cos z-\sin z\cot(2^{k-1}z)
 =\begin{cases}1&q=2^k-1,\\2\cos z-1&q=2^k+1.\end{cases}
$$

If $A$ is a nonempty proper subset, some $a\in A$ has $|a/2|_q\notin A$, losing at least $w(2)\ge1/2$ in that row. Hence $A=P$.

## Attainment and the exceptional modulus

Both complete orbits consist of units, with sums $q-1$ and $q-2$ respectively. In the plus family the deficit is $4\sin^2(\pi/(2q))<10/q^2$, sufficient from $q=33$ onward. At nine and seventeen the interval calculation gives upper bounds below $0.880$ and $0.966$. At threshold $0.999$ the plus family begins at $q=129$, since $4\sin^2(\pi/130)>0.001$ by the cubic lower bound, and $10/129^2<0.001$. The deficit never vanishes at finite $q$.

At eleven all five unit classes form a group. On deleting $b_0$ every remaining row loses one term from $w(2)+w(3)+w(4)+w(5)$. The largest possible loss $w(2)$ occurs at $a=|2b_0|_{11}$. The budget permits only deletion of four or five. The minimum is $T$ for both sets. Together with the following finite calculations this proves the theorem.

## Two small-modulus searches

For $7\le q\le2047$ use the integer budget $B_0=\lfloor101q/100\rfloor$, the threshold $L=967M/1000$ and integer contributions $U_{xb}\ge M w(r_{xb})$. Record every set of at least three selected units whose upper sums reach $L$. Continue searching for extensions even after a set qualifies.

**Increasing order.** The C# search uses extended Euclid for inverses and $M=10^{10}$ with

$$
 U_{xb}=\left\lceil\frac{3Mq^2}{r_{xb}(3q^2-5r_{xb}^2)}\right\rceil ,
$$

valid by $\pi^2<10$ and the cubic lower bound on sine. With remaining budget $R$, available suffix $J$ and deficits $d_x=L-\sum_{b\text{ selected},\,b\ne x}U_{xb}$, any nonnegative coefficients $c_x$ and price $\lambda\ge0$ must satisfy

$$
 \sum_x c_x d_x\le\lambda RM+
 \sum_{b\in J}\max\left(0,\sum_x c_x U_{xb}-\lambda Mb\right).
$$

Subtract the price from each selected new term, discard negative remainders and extend to all of $J$. The right side cannot increase when the suffix shrinks, so failure also rules out all later siblings at this level.

The single-row choices $(c_x,\lambda)$ are $(1,0),(q-x,1),(2(q-x),1)$. For the minimum $s$ and any other selected $x$ the joint test uses $(c_s,c_x,\lambda)=(2(q-s),2(q-x),3)$. At $s=1$ it also uses $(2(q-s),q-x,2)$. At $s>1$ the joint suffix is enlarged to all units $b>x$ for caching. A positive remainder then requires $4(q-u)U_{ub}>3Mb$ for at least one of $u=s,x$. Hence the union of the two corresponding lists suffices. The C# compiler checks integer overflow.

**Fractional bound.** The other search uses trial multiplication for inverses and $M=10^8$ with $U_{xb}=\lceil M/r_{xb}\rceil+\lceil3Mr_{xb}/q^2\rceil$. Fix the minimum $s$ and write $\sigma_b=(q-s)U_{sb}-Mb$. Summing over the selected $b>s$ gives a necessary lower bound $(q-s)L-(B_0-s)M$ on their total surplus. Thus a point is impossible if

$$
 -\sigma_b>(B_0-q)M+(q-s)(M-L)+\sum_{j>s}\max(0,\sigma_j).
$$

For each row sort the remaining points by decreasing $U_{xb}/b$, comparing integer cross products. Allow the final point to be used fractionally. Filling in this order maximizes the relaxed upper sum by moving cost from lower ratios to available higher ratios. With $q\le2047$, $n\le63$ the comparison products are below $2^{53}$.

Branch on the first available member of a completion in the ordering of a row of largest deficit. Earlier choices are banned in later siblings and restored at the parent. Each extension has one first point. A suffix whose fractional bound fails cannot contain a completion. The other deficient rows also receive the fractional test.

## Comparing the survivors

$$
\begin{array}{l|r|r|r|r|r|r}
 &\text{nodes}&\text{tests}&\text{depth}&\text{raw}&\text{rejected}&\text{kept}\\\hline
 \text{increasing}&13196341&26386872&13&19&2&17\\
 \text{fractional}&325458&738740&12&27&10&17
\end{array}
$$

The shared interval routine starts with $\pi=16\arctan(1/5)-4\arctan(1/239)$. The tangent of four times the first arctangent is $120/119$. Subtraction of the second angle gives tangent one in the first quadrant. Enclose the alternating arctangent sums by truncation at indices 23 and 24 starting from zero, and the sine sums at 15 and 16. Round each term outwards on a grid of $10^{-30}$. Check the arguments are on the increasing branch of sine and divide outwards at scale $10^{18}$. The minima of the row lower and upper endpoints enclose the minimum true row sum.

The two searches agree after exact orbit identification and interval testing. The minus moduli are $7,15,31,63,127,255,511,1023,2047$ and the plus moduli are $33,65,129,257,513,1025$. The remaining two lists are the exceptions at eleven. The minimizing rows for deletion of five and four are one and three respectively. At seventeen the plus upper endpoint is $0.965946199367803558$. The review checks all 2041 consecutive modulus records, capacities, budgets, ordering, distinctness and the exact surviving lists. Reviewing its summary alone cannot establish that every branch was visited.

## Two bounds in the middle range

For $2048\le q\le65535$ let $n_0$ be the largest integer with $50n_0(n_0+1)\le101q$, and replace $m$ by $n_0-1$. Include every candidate $1<b<q/2$ dividing $q\pm1$. Take each candidate $y$ that is not a power of two and has $2y\ne q-1$. Both methods examine 997666 pairs $(q,y)$.

The first factors $q-1$ and $q+1$ by divisor enumeration. Apply the middle-range inequality including every possible smaller power of two not dividing $y$ and every possible member of $C$. Rounding each term upwards at scale $10^9$ gives the maximum $0.954197699$ at $(2081,694)$.

The second generates $q=bc\pm1$ and recomputes inverses by extended Euclid. For $P=2^{v_2(y)+1}-1$ use the baseline

$$
 P/y+(B_0-P-y)/(y(q-1)).
$$

The baseline increases with $P$. It budgets all larger divisors at $b/(y(q-1))$ each. Charge smaller exceptions fully and add $\max(0,1/r_{yb}-b/(y(q-1)))$ at larger divisors. For $b>2y$ we have $ty\le q/2$ because $tb=q\pm1$ and $t\ge2$. At $b=2y$ the distance is $(q-1)/2$. Neither case needs a positive correction. Keep the previous bounds on $B$ and sine errors. At scale $10^6$ the maximum is $0.938954$ at $(2303,768)$.

Both implementations verify ceilings by multiplication on both sides. The controlling products are at most $(43\cdot65535+1250\cdot364)10^9$ or $21846\cdot65535\cdot10^6$ plus a denominator, below $2^{53}$. Both bounds are strictly below $0.967$.

## Reproduction

Run the following from the code directory with Python 3.11, PowerShell 7.7 and Node.js. The option on each of the three generators is essential for the stated threshold.

```
python -B reconstruct.py 173-sharp
node 173-fraction.cjs --sharp
node 173-box.cjs --sharp
node 173-box2.cjs --sharp
node 173-interval.cjs
node 173-sharp-review.cjs
python -B budget-constants.py
```

The first command creates a fresh search and compares the ordered JSON records. The three Node generators write the fractional list and the two middle-range summaries to standard output. Compare parsed values with the named reference tables in the code guide. The review uses the supplied tables and the shared interval routine. The last program checks the numerical inequalities of the large-modulus argument by rational arithmetic.

## Attribution within the study

**A349 and A351.** The full margin argument in A351 includes the exception at eleven. The scaled inverse budget is a distinct hypothesis from a bound on the direct representative sum.
