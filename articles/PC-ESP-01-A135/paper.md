# Parallel sections of product bodies and the minimum efficiency of centroid alignment

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A135

In fixed dimensions a nontrivial Cartesian product of convex bodies stays uniformly above the general centroid-section bound of Fradelizi, even if the section direction varies. For centroid alignment the infimum has a compact formulation as a minimum over all section planes. Planes that split into factor directions give explicit upper bounds. We also record why the minimax selector bound survives restriction to orientation-preserving motions.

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

## The equality structure for sections

Let $K$ have dimension $D$ and let $L$ be a linear $k$-plane, $1\le k<D$. Denote by $\mathcal R(K,L)$ the $k$-volume of the section through $g(K)$ parallel to $L$, divided by the greatest volume of such a parallel section. Fradelizi's lower bound is $((k+1)/(D+1))^k$. His theorem includes the equality case. We recall the argument in the form needed for products.

Project $K$ onto $B\subset L^\perp$ of dimension $d=D-k$. Denote the section at $y$ by $K_y$. Let $f(y)$ be the $k$th root of the section volume divided by the maximum of these roots. This function is concave by Brunn-Minkowski and upper semicontinuous by compactness, since every limit of sections lies in the limiting section. Choose $y_0$ with $f(y_0)=1$. The sets $B_s=\{f\ge s\}$ satisfy

$$
 B_t\supset y_0+\frac{1-t}{1-s}(B_s-y_0),\qquad 0\le s<t<1 .
$$

Hence $V(s)=|B_s|/(1-s)^d$ is nondecreasing. The mean $\bar y$ for density proportional to $f^k$ is the projected centroid. Jensen, layer integration and nonnegative covariance of increasing functions give

$$
\begin{aligned}
 \mathcal R^{1/k}=f(\bar y)&\ge\frac{\int_B f^{k+1}}{\int_B f^k}\\
 &=\frac{k+1}{k}
 \frac{\int_0^1 s^k(1-s)^d V(s)\,ds}
      {\int_0^1 s^{k-1}(1-s)^d V(s)\,ds}
 \ge\frac{k+1}{D+1}.
\end{aligned}
$$

The last step drops $V$ in the weighted mean of $s$ and evaluates the beta integrals. Equality in Jensen makes $f$ affine. Use a supporting affine upper bound at $\bar y$. Its excess vanishes throughout the interior by continuity and positivity of the density. Upper semicontinuity and concavity along inward segments give equality on the boundary. The affine function is nonconstant, and equality in the covariance step forces $V$ to be constant almost everywhere by strict increase of $s$. Level sets now have zero $d$-volume. Continuity of level volumes and full dimension in the inclusion above give $B_s=(1-s)B+s y_0$ for $s<1$.

Thus $B_1=\{y_0\}$ and $B$ is the cone from $y_0$ over the $(d-1)$-dimensional zero face $B_*$. Indeed a point with $f=s<1$ is $sy_0+(1-s)y_*$ for some $y_*\in B$ and affinity gives $f(y_*)=0$. For each $y_*\in B_*$ and $0<s<1$, the section over $sy_0+(1-s)y_*$ contains $sK_{y_0}+(1-s)K_{y_*}$. Its volume is exactly $s^k|K_{y_0}|$. Adding a nondegenerate segment to a full-dimensional section increases volume, by integration along that segment. Hence $K_{y_*}$ is a singleton and the inclusion is equality for $0<s<1$.

Write $U=K_{y_0}$ and let $W$ be the union of fibers over $B_*$. Then $K=\operatorname{conv}(U,W)$ with exposed faces of dimensions $k$ and $d-1$, the latter by injectivity of projection on $W$. The spans of their homogenizations $(x,1)$ are complementary because together they span dimension $D+1$ and their dimensions add to $D+1$.

## A uniform gap for products

Let $K=\prod_{j=1}^m K_j$ with $m\ge2$ and prescribed positive factor dimensions $d_j$ summing to $D$. Write the product as $P\times Q$ by grouping the last factors. Its extreme points are exactly pairs of extreme points. For distinct extreme points $a,a'$ in $P$ and $b,b'$ in $Q$, the four homogenized pairs satisfy

$$
 ((a,b),1)+((a',b'),1)=((a,b'),1)+((a',b),1).
$$

Every three of them are independent. In the equality structure each extreme point lies in one of the two faces. If a rectangle used both, the direct sum would split this relation into nontrivial relations on at most three vectors. Thus all four belong to one face. Any two different pairs lie in such a rectangle, adding an unused extreme point when they share a coordinate. All extreme points would lie in a single proper face, an impossibility.

For uniformity apply John's affine normalization separately to each factor and transform $L$ at the same time. Parallel sections all acquire the same volume multiplier. The normalized factors between the unit ball and its $d_j$-fold dilate form a compact class by Blaschke selection. The Grassmannian is compact. Along a convergent sequence, rotations tending to the identity fix the varying planes to the limit plane without changing the limit product. After translating centroids to zero, Hausdorff convergence and an interior ball give

$$
                   (1-o(1))K\subset K_i'\subset(1+o(1))K .
$$

Both the central and maximum parallel section volumes are monotone under inclusion and homogeneous of degree $k$ for a fixed direction and fixed central origin. Thus the ratio is continuous. We have proved

$$
 \min_{K_1,\ldots,K_m,L}\mathcal R\left(\prod_j K_j,L\right)
 >\left(\frac{k+1}{D+1}\right)^k .
$$

The minimum refers to the normalized compact formulation and equals the unrestricted infimum by affine invariance.

## A compact formula and split upper bounds

Take $d_j=k=n$. The preceding minimum is **exactly** $c_{n,m}$. One inequality follows from diagonal sections. For the reverse, write a basis matrix for an arbitrary $n$-plane as a stack of square blocks $A_j$. Replace each by $A_j+tI$ for a common sequence $t\downarrow0$ avoiding the finitely many determinant roots. Each perturbed plane is mapped to the diagonal by the product of the inverse blocks. Its ratio therefore occurs for centroid alignment of some bodies. Continuity in the plane gives the reverse inequality. A minimizing plane need not itself project invertibly to each block.

For a plane $L=\prod L_j$ of dimensions $r_j$ with $\sum r_j=n$, the ratio factors. The least possible value for that split is

$$
             \prod_{j=1}^m\left(\frac{r_j+1}{n+1}\right)^{r_j}.
$$

The endpoint dimensions give one. For $0<r_j<n$, take the standard $n$-simplex with $L_j$ the first $r_j$ coordinates. The limiting constraint on the sum of those coordinates has right side one in the largest section and $(r_j+1)/(n+1)$ at the centroid. This attains the factor bound. Convexity of $s\log(s+1)$ on the nonnegative axis shows that replacing two dimensions differing by at least two by a pair one unit closer at each end strictly decreases the product. Writing $n=am+b$, $0\le b<m$, we obtain

$$
 \left(\frac{n+1}{nm+1}\right)^n<c_{n,m}\le
 \left(\frac{a+1}{n+1}\right)^{a(m-b)}
 \left(\frac{a+2}{n+1}\right)^{(a+1)b}.
$$

Thus $64/343<c_{3,2}\le9/32$. For $m\ge n$ the upper bound equals $b_n$. The argument minimizes over split planes only. General oblique planes remain relevant for $2\le m<n$. The [companion note PC-ESP-01-A134](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A134/paper.md) proves the threshold for $b_n$ and a stability statement.

## Selectors under orientation-preserving motions

We include the selector argument of [PC-ESP-01-A134](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A134/paper.md) to make this comparison self-contained. The same minimax bound and proof appear in both articles.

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

## A direction-free sharp result for lines

In dimension $k=1$ the unrestricted product minimum can be calculated exactly. Let $d_*=\max_j d_j$. Write a unit direction in block coordinates as $u=(u_j)$ and translate each factor centroid to zero. For $u_j\ne0$, let $L_j$ be the longest chord parameter length measured in the parameter of $x_j+t u_j$. For $u_j=0$ set $L_j=\infty$. The product maximum is $L=\min_j L_j$, since a longest chord can be centered in parameter separately in each factor.

For a nonzero block of the direction, suppose a maximizing chord in that factor joins $a$ to $a+L_j u_j$. For every functional $v$ the width is at least $L_j|v\cdot u_j|$. The centroid support bound

$$
 h_{K_j}(v)\ge w_{K_j}(v)/(d_j+1)
$$

follows by integrating the normalized distance from a support plane. Its upper level at height $s$ contains a copy of scale $1-s$ of the body about the opposite supporting point, giving mean at least $1/(d_j+1)$. Thus the factor contains both points $\pm L u_j/(d_*+1)$ by separation. The product central chord has length at least $2L/(d_*+1)$. Choose the line in just one largest factor and take the first coordinate axis of a standard simplex there. The split construction gives equality. In particular the product gap for lines depends only on the largest factor dimension.

## Finite checks

In the code directory run

```
python -B split-sections.py
node selector-tests.cjs
```

The first program uses dynamic programming over integer dimension allocations and exact fractions to compare 250 split minima with the balanced formula, for $1\le n\le20$ and $2\le m\le n+3$. The second checks the prefix product estimate on 74596 weak compositions of 15 in dimensions two through six. Its moment checks concern the stability proof in the linked article. The minimization over all planes is analytical.
