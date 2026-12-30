# Asymptotic diameter bounds for integral ideal pairs and a strict gap from degree seven

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A157

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## Fixed-degree bounds

Let $n\ge3$, $c=|C|$ and $D$ be the diameter of two lists of ordinary integers. Put

$$
 m=n-1,\qquad K_n=\frac{n-1}{4^{n-2}},\qquad
 \Phi_n(D)=K_n\prod_{j=1}^{n-1}(D-1-n+2j).
$$

For every diameter we have

$$
                D\le4\left(\frac{c}{4(n-1)}\right)^{1/(n-1)}+4(c/4)^{1/n}.
$$

In particular $\liminf c/D^{n-1}\ge K_n$ on any sequence with $D\to\infty$ for fixed $n$. For all sufficiently large diameters $c\ge\Phi_n(D)$. We classify the limiting equality families in degrees three through six. For every fixed $n\ge7$ there exist $\varepsilon_n>0$ and $D_1(n)$ such that

$$
                 D\ge D_1(n)\quad\Longrightarrow\quad
                 c\ge(K_n+\varepsilon_n)D^{n-1}.
$$

The final argument makes such thresholds computable in principle. It does not determine an optimal constant in degree seven or above, nor assume unbounded solutions in any such degree. The signed cut formula and the cubic and quartic examples also appear in [companion note PC-ESP-01-A156](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A156/paper.md).

[Niedbala Giraudin](https://hexagonmath.org/pdf/2611.00618v1) proves $c\le4(D/4)^n$ under real splitting. [Werby, Theorem 1.1](https://hexagonmath.org/pdf/2612.02971v1) bounds the gap between the two maxima by $D\sin^2(\pi/(2n))$ in our size convention, establishing a bound proposed by Chen. Since this gap is a positive integer here, $D\ge\csc^2(\pi/(2n))$. The lower bounds on $c$ below exploit the integrality of the roots.

## A signed integer at each cut

Work with integer roots. Translate the least root to zero and put $D=\max(A\cup B)$, $F=F_A$, $G=F_B$, choosing the order so $F-G=c>0$. We have $D\ge2$ since otherwise the disjoint lists would have different first moments. Take a nonroot $0<x<D$ and write $F=f_L f_R$, $G=g_L g_R$ for the factors to the left and right. Temporarily exchange colors so the two left counts $a,b$ satisfy $a\le b$, and denote the resulting signed difference by $C_0=\pm c$. Then $b\ge1$ and $r=n-a\ge1$.

At the left second-color roots $y_1,\ldots,y_b$, the Hermite interpolant of $C_0/f_R$ of degree below $b$ is

$$
                   P=\begin{cases} f_L,&a<b,\\f_L-g_L,&a=b.\end{cases}
$$

Indeed $f_L-C_0/f_R=g_Lg_R/f_R$, with the denominator nonzero at the nodes. The multiplicities thus prescribe all the requisite derivatives. The interpolant has integer coefficients. For the right first-color roots $z_1,\ldots,z_r$ define $h(T)=\prod_j(z_j-T)^{-1}$. Its divided difference at the left nodes is the coefficient of degree $b-1$ of its interpolant. We obtain

$$
 [T^{b-1}]\,P=C_0(-1)^r[y_1,\ldots,y_b]h,\qquad
 [y_1,\ldots,y_b]h=\sum_\pi\prod_{(i,j)\in\pi}(z_j-y_i)^{-1}>0 .
$$

Here a path goes from $(1,1)$ to $(b,r)$ by increasing one coordinate by one at each step, including both ends. For a single reciprocal the divided difference on any consecutive block is the product of its values, by the difference recursion. The product formula

$$
 [y_1,\ldots,y_b]\,(uv)=
 \sum_{\ell=1}^b[y_1,\ldots,y_\ell]u\,[y_\ell,\ldots,y_b]v
$$

follows by expanding $u$ in the Newton basis for the initial segments. The term with $\ell-1$ linear factors reduces the remaining interpolation to the suffix starting at $\ell$. Successive multiplication by reciprocals yields precisely the path sum, with neighboring columns meeting in one row. Coalescing nodes give the Hermite formula by continuity, since inversion modulo the monic node polynomial is continuous while the poles remain separated.

Positivity rules out $b\ge a+2$ by the degree of $P$. Restore the original colors. At a cut with $i$ roots of each color on the left, write the two lists in increasing order with multiplicities as $a_j,b_j$ and put $S_i=\sum_{j\le i}(b_j-a_j)$. The leading coefficient in the equal-count formula gives

$$
 (-1)^{n-i}S_i=|S_i|
     =c\sum_\pi\prod_{(u,v)\in\pi}(a_{i+v}-b_u)^{-1}\ge1 .
$$

The last step uses integrality. At unequal counts the two products have opposite signs.

## Widths and gaps

Merge the ordered lists. Every prefix has its two color counts within one, even if it stops inside a repeated block, since all equal roots have the same color and the count difference changes monotonically across that block. Thus the positions $2i-1,2i$ consist of $a_i,b_i$ in some order. Set

$$
 l_i=\min(a_i,b_i),\quad r_i=\max(a_i,b_i),\quad w_i=r_i-l_i,\quad
 g_i=l_{i+1}-r_i\quad(i<n).
$$

Write $W=\sum w_i$, $E=\sum g_i$, so $D=W+E$. Positive widths can meet at endpoints. On the union of $[l_i,r_i]$ we have $|F-c/2|\le c/2$ by the sign of $FG$ inside each interval.

The following special case of [Polya's length inequality](https://irma.math.unistra.fr/~dotsenko/teaching/files/MA341C-1819/341CR6-1.pdf#page=3) follows directly by interpolation. Delete all gaps and choose the $n+1$ Chebyshev extrema $t_0<\cdots<t_n$ on $[0,W]$. Insert the gaps again to get points $x_i$ in the union, choosing either endpoint at a join. Every distance weakly increases. The leading coefficient formula for the monic $F-c/2$ gives

$$
              1\le\frac c2\sum_j\prod_{k\ne j}|t_j-t_k|^{-1}
                =\frac{c/2}{2(W/4)^n}.
$$

The equality follows from the same interpolation for $T_n(2t/W-1)$, since the signs alternate. Thus $W\le4(c/4)^{1/n}$.

Now collapse the paired intervals, retaining the gaps. Put $z_1=0$, $z_{i+1}=z_i+g_i$, $z_n=E$. If $E=0$ the width bound suffices. For every positive gap define

$$
 \sigma_i=\sum_{\pi:(1,1)\to(i,n-i)}
            \prod_{(u,v)\in\pi}(z_{i+v}-z_u)^{-1}.
$$

The original cross distances $a_{i+v}-b_u$ dominate the corresponding positive compressed distances. The signed formula gives $c\sigma_i\ge |S_i|\ge1$.

## An integral inequality on the compressed interval

Take $R(X)=\prod_{j=2}^{n-1}(X-z_j)$ and $Q'=R$. First suppose all nodes distinct and put $P(X)=\prod_{j=1}^n(X-z_j)$. The divided difference of $\prod_{k>i}(X-z_k)^{-1}$ at the first $i$ nodes gives

$$
                  T_i=\sum_{j\le i}\frac1{P'(z_j)}=(-1)^{n-i}\sigma_i
                     \quad(1\le i<n).
$$

Also $T_n=0$ by interpolation of a constant. Interpolate $Q$ and sum by parts. Its leading coefficient satisfies

$$
 \frac1{n-1}=\sum_j\frac{Q(z_j)}{P'(z_j)}
       =\sum_{i<n}T_i\big(Q(z_i)-Q(z_{i+1})\big)
       =\sum_{i<n}\sigma_i\int_{z_i}^{z_{i+1}}|R(x)|\,dx .
$$

Indeed $R$ has $n-1-i$ negative factors on the corresponding gap. If nodes coincide, replace $z_j$ by $z_j+j\delta$, $\delta>0$, and discard the nonnegative terms from gaps originally zero. The retained cross distances stay bounded below by their positive gaps. Let $\delta$ decrease to zero. This yields an inequality for the remaining terms without assigning a value to an infinite divided difference times a zero integral. Consequently

$$
 \frac c{n-1}\ge
      \sum_{g_i>0}|S_i|\int_{z_i}^{z_{i+1}}|R(x)|\,dx
                      \ge\int_0^E|R(x)|\,dx .
$$

Put $m=n-1$. The [Korkin-Zolotarev extremal property](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/asymptotic-representation-of-weighted-l-and-l1minimal-polynomials/91DD7566E4BAEC49814EC5E8F627FAEC) gives the unique monic minimizer of the absolute integral in degree $m-1$ on $[0,1]$,

$$
 R_*(x)=4^{1-m}U_{m-1}(2x-1),\qquad
 U_{m-1}(\cos\theta)=\sin(m\theta)/\sin\theta .
$$

For completeness the sign of $R_*$ is orthogonal to every polynomial of degree at most $m-2$. Substitution $2x-1=\cos\theta$ reduces this to orthogonality of $\operatorname{sgn}\sin(m\theta)$ to $\sin(k\theta)$ for $1\le k<m$. Extend the even product to $[-\pi,\pi]$ and sum over the $m$ periods of the first factor. Hence every monic $V$ of the same degree satisfies

$$
          \int_0^1|V|\ge\int_0^1 V\operatorname{sgn}R_*=\int_0^1|R_*|=4^{1-m}.
$$

Equality forces a sign change at each interior zero of $R_*$, hence the same roots and polynomial. Rescaling now gives $c\ge K_n E^{n-1}$. Combining this with the width bound proves the all-diameter estimate. On any subsequence where $c/D^{n-1}$ stays bounded, $W=O(D^{1-1/n})$, so $E/D\to1$. This proves the lower limit.

## Rigidity near the limiting value

Suppose $D\to\infty$ and $c/D^{n-1}\to K_n$ for fixed $n$. The normalized absolute integral of $R$ tends to its minimum. Every convergent subsequence of the compressed nodes divided by $E$ therefore gives the unique minimizing polynomial. The full ordered sequence of nodes, read from right to left, converges to $(1+\cos(j\pi/m))/2$ for $0\le j\le m$. These points are distinct. All gaps are eventually positive, and each normalized integral on a gap tends to a positive limit. The weighted inequality now rules out $|S_i|\ge2$ infinitely often at any index. Since these are nonzero integers, eventually $S_i=(-1)^{n-i}$ at every interior cut. With $S_0=S_n=0$, the differences $b_i-a_i=S_i-S_{i-1}$ alternate in sign, with absolute values $1,2,\ldots,2,1$.

## The second-order displacement of pair centers

Center the interval at zero. Index the pairs anew from right to left by $j=0,\ldots,m$ with midpoints $y_j$ and widths $w_0=w_m=1$, $w_j=2$ otherwise. Put $L=D-1$, $Y_j=2y_j\in\mathbb Z$, $x_j=Y_j/L$, $\xi_j=\cos(j\pi/m)$ and $\alpha_j=w_j/2$. Thus $x_0=1$, $x_m=-1$ and $x_j\to\xi_j$, since the compression changes normalized positions by $O(W/D)$.

For any polynomial $P$ of degree at most $m-1$, apply equality of moments to its primitive after scaling by $2/L$. The alternating directions of the pairs give

$$
          \sum_{j=0}^m(-1)^j\alpha_j\frac12
          \int_{-1}^1P(x_j+w_jv/L)\,dv=0 .
$$

The equation for constants is automatic. Put $h=L^{-2}$. The averages are polynomials in $h$ beginning with $P(x_j)+h w_j^2P''(x_j)/6$. The limiting equations at $h=0$ hold by continuity. For $P=X^k$, $1\le k\le m-1$, the Jacobian on interior nodes is $((-1)^j k\xi_j^{k-1})_{k,j}$, an invertible scaled Vandermonde matrix. Local uniqueness from the analytic implicit function theorem gives

$$
                 x_j=\xi_j+h\delta_j+O_n(h^2),\qquad x_j=-x_{m-j}.
$$

The reflection identity is exact since the reflected vector solves the same equations and is close to the same limit.

Differentiate at zero. In the term with $P''$ subtract four from all squared widths by the limiting equations. Only the endpoints survive. With $Q=P'$ we obtain

$$
 \sum_{j=1}^{m-1}(-1)^j\delta_j Q(\xi_j)
       =\frac14\big(Q'(1)+(-1)^mQ'(-1)\big),\qquad\deg Q\le m-2.
$$

Use $U=U_{m-1}$ and $Q(X)=U(X)/((X-\xi_j)U'(\xi_j))$. From the trigonometric formula $U(1)=m$, $U'(1)=m(m^2-1)/3$, $U'(\xi_j)=-m(-1)^j/(1-\xi_j^2)$ and $U(-X)=(-1)^{m-1}U(X)$. Substitution yields for every interior node

$$
       \delta_j=\delta(\xi_j),\qquad
       \delta(z)=z\left(\frac1{1-z^2}-\frac{m^2-1}{6}\right).
$$

## A discrete obstruction from degree seven

For $m\ge6$ form the integer $N=2Y_1^2-LY_2-L^2$. Since $\xi_2=2\xi_1^2-1$, cancellation of the leading terms gives

$$
 N=4\xi_1\delta(\xi_1)-\delta(\xi_2)+O_n(L^{-2})=H(v)+O_n(L^{-2}),
$$

where $v=4\cos^2(\pi/m)$, $B=(m^2-1)/6$ and

$$
                   H(v)=\frac1v+\frac{15}{4-v}-4-B(v/2+1).
$$

For a primitive root $\zeta=\exp(2\pi\mathrm i/m)$ we have $v=2+\zeta+\zeta^{-1}$. By cyclotomic irreducibility and the quadratic extension of the real subfield, $v$ has degree $\varphi(m)/2$ and all conjugates lie in $(0,4)$. If $H(v)=a\in\mathbb Q$, then $v$ is a root of

$$
       4+14X-(4+B+a)X(4-X)-(B/2)X^2(4-X).
$$

This rules out degrees above three. In degree three all roots would be positive conjugates, whereas their product is $-8/B$. The totient product formula leaves $m=6,8,10,12$ when $\varphi(m)\le4$ and $m\ge6$. At six $v=3$ and $H=-13/4$. At the other three indices $v=2+\sqrt2,(5+\sqrt5)/2,2+\sqrt3$ respectively. With $v'$ the other conjugate,

$$
 \frac{H(v)-H(v')}{v-v'}=-\frac1{vv'}+\frac{15}{(4-v)(4-v')}-\frac B2
$$

equals $7/4,131/20,25/12$ respectively. Hence the limit is never an integer. This contradicts convergence of the integers $N$. Failure of a positive asymptotic gap would give a sequence with $D\ge j$ and $c/D^{n-1}<K_n+1/j$, which by the lower limit would be just such a sequence. This proves the gap for each fixed $n\ge7$.

## All limiting families in degrees three to six

In the original length units the equations are

$$
             \sum_{j=0}^m(-1)^j
                   \int_{y_j-w_j/2}^{y_j+w_j/2}P(t)\,dt=0
                      \quad(\deg P\le m-1).
$$

The centers and widths determine the two lists up to exchange by their alternating orientations. All examples below use sufficiently large positive parameters so the intervals are separated.

**Degree three.** The centers are $L/2,0,-L/2$. Integrality after translation back implies $D=2t$. Use $(0,t+1,2t-1)$ and $(1,t-1,2t)$. Their first two moments agree by expansion and $c=2t(t-1)=(L^2-1)/2=\Phi_3(D)$.

**Degree four.** The centers are $L/2,w,-w,-L/2$. Taking $P=t$ gives $L=4w$. Integrality of $D/2+L/4$ gives $D=4t+3$. Use $(1,t,3t+3,4t+2)$ and $(0,t+2,3t+1,4t+3)$. The sums of squared centered radii agree and

$$
           c=6t(t+1)(2t+1)=3L(L^2-4)/16=\Phi_4(D).
$$

**Degree five.** The centers are $L/2,V,0,-V,-L/2$. Here $D$ is even and $V$ integral. Taking $P=t^2$ gives $2(L^2/4+1/12)-4(V^2+1/3)+2/3=0$, or $L^2-8V^2=1$. Use

$$
                A=((1+L)/2,(1-L)/2,-1+V,-1-V,1),\qquad B=-A .
$$

The first sum vanishes and the third equals $3(L^2-8V^2-1)/4$. The diameter is $L+1$ and

$$
           c=4V^2(V^2-1)=(L^2-1)(L^2-9)/16=\Phi_5(D).
$$

There are unbounded examples from $L+V\sqrt8=(3+\sqrt8)^j$, $j\ge2$.

**Degree six.** The centers are $L/2,w,z,-z,-w,-L/2$ with $w>z>0$. The linear and cubic test polynomials give

$$
             L=4(w-z),\qquad (L^3+L)/4=4(w^3+w-z^3-z).
$$

Put $q=w-z=L/4$ and $s=w+z$. Since the interior centers lie on a common integer or half-integer lattice, $q$ is integral. Thus $D=4q+1$ and both interior centers are half-integers, with $s$ integral. The cubic condition becomes $s^2-5q^2=-1$. Reduction modulo four forces $q$ odd and $s$ even. Set $w=(s+q)/2$, $z=(s-q)/2$ and use

$$
\begin{aligned}
 A&=\{\pm(2q+1/2),\ \pm(w-1),\ \pm(z+1)\},\\
 B&=\{\pm(2q-1/2),\ \pm(w+1),\ \pm(z-1)\}.
\end{aligned}
$$

Adding $D/2$ makes both lists integral. The two equations give the second and fourth moments, and odd moments vanish. Since $wz=q^2-1/4$, the products of positive radii are $(2q+1/2)(q^2+q-5/4)$ and $(2q-1/2)(q^2-q-5/4)$. Subtracting their squares in absolute value gives

$$
                 c=5L(L^2-4)(L^2-16)/256=\Phi_6(D).
$$

Take $s+q\sqrt5=(2+\sqrt5)^{2j+1}$ for $j\ge1$ for unbounded examples.

In all four degrees any sequence of unbounded diameters tending to the limiting constant must eventually have the stated form, up to translation, reflection and exchange. Arbitrarily large violations of $c\ge\Phi_n(D)$ would yield such a sequence since $\Phi_n(D)/D^{n-1}\to K_n$. They are impossible by the equalities just proved. Higher degrees follow from the positive gap.

## Effective thresholds by a real decision procedure

A finite relaxation preserves the rigidity argument and makes the existence of thresholds effective. Fix the degree. Allow real ordered lists, with least entry zero and greatest $D$, impose $F-G=c>0$ by coefficient equations and retain $D\ge2$. Require that each pair interval ends no later than the next begins. At every strictly positive gap impose

$$
                         |S_i|=1\quad\text{or}\quad |S_i|\ge2 .
$$

These conditions hold for every integral solution. They are sufficient for the width bound, the compressed integral inequality and the conclusion that all $|S_i|$ eventually equal one on a sequence approaching $K_n$. The signs follow from positivity of the path sums over the reals. The analytic branch and its second-order expansion therefore apply without any further integrality assumption.

For $n\ge7$, let $a=\lfloor H(v)\rfloor$ in the obstruction above. This integer is computable by real algebraic root isolation. For example $\xi_1$ is the largest zero of $U_{m-1}$ and the proof excludes an integral value of $H(v)$. With $Y_j$ now twice the real centered midpoints in reverse order, impose one more condition,

$$
           2Y_1^2-LY_2-L^2\le a\quad\text{or}\quad
           2Y_1^2-LY_2-L^2\ge a+1.
$$

Every integral solution satisfies it. A limiting equality sequence in this relaxed set would force the expression to converge to a number strictly between the two bounds. Thus the positive gap proof still applies. In degrees three through six the displayed center equations alone already imply $c=\Phi_n(D)$ in the limiting regime. Their evaluations are algebraic identities in real parameters. The lattice restrictions there were used only to list the integral representatives.

All these restrictions are finite polynomial conditions over the rationals, resolving absolute values and ordering by cases. For successive integers $b\ge2$ decide whether every relaxed solution with $D\ge b$ has $c\ge\Phi_n(D)$ and, in degrees at least seven, $c\ge(K_n+1/b)D^{n-1}$. Each test is decidable by [Tarski's theorem for real closed fields, slides 8 and 9](https://math.colorado.edu/~mayr/teaching/math6000spring26/mt27.pdf#page=8). The preceding contradiction arguments guarantee termination. The resulting $b$ is a valid diameter threshold, and $1/b$ is an admissible gap in the higher degrees. This is an algorithmic existence argument. No numerical thresholds have been computed by quantifier elimination here.

## Reproduction

Run in the code directory with assertions enabled.

```
python sharp-diameter.py
```

The script multiplies both root polynomials in 60 Pell examples and 394 cubic or quartic examples. It checks their coefficients, diameters, differences and equality with $\Phi_n$. It also checks $H(3)$ for $m=6$ and the three conjugate quotients in exact rational arithmetic. These computations test identities used in the proof. They do not run the real decision procedure or certify the limiting argument.
