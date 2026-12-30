# Extremal radial pairs and the quantitative orientation penalty

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W311 · First edition

The equality characterization and a two-factor orientation expansion enter a dimension-free estimate of the deficit. One event is assumed radial.

## Scope of the combined argument

Interchanging the events also interchanges their masses. A local quadratic loss in distance to an extremizer does not determine which orientation prevails away from it. Uniformity requires the stated compact interior range and separation from absolute correlation one.

## Articles and computations

The notation and programs in the main text follow A311. Each article below links to its complete argument, sources and reproduction instructions.

- [A311 · Dimension-free quantitative rigidity for radial pairs and a quadratic exponent](../../articles/PC-ESP-01-A311/README.md) · [Full text](../../articles/PC-ESP-01-A311/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A311/code/README.md)
- [A308 · Extremal radial pairs for Gaussian and bivariate gamma laws](../../articles/PC-ESP-01-A308/README.md) · [Full text](../../articles/PC-ESP-01-A308/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A308/code/README.md)
- [A310 · Dimension dependence of orientation differences and bivariate quantile asymptotics](../../articles/PC-ESP-01-A310/README.md) · [Full text](../../articles/PC-ESP-01-A310/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A310/code/README.md)

## Main text

We bound the deficit in the two-set Gaussian problem with one radial event. Near a winning pair the loss controls squared symmetric difference. A competing orientation requires a further term of order $|1-a-b|/\sqrt d$ after normalization. Both orders are sharp.

[Heilman, Conjectures 2 and 3](https://arxiv.org/pdf/1511.00382#page=4) formulates the two-set minimum and the one-set maximum. In Conjecture 2 the first set is symmetric, and symmetry of the second is required only for negative correlation. [Theorem 1.5 and the discussion that follows](https://arxiv.org/pdf/1511.00382#page=5) give the one-dimensional result at small correlation and explain why the full-dimensional ball formulation fails in general already in dimension two. On the line, symmetry about zero and dependence on the radius are equivalent. In higher dimensions the radial restriction excludes angular variation.

## The deficit estimate

Fix $0<\varepsilon<1/2$, $0<s_0<1$. Let $X,Y$ be jointly standard Gaussian vectors of dimension $d\ge1$, with cross covariance $\rho I_d$, and set $s=\rho^2\in(0,s_0]$. Let $A$ be radial and $B$ arbitrary with masses $a,b\in[\varepsilon,1-\varepsilon]$. Write $E_+,E_-$ for exterior and interior balls indexed by mass. Define

$$
 \begin{aligned}
 J(A,B)&=\Pr(X\in A,Y\in B),\qquad
 C_\sigma=J(E_\sigma(a),E_\sigma(b)),\quad C_*=\max(C_+,C_-),\\
 d_\sigma^2&=\gamma_d(A\triangle E_\sigma(a))^2+
                  \gamma_d(B\triangle E_\sigma(b))^2,\\
 \ell_+&=(a+b-1)_+/\sqrt d,\qquad
 \ell_-=(1-a-b)_+/\sqrt d .
 \end{aligned}
$$

Then some $c>0$ depending only on $\varepsilon,s_0$ satisfies

$$
          C_*-J(A,B)\ge c s\min_{\sigma\in\{+,-\}}
                                    (d_\sigma^2+\ell_\sigma).
$$

For a minimum apply this to the complement of $B$. The estimate is uniform as correlation tends to zero, as the sum of volumes passes through one and as dimension grows. The constant is qualitative and we make no assertion of uniformity near unit correlation.

For independent use, the next sections give the exact optimization of [companion note PC-ESP-01-A308](../../articles/PC-ESP-01-A308/paper.md) and the expansion of [companion note PC-ESP-01-A310](../../articles/PC-ESP-01-A310/paper.md). The quantitative proof starts with the common probability interval.

## Extremal pairs

Let $R,T$ be the lengths of two standard Gaussian vectors in $\mathbb R^d$ with jointly Gaussian law and cross covariance $\rho I_d$, where $0<|\rho|<1$. Write $E_+(a)$ and $E_-(a)$ for the exterior and interior tails of mass $a$. Fix $0<a,b<1$. Among pairs $A,B$ of events in the respective vectors with these probabilities, require only that $A$ depend on the length. Then the entire list of extremizers of the joint probability, up to null sets, is

$$
 \begin{array}{c|c|c}
   &\text{condition}&(A,B)\\ \hline
 \text{maximum}&a+b\le1&(E_+(a),E_+(b))\\
 \text{maximum}&a+b\ge1&(E_-(a),E_-(b))\\
 \text{minimum}&a\le b&(E_+(a),E_-(b))\\
 \text{minimum}&a\ge b&(E_-(a),E_+(b)).
 \end{array}
$$

Both rows of a given type apply at equality. At zero correlation every pair has value $ab$. At $|\rho|=1$ the bounds are $\max(0,a+b-1)$ and $\min(a,b)$ by intersection, attained by the indicated pairs without a uniqueness assertion.

It suffices to take positive correlation by reflecting the first vector. Conditional on the second vector, the probability of $A$ depends only on its length. Thus replacing $1_B$ by its conditional mean given that length preserves the objective. We prove the table for the larger class of all functions of the two radii valued in $[0,1]$, maximizing or minimizing their expected product with the means fixed. An indicator conditional mean forces the original indicator to coincide with it almost surely. The same reduction works when the first event depends only on the length of a projection onto a fixed nonzero subspace, using its dimension. We prove the result also for the real parameter radial law defined below.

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

## One constraint for two moving volumes

Write $\mu$ for the marginal law. Fix $s\in(0,2)$ and maximize

$$
        \mathcal D(f,g)=\langle f,Pg\rangle-F_s\left(\int f\,d\mu\right)
$$

over $0\le f,g\le1$ with $\int(f+g)\,d\mu=s$. The feasible set is weakly compact in $L^2(\mu)^2$ by boundedness, convexity and norm closure. Compactness of $P$ makes the objective weakly continuous on it. The two endpoints in volume give zero difference and the preferred same-direction pairs also give zero. At interior volumes $a,b$ one has $F_s(a)>ab$ since the first tail indicator and the conditional probability of the second are monotone in the same direction, the latter strictly. This follows by writing twice the covariance as the expected product of differences on independent copies.

It is enough to show that any maximizer with interior volumes is a pair of single tails in the same direction. Then the maximum difference must be zero, and every equality pair at fixed volumes must itself be such a maximizer. Neither function can be constant at an interior maximizer by the strict covariance. Optimizing separately at fixed masses forces both to be indicators of upper level sets of the other potential by the preceding argument. Write $f=1_A$, $g=1_B$, $U=Pg$, $V=Pf$. If either set has a single positive crossing, the strict derivative sign of its conditional probability forces the other set to be a single tail with the same orientation.

Suppose instead there are at least two crossings on each side. Denote them in increasing order by $r_i,t_j$ respectively, with signs $\epsilon_i,\eta_j$ equal to $+1$ for a rightward exit and $-1$ for an entry. Each list alternates. Define

$$
 \begin{aligned}
 p_i&=c(r_i),\qquad q_j=c(t_j),\qquad B^{(l)}_{ij}=p_i q_j K_l(r_i,t_j),\\
 D_i&=p_i|U'(r_i)|,\qquad E_j=q_j|V'(t_j)| .
 \end{aligned}
$$

Use $D,E$ also for the diagonal matrices of these weights. Both kernel matrices have absolutely summable entries by the crossing count and the Gaussian bound on the joint density, since $0<K_1<K_0$ at positive radii. The derivatives at the crossings satisfy $U'(r_i)=-\epsilon_i|U'(r_i)|$ and $V'(t_j)=-\eta_j|V'(t_j)|$, allowing zero derivatives. Thus

$$
             B^{(1)}\eta=\rho^{-1}D\epsilon,\qquad
             (B^{(1)})^\top\epsilon=\rho^{-1} E\eta .
$$

Indeed integrate $\partial_r q_r(t)=-\rho\,\partial_t[c(t)K_1(r,t)]$ over the intervals of $B$. At $r_i$ each endpoint contributes $-\rho\eta_j c(t_j)K_1(r_i,t_j)$ to $U'$. A truncation endpoint at infinity contributes zero in the limit, and so does the origin. Exchange the roles to get the second identity. Both diagonal sums are therefore finite.

## The second variation

In probability coordinates $u(r)=\int_0^r c(t)\,dt$ move the endpoints by

$$
              h\epsilon_i p_i v_i,\qquad h\eta_j q_j w_j ,
$$

where $v,w$ have finite support. For small $|h|$ the order is unchanged and the two mass changes are exactly $h\,p^\top v$ and $h\,q^\top w$, with $p,q$ here denoting the weight vectors. Differentiate the joint probability in each endpoint. Its derivative is the sum of $p_i v_i U_h(r_i(h))$ and $q_j w_j V_h(t_j(h))$ over their indices, with potentials of the moved sets. Differentiating the evaluation points, of initial speeds $\epsilon_i v_i,\eta_j w_j$, gives the two negative diagonal terms below. Differentiating the other set in each potential gives the same mixed term twice, since in probability coordinates the density is $K_0$. Consequently maximality gives

$$
 \begin{aligned}
 Q_l(v,w)&=2v^\top B^{(l)}w-v^\top Dv-w^\top Ew,\\
 Q_0(v,w)&\le F_s''(a)(p^\top v)^2\le0\quad
                \text{if }p^\top v+q^\top w=0 .
 \end{aligned}
$$

## Two positive directions

For $Q_1$ give every positive sign on both sides the value $x$ and every negative sign the value $y$. Let $D_+,D_-$ be the corresponding totals of the diagonal weights from both sides, and put $L=\sum_{\epsilon_i\ne\eta_j}B^{(1)}_{ij}>0$. The two boundary identities give

$$
     Q_1=(\rho^{-1}-1)(D_+ x^2+D_- y^2)+L(x+y)^2 .
$$

For example twice the sum over the positive-positive block minus $L$ is $\rho^{-1}D_+$. If $D_++D_->0$, this quadratic form in two variables is positive definite. Truncate both sign lists to long finite prefixes. All three coefficients converge absolutely, so positive definiteness persists for some finite truncation. No infinite vector needs to be in $\ell^2$. On that truncation add $\delta I$ to each diagonal for small enough $\delta>0$, preserving the two positive directions. Write $R_0=(D+\delta I)^{-1/2}$ and $T_0=(E+\delta I)^{-1/2}$. By congruence the resulting form is represented by

$$
 \begin{pmatrix} -I&R_0 B^{(1)}T_0\\ T_0(B^{(1)})^\top R_0&-I\end{pmatrix}.
$$

Its positive inertia is the number of singular values of $R_0 B^{(1)}T_0$ above one by the singular value decomposition. Thus the second is above one. The kernel comparison proved below applies after this scaling, because all factors outside $M_l$ split into a positive row factor and a positive column factor. Hence

$$
                s_2(R_0 B^{(0)}T_0)>s_2(R_0 B^{(1)}T_0)>1 .
$$

Undoing congruence and the diagonal penalty shows that $Q_0$ is positive definite on some two-dimensional subspace. If instead all diagonal terms vanish, take two crossings on each side. The comparison below gives two positive singular values of the corresponding $B^{(0)}$, so the block matrix with zero diagonal blocks again has two positive eigenvalues.

Such a subspace contains a nonzero vector satisfying the single linear constraint on the sum of volumes. This contradicts the second variation. The maximizers must therefore have one boundary on each side. The heat equation comparison gives exactly the two maximum rows. Complementing the second event changes the volume sum to $a+1-b$ and subtracts the score from $a$, giving the minimum rows.

## Proof of the kernel comparison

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

## A smooth extension in the dimension parameter

Use $\Phi,\varphi$ for the standard normal distribution function and density. For $0\le s\le s_0<1$ let $g_s$ be the bivariate normal density with standard marginals and correlation $s$. Write $x=\Phi^{-1}(1-a),y=\Phi^{-1}(1-b)$ and $G_s(a,b)$ for the joint probability above these thresholds. For $h\ne0$ take $p=1/(4h^2)$ and the Kibble pair $G,G'$ with transform $[1+u+v+(1-s)uv]^{-p}$. Put

$$
   Q_h=2h(G-p),\quad Q_h'=2h(G'-p),\quad
   C(h,a,b,s)=\Pr(Q_h>q_h(a),Q_h'>q_h(b)),
$$

where $q_h$ denotes the upper marginal quantile. Take the limiting normal pair at $h=0$. At $h=h_d=(2d)^{-1/2}$ these are the standardized squared Gaussian radii for coordinate correlation of absolute value $\sqrt s$, and at $-h_d$ both are reflected. Thus $C(h_d)$ is the exterior probability and $C(-h_d)$ the interior probability, at fixed volumes.

For real frequencies $u,v$ the log characteristic function is

$$
 D=1-2ih(u+v)-4(1-s)h^2uv,\qquad
 K=\frac{-ih(u+v)-\frac12\log D}{2h^2},
$$

with the logarithm continued from zero. Use the real roots $\alpha,\beta$ of the quadratic with sum $u+v$ and product $(1-s)uv$. Reality follows from $(1-s)(u-v)^2+s(u+v)^2\ge0$. Set $P_j=\alpha^j+\beta^j$. Then

$$
 \begin{aligned}
 K&=-P_2/2-\tfrac{2i}{3}hP_3+h^2P_4+O_{u,v}(h^3),\\
 |D|^2&=(1+4h^2\alpha^2)(1+4h^2\beta^2)
         \ge1+4h^2(1-s_0)(u^2+v^2).
 \end{aligned}
$$

For $|h|\le h_0$ the modulus $|D|^{-1/(4h^2)}$ of the characteristic function is bounded by

$$
           (1+4h_0^2(1-s_0)(u^2+v^2))^{-1/(8h_0^2)}
$$

by monotonicity of $\log(1+x)/x$. Taylor's integral remainder in $h$ after the linear term in $\log D$ cancels $h^{-2}$ in $K$. Its fixed finite derivatives in $h,s,u,v$ have polynomial bounds, since the integrand is rational with denominators powers of $D$ at intermediate scales, where $|D|\ge1$. Thus for any prescribed finite number of derivatives and polynomial weights one can choose $h_0$ small enough for integrability. Fourier inversion and integration by parts in frequency give uniform spatial decay to any prescribed finite order for the required density derivatives. This justifies integrated Taylor expansions and their differentiated forms, including right derivatives at $s=0$. The same proof works for either marginal. On compact volume intervals inside $(0,1)$ the limiting density is bounded away from zero near the quantiles, so the implicit function theorem gives the corresponding quantile derivatives.

## The first coefficient

At zero scale the $h$ derivative of the joint density is

$$
 -\tfrac23(\partial_x^3+\partial_y^3+
               3s\partial_x^2\partial_y+3s\partial_x\partial_y^2)g_s .
$$

The marginal derivative is $-2\varphi'''/3$, so differentiating the upper quantile relation gives $\partial_h q_h(a)|_0=2(x^2-1)/3$. After removing a factor $2/3$, the pure $x$ term in the joint probability, including the moving threshold, is

$$
 \int_y^\infty[\partial_{xx}g_s(x,v)-(x^2-1)g_s(x,v)]\,dv
                     =-sxg_s(x,y)+s\partial_xg_s(x,y).
$$

Use $\partial_x g_s=-xg_s-s\partial_y g_s$ twice. Add the exchanged term and the mixed contribution $-3s(\partial_x+\partial_y)g_s$ to get

$$
       \partial_h C(0,a,b,s)=\tfrac23s\frac{1-s}{1+s}(x+y)g_s(x,y) .
$$

## Size of the orientation difference

For $s=\rho^2\in(0,s_0]$, $s_0<1$, and $a,b\in[\varepsilon,1-\varepsilon]$, $0<\varepsilon<1/2$, let $C_{d,\pm}$ denote the same-direction pair probabilities above, using the exterior for $+$ and the interior for $-$. Uniformly as $d\to\infty$,

$$
 C_{d,+}-C_{d,-}
  =\frac{4h_d}{3}s\frac{1-s}{1+s}(x+y)g_s(x,y)
        +O_{\varepsilon,s_0}(s h_d^3|1-a-b|).
$$

For every $d\ge1$ there are matching upper and lower bounds

$$
      |C_{d,+}-C_{d,-}|\asymp_{\varepsilon,s_0}
            s\,|1-a-b|/\sqrt d .
$$

For the expansion, subtract $2h\partial_h C(0,a,b,s)$ from $C(h)-C(-h)$. Taylor's theorem gives $O(h^3)$ also after one derivative each in $s,b$. The remainder vanishes at $s=0$ by independence and at $b=1-a$ by complementation and exchangeability, since then $x+y=0$. Integrate its mixed derivative from $0$ and $1-a$ to obtain both small factors. The bivariate normal density is bounded below on the compact ranges and $|x+y|\asymp_\varepsilon |1-a-b|$ by the normal quantile derivative. This proves the bounds for large $d$.

## Small correlation at bounded dimension

For fixed $d$ the quotient $(C_{d,+}-C_{d,-})/s$ extends smoothly to $s=0$ with the needed volume derivatives. In the radial kernel use its even series in $\rho$ near zero with the Gaussian bounds on compact correlation intervals. Write $p=d/2$ and let $u_\pm(a)$ be the upper and lower gamma quantiles for shape $p$ with density $f_p$. Set

$$
               T_\pm(a)=u_\pm(a) f_p(u_\pm(a))/\sqrt p .
$$

Expanding $K_0$ at zero gives first coefficient in $s$ equal to the product of the standardized squared radii $(r^2/2-p)/\sqrt p$ and $(t^2/2-p)/\sqrt p$. Integrating by parts gives the tail projections $T_+$ and $-T_-$. Thus $\partial_s C_{d,\pm}|_0=T_\pm(a)T_\pm(b)$.

Let $W=T_+' T_- -T_+ T_-'$. Differentiation gives $T_\pm'=\pm(u_\pm-p)/\sqrt p$, $T_\pm T_\pm''=-u_\pm/p$, and

$$
             pW'=-u_+ T_-/T_++u_- T_+/T_-<0\qquad(0<a<1/2).
$$

Indeed $T_\pm/\sqrt{u_\pm}$ is proportional to $j_\pm$ above. Moreover $W(0+)=0$ as $T_\pm\to0$, $T_-'$ stays bounded, $T_-=O(a)$ and $a u_+\to0$ by integrability of the gamma variable. Hence $R=T_+/T_-$ has strictly negative derivative through half volume and then throughout $(0,1)$ by $R(1-a)=1/R(a)$. The difference of the two products is

$$
              T_-(a)T_-(b)R(a)[R(b)-R(1-a)] .
$$

Dividing by $1-a-b$ gives a strictly positive continuous extension. By compactness the estimates therefore persist for small positive $s$, including across the line $a+b=1$ using the continuous volume derivative.

## The other boundary at bounded dimension

It remains to handle a compact positive time interval $\tau\in[\tau_0,T]$ away from zero, with $\rho=e^{-\tau}$. The upper bound follows from bounded volume derivatives and vanishing difference on the line. For the lower bound use the triangle $a,b\ge\varepsilon/2$, $a+b\le1$ and start at $\tau_0/2$. Write $D=C_{d,+}-C_{d,-}$. On the side $a\le b$ we have

$$
            D_\tau-j_+(a)^2 D_{aa}\ge c(1/2-a)
$$

for some $c>0$. Indeed $-C_{-,aa}$ is uniformly positive there, and $j_-^2-j_+^2$ has a simple zero at one half. To see simplicity, the median radius strictly exceeds the mode $m=\sqrt{d-1}$. This is immediate at $d=1$, and otherwise

$$
 \log\frac{c(m+z)}{c(m-z)}
            =(d-1)\log\frac{m+z}{m-z}-2mz>0\quad (0<z<m)
$$

by the power series, with extra mass to the right. The density derivative is negative at the median and the two quantiles move in opposite directions.

Choose a smooth cutoff $\zeta$ between zero and one, zero at $\varepsilon/2$ and one on $[\varepsilon,1]$. Set $P=(\tau-\tau_0/2)(1-a-b)\zeta(a)\zeta(b)$. For $a\le b$,

$$
               |P_\tau-j_+(a)^2 P_{aa}|\le C(1/2-a) .
$$

Indeed $1-a-b\le2(1/2-a)$ and the spatial derivative terms without this factor occur only at $a\le\varepsilon$. Interchange the variables when $b<a$. The same minimum argument as in the heat comparison gives $D-\delta P\ge0$ for small $\delta>0$ since $P$ vanishes on the spatial and initial boundaries. Restrict to the original volumes and times, then use complements on the other side. This completes the proof for the remaining dimensions. The bounded-dimension argument is uniform also on compact real $d$ intervals in $[1,\infty)$ by continuity of the series, density, quantiles and their derivatives on the indicated compact ranges.

## Compact operators on a common probability interval

Use lower marginal quantile coordinates $U,V$ of the two radii, so the marginals are uniform on $(0,1)$. Write $f(U)=1_A(X)$ and $g(V)=\mathbb E[1_B(Y)\mid V]$. This replacement preserves $J$ as explained above. Each symmetric difference becomes exactly the $L^1$ distance from the corresponding interval indicator, since that indicator is constant at each radius. Allow both functions to range over $[0,1]$. Denote the conditional operator in these coordinates by $P_{d,s}$, and the projection onto constants by $\Pi_0$. The polynomial argument above gives

$$
 H_{d,s}=\frac{P_{d,s}-\Pi_0}{s}
     =\sum_{j\ge1}s^{j-1} e_{d,j}\otimes e_{d,j},
       \qquad \frac{J-ab}{s}=\langle f,H_{d,s}g\rangle ,
$$

where $e_{d,j}$ is the degree $j$ orthonormal polynomial with positive leading coefficient for the standardized squared radius, evaluated at its quantile. At $s=0$ keep just $j=1$. Include $d=\infty$ by taking standard normal quantiles and orthonormal Hermite polynomials. This is the analogous centered operator for a bivariate standard normal with correlation $s$, by conditional Gaussian polynomial moments.

The operators are positive semidefinite and compact, and the family is compact in operator norm. Indeed standardization of the gamma transform gives convergence of every fixed moment to its normal counterpart as $d\to\infty$, by expansion of the moment generating function near zero. The quantiles converge pointwise by distributional convergence and strict increase of the limiting distribution function. Higher moment bounds give $L^2$ convergence of every fixed power by uniform integrability. Gram-Schmidt yields convergence of each $e_{d,j}$. The operator norm after removing the first $m$ summands is at most $s_0^m$, proving continuity on the compactified parameter set.

For $|q|\le1$ and $\|q\|_1\le m$ it follows that $\langle q,H_{d,s}q\rangle=o(m)$ uniformly as $m\downarrow0$. Indeed $q/\sqrt m$ is bounded in $L^2$ with vanishing $L^1$ norm, hence tends weakly to zero by density of bounded tests. Pass to an operator-norm convergent subsequence and use compactness of its limit.

## Control near the two endpoints of the events

On any $I=[\alpha,1-\alpha]$ inside $(0,1)$ the kernels of $H_{d,s}$ are uniformly bounded and equicontinuous on $I^2$. The kernel of $P_{d,s}$ is the joint density divided by the product of its marginals at the two quantiles. The Fourier estimates above give local uniform convergence with one $s$ derivative to the normal limit, with marginal densities separated from zero. For fixed finite dimension the radial series in $\rho$ is even and analytic. Subtracting the constant kernel at zero and dividing by $s$ therefore preserves the assertion, by integrating the $s$ derivative.

Write $e_+(b)=1_{\{u>1-b\}}$, $e_-(b)=1_{\{u<b\}}$. The function $H_{d,s}e_\sigma(b)$ is monotone in the same direction as the indicator. Its absolute derivative on $I$ is bounded above and bounded away from zero uniformly for $b$ in the stated volume range. To see this for finite $d,s>0$, use $\rho=\sqrt s$, let $r$ be the radius at $u$ and $R$ the radius of the endpoint at quantile $v$. The absolute derivative from the heat calculation is

$$
        \frac{c(R)}{c(r)} K_0(r,R)\frac{w_d(\rho rR/(1-s))}{\rho},
        \qquad w_d=M_1/M_0 .
$$

The ratios $r/\sqrt d,R/\sqrt d$ are bounded above and below by positive constants by convergence to one on compact quantile ranges. The radius density is the standardized density times $r\sqrt{2/d}$, so the density ratio has the same bounds. The kernel $K_0$ is uniformly positive and bounded there by convergence and positivity. The calculation with $\eta=zw_d'/w_d$ above gives $z(1/w_d-w_d)\le d$, while the power series gives $M_1(z)\le(z/d)M_0(z)$. Consequently

$$
          \frac{2z}{\sqrt{d^2+4z^2}+d}\le w_d(z)\le z/d ,
$$

which controls the last ratio even at small $\rho$. At $s=0$ take the limit, or use the nonzero projection on the standardized variable. For $d=\infty$ differentiate the ordinary conditional normal probability. The formula becomes the normal density ratio times the normal probability kernel, with final factor one.

## Local comparison in either direction

Set $f_0=e_\sigma(a),g_0=e_\sigma(b)$, $q=f-f_0,r=g-g_0$, with endpoints $u_0,v_0$. Both differences integrate to zero. Put $H=H_{d,s}$ and

$$
       L_q=\int_0^1 |u-u_0|\,|q(u)|\,du,\qquad
       L_r=\int_0^1 |v-v_0|\,|r(v)|\,dv .
$$

Subtract the potential at the endpoint and use the fixed signs of each perturbation on each side. The derivative bound on $[\varepsilon/2,1-\varepsilon/2]$ and monotonicity outside it give

$$
        -\langle q,Hg_0\rangle\ge c_0 L_q,\qquad
        -\langle f_0,Hr\rangle\ge c_0 L_r .
$$

Indeed outside this interval the potential has already changed over length at least $\varepsilon/2$. Since $|q|\le1$ with mass $\|q\|_1/2$ on each side in absolute value, placing this mass next to the endpoint gives $L_q\ge\|q\|_1^2/4$, and likewise for $r$.

Split $q=q_0+q_1$ at distance $\delta<\varepsilon/2$ from $u_0$, with $q_0$ the near part. Write $m=\|q_1\|_1$, so $\delta m\le L_q$. The far self-pairing is $o(m)$ by compactness. Replacing the near kernel by its value at $(u_0,u_0)$ and using $|\int q_0|\le m$ gives

$$
        \langle q_0,H q_0\rangle\le C m^2+\omega(\delta)\|q\|_1^2,
                    \qquad\omega(\delta)\to0 .
$$

Positivity bounds the full self-pairing by twice the sum. Let $\|q\|_1\to0$ first and then $\delta\to0$ to obtain $\langle q,Hq\rangle=o(L_q)$ uniformly. Cauchy-Schwarz for the positive form gives $|\langle q,Hr\rangle|=o(L_q+L_r)$ as both distances vanish. Expanding the score shows

$$
             C_\sigma-J(A,B)\ge c_1 s d_\sigma^2
                         \quad\text{for }d_\sigma\le\delta_0
$$

for some uniform $c_1,\delta_0>0$, even at the less favorable orientation.

## Excluding distant pairs

At all limiting parameters the maximizers of $\langle f,H_{d,s}g\rangle$ at given masses are among the two same-direction indicator pairs. For finite $d,s>0$ use the pair theorem above. At $s=0$ this is a product of projections on a strictly increasing function with zero mean. The extreme projections are attained uniquely by lower and upper intervals, have opposite signs, and only same-sign pairs can maximize the product.

For $d=\infty,s>0$ use the ordinary Gaussian inequality of Borell and the [equality case of Mossel and Neeman, Theorems 1.1 and 1.3](https://arxiv.org/pdf/1210.4126#page=4). To reduce the relaxed problem to sets, an optimizer exists by compactness, and neither function is constant by strict positive covariance of the two upper tails. Each conditional normal average is analytic and nonconstant by Gaussian convolution and injectivity on Hermite polynomials. The same level-set optimization as above forces both to be indicators. On the real line the parallel half-spaces are precisely the two equally oriented pairs of rays.

If the normalized gap had infimum zero with both distances at least $\delta_0$, take a sequence with parameters converging in the compact ranges and $f,g$ converging weakly along a subsequence. The limit is feasible. Operator norm continuity and compactness give convergence of scores. The competitor intervals vary continuously in $L^2$, so the limit pair is optimal, thus a pair of indicators of the same orientation. Weak convergence of functions in $[0,1]$ to an indicator implies strong $L^1$ convergence by integrating on its support and complement. This contradicts the distance constraint. The resulting uniform positive gap suffices away from the two orientations because the proposed penalty is bounded. Near either pair add $C_*-C_\sigma\ge c_2 s\ell_\sigma$ from the orientation estimate to the local comparison. This proves the theorem.

## Sharpness

Keep the second event optimal and exchange adjacent intervals of length $t$ on opposite sides of the first endpoint in quantile coordinates. The symmetric difference is $2t$ and the derivative bounds give a loss comparable to $s t^2$. The other orientation stays a positive distance away as $t\downarrow0$. Thus neither the quadratic exponent nor the small-correlation factor can be improved uniformly. Taking the entire less favorable pair at fixed noncomplementary volumes in growing dimension shows the necessity of the indicated scale of the orientation penalty.

## Attribution within the study

**A308 and A311.** The equality result precedes the distance deficit. The deficit uses compactness, a normal limit and a penalty for choosing the other orientation. One event is radial. The cited Gaussian equality theorem provides the prior case.

**A310 and A311.** The difference between orientations contains two vanishing factors. It controls one term in the estimate. The other terms measure distances to extremal pairs.

## Related material

These articles in the same volume share arguments or background with this study.

- [A313 · Attainment across dimensions for radial pairs and the complementary-volume exception](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A313/paper.md)
- [A314 · Optimal rank and adjacent transitions near complementary volumes](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A314/paper.md)
- [A317 · Radial rearrangement and uniqueness for several events on a Gaussian Markov tree](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A317/paper.md)
- [A318 · Sharp orientation gaps and products of adjacent edge weights on Gaussian trees](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A318/paper.md)
- [A319 · Dimension-free stability on radial Gaussian trees with unequal edge strengths](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A319/paper.md)
- [A320 · Edgewise asymptotics of orientation gaps and the leading term on a three-vertex chain](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A320/paper.md)
- [A321 · Finite optimal dimension on Gaussian trees and weak correlation on three vertices](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A321/paper.md)
