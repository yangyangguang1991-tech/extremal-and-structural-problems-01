# Two orthogonal functions for point evaluation in Paley-Wiener spaces

**Abstract.** A stationary point of the normalized evaluation norm gives two orthogonal functions in the Hardy space of the disk. Their first four Taylor coefficients exclude positive maximizing heights away from zero for exponents between one and five quarters. Near zero a translated real projection gives a separate contradiction. We give the details and finite rational checks, including the endpoint at exponent one.

## 1. The comparison

For a nonzero entire function $f$ of exponential type at most $\pi$ in $L^p(\mathbb R)$, let
$$
S(v)=\sinh(v)/v,\quad S(0)=1,\qquad
K_p(y)=\sup_f\frac{|f(iy)|^p}{S(\pi p y)\int_{\mathbb R}|f|^p},\qquad C_p=K_p(0).
$$

**Theorem.** If $1\le p\le5/4$, then $K_p(y)<C_p$ for every $y>0$.

The comparison is with the real axis. It implies the assertion about the supremum over heights in [Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57) on this interval. The [announcement by Ortega-Cerda, Radchenko and Seip following (1.9)](https://arxiv.org/pdf/2612.21879#page=4) mentions $p>2$ and unspecified additional exponents. We make no assertion of priority. The trial and local argument develop the paired-zero and real-projection calculations in [A023](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A023/paired.md) and [the stationarity argument in A024](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A024/stationarity.md). We prove all estimates used here. Two programs using integer and rational arithmetic accompany the proof.

Set $Y=\pi p y$ and normalize $F(z)$, a multiple of $f(z/(\pi p))$, by
$$
J=\int_{\mathbb R}|F|^p=\pi p/C_p .
$$
Then $|F|\le1$ on the line by translation. The usual Paley-Wiener bounds give $0<C_p<\infty$ and $|F(x+it)|^p\le e^{|t|}$ by Bernstein's inequality. For the corresponding Hardy space bound see the argument preceding (9.3) in the first reference. In fact $e^{iz/p}F(z)$ is bounded analytic above the line with boundary values in $L^p$, hence belongs to $H^p$ by the subharmonic Poisson majorant. Evaluation there yields $4\pi Y e^{-Y}|F(iY)|^p\le J$.

We will verify $2C_p/p>1.037$ in Section 7. Thus $K_p(y)\le p/(2(1-e^{-2Y}))$ excludes all sufficiently large heights. If strict comparison fails, there is a positive global maximizing height. Indeed, a sequence approaching a supremum larger than one for $|F(iY)|^p/S(Y)$ has bounded heights and a locally uniformly convergent subsequence by the growth bound. Fatou's lemma gives an integral at most $J$. Equality follows by rescaling and the limiting height cannot be zero. For a supremum of one, failure supplies a fixed positive height and the same compactness argument applies there.

Rotate an extremizer so that $F(iY)>0$ and average it with $\overline{F(-\bar z)}$. Convexity and rescaling show the average is also extremal. We use this symmetric function throughout. With $u=p\log|F|$ and subscripts for partial derivatives in $x,t$, we obtain
$$
u(iY)\ge\log S(Y),\quad u_t(iY)=\ell=\coth Y-1/Y,\quad u_x(iY)=0,\quad u_{tt}(iY)\ge0.
$$
The last inequality uses the horizontal maximum given by real translations and harmonicity at the evaluation point.

## 2. The two columns

An upper half-plane zero could be reflected below the line by a rational factor preserving type and boundary norm and increasing the evaluation. Thus $F$ has no such zero. Put $F^*(z)=\overline{F(\bar z)}$ and $\Theta=F^*/F$. We record why $|\Theta|\le1$ above the line. The positive harmonic representation of $t-u(x+it)$ gives
$$
u(x+it)=\delta t+P_t*u(x),\qquad P_t(x)=t/(\pi(x^2+t^2)),\qquad\delta\le1 .
$$
The boundary density follows by continuous extension away from isolated real zeros. At these zeros logarithmic growth rules out atoms, which exhaust the possible remaining singular measure. If $\delta<1$, multiplication by $e^{-i\eta z/p}$ for $0<\eta<\min(1,1-\delta)$ preserves the growth bound in both half-planes and improves evaluation. Thus $\delta=1$. The logarithmic Poisson majorant for the bounded analytic function $e^{iz/p}F^*$ gives the assertion. Real zeros cancel in the quotient.

For every admissible variation $G$ with bounded quotient $G/F$ on the real line except at removable points, differentiation with real and imaginary increments gives
$$
J^{-1}\int_{\mathbb R}|F|^p G/F=G(iY)/F(iY).
$$
Indeed the quotient in the boundary integral is bounded, so differentiation is dominated even for $p=1$. Write $\zeta=(z-iY)/(z+iY)$ and $\alpha=\Theta(iY)$. Use first $G=F^*$, then
$$
G(z)=\zeta\big(F(z)-\bar\alpha F^*(z)\big).
$$
The simple pole at $-iY$ cancels by the definition of $\alpha$, and $G(iY)=0$. Both variations preserve the allowed type and are in $L^p$. In the disk, with $z=iY(1+\zeta)/(1-\zeta)$, define
$$
h(\zeta)=\sqrt{4\pi Y/J}\,\frac{e^{iz/2}F(z)^{p/2}}{1-\zeta},
\qquad g(\zeta)=\zeta(1-\bar\alpha\Theta(z))h(\zeta).
$$
Choose the branch positive at $iY$ for the power of $F$. The half-plane Hardy function $(e^{iz/p}F)^{p/2}$ is in $H^2$. The Cayley isometry gives $\|h\|_2=1$, with boundary measure $|h|^2d\theta/(2\pi)=|F(x)|^p dx/J$. The second choice of direction gives $\langle g,h\rangle=0$. The first gives the average of $\Theta$ against this probability measure as $\alpha$. Since $|\Theta|=1$ on the line, $\|g\|_2^2=b=1-|\alpha|^2$.

Write $c_0=h(0)^2$ and $\tau=2Y/(e^{2Y}-1)$. Then
$$
c_0\ge1.037(1-e^{-2Y}),\qquad h'(0)/h(0)=1+Y(\ell-1)=\tau .
$$
The first assertion follows by substituting $S(Y)$ and $J$ and the second by logarithmic differentiation. Immediately $c_0(1+\tau^2)\le1$. This already suffices for the largest heights. When $b>0$, the two coefficient columns of $h,g/\sqrt b$ are orthonormal. Keeping any initial rows gives a contraction, a stronger condition that we use in Section 5.

## 3. A stationary zero calculation

For the remaining heights put $a=Y\ell/p$. We use the following calculations only when $a<1/2$. Write $F=z^\nu H$ with $H(0)\ne0$. For every nonzero zero $w=A-iB_w$ with multiplicity put
$$
x_w=Y^2/|w|^2,\quad m_w=B_wY/|w|^2,\quad z_w=x_w+2m_w,\quad r_w=(x_w+m_w)/(1+z_w).
$$
Here $B_w\ge0$ and $m_w^2\le x_w$. Set $B=Y\partial_t\log|H|(0)$ and $B_0=B-\sum m_w$. To see $B_0\ge0$, remove any finite collection of Blaschke factors for zeros $\bar w$ of $\Theta$ above the line. The quotient remains contractive by the disk Schwarz lemma and has modulus one at zero. Its inward logarithmic derivative is $(-2B+2\sum m_w)/Y$ for that collection. This proves convergence and the bound.

The genus-one Hadamard product of $H$ gives
$$
a=\nu+B_0+\sum r_w .
$$
Indeed $Y$ times the derivative of $\log|1-it/w|$ at $Y$ is $r_w$, and the compensating exponential contributes $-m_w$. The reciprocal squares are summable. Thus $\nu=0$ and we may take $F(0)>0$ by the symmetry and absence of zeros above the origin. Put $k=u_t(0)$ and $d=k/Y$, so $B=dY^2/p$. Since $r_w\ge m_w/(1+m_w)$ we have $a\ge B/(1+B)$, by bounding the individual denominators by $1+B$. Clearing $r_w\le a$ also gives $x_w\le a/(1-a)$, so $|w|>Y$.

The additional variation $\Psi=(F'-F'(0)F/F(0))/z$ is entire and admissible by Bernstein's $L^p$ derivative bound. Its quotient need not be bounded. For $p>1$ differentiation follows by the Holder inequality and for $p=1$ the absolute difference quotient is dominated by $|\Psi|$ off the null set of zeros. With $W=|F|^p$ on the line and $W_0=W(0)$, the real logarithmic variation at $iY$ is $-(\ell-k)/Y$, while the integral variation divided by $J$ is $J^{-1}\int W'(s)/s\,ds$. Hence
$$
J(\ell-k)/Y=\int_{\mathbb R}(W_0-W(s))/s^2\,ds.
$$
Integration by parts uses evenness, smoothness near zero, local absolute continuity and boundedness at infinity. In the numerator insert and subtract $(1+q^2s^2)W(s)$ for $q>0$ and use $1-v\le-\log v$ with $v=(1+q^2s^2)W(s)/W_0$. The Poisson representation differentiated at zero gives $\int(\log W_0-\log W(s))/s^2\,ds=\pi(1-k)$ by dominated convergence. The integrand is bounded near zero and has integrable logarithmic singularities, with integrability at infinity from the same representation. Integration by parts gives $\int\log(1+q^2s^2)/s^2\,ds=2\pi q$. Choosing $q=\pi W_0/J$ yields
$$
\ell/Y-d\le q(1-k)-q^2\le(1-dY)^2/4 .
$$

## 4. Uniform bounds on a parameter rectangle

Use $l\le p\le P$ and $L\le Y\le H_1$ with $Y>0$, and abbreviate $e=H_1^2$. The Euler product for $S$ gives
$$
g_0=1/3-e/45\ \le\ \ell/Y\ \le\ g_1=1/3-L^2/45+2e^2/945 .
$$
Indeed expand $2/(\pi^2 j^2+Y^2)$ through the first negative and then the next positive term and sum. Define
$$
a_*=eg_1/l,\quad D=g_1/(1-a_*),\quad V=De/l .
$$
In all applications here $a_*<1/2$ and $DH_1<1$. Thus $d\le D$, $B\le V$ and $x_w\le V$. Starting at zero the lower bound $K$ for $d$ can be updated by $K\gets g_0-(1-KL)^2/4$ using Section 3.

Reflection about the imaginary axis pairs off-axis zeros of equal $x_w,m_w$. Hence $2m_w\le B$ for such a zero. On the axis $x_w=m_w^2$. Starting at $T=V$ for the upper bound on $x_w$, multiply the stationary identity by $1+T+B$ to obtain
$$
(1+T+B)a\ge B+\sum_{\rm off}x_w+\sum_{\rm axis}m_w(T+B-m_w)/(1+m_w).
$$
Each off-axis pair contributes twice its $x_w$ to the first sum. The bound on that sum decreases with $d$ after using $eg_1<l$. We can therefore update
$$
T\gets\min\{T,\max(V^2,e((1+T+Ke/l)g_1-K)/(2l))\}.
$$
Also the axial terms cost at least $m_wT/(1+V)$ beyond their contribution to $B$ and $m_w^2\le V m_w$. This gives
$$
p\sum |w|^{-2}\le A(d)=(1+T+de/l)g_1-d+d\max(0,V-T/(1+V)).
$$

For the fixed function $F$, define $M(t)=-\log|\Theta(it)|/2$ near $Y$ and abbreviate $M=M(Y)$. There are no zeros of $F$ on the imaginary segment from $-Y$ to $Y$. Thus $\alpha=e^{-2M}$ is real and positive. Subtracting the two product formulas at opposite heights gives
$$
M=B_0+\tfrac12\sum\operatorname{arctanh}(q_w),\qquad q_w=\frac{2m_w}{1+x_w},\qquad M\ge B/(1+T).
$$
In particular $M>0$ and $b=1-e^{-4M}>0$ since $K>0$. In differentiating these formulas replace $Y$ in $x_w,m_w$ by $t$ and $B_0$ by $tB_0/Y$. Ordinary differentiation is justified locally by summability of $m_w$ and $x_w$ and separation from the zeros. Let $M_1=YM'(Y)$, $M_2=Y^2M''(Y)$. We have
$$
M_1\ge \rho M,\qquad \rho=(1-T)/(1+T).
$$
Indeed $Yq_w'=q_w(1-x_w)/(1+x_w)$ and $q/(1-q^2)\ge\operatorname{arctanh} q$. When $2V<1$, put $R_0=1/(1-4V^2)$. Then
$$
M_1\le R_0M,\qquad M_2\ge-6TR_0M.
$$
Use $q_w\le2V$, $\operatorname{arctanh}q\ge q$ and $Y^2q_w''=-2x_w(3-x_w)q_w/(1+x_w)^2$. The second derivative of the outer inverse hyperbolic tangent contributes a nonnegative term.

## 5. Four rows at intermediate heights

Let $U=Y^2u_{tt}(iY)$, $U_3=Y^3u_{ttt}(iY)$. Differentiating the quadratic $1+2m_w t/Y+x_w(t/Y)^2$ inside the logarithm gives
$$
U=p\sum\left(\frac{x_w}{1+z_w}-2r_w^2\right),\qquad
U_3=p\sum\left(8r_w^3-\frac{6r_w x_w}{1+z_w}\right).
$$
The off-axis sum of squares of the $r_w$ is at most $a^2/2$ by pairing. On the axis $\sum r_w\le\sum m_w/(1+x_w)\le M$ since $m_w<1$. Also $B_0+\sum m_w/(1+z_w)\le M$. Consequently
$$
U\ge\max(0,p(a-M-a^2-2M^2)),\qquad \tfrac23 U_3\ge-2p(a^2+2M^2).
$$

Divide the two coefficient columns of Section 2 by $h(0)$. Their first four rows are
$$
\begin{pmatrix}
1 & 0\\
\tau&\sqrt b\\
X&\sqrt b\,Z\\
X_3&\sqrt b\,Z_3
\end{pmatrix},
\quad
\begin{aligned}
X&=\tau-1/2+\tau^2/2+U,\\
X_3&=\tau-2/3+\tau(\tau-1/2)+\tau^3/6+(2+\tau)U+2U_3/3,\\
Z&=\tau+4\alpha^2M_1/b,\\
Z_3&=X+(4\alpha^2/b)((1+\tau)M_1+M_2-2M_1^2).
\end{aligned}
$$
For verification take real $\zeta$ near zero. Then $t=Y(1+\zeta)/(1-\zeta)$ and $\log h$ differs from $(u(it)-t)/2-\log(1-\zeta)$ by a constant. Its coefficients of degrees one through three are $\tau,\tau-1/2+U,\tau-2/3+2U+2U_3/3$. Exponentiation gives the first column. The coefficients of degrees one and two of $\Theta(it)/\alpha$ are $-4M_1$ and $-4M_1-4M_2+8M_1^2$, giving the second.

Here are precise rules for bounding the rows. A subinterval $m\le M\le n$ gives
$$
C=1.037(1-e^{-2L})\le c_0,\quad t_0=2H_1/(e^{2H_1}-1)\le\tau,\quad b_0=1-e^{-4m}\le b.
$$
The middle inequality uses monotonicity. Put
$$
E=2P(a_*^2+2n^2),\quad U_0=\max(0,L^2g_0-Pn-E/2),\quad N=e^{-4n}(1+2m).
$$
Then $U\ge U_0$ and $4\alpha^2M/b\ge N$ since $4M/b=2M(1+\coth(2M))$. Lower bounds for $X,X_3$ are given by $t_0,U_0,-E$ in place of $\tau,U,2U_3/3$. The combined polynomial $\tau-2/3+\tau(\tau-1/2)+\tau^3/6$ is increasing on the positive line. Write $X_0$ for the lower bound on $X$. Lower bounds for $Z,Z_3$ are
$$
t_0+N\rho,\qquad X_0+N((1+t_0)\rho-6TR_0-2nR_0^2).
$$
Use the last expression only if $2V<1$ and the expression in parentheses is nonnegative. Retain an initial set of rows with all lower bounds nonnegative.

Write the two lower columns as $u_1,\sqrt{b_0}\,u_2$, with $r=\|u_1\|^2$, $s=\|u_2\|^2$, $v=u_1\cdot u_2$. Then necessarily
$$
1-Cr\ge0,\quad 1-Cb_0s\ge0,\quad (1-Cr)(1-Cb_0s)\ge C^2 b_0v^2.
$$
Indeed the actual squared norm on nonnegative input vectors dominates that of the lower matrix multiplied by $\sqrt C$. The latter matrix has nonnegative entries so its norm is attained on a nonnegative vector. The three inequalities say exactly that the identity minus its Gram matrix is positive semidefinite.

For $Y\ge9/5$ use $C>1$ at $L=9/5$. For $0.46\le Y\le9/5$ begin with the two entries of the first column alone, testing $C(1+t_0^2)>1$. Where necessary, use Section 4 and subdivide $M$ from $KL^2/(P(1+T))$ to $1/2$. The two-row inequality at $m=1/2$ excludes the whole remaining ray by monotonicity in $b_0$. Section 7 details the finite check. No upper bound on $M$ is assumed.

## 6. Heights up to 0.46

We now exploit translation on the real axis. For the logarithmic remainder set
$$
J_0=T-\frac{T^2}{3(1+T+V)},\qquad R(d)=\frac14\left[J_0\left(g_1-\frac d{1+T+V}\right)+\frac{2dT}{(1+T)^2}\right].
$$
The product and the stationary identity give
$$
u(iY)-u(0)-Y(\ell+k)/2
=\tfrac p2\sum(\log(1+z_w)-m_w-r_w)\le Y^2R(d).
$$
An axial term is $2\log(1+m_w)-m_w-m_w/(1+m_w)\le0$ by differentiation. For an off-axis term abbreviate $z=z_w$, $x=x_w$, $m=m_w$. Then
$$
\log(1+z)\le\frac{z(2+z)}{2(1+z)}-\frac{z^3}{6(1+z)^2}.
$$
The derivative of the difference of the right and left sides is $z^3/(3(1+z)^3)$. Expand $z^3=x^3+6xmz+8m^3$. Subtracting $m+r_w$ leaves at most $J_0x/(2(1+z))+xm/(1+z)^2$ since $z\le T+V$ and $x-x^2/(3(1+T+V))$ increases up to $T$. In the stationary identity reserve at least $B/(1+T+V)$ for the slope, using $r_w=m_w/(1+m_w)$ on the axis. The sum of the remaining off-axis $x/(1+z)$ is at most $a-B/(1+T+V)$. Also $x/(1+z)^2\le T/(1+T)^2$. This proves the claimed estimate.

Write $F=F_1+iF_2$ using the real entire components, even and odd respectively. For $\epsilon=J^{-1}\int |F|^{p-2}F_2^2$ the variation in the direction $F^*$ gives $1-2\epsilon=\alpha$. Thus $\epsilon\ge E(B)=(1-e^{-2B/(1+T)})/2$. Let $t\ge0$ have probability density proportional to $(1+t^2)^{-2-p/2}$ and put $m=\min(t,2)$. Then
$$
\mathbb E\left[J^{-1}\int |F_1-tF_2|^p\right]=1-\frac{p\epsilon}{1+p},\qquad
\mathbb E m^2>.389,\quad\mathbb E[m(t-m)]>.018 .
$$
The integrals with opposite signs of $t$ coincide. After averaging both signs and setting $t=\tan\theta$, the mean of $|A_1+t A_2|^p$ for $A_1^2+A_2^2=1$ is the integral of $|\cos(\theta-\phi)|^p\cos^2\theta$ over a period divided by the integral of $|\cos\theta|^{p+2}$, with $(A_1,A_2)=(\cos\phi,\sin\phi)$. A shift and integration by parts give $A_1^2+A_2^2/(1+p)$. Apply this at each point after division by $|F|$. For the two moment bounds the integrands increase with $t$ and the ratio of the densities at larger and smaller $p$ decreases with $t$. The densities cross once, so the smallest moments occur at $5/4$.

Use $c=19/50$, $s=cmY$, $r=4c^2T$ and $A_0=2cV/(1-r)$. Here $r$ bounds $s^2/|w|^2$ and $r,A_0<1$. For $\gamma=-\arg F(s)$ continued from zero we have
$$
\frac{ks}{p(1+r/3)}\le\gamma\le\frac{ks}{p(1-r)}\le A_0,\qquad
\frac{|F(s)|}{|F(0)|}\ge 1-\frac{s^2 A(d)}{2p(1-r)} .
$$
Indeed the negative argument derivative at real $v$ is $B_0/Y+\sum B_w/|v-w|^2$. Average the factors $|w|^2/|v-w|^2$ over each reflection pair. Their mean is at least $1/(1+v^2/|w|^2)$ by convexity and at most the mean of $(1\pm v/|w|)^{-2}$ by maximizing the absolute real part of the zero. Both bounds hold on the axis. Integrate over $[0,s]$, using convexity for the lower bound and the exact average $1/(1-s^2/|w|^2)$ for the upper one. For the modulus multiply the products at $s,-s$, use symmetry and $|1-s^2/w^2|\ge1-s^2/|w|^2$, then use $\log(1-x)\ge-x/(1-r)$ for $0\le x\le r$ and $e^{-x}\ge1-x$.

Define
$$
D_0=\frac{c^2 A(K)}{2l(1-r)},\qquad
P_d=\frac{cd(1-A_0^2/6)(1-4D_0e)}{1+r/3},\qquad
N_d=\frac{c^2}2\left(\frac{A(d)}{1-r}+\frac{d^2}{l(1-r)^2}\right).
$$
On each rectangle $A$ decreases, $A(D)\ge0$ and $4D_0e<1$. The previous lower bound for the modulus ratio is at least $1-4D_0e$. Use $\cos\gamma\ge1-\gamma^2/2$ and $\sin\gamma\ge\gamma(1-A_0^2/6)$ in $|F(s)|(\cos\gamma+t\sin\gamma)$. For the cosine contribution keep both losses and discard their nonnegative product. For the sine contribution keep the uniform lower bound for the modulus ratio. The tangent inequality $x^p\ge1+p(x-1)$ for $x\ge0$ now gives
$$
\frac{|F_1(s)-tF_2(s)|^p}{W_0}\ge1+Y^2(P_dtm-N_dm^2).
$$
Real point evaluation bounds the numerator by $J^{-1}\int|F_1-tF_2|^p$. The function $P_d-N_d$ is concave and positive at $K,D$ in every cell. Taking expectations and using the two moment bounds gives
$$
1-\frac{p\epsilon}{1+p}\ge W_0(1+Y^2 G(d)),\qquad G(d)=.389(P_d-N_d)+.018P_d .
$$
This retains the positive contribution from $t>2$ even though the evaluation point is capped.

For $0<Y\le .46$ the Euler product gives $\log S(Y)-Y\ell/2\ge .0051 Y^4$. Apply $\log(1+z)-z/(1+z)\ge z^2/2-2z^3/3$ to $z=Y^2/(\pi j)^2$, obtaining the coefficient $1/180-e/945$. Combining the last display with the remainder bound, $u(iY)\ge\log S(Y)$ and $\log(1+x)\ge x/(1+x/2)$ for $x\ge0$ forces
$$
\frac{f(B)}{Y^2}+\frac{G(d)}{1+eG(d)/2}-R(d)+.0051 L^2\le0,
\qquad f(B)=-\log(1-pE(B)/(1+p))-pB/2.
$$
At fixed $Y,p$ the left side is concave in $d$. In fact $f$ is the negative of a log-sum-exp function minus a linear term. The function $x/(1+ex/2)$ is increasing and concave for $x\ge0$ and $R$ is affine. It suffices to contradict the inequality at $d=K,D$. For either endpoint put $w=de/l$ and $v=(1+T+w+w^2/3)^{-1}$. Since $f(0)=0$, the quotient $f(x)/x$ decreases for $x>0$. Here $0<B=dY^2/p\le w$, so
$$
\frac{f(B)}{Y^2}=\frac{d}{p}\frac{f(B)}{B}\ge\frac{d}{p}\frac{f(w)}{w}\ge d\left(\frac{v}{1+P}-\frac12+\frac{lv^2w}{2(1+P)^2}\right).
$$
Use $-\log(1-x)\ge x+x^2/2$ and $E(w)\ge wv$, which follows from $1/E(w)=1+\coth(w/(1+T))$ and $\coth t\le1/t+t/3$ for $t>0$. This last bound follows from the Euler product. The estimate works down to arbitrarily small positive heights.

## 7. Reproducible finite inequalities

### The real trial and the projection moments

Use the even function
$$
T_*(x)=\frac{\cos(\pi x)(1-x^2/\beta)}{(1-4x^2)(1-4x^2/9)},\qquad \beta=(13/10)^2 .
$$
Its singularities are removable, the type is at most $\pi$, the real decay is quadratic and its value at zero is one. Thus $2C_p/p\ge 1/(p I_p)$ for $I_p=\int_0^\infty |T_*|^p$. The program trial.py gives upper bounds $.936623742,.838428588,.770149932$ for $I_p$ at $1,9/8,5/4$. Convexity of the integrand in $p$ permits straight-line interpolation of these upper estimates. Maximizing the resulting quadratic for $p I_p$ on each segment gives $2C_p/p>1.037$.

For clarity, write $\operatorname{sinc} x=\sin(x)/x$ by continuity. On $[0,1]$ and $[1,2]$ respectively the absolute values after cancellation are
$$
\frac{\pi\operatorname{sinc}(\pi(x-1/2))(1-x^2/\beta)}{4(x+1/2)(1-4x^2/9)},\qquad
\frac{9\pi\operatorname{sinc}(\pi(x-3/2))|1-x^2/\beta|}{4(4x^2-1)(x+3/2)}.
$$
Use 8192 equal cells per interval. Take the sinc at the nearer endpoint to the center. The first rational factor decreases. In the second take the larger absolute numerator and smaller denominator. On $[2,64]$ take 512 cells per unit interval. Both the positive envelope $R_*(x)=9(x^2/\beta-1)/((4x^2-1)(4x^2-9))$ and $x^2R_*(x)$ decrease by factoring into decreasing positive ratios. Use the left envelope and maximum absolute cosine. Beyond $N=64$ each period has mean cosine power at most $2/\pi$. Comparing a decreasing sum to the first term plus its integral gives the tail bound $(2/\pi)R_*(N)^p(1+N/(2p-1))$.

The program encloses $\pi$ by the alternating series in Machin's identity. It bounds sinc and cosine on $[0,\pi/2]$ by their polynomials through degree sixteen at a lower argument. Integer eighth roots bound all powers on a scale of $10^{14}$. For the projection moments integrate $(1+t^2)^{-21/8}$ on $[0,16]$ with step $1/8192$. Take the right density and left moment in the numerator and the left density in the denominator. Omit the numerator tail and bound the denominator tail by integrating $t^{-5}$. The resulting lower bounds are $.389132$ and $.018287$.

### Parameter coverage

The program bounds.py uses closed rectangles. It rounds selected upper and lower bounds outward to multiples of $10^{-10}$. It performs nine slope updates and six radius updates. For the local test use scaled height steps of $1/500$ from zero through $.46$ and exponent breakpoints $1,1.15,1.20,1.23,1.24,1.25$. The smallest of the two endpoint margins over 1150 cells exceeds $.00003947$.

For the disk test start with height steps of $.01$ from $.46$ to $1.80$ and the full exponent interval. Bisect whenever the sufficient tests do not yet succeed, including a preliminary refinement when $H_1>1.25$ and the first column is insufficient. Failed cells must be covered by both children. For $0\le x\le4$ the exponential lies between its polynomial through degree 25 and that polynomial plus its last term times $x/(26-x)$ by geometric summation. The first column alone suffices on 90 rectangles. The other accepted subintervals of $M$ use two, three and four rows in 448, 583 and 309 cases, respectively. Each such rectangle also has a separate two-row check for $M\ge1/2$. All tests give strict contradictions, completing the proof.
