# Small-exponent moment estimates and angles of zeros

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A019

A rearranged moment, a real projection identity and a uniform estimate for the angles of zeros give $\log(S(Y)K_p(y)/\mathcal C_p)<0.156Y^2$ for $0<p\le1/8$ and $0<Y=\pi p y\le0.28$. The proof is independent of the limiting conformal profile. We state the intermediate moment bound on a wider interval for use in [companion note PC-ESP-01-A023](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A023/paper.md).

## The point evaluation problem

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ whose restrictions to the real line are in $L^p$. Write $S(a)=\sinh(a)/a$ with $S(0)=1$, and put

$$
 K_p(y)=\frac1{S(\pi p y)}\sup_{0\ne F\in PW_\pi^p}
             \frac{|F(iy)|^p}{\int_{\mathbb R}|F|^p},
 \qquad \mathcal C_p=K_p(0).
$$

[Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57) asks whether $\sup_{y\ge0}K_p(y)$ is $\mathcal C_p$ for $0<p<2$ and $p/2$ for $p\ge2$. Their equation (9.2) gives $K_p(y)\to p/2$ at infinity. Their formulation corrects the earlier conjecture attributed to Korevaar. [Ortega-Cerda, Radchenko and Seip, p. 4](https://arxiv.org/pdf/2612.21879#page=4) report verifying Conjecture 9.3 for $p>2$ and some additional exponents. They do not list those additional exponents there. We make no claim of priority for the cases they report. At $p=2$ the Paley–Wiener reproducing kernel gives $K_2(y)=1$ identically.

We use the classical half-plane estimates also used in the proof of (9.2). In particular $e^{\pm i\pi z}F(z)$ belongs to $H^p$ in the corresponding upper or lower half-plane. To see the boundedness needed below, apply the Hardy power-mean bound on each horizontal line. Integration over a disk of radius one and subharmonicity give $\sup_{\mathbb R}|F|^p\le C_p'\int|F|^p$. The Bernstein inequality for complex translates, or the half-plane Poisson estimate with these boundary values, gives $|F(x+iv)|\le e^{\pi|v|}\sup_{\mathbb R}|F|$.

Write $Y=\pi p y$, use the variable $z=\pi p z_{\rm old}$ and put $J=\pi p/\mathcal C_p$. In these coordinates $J$ is the least integral of $|F|^p$ at type at most $1/p$ with $F(0)=1$. The supremum of $|F(iY)|^p$ under $\int_{\mathbb R}|F|^p=J$ is $S(Y)K_p(y)/\mathcal C_p$. We keep $y\ge0$, since conjugate reflection covers negative heights.

We need $J\ge5.45$. Indeed applying the real evaluation estimate at exponent $p/n$ to $f(z/n)^n$ gives $\mathcal C_p/p\le\mathcal C_{p/n}/(p/n)$. Now use [Brevig and collaborators, Theorem 1.3](https://arxiv.org/pdf/2210.13922#page=4) and $2\pi/1.1481785>5.45$.

## Extremizers and the boundary logarithm

Choose $F$ extremizing at $iY$ with $\int |F|^p=J$. Every function of this type and integral has modulus at most one on the real line by real translation, hence its $p$th power modulus is at most $e^{|\Im z|}$ in the plane. This proves existence by normal families and Fatou's lemma, with rescaling if needed. A maximizer at zero can be made real on the line by normalizing its value and taking its real symmetric part. Its supremum on the horizontal line through $iY$ is at least one by reflection and the three-lines theorem. Real translation therefore gives

$$
 u=p\log|F|,\qquad W(x)=|F(x)|^p,\qquad
 u(iY)=\log\frac{S(Y)K_p(y)}{\mathcal C_p}\ge0 .
$$

For any nonzero function $H$ of the same class with $H(0)\ne0$ put $U=p\log|H|$. The logarithmic Poisson bound on $e^{iz/p}H(z)$ in the upper half-plane gives

$$
 \mathrm{pv}\int\frac{U(0)-U(x)}{x^2}\,dx\le\pi(1-U_t(0)),
$$

where $t$ denotes the upward coordinate. Subtract $U(0)$ at $it$, divide by $t$ and let $t\downarrow0$. Symmetric integration removes the linear term near zero. The tail is controlled by logarithmic integrability for bounded analytic functions. Averaging with the reflected bound gives the same inequality with right side $\pi$.

## A moment estimate for division by a zero

Assume $0<p\le0.22$ and $J\ge J_0$ where $5.45\le J_0\le5.5$. Define

$$
 D(p)=\frac4{J_0}\left(\frac1{1+p}-0.178(1+p/2)\right),
 \qquad M_p=\frac12(1-pD(p))^{-1/p}.
$$

For any real $a$ and any function $H$ of the scaled class we claim

$$
 \int |x-a|^p |H(x)|^p\,dx\ge M_p^{-p}\int |H|^p .
$$

Normalize $V=|H|^p$ to have integral $J$ and maximum $m\le1$ at $x_0$. Existence of a maximum follows from bounded derivative and integrability. The averaged boundary estimate there gives $\int\log(m/V(x))/(x-x_0)^2\,dx\le\pi$. Take the symmetric decreasing rearrangement $V^\#$ about zero. Integration by levels shows that the distance moment decreases on centering each high set at the point of evaluation. Likewise $\int\log(m/V^\#(x))\,dx/x^2\le\pi$, since centering each high set minimizes the integral of the inverse square over its complement.

Set $R=2$. By $V^\#\le m$,

$$
 \int |x|^p V^\#\ge JR^p-\frac{2mR^{1+p}p}{1+p}
       +\int_{|x|>R}(|x|^p-R^p)V^\#(x)\,dx.
$$

For the probability $R\,dx/(2x^2)$ on the outer region, $v=R/|x|$ is uniform on $(0,1)$. The arithmetic-geometric mean inequality on that region gives a lower bound for the last term of

$$
 2mR^{1+p}\exp\left(2+p-\frac{\pi R}{2}+
                         \int_0^1\log(1-v^p)\,dv\right).
$$

Here the Jacobian contributes $2$ in the exponent. Since $1-v^p\ge p(-\log v)v^{p/2}$ by the hyperbolic sine inequality and $\int_0^1\log(-\log v)\,dv=-\gamma$ by the gamma integral, the exponential factor exceeds $0.178p(1+p/2)$, using $\gamma<0.578$ and $e^{2-0.578-\pi}>0.178$. This proves the claim by $m\le1$.

The function $M_p$ decreases. Indeed $0<D<0.604$ and $D'+D^2<0$ by substitution. Differentiating the series for $-\log(1-pD)/p$ gives an upper bound $(D'+D^2)/(1-pD)$ for its derivative, since the terms other than $D'/(1-pD)$ have sum $\sum_{j\ge2}(j-1)p^{j-2}D^j/j$. Thus a bound $M\ge M_p$ at the left endpoint suffices, using the right limit at zero if necessary. For a zero $w$ of $L$ apply the moment inequality to $H=L/(z-w)$ with $a=\Re w$ and use $|x-w|\ge |x-a|$.

## The cost of the imaginary component

We use a constant $M$ such that if $L$ has a zero $w$, then

$$
 \int |L(x)/(x-w)|^p\,dx\le M^p\int|L|^p .
$$

Division removes the zero without increasing type. For $L=F$, optimality at $iY$ gives $|w-iY|\ge1/M$. Assume $Y<1/M$ and rotate so that $F(0)>0$. Write $F^*(z)=\overline{F(\bar z)}$ and $F=F_1+iF_2$ with $F_1=(F+F^*)/2$, $F_2=(F-F^*)/(2i)$. Put

$$
 u_0=u(0),\quad \omega_0=e^{u_0},\qquad
 \epsilon=J^{-1}\int |F|^{p-2} F_2^2 .
$$

At real zeros the integrand is defined to be zero. Vary the quotient in the real direction $iF_2$. The bounded ratio on the line justifies differentiation and gives

$$
 \epsilon=\Re\frac{iF_2(iY)}{F(iY)},\qquad
 \Re\frac{F^*(iY)}{F(iY)}=1-2\epsilon.
$$

For $0<p<2$, concavity applied to $F_2^2/|F|^2$ with probability $W\,dx/J$ gives $\int|F_2|^p\le J\epsilon^{p/2}$. Apply the division bound to $F_2/z$ and use optimality at $iY$. It follows that $\epsilon\le MY\sqrt\epsilon$. In particular for $\epsilon<1/2$,

$$
 A=\epsilon/Y^2\le M^2,\qquad
 \frac{u(iY)-u(-iY)}2\le-\frac p2\log(1-2\epsilon)
 \le p\epsilon\left(1+\frac{\epsilon}{1-2\epsilon}\right).
$$

A more precise bound at zero follows by averaging real projections. Give $-\pi/2<\theta<\pi/2$ density proportional to $\cos^{p+2}\theta$. If $a^2+b^2=1$ then

$$
 \mathbb E|a+b\tan\theta|^p=a^2+\frac{b^2}{p+1}.
$$

Indeed, write $(a,b)=(\cos\phi,\sin\phi)$. After multiplying by the density, the numerator integrates $|\cos(\theta-\phi)|^p\cos^2\theta$. Translate over a full period $\pi$ and expand the square. The cross term vanishes by oddness, and integration by parts gives $\int\cos^p\theta\sin^2\theta=\int\cos^{p+2}\theta/(p+1)$ on this interval. Use $J\omega_0\le\int |F_1+F_2\tan\theta|^p$ and Tonelli's theorem with $(a,b)=(F_1,F_2)/|F|$. Thus

$$
 e^{u_0}\le1-\frac{p\epsilon}{1+p},\qquad
 \frac{u_0+(u(iY)-u(-iY))/2}{Y^2}
 \le pA\left(\frac p{1+p}+\frac{\epsilon}{1-2\epsilon}\right).
$$

## First variation below exponent one

Suppose $0<p<1$ and $F(0)\ne0$. Set

$$
 g=F'/F,\qquad v=u_x(0),\qquad k=u_t(0),\qquad
 \lambda=\frac{u_t(iY)-k}{Y}.
$$

The variation $\Psi=(F'-g(0)F)/z$ has a removable singularity at zero. We justify the identity

$$
 J\lambda=-\int\frac{W'(x)-vW(x)}x\,dx
 =\mathrm{pv}\int\frac{\omega_0-W(x)+vxW(x)}{x^2}\,dx .
$$

The $p$th powers of the suprema of $F$ and $F'$ on the intervals $[j,j+1]$ are summable. In fact the unit disk submean inequality and Cauchy estimates bound each term by a constant depending on $p$ times $\int W(x)/(1+(x-j)^2)\,dx$. To see this, bound $|F|^p$ off the line by the corresponding Poisson integral times $e^{|\Im z|}$ on disks of radius two about the interval. Integrating the Poisson kernel in the horizontal variable gives at most one for $|x-j|\le6$, and a constant times $(x-j)^{-2}$ elsewhere. Thus $\Psi$ belongs to the same space.

We also need $\int |F|^{p-1}|\Psi|<\infty$. Near zero this follows from nonvanishing. Elsewhere use

$$
 |F|^{p-1}|F'|\le |F_1|^{p-1}|F_1'|+|F_2|^{p-1}|F_2'|
$$

almost everywhere, omitting zero components. For $T=F_1,F_2$ with $T'$ nonzero as a function, the number of real critical points on $[j,j+1]$ is $O(1+|j|)$ by Jensen's zero count for $T'$ on disks centered at a fixed nonzero value point. On each monotonicity interval $\int|T|^{p-1}|T'|\le2\sup|T|^p/p$. The divisor $|x|$ compensates for the count on distant intervals. Compact intervals use the same variation bound away from zero.

Now $\big||1+h|^p-1\big|\le C_p'|h|$ permits dominated convergence for the real variation. On the evaluation side the logarithmic derivative is $p\Re[(g(iY)-g(0))/(iY)]=-\lambda$, giving the first equality. Locally $W$ is absolutely continuous, including at real zeros. Integrate by parts on the two sides with $W-\omega_0$ and a symmetric cutoff. The linear terms cancel at zero and boundedness removes the outer terms. This proves the second equality.

## Retaining both slopes

Let $P(x)=1-vx+b x^2$ with $b>v^2/4$. In the first variation write $\omega_0-W+vxW=\omega_0-PW+bx^2W$. Apply $1-s\le-\log s$ with $s=PW/\omega_0$ and use the upper half-plane logarithmic bound. This gives

$$
 J\lambda\le\pi\omega_0(1-k)-2\pi\omega_0\sqrt{b-v^2/4}+bJ.
$$

Indeed $\mathrm{pv}\int\log P(x)\,dx/x^2=2\pi\sqrt{b-v^2/4}$. Integrate by parts and use $P'/(xP)=-v/x+(vb x+2b-v^2)/P$. The term proportional to $P'/P$ integrates to zero on symmetric cutoffs, and the remaining term is evaluated by completing the square. With $b_0=\pi\omega_0/J$ and $b=v^2/4+b_0^2$ this yields

$$
 \lambda\le b_0(1-k)-b_0^2+v^2/4\le((1-k)^2+v^2)/4 .
$$

## Location and angles of the zeros

The upper half-plane contains no zero of $F$, since reflecting one would preserve the real modulus and increase the evaluation. On $t>0$,

$$
 u(x+it)=\delta t+(\mathcal P_t*u)(x),\qquad \delta\le1 ,
$$

where $\mathcal P_t$ is the Poisson kernel on the full line. Apply the positive harmonic representation to $t-u$. Finite singular mass can occur only at isolated real zeros because elsewhere the boundary data are locally smooth and bounded. Logarithmic growth excludes atoms there. If $\delta<1$, multiplication by $e^{-i\eta z/p}$ with $0<\eta<\min(1,1-\delta)$ preserves the allowed type in both half-planes and improves evaluation, so $\delta=1$. The Poisson upper bound for $F^*$ now gives $|\Theta|\le1$ in the upper half-plane for $\Theta=F^*/F$.

Write the zeros with multiplicities as $w=a-ib$, $b\ge0$, and put $r=|w|$, $R=|w-iY|$, $\mu=p\sum r^{-2}$. Dividing $\Theta$ by any finite product of Blaschke factors for the reflected lower zeros leaves modulus at most one. On the positive imaginary axis $-\log|\Theta(it)|=2kt/p+O(t^2)$, and each factor contributes $2bt/r^2+O_w(t^2)$. Increasing the finite set proves $k\ge p\sum b/r^2\ge0$.

For $Y/r\le q<1$ at every zero we have

$$
 0\le k/p\le A Y(1+q^2)\left(1+\frac{\epsilon}{1-2\epsilon}\right),
 \qquad r^2\ge\frac{M^{-2}-Y^2}{1+2Yk/p} .
$$

To see the first estimate, Hadamard factorization gives

$$
 kY-\frac{u(iY)-u(-iY)}2
 =p\sum_w\left(\frac{bY}{r^2}-
          \frac12\operatorname{arctanh}\frac{2bY}{r^2+Y^2}\right).
$$

The linear term of each canonical factor is included. By $\operatorname{arctanh}(x)\ge x$ for $0\le x<1$ the right side is at most $kYq^2/(1+q^2)$. Use the earlier bound on the odd part. The second estimate follows from $R^2=r^2+2bY+Y^2\ge M^{-2}$ and $b/r^2\le k/p$.

Translation gives $u_x(iY)=0$. Subtracting the logarithmic derivatives in the canonical product gives $p(g(iY)-g(0))=-iYp\sum 1/(w(w-iY))$. Consequently

$$
 \begin{aligned}
 \lambda&=p\sum\Re\frac1{w(w-iY)},\\
 |v|&\le pY\sum\frac{|a|(2b+Y)}{r^2R^2}
                  \le2YM k+Y^2 M\mu,\\
 \mu-\lambda&=p\sum\frac{(b+Y)(2b+Y)}{r^2R^2}
           \le 2k^2/p+3M^2Yk+M^2Y^2\mu.
 \end{aligned}
$$

Use $|a|\le R$, $1/R\le M$, and $\sum b^2/(r^2R^2)\le(\sum b/r^2)^2$. All series of reciprocal squares converge by exponential type.

## A uniform estimate for the even part

Let $L=(u(iY)+u(-iY)-2u_0)/Y^2$. The following estimate avoids a separate Taylor remainder for each radius,

$$
 L=\frac p{Y^2}\sum_w\log|1+Y^2/w^2|
 \le\lambda+3M^2 Yk+\tfrac12 M^2Y^2\mu .
$$

For a single zero set $t=Y/r<1$, $s=b/r$, $x=t^2$, $\ell=R^2/r^2=1+x+2st$. Since $|1+Y^2/w^2|^2=(1+x)^2-4s^2x$,

$$
 \log|1+Y^2/w^2|\le\log(1+x)-2s^2x/(1+x)^2 .
$$

Put $D=\log(1+x)/x$. Subtract $\Re(1/(w(w-iY)))$ from the logarithm divided by $Y^2$, and multiply by $R^2$. The result is bounded by

$$
 (1+x)D-1+st\left(1+2D+\frac{2st}{1+x}-\frac{4s^2}{(1+x)^2}\right).
$$

The first two terms give at most $x/2$, by integrating $\log(1+x)\le x$. The last two terms inside parentheses give at most $x/4$ by completing a square. Since $D\le1-x/(2(1+x))$ by integrating $z/(1+z)$ on $[0,x]$, the parentheses are at most 3. Sum the resulting $(x/2+3st)/R^2$ against $p$ and use the angle bound.

For iteration, if the open disk of radius $\rho>Y$ contains no zero, Harnack's inequality for $\rho-u$ and its first circular Fourier coefficient give $|v|\le2(\rho+Y)/(\rho-Y)$. This supplies an initial bound before using the inequalities for $\mu$ and $v$.

## Explicit local rectangle

For $0<p\le1/8$ and $0<Y\le0.28$ take $J_0=5.45$. Then $M=\tfrac12 e^{4\cdot0.822/5.45}$ can be rounded up to $0.92$. The division estimate gives $r\ge1/M-Y>0.8$, $Y/r<0.35$, $A\le0.92^2$ and $\epsilon<0.067$. Hence $k/p<0.30$ and $k<0.04$. Starting with $\rho=0.8$ gives $|v|<5$. The slope bounds imply

$$
 \mu\le\frac{0.25+v^2/4+(0.60+3\cdot0.92^2\cdot0.28-0.5+0.01)0.04}{1-0.92^2\cdot0.28^2},
 \qquad |v|\le0.021+0.073\mu .
$$

Successive substitution gives $\mu<7.01$, $|v|<0.534$, $\mu<0.381$, $|v|<0.049$, $\mu<0.305$, $|v|<0.044$. Thus

$$
 \begin{aligned}
 L&\le0.25+0.044^2/4+(3\cdot0.92^2\cdot0.28-0.5+0.01)0.04
                   +0.067\cdot0.305/2<0.270,\\
 u(iY)/Y^2&\le L/2+(0.92^2/8)(1/9+0.067/0.866)<0.156 .
 \end{aligned}
$$

The Euler product gives $\log S(Y)\ge Y^2/6-Y^4/180>0.166Y^2$. This proves strict comparison in the full rectangle.
