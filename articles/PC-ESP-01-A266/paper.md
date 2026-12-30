# A sharp variational lower bound for flux at a single pole

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A266

The boundary integral at one fixed pole yields a variational threshold. We identify the exact supremum allowed by this single constraint on smooth positive boundary metrics. It exceeds one above ambient dimension four. The table encloses the supremum using integer arithmetic.

## What the bound measures

Let $B$ be the closed unit ball in dimension $m=n+1\ge4$ with smooth metric $g=e^{2u}\delta$. Write $S^n=\partial B$, $A_0=|S^n|$, $d\sigma=dS/A_0$, $f=u|_{S^n}$, $h=e^f$, $r=|\partial B|_g/A_0=\int h^n\,d\sigma$, $a=r^{1/n}$. We assume $\operatorname{Ric}_g\ge0$ and $\kappa=H_g/n\ge1$, with $H_g$ the sum of outward principal curvatures. The boundary is umbilic with principal curvature $\kappa=e^{-f}(1+\partial_\nu u)$ for the Euclidean outward normal $\nu$. Thus this is the conformal ball case of [Wang, Conjecture 2](https://arxiv.org/pdf/1908.03069#page=5), with target $r\le1$.

For each ambient dimension $m$ listed below the area ratio of such a ball satisfies $r\le r_{m-1}$. The threshold concerns the relaxation to boundary data defined below. In the table $L_0/10^9\le r_{m-1}<U_0/10^9$. The evaluation parameter $c$ only enters the numerical proof.

$$
 \begin{array}{r|r|r|r}
 m&10^{13}c&L_0&U_0\\ \hline
 5&28907903555545&1186385622&1186385623\\
 6&36271655034597&1857363597&1857363598\\
 7&42170553513463&3356834343&3356834344\\
 8&47850740472355&6350255050&6350255051\\
 9&54182056049627&12014164981&12014164982\\
 10&61621522904272&22398512390&22398512391\\
 11&70443103705530&41073508980&41073508981\\
 12&80870395954606&74257820645&74257820646\\
 13&93133721742791&132776497045&132776497046
 \end{array}
$$

For example the upper endpoint for ambient dimension five is $1.186385623$. No extension of extremizing boundary metrics to admissible fillings is asserted.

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

Indeed both density factors cancel the same total conformal weight. The value at a zero gradient is zero. See [Ma and Qing](https://arxiv.org/abs/1810.10561) for the connection with superharmonicity at the dimension exponent.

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

Send $\zeta$ to infinity by stereographic projection, using the spherical length factor $b(y)=2/(1+|y|^2)$ in plane coordinates $y\in\mathbb R^n$. Then $|x-\zeta|^2=2b(y)$. Define $w(y)=1/(b(y)h(x(y)))$. We have $w^{-n}dy=h^n dS$ and $|\nabla_y w|=h^{-1}|\nabla f+Z_\zeta|$. Thus

$$
 M(w)=\frac1{A_0}\int_{\mathbb R^n}w^{-n}=r,\qquad
 E(w)=\frac1{A_0}\int_{\mathbb R^n}w^{-n}F(\nabla w)=E_\zeta(h),
 \qquad F(s)=(1+|s|^2)^{(n-1)/2}.
$$

All plane integrals use Lebesgue measure. Here $w$ has a positive quadratic leading term with $O(|y|)$ remainder and gradient $O(|y|)$ at infinity.

## Optimizing at one pole

Let $L=F^*$ be the Legendre transform. For $c>1$ set

$$
 W_c(y)=c+L(y),\qquad
 B(c)=A_0^{-1}\int_{\mathbb R^n} W_c^{-n},\qquad
 D(c)=A_0^{-1}\int_{\mathbb R^n} W_c^{1-n}.
$$

With $|y|=(n-1)s(1+s^2)^{(n-3)/2}$, $s\ge0$, differentiation gives

$$
 L(y)=(1+s^2)^{(n-3)/2}((n-2)s^2-1).
$$

Thus $W_c$ is smooth, strictly positive and convex, of growth order $q=(n-1)/(n-2)>n/(n-1)$. Both integrals converge. The function $B$ is continuous and strictly decreasing from infinity to zero. Near zero $W_c$ is comparable to $c-1+|y|^2$ as $c\downarrow1$, and the other limit follows by domination. Define $B(c_r)=r$. The sharp variational formula is

$$
 E(w)\ge P(r)=c_r r+D(c_r)/(n-1)\quad\text{if }M(w)=r.
$$

For smooth positive $w$ of finite mass and energy this is [Bolley, Cordero-Erausquin, Fujita, Gentil and Guillin, Theorem 1](https://webusers.imj-prg.fr/~dario.cordero/Docs/articles/CBFGG-3.pdf#page=2). For related mass transport techniques see [Cordero-Erausquin, Nazaret and Villani](https://www.math.toronto.edu/mccann/assignments/477/CorderoNazaretVillani04.pdf#page=1). To see the normalization, replace both $w(y)$ and $W_{c_r}(y)$ by their values at $\lambda y$ with $\lambda=(rA_0)^{1/n}$. Both negative $n$th powers integrate to one. The Legendre transform of the scaled comparison function is $F(\cdot/\lambda)-c_r$. The required gradient exponent is $q/(q-1)=n-1$, covered by finite energy. The cited theorem gives $E-c_r r\ge D(c_r)/(n-1)$ after the common scaling cancels.

Equality holds for $W=W_{c_r}$ by convexity. Directly, $F(\nabla W)=y\cdot\nabla W-W+c_r$ and integration by parts on $W^{1-n}$ gives the stated value, the error at infinity being $O(R^{n-q(n-1)})=o(1)$. Differentiation under the integral on compact $c$ intervals in $(1,\infty)$ gives $D'=-(n-1)B$ and $B'<0$. Hence

$$
 P'(r)=c_r>1,\qquad P''(r)=1/B'(c_r)<0.
$$

Also $P(0+)=0$ since $D(c)\to0$ and $cB(c)\le cD(c)/(c-1)$. Consequently there is a unique $r_n$ with $P(r_n)=2^{n-1}$, and each qualifying ball has $r\le r_n$. For $n=3$, $W_c=c-1+|y|^2/4$ and $B(2)=1$, $D(2)=4$, so $r_3=1$.

## Sharpness among smooth boundary metrics

For $n>3$ the threshold is strictly above one. Take $w_0=(1+|y|^2)/2$. Its mass is one and its energy $2^{n-1}$ by the Euclidean equality. Vary $w_0$ to $w_0 e^{t\phi}$ with $\phi$ smooth and compactly supported. For $d\mu=w_0^{-n}dy/A_0$, integration by parts gives

$$
 \begin{aligned}
 M'(0)&=-n\int\phi\,d\mu,\qquad E'(0)=\int K\phi\,d\mu,\\
 K&=-n(F(y)-y\cdot\nabla F(y))-w_0\Delta F(y)\\
 &=\tfrac12(1+|y|^2)^{(n-3)/2}
 \big[(n-3)|y|^2-n(n+1)\big].
 \end{aligned}
$$

Since $K$ varies, subtract two disjoint bumps of equal $\mu$ integral near different values to get zero mass derivative and negative energy derivative. A second compactly supported variation of nonzero mass derivative restores exact mass by the implicit function theorem, with correction of order $t^2$. Thus $P(1)<2^{n-1}$.

For any $1<r<r_n$, approximate $W=W_{c_r}$ by $w_R$ equal to $W$ up to radius $R$ and to $R^{q-2}|y|^2$ beyond $2R$. Interpolate by a smooth radial convex combination with cutoff derivative $O(1/R)$. On the transition annulus $w_R$ is comparable to $R^q$ with gradient $O(R^{q-1})$. The mass in the annulus and exterior is $O(R^{n-nq})$ and the energy there is $O(R^{1-q})$. In the exterior the gradient contribution is bounded by a constant times $R^{2-q}\int_{2R}^\infty t^{-2}dt$. Both tails vanish.

Rescale by $(M(w_R)/r)^{1/n}\to1$ to restore mass. The same estimates and the uniform ratio $F(\lambda s)/F(s)\to1$ as $\lambda\to1$ preserve the limiting energy. The exact quadratic exterior gives a smooth positive spherical factor across the pole, as seen by inversion. For sufficiently large $R$ this gives smooth data satisfying $E_\zeta<2^{n-1}$ at mass $r$. Together with the upper estimate this proves the claimed supremum. These data need not satisfy the constraints at all other poles. For a strict improvement using all poles see [companion note PC-ESP-01-A267](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A267/paper.md).

## Two-sided certification

Write $Y=2^{n-1}$. Concavity bounds $P$ above by its tangent at $B(c)$, while $P'>1$ bounds its rise from below. Therefore for every $c>1$,

$$
 \frac{Y-D(c)/(n-1)}c\le r_n
 \le B(c)+\big(Y-c B(c)-D(c)/(n-1)\big)_+ .
$$

Indeed if $P(B(c))\ge Y$ then $r_n\le B(c)$. Otherwise the excess in the right expression is an upper bound on the extra mass. In particular no numerical root finder needs to be trusted.

For the radial substitution set $z=2t$, $d=1-t^2$, $u_1=1+t^2$, $s=z/d$, $0\le t\le1$. Define

$$
 \begin{aligned}
 v_1&=d^2+(n-2)z^2,\qquad
 K_1=c d^{n-1}+u_1^{n-3}((n-2)z^2-d^2),\\
 N&=z^{n-1}u_1^{n(n-3)-1}v_1,\qquad
 C=2(n-1)^n|S^{n-1}|/|S^n|.
 \end{aligned}
$$

For $n\ge4$, $K_1$ is positive on the closed interval. The radius $|y|=(n-1)zu_1^{n-3}/d^{n-2}$ has derivative $2(n-1)u_1^{n-4}v_1/d^{n-1}$. Consequently

$$
 B=C\int_0^1\frac{N d^{n-1}}{K_1^n}dt,\qquad
 D=C\int_0^1\frac{N}{K_1^{n-1}}dt.
$$

## Reproducing the table

In the code directory run **node pole-bracket.cjs**. It partitions the interval into 128 equal cells and maps each to $[-1,1]$. After clearing denominators, approximate a scaled rational integrand $SP_0/Q_0$ by an integer polynomial $T$ through degree thirteen, with $S=10^{32}$. Successively divide the lowest remaining coefficient by $Q_0(0)$ with truncation toward zero. All discarded parts remain in the exact residual. With $\|\cdot\|_1$ the sum of absolute coefficients, the uniform error is at most

$$
 \frac{\|SP_0-Q_0 T\|_1}{Q_0(0)-\|Q_0-Q_0(0)\|_1}.
$$

The denominator is checked positive on every cell. The common multiple $45045$ of the odd numbers through thirteen makes the cell mean of $T$ exact after scaling. Sphere ratios start at $1/\pi,1/2$ and increase by factor $(n-1)/(n-2)$ from index $n-2$ to $n$. The Machin identity uses 32 terms at each argument with a bound on accumulated integer errors and the next alternating term. The program prints the boundary dimension $n$, the scaled parameter and the endpoints. All printed widths equal one in the indicated units. The test rejects widths greater than two.

The supplementary command **node 152D-verify.cjs** uses degree seven and a distinct set of parameters. For $n=4$ through $10$ it checks coarser upper bounds $1.18639$, $1.85737$, $3.35684$, $6.35026$, $12.01417$, $22.39852$ and $41.07352$ by verifying $B(c)<R$ and $R+(c-1)B(c)+D(c)/(n-1)>Y$. The two calculations share a substitution and a residual estimate. Both rely on the analytic reduction proved above.
