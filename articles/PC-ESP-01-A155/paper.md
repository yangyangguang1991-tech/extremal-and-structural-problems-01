# A divisibility interval for ideal Prouhet-Tarry-Escott constants from plane curve bounds

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A155

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## A uniform interval from equal-value pairs

Let $n\ge4$ and let $p$ be prime. Put

$$
      \rho=\frac{31+\sqrt{1505}}{16},\qquad \theta=\frac{\rho}{\rho-1}.
$$

**Theorem.** If $n+2\le p\le1+\theta n$, no two monic split degree-$n$ polynomials over $\mathbb F_p$ have nonzero constant difference. Thus $p$ divides the constant of every ordinary integer solution. The exact local minimum is one.

The proof first treats the interval ending at $1+35n/27$. A second-moment congruence then extends it to the displayed irrational endpoint. The finite parts concern distributions on multiplicative orbits. They do not enumerate polynomials. Other arguments using derivative identities and interpolation appear in [companion note PC-ESP-01-A153](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A153/paper.md) and [companion note PC-ESP-01-A154](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A154/paper.md).

The multiplicity polynomial is due to [Rees and Smyth](https://doi.org/10.1007/BFb0084888). We use the explicit statements in [Coppersmith, Mossinghoff, Scheinerman and VanderKam, Proposition 2.1 and Lemma 2.1](https://arxiv.org/pdf/2304.11254#page=5), including the general interval $n+2\le p<(7n+9)/6$. See also [Caley, Chapter 4](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/15979d95-3eb1-42e3-8101-ef89e4e9bbbe/content#page=35) and [Mossinghoff, p. 4](https://arxiv.org/pdf/2612.08505#page=4). Earlier computations cover individual primes beyond that general range. The [Chebyshev bound of Niedbala Giraudin](https://hexagonmath.org/pdf/2611.00618v1) concerns the size of the constant under real splitting.

## The multiplicity polynomial

Suppose two monic split polynomials $F,G$ over $\mathbb F_p$ have degree $n$ with $n+2\le p$ and $F-G=C\ne0$. Write $d=p-n-1$ and take the signed multiplicities as ordinary integers,

$$
 m_a=\operatorname{ord}_a F-\operatorname{ord}_a G,\qquad
                \sum_a m_a=0,\qquad\sum_a |m_a|=2n .
$$

The absolute sum uses disjointness. Define

$$
 h(X)=-(X^p-X)\left(\frac{F'}F-\frac{G'}G\right)
        =\frac{C(X^p-X)F'}{FG}.
$$

The logarithmic derivatives have at most simple poles, all rational. Since $(X^p-X)'=-1$, this is a polynomial with $h(a)\equiv m_a\bmod p$. Its degree is exactly $d$ because $n<p$. Thus each specified integer multiplicity occurs at most $d$ times.

## Orbits of the multiplicative symmetry group

Translate the variable so that the coefficient of $X^{d-1}$ is zero, possible because $d<p$. Use $h$ for the translated polynomial. For a residue $a$ let $[a]_p$ denote its representative of least absolute value. Translation preserves the distribution, so $\sum_x|[h(x)]_p|\le2n$. This avoids any assumption that the original signed multiplicities were already centered representatives.

Let $K$ consist of the nonzero $\alpha$ with $h(\alpha X)=h(X)$, and write

$$
 k=|K|,\qquad D=d/k,\qquad P=(p-1)/k,\qquad n=k(P-D).
$$

The leading term shows $k\mid d$. We have $P/D\ge\rho$ by the endpoint condition. There are $P$ orbits of $K$ on nonzero inputs. Write $b_t$ for the number with centered output $t$, extending by zero outside the representative range. Put $c=[h(0)]_p$. Fiber size and total absolute value imply

$$
       0\le b_t\le D,\qquad\sum b_t=P,\qquad
          |c|+k\sum |t| b_t\le kC_0,\quad C_0=2(P-D).
$$

## The collision curve

Consider $Q(X,Y)=(h(X)-h(Y))/(X^k-Y^k)$. All denominator factors divide the numerator. The numerator is squarefree because it has no common factor with $h'(X)$, whose possible factors over the algebraic closure are vertical lines. There is no rational line component left in $Q$. Indeed horizontal and vertical components are impossible. An identity $h(\alpha Y+\beta)=h(Y)$ with $\alpha\ne0$ forces $\beta=0$ by the coefficient of $Y^{d-1}$, then $\alpha\in K$. These factors were removed. Homogenization introduces no line at infinity.

For $m=d-k>0$, [Carlin and Voloch, Theorem 1](https://web.ma.utexas.edu/users/voloch/Preprints/carlin.pdf#page=1), a version of the Stohr-Voloch bound allowing reducible curves, gives at most $m(m+p-1)/2$ rational projective points since $m<p$. This bounds the affine count too. At $m=0$ the quotient is nonzero constant. Distinct nonzero orbits of equal value supply $k^2\sum b_t(b_t-1)$ ordered pairs on the curve. Pairs involving zero supply another $2k b_c$, with nonzero denominator in all cases. Consequently

$$
               2\sum b_t^2+\frac4k b_c\le B,\qquad
                        B=(D+1)P+(D-1)^2 .
$$

## A direct verification of the curve estimate

Over the algebraic closure take $J=(X^p-X)Q_X+(Y^p-Y)Q_Y$. If an irreducible $f$ divides both $Q,J$, squarefreeness gives

$$
                    f\mid(X^p-X)f_X+(Y^p-Y)f_Y.
$$

For a line $X=\alpha Y+\beta$ this would imply $\alpha^p=\alpha$, $\beta^p=\beta$, already excluded. A nonlinear component has $f_Y\ne0$ since its degree is below $p$. Choose a point $(a,b)$ on it with $a\notin\mathbb F_p$ and $f_Y(a,b)\ne0$. The excluded loci contain only finitely many points of this component. Use a formal expansion $X=a+u$, $Y=b+c_1u+c_r u^r+\cdots$ with $c_r\ne0$ and $2\le r\le\deg f<p$. Indeed substitution of the tangent into $f$ has this order by the unit partial derivative, and cannot vanish identically.

The divisibility would give $(X^p-X)Y'=Y^p-Y$. Comparing $u^{r-1}$ gives $(a^p-a)rc_r=0$ after canceling the common linear term when $r=2$. This is impossible. Thus there is no common component. At every rational affine zero of $Q$ we have $J=0$ and $\nabla J=-\nabla Q$. The local quotient has length at least two, since the two linear parts span at most one direction. Bezout's theorem bounds the sum of intersection multiplicities by $m(m+p-1)$, proving the estimate.

## A quadratic constraint

For $\alpha,\beta>0$ use $f_t=(\alpha-\beta |t|)_+$. Nonnegativity of $\sum(b_t-f_t)^2$ gives

$$
                \sum b_t^2\ge2\alpha P-2\beta C_0-\sum f_t^2 .
$$

When $\rho D\le P<5D$, set $\alpha=(P+2D)/7$ and $\beta=(P+9D)/70$. Then $4\beta<\alpha\le5\beta$ and direct summation gives

$$
 \sum f_t=P,\qquad \sum|t|f_t=C_0,\qquad
 \sum f_t^2=\frac{4P^2+2PD+9D^2}{35}\le\sum b_t^2\le B/2 .
$$

It follows that

$$
                8P^2-31PD-17D^2-35P+70D-35\le0.
$$

For $P\ge35D/8$ the left side increases strictly in $P$. Evaluation at that endpoint gives $4D^2-665D-280\le0$, so $D\le166$ in this portion.

For $P\ge5D$ take $\alpha=D$, $\beta=D/5$. Then $(6DP-13D^2)/5\le B/2$, or $(7D-5)P\le31D^2-10D+5$. Substituting $P\ge5D$ gives $4D^2-15D-5\le0$, so $D\le4$. In particular $P\le829$ suffices for the combined finite ranges above $35D/8$. This does not yet bound $k$.

## Moment congruences

Write $M_j=\sum t^j b_t$ for $1\le j\le4$. Since $4d<p-1$, summing $h^j$ over the field gives zero. Thus

$$
                 c^j+kM_j\equiv0,\qquad M_j\equiv P c^j\pmod p.
$$

Put $u=C_0-\sum |t|b_t$. We have $|c|\le ku$. If $|M_1|+u\le P$ then $|c+kM_1|\le kP=p-1$, forcing $c=-kM_1$ and $|M_1|\le u$. We use these congruences both at the boundary and in the finite search.

## Extending the boundary

Consider $\rho D\le P<35D/8$ with $D\ge65$. Keep the first choice of $\alpha,\beta$ and put $\delta=5\beta-\alpha=(5D-P)/14$. Then $\delta\ge5D/112$ and $\beta>19D/100$. Define

$$
 E=\sum_t(b_t-f_t)^2+2\beta u+
              2\sum_{|t|\ge5}(\beta|t|-\alpha)b_t .
$$

Expanding gives $E=\sum b_t^2-\sum f_t^2$. Since $8P^2-31PD-17D^2\ge0$ by the definition of $\rho$,

$$
               E\le(P-2D+1)/2\le6D/5.
$$

In particular the integer $u$ is at most three. For $|t|\ge8$ even one orbit would cost at least $2(\delta+3\beta)>6D/5$, so the support ends at seven. By symmetry of $f$, Cauchy-Schwarz inside $[-4,4]$ and the tail bound outside it,

$$
             |M_1|\le\sqrt{60E}+7E/(2\delta)
                       \le\sqrt{72D}+94.08.
$$

This plus three is below $P$ for $D\ge65$, hence $|M_1|\le u$.

Let $V=\sum t^2 f_t=(40P-60D)/7$ and $r_t=t^2-4|t|+2$. The two exact sums for $f$ imply

$$
           M_2-V=-4u+\sum_t r_t(b_t-f_t).
$$

On $|t|\le4$ the sum of the squared $r_t$ is 24. Outside it the weights at five, six and seven are $7,14,23$. They are positive. Thus $M_2\ge V-12-\sqrt{24E}>3P+3$, since $V-3P=(19P-60D)/7$ and $P>4.36D$.

For the upper bound use $r_t x\le(x^2+r_t^2)/2$ inside. Outside, put $w_t=\beta|t|-\alpha$. For $x\ge0$,

$$
                 r_t x\le x^2/2+w_t x+(r_t-w_t)_+^2/2 .
$$

At six and seven $w_t$ already exceeds $r_t$ for $D\ge65$. Only the two indices of absolute value five may add an error. Therefore

$$
 M_2-V\le E/2+12+(7-\delta)_+^2-(4+\beta)u
          <15D/14-4u^2 .
$$

Indeed $3D/5+12+(7-5D/112)_+^2<15D/14$ at 65 and the margin increases thereafter. Also $4+\beta>12$ and $u\le3$. As $4P-V=(60D-12P)/7\ge15D/14$, this proves

$$
                      3P+3<M_2<4(P-u^2).
$$

The moment congruences imply $p\mid M_2+kM_1^2$. Let $l$ be the positive quotient. If $kl\le3$, then $M_2\le3P+3$. If $kl\ge4$, then $M_2=klP+l-kM_1^2\ge4(P-u^2)+l$, since $k\le kl$. Both contradict the strict interval. This leaves only $D\le64$ below $35D/8$.

## Exhaustion of the finite ranges

First remove the unknown scale. Necessarily $p=kP+1$ divides

$$
 G=\gcd(PM_2-M_1^2,\ P^2M_3-M_1^3,\ P^3M_4-M_1^4).
$$

The first entry is $\sum_{s<t}b_s b_t(s-t)^2>0$ because $b_s\le D<P$. Thus $G>0$ and it suffices to try $kP+1\le G$. Even composite odd divisors of this form may be retained for a stronger exclusion.

Enumerate counts in order $0,-1,1,-2,2,\ldots$, relaxing the centered representative restriction. Each count is between zero and the smaller of $D$ and the remaining population $s$. Reject when $s>0$ and the current absolute index times $s$ exceeds the remaining absolute-value budget. This terminates since the absolute indices grow. Other consumed budgets are checked at every step.

To accelerate the search set $A=70\alpha$, $T=70\beta$, $h_t=A-T|t|$. Each nonnegative integer choice $v$ costs

$$
              E_t(v)=(70v-h_t)^2-\min(0,h_t)^2
                       \ge(70v-\max(0,h_t))^2 .
$$

Expanding and using both budgets gives

$$
 \sum E_t(b_t)\le2450B-140AP+140TC_0+A^2+2\sum_{j=1}^4(A-jT)^2 .
$$

With remaining budget $r$ it suffices to try $|70v-\max(0,h_t)|\le\lfloor\sqrt r\rfloor$, deducting the exact cost. Ending when the population is exhausted can omit only nonnegative costs at subsequent zero counts. For a completed vector test the first-moment restriction, then $G$, then odd divisors of the required form. For each, the center would be $[-kM_1]_p$, subject to $|c|\le ku$ and $k(B-2\sum b_t^2)\ge4b_c$.

## Reproduction and numerical precision

Run in the code directory.

```
node local-74c.cjs
node boundary-check.cjs
```

The first program treats $P\ge35D/8$ through the proved bounds. The second uses $1\le D\le64$, $8P<35D$ and the exact test $8P^2-31PD-17D^2\ge0$ in the range $P>4D$. The six counters in order are parameter pairs entering the search, completed distributions, survivors of the first-moment test, survivors of the gcd size test, odd divisor candidates and candidates passing the center bound.

$$
\begin{array}{c|rrrrrr}
 \text{main}&202&18808365&949259&887203&0&0\\
 \text{boundary}&22&34385891&1649795&1266307&0&0
\end{array}
$$

The fifth column already rules out every distribution. For the stated bounds $P\le829$ and $C_0<1660$, so $|M_j|\le C_0^j$. The first three moments and $P^2M_3-M_1^3$ stay below $2^{53}$ in absolute value, as does the fourth moment itself. The fourth congruence is formed with arbitrary-precision integers before reduction by the earlier gcd. The square root estimate is corrected by testing integer squares in both directions. These finite exclusions and the preceding analytic argument together prove the theorem.

## Consequences for the local problem

Any ordinary integer pair reduces modulo $p$, forcing divisibility throughout the stated range. The exact minimum over $\mathbb Z_p$ is one. Take $F=\prod_{i=0}^{n-1}(X-i)$ and $G=F-p$. Since $n<p$, the $n$ simple roots of the reduction lift separately. The construction does not establish attainment over the ordinary integers.
