# A quantitative curvature gap for Paley-Wiener point evaluation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · ESP-01 · PC-ESP-01-A024

**Abstract.** For $1<p<2$ let $\phi$ minimize the real $L^p$ integral among entire functions of type at most $\pi$ with $\phi(0)=1$. We obtain $\pi^2/3+\phi''(0)>(2-p)/160$ from a half-plane comparison of two conformal maps. This gives an explicit negative quadratic bound for the normalized evaluation constant near the real axis. The argument applies the conformal mapping and zero asymptotic results of Ortega-Cerdà, Radchenko and Seip. The assertion concerns a neighborhood of zero.

## 1. The two maps

Write $M=\int_{\mathbb R}|\phi|^p$, $H=-\phi''(0)$, $\Lambda=\pi^2/3-H$ and $\epsilon=2-p$. The extremizer is real and even by uniqueness. Real translation gives $|\phi|\le1$. Hence $M\ge\int|\phi|^2\ge1$ by the Hilbert evaluation formula. The trial $(\sin(\pi z/2)/(\pi z/2))^2$ gives $M\le2$.

We use [Ortega-Cerdà, Radchenko and Seip, Sections 3, 4 and 6](https://arxiv.org/pdf/2612.21879#page=10). Write their normalized maps as $\Psi=W_p-\log(M/\pi)$ and $\Upsilon$, and put $Z=\Psi^{-1}$. The equations are
$$
 \Psi'=M/G_p,\qquad e^{\Psi(z)}=\pi z^2\phi(z)^p/G_p(z),\qquad e^{\Upsilon(z)}=\pi\sin^p(\pi z)/H_p(z).
$$
Both $G_p$ and $H_p$ have positive imaginary part in the upper half-plane. The positive imaginary axis maps under $\Psi$ to the line of ordinate $\pi/2$, and the first quadrant maps onto the part of its image below that line. Indeed $\Im \Psi^\prime<0$ and at fixed positive height the ordinate strictly decreases as the real coordinate increases. All excluded regions there extend to the left of arcs $u=\log\sin\theta$, $v=-np\pi-\theta$, for $n\ge0$ and $0<\theta<\pi$. In particular $\Re w>0$ is contained in the full image.

For $\Upsilon$ the exclusions have the same arcs for all integral $n$. With logarithms continued from the positive side of zero, its ordinate on the positive imaginary axis is $(p-1)\pi/2$, and decreases along each horizontal ray to the right by (6.1) and (6.2) of the cited paper. Hence only the lower part of the image is needed to define $P=Z\circ\Upsilon$ on the first quadrant, with values in that quadrant. No inclusion of the entire periodic domain is needed.

Let $\tau_n$ be the positive zeros of $\phi$ in increasing order and set $\tau_0=0$. The common boundary arcs map $(n,n+1)$ to $(\tau_n,\tau_{n+1})$, for $n\ge0$, with nonzero interior derivatives. Schwarz reflection across these intervals extends $P$ to the right half-plane away from positive integers. The bounded transform $(P-1)/(P+1)$ extends at the remaining points by removability and stays strictly in the unit disk by the maximum principle. The adjacent real limits give $P(n)=\tau_n$.

The positive harmonic representation on the right half-plane now gives
$$
 \Re P(x+iv)=c x+\frac1\pi\int_{\mathbb R}\frac{x}{x^2+(v-s)^2}\,d\nu(s).
$$
Here $\nu$ is positive and integrates $(1+s^2)^{-1}$. Dividing by $x$ and tending to infinity at positive integers gives $c=1$ by dominated convergence and [Theorem 1.4](https://arxiv.org/pdf/2612.21879#page=3). In particular $\tau_n\ge n$.

## 2. An explicit lower bound for the boundary density

The extremizer has only simple real zeros. Pairing opposite zeros in the Hadamard product gives $H=2\sum_{n\ge1}\tau_n^{-2}$, with the exponential factor constant by evenness. It suffices to consider $H\ge2$, as otherwise the claimed bound is immediate. Then $\phi(iY)\ge1+Y^2$ for $Y>0$.

Fix $1/2\le s\le1$. Write $\Upsilon(is)=u+i(p-1)\pi/2$. In the periodic cotangent representation of $H_p(is)$ its real part vanishes by symmetry, and the Poisson kernel lies between $\tanh(\pi s)$ and $\coth(\pi s)$. The mean of $|\sin\pi x|^p$ over a period lies between $1/2$ and one. Thus $\pi/4<|H_p(is)|<1.1\pi$. It follows that
$$
 e^{1/2}<2/1.1<e^u=\pi(\sinh\pi s)^p/|H_p(is)|<4\cdot12^p.
$$
In particular $P$ extends through these imaginary points. At $w=u+i\pi/2$ write $Z(w)=iY$. From the integral defining $G_p$ and evenness,
$$
 G_p(iY)=iYMA(Y),\quad A(Y)=M^{-1}\int_{\mathbb R}\frac{x^2|\phi(x)|^p}{x^2+Y^2}\,dx,\quad
 e^u=\frac{\pi Y\phi(iY)^p}{M A(Y)} .
$$
We have $1/10<Y<4$. At $Y\le1/10$, use $MA(Y)\ge M-\pi Y$ and $\phi(iY)\le e^{\pi Y}$ to get $e^u<1$. At $Y\ge4$ the expression is at least $2\pi\,17^p>4\cdot12^p$.

The probability density $|\phi|^p/M$ is at most one. The integral against the even function $x^2/(x^2+Y^2)$ is therefore minimized among such densities by the indicator of $[-1/2,1/2]$. Indeed subtract the value at $1/2$ from the integrand and compare signs on both sides of this interval. Thus the positive harmonic function $h=\Im Z'$ satisfies
$$
 h(w)=Y A(Y)\ge 2Y\int_0^{1/2}\frac{x^2}{1/4+Y^2}\,dx
 =\frac{Y}{3(1+4Y^2)}\ge\frac4{195}.
$$
The last minimum is obtained by comparing the two endpoints, since the only interior critical point is a maximum.

For $t\ge0$ apply the disk Harnack inequality to $h$ on the right half-plane after sending $w$ to zero. The image modulus of $w-it$ is $t/\sqrt{4u^2+t^2}$. Since $2u>1$ this yields
$$
 h(w-it)\ge h(w)\big(\sqrt{1+t^2}-t\big)^2 .
$$
The rightmost factor is decreasing and positive. Its integral from zero to $3/2$ is $(53-13\sqrt{13})/12>1/2$, since $47^2>13^3$. Integrating downwards by $\epsilon\pi/2$, using $0<\epsilon<1$ and $\Re(-iZ')=h$, gives $\Re P(is)>2\epsilon/195$. In fact the integral over $[0,3\epsilon/2]$ is at least $\epsilon$ times the integral over $[0,3/2]$ by dilation and monotonicity.

## 3. From the first zero to the local comparison

Analytic continuation across the segment and the Poisson approximate identity show that the representing measure has density $\Re P(is)$ on the segment just examined and the same density on its reflection. Evaluating at one and retaining those two half-unit segments gives
$$
 \tau_1-1>\frac{\epsilon}{195\pi}=a,\qquad
 \Lambda\ge2(1-\tau_1^{-2})>\frac{2a(2+a)}{(1+a)^2}>\frac{\epsilon}{160}.
$$
Indeed $a<1/500$ and $4\cdot160>195(22/7)(501/500)^2$.

Put $K_p(y)=\sup |F(iy)|^p/(S(\pi p y)\int |F|^p)$ over nonzero functions of the same class, where $S(t)=\sinh(t)/t$ and $S(0)=1$. Set $b=\epsilon/16000$, $\delta=b^{2/(p-1)}$. We claim that
$$
 0<y\le b\delta\sqrt{p-1}/12\quad\Longrightarrow\quad
 \log(K_p(y)/K_p(0))\le -p^2\epsilon y^2/640 .
$$
Choose an extremizer $F$ with integral $M$ and positive value at $iy$. Normal families and Fatou give existence, since translations and Bernstein growth bound the family locally, and rescaling excludes loss of mass. Averaging with $\overline{F(-\bar z)}$ preserves the value and contracts the norm. Write $F=U+iV$ with $U$ real and even on the line and $V$ real and odd there. Set $e=1-U(0)$ and $D^2=M^{-1}\int |F|^{p-2}V^2$, using zero at zeros. Hölder gives $\|V\|_p\le M^{1/p}D$. Concavity at $|F|^2$ gives $\int|U|^p\le M-pMD^2/2$ while evaluation gives the lower bound $M(1-pe)$. Thus $D^2\le2e$. Since $F(iy)\ge\phi(iy)\ge1$, Bernstein's inequalities and the exponential series imply $e\le\pi yD+6y^2$ for $y\le1/100$, hence $\sqrt e\le6y$.

For $B=|\phi|^{p-2}\phi$ the evaluation identity $\int Bf=M f(0)$ follows by first variation. The Hessian of $|z|^p/p$ has least eigenvalue $(p-1)|z|^{p-2}$. Integration along the segment and Hölder yield
$$
 Me\ge\frac{p-1}{2}\int (|F|+|\phi|)^{p-2}|F-\phi|^2
 \ge\frac{(p-1)\|F-\phi\|_p^2}{2(2M^{1/p})^{2-p}}.
$$
The singularity along a nonconstant segment is integrable as $p>1$. Real evaluation now gives $\|F-\phi\|_\infty\le2\sqrt{e/(p-1)}\le b\delta$.

## 4. The derivative and the remainder

Apply the evaluation identity to $\phi''$ and integrate by parts with smooth cutoffs tending increasingly to one and derivatives bounded by a constant divided by the cutoff radius. Simple zeros make $B$ locally absolutely continuous. The cutoff error vanishes by integrability of $B\phi'$, and monotone convergence gives
$$
 (p-1)\int|\phi|^{p-2}(\phi')^2=MH.
$$
For $R=\delta^{-p/2}$ and $\eta=1/(R+1)$ test the real minimum with $\phi((1-\eta)z)\sin(\pi\eta z)/(\pi\eta z)$. A change of variables gives
$$
 \int\left(1-\left|\frac{\sin(\pi x/R)}{\pi x/R}\right|^p\right)|\phi(x)|^p\,dx\le\eta M.
$$
Outside $[-R,R]$ the parenthesis is at least $1-1/\pi$. Inside use $\delta^p$ as the upper bound for the minimum. The combined coefficient is at most $2/M+(1-1/\pi)^{-1}<4$. This yields $\int\min(|\phi|^p,\delta^p)\le4M\delta^{p/2}$.

Set $B_2=\operatorname{sgn}(\phi)\min(|\phi|^{p-1},\delta^{p-1})$. The difference $B-B_2$ has compact support by uniform continuity and integrability of $\phi$. On the set $|\phi|>\delta$ we have $|F|\le(1+b)|\phi|$. Integration by parts and weighted Cauchy-Schwarz give
$$
 \left|\int(B-B_2)V'\right|\le MD\sqrt{(p-1)H(1+b)^{2-p}}.
$$
Here the two factors come from $|F|^{p-2}V^2$ and $(p-1)^2|\phi|^{2p-4}(\phi')^2|F|^{2-p}$ on that set. For $q=p/(p-1)$ use the tail estimate and Bernstein's inequality on $V'$ to get $|\int B_2 V'|\le\pi MD(4\delta^{p/2})^{1/q}\le 2\pi bMD$. Hence $|V'(0)|\le DL$ for $L=\sqrt{(p-1)H}+8b$, and $L^2\le(p-1)H+32b$ by $\sqrt H<11/6$ and $b<1/16000$.

Taylor expansion through order two gives
$$
 F(iy)\le1-D^2/2+yDL+(H+\pi^2 b)y^2/2+6y^3
 \le 1+(pH+43b)y^2/2 .
$$
Here the quadratic derivative error uses $\|F-\phi\|_\infty\le b$, and $12y\le b$. Use $\log S(t)\ge t^2/6-t^4/72$ and maximize the quadratic in $D$. The logarithmic comparison follows from
$$
 -p^2\Lambda y^2/2+(43p/2)b y^2+22 y^4\le-p^2\Lambda y^2/4,
$$
since $100b<\Lambda$ and $y\le b/12$. For $1.06\le p\le1.10$, $b\ge 5\cdot10^{-5}$ and $1+2/(p-1)\le103/3$. For $1.10\le p\le1.963$, $b>10^{-6}$ and this power is at most 21. The prefactor $\sqrt{p-1}/12$ exceeds $1/50$ in both ranges, giving a common radius $10^{-150}$.

The local argument refines [the real-axis calculation in A024](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A024/axis.md). The question for arbitrary heights is [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57).
