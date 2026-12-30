# The curvature at real evaluation and a uniform neighborhood of the real line

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Rational checks](axis.py) · [Output](axis.txt)

## Result

Let $1<p<2$. Write $PW_\pi^p$ for the entire functions of type at most $\pi$ with finite real-line $p$-power integral. Define
$$
 S(t)=\frac{\sinh t}{t},\quad S(0)=1,\quad
 K_p(y)=\frac{1}{S(\pi p y)}\sup_{0\ne F\in PW_\pi^p}\frac{|F(iy)|^p}{\int_{\mathbb R}|F|^p},
 \quad \mathcal C_p=K_p(0),\qquad M=1/\mathcal C_p .
$$
Let $\phi$ be the real even minimizer with $\phi(0)=1$ and $\int|\phi|^p=M$. Set
$$
 H=-\phi''(0),\quad \Lambda=\pi^2/3-H,\qquad
 r(p,b)=\frac{\sqrt{p-1}}{12}\,b^{1+2/(p-1)} .
$$
We obtain the following result on [Brevig, Chirre, Ortega-Cerdà and Seip, Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57), conditional on the conformal mapping results specified below.
$$
 \Lambda>\frac{2-p}{16000},\qquad
 \log\frac{K_p(y)}{\mathcal C_p}=-\frac{p^2\Lambda}{2}y^2+o_p(y^2).
$$
More precisely, whenever $0<b\le\Lambda/100$,
$$
 0<y\le r(p,b)\quad\Longrightarrow\quad
 \log\frac{K_p(y)}{\mathcal C_p}\le -\frac{p^2\Lambda}{4}y^2 .
$$
One can use $b=(2-p)/1600000$. In particular the conclusion holds for $1.06\le p\le1.963$ and $0<y\le10^{-219}$. This explicit common radius is very small. No optimality for the radius or priority is claimed. The height is the original imaginary coordinate.

## 1. The zero comparison needed here

We use [Ortega-Cerdà, Radchenko and Seip](https://arxiv.org/pdf/2612.21879), abbreviated ORS. The weighted comparison in [the related study A245](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A245/paper.md) motivates the direction of composition. The following argument only needs the unweighted maps in ORS and their zero asymptotic. It does not require the spacing or monotonicity conjectures or a claim about a forthcoming paper.

Let $0<\tau_1<\tau_2<\cdots$ be the positive zeros of $\phi$. These are simple, and there are no nonreal zeros. We have $1\le M\le2$. Indeed $|\phi|\le1$ by translation and the real evaluation constant. The Hilbert evaluation inequality gives $\int|\phi|^2\ge1$. The function $(\sin(\pi z/2)/(\pi z/2))^2$ is an admissible trial of integral two and modulus at most one on the line.

Use the [actual map $\Psi$ of ORS, Section 3](https://arxiv.org/pdf/2612.21879#page=11) and the [periodic map $\Upsilon$ of Section 6](https://arxiv.org/pdf/2612.21879#page=16), in their original coordinates. More precisely $\Psi=W_p-\log(M/\pi)$, with $W_p$ normalized in (3.13). Put $Z=\Psi^{-1}$. The identities we use are
$$
 \Psi'=M/G,\qquad e^{\Psi(z)}=\pi z^2\phi(z)^p/G(z),\qquad \Im G>0,
$$
$$
 G(iY)=iYM A(Y),\qquad
 A(Y)=M^{-1}\int_{\mathbb R}\frac{x^2}{x^2+Y^2}|\phi(x)|^p\,dx .
$$
The imaginary axis has image $\Im w=\pi/2$. Indeed $\Psi(iY)$ has derivative $1/(Y A(Y))$ with respect to $Y$, and its real part runs from minus to plus infinity. Since $\Im\Psi'<0$, the first quadrant maps below this line. In $w=u+iv$ coordinates the excluded sets on the lower side have edges
$$
 u=\log\sin\theta,\quad v=-n p\pi-\theta,\quad 0<\theta<\pi,\quad n\ge0,
$$
with the exclusion extending to the left. The other sets are the reflections across $v=\pi/2$. In particular the entire right half-plane belongs to the image. For the periodic domain the same lower edges occur with $n$ ranging over all integers.

Write $Q=\{z:\Re z>0,\ \Im z>0\}$. The imaginary part of $\Upsilon$ on the positive imaginary axis is $(p-1)\pi/2$ and decreases strictly to the right on horizontal lines by [ORS, Lemma 6.1](https://arxiv.org/pdf/2612.21879#page=16). Thus $\Upsilon(Q)$ lies below $\pi/2$ and inside the image of $\Psi$. Set $P=Z\circ\Upsilon$ on $Q$. It takes values in $Q$. The open interval $(n,n+1)$ corresponds to $(\tau_n,\tau_{n+1})$ by the common boundary arcs, with $\tau_0=0$. The arcs have nonzero derivatives in their interiors. Schwarz reflection gives an analytic map across each open interval. At each positive integer its Cayley transform $(P-1)/(P+1)$ has a bounded isolated singularity, hence extends. The extended transform has modulus less than one by the maximum principle. Thus $P$ extends to the right half-plane with positive real part and $P(n)=\tau_n$.

The positive harmonic representation gives
$$
 \Re P(x+iv)=c x+\frac1\pi\int_{\mathbb R}\frac{x}{x^2+(v-s)^2}\,d\nu(s),
 \quad c\ge0,\qquad\int\frac{d\nu(s)}{1+s^2}<\infty .
$$
Divide by $x$ at $v=0$ and let $x$ tend to infinity along the integers. Dominated convergence and [ORS, Theorem 1.4](https://arxiv.org/pdf/2612.21879#page=3) give $c=1$. Hence $\tau_n\ge n$. At each nonzero point of the imaginary axis where $P$ extends analytically the boundary measure has density $\Re P(is)$. Conjugation symmetry gives equal densities at $s$ and $-s$.

## 2. A quantitative gap

Evenness and the real-zero Hadamard product give $H=2\sum_{n\ge1}\tau_n^{-2}$. If $H<2$ the desired gap is immediate. Suppose $H\ge2$. Then $\phi(iY)\ge 1+HY^2/2\ge1+Y^2$ by multiplying positive factors.

Take $1/2\le s\le1$. The periodic cotangent integral in [ORS, equations (6.1) and (6.2)](https://arxiv.org/pdf/2612.21879#page=16) gives
$$
 \Upsilon(is)=u+i(p-1)\pi/2,\quad
 e^u=\frac{\pi(\sinh\pi s)^p}{|H_p(is)|},\qquad
 \pi/4<|H_p(is)|<1.1\pi .
$$
In fact $H_p$ is the periodic Herglotz function in ORS. Its real part vanishes here by symmetry. Its imaginary part is $\pi$ times a Poisson average of $|\sin\pi x|^p$, whose unweighted mean lies between $1/2$ and one. The kernel lies between $\tanh(\pi s)$ and $\coth(\pi s)$. Thus $1/2<u<2\pi$, using $\sinh(\pi/2)>2$ and $4\sinh^2\pi<e^{2\pi}$. In particular $P$ extends through this segment of the axis.

At the same abscissa put $Z(u+i\pi/2)=iY$. We have
$$
 e^u=\frac{\pi Y\phi(iY)^p}{M A(Y)},\qquad 1/10<Y<10.
$$
For $Y\le1/10$ use $A(Y)\ge1-\pi Y/M$ and $|\phi(iY)|\le e^{\pi Y}$ by Bernstein growth. This gives $e^u<1$. For $Y\ge10$ the expression is at least $\pi Y(1+Y^2)/2>e^{2\pi}$. At most half the probability $|\phi|^p dx/M$ is in $[-1/4,1/4]$. Consequently
$$
 \Im Z'(u+i\pi/2)=YA(Y)\ge\frac{Y}{2(1+16Y^2)}>1/400 .
$$
The function $\Im Z'$ is positive harmonic on the image by $Z'=G(Z)/M$. The disk of radius $1/2$ about the above point is inside the image. On its concentric disk of radius $1/4$, Harnack gives a lower bound $1/1200$. Integrate downwards at the same abscissa to ordinate $(p-1)\pi/2$. Indeed $\Re(-iZ')=\Im Z'$. The horizontal component increases at speed $\Im Z'$ and the segment includes a length $(2-p)/4$ inside the smaller disk. Therefore $\Re P(is)>(2-p)/4800$.

Use just $1/2\le |s|\le1$ in the representation at $x=1$. It gives
$$
 \tau_1-1>\frac{2-p}{9600\pi}>\frac{2-p}{32000}.
$$
Writing $a=(2-p)/32000$, we get $\Lambda\ge2(1-\tau_1^{-2})>2a$ because $1-(1+a)^{-2}\ge a$ for $0\le a\le1/2$. Here $2\sum_{n\ge1}1/n^2=\pi^2/3$.

## 3. Two real identities

Write $q=p/(p-1)$ and $B=|\phi|^{p-2}\phi$. Normalized real evaluation and integration by parts give
$$
 \int_{\mathbb R} B h=Mh(0),\qquad
 (p-1)\int_{\mathbb R}|\phi|^{p-2}(\phi')^2=MH.
$$
For $h\in PW_\pi^p$ the first equality follows by varying $\phi$ by $h-h(0)\phi$ and its imaginary multiple. For the second take $h=\phi''$, admissible by Bernstein's inequality. Locally $B$ is absolutely continuous, since $p>1$ and the zeros are simple. Insert smooth cutoffs equal to one on $[-R,R]$, supported on $[-2R,2R]$ and increasing to one with derivatives bounded by a constant over $R$. The error tends to zero by Hölder on $B\phi'$. Monotone convergence applies to the nonnegative energy.

A useful tail inequality follows by dilution of the type. For $R\ge1$, set $\eta=1/(R+1)$ and $k(x)=\sin(\pi x)/(\pi x)$. The trial $\phi((1-\eta)z)k(\eta z)$ gives
$$
 \int_{\mathbb R}(1-|k(x/R)|^p)|\phi(x)|^p\,dx\le\eta M .
$$
Outside $[-R,R]$ the parenthesis is at least $1-1/\pi$. For $0<\delta<1$ take $R=\delta^{-p/2}$. Inside use the constant $\delta^p$, and outside apply the tail inequality. We obtain
$$
 M^{-1}\int_{\mathbb R}\min(|\phi|^p,\delta^p)\le4\delta^{p/2}.
$$

## 4. Clipping the derivative functional

Choose an extremizer $F$ at $iy$ normalized by $\int|F|^p=M$ and $F(iy)>0$. The supremum is attained by local compactness and Fatou, using the real evaluation estimate, Bernstein growth and rescaling if needed. Reflection across the imaginary axis and averaging preserve the value and do not increase the norm. Write $F=U+iV$ with $U,V$ real on the line, $U$ even and $V$ odd. Define
$$
 e=1-U(0),\qquad D^2=M^{-1}\int |F|^{p-2}V^2 .
$$
At a zero the integrand is set to zero. We have
$$
 \|V\|_p/M^{1/p}\le D,\qquad D^2\le2e,\qquad
 \|F-\phi\|_\infty\le2\sqrt{e/(p-1)} .
$$
The first estimate is Hölder with exponents $2/p$ and $2/(2-p)$. The second follows from concavity at $|F|^2$ of the power $p/2$ and $\int |U|^p\ge M|1-e|^p\ge M(1-pe)$. For the last, the smallest Hessian eigenvalue of $|z|^p/p$ at $z\ne0$ is $(p-1)|z|^{p-2}$. Integrating along the segment from $\phi$ to $F$ gives
$$
 Me\ge\frac{p-1}{2}\int (|F|+|\phi|)^{p-2}|F-\phi|^2
 \ge\frac{p-1}{2}\frac{\|F-\phi\|_p^2}{(2M^{1/p})^{2-p}}.
$$
The first derivative is continuous through zero and the possible singularity is integrable. Use the real identities to integrate the linear term, then Hölder and real evaluation to finish.

The reference trial $\phi$ gives $F(iy)\ge\phi(iy)\ge1$. For $0<y\le1/100$ the Taylor bound after the linear term is $6y^2$ by $\|F^{(n)}\|_\infty\le\pi^n$. Since $|V'(0)|\le\pi D$, this yields $e\le\pi y\sqrt{2e}+6y^2$, hence $\sqrt e\le6y$.

Put $\delta=b^{2/(p-1)}$. For $y\le r(p,b)$ we have $\|F-\phi\|_\infty\le b\delta$. Split $B=B_1+B_2$ with $B_2=\operatorname{sgn}(\phi)\min(|\phi|^{p-1},\delta^{p-1})$. Then $B_1$ has compact support since $\phi$ tends to zero at infinity by uniform continuity and integrability. Its derivative is $(p-1)|\phi|^{p-2}\phi'$ on $|\phi|>\delta$ and zero elsewhere almost everywhere. In $MV'(0)=\int BV'$ integrate the first part by parts. On its support $|F|\le(1+b)|\phi|$. Weighted Cauchy–Schwarz and the real energy identity give
$$
 M^{-1}|\int B_1 V'|\le D\sqrt{(p-1)H(1+b)^{2-p}} .
$$
For the second part the tail bound and $\|V'\|_p\le\pi\|V\|_p$ give
$$
 M^{-1}|\int B_2 V'|\le \pi D(4\delta^{p/2})^{1/q}\le2\pi bD.
$$
Consequently $|V'(0)|\le D L$ for $L=\sqrt{(p-1)H}+8b$. The truncation avoids requiring the untruncated derivative $B'$ to belong to $L^q$.

## 5. The upper estimate and the matching second variation

Since $b\le\pi^2/300<1/30$, we have $12y\le b$ and $L^2\le(p-1)H+32b$. The second derivative error at zero is at most $\pi^2 b$ by Bernstein's inequality. The Taylor remainder after the quadratic term is at most $6y^3$. Hence
$$
 \begin{aligned}
 F(iy)&\le1-e+yDL+\tfrac12 y^2(H+\pi^2 b)+6y^3\\
 &\le 1+\tfrac12 y^2(pH+43b).
 \end{aligned}
$$
In the last line maximize $-D^2/2+yDL$ over $D$. We have $\log S(v)\ge v^2/6-v^4/72$ by the positive series and the elementary logarithmic inequality. Therefore
$$
 \log(K_p(y)/\mathcal C_p)\le
 -p^2\Lambda y^2/2+(43p/2)b y^2+22y^4
 \le -p^2\Lambda y^2/4 .
$$
The last step uses $b\le\Lambda/100$, $y\le b/12$ and $\Lambda<4$. To obtain the sharper upper limit after division by $y^2$, first let $y$ decrease to zero for each fixed $b$, then let $b$ decrease to zero.

For the reverse limit take $f_y=\phi+i(p-1)y\phi'$. Its value at $iy$ is $1+(p-1/2)Hy^2+O_p(y^4)$. Concavity of the power $p/2$ at $\phi^2$ gives an integrable majorant for the normalized change of the power on the real axis, namely $p(p-1)^2|\phi|^{p-2}(\phi')^2/2$. Thus
$$
 M^{-1}\int|f_y|^p=1+p(p-1)Hy^2/2+o_p(y^2).
$$
Inserting this trial gives the matching coefficient $-p^2\Lambda/2$.

## 6. Uniform radius and limitations

For $1.06\le p\le1.10$ take $b=(2-p)/1600000>5\cdot10^{-7}$. Then $1+2/(p-1)\le103/3$ and $\sqrt{p-1}/12>1/50$. For $1.10\le p\le1.963$ the respective bounds are $b>10^{-8}$, exponent at most 21 and the same prefactor. These give the asserted common radius. The [integer check](axis.py) tests the scalar constants. It assumes the analytical estimates, including the cited conformal facts. It cannot test the limiting argument, and this note alone does not control all larger positive heights.
