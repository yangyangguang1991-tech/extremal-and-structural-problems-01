# Second eigenvalues of TP2 kernels and radial Gaussian stability

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W304 · First edition

For a radial event the one-set variation reduces the number of boundary radii to one. A comparison of second eigenvalues supplies the spectral step, and a heat equation determines which of the two tails has the larger score.

## Scope of the combined argument

After a positive diagonal regularization, the smaller kernel already has second eigenvalue strictly above one. A non-strict comparison suffices to transfer that inequality. The equality criterion for the general multiplier is an additional result. Reflection replaces a negative correlation by its absolute value. At zero correlation the two observations are independent and the optimizer is no longer unique.

## Articles and computations

The notation and programs in the main text follow A304. Each article below links to its complete argument, sources and reproduction instructions.

- [A304 · Radial Gaussian noise stability and one-dimensional symmetric sets](../../articles/PC-ESP-01-A304/README.md) · [Full text](../../articles/PC-ESP-01-A304/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A304/code/README.md)
- [A305 · Second eigenvalues of totally positive matrices of order two and spherical kernels](../../articles/PC-ESP-01-A305/README.md) · [Full text](../../articles/PC-ESP-01-A305/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A305/code/README.md)

## Main text

We give a direct single-set proof of the radial noise stability inequality at every correlation with $0<|\rho|<1$. It allows countably many shells at the start of the variation. The argument gives the same result for common gamma shape at least one half.

[Heilman, Conjectures 2 and 3](https://arxiv.org/pdf/1511.00382#page=4) formulates the two-set minimum and the one-set maximum. In Conjecture 2 the first set is symmetric, and symmetry of the second is required only for negative correlation. [Theorem 1.5 and the discussion that follows](https://arxiv.org/pdf/1511.00382#page=5) give the one-dimensional result at small correlation and explain why the full-dimensional ball formulation fails in general already in dimension two. On the line, symmetry about zero and dependence on the radius are equivalent. In higher dimensions the radial restriction excludes angular variation.

## Statement

For jointly standard Gaussian vectors $X,Y$ in dimension $d$ with cross covariance $\rho I_d$, $0<|\rho|<1$, maximize $\Pr(X\in A,Y\in A)$ over radial sets of mass $0<a<1$. Up to null sets the unique maximizer below half mass is the exterior of a centered ball. Above half it is the interior, and at half exactly these two tie. At zero correlation every set scores $a^2$ and at absolute correlation one every radial set scores $a$. The result applies in a fixed projection of any positive rank by taking the marginal pair. For the wider symmetric cylinder question see [Heilman, Conjecture 4](https://stevenheilman.org/~heilman/recentv13.pdf#page=12).

This proof incorporates the orientation argument of [companion note PC-ESP-01-A306](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A306/paper.md) and the spectral calculation of [companion note PC-ESP-01-A305](../../articles/PC-ESP-01-A305/paper.md). The separate two-set proof in [companion note PC-ESP-01-A308](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A308/paper.md) also implies this classification.

## The radial law

We allow real $d\ge1$. Put $p=d/2$, $\rho=e^{-\tau}$ for time $\tau>0$, $\Delta=1-\rho^2$, $\beta=\rho/\Delta$. The marginal density of each radius is

$$
 c(r)=\frac{2^{1-p}}{\Gamma(p)}r^{d-1}e^{-r^2/2},\qquad r>0 .
$$

For $d>1$ take $\omega$ with density proportional to $(1-x^2)^{(d-3)/2}$ on $(-1,1)$. At $d=1$ take equal masses at $\pm1$. Define

$$
 \begin{aligned}
 M_j(z)&=\mathbb E[\omega^j e^{z\omega}],\\
 K_j(r,t)&=\Delta^{-p}\exp[-\rho^2(r^2+t^2)/(2\Delta)]M_j(\beta rt),
                       \qquad j=0,1 .
 \end{aligned}
$$

The joint density of radii $R,T$ is $c(r)c(t)K_0(r,t)$. For integer $d$ this follows by polar coordinates for jointly standard Gaussian vectors with cross covariance $\rho I_d$. A negative correlation has the same radial law by reflection.

For all these $d$, beta integration gives $M_0(z)=\sum_{k\ge0}(z^2/4)^k/[k!(p)_k]$, where $(p)_k=\Gamma(p+k)/\Gamma(p)$. In particular $M_0'=M_1$ and $M_1'=M_0-(d-1)M_1/z$. In the conditional density $q_r(t)=c(t)K_0(r,t)$ the series gives a Poisson mixture. Given $R=r$, draw $N$ of mean $\rho^2r^2/(2\Delta)$ from the Poisson law, then $T^2/2$ from the gamma law of shape $p+N$ and scale $\Delta$. This proves normalization. The unconditional Laplace transform of $R^2/2,T^2/2$ is

$$
            (1+u+v+\Delta uv)^{-p} .
$$

Indeed the conditional transform in $v$ is $(1+\Delta v)^{-p}\exp[-\rho^2r^2v/(2(1+\Delta v))]$, then integrate in $r$. This is the classical bivariate gamma law of Kibble. See [LMoudden and Marchand, Example 1.1](https://www.usherbrooke.ca/mathematiques/fileadmin/sites/mathematiques/documents/Recherche/Publications/Rapports_de_recherche/rr171.pdf#page=2) for the earlier work and a joint mixture representation.

## Two differential identities

The series identities yield

$$
 \begin{aligned}
 \partial_r q_r(t)&=-\rho\,\partial_t[c(t)K_1(r,t)],\\
 \partial_\tau q_r(t)&=c(r)^{-1}\partial_r[c(r)\partial_r q_r(t)] .
 \end{aligned}
$$

For the first identity the derivative on the left divided by $c(t)$ is $\beta t K_1-\rho^2r K_0/\Delta$. For the second, both sides divided by $c(t)$ are

$$
 \left(-\frac{d\rho^2}{\Delta}+\frac{\rho^2(r^2+t^2)}{\Delta^2}\right) K_0
           -\frac{\rho(1+\rho^2)rt}{\Delta^2}K_1 .
$$

All differentiations under integrals at positive time are justified locally by polynomial times Gaussian bounds. In particular $M_j$ and its first two derivatives are bounded by $e^{|z|}$ on the real line, and the product of marginal densities times the exponential kernel decays at least as fast as a polynomial times $\exp[-(r^2+t^2)/(2(1+\rho))]$.

## Which pair of tails is larger?

Use $E_+(a)$ for the exterior of marginal mass $a$ and $E_-(a)$ for the interior, with boundary radii $r_\pm(a)$. For $0<a,b<1$ put

$$
 C_\pm(\tau,a,b)=\Pr(R\in E_\pm(a),T\in E_\pm(b)),\qquad
 j_\pm(a)=c(r_\pm(a)).
$$

We claim $j_+(a)<j_-(a)$ for $0<a<1/2$. This follows from the decreasing density in dimension one. Otherwise $r_\pm'=\mp1/j_\pm$ gives

$$
              j_\pm j_\pm''=-1-(d-1)/r_\pm^2 .
$$

The two functions agree at one half and both vanish in the limit at zero. At a nonpositive interior minimum of $j_--j_+$ its second derivative would be negative since $r_-<r_+$ and $j_-\le j_+$. This proves the claim.

Write $U_\pm(r)=\Pr(T\in E_\pm(b)\mid R=r)$. By the first identity,

$$
 U_\pm'(r)=\pm\rho\,c(r_\pm(b))K_1(r,r_\pm(b)).
$$

The kernel $K_1$ is strictly positive for positive arguments by pairing $\omega$ with $-\omega$. The boundary terms at zero and infinity vanish by $M_1(0)=0$ and Gaussian decay. Integrate the second identity in the first radius over the chosen tail. Since $cU_\pm'$ vanishes at both ends, endpoint differentiation and exchangeability give

$$
 \begin{aligned}
 C_{\pm,a}&=U_\pm(r_\pm(a)),\qquad
 C_{\pm,aa}=\mp U_\pm'(r_\pm(a))/j_\pm(a)<0,\\
 C_{\pm,\tau}&=j_\pm(a)^2C_{\pm,aa}=j_\pm(b)^2 C_{\pm,bb},\\
 C_{\pm,ab}&=K_0(r_\pm(a),r_\pm(b))>0 .
 \end{aligned}
$$

In particular each branch has strictly negative second derivative along a line of constant $a+b$.

Let $D=C_+-C_-$ on the closed triangle $a,b\ge0$, $a+b\le1$. The difference vanishes on the axes. On the diagonal edge use exchangeability and

$$
           C_-(\tau,a,b)=a+b-1+C_+(\tau,1-a,1-b) .
$$

At time zero both probabilities tend to $\min(a,b)$ since $\mathbb E[(R^2/2-T^2/2)^2]=2p\Delta$ by the transform. The continuous marginals and the bound $|\delta a|+|\delta b|$ for changes in either probability give continuity on the closed cylinder over any finite time interval.

At every spatial interior point at least one volume is below one half. If it is $a$, then

$$
       D_\tau-j_+(a)^2 D_{aa}
               =(j_+(a)^2-j_-(a)^2) C_{-,aa}>0 .
$$

The same holds with $b$ if that coordinate is smaller than one half. If $D\le0$ somewhere in the interior at positive time, a nonpositive global minimum up to that time occurs at a spatial interior point of positive time. There $D_\tau\le0$ even at the final time by the left derivative, and $D_{aa},D_{bb}\ge0$. Using the smaller coordinate gives a contradiction. Thus

$$
        \operatorname{sgn}(C_+-C_-)=\operatorname{sgn}(1-a-b)
$$

by complementation. For each $0<s<2$ the function $F_s(a)=\max_\pm C_\pm(\tau,a,s-a)$ is given by one smooth branch on the whole open segment $\max(0,s-1)<a<\min(1,s)$. The branches agree there if $s=1$. In all cases $F_s''(a)<0$.

## Compactness and the crossing points

Use $P$ for the conditional operator, $(Pf)(r)=\int q_r(t)f(t)\,dt$, on the marginal $L^2$ space. The conditional mixture shows that $P$ preserves polynomials in $r^2/2$ of degree at most $j$ with top coefficient multiplied by $\rho^{2j}$. Indeed the gamma moment of order $j$ is $\Delta^j(p+N)_j$, and the leading term of the Poisson moment of order $j$ is the $j$th power of its mean. These polynomials are dense. If $h$ is orthogonal to all of them, its transform against the gamma law with weight $e^{z r^2/2}$ is analytic for $\operatorname{Re} z<1/2$ by Cauchy-Schwarz. All derivatives at zero vanish, so uniqueness of the Fourier transform gives $h=0$. Self-adjointness now makes the orthonormal polynomials eigenvectors with eigenvalues $\rho^{2j}$ for $j\ge0$. In particular $P$ is compact, injective and strictly positive definite.

For $0\le f\le1$, $U=Pf$ extends to an even entire function. Taking absolute values in the angular integral at a complex radius $z$ bounds it by the real transition integral at $\operatorname{Re}z$ times $\exp(\rho^2(\operatorname{Im}z)^2/(2\Delta))$. The same Gaussian envelope on compact sets permits analytic continuation under the integral. If $f$ is nonconstant then $U$ is nonconstant by injectivity. Every real level set is discrete, hence null. At a prescribed mass $a\in(0,1)$ the unique maximizer of $\langle g,U\rangle$ among $0\le g\le1$ of this mass is the indicator of $\{U>\alpha\}$ of that mass. Indeed the distribution has no atoms and $(1_{\{U>\alpha\}}-g)(U-\alpha)\ge0$, strictly wherever the indicators differ from $g$ off the level.

For such a set count only positive radii where $U-\alpha$ changes sign. After filling in or removing isolated contacts the crossings specify the set up to null sets. There are $O(1+L^2)$ crossings up to radius $L$. Divide out a possible finite-order zero at the origin and apply Jensen's formula to the resulting entire function on a circle of radius between $2L$ and $3L$ avoiding zeros. Each zero up to $L$ contributes at least $\log 2$ and the log maximum is $O(1+L^2)$ for $L\ge1$. There is no accumulation at zero.

## Single sets and their second variation

Fix mass $a\in(0,1)$. Maximize $\langle f,Pf\rangle$ over all functions between zero and one of that mass. This convex feasible set is weakly compact in the marginal $L^2$ space since it is bounded, norm closed and convex. Compactness of $P$ gives continuity of the objective for weak convergence on this set, so a maximizer exists. The optimum is strictly greater than $a^2$ since every nonconstant indicator has a nonzero centered part and $P$ is strictly positive definite. A maximizer $f$ satisfies

$$
                \langle g-f,Pf\rangle\le0
$$

for every feasible $g$, by differentiation toward $g$ at zero. The level argument above therefore forces $f=1_A$ with $A=\{U>\alpha\}$ and $U=Pf$.

Order the positive crossings $r_i$ increasingly and give them signs $\sigma_i=+1$ for a rightward exit and $-1$ for an entry. There is at least one, and the signs alternate. We have $U'(r_i)=-\sigma_i|U'(r_i)|$, even at a degenerate crossing. Define

$$
 c_i=c(r_i),\quad D_i=c_i|U'(r_i)|,\quad
 B^{(j)}_{il}=c_i c_l K_j(r_i,r_l),\qquad j=0,1 .
$$

The matrices are absolutely summable by the crossing count and Gaussian decay. Integration of the first differential identity over $A$ gives

$$
            U'(r)=-\rho\sum_l\sigma_l c_l K_1(r,r_l),\qquad
            B^{(1)}\sigma=\rho^{-1} D\sigma
$$

with $D$ the diagonal matrix of weights $D_i$. A cutoff at a large radius contributes a vanishing endpoint term, and the one at the origin is zero by $M_1(0)=0$. Thus $\sum_i D_i<\infty$.

For a finitely supported real vector $v$ with $\sum_i c_i v_i=0$, move each endpoint by $h\sigma_i c_i v_i$ in probability coordinates $\int_0^r c(t)\,dt$. This preserves the mass exactly and the order for small $|h|$. Let $U_h$ be the potential of the moved set and $S(h)$ its score. Differentiating the endpoints of both integrals gives

$$
 \begin{aligned}
 S'(h)&=2\sum_i c_i v_i U_h(r_i(h)),\\
 \partial_h U_h(r)|_{h=0}&=\sum_l c_l v_l K_0(r,r_l),\\
 0\ge S''(0)/2&=v^\top B^{(0)}v-v^\top Dv .
 \end{aligned}
$$

The last line uses initial radius velocities $\sigma_i v_i$. Only finitely many endpoints move, so no differentiation of a moving infinite sum is needed.

## Excluding several crossings

Assume at least two. If every $D_i$ vanishes, the first two radii already contradict the second variation since the corresponding $B^{(0)}$ principal block is positive definite by the positive diagonal and positive determinant proved below. Otherwise let $a_+,a_-$ be the two sign-class indicators, and write

$$
     C=a_+^\top B^{(1)}a_->0,\qquad D_\pm=a_\pm^\top D a_\pm .
$$

By the boundary identity with $\sigma=a_+-a_-$, the restriction of $B^{(1)}-D$ to these two vectors is

$$
 \begin{pmatrix}
 C+(\rho^{-1}-1)D_+&C\\ C&C+(\rho^{-1}-1)D_-
 \end{pmatrix}.
$$

This is positive definite since $D_++D_->0$. Absolute convergence permits truncation to sufficiently many initial crossings preserving positive definiteness. All matrices in what follows are restricted to that finite list. For small $\delta>0$ subtracting $\delta I$ still leaves two positive directions. By congruence with $L=(D+\delta I)^{-1/2}$ this implies $\lambda_2(LB^{(1)}L)>1$.

The comparison below applies with the same positive diagonal factors $L_{ii}c_i\Delta^{-p/2}\exp[-\rho^2r_i^2/(2\Delta)]$ for each kernel. Thus $\lambda_2(LB^{(0)}L)>1$ as well. Undoing the congruence, $B^{(0)}-D$ is positive on a two-dimensional subspace. The single constraint $\sum_i c_i v_i=0$ leaves a nonzero vector there, a contradiction. The argument accommodates any zero derivatives without dividing by them.

Thus exactly one boundary remains. The heat comparison at $a=b$ chooses the exterior below half and the interior above half, with both optimal at half.

## Proof of the spectral comparison

For the classical Gantmacher-Krein theory see [Pinkus, Chapter 5](https://www.cambridge.org/core/books/abs/totally-positive-matrices/eigenvalues-and-eigenvectors/934B1F09D83484611D468626096798B9). We give the compound-matrix argument we need, which uses minors only up to order two.

## The two singular vectors

Let $K$ have at least two rows and two columns, positive entries and strictly positive ordered minors of order two. Perron-Frobenius applied to its two Gram matrices gives a simple leading singular value $s_1$ and matched positive unit vectors $u_1,v_1$. The second exterior power of $K$ also has positive entries, indexed by increasing pairs. The singular value decomposition shows that the largest singular value there is $s_1s_2$, with all pairwise products of distinct indices in the list of singular values. Thus $s=s_2>0$ is simple. For matched unit vectors $u,v$,

$$
              Kv=su,\qquad K^\top u=sv .
$$

The matched leading vectors $u_1\wedge u,v_1\wedge v$ have all coordinates strictly of one sign, the same sign on both sides. We can therefore choose $u,v$ so that both $u_i/(u_1)_i$ and $v_j/(v_1)_j$ are strictly decreasing. Orthogonality forces a positive part followed by a negative part on each side, with at most one intervening zero.

## The multiplier and its effect on the second singular value

Let $B$ satisfy these same conditions, of size $m\times n$ with $m,n\ge2$. Let $H$ be nonincreasing in each index and have nonnegative adjacent mixed differences

$$
       H_{ij}-H_{i+1,j}-H_{i,j+1}+H_{i+1,j+1}\ge0\qquad(i<m,\ j<n).
$$

For $A_{ij}=\exp(H_{ij}) B_{ij}$ we claim

$$
             s_2(A)\ge\exp(H_{mn})s_2(B),
$$

strictly if $H$ is nonconstant. Along $K_{ij}=\exp(\theta H_{ij})B_{ij}$, $0\le\theta\le1$, every ordered minor of order two remains positive. Indeed the condition is a strict mixed difference inequality for the entrywise logarithm on a rectangle, and the corresponding difference of $H$ is a sum of adjacent differences.

Let $p$ retain just the first $k$ entries of $u$, and $q$ the first $l$ entries of $v$, setting all others to zero. We show $Q_{kl}=p^\top Kq>0$ for every nonempty pair of prefixes. This holds if both are nonnegative. If $p\ge0$ and $q$ contains a negative entry, then $v-q\le0$, so

$$
           p^\top Kq\ge p^\top Kv=s\|p\|^2>0 .
$$

The transposed case follows in the same way. If both prefixes contain negative entries, put $p=a-b$ and $q=c-d$, with $a=u_+$, $c=v_+$ and $b,d\ge0$. The positive parts are themselves prefixes. Hence $a^\top Kq>0$ and $p^\top Kc>0$. The ratios

$$
           r_i=\frac{(Kq)_i}{(Kc)_i}=1-\frac{(Kd)_i}{(Kc)_i}
$$

are nonincreasing. Cross multiplication gives a nonnegative weighted sum of ordered second minors since the support of $c$ precedes that of $d$. Let $r_*$ be the value at the last index of the support of $a$. If $r_*\le0$ then $b^\top Kq\le0$, which suffices. Otherwise $(a_i-b_i)r_i\ge(a_i-b_i)r_*$, so multiplication by $(Kc)_i$ and summation give $Q_{kl}\ge r_*p^\top Kc>0$.

Adjoin a final row and column of zeros to $H$ and call the resulting adjacent mixed differences $h_{kl}$ for $k\le m,l\le n$. All except possibly $h_{mn}=H_{mn}$ are nonnegative, and $H_{ij}=\sum_{k\ge i,l\ge j}h_{kl}$. By simplicity the positive singular value has local differentiable normalized singular vectors, for example by the symmetric block dilation. Differentiate $Kv=su$ and multiply by $u^\top$. The unit norms cancel the vector derivatives, giving

$$
          s'=u^\top K'v=\sum_{kl}h_{kl}Q_{kl}\ge H_{mn}s .
$$

For nonconstant $H$ at least one other difference is positive. Integration proves the assertion, including equality exactly for constant $H$.

## The two spherical averages

For real $d>1$ let $\omega$ have density proportional to $(1-x^2)^{(d-3)/2}$ on $(-1,1)$, and for $d=1$ put equal masses at $\pm1$. In integer dimension this is the first coordinate of a uniform sphere point by polar integration. Put

$$
 M_j(z)=\mathbb E[\omega^j e^{z\omega}],\quad j=0,1,\qquad
 w(z)=M_1(z)/M_0(z)\qquad(z>0).
$$

Both $\log M_j(e^v)$ are strictly convex in $v$. Their second derivatives are variances of the exponents under the normalized terms of their power series, each with at least two positive terms. We need that $H(v)=-\log w(e^v)$ is positive, strictly decreasing and strictly convex. The ratio is $I_{d/2}(z)/I_{d/2-1}(z)$ by the power series for modified Bessel functions. For context on Riccati comparisons for these ratios see [Segura](https://arxiv.org/abs/2105.02524). Here is a direct proof.

The exponential tilt has mean $0<w<1$ and strictly positive variance $w'$. Beta integration, or direct inspection at $d=1$, gives the even moment ratio $(2j+1)/(2j+d)$ from order $2j$ to $2j+2$. Consequently

$$
 \begin{aligned}
 M_0''+(d-1)M_0'/z&=M_0,\qquad w'=1-w^2-(d-1)w/z,\\
 \eta&=zw'/w,\qquad D=d-1,\qquad \eta+D=z(1/w-w),\\
 L&=z(1/w+w)=\sqrt{4z^2+(\eta+D)^2},\\
 z\eta'&=\eta+D-\eta L .
 \end{aligned}
$$

Near zero the analytic expansion $\eta=1-2z^2/[d(d+2)]+O(z^4)$ gives $\eta'<0$. At a first zero of this derivative differentiation would give $z\eta''=-4z\eta/L<0$, impossible on arrival from negative values. Thus $H'=-\eta(e^v)<0$ and $H''>0$.

Take strictly increasing positive lists $r_i,t_j$ of length at least two each, arbitrary positive weights $a_i,b_j$, and $\beta>0$. Then the matrices

$$
                K^{(l)}_{ij}=a_i b_j M_l(\beta r_i t_j),\quad l=0,1,
$$

have strictly positive ordered second minors by log convexity in the log argument. The log ratio is $H(\log\beta+\log r_i+\log t_j)$, with the required monotonicity and mixed differences by convexity. At the largest pair of indices it is still positive. It follows that

$$
                  s_2(K^{(0)})>s_2(K^{(1)})>0 .
$$

## The symmetric case

If $K$ is symmetric, its largest eigenvalue is positive and simple with largest modulus, by Perron-Frobenius. Its second exterior power has positive entries, so the product of the top eigenvalue with the next eigenvalue in modulus must also be positive and simple. Thus the second algebraic eigenvalue is positive and equals the second singular value. This does not require positive definiteness. In particular, for symmetric $B,H$ satisfying the hypotheses,

$$
               \lambda_2(A)\ge e^{H_{mm}}\lambda_2(B)>0
$$

with equality exactly for constant $H$. Taking $t_i=r_i,b_i=a_i$ gives the strict second-eigenvalue comparison for the two spherical kernels. Simultaneous congruence by a positive diagonal matrix leaves the assumptions unchanged.

## Scope of computation

In the code directory, **node 157S-verify.cjs** tests integer matrices $K_{ij}=(e+1+ij)^p$, indexed from one. A vector $u$ with one sign change has $u_i(Ku)_i>0$ by construction and direct check. With $D_{ii}=(Ku)_i/u_i$, the normalized matrix $D^{-1/2}KD^{-1/2}$ has eigenvector $D^{1/2}u$ at one. The program finds exactly one eigenvalue above one by counting positive pivots of a congruent form for $K-D$. Thus the prefix sums of $u_i K_{ij}u_j$ test the indicated second vector. It repeats the inertia test after multiplying entries by $2+(m+1-i)(m+1-j)$, and checks the moment recurrence in dimensions one through sixty. These checks only illustrate the argument.

## Attribution within the study

**A304 and A305.** The comparison of second eigenvalues for kernels with positive ordered second minors enters the one-set radial proof. The spherical estimate also applies to nonintegral dimensions.
