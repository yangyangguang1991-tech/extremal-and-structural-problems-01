# Centroid alignment of convex bodies, family size, selection rules and stability

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A134

The least family size approaching the universal worst centroid overlap in dimension $n\ge2$ is exactly $n$. We give explicit stability bounds for the optimal intersection, the active bodies and their normals. Even among selectors covariant only under orientation-preserving motions the centroid is minimax. For products of $m$ integrable log-concave functions the sharp infimum for barycenter alignment is $e^{-n(m-1)}$.

## Efficiency and known bounds

Let $K_1,\ldots,K_m$ be compact convex bodies with interior in $\mathbb R^n$. Use $g$ for the centroid, $h$ for the support function, $w_K(v)=h_K(v)+h_K(-v)$ for width, and vertical bars for volume in the indicated dimension. Write

$$
 M=\max_{v_1,\ldots,v_m}\left|\bigcap_j(K_j+v_j)\right|,
 \qquad C=\bigcap_j(K_j-g(K_j)),\qquad E=\frac{|C|}{M}.
$$

The maximum is positive by aligning interior points. Fixing the first shift to zero confines all other shifts with positive overlap to bounded difference bodies. Continuity under translation gives attainment. Let $c_{n,m}$ be the infimum of $E$ and put $b_n=(2/(n+1))^n$.

[Feldman, Theorem 1 and Corollary 3](https://arxiv.org/pdf/2608.04516#page=2) proves $E>b_n$ for $n\ge2$, with sharp infimum over arbitrary finite families and sharp two-body infimum in the plane. The one-body and one-dimensional efficiencies are one.

For $m\ge2$ apply [Fradelizi, Theorem 1](https://perso.math.u-pem.fr/fradelizi.matthieu/pdf/sectionarxiv.pdf#page=2) to $\prod_j K_j$ and the diagonal $n$-plane. Parallel sections are parametrized by $x\mapsto (x+z_1,\ldots,x+z_m)$, with the same volume factor $m^{n/2}$. The product centroid consists of the individual centroids. Thus

$$
 c_{n,m}\ge\left(\frac{n+1}{nm+1}\right)^n .
$$

For $m=2$ and $n\ge3$ this already exceeds $b_n$ since $(n+1)^2-2(2n+1)=n^2-2n-1>0$. The negative answer to [Feldman's Question 19](https://arxiv.org/pdf/2608.04516#page=10) is therefore a direct consequence of the classical section theorem.

## How many bodies are needed?

We prove that $c_{n,m}=b_n$ if and only if $m\ge n$ for $n\ge2$. The lower bound is Feldman's. Take any optimal translates $A_j$ with intersection $J$ and let $P_j=A_j-g(A_j)$. Define

$$
      S=(J-J)/2,\qquad H=(J-J)/(n+1).
$$

For an affine function $X$ with range $[0,1]$ on a body $A$, take $a_X$ with $X(a_X)=1$. Under the uniform law on $A$,

$$
 T_X(s)=(1-s)A+s a_X\subset\{X\ge s\},
 \qquad E_A X\ge\int_0^1(1-s)^n\,ds=\frac1{n+1}.
$$

Use $X(z)=(h_A(v)-v\cdot z)/w_A(v)$ to obtain $h_{A-g(A)}(v)\ge w_A(v)/(n+1)$. Hence $H\subset C$ and Brunn-Minkowski gives $|H|\ge b_n|J|$.

For an upper example use $n$ simplices

$$
 A_i(R_0)=\operatorname{conv}\big(\{\pm e_i\}\cup\{R_0 e_j:j\ne i\}\big)
$$

with $R_0>2n$. Their constraints are $x_j\ge0$ for $j\ne i$ and $|x_i|+\sum_{j\ne i}x_j/R_0\le1$. Translate each by $-a$ on the other axes with $a=(1+2(n-1)/R_0)^{-1}$. They then contain $[-a,a]^n$. Their original centroids have coordinate zero on axis $i$ and $R_0/(n+1)$ on all other axes. After centroid alignment, apply the sloping constraint for an index attaining $L=\max_j|x_j|$. This yields $L\le 2/(n+1)+(n-1)L/R_0$. Thus

$$
 E\le\left(\frac{2(1+2(n-1)/R_0)}{(n+1)(1-(n-1)/R_0)}\right)^n\longrightarrow b_n .
$$

Duplicating bodies covers larger $m$. The reverse restriction follows from the next quantitative argument. For smaller $m$, a compact reformulation and upper bounds by split sections appear in the [companion note PC-ESP-01-A135](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A135/paper.md).

## The two intersections near equality

Assume $E\le(1+\varepsilon)b_n$ for sufficiently small $\varepsilon>0$. All constants below depend only on $n$. Put

$$
 t=\varepsilon^{1/n},\quad R=\frac{1+t}{1-t},\quad
 I_n=\int_\varepsilon^{1/2}z^{-2+2/n}\,dz,\quad
 \sigma=4t+4\sqrt{\varepsilon I_n}.
$$

We have $|C|\le(1+\varepsilon)|H|$ and $|S|\le(1+\varepsilon)|J|$. In fact

$$
 H\subset C\subset R H,\qquad
 (1-\sigma)S\subset J-g(J)\subset(1+\sigma)S .
$$

For the first assertion take $x\in C$ with $H$-gauge $r>1$. A functional with support one on $H$ takes value $r$ at $x$. Thus $(1-s)x+sH$ lies in $C$ outside $H$ for $s<(r-1)/(r+1)$. Comparing its volume with $\varepsilon|H|$ gives $r\le R$.

Project the uniform measure of $J$ onto any line. Write $f$ for its density, $w$ for its support length, $s(z)$ for its quantile and $q(z)=-s(1-z)$ for the reflected quantile. In the open probability interval $s'=1/f(s)$ and $q'>0$. The section of $S$ at $(s+q)/2$ contains the midpoint sum of the corresponding sections of $J$ and $-J$. Brunn-Minkowski in dimension $n-1$ and the arithmetic-geometric mean bound its area below by $|J|/\sqrt{s'q'}$. Integration gives

$$
 \int_0^1\frac{s'+q'}{2\sqrt{s'q'}}\,dz\le1+\varepsilon,\qquad
 \int_0^1\frac{(\sqrt{s'}-\sqrt{q'})^2}{\sqrt{s'q'}}\,dz\le2\varepsilon .
$$

Each end cap of length $aw$ contains a homothetic copy of scale $a$. Thus the distance of $s(z)$ to the left end is at most $w z^{1/n}$ and to the right at most $w(1-z)^{1/n}$. The density is unimodal by concavity of $f^{1/(n-1)}$. On the increasing side the left mass is at most $wz^{1/n} f(s(z))$. On the decreasing side use the right mass. Consequently both derivatives are at most $w\min(z,1-z)^{-1+1/n}$. Cauchy-Schwarz on $[\varepsilon,1-\varepsilon]$ gives

$$
\begin{aligned}
 \int_\varepsilon^{1-\varepsilon}|s'-q'|\,dz
 &\le\sqrt{2\varepsilon}
 \left(\int_\varepsilon^{1-\varepsilon}
    (\sqrt{s'}+\sqrt{q'})^2\sqrt{s'q'}\,dz\right)^{1/2}\\
 &\le 4w\sqrt{\varepsilon I_n}.
\end{aligned}
$$

The tails contribute at most $4wt$ by the cap estimate. The oscillation of $s-q$ is at most $w\sigma$. Its endpoint value is the sum of the two support endpoints, and its average twice the projected centroid. Comparing support functions proves the second inclusion. This gives $O_n(\varepsilon^{1/n})$ for $n\ge3$ and $O(\sqrt{\varepsilon\log(1/\varepsilon)})$ for $n=2$.

## A cone at each active constraint

Call $v$ active for $A=A_j$ if $h_C(v)=h_{P_j}(v)=1$. Let $W=w_A(v)$ and use the normalized affine deficit $X$ above. Then

$$
 (n+1)/R\le w_J(v)\le W\le n+1,\qquad
 0\le\delta_X=E_A X-\frac1{n+1}=\frac1W-\frac1{n+1}
 \le\delta=\frac{R-1}{n+1}.
$$

If $\delta_X=0$, the cap inclusion is equality at every interior height, by continuity, integration and convexity. For a point with $X=s\in(0,1)$ its representation in $T_X(s)$ starts from the zero face. Taking limits shows $A$ is a cone with apex $a_X$ and base that face.

Otherwise let $p$ be the density of $X$ and $p_0(s)=n(1-s)^{n-1}$. The ratio $p/p_0$ is nondecreasing by scaling each section toward $a_X$. The positive and negative parts of $p-p_0$ thus have equal mass $\tau$ on opposite sides of a crossing $s_*$. If $\tau>0$ the mean of the normalized positive part is at least $s_*+(1-s_*)/(n+1)$, by increasing density ratio to the conditional right tail of $p_0$. This follows from nonnegative covariance of increasing functions. The negative part has decreasing density on the left, so its mean is at most $s_*/2$. Subtracting shows $\tau\le(n+1)\delta_X$.

At $s=\sqrt{\delta_X}$, monotonicity and $\int_0^s p_0\ge s$ give $p(s)/p_0(s)\ge1-(n+1)\sqrt{\delta_X}$. The cone from $a_X$ to that section therefore occupies the fraction

$$
       (1-s)p(s)/n\ge(1-s)^n(1-(n+1)\sqrt{\delta_X})
          =1-O_n(\varepsilon^{1/(2n)}).
$$

Its base is perpendicular to $v$. Its apex minimizes the linear functional $v$ on $A$. The width in this direction is at most $R$ times that of $J$.

## Two active normals of the same body

Let $X,Y$ be the normalized deficits for active $v,w$ of the same body $A$. Let $Z$ be uniform there and abbreviate expectation by $\mathbb E$. Write $y=Y(a_X)$, $x=X(a_Y)$ and $N_j=(n+1)\cdots(n+j)$. For measurable $0\le f\le1$ and integer $\ell\ge1$, integrate over caps and their homothetic subsets to get

$$
 0\le\mathbb E[X^\ell f(Z)]-
 \int_0^1\ell s^{\ell-1}(1-s)^n
  \mathbb E[f((1-s)Z+s a_X)]\,ds\le\ell\delta .
$$

Indeed the unweighted integral of the cap excess as a volume fraction equals $\delta_X$. With $\ell=2,f=1$, this places $\mathbb E X^2$ within $2\delta$ of $2/N_2$, and likewise for $Y$. Taking $\ell=1,f=Y$ and interchanging the functions gives

$$
 |N_2\mathbb E XY-(1+y)|\le2N_2\delta,\qquad |x-y|\le4N_2\delta .
$$

Evaluate the next moment in two orders, first using $X$ with $f=Y^2$, then $Y^2$ with $f=X$. Thus

$$
\begin{aligned}
 \mathbb E XY^2&=\frac{\mathbb E Y^2}{n+3}
 +\frac{2y\mathbb E Y}{(n+2)(n+3)}
 +\frac{2y^2}{N_3}+e_1,\\
 \mathbb E XY^2&=\frac{2\mathbb E X}{(n+2)(n+3)}+\frac{4x}{N_3}+e_2,
 \qquad 0\le e_i\le i\delta.
\end{aligned}
$$

After multiplying by $N_3$ the two expressions are within $2N_3\delta$ of $2+2y+2y^2$ and $3N_3\delta$ of $2+4x$, respectively. Therefore $y(1-y)\le5N_3\delta$. Put $a=10N_3\delta$. Either $1-y\le a$ or $y\le a$.

If $1-y\le a$, the second moments give $\mathbb E(X-Y)^2\le8\delta+2a/N_2$. On a copy of scale $1/4$ about a point maximizing $|X-Y|$, the absolute value is at least half its maximum. Thus $\sup_A|X-Y|\le2^{n+1}\sqrt{8\delta+2a/N_2}$.

If $y\le a$, then $Y\le 1-s+y$ on $T_X(s)$. For $1+y-Y<s\le X$ the point lies in the excess of the cap. Integrating gives $\mathbb E(X+Y-1-y)_+\le\delta$. If the maximum of $X+Y-1-y$ is $b>0$, the function is at least $b/2$ on a homothetic copy of scale $b/6$ about its maximum, since its oscillation is at most two. Hence

$$
       \max_A(X+Y)\le1+a+(2\cdot6^n\delta)^{1/(n+1)} .
$$

Each of $X,Y$ has range length at least $1/R$ on $J$ and is nonnegative. The symmetry estimate gives $(X+Y)(g(J))\ge(1-\sigma)/R$. For any affine function the difference between its maximum on $J$ and its centroid value is at least $(1-\sigma)/2$ times its oscillation. Apply this to $X+Y$.

To make the gap computable, define

$$
\begin{aligned}
 D_1&=2^{n+2}\sqrt{8\delta+2a/N_2},\\
 D_2&=\frac{2}{1-\sigma}
 \left(1+a+(2\cdot6^n\delta)^{1/(n+1)}-\frac{1-\sigma}{R}\right),\\
 \zeta&=2(1-1/R)+\max(D_1,D_2).
\end{aligned}
$$

For $\sigma<1$, the cases give

$$
 \min\{h_H(v-w),h_H(v+w)\}\le\zeta
       =O_n(\varepsilon^{1/(n(n+1))}).
$$

Indeed $h_H$ measures oscillation on $J$ divided by $n+1$, and converting back from each normalized deficit uses a factor $W/(n+1)\in[1/R,1]$.

Choose one active normal from each body having one, and let $Q$ be the convex hull of those choices and their negatives. The polar $C^\circ$ is the convex hull of $\bigcup_j P_j^\circ$ by separation. Every extreme point is in that union and is active for the corresponding body. Since $h_H$ is the gauge of $H^\circ$, every such point belongs to $Q+\zeta H^\circ$. Hence

$$
 R^{-1}H^\circ\subset C^\circ\subset Q+\zeta H^\circ,\qquad
 (R^{-1}-\zeta)H^\circ\subset Q\subset H^\circ ,
$$

where the last line uses subtraction of support functions when $R^{-1}>\zeta$. This holds for all sufficiently small positive $\varepsilon$. It forces $m\ge n$ by dimension. More explicitly for $m<n$, any $\varepsilon<1/2$ meeting $\sigma<1$ and $\zeta<R^{-1}$ yields $c_{n,m}\ge(1+\varepsilon)b_n$. For $m=n$ the $n$ chosen normals form a basis, so $Q^\circ$ is a parallelotope. It lies between $H$ and $(R^{-1}-\zeta)^{-1}H$. Combined with the symmetry estimate this places a scaled translate of $J$ between nearby dilates of that parallelotope.

This is one quantitative interpretation of [Question 21](https://arxiv.org/pdf/2608.04516#page=10). Inactive members can be redundant. The conclusion concerns inscribed cones and active widths, without identifying all near minimizers with a particular round construction.

## Selectors under orientation-preserving motions

The companion article [PC-ESP-01-A135](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A135/paper.md) includes this same selector argument alongside its results on product sections.

For $n\ge2$ let $p$ assign a point to each body, covariantly under translations and rotations of determinant one. Define $\alpha(p)$ as the worst efficiency, an infimum over all finite families, when the shifts are $-p(K_j)$. No continuity or measurability of $p$ is required. We show that $\alpha(p)\le b_n$ by families of at most $2n$ simplices. If a simplex has its chosen point on or outside its boundary, align it with a rotated copy reversing a separating normal. Rotation by $\pi$ in a two-plane containing this normal suffices. The aligned overlap has volume zero.

Assume henceforth that all simplex points are interior. Fix $R>2n$ and $0<\sigma<1$. For each increasing $n$-tuple of positive integer powers of $R$ consider

$$
     B_t=\operatorname{conv}(0,t_1e_1,\ldots,t_ne_n).
$$

Partition $[0,1]$ into finitely many disjoint intervals of length at most $\sigma$. Color each subset by the ordered list of intervals containing the $n+1$ barycentric coordinates of $p(B_t)$. There is an infinite homogeneous subset $T$. Indeed the one-element case is infinite pigeonholing. Inductively take the least remaining element, color the remaining $(n-1)$-subsets by adjoining it, and thin to an infinite homogeneous set. Repeat within the nested sets and retain an infinite subsequence of the chosen elements with the same stage color. The first element of each tuple determines its color.

Take reference coordinates $\lambda_0,\ldots,\lambda_n$ from one tuple in $T$. Every other tuple from $T$ has coordinates within $\sigma$ of these. Choose $w_1<\cdots<w_n$ in $T$ with at least $n$ members of $T$ between successive choices. Put

$$
 b_i'=\min_{0\le r\le i}\lambda_r,\qquad
 \theta=(1+(n-1)/R)^{-1}.
$$

For the $i$th simplex choose an index $r$ attaining this minimum. If $r\ge1$, set $t_r=w_i$. If $r=0$, set $t_1=w_i$. Assign that leg to axis $i$. Take its shorter legs, if any, from $(w_{i-1},w_i)$ and assign them to different axes $j<i$. All longer legs can be chosen above $w_n$. Thus the unsigned lengths satisfy $\ell_{ii}=w_i$ and $\ell_{ij}\ge Rw_j$ for $j\ne i$. Use a signed permutation taking the designated leg to the positive $i$th axis. A sign change on another axis corrects the determinant when necessary. Pair it with the rotation reversing axis $i$ and one other axis.

Every simplex in these pairs can be translated to cover the same centered box of side lengths $\theta w_j$, since $\sum_j\theta w_j/\ell_{ij}\le1$. For the selected alignment write $u_j=x_j/w_j$ and $L=\max_j|u_j|$. The coordinate facets in the case $r\ge1$, or the sloping facets when $r=0$, give opposite one-sided bounds and hence

$$
       |u_i|\le b_i'+\sigma+(n-1)L/R .
$$

Only the absolute values of the remaining coefficients enter this bound, so the signs required for determinant one are admissible. Consequently $L\le(1+\sigma)/(1-(n-1)/R)$. The aligned volume is at most $\prod_i 2w_i(b_i'+\sigma+O_n(1/R))$. Finally

$$
 1\ge b_1'+\sum_{i=1}^n b_i'\ge
       (1+1/n)\sum_{i=1}^n b_i'
$$

since the prefix minima decrease weakly and $\lambda_0\ge b_1'$. Divide by $\theta^n\prod_i w_i$, use the arithmetic-geometric mean inequality and take $R\to\infty$, then $\sigma\downarrow0$. This gives the asserted bound. The centroid attains it by Feldman's result. This proves the minimax statement in [Question 20](https://arxiv.org/pdf/2608.04516#page=10) even if reflections are omitted.

## Characterization and examples of selectors

For a body $A$ set $T_p(A)=\bigcap_{B\supseteq A}(B-p(B))$. Then

$$
                 \alpha(p)=\inf_A |T_p(A)|/|A|.
$$

Indeed the chosen alignment contains $T_p(J)$ for any optimal intersection $J$, by translation covariance. Conversely include $A$ and finitely many supersets of $A$ in the family. Their optimum is $|A|$. Within the compact set $A-p(A)$ the complement of any open neighborhood of $T_p(A)$ is covered by finitely many complements of the translated supersets. Outer regularity gives the reverse inequality. Hence optimality is equivalent to $|T_p(A)|\ge b_n|A|$ for all $A$. A sufficient condition is $B-p(B)\supseteq (B-B)/(n+1)$ for all $B$, by Brunn-Minkowski.

The centroid is not unique. Take a simplex with pairwise distinct edge lengths and truncate all vertices at the same sufficiently small relative distance along incident edges. Remaining original edges have different lengths, all longer than the new edges. Any isometry preserving the body preserves their lines individually and hence fixes the original vertices. At least three truncation facets are pairwise disjoint, which excludes a cone, since all but its unique base facet would contain the apex. The centroid support bound is strict in every direction by the equality argument for caps. Compactness of the unit sphere allows a small displacement of the chosen point while keeping the sufficient condition. Extend this change by rigid motions to the orbit of this body and leave the centroid elsewhere. The trivial stabilizer ensures consistency.

For rules taking values in the body and covariant under all rigid motions, put

$$
 d(p)=\inf_{K,v\ne0}\frac{h_K(v)-v\cdot p(K)}{w_K(v)} .
$$

Then $(2d(p))^n\le\alpha(p)\le2^{n+1}n d(p)$. For the lower bound use $d(p)(J-J)$ inside the aligned overlap. For the upper bound take $K,-K$. At relative distance $d$ in a unit direction the aligned overlap has width at most $2d$ times the width of $K$. Cones from a largest parallel section to the two ends show its area is at most $n|K|$ divided by this width of $K$. Meanwhile $|K\cap(t-K)|$ integrates to $|K|^2$ over its support $2K$. Thus the optimum is at least $2^{-n}|K|$.

The Steiner point is the mean support point in a uniformly random direction. For the triangle with vertices $(-1,0),(1,0),(0,h)$, the relative distance from the base is the chance of choosing the apex, $\arctan(h)/\pi\to0$ as $h\downarrow0$. For the triangle with vertices $(0,0),(1,0),(0,L)$ the inradius is less than $1/2$, giving relative distance below $1/(2L)$ for the incenter. In higher dimensions take products with $[-2,2]^{n-2}$. The projected direction has uniform angle, and any largest inscribed ball of the second product projects to the unique incircle in the plane. Both rules therefore have zero worst efficiency in every dimension at least two under full rigid-motion covariance.

## Products of log-concave densities

For [Question 22](https://arxiv.org/pdf/2608.04516#page=10) take $m\ge2$ measurable log-concave functions of positive finite mass on $\mathbb R^n$. Normalize each to a probability density $f_i$ with mean $a_i$. The ratio is unchanged. These densities are bounded with exponential tails. Indeed some positive superlevel set contains a ball by convexity and positive volume. Midpoints with this ball give a uniform upper bound by integrating the geometric mean lower bound. A superlevel set at half the original level is bounded by convexity and finite volume. Log-concavity along rays from the center of the ball then gives exponential decay.

Fix the first translation. On $\mathbb R^d$, $d=n(m-1)$, define

$$
          G(v)=\int f_1(x)\prod_{i=2}^m f_i(x-v_i)\,dx .
$$

For independent $X_i$ with these densities this is the density of $(X_1-X_i)_{i\ge2}$ by a change of variables. Its mean $\bar v=(a_1-a_i)_{i\ge2}$ is the barycenter alignment. Joint log-concavity of the integrand and [Prekopa's theorem, as stated by Saumard and Wellner, Theorem 3.3](https://arxiv.org/pdf/1404.5886#page=13) give log-concavity of $G$. Translation continuity in $L^1$ and boundedness of the other factors give continuity. If $|v_i|$ diverges, dominate by a constant times the correlation of $f_1,f_i$, which tends to zero by truncation. Thus $G$ attains a positive maximum $M_G$.

The non-strict comparison is [Fradelizi's inequality, recalled by Fradelizi, Madiman and Wang, Corollary 4.6](https://arxiv.org/pdf/1508.04093#page=12). For strictness put $\phi=-\log(G/M_G)$, infinite where $G=0$, and choose a maximizer $v_*$. Convexity gives $\phi(v_*+(v-v_*)/s)\le\phi(v)/s$ for $s>1$. Thus $Z(s)=\int e^{-s\phi}\ge s^{-d}Z(1)$. Applying monotone convergence to the right difference quotients of $Z(1)-Z(s)$ gives $\int\phi e^{-\phi}\le dZ(1)$. The mean lies in the open positive set since a full-dimensional probability cannot have its mean on a supporting hyperplane. Jensen yields $\phi(\bar v)\le\int\phi G\le d$.

Equality in the first inequality would force $\phi$ to be affine throughout the open positive set by a supporting affine function at the mean. At any finite boundary point the inside limit of $G$ would then be positive, contradicting continuity. On all of space the exponential of an affine function cannot be integrable. Therefore $G(\bar v)/M_G>e^{-n(m-1)}$.

Take $f_1$ uniform on $[-a,a]^n$ with $0<a<1$ and the remaining densities equal to $\exp(-\sum x_j)$ on the nonnegative orthant and zero elsewhere. In one coordinate let $b=\max(-a,v_2,\ldots,v_m)$. For $b<a$ the overlap is proportional to

$$
              \exp\left(\sum_{i=2}^m v_i\right)
                    \int_b^a e^{-(m-1)x}\,dx .
$$

Larger $b$ gives zero when $b\ge a$. For fixed $b<a$ take every shift equal to $b$. The resulting value decreases in $b$, so the optimum uses $-a$. The aligned shifts are $-1$. Taking products gives the exact ratio $\exp(-n(m-1)(1-a))$. Thus the sharp infimum is $e^{-n(m-1)}$ and the infimum over all family sizes is zero.

## Reproduction

In the code directory run

```
node selector-tests.cjs
python -B active-gap.py
```

The first program checks the beta-integral constants for dimensions two through thirty and tests the prefix-product inequality on all 74596 weak compositions of 15 into three through seven parts. The moment evaluations use factorials of integers. The checks supplement the proofs. In the functional example $n=2,m=3,a=1/10$ gives $e^{-18/5}$ with limit $e^{-4}$ as $a$ decreases to zero.

The second program turns the normal comparison into explicit examples of the gap for $m<n$. In dimension $n>2$ and with $t=2^{-\ell}$ we have

$$
        \varepsilon=t^n,\qquad
        \varepsilon I_n\le\frac{n}{n-2}t^2 .
$$

The calculation replaces every positive radical by the smallest power of two above or equal to it. These comparisons are rational after raising to the corresponding power. Enlarging $\sigma$ increases $D_2$ for $0\le\sigma<1$, so the resulting test is sufficient. The following exponents give $c_{n,m}\ge b_n(1+2^{-e})$ whenever $m<n$.

$$
 \begin{array}{c|rrrrr}
 n&3&4&5&6&7\\ \hline
 e&57&84&125&174&238\\
 n&8&9&10&11&12\\ \hline
 e&304&378&470&561&672
 \end{array}
$$

These conservative exponents document a finite sufficient test. For small family sizes the direct section bound can be stronger. For example $n=3,m=2$ gives $64/343$ from the section theorem alone. At $n=4,m=3$ the section bound $(5/13)^4$ is below $b_4=(2/5)^4$, whereas the normal comparison certifies a strict gap above $b_4$.
