# A Gaussian limit at small exponents and a failure of Taylor sign alternation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A223

Let $E_1^p$ denote the entire functions of exponential type at most one with $\int_{\mathbb R}|F|^p<\infty$. Write
$$
 L_r(p)=\sup_{0\ne F\in E_1^p}|F^{(r)}(0)|/\|F\|_p,\qquad r=0,1,\ldots.
$$
By translation the numerator may equivalently be the uniform norm of the derivative. We center extremizers at such a maximum and take the derivative real by a phase choice.

The question is [Gorbachev, Problem 8](https://arxiv.org/pdf/2609.32072#page=37). See the [survey discussion after equation (29)](https://arxiv.org/pdf/2609.32072#page=16), the [original article by Gorbachev and Martyanov](https://www.mathnet.ru/eng/cheb804) and their [letter to the editor](https://www.mathnet.ru/eng/cheb946). We distinguish alternation in the list of all nonzero Taylor coefficients from alternation restricted to orders of one parity. The latter is the sign property involved in the two estimates discussed in the survey.

For every fixed $r$ we prove, with a common constant $\beta>0$ specified below,
$$
 \lim_{p\downarrow0}\frac{L_r(p)}{p^{r/2}L_0(p)}
 =\beta^{r/2}\max_y|\operatorname{He}_r(y)e^{-y^2/2}|.
$$
Here $\operatorname{He}_r$ are the probabilists' Hermite polynomials, defined by the $r$th derivative of the Gaussian after division by $(-1)^re^{-y^2/2}$. For every fixed odd $r\ge3$, all extremizers for sufficiently small positive $p$ satisfy
$$
 F^{(r-2)}(0)F^{(r)}(0)<0,\qquad F^{(r-1)}(0)\ne0.
$$
Thus three consecutive nonzero coefficients already contradict full alternation at or below order $r$. Separately, for odd $r\ge1$ and $0<p\le1/(500r^2)$ full alternation in the infinite sequence is impossible. The explicit range applies to this last conclusion alone.

[Ortega-Cerda, Radchenko and Seip](https://arxiv.org/abs/2612.21879) report uniqueness and evenness of the point-evaluation minimizer for all positive exponents and strict increase of the exponent times its minimum power integral. Their conformal maps describe a fixed positive exponent. We do not claim those results here.

## Preliminaries and the point constant

Take $0<p<1$. The Plancherel-Polya bound, as in [Gorbachev, Section 2](https://arxiv.org/pdf/2609.32072#page=9), gives boundedness on the line. Thus $F\in L^1\cap L^2$, and Paley-Wiener gives an integrable Fourier density supported on $[-1,1]$. The functions $e^{iz}F(z)$ and $e^{-iz}F(z)$ are bounded in the upper and lower half-planes respectively. The maximum principle and subharmonic Poisson bound give
$$
 |F(x+iy)|\le e^{|y|}\|F\|_\infty,\qquad
 |F(x+iy)|^p\le e^{p|y|}(P_{|y|}*|F|^p)(x),\quad
 P_b(x)=b/[\pi(x^2+b^2)]
$$
with $y\ne0$ for the second bound. A unit integral gives a uniform real bound for fixed $p$, also by the Cauchy derivative estimate near a real maximum. Compactness on complex disks and Fatou yield extremizers. A trial function below proves positivity. Taking the real part strictly improves the denominator unless the normalized extremizer is already real on the line.

Every such extremizer has only real zeros. Otherwise for a conjugate pair set $P(z)=(z-a)^2+b^2$ with $b\ne0$. Choose a nonzero real polynomial $Q$ of degree at most two with $(FQ/P)^{(r)}(0)=0$. The rational quotient $Q/P$ is bounded on the line. For small $\eta>0$ the competitors $F(1\pm\eta Q/P)$ are entire of the same type bound, their real multipliers are positive and their designated derivatives agree. Strict concavity gives a smaller mean power integral across the two competitors, a contradiction.

All derivatives have only real zeros as well. For a real entire function of finite exponential type with only real zeros the Hadamard product reads
$$
 H(z)=c z^\ell e^{bz}\prod_j(1-z/t_j)e^{z/t_j},\qquad b,c,t_j\in\mathbb R,\quad\sum_j t_j^{-2}<\infty,
$$
listing nonzero zeros with multiplicities. Off the line the imaginary part of $H'/H$ equals $-\operatorname{Im}z$ times the sum of inverse squared distances to all zeros. The zero-free exponential case cannot decay at both ends. Every derivative decays by Fourier inversion and the Riemann-Lebesgue lemma and none vanishes identically. This proves the assertion inductively.

Write $J(p)=L_0(p)^{-p}$. In the type $\pi$ convention, $\mathcal C_p=\pi/J(p)$. By [Brevig, Chirre, Ortega-Cerda and Seip, Theorem 1.3](https://arxiv.org/pdf/2210.13922#page=4), $c_0=\lim_{p\downarrow0}2\mathcal C_p/p$ lies between $1.1393830$ and $1.1481785$. We need
$$
 I_*=\inf_{0<p<1}pJ(p)=\lim_{p\downarrow0}pJ(p)=2\pi/c_0.
$$
Indeed for fixed $0<s<1$ take a point extremizer $G_s(0)=1$, so $|G_s|\le1$ on the line. With $M=\lceil s/p\rceil$ the test $G_s(x/M)^M$ gives
$$
 pJ(p)\le pM\int |G_s(x)|^{pM}\,dx\longrightarrow sJ(s).
$$
Domination uses $pM\ge s$. Taking the infimum over $s$ proves the formula. In particular $J(p)\ge2\pi/(1.1481785p)$ for the whole range. A coarser independent check is $J(p)\ge\pi/(ep)$. The product gives $|G_p(i/p)|\ge1$ and the Poisson bound there gives the claim.

## A quantitative adjacent-order comparison

For $m\ge0$ and $p\le1/[500(m+1)^2]$ we prove
$$
 L_{m+1}(p)\ge\sqrt p\,L_m(p)/22. \tag{1}
$$
Take an extremizer $G$ with $H=G^{(m)}$, $H(0)=\|H\|_\infty=1$. Put $\delta=mp$, $N=\lceil 2/p+m\rceil$. The admissible trial
$$
 \frac{x^m}{m!}\left(\frac{\sin(x/N)}{x/N}\right)^N
$$
has derivative one. Changing variables to $u=x/N$ gives $L_m(p)^{-p}\le\pi N^{1+\delta}(m!)^{-p}$ since $|u|^\delta|\sin(u)/u|^{Np}\le|\sin(u)/u|^2$. Cauchy's bound on a unit circle and the subharmonic Poisson bound from radius 32 give
$$
 |H(x)|^p\le (m!)^p\frac{33}{31}
 \int_0^{2\pi}|G(x+32e^{i\theta})|^p\frac{d\theta}{2\pi}.
$$
Integration in $x$ costs at most $e^{32p}\|G\|_p^p$ inside the prefactor. Now $pN\le2.002$ and $\delta\log N\le\sqrt{p/500}\log(2.002/p)<0.014$, since the last expression increases up to $1/500$ in our range. Thus
$$
 p\int|H|^p\le\pi\cdot2.002\cdot(33/31)e^{0.078}<29/4.
$$
In the product for $H$ we have $\ell=0$, $c=1$, $b=0$ by stationarity. Let $S=\sum t_j^{-2}$. For all real $v$,
$$
 \tfrac12\int_{-1}^1\log|1-vu|\,du\ge-v^2.
$$
For $|v|\le1$ the series is $-\sum_{j\ge1}v^{2j}/[2j(2j+1)]$ with absolute coefficient sum below one. For $|v|\ge1$ remove $\log|v|$ and use that the average of $\log|u-a|$ is smallest at $a=0$, where it is $-1$. The product tail logarithms converge uniformly on fixed compact intervals. Jensen gives $\int|H|^p\ge2R e^{-pR^2S}$. Choosing $R=6/p$ yields $S\ge p\log(48/29)/36>p/72$.

At $x=1/\sqrt S$ all factors in $|H(x)H(-x)|=\prod_j(1-x^2/t_j^2)$ are nonnegative and their product is at most $e^{-1}$. At least one endpoint has modulus at most $e^{-1/2}$. The mean value theorem gives $\|H'\|_\infty\ge(1-e^{-1/2})\sqrt S>\sqrt p/22$. Translating $G$ proves (1).

## A zero-free disk and an obstruction to alternation

Let $F$ be an order $r$ extremizer and $t$ any zero. The function $G=F/(z-t)$ is admissible. The density $|F|^p/\|F\|_p^p$ is bounded by $1/J(p)$ by point evaluation. Among probability densities under this cap the centered interval of length $J(p)$ with height $1/J(p)$ maximizes the expectation of $|x-t|^{-p}$. This follows by integrating the centered level intervals. Thus for $p\le1/500$,
$$
 \frac{\|G\|_p}{\|F\|_p}\le\frac2{J(p)}(1-p)^{-1/p}
 \le \frac{1.1481785}{\pi}e^{500/499}p<p.
$$
From $F^{(r)}(0)=-tG^{(r)}(0)+r G^{(r-1)}(0)$ and (1) we obtain $1\le p(|t|+22r/\sqrt p)$ if $r\ge1$ and $p\le1/(500r^2)$. Consequently $|t|>0.01/p$. For $r=0$ simply omit the second term. Since all zeros are real this proves a complex zero-free disk.

For odd $r$ the disk prevents odd parity and the designated derivative prevents even parity. To deduce failure of full alternation, write any real bandlimited integrable function as an integral over $[0,1]$ of $A(s)\cos(sx)+B(s)\sin(sx)$ with real integrable coefficients. Its moment functions
$$
 U(z)=\int_0^1 A(s)s^{2z}\,ds,\qquad V(z)=\int_0^1 B(s)s^{2z+1}\,ds
$$
are bounded and holomorphic in the right half-plane. If neither vanishes identically, each has real zeros $x\ge1$ satisfying $\sum(1+x)^{-1}<\infty$ by the Blaschke condition under $z\mapsto(z-1)/(z+1)$. Except for integers with finite reciprocal sum, the three derivatives of orders $2j,2j+1,2j+2$ are nonzero and equal to $(-1)^j U(j),(-1)^j V(j),(-1)^{j+1}U(j+1)$. Alternation requires $U(j)U(j+1)<0$, forcing a zero in every such interval and contradicting the same sum condition. Thus one moment function must vanish identically. Continuity at zero then gives parity, proving the obstruction.

## Local limits at two scales

Fix $r$ and let $p$ tend to zero. Normalize any real extremizer $F_p$ by $\|F_p\|_\infty=1$ and $F_p(0)>0$, possible by the disk just proved. Put $w_p=-\log F_p(0)$. Iterating (1) and using point evaluation and Cauchy's estimate gives
$$
 22^{-r}p^{r/2}\le L_r(p)/L_0(p)\le |F_p^{(r)}(0)|\le e\,r!.
$$
In $|z|<0.01$ let $W_p(z)=p\log(F_p(z/p)/F_p(0))$ with $W_p(0)=0$. Its coefficients $c_{pj}$ are real. We have $\operatorname{Re} W_p(z)\le|\operatorname{Im}z|+pw_p$. Applying the Fourier coefficient bound to $0.005+pw_p-\operatorname{Re}W_p$ on the circle of radius $0.005$ gives $|c_{pj}|\le C A^j(1+pw_p)$ for absolute constants. Put $b_p=c_{p1}/\sqrt p$. Testing both real points $\pm\sqrt p$ for sufficiently small $p$ and bounding the tail gives $|b_p|\le w_p+C'(1+pw_p)$.

On the smaller scale,
$$
 F_p(z/\sqrt p)=e^{-w_p}\exp\left(b_pz+\sum_{j\ge2}c_{pj}p^{j/2-1}z^j\right).
$$
The $r$th derivative at zero of the left side is bounded below in modulus by $22^{-r}$ and above by $C_r e^{-w_p}(1+w_p)^r$ from the power series. Thus $w_p,b_p$ are bounded for fixed $r$. The product gives $\beta_p=-2c_{p2}=p^{-1}\sum_j t_{pj}^{-2}\ge0$, where $t_{pj}$ are the zeros of $F_p$. These numbers $\beta_p$ are bounded above. The trial bound for $m=r$ and the upper derivative estimate imply $\|F_p\|_p^p\le(e\,r!)^p L_r(p)^{-p}\le7/p$ for sufficiently small $p$, since the scaled upper bound tends to $2\pi$. Applying the logarithmic integral bound on radius $5/p$, with the linear term averaging to zero, gives $7\ge10e^{-pw_p-25\beta_p}$. Every limiting curvature is therefore positive.

Along a subsequence take limits $w,b,\beta$ of the three parameters. The power series tail from degree three is $O(\sqrt p)$ on each fixed complex disk. Locally uniformly, with all fixed derivatives,
$$
 F_p(z/\sqrt p)\longrightarrow e^{-w+bz-\beta z^2/2}
 =A_0\exp[-(\sqrt\beta z-b/\sqrt\beta)^2/2],\qquad
 A_0=e^{-w+b^2/(2\beta)}\le1. \tag{2}
$$
The amplitude bound follows on the real axis.

## Why the curvature is universal

Let $\mathcal K$ be the $L^2(\mathbb R)$ closure of all $|G_s(y/s)|^{s/2}$ for $0<s<1$, $G_s\in E_1^s$, $G_s(0)=1$. Here $G_s$ need not be extremal. The infimum of the squared norms is $I_*$. In fact $\langle u,v\rangle\ge I_*$ for all $u,v\in\mathcal K$.

For two generating functions at $s,t$, choose $M=\lceil s/(2a)\rceil$, $N=\lceil t/(2a)\rceil$ as $a\downarrow0$. The trial $G_s(x/(2M))^M G_t(x/(2N))^N$ has type at most one, value one at zero and finite $a$th power integral by Cauchy-Schwarz and boundedness. With $y=ax$ we get
$$
 I_*\le aJ(a)\le
 \int |G_s(y/(2aM))|^{aM}|G_t(y/(2aN))|^{aN}\,dy.
$$
The factors tend to $u,v$ in $L^2$. At fixed scale this follows by dominated convergence using boundedness and integrability of the respective powers $s,t$. The varying scales follow by strong continuity of dilation. Passing to limits and then to the closure proves the inner product bound. Now
$$
 \|u-v\|_2^2\le\|u\|_2^2+\|v\|_2^2-2I_*
$$
makes every minimizing sequence Cauchy with a common limit $U_*$.

For the derivative extremizers above,
$$
 I_*\le p\|F_p\|_p^p\le p(e\,r!\,22^r p^{-r/2})^p J(p)\longrightarrow I_*.
$$
The lower bound uses the real maximum of modulus one. Boundedness of $w_p$ shows that $|F_p(y/p)/F_p(0)|^{p/2}$ is a minimizing sequence in $\mathcal K$. Its $L^2$ limit is $U_*$. On a fixed neighborhood of zero the $W_p$ form a normal family by the coefficient estimate. On the real part of that neighborhood $\exp(W_p(y)/2)$ equals this nonnegative sequence. Every subsequential holomorphic limit consequently has the same real values $2\log U_*$ there, using the positive continuous representative provided by one limit. By the identity theorem the analytic limit is unique. In particular
$$
 \beta=-2(\log U_*)''(0)>0
$$
is independent of subsequence, choice of extremizer and fixed order. The argument so far is independent of any conformal formula. For an explicit value, apply the continuous profile and stability theorem in [PC-ESP-01-A229](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A229/paper.md). Dilation from type one to type $1/p$ sends $G_p$ to $G_p(\,\cdot\,/p)$ and its power integral to $pJ(p)$. Thus the square-root stability estimate there gives $U_*=\sqrt w$ in $L^2$ and hence near zero for the continuous representatives. In that article's notation $\beta=-(\log w)''(0)=(c^2+d)/(6c^2)$, approximately $0.22473477946$.

## The sharp limiting ratio and the finite-order obstruction

The inequality $L_r(p)/L_0(p)\le|F_p^{(r)}(0)|$ and (2) bound the upper limit after division by $p^{r/2}$ by the claimed Gaussian maximum. For point extremizers with $F_p(0)=1$ we have $w_p=b_p=0$, so (2) converges to the centered Gaussian with the same curvature. Evaluate its approximating derivatives at a point of maximum modulus of the limiting derivative, using translation to test the original ratio. This gives the reverse bound. Equality of the limits forces $A_0=1$ and the limiting $r$th derivative in (2) to attain maximum modulus at zero.

For odd $r\ge3$ put $g(y)=\operatorname{He}_r(y)e^{-y^2/2}$. Then
$$
 g'=-\operatorname{He}_{r+1}e^{-y^2/2},\quad
 g''+yg'+(r+1)g=0,\quad
 ((g')^2+(r+1)g^2)'=-2y(g')^2.
$$
Thus the first positive critical point $y_0$ is the unique positive maximum of $|g|$. The zeros of the even Hermite polynomial of degree $r+1$ are simple and real by Gaussian orthogonality. Its positive zeros $s_i$ satisfy $2\sum_i s_i^{-2}=r+1$ by the product and differential equation at zero. Thus $0<y_0\le1$. The scaled argument at zero in (2) is $y=\pm y_0$. The Hermite recurrence yields
$$
 \frac{\operatorname{He}_{r-1}(y)}{\operatorname{He}_r(y)}=y/r\ne0,\qquad
 \frac{\operatorname{He}_{r-2}(y)}{\operatorname{He}_r(y)}
 =\frac{y^2/r-1}{r-1}<0.
$$
Derivative convergence gives the three asserted signs by contradiction along any sequence of violations.

For fixed $r$, all lower derivatives of the same parity have the expected alternating signs for sufficiently small $p$. For odd $r$ the least positive zero of $\operatorname{He}_{r+1}$ precedes each least positive zero of the lower even Hermite polynomials. Indeed $\operatorname{He}_{2j}(\sqrt u)$ are orthogonal on the positive half-line with weight $u^{-1/2}e^{-u/2}$, so successive zeros interlace. Ordinary Hermite interlacing puts the first positive zeros of lower odd polynomials beyond $y_0$ as well, when they exist. Their signs at $y_0$ are those at $0+$, and parity handles the other side. For even $r$ the decreasing energy makes zero the unique maximum in modulus and the lower even signs follow immediately. This uses only finitely many orders at a time.

## A separate check at order one

Suppose an odd extremizer has $F'(0)=\|F'\|_\infty=1$. Set $f=F/x$, even with $f(0)=1$, $|f|\le1$, and $I=\int|F|^p$. The trial above gives $I\le C/p$. Cauchy's estimate gives $\|F\|_\infty\ge1/e$ and hence $I\ge c/p$. Write $f=\prod_j(1-x^2/a_j^2)$ and $S=\sum_j a_j^{-2}$. The logarithmic integral estimate now gives $I\ge2R\exp[p(\log R-1-2R^2S)]$. Taking $R=2C/p$ gives $S\ge c'p$ for small $p$.

The perturbation $G_y=(x-y)f(x)$ satisfies $G_y'(y/3)=1+Sy^2/3+O(y^4)$. For fixed $p$,
$$
 \log\frac{\|G_y\|_p}{\|F\|_p}
 =\frac{(1-p)y^2}{2I}\int |x|^{p-2}(1-|f(x)|^p)\,dx+o(y^2).
$$
Indeed average $|x-y|^p-|x|^p$ over the two signs of $y$. Its integral on the line is zero by first integrating over symmetric intervals and sending their radii to infinity. Thus the multiplier may be replaced by $|f|^p-1$. The region $|x|\le2|y|$ contributes $O_p(|y|^{3+p})$. Elsewhere division by $y^2$ leaves a bound by a constant times the integrable displayed integrand, giving the expansion.

The logarithmic Poisson inequality for bounded $e^{iz}f(z)$ in the upper half-plane, with $|f(ib)|\ge1$, gives $\int(-\log|f(x)|)/(x^2+b^2)\,dx\le\pi$. Let $b\downarrow0$. On $|x|\le1/p$ use $1-|f|^p\le-p\log|f|$ and $|x|^p\le p^{-p}$, obtaining $O(p)$ for the integral in the expansion. The remaining tail is also $O(p)$ by direct integration. The quadratic norm cost is $O(p^2)$ while the gain is at least $c'p/3$. For small fixed $p$ and then small nonzero $y$, extremality fails.

Run **python taylor-test.py** for the rational constant checks. They do not determine an explicit threshold for the obstruction at three consecutive orders. That statement uses convergence at fixed $r$.
