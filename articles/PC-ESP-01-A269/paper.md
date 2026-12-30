# A boundary area ratio below 1.298 for six-dimensional conformal balls using a sharp centered inequality

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A269

With the sharp centered inequality of Wei, Yan and Ye, we obtain $a<1.053549$ and $r<1.298$ for a conformal unit six-ball under the curvature hypotheses below. A third moment estimate absorbs the loss in the quadratic term into a positive gradient term from weighted quartic inequalities. The conclusion and the refinement $r<1.29788$ are conditional on the cited preprint. A bound of $1.42$ from the classical inequalities is proved separately in [companion note PC-ESP-01-A268](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A268/paper.md).

## Assumptions

Let $B$ be the closed unit ball in dimension $m=n+1\ge4$ with smooth metric $g=e^{2u}\delta$. Write $S^n=\partial B$, $A_0=|S^n|$, $d\sigma=dS/A_0$, $f=u|_{S^n}$, $h=e^f$, $r=|\partial B|_g/A_0=\int h^n\,d\sigma$, $a=r^{1/n}$. We assume $\operatorname{Ric}_g\ge0$ and $\kappa=H_g/n\ge1$, with $H_g$ the sum of outward principal curvatures. The boundary is umbilic with principal curvature $\kappa=e^{-f}(1+\partial_\nu u)$ for the Euclidean outward normal $\nu$. Thus this is the conformal ball case of [Wang, Conjecture 2](https://arxiv.org/pdf/1908.03069#page=5), with target $r\le1$.

## The flux at a boundary pole

For $\zeta\in S^n$ put $v=u+\log|x-\zeta|^2$ and $Z_\zeta=\nabla_{S^n}\log|x-\zeta|^2$. The metric $k=|x-\zeta|^{-4}\delta$ is flat by inversion and $g=e^{2v}k$. Its conformal Ricci formula is

$$
 \operatorname{Ric}_g=-(m-2)(\nabla_k^2v-dv\otimes dv)
 -(\Delta_k v+(m-2)|dv|_k^2)k .
$$

Evaluating on $\nabla_k v$ cancels the fourth powers. Multiplication by $|dv|_k^{m-4}$ and the volume density of $k$ gives the Euclidean divergence identity

$$
 -\operatorname{div}(|\nabla v|^{m-2}\nabla v)
 =|\nabla v|^{m-4}\operatorname{Ric}_g(\nabla v,\nabla v).
$$

Indeed both density factors cancel the same total conformal weight. The value at a zero gradient is zero. This is the flat-background identity of [Ma and Qing, equation (1.9)](https://arxiv.org/pdf/1810.10561v2#page=4), expressed here in Euclidean coordinates after inversion.

Excise $|x-\zeta|<\varepsilon$. The inward-facing spherical cut has area $\varepsilon^{m-1}(A_0/2+o(1))$ and flux density $-(2/\varepsilon)^{m-1}+O(\varepsilon^{2-m})$. On the original sphere $\partial_\nu v=\kappa h$ and the tangential gradient is $\nabla_{S^n} f+Z_\zeta$. The remaining boundary density and the volume integrand are $O(|x-\zeta|^{2-m})$, integrable in their respective dimensions. Thus

$$
 \begin{aligned}
 2^{n-1} A_0={}&\int_B|\nabla v|^{n-3}\operatorname{Ric}_g(\nabla v,\nabla v)\,dx\\
 &+\int_{S^n}\kappa h
 (\kappa^2h^2+|\nabla_{S^n} f+Z_\zeta|^2)^{(n-1)/2}dS .
 \end{aligned}
$$

In particular, writing $\nabla$ for the round gradient in boundary integrals,

$$
 E_\zeta(h):=\int h\big(h^2+|\nabla f+Z_\zeta|^2\big)^{(n-1)/2}d\sigma
 \le 2^{n-1}.
$$

## Centering the area measure

We use Hersch's center-of-mass normalization, as in [Laugesen, Corollary 6](https://arxiv.org/pdf/2006.12531#page=11). For $|y|<1$ let

$$
 T_y(x)=\frac{(1+2y\cdot x+|x|^2)y+(1-|y|^2)x}
 {1+2y\cdot x+|y|^2|x|^2}.
$$

Direct substitution and differentiation give $T_y^{-1}=T_{-y}$ and length scale $(1-|y|^2)/(1+2y\cdot x+|y|^2|x|^2)$. These maps preserve the ball. As $y\to z\in S^n$, $T_y(x)\to z$ except at $x=-z$.

The map $y\mapsto r^{-1}\int T_y(x)h(x)^n\,d\sigma(x)$ extends continuously to the identity on the sphere by dominated convergence. By the no-retraction theorem it has a zero. Pull back by the inverse of the corresponding $T_y$ to obtain $\int xh^n\,d\sigma=0$. This changes neither area nor geometric assumptions.

## Plane coordinates and sharp moments

Project from $\zeta$ and write $b(y)=2/(1+|y|^2)$ for the spherical length factor on $\mathbb R^n$. In these coordinates $|x-\zeta|^2=2b(y)$. Set $w^{-1}=b(y)h(x(y))$. Then $w^{-n}dy=h^n dS$ and $|\nabla_y w|=h^{-1}|\nabla f+Z_\zeta|$. Thus with $s=|\nabla_y w|$ and $d\mu=w^{-n}dy/(rA_0)$,

$$
 E_\zeta(h)=a^n\mathbb E_\mu(1+s^2)^{(n-1)/2}.
$$

For $1<p<n$, [the sharp Sobolev inequality of Talenti](https://math.jhu.edu/~js/Math646/talenti.sobolev.pdf#page=1) gives

$$
 \begin{aligned}
 \mathbb E_\mu s^p&\ge C_{n,p}a^{-p},\\
 C_{n,p}&=\frac{np^p}{(n-p)(p-1)^{p-1}}
 \left[\frac{\Gamma(n/p)\Gamma(1+n-n/p)}
 {n\,2^{n-1}\Gamma(n/2)^2}\right]^{p/n}.
 \end{aligned}
$$

Indeed $w^{-(n-p)/p}$ has critical power integral $rA_0$ and gradient power integral $((n-p)/p)^p\int w^{-n}s^p$. For the constant use the equality profile with $w=1+|y|^{p/(p-1)}$. Radial substitution $t=|y|^{p/(p-1)}$ gives mass $|S^{n-1}|(p-1)B(n-n/p,n/p)/p$ and gradient moment $(p/(p-1))^p n(p-1)/(n-p)$. Dividing the mass by $A_0$ and using gamma duplication gives the bracket above. For smooth positive $h$, $w$ grows quadratically and its gradient is $O(|y|)$ at infinity. The cutoff gradient error at radius $R$ is $O(R^{p-n})$ in the power integral. In spherical coordinates the same conclusion is

$$
 \int h^{n-p}|\nabla f+Z_\zeta|^p\,d\sigma\ge C_{n,p}a^{n-p}.
$$

This estimate uses only the boundary data. For the stereographic gradient identity and averaging over poles, see [Frank, Jin, Wang and Xiong, Section 2, equation (5)](https://arxiv.org/pdf/2610.20001#page=4). We apply the transformation below also to boundary factors that depend on the pole.

## The two energies in boundary dimension five

For the rest of the proof $n=5$, $H=h/a$, $M_j=\int H^j d\sigma$, $t=M_1\in(0,1]$. Thus $M_5=1$, $\int xH^5d\sigma=0$, $\nabla f=\nabla\log H$. Use normalized spherical measure throughout. Define

$$
 E_j=\mathbb E_\zeta\int H^{5-j}|\nabla f+Z_\zeta|^j d\sigma
 \quad(j=2,4),\qquad I=\int H|\nabla f|^2d\sigma .
$$

The average flux bound reads

$$
 a^5+2a^3 E_2+a E_4\le16.
$$

Here and below the pole average is uniform on $S^5$. For fixed $H$ the left side increases strictly with $a$. We shall evaluate it at a fixed trial value $a_0$. The sphere Sobolev inequality used below is

$$
 \|v\|_{10/3}^2\le\int v^2d\sigma+\tfrac4{15}\int|\nabla v|^2d\sigma .
$$

It follows from the plane estimate at $p=2$ by taking boundary factor $|v|^{2/3}$ and averaging the pole with $\mathbb E Z_\zeta=0$ and $\mathbb E|Z_\zeta|^2=5/3$. Apply it first to $(v^2+\varepsilon)^{1/2}$ in place of $|v|$ and pass to the limit. Also

$$
 E_2=\tfrac53 M_3+\tfrac49\int|\nabla H^{3/2}|^2d\sigma .
$$

## Bounding the third moment by the first and a gradient

For $X=\sqrt H$, $b=\int X\,d\sigma$ one has $\int X^{10}d\sigma=1$ and $4\int|\nabla X|^2d\sigma=I$. The first positive Laplace eigenvalue is five. Thus

$$
 \int(X-b)^2d\sigma\le I/20,\qquad
 \|X-b\|_{10/3}^2\le7I/60 .
$$

The identity

$$
 X^6-b^6-3b^4(X^2-b^2)=(X-b)^2(X+b)^2(X^2+2b^2)
$$

and Hölder with exponents $5/3,5,5$ give

$$
 M_3\le t^3+S(t) I,\qquad
 S(t)=\tfrac7{60}(1+\sqrt t)^2(1+2t).
$$

Indeed $b^6+3b^4(t-b^2)\le t^3$, $\|X+b\|_{10}\le1+\sqrt t$ and $\|X^2+2b^2\|_5\le1+2t$. This avoids a square root of the gradient energy.

## Moving quartic weights

Set $z=(1+x\cdot\zeta)/2$ and $Z=Z_\zeta$. Then $Z=-\nabla z/(1-z)$, $|Z|^2=z/(1-z)$ and $|\nabla z|^2=z(1-z)$. For fixed $x$ the variable $z$ has the beta distribution with both parameters $5/2$. Conditioned on $z$ the direction of $Z$ is uniform in the unit tangent sphere. For any $v$ in that tangent space and real $s$,

$$
 \mathbb E[|v+sZ|^4\mid z]
 =|v|^4+\tfrac{14}5 |v|^2s^2 z/(1-z)+s^4(z/(1-z))^2 .
$$

The first two moments of $z/(1-z)$ are $5/3$ and $35/3$ by beta integration.

For a list of positive integers $p_0,\ldots,p_d$ define

$$
 P(z)=\sum_{i=0}^d\binom di p_i z^i(1-z)^{d-i},\quad
 G=(1-z)^{-1/3}P^4,\quad Q=\tfrac23 P-4(1-z)P'.
$$

Then $Z+\nabla\log G=(Q/P)Z$. Apply the plane moment bound with exponent four and boundary factor $HG$. It gives

$$
 \int HG|\nabla f+(Q/P)Z|^4d\sigma
 \ge C_{5,4}\left(\int H^5G^5d\sigma\right)^{1/5},
 \quad C_{5,4}=\frac{1280}{27}\left(\frac{77\sqrt2}{1024}\right)^{4/5}.
$$

At distance $\delta_1=|x-\zeta|$ one has $G=O(\delta_1^{-2/3})$ and $|\nabla\log G|=O(\delta_1^{-1})$. The two integrands are $O(\delta_1^{-14/3})$ and $O(\delta_1^{-10/3})$, integrable in dimension five. To justify the application first truncate $G$ from above, smooth the positive Lipschitz truncation with bounded gradients at each fixed height, then use dominated convergence. When the cutoff is active the logarithmic derivative of the cutoff weight is zero, so the same singular bounds suffice.

Since $\int H^5(2z)d\sigma=1$, Hölder bounds the fifth root below by $\int H^5G(2z)^{4/5}d\sigma$. Average over $\zeta$ and divide by $\mathbb E G$. Put

$$
 A=C_{5,4}\frac{\mathbb E[G(2z)^{4/5}]}{\mathbb E G},\quad
 c_j=\frac{\mathbb E[G(Q/P)^{2j}(z/(1-z))^j]}{\mathbb E G}
 \quad(j=1,2).
$$

Subtract the averaged quartic expression from the original $E_4$. The fourth powers of $|\nabla f|$ cancel. By the conditional moment formula the result is

$$
 E_4\ge A+D t+B I,\qquad
 D=\tfrac{35}3-c_2,\qquad B=\tfrac{14}5(\tfrac53-c_1).
$$

This calculation allows either sign of $D$.

## The additional quadratic input

Apply [Wei, Yan and Ye, Theorem 1.1 in version 2](https://arxiv.org/pdf/2610.23069v2#page=2) to $H^{3/2}$. The critical power density is precisely $H^5$, with zero first moment. This gives

$$
 1\le M_3+\tfrac4{15}2^{-2/5}\int|\nabla H^{3/2}|^2d\sigma,
 \qquad E_2\ge\tfrac53(\beta-(\beta-1)M_3),
 \qquad \beta=2^{2/5}.
$$

Since $M_3\le1$ we may use $\beta_0=1.3195079<\beta$ throughout this lower bound.

## Interval proof

Take $a_0=1.053549$, $c=(10/3)a_0^2(\beta_0-1)$. The following integers specify the Bernstein coefficients in increasing index order. Lists $R,S$ have degree five and the other four have degree twenty. Each long list occupies three consecutive lines.

```
R   80809 77628 120343 99456 104444 100000
S   83433 96878 116745 100126 104998 100000
W   61063 66515 62506 103407 10 182693 32618
    10 249568 29461 10 183109 163021 10
    141778 120014 76768 115359 97698 101523 100000
X   61690 68156 62130 105324 10 187314 25323
    2822 270123 10 10 229966 119016 10
    173349 89303 93118 109832 98905 101353 100000
Y   62162 68057 63927 103453 10 198276 10
    34858 252089 10 10 246946 100730 10
    188739 73280 102220 106533 99674 101234 100000
Z   64975 67662 77292 76788 51164 156208 10
    92130 205014 10 10 328469 10 18762
    251011 10 145484 90728 103331 100691 100000
```

On each interval $[l,u]$ except the last, the program checks $B>cS(u)$. The expression

$$
 \frac{a_0^5-16}{a_0}+\frac{10}3a_0^2\beta_0+A+Dv-cv^3
$$

then bounds $(a_0^5+2a_0^3 E_2+a_0 E_4-16)/a_0$ from below at $v=t$ by the third moment estimate. In the last interval replace $v^3$ by one using $M_3\le1$ and check $B>0$. All the resulting functions are concave or affine. The table gives strict lower bounds for the smaller endpoint value.

$$
 \begin{array}{c|c|c}
 [l,u]&\text{list}&\text{lower bound}\\\hline
 {[0,.160]}&W&.00581\\
 {[.160,.188]}&X&.00064\\
 {[.188,.210]}&Y&.00060\\
 {[.210,.260]}&Z&.00556\\
 {[.260,.760]}&R&.0291\\
 {[.760,1]}&S&.1262
 \end{array}
$$

The table proves positivity throughout, including the common endpoints. Therefore $a<a_0$ by monotonicity of the flux polynomial and $r=a^5<1.298$.

## Arithmetic of the certificate

Each named list of integers in the program is in increasing Bernstein index order. They serve only as witnesses, so the floating point search that suggested them is unnecessary for verification. Absorb $(1-z)^{-1/3}$ into the beta measure, changing its parameters to $5/2,13/6$. The coefficient of $3Q$ in Bernstein normalization at index $i$ is $2p_i-12(d-i)(p_{i+1}-p_i)$, with the difference term zero at $i=d$. Ordinary convolution after including the binomial factors computes $P^4$, $P^2(3Q)^2$ and $(3Q)^4$. The factor $(z/(1-z))^j$ shifts the parameters by $(j,-j)$ and the second parameter remains positive. All shifted integrals divided by the base beta integral are rational by recurrence.

For $0<q<1$ use

$$
 z^q\ge z\sum_{j=0}^{96}\frac{(1-q)_j}{j!}(1-z)^j
$$

with the rising factorial. This is a positive truncation of the binomial series, also valid at zero. For beta parameters $a_1,b_1$ the initial integrated term is $a_1/(a_1+b_1)$ and the next-to-current ratio at $j$ is

$$
 \frac{1-q+j}{1+j}\frac{b_1+j}{a_1+b_1+1+j}.
$$

For the quartic estimate take $q=4/5$ and check by integer powers that $C_{5,4}>7.8924314$ and $2^{4/5}>1.74110112$. The program also expands each polynomial in ordinary powers, differentiates directly and recomputes all four quartic integrals including the truncated series. Exact agreement is required before testing any bound. The coefficient $S(u)$ is rounded up using integer square root at twelve decimal places. The endpoint comparisons use rational values before any output rounding. These calculations check the finite inequalities. The geometric identities and functional inequalities enter through the analytic proof.

Run **python -B centered-bounds.py** in the code directory. The markers $-1,-2$ select the third moment estimate and the last interval with $M_3\le1$, respectively. The output reports the gradient slack and both endpoint gaps multiplied by $10^7$ and rounded down. In particular the smallest displayed integer for an endpoint is 6062. The program checks $\beta_0^5<4$. It does not establish the sharp centered inequality itself.

## A supplementary three-list estimate

The companion computation **node 152G-verify.cjs** uses a simpler bound at $a_1=1.05548$. For clarity, its gradient correction comes from $V=\int(X-b)^2d\sigma\le I/20$ and

$$
 |s-1|(s+1)^2(s^2+2)\le7|s-1|+\tfrac32s^5\quad(s\ge0).
$$

For $s\le1$ take twice the right side minus twice the left. For $s\ge1$ also divide by $s^5$ and use $1/s$ as variable. The two coefficient lists in ascending order are $(10,-18,2,2,2,5)$ and $(1,-2,-2,-2,18,-10)$. On each quarter of $[0,1]$ substitute $(j+(j+1)y)/(4+4y)$ for $j=0,1,2,3$ and $y\ge0$. After multiplication by $(4+4y)^5$ all 48 coefficients are positive. With $s=X/b$, the factorization above and Cauchy give $M_3\le t^3+7t^2 V+1.5\sqrt V$.

Use $\beta_1=1.3195$ and $(10/3)(\beta_1-1)a_1^2<1.19$. The supplementary program supplies the following lower values of $A,D,B$ by the same beta recurrence with truncation through degree 48.

$$
 \begin{array}{c|c|c|c|c}
 (p_0,p_1,p_2,p_3,p_4)& A&D&B&[l,u]\\\hline
 (70,64,116,101,100)&9.0604&0&1.40&[0,.2]\\
 (71,73,117,100,100)&8.908&.776&1.50&[.2,.3]\\
 (72,88,117,99,100)&8.68&1.69&1.52&[.3,1]
 \end{array}
$$

Complete the square in $\sqrt V$ to bound $E_4-1.19 M_3$ below by

$$
 A+Dt-1.19t^3-\frac{(1.5\cdot1.19)^2}{4(20B-7\cdot1.19u^2)}.
$$

The denominators are positive. All six endpoint values exceed $9.019$ and concavity fills the intervals. Substituting gives $a_1^5+(10/3)\beta_1 a_1^3+9.019a_1>16$ and $a_1^5<1.31$. This check is supplementary. The result below $1.298$ uses the six-list calculation, and neither bound resolves the sharp constant one.

## A sharper bound by interpolation

Still assuming Theorem 1.1 of Wei, Yan and Ye, we obtain $a<1.05353$ and $r<1.29788$. In the third moment estimate, replace the single product bound by separate estimates on the terms of $(X+b)^2(X^2+2b^2)$. In descending powers of $X$ their coefficients are $1,2b,3b^2,4b^3,2b^4$.

For $1\le j\le4$, apply Hölder to $(X-b)^2X^j$ with exponents $5/3,5/2$. In the second factor, use $X^{5j/2}=(X^2)^{5(4-j)/16}(X^{10})^{(5j-4)/16}$. These exponents are nonnegative and sum to one. Since $\int X^{10}d\sigma=1$ and $\int X^2d\sigma=t$, we get

$$
\int(X-b)^2X^j\,d\sigma\le\|X-b\|_{10/3}^2\,t^{(4-j)/8}\le\tfrac7{60}I\,t^{(4-j)/8}.
$$

Multiply by $b^{4-j}\le t^{(4-j)/2}$. For the constant term use $b^4\int(X-b)^2d\sigma\le t^2 I/20$. With $1/20\le7/60$, this yields $M_3\le t^3+K(t)I$ with

$$
K(t)=\tfrac7{60}\big(1+2t^{5/8}+3t^{5/4}+4t^{15/8}+2t^2\big).
$$

Use the interval proof with trial value $1.05353$ and $K$ in place of $S$. Start at zero. In the following array each column gives the upper endpoint and the weight list for the next interval. Only the last interval uses $M_3\le1$.

$$
\begin{array}{c|rrrrrrr}1000u&183&188&200&258&346&974&1000\\\hline\text{list}&W&X&Y&Z&R&S&S\end{array}
$$

With the same $\beta_0$, the rational lower bounds for the endpoint gaps exceed $0.0000677$ and those for the gradient slacks exceed $0.0012469$. The slacks are $B-cK(u)$ on the first six intervals and $B$ on the last. Monotonicity of $K$ and concavity of the scalar bounds give strict positivity throughout. Thus $a<1.05353$, whose fifth power is below $1.29788$.

For reproduction, run **python -B local-tests.py** from the article directory with **python-flint 0.9.0** installed. The interval calculation uses complete beta moments. The rational calculation uses the positive truncation through index 96 and bounds $u^{1/8}$ from above by rounding up on a grid of step $10^{-14}$, checking the eighth power. The rational comparisons alone certify the stated margins.

## Reduction from umbilic locally conformally flat manifolds

This extension uses [Yan and Zhu, Theorem 1.2](https://arxiv.org/pdf/2605.31477#page=2), which gives finiteness of the fundamental group under completeness, nonnegative Ricci curvature and a uniform positive lower bound on the second fundamental form. Suppose the manifold is smooth, compact and connected, locally conformally flat up to its nonempty smooth umbilic boundary, with the same curvature bounds. Its universal cover is compact by that theorem and inherits the hypotheses. Its boundary is connected. Otherwise a shortest segment between two closest components is interior except at its normal endpoints. The index form summed over parallel unit fields transverse to the segment is minus the integrated Ricci curvature in its direction minus both endpoint mean curvatures. This contradicts minimality.

Double the conformal atlas across the boundary. In flat charts umbilicity is preserved, and Codazzi gives locally constant principal curvature, so the boundary lies in a plane or sphere. A Möbius map straightens each patch to a plane. Choose charts taking the interior to the same half-space locally and extend by reflection. By Liouville's theorem the transition maps are restrictions of Möbius transformations preserving the plane and commuting with reflection. This yields a smooth conformal structure on the double, without requiring an even reflection of the metric to be smooth.

By van Kampen the double is simply connected. Apply the developing map argument of N. H. Kuiper, discussed by [Tadashi Nagano, page 85](https://www.jstage.jst.go.jp/article/jmath1948/10/1/10_1_79/_pdf#page=7). Continuing charts along paths by Möbius transformations gives a single-valued local conformal diffeomorphism to $S^m$ by simple connectivity. Compactness gives a covering onto the sphere and simple connectivity of the target gives a diffeomorphism. The seam maps to one round hypersphere since adjacent patches agree on open sets and the image in that hypersphere is both open and closed. One side is therefore a conformal closed ball. Every deck transformation on this ball has a fixed point by Brouwer's theorem, so the covering is trivial. This proves the reduction. The calculation in global ball coordinates does not require the compactness theorem.
