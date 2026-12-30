# The stationary height and the loss caused by a zero

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · Research manuscript

## Result and dependencies

Here is a proposed extension of the strict comparison in [A023](paper.md). For an entire function of exponential type at most $\pi$ with finite real $L^p$ integral use
$$
K_p(y)=\frac{1}{S(\pi p y)}\sup_{F\ne0}
\frac{|F(iy)|^p}{\int_{\mathbb R}|F(x)|^p\,dx},\qquad
S(t)=\frac{\sinh t}{t},\quad S(0)=1,\quad \mathcal C_p=K_p(0).
$$
We claim $K_p(y)<\mathcal C_p$ for $y>0$ and $2/9\le p\le1/3$. With A023 this reaches the full range $0<p\le1/3$. This is a partial result on [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The [announcement after (1.9)](https://arxiv.org/pdf/2612.21879#page=4) does not specify all the exponents covered there. We make no priority claim. The new part of the argument keeps the Green function loss of a single zero and estimates the canonical product at a stationary height.

The proof uses the following results **proved in the accompanying text of A023**. In its coordinates $Y=\pi p y$, the type is $1/p$ and the reference integral is $J=\pi p/\mathcal C_p$. We use the continuous profile and its two folded measures, the Green function comparison, the entropy estimate, the analytic moments of the trial product, and the projection and first-variation identities. We repeat the numerical comparisons wherever the exponent restriction matters. We use $k$ for a derivative and $\kappa$ for the multiplier of the folded measure.

## 1. Heights that need a local argument

Let $J_*=2\pi/c_0$ and $1.1419<c_0<1.14191$ as in A023. Take the tilted first moment there with parameter $d=0.30$, replacing $0.18$. For $x=(1+1/d)\pi^2p^2/8$ we have $x<1$. The same maximization at fixed phase gives
$$
 J/J_*-1\le .269d\sum_{j\ge1}\frac{x^j}{j(2j+1)}\le\delta(p),
 \qquad \delta(p)=.0604p .
$$
In fact the sum times $.269d$ divided by $p$ increases, and the undivided bound at $1/3$ is below $.02012$. Use the geometric tail from $j=25$ in the certificate. The phase moment argument only requires $x<1$. The other small-exponent bounds from A023 are not used in this step. Thus $5.5<J<5.62$.

Set
$$
 Q(Y)=(1/6-.11237)Y^2-
 \big(1/180+2.58/(4\cdot2.63^4)\big)Y^4.
$$
Up to $1.07$ the global comparison gives $\log(K_p(y)/\mathcal C_p)\le\log(J/J_*)-Q(Y)$. This is strictly negative on $[.665,1.07]$ by concavity in $Y^2$ and the endpoint tests. At $1.07$ it is below $-.009$. For $Y\ge1.3$ the Hardy estimate bounds the ratio by $1.02012/(1.1419(1-e^{-2.6}))<.99$. Between these heights the logarithm of the unnormalized supremum is convex by the three-lines theorem and real translation. The interpolation error from subtracting $\log S$ is at most $.23^2/24$ since $(\log S)''\le1/3$ by the Euler product. This proves strictness throughout the bridge.

Suppose the claim fails. There is then a joint maximum of the normalized quotient at some $0<Y<.665$ with value at least one relative to $\mathcal C_p$. Indeed, convexity gives continuity of the logarithm of the unnormalized supremum, even across zero by reflection. A positive point of equality suffices if the maximum is one. Normal families and Fatou give an extremizer $F$ of integral $J$ at that height. Write $u=p\log|F|$, $W=|F|^p$ on the line, and $\ell=(\log S)'(Y)$. With **this fixed function** the derivative conditions are
$$
 u(iY)\ge\log S(Y),\qquad u_t(iY)=\ell,\qquad u_x(iY)=0,
$$
where $t$ denotes vertical displacement. Reflection of an upper half-plane zero would improve the value.

## 2. A disk free of zeros

In the slit plane of A023 let $G_D(z,w)$ be its Green function, normalized by the logarithmic kernel there. For $s=\sqrt{1+Y^2/a^2}$, $\kappa=2-s$ and the probability $\omega$ there, define
$$
 D_Y(w)=G_D(iY,w)-\kappa\int_{-a}^a G_D(X,w)\,d\omega(X).
$$
This function is nonnegative by the single-point comparison. Each zero $w$ in the slit domain costs at least $pD_Y(w)$ in the upper bound for the logarithm of the quotient. Indeed the factorization in A023 subtracts the positive potential $V$ at evaluation and restores its inner average multiplied by $\kappa$. Retain the summand $pG_D(\cdot,w)$ instead of discarding its nonnegative difference. Jensen's inequality and the entropy bound are unchanged. In particular any such zero satisfies
$$
 pD_Y(w)+Q(Y)\le\log(J/J_*)\le\delta(p).                 \tag{1}
$$

For a row $[L,H],R$ of the table put $v=1-R^2/2.63^2$, $b=\sqrt v$, $h=H^2/(2\cdot2.63^2)$ and $g=(-v-\log(1-v))/4$. Then on the real interval $[-R,R]$,
$$
 D_Y(w)\ge (1-h)g+h\big(\operatorname{arctanh} b-b/(1-v)\big)=2G.
$$
To see this, the real-radius proof in A023 identifies the difference at a real $w$ with $\operatorname{arctanh}(u'/s)-\kappa A(u')/2$ at $u'=\sqrt{1-w^2/a^2}$. It is increasing in $u'$ by the derivative comparison there. At $u'=b$ the bound on the profile product $L(u')\ge (u')^3/2$ gives $A(b)/2\le\operatorname{arctanh} b-g$ by integration. The derivative of $\operatorname{arctanh}(b/s)$ in $s$ is $-b/(s^2-b^2)$. Use $s-1\le h$ and $g\ge0$.

In the lower half-plane $D_Y$ is nonnegative harmonic. Its boundary values on the indicated interval are continuous, including the integrated logarithmic singularities. Thus it majorizes $2G$ times the harmonic measure of this interval, by the Poisson inequality for positive harmonic functions. This harmonic measure is at least $1/2$ in the lower half of the disk of radius $R$, by the angle subtended by the diameter. In each row $G>0$ and $G+3Q(L)>.0604$. Since $Q$ increases up to $.665$ and $p\le1/3$, (1) excludes every zero in the closed disk. This argument uses harmonic measure in the lower half-plane only.

| $L$ | $H$ | $R$ |
|---:|---:|---:|
| 0 | .30 | 1.30 |
| .30 | .40 | 1.42 |
| .40 | .45 | 1.50 |
| .45 | .50 | 1.58 |
| .50 | .53 | 1.65 |
| .53 | .56 | 1.71 |
| .56 | .59 | 1.78 |
| .59 | .61 | 1.85 |
| .61 | .63 | 1.95 |
| .63 | .65 | 2.05 |
| .65 | .665 | 2.15 |

## 3. A stationary estimate for a canonical product

Rotate to $F(0)>0$ and put $k=u_t(0)$, $v_0=u_x(0)$, $u_0=u(0)$, $B=kY/p$ and $T=H^2/R^2$. For each zero $w=a_w-ib_w$ counted with multiplicity set
$$
 x_w=Y^2/|w|^2,\qquad m_w=b_wY/|w|^2,\qquad z_w=x_w+2m_w.
$$
The inner-function argument in A023 gives $\sum m_w\le B$. This also follows by dividing $F^*/F$ by the finite Blaschke factors and differentiating the modulus at zero, then increasing the finite set. Thus $k\ge0$. Write $B_0=B-\sum m_w$. The genus-one factors and their derivatives give
$$
 \begin{aligned}
 u(iY)-u_0&=pB_0+\tfrac p2\sum_w\log(1+z_w),\\
 Y\ell&=pB_0+p\sum_w (x_w+m_w)/(1+z_w),\\
 |v_0|&\le p\sum_w \frac{|a_w|z_w}{|w|^2(1+z_w)}
 \le (Y\ell+kY)/R.
 \end{aligned}                                                     \tag{2}
$$
The last line uses the horizontal stationarity condition and $z_w=(x_w+m_w)+m_w$. These sums converge since the reciprocal squares are summable and $\sum m_w<\infty$.

Let $c=.021$. For $x,m\ge0$, $z=x+2m$, we have
$$
 \log(1+z)-m-\frac{x+m}{1+z}
 \le\frac{xz-z^3/(3(1+z))}{2(1+z)}
 \le\frac{(x+c)(x+m)}{2(1+z)} .
$$
For the first inequality differentiate the upper bound $z(2+z)/(2(1+z))-z^3/(6(1+z)^2)$ for the logarithm. The derivative of the difference is $z^3/(3(1+z)^3)$. The second inequality reduces to $x(z-c-x)\le cz+2z^3/(3(1+z))$. For $z>c$ maximize the left side and multiply through by $12(1+z)$. With $s'=z-c$ the required polynomial is
$$
 5(s')^3+(33c-3)(s')^2+(48c^2+12c)s'+20c^3+12c^2\ge0 .
$$
The quadratic multiplying $s'$ has negative discriminant. The case $z\le c$ is immediate.

Subtracting half the second identity of (2) and $kY/2$ from the first cancels $B_0$. Since $x_w\le T$, $\ell\le Y/3$, we obtain
$$
 u(iY)-Y\ell/2\le u_0+kY/2+(T+c)Y^2/12 .                        \tag{3}
$$
The Euler product gives $\log S(Y)-Y\ell/2\ge .005Y^4$. Indeed $\log(1+t)-t/(1+t)\ge t^2/2-2t^3/3$ for $t\ge0$, so the coefficient after division by $Y^4$ is at least $1/180-Y^2/945$.

We will also use $k/Y\ge1/12$. The first variation of A023 gives
$$
 (\ell-k)/Y\le ((1-k)^2+v_0^2)/4 .
$$
If $k/Y<1/12$, the last line of (2) bounds $|v_0|$ by $5Y^2/(12R)$. Since $\ell/Y\ge1/3-Y^2/45$ by the Euler product, we would have $1/24\le Y/45+Y/576+Y^3(5/(12R))^2/4$, impossible even at $.665$ and $R=1.30$. The real variation in A023 is valid for all $0<p<1$.

## 4. Two upper bounds for the imaginary component

Write $F_2=(F-F^*)/(2i)$ and $\epsilon=J^{-1}\int |F|^{p-2}F_2^2$. The projection identities of A023 give
$$
 \Re(F^*(iY)/F(iY))=1-2\epsilon,\qquad
 e^{u_0}\le1-\frac{p}{1+p}\epsilon .
$$
For $r=|w|>Y$, the logarithm of the linear factor contributes to the odd half difference divided by $p$ the quantity $\tfrac12\operatorname{arctanh}(2m_w/(1+x_w))$. Its genus-one exponential contributes $-m_w$. The full sum of these subtractions is already in $B_0$. Consequently
$$
 -\tfrac12\log |F^*(iY)/F(iY)|
 \ge B_0+\sum_w m_w/(1+x_w)\ge B/(1+T).
$$
In particular $\epsilon\ge E(B)=(1-e^{-2B/(1+T)})/2$. If $\epsilon\le A Y^2$ with $2AH^2<1$, positivity of the real part gives
$$
 B/Y^2\le b(A)/H^2,\qquad b(A)=-\tfrac{1+T}{2}\log(1-2AH^2),     \tag{4}
$$
by the positive series for the logarithm.

Use the following three exponent bands $[l,P]$.

| $l$ | $P$ | $M$ | $A_1$ | $A_2$ |
|---:|---:|---:|---:|---:|
| $2/9$ | .28 | .806 | .516 | .496 |
| .28 | .31 | .785 | .476 | .470 |
| .31 | $1/3$ | .775 | .464 | .460 |

The division estimate of A023 with $J_0=5.5$ holds on these bands. Its proof by rearrangement, the logarithmic Poisson inequality and the arithmetic-geometric mean only uses positivity of
$$
 D(p)=\tfrac4{5.5}\big(1/(1+p)-.178(1+p/2)\big)
$$
and $pD(p)<1$ at the moment step. Both hold here. Also $D'+D^2<0$ since $D^2<(4/5.5)^2/(1+p)^2$. Thus the decreasing bound $(1-pD(p))^{-1/p}/2$ is at most $M$ by the left endpoint tests. Projection followed by division by the zero of $F_2$ at zero gives the initial $\epsilon\le M^2Y^2$ as in A023.

We describe an update $A\mapsto A'$ to apply first to $(M^2,A_1)$ and then to $(A_1,A_2)$. Put $b=b(A)$, $a_0=.60$ and
$$
 \begin{aligned}
 \mu_*&=(1+T)/3+\max(0,2H^2/3-l)b/H^2,\\
 \delta_*&=Pb/2+(T+c)H^2/12,\\
 m_*&=2a_0\left[1-\delta_*-\frac{\mu_* a_0^2}{2}
 \left(\frac13+\frac{a_0^2}{10(R^2-a_0^2)}\right)\right],
 \qquad D_*=1-m_*/5.62.
 \end{aligned}
$$
Indeed $\mu=p\sum|w|^{-2}$ satisfies
$$
 Y^2\mu+kY\le (1+T+2B)Y\ell
$$
by (2), including its nonnegative residual $pB_0$. Hence $\mu\le\mu_*$ by (4). Equation (3) gives $u_0\ge-\delta_*$. On $|x|\le a_0$ the symmetric product and $\log(1-t)\ge-t-t^2/(2(1-t))$ give
$$
 [u(x)+u(-x)]/2\ge u_0-\mu_*\big(x^2+x^4/(2(R^2-a_0^2))\big)/2.
$$
Integrating $e^u\ge1+u$ gives central mass at least $m_*$.

If $\epsilon>0$ normalize $V=|F_2(x)/x|^p/c_1^p$ to integral $J$. Then $V\le1$ and $\epsilon\le Yc_1$ by extremality at $iY$. Integrate $|x|^p V$ outside $[-a_0,a_0]$. The division estimate minus the largest central integral bounds this from below. Hölder with exponents $2/p,2/(2-p)$ bounds it from above. Dividing by $J$ gives
$$
 M^{-p}-\frac{2a_0^{1+p}}{5.5(1+p)}
 \le(\epsilon/c_1^2)^{p/2} D_*^{1-p/2}
 \le(\epsilon/Y^2)^{-p/2}D_*^{1-p/2}.
$$
The left side exceeds $D_*(A'D_*)^{-p/2}$ at both band endpoints and hence throughout. In fact the difference is concave. The first term has second derivative below $.26^2\cdot1.1$, the central integral term is convex, and the last subtracted term has second derivative at least $D_*\cdot.8^2/4$ since $-\log(A'D_*)>.8$. These inequalities are checked for every row. This proves $\epsilon\le A'Y^2$, also immediate at zero.

## 5. Contradiction

For fixed $p,T$ set $f(x)=-\log(1-pE(x)/(1+p))-px/2$. This function is concave on $[0,\infty)$ and $f(0)=0$, since the argument of the logarithm is a positive constant plus a positive multiple of an exponential. By projection and (3),
$$
 f(B)/Y^2\le(T+c)/12-.005L^2 .
$$
But $Y^2/(12p)\le B\le Y^2b(A_2)/H^2$. Concavity reduces the lower estimate of $f$ to those two endpoints. At either endpoint $B=zY^2$, $f(zY^2)/Y^2\ge f(zH^2)/H^2$.

For $x>0$ we have $E(x)/x\ge r(x)=1/(1+T+x+x^2/3)$ by $\coth v\le1/v+v/3$ at $v=x/(1+T)$. Thus $f(x)/(px)\ge U(x)$ with
$$
 U(x)=\frac{r(x)}{1+P}-\frac12+\frac{l\,r(x)^2 x}{2(1+P)^2}.
$$
This uses the first two terms of $-\log(1-t)$. At the left endpoint apply the decrease of $f(x)/x$ once more to replace $H^2/(12p)$ by $H^2/(12l)$. At the right endpoint $U(b(A_2))>0$. With $b=b(A_2)$ the certificate checks
$$
 \min\left\{\frac{U(H^2/(12l))}{12},\frac{l b}{H^2}U(b)\right\}
 >(T+c)/12-.005L^2
$$
in all 33 rectangles. This is the contradiction.

## Reproduction and limits

Run **python -B slope-certificate.py** with Python 3.10 or newer and assertions enabled. The program uses rational arithmetic and adjacent integer power bounds. The upper estimate for a negative logarithm uses a geometric remainder, rounded out again when used as the right endpoint by concavity. In the exterior updates both $\mu_*$ and $\delta_*$ increase with this endpoint. In the zero test only positive partial sums are used for the logarithms and inverse hyperbolic tangent, with opposite square-root bounds for the positive and negative terms. The printed margins are lower bounds rounded down in millionths. The [transcript](slope-certificate.txt) records the numerical checks. For the ingredients from A023 also run the programs listed in [its proof](paper.md). This is an analytic argument with a finite certificate for constants. The certificate alone cannot validate the analytic hypotheses or settle the rest of the conjecture.
