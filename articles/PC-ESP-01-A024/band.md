# A loss in the Hardy bound imposed by the frequency interval

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · Question 007 · First edition

[Integral bounds](height.md) · [Arithmetic](band.py) · [Output](band.txt)

## Proposition

For nonzero entire functions of type at most $\pi$ in $L^p(\mathbb R)$ write
$$
 K_p(y)=\sup_f \frac{|f(iy)|^p}{S(\pi py)\int_{\mathbb R}|f|^p},\qquad
 S(v)=\frac{\sinh v}{v},\quad S(0)=1,\quad
 \mathcal C_p=K_p(0),\quad M_p=\frac1{\mathcal C_p}.
$$
Assuming [Ortega-Cerdà, Radchenko and Seip, Theorem 1.2](https://arxiv.org/pdf/2612.21879#page=2), we obtain
$$
 K_p(y)<\mathcal C_p
 \quad\text{if}\quad 1.06\le p\le1.963,\quad y\ge 2/5 .
$$
Here $y$ is the original imaginary coordinate. This is a restricted result on [Conjecture 9.3](https://arxiv.org/pdf/2210.13922#page=57). No priority claim is intended. The loss estimate below is independent of the real-axis theorem.

## 1. A dual test beyond the upper frequency endpoint

Let $1<p<2$, $q=p/(p-1)$, $d=2/p-1$ and $t=2\pi y>0$. If $f(iy)\ne0$, put
$$
 g(z)=e^{i\pi(z-iy)}f(z)/f(iy),\qquad
 g_0(z)=\left(\frac{2}{1-iz/y}\right)^{1+d},
 \qquad h(z)=\left(\frac{2}{1-iz/y}\right)^{1-d}.
$$
Use the branches positive on the positive imaginary axis. Both $g$ and $g_0$ equal one at $iy$. On the real axis $|g_0|^p=|h|^q=4/(1+(x/y)^2)$, of integral $4\pi y$.

The upper half-plane Hardy embedding for $e^{i\pi z}f(z)$, also used in [the half-plane point bound](https://arxiv.org/pdf/2210.13922#page=57), gives $g\in H^p$. Its reflected version gives $e^{-2\pi iz}g(z)\in H^p$ in the lower half-plane. The analytic reflection $\overline{h(\bar z)}$ belongs to $H^q$ there by direct integration. Thus
$$
 \int_{\mathbb R}e^{-2\pi ix}g(x)\overline{h(x)}\,dx=0.
$$
Indeed their product belongs to lower $H^1$. Under the conformal map from the disk to the lower half-plane, multiply the product by the derivative of the map. This is a disk $H^1$ function. Its integral against the complex line element on the unit circle vanishes by radial approximation, giving the claimed identity after changing variables.

We evaluate the same functional on $g_0$. With $u=x/y$ the resulting normalized integral is
$$
 \frac1{4\pi y}\int_{\mathbb R}e^{-2\pi ix}g_0(x)\overline{h(x)}\,dx
 =\frac1\pi\int_{\mathbb R}\frac{e^{-itu}}{(1-iu)^{1+d}(1+iu)^{1-d}}\,du
 =\frac{2e^{-t}}{\Gamma(1+d)\Gamma(1-d)}
 \int_0^\infty (t+r)^d r^{-d}e^{-2r}\,dr .
$$
For the last equality insert the gamma integral for $(1+iu)^{-(1-d)}$. The interchange is absolute since $d>0$ and $1-d>0$. Fourier inversion of the density $v^d e^{-v}/\Gamma(1+d)$ on the positive ray gives the inner transform at $t+r>0$. Replacing $(t+r)^d$ by $t^d$ bounds the expression below by $e^{-t}(2t)^d/\Gamma(1+d)$. Subtract the zero functional and use Hölder to obtain
$$
 (4\pi y)^{-1/p}\|g-g_0\|_p\ge e^{-t}(2t)^d/\Gamma(1+d).
$$

## 2. From distance to evaluation

The probability measure $d\mu=|g_0(x)|^p dx/(4\pi y)$ is harmonic measure at $iy$. The variable $X=g/g_0$ has mean one for this measure. In fact, under $z=iy(1+\zeta)/(1-\zeta)$ it becomes $g(z)(1-\zeta)^{-2/p}$, the normalized $H^p$ pullback with value one at the center.

We use the scalar case of [Ricard and Xu, Theorem 1](https://arxiv.org/pdf/1405.0431#page=2), a form of the Ball–Carlen–Lieb inequality,
$$
 \|X\|_{L^p(\mu)}^2\ge 1+(p-1)\|X-1\|_{L^p(\mu)}^2.
$$
Here is a direct verification. First take a simple complex variable $Z$ of mean zero and write $U=1+sZ$ for real $s$. Away from its finitely many possible zero parameters, twice differentiating $\|U\|_p^2$ and dropping a nonnegative term gives a lower bound
$$
 2(p-1)\|U\|_p^{2-p}\int |U|^{p-2}|Z|^2\,d\mu
 \ge 2(p-1)\|Z\|_p^2.
$$
Indeed the second derivative of $|U|^p$ is bounded below by $p(p-1)|U|^{p-2}|Z|^2$, including for complex directions. The last inequality follows by Hölder with indices $2/p$ and $2/(2-p)$ on the two factors of $|Z|^p$. The first derivative is continuous at every exceptional parameter since $p>1$ and the norm stays at least one by the mean. Integrating twice from zero to one uses the vanishing first derivative at zero. Approximate $X-1$ in $L^p$ by simple variables with their means subtracted.

For any $0<b\le 1/\Gamma(1+d)$ this gives
$$
 R=(p-1)b^2 e^{-2t}(2t)^{4/p-2},\qquad
 K_p(y)\le \frac{p}{2B_b(p,t)},\qquad
 B_b(p,t)=(1-e^{-pt})(1+R)^{p/2}.
$$
Indeed the normalized squared norm of $g$ is at least $1+R$. Undo the twist using $\int |g|^p=e^{pt/2}\int |f|^p/|f(iy)|^p$, then divide by $S(pt/2)$. A function with $f(iy)=0$ satisfies the same upper bound trivially.

## 3. Reduction to the lower left corner

On a closed exponent row $[l,h_1]$ in the table use the fixed number
$$
 b=1+\min\{(2-h_1)/10,(l-1)/5\}.
$$
Log convexity of the gamma integral between $1,3/2,2$ gives $\Gamma(1+d)\le(\pi/4)^{\min(d,1-d)}$. Since $\log(4/\pi)>1/5$, $d\ge(2-h_1)/2$ and $1-d\ge l-1$, this choice is admissible. For the logarithmic inequality one may use $\pi<22/7$ and $e^{1/5}<5/4$ by the geometric series.

For $t\ge1/2$ we have $R<e^{-pt}$. Indeed $\log(p-1)\le-(2-p)$ and $2\log b\le(2-p)/5$. Thus
$$
 \log R+pt\le (2-p)\bigl[-4/5-t+2\log(2t)\bigr]<0 .
$$
The bracket is largest at $t=2$ and $\log 4<7/5$ by the exponential series. At fixed $b$, differentiation now gives
$$
 \partial_t\log B_b \ge \frac p{e^{pt}-1}-\frac{pR}{1+R}>0,
$$
$$
 \partial_p\log B_b =
 \frac{t}{e^{pt}-1}+\frac12\log(1+R)
 +\frac R{1+R}\left(\frac{p}{2(p-1)}-\frac2p\log(2t)\right)>0 .
$$
For the second sign, replace the first term by the smaller $tR/(1+R)$. The combined bracket is then at least $t+1-2\log(2t)>0$. No derivative through a change of row is taken.

## 4. Eleven closed rows

The real-axis theorem makes $pM_p$ increasing. For each right endpoint use an even trial $F$ of type at most $\pi$ with $F(0)=1$ and $D_{h_1}=h_1\int_0^\infty|F|^{h_1}$. It suffices to have
$$
 pM_p/2\le h_1 M_{h_1}/2\le D_{h_1}
 <B_b(l,4\pi/5)\le B_b(p,2\pi y).
$$
Five upper bounds use [the trial and tail proof](height.md) unchanged. For the others use the same $C$ or $T$ family at the actual right endpoint, with the displaced zeros below. The same partial fraction estimate, quadrature error and decreasing envelopes apply. The integer test checks the coefficient sum and the ordering of every displaced zero.

| Lower | Upper | Trial | Cost | Target | Gap |
|---:|---:|---|---:|---:|---:|
| 1.06 | 1.10 | C (1.367, 2.383, 3.398, 4.399, 5.406, 6.414) | 933322919 | 933814889 | 491970 |
| 1.10 | 1.16 | C (1.355, 2.38, 3.39) | 941663722 | 941929257 | 265535 |
| 1.16 | 1.24 | C (1.29, 2.32, 3.34) | 951008519 | 952160384 | 1151865 |
| 1.24 | 1.30 | C from the integral note | 958835471 | 963086136 | 4250665 |
| 1.30 | 1.35 | C (1.23, 2.25, 3.26) | 965865446 | 969741982 | 3876536 |
| 1.35 | 1.40 | C (1.21, 2.23, 3.24) | 972821995 | 974343294 | 1521299 |
| 1.40 | 1.50 | T (1.14, 2.15, 3.16, 4.17) | 977538767 | 978189351 | 650584 |
| 1.50 | 1.60 | T from the integral note | 977950045 | 984565165 | 6615120 |
| 1.60 | 1.80 | T from the integral note | 988752112 | 989277292 | 525180 |
| 1.80 | 1.93 | Interpolated sinc | 995820817 | 995934772 | 113955 |
| 1.93 | 1.963 | Interpolated sinc | 997472399 | 998792862 | 1320463 |

Entries are integer billionths. Upper costs round up, lower targets round down. The lower target uses $t=(4/5)\cdot3.14159$, allowed by the proved monotonicity. The positive exponential series through index 41 and twice its next term enclose both exponentials used in the target because each argument is below six. The code bounds each fractional power below by bisection on the grid of step $10^{-15}$, comparing positive integer powers. Thus no library transcendental evaluation determines a sign.

Run **python -B height.py** to check the five input costs against **height.txt**. Run **python -B band.py** with assertions enabled for the remaining integrals and all eleven signs. The output columns are the two endpoints, the upper cost, the lower target and the gap. This argument leaves smaller positive heights open in the intermediate exponent interval.
