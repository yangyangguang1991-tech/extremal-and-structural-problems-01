# Moving the evaluation point in a real projection

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Main article](paper.md) · [Products](stationary.md) · [Green comparison](midpoints.md) · [Certificate](moving-check.py) · [Output](moving-check.txt)

## Claim

For a nonzero entire function of exponential type at most $\pi$ with integrable real power $|F|^p$, let $K_p(y)$ denote the supremum of its power at $iy$ divided by its real power integral and by $S(\pi p y)$, where $S(v)=\sinh(v)/v$ and $S(0)=1$. Write $\mathcal C_p=K_p(0)$. Under the profile results of A023 we propose
$$
 K_p(y)<\mathcal C_p\qquad (y>0,\quad 7/10\le p\le41/50).
$$
This extends the comparison in the midpoint argument. It concerns [Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). The [announcement on page 4](https://arxiv.org/pdf/2612.21879#page=4) does not identify all the exponents already obtained there. No priority is claimed.

Use the scaled coordinate $Y=\pi p y$, type $1/p$, real minimum $J=\pi p/\mathcal C_p$ and profile integral $J_*=2\pi/c_0$ of A023. Two refinements are needed. The trial estimate retains the error from missing cells. The projection estimate selects a real point separately for each direction.

## 1. A split of the exterior measure

Write $X(q)$ for the inverse phase in A023. Its derivative is completely monotone by the chain rule in the midpoint argument. Since $X'\downarrow\pi$ and $X(q)=\pi(1+q)+o(1)$, the function $\delta(q)=1+q-X(q)/\pi$ is nonnegative and completely monotone. Thus the exterior density has the decomposition
$$
 \kappa(q)=\frac2{\pi^2}\left(\frac{X'(q)}{X(q)}\right)^2
           =\frac2{\pi^2(1+q)^2}+\eta(q).
$$
Indeed $X'/X-1/(1+q)=\pi\delta/((1+q)X)-\pi\delta'/X$ is completely monotone. Here $1/X$ is completely monotone by the same composition rule as $1/X^2$. Multiply by $X'/X+1/(1+q)$ to obtain complete monotonicity of $\eta$. Use the explicit summand only on the first cell $0<q<p$. On all other cells use the full density.

For $z=q/p\in(0,1)$ the omitted negative cells of the integer lattice in the midpoint proof contribute a positive discrepancy. The cell centered at $-j-1/2$ contributes at least $1/(24(z+j+1/2)^2)$ before multiplication by $p$. In fact the paired logarithmic difference at distance $w$ from the midpoint is $-\log(1-w^2/(z+j+1/2)^2)$, to be integrated from zero to $1/2$. For $p\in[l,P]$ the loss in the upper bound for $D$ is at least
$$
 d_0(z)=\frac l{24}\left(\frac1{(z+1/2)^2}+\frac1{(z+3/2)^2}+\frac1{z+5/2}\right).
$$
For the last term compare the sum from $j=2$ with its integral. On the explicit portion of the first cell use $e^{-d_0}\le1/(1+d_0)$. The remaining cells and the residual part of the first cell may use the original majorant $g_p(u)=(2\cos(\pi u/2))^p(1-\cos(\pi p u/2))$, with $u=2\,\mathrm{dist}(q/p,\mathbb Z)$.

Each folded residual density is convex and decreasing. Its normalized integral against $g_p$ is at most
$$
 H_p=\max\left\{\int_0^1g_p,\ \sup_{0<v\le1}\frac2{v^2}\int_0^v(v-u)g_p(u)\,du\right\}.
$$
To see this, a decreasing convex function is the sum of its value at one, a nonnegative multiple of $1-u$ and a positive mixture of $(v-u)_+$. Integrate the second derivative measure twice on compact subintervals and then use Tonelli. This argument also allows an unbounded density at zero.

By the first moment and Fatou argument of A023,
$$
\begin{aligned}
 J/J_*-1\ \le{}&\left(.269-\frac{2l}{\pi^2(1+l)}\right)H_p\\
 &+\int_0^1g_p(u)\sum_{z=u/2,\,1-u/2}
       \frac{P}{\pi^2(1+Pz)^2(1+d_0(z))}\,du .
\end{aligned}
$$
Indeed the explicit mass is $2p/(\pi^2(1+p))$ and $p/(1+pz)^2$ is increasing here. Use the following upper bounds $\Delta$ for $\log(J/J_*)$.

| $l$ | $P$ | $\Delta$ |
|---:|---:|---:|
| .70 | .76 | .0446 |
| .76 | .80 | .0479 |
| .80 | .81 | .0481 |
| .81 | .82 | .0491 |

The directed computation uses 1,800 equal cells and the cosine and rational power enclosures of the midpoint argument. For a step majorant the numerator of the triangular average increases with $v$. Use its value at the right endpoint and the squared left endpoint below. Up to $v=1/3$ the largest step there suffices. On the explicit part use the smallest $z$ for the density and the greatest $z$ for the discrepancy. The cubic upper bound for the logarithm finishes the comparison.

## 2. Bounds at a positive maximum

If the assertion fails, the two-coefficient argument of the midpoint estimate applies since $e^\Delta<1.051$. It yields a positive stationary height $Y<.75$ and a maximizer $F$ of integral $J$. Use $u=p\log|F|$, $\ell=\coth Y-1/Y$, $k=u_t(0)$ with $t$ the vertical coordinate, and $d=k/Y$. The zero exclusion below precedes the use of $k$. Normalize $F(0)>0$.

Use the midpoint proof, equations (1) through (4), on a height cell $L\le Y\le H$. In its real-radius estimate the product of the two profile lower bounds retains the term $.174\cdot.420(1-u^2)^2$ inside the factor $u^3$, with $u$ here the radial variable only. Consequently replace the parenthesis in (2) of that proof by
$$
 v/2+\log(1+\sqrt v)+.594 v^2/4-.073(v^2/4-v^3/6).
$$
This uses the integral of $u^3(1-u^2)$ from zero to $\sqrt v$. The subtraction is made before clipping the resulting lower bound to zero.

Let $R$ be an excluded radius, $C_R$ the cost bound, $Q$ the quartic and $K$ the certified lower bound for $d$ from that proof. Set $e=H^2$ and $T=e/R^2$. Either $Q(L)+KLC_R>\Delta$ or
$$
 K\le d\le D_*=\min\left\{\frac l{3l-e},\,\frac{\Delta-Q(L)}{LC_R}\right\}
$$
with the second entry omitted when $L=0$. Indeed $B=kY/p$ satisfies $pB/(1+B)\le Y\ell$ and $p/(3p-e)$ decreases in $p$. The code enlarges the disk only after a strict test. It checks the slope inequality at each accepted value, without assuming that a search found the largest possible value.

Write $w=a_w-ib_w$ for the zeros, $r_w=|w|$, $x_w=Y^2/r_w^2$, $m_w=b_wY/r_w^2$ and $z_w=x_w+2m_w$. The vertical derivative formula of the stationary argument and $m_w\le B$ imply
$$
 p\sum_w r_w^{-2}\le b(d):=(1+T+2de/l)/3-d.
$$
Indeed $p\sum(x_w+m_w)\le(1+T+2B)(Y\ell-pB_0)$, where $B_0=B-\sum m_w\ge0$. Subtract $p(B-B_0)$ and divide by $Y^2$.

## 3. Opposite real points

Set $F=F_1+iF_2$ with both components real on the line, and $\epsilon=J^{-1}\int |F|^{p-2}F_2^2$. Draw $t\ge0$ with probability density proportional to $(1+t^2)^{-2-p/2}$. The exact projection identity of A023 gives
$$
 1-\frac{p\epsilon}{1+p}=
 \mathbb E_t\frac1{2J}\int_{\mathbb R}(|F_1+tF_2|^p+|F_1-tF_2|^p).
$$
For each direction test the first integral at $-x$ and the second at $x$, where
$$
 m=\min(t,2),\quad c=.32,\quad x=cYm,\quad r=2cH/R,\quad A=\frac{2ceD_*}{l(1-r)} .
$$
The checks give $r<1$ and $A<1$. On this interval take the continuous argument of $F$ with value zero at zero. Put $\alpha_+=-\arg F(x)$ and $\alpha_-=\arg F(-x)$. Then
$$
 0\le\alpha_\pm\le A,\qquad
 \sqrt{\alpha_+\alpha_-}\ge\frac{kx}{p(1+r^2/3)},\qquad
 \frac{\alpha_+^2+\alpha_-^2}{2}
 \le\left(\frac{kx}p\right)^2\frac{1+r^2}{(1-r^2)^2}.
$$
Here are the details. The negative argument derivative is $k_0/p+\sum b_w/|z-w|^2$ at a real coordinate $z$, by differentiating the inner quotient in the disk. At $\pm v$ the normalized factors for one nonreal zero are $(1+s^2\mp2s a_w/r_w)^{-1}$ with $s=v/r_w$. Their geometric mean is at least $1/(1+s^2)$. Cauchy-Schwarz for the sum and integral, followed by Jensen for the uniform mean of $v^2$, proves the lower bound. For the upper bounds, the pair is bounded coordinatewise by the chord joining the pairs at $a_w/r_w=\pm1$. The chord weights are independent of $v$. After averaging from zero to $x$ these endpoint pairs are the two permutations of $(1/(1-x/r_w),1/(1+x/r_w))$. The largest coordinate is at most $1/(1-r)$ and the mean square is at most $(1+r^2)/(1-r^2)^2$. Convexity gives the same bounds for mixtures, including the constant contribution. The conclusion also holds when $x=0$.

For the modulus, pair opposite arguments in the canonical product. The exponential terms cancel and $|1-x^2/w^2|\ge1-x^2/r_w^2$. It follows that
$$
 (u(x)+u(-x))/2\ge u(0)-\frac{x^2 b(d)}{2(1-r^2)}.
$$
Both direction factors are positive. For $0\le\alpha\le A$,
$$
 \log(\cos\alpha+t\sin\alpha)
 \ge -\frac{\alpha^2}{2(1-A^2/2)}+\log(1+t\alpha).
$$
The mean of the last logarithms for $\alpha_\pm$ is at least $\log(1+t\sqrt{\alpha_+\alpha_-})$ by the arithmetic-geometric mean inequality.

Put $h(t)=\min(t,5)$ and define
$$
\begin{aligned}
 P_0(d)&=\frac{cd}{1+r^2/3+2cde/l}
 -\frac{c^2}2\left(\frac{b(d)}{1-r^2}
  +\frac{d^2(1+r^2)}{l(1-r^2)^2(1-A^2/2)}\right),\\
 P_1(d)&=\frac{cd}{(1+r^2/3+5ceD_*/l)^2}.
\end{aligned}
$$
The average of the two logarithmic power evaluations is bounded below by
$$
 u(0)+Y^2(m^2P_0(d)+m(h(t)-m)P_1(d)).
$$
Indeed apply $\log(1+v)\ge v/(1+v/2)$ to the lower bound with $t$ replaced by $h(t)$. First set $h(t)=m$ and use $m^2\le4$. Then integrate the derivative of the rational expression with respect to $m h(t)$ from $m^2$ to $m h(t)\le10$. After dividing by $Y^2$ the derivative is at least $P_1(d)$, since the numerator includes a factor $1+r^2/3\ge1$.

The two moment functions $m^2$ and $m(h(t)-m)$ are nondecreasing. The ratio of the density at $p$ to that at one is increasing. Hence both means are bounded below by their values at one, greater than $.422$ and $.0229$ respectively. For these values substitute $z=t/\sqrt{1+t^2}$, giving density $3(1-z^2)/2$. The function $P_0$ is concave and its two endpoint values are checked nonnegative. Apply the real extremal inequality, average the logarithms by concavity, and obtain
$$
 \log(1-p\epsilon/(1+p))\ge u(0)+Y^2(.422P_0(d)+.0229P_1(d)).
$$

## 4. Endpoint test

For $E(B)=(1-e^{-2B/(1+T)})/2$ and $f(B)=-\log(1-pE(B)/(1+p))-pB/2$, the stationary product argument gives $\epsilon\ge E(B)$. Its estimate (3) and the lower bound for $\log S(Y)-Y\ell/2$ now force
$$
 f(dY^2/p)/Y^2+.422P_0(d)+.0229P_1(d)
 \le (T+.021)/12-.0049L^2 .
$$
The left side is concave in $d$ for the actual fixed height and exponent. At each endpoint $d=K,D_*$ replace the first term from below by
$$
 d\left(\frac{u_*}{1+P}-\frac12+\frac{l u_*^2 t_*}{2(1+P)^2}\right),
 \qquad t_*=de/l,\quad u_*=\frac1{1+T+t_*+t_*^2/3}.
$$
This uses the decreasing secant slope of $f$ before applying the rational estimate in the midpoint proof. There is no positivity assumption on that secant slope. Both endpoint tests contradict the displayed inequality.

Run **python -B moving-check.py** in this directory with assertions enabled. The program imports the directed elementary bounds from **green-check.py**. It tests four exponent intervals against 150 height intervals, including the interval adjacent to zero. It uses only $Y>0$ when dividing by $Y^2$. This calculation certifies the stated interval comparisons conditional on the analytic steps and the profile construction. It does not decide the full conjecture.
