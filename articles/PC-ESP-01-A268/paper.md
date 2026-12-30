# A boundary area ratio below 1.42 for six-dimensional conformal balls by moving weights

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A268

For a conformal unit six-ball with nonnegative Ricci curvature and outward mean curvature at least five, we prove $a<1.072648$ and $r<1.42$ in the notation below. Two moving weights use the same barycenter condition, one in the quadratic energy and one in the quartic energy. Only classical sharp Sobolev inequalities are required. A refinement gives $r<1.40334$.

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

## A second moving weight

For an integer $k\ge1$ apply spherical Sobolev to $z^k H^{3/2}$. On the left, using Hölder against the probability $H^5d\sigma$ gives

$$
 \left(\int H^5 z^{10k/3}d\sigma\right)^{3/5}
 \ge\int H^5 z^{2k}(2z)^{2/5}d\sigma
$$

since $\int H^5(2z)d\sigma=1$. Average in $\zeta$. The mixed gradient term on the right vanishes by conditional symmetry. Dividing by $\mathbb E z^{2k}$ and multiplying by $5/3$ gives

$$
 E_2\ge\tfrac53 L_k-T_k M_3,\qquad
 L_k=\frac{\mathbb E[z^{2k}(2z)^{2/5}]}{\mathbb E z^{2k}},
 \qquad T_k=\frac49 k^2\frac5{3+4k}.
$$

Indeed for $k>0$ the gradient term includes the ratio $\mathbb E[z^{2k-1}(1-z)]/\mathbb E z^{2k}=5/(3+4k)$. At $k=0$ apply the unweighted sphere inequality directly to $H^{3/2}$. Its critical norm squared is one because $M_5=1$, so $E_2\ge5/3$. We therefore set $L_0=1$ and $T_0=0$ separately, without using the quotient for $L_k$.

## Combining the estimates

Use $a_0=1.072648$. In each interval $[l,u]$ choose the indicated quartic list and quadratic index. The lists are

$$
 \begin{array}{c|l}
 P&(70,64,116,101,100)\\
 Q&(68785,73198,93160,112563,99394,100000)\\
 R&(80809,77628,120343,99456,104444,100000)\\
 S&(83433,96878,116745,100126,104998,100000).
 \end{array}
$$

The letters in this table label entire lists. Let $c=2a_0^2T_k$. We check $B>cS(u)$ and, for $v=l,u$,

$$
 \frac{a_0^5-16}{a_0}+\frac{10}3 a_0^2 L_k+A+Dv-cv^3>0.
$$

The left side is concave on the interval, so the endpoint checks suffice. The gradient estimate and $I\ge0$ show that this expression at $t$ bounds $(a_0^5+2a_0^3E_2+a_0 E_4-16)/a_0$ from below. The last column gives a conservative lower bound for the smaller endpoint value.

$$
 \begin{array}{c|c|c|c}
 [l,u]&\text{list}&k&\text{lower bound}\\\hline
 {[0,.180]}&P&4&.0798\\
 {[.180,.205]}&Q&4&.0761\\
 {[.205,.246]}&Q&3&.00070\\
 {[.246,.340]}&R&3&.00698\\
 {[.340,.540]}&S&2&.0301\\
 {[.540,.700]}&S&1&.2947\\
 {[.700,1]}&S&0&.4658
 \end{array}
$$

It follows that $a<a_0$, hence $r=a^5<1.42$. With only list $P$ and $k=0$, the simpler estimates $A>1.148\, C_{5,4}$ and $B,D>0$ give $r<1.607$. The argument with the second moving weight retains information even when $M_3$ is small.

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

Run **python -B moving-bounds.py** in the code directory. The quadratic calculation uses $q=2/5$ with parameters $5/2+2k,5/2$ and $2^{2/5}>1.3195079$. The output reports the gradient slack and both endpoint gaps multiplied by $10^7$ and rounded down. Run **node 152F-verify.cjs** for the supplementary one-list estimate using the shorter positive truncation through degree 48.

The stronger conclusion in [companion note PC-ESP-01-A269](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A269/paper.md) uses a separate sharp centered inequality. The present argument does not settle the target $r\le1$.

## A sharper bound by interpolation

Under the same geometric assumptions, the two moving weights give $a<1.07012$ and hence $r<1.40334$. No additional Sobolev inequality is required. Expand the factor in the third moment remainder as

$$
(X+b)^2(X^2+2b^2)=X^4+2bX^3+3b^2X^2+4b^3X+2b^4.
$$

For $1\le j\le4$, use Hölder followed by interpolation between $\|X\|_2=\sqrt t$ and $\|X\|_{10}=1$. The interpolation weight on the first norm is $(4-j)/(4j)$. Since $b\le\sqrt t$,

$$
b^{4-j}\int(X-b)^2X^j\,d\sigma\le \tfrac7{60}I\, b^{4-j}\|X\|_{5j/2}^j\le\tfrac7{60}I\, t^{5(4-j)/8}.
$$

For $j=0$, use $b^4\le t^2$ and $\int(X-b)^2d\sigma\le I/20\le7I/60$. Thus $M_3\le t^3+K(t)I$ with

$$
K(t)=\tfrac7{60}\big(1+2t^{5/8}+3t^{5/4}+4t^{15/8}+2t^2\big).
$$

Repeat the endpoint calculation with trial value $1.07012$, using $K$ in place of $S$. Each column specifies the next upper endpoint $u$, the quartic list and the quadratic index. Begin at zero and use the preceding upper endpoint as the next lower endpoint.

$$
\begin{array}{c|rrrrrrrrrrr}1000u&167&192&209&211&242&302&346&436&580&794&1000\\\hline \text{list}&P&Q&Q&R&Q&R&R&S&S&S&S\\ k&5&5&4&5&4&4&3&3&2&1&0\end{array}
$$

The rational lower bounds for the endpoint gaps exceed $0.0002588$ and the gradient slacks exceed $0.0001457$. Since $K$ is increasing, $B>cK(u)$ absorbs the gradient loss throughout each interval. The remaining expression is concave, so positivity follows from both endpoints. The trial value has fifth power below $1.40334$.

For reproduction, run **python -B local-tests.py** from the article directory with **python-flint 0.9.0** installed. The interval calculation uses complete beta moments. The rational calculation uses the positive truncation through index 96 and bounds $u^{1/8}$ from above by rounding up on a grid of step $10^{-14}$, checking the eighth power. The rational comparisons alone certify the stated margins.

## Reduction from umbilic locally conformally flat manifolds

This extension uses [Yan and Zhu, Theorem 1.2](https://arxiv.org/pdf/2605.31477#page=2), which gives finiteness of the fundamental group under completeness, nonnegative Ricci curvature and a uniform positive lower bound on the second fundamental form. Suppose the manifold is smooth, compact and connected, locally conformally flat up to its nonempty smooth umbilic boundary, with the same curvature bounds. Its universal cover is compact by that theorem and inherits the hypotheses. Its boundary is connected. Otherwise a shortest segment between two closest components is interior except at its normal endpoints. The index form summed over parallel unit fields transverse to the segment is minus the integrated Ricci curvature in its direction minus both endpoint mean curvatures. This contradicts minimality.

Double the conformal atlas across the boundary. In flat charts umbilicity is preserved, and Codazzi gives locally constant principal curvature, so the boundary lies in a plane or sphere. A Möbius map straightens each patch to a plane. Choose charts taking the interior to the same half-space locally and extend by reflection. By Liouville's theorem the transition maps are restrictions of Möbius transformations preserving the plane and commuting with reflection. This yields a smooth conformal structure on the double, without requiring an even reflection of the metric to be smooth.

By van Kampen the double is simply connected. Apply the developing map argument of N. H. Kuiper, discussed by [Tadashi Nagano, page 85](https://www.jstage.jst.go.jp/article/jmath1948/10/1/10_1_79/_pdf#page=7). Continuing charts along paths by Möbius transformations gives a single-valued local conformal diffeomorphism to $S^m$ by simple connectivity. Compactness gives a covering onto the sphere and simple connectivity of the target gives a diffeomorphism. The seam maps to one round hypersphere since adjacent patches agree on open sets and the image in that hypersphere is both open and closed. One side is therefore a conformal closed ball. Every deck transformation on this ball has a fixed point by Brouwer's theorem, so the covering is trivial. This proves the reduction. The calculation in global ball coordinates does not require the compactness theorem.
