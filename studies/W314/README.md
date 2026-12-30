# Tail widths, finite attainment and neighboring rank switches

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W314 · First edition

Width estimates at fixed gamma shapes lead to finite attainment and a switch law for neighboring ranks near complementary masses.

## Scope of the combined argument

A bounded error in the optimizing rank cannot resolve an integer tie. The switch argument uses an adjacent-rank comparison in addition to the leading divergence. The estimates are uniform for $z$ in a compact interval and $0<s\le s_0<1$, where $s$ is the squared coordinate correlation. At $s=0$ the joint probability is $ab$ for every rank, so no rank is preferred.

## Articles and computations

The notation and programs in the main text follow A314. Each article below links to its complete argument, sources and reproduction instructions.

- [A314 · Optimal rank and adjacent transitions near complementary volumes](../../articles/PC-ESP-01-A314/README.md) · [Full text](../../articles/PC-ESP-01-A314/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A314/code/README.md)
- [A312 · Sharp normal bounds for equal-tail widths of chi distributions](../../articles/PC-ESP-01-A312/README.md) · [Full text](../../articles/PC-ESP-01-A312/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A312/code/README.md)
- [A313 · Attainment across dimensions for radial pairs and the complementary-volume exception](../../articles/PC-ESP-01-A313/README.md) · [Full text](../../articles/PC-ESP-01-A313/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A313/code/README.md)

## Main text

For radial pairs the optimal dimension diverges near complementary masses. We determine its leading constant with bounded absolute error in rank, and locate all sufficiently high adjacent transitions uniformly down to arbitrarily weak nonzero correlation.

## Attainment across dimensions

Fix masses $0<a,b<1$ and squared coordinate correlation $s=\rho^2\in(0,1)$. Let $C_d(a,b,s)$ be the largest joint probability in dimension $d$ when the first event is radial and the second is arbitrary. Equivalently one may fix a projection of rank $d$ for the first event and allow the second to use all coordinates. Let $G_s(a,b)$ be the corresponding joint upper-tail probability for two standard real normal variables with correlation $s$.

We claim $C_d\to G_s$, with the following dichotomy. If $a+b\ne1$, all sufficiently large $d$ give $C_d>G_s$ and the supremum over finite dimensions is attained. If $a+b=1$, every finite $d$ gives $C_d<G_s$, so the supremum equals the limit and is never attained. For the minimum, complementing the second event shows that the only case of nonattainment is $a=b$, when the infimum is $a-G_s(a,1-a)$.

## Ranks near the complementary line

Keep the squared correlation $0<s\le s_0<1$. Complement both sets if necessary to write

$$
       a=\Phi(-z-w),\quad b=\Phi(z-w),\quad w\ge0,\qquad
       K=5-s+(1+s)z^2,\quad h_d=(2d)^{-1/2}.
$$

Here $\Phi,\varphi$ denote the standard normal distribution function and density, and $g=g_s(z,-z)=\exp[-z^2/(1-s)]/(2\pi\sqrt{1-s^2})$. Uniformly on compact $z$ intervals, at $w=0$ the deficit is

$$
        G_s-C_d=\frac{s(1-s)K g}{9(1+s)^2d}+O(s/d^2).
$$

The successive increments $C_{d+1}-C_d$ are eventually positive and have the same coefficient times $1/d^2$, up to $O(s/d^3)$. For $w\downarrow0$ through positive values, any maximizing rank $d_*$ satisfies

$$
 \begin{aligned}
 d_* w^2&=\frac{K^2}{18(1+s)^2}+O(w^2),\\
 d_*(1-a-b)^2&=\frac{2\varphi(z)^2 K^2}{9(1+s)^2}+O(w^2),\\
 \max_d C_d-G_s&=\frac{2s(1-s)g}{K}w^2+O(sw^4).
 \end{aligned}
$$

Every sufficiently large rank occurs. On increasing $w$ at fixed $s,z$, the transition from $d+1$ to $d$ has location and derivative

$$
 \begin{aligned}
 w_d&=\frac{K}{3(1+s)}\bar h_d+O(\bar h_d^3),\qquad
           \bar h_d=(h_d+h_{d+1})/2,\\
 \partial_s w_d&=-\frac{2}{(1+s)^2}\bar h_d+O(\bar h_d^3).
 \end{aligned}
$$

Thus these switches move strictly downward in $w$ with increasing $s$. These conclusions concern the near-complementary regime, with no global ordering asserted for the small ranks.

[Heilman, Conjectures 2 and 3](https://arxiv.org/pdf/1511.00382#page=4) formulates the two-set minimum and the one-set maximum. In Conjecture 2 the first set is symmetric, and symmetry of the second is required only for negative correlation. [Theorem 1.5 and the discussion that follows](https://arxiv.org/pdf/1511.00382#page=5) give the one-dimensional result at small correlation and explain why the full-dimensional ball formulation fails in general already in dimension two. On the line, symmetry about zero and dependence on the radius are equivalent. In higher dimensions the radial restriction excludes angular variation.

The argument includes the pair comparison of [companion note PC-ESP-01-A308](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A308/paper.md), the first-order expansion of [companion note PC-ESP-01-A310](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A310/paper.md), the quantile bound of [companion note PC-ESP-01-A312](../../articles/PC-ESP-01-A312/paper.md) and the median calculation of [companion note PC-ESP-01-A298](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A298/paper.md). The complementary-volume argument starts at the section on complementary thresholds.

The rank argument begins with the quadratic coefficient after the proof of attainment. For the independent interval calculation see [companion note PC-ESP-01-A315](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A315/paper.md).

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

## From the first coefficient to attainment

The optimizing direction and the first coefficient give, with $x=\Phi^{-1}(1-a)$, $y=\Phi^{-1}(1-b)$,

$$
       C_d=G_s(a,b)+\frac{2s(1-s)}{3(1+s)\sqrt{2d}}
                          |x+y| g_s(x,y)+O(d^{-1}) .
$$

Indeed for the interior use negative $h$. For $0<s<1$ and $a+b\ne1$ some finite score exceeds the limit. All sufficiently late scores are smaller, giving attainment. On the complementary line we need a strict finite-rank inequality. We first record a quantile estimate, using $a,b$ temporarily for distances on the positive ray.

## A normal comparison for the width

Let $G$ have the unit-rate gamma law of shape $p\in\{1/2\}\cup[1,\infty)$, and let $x_p$ be its median. Write $a<b$ for quantiles of $\sqrt G$ with equal left and right tails $u=\Phi(-z)$, $z>0$, for the standard normal distribution function $\Phi$ and density $\varphi$. Write $t=b-a$. We prove

$$
           0<\frac{dt}{dz}<\lambda^{-1/2},
 \qquad \lambda=
 \begin{cases}
  1,&p\ge1,\\
  2e^{-2x_{1/2}},&p=1/2 .
 \end{cases}
$$

Hence $t<z/\sqrt\lambda$. For $p=d/2$ this variable is the Gaussian radius divided by $\sqrt2$. The constant one is sharp uniformly over large shapes. Indeed the standardized gamma variable converges in distribution to the standard normal by its moment generating function, and the square root expansion at $p$ gives $t\to z$ at fixed $z$. The constant at shape one half is sharp even for that single shape, by the limit of the derivative at $z=0$.

## Median estimates and the endpoint coefficient

Write $d_p=p-x_p$. By the Chen-Rubin bounds and [Berg and Pedersen, p. 2 and Theorem 3.3 on p. 7](https://arxiv.org/pdf/math/0411282#page=2), together with their [strict convexity theorem](https://arxiv.org/pdf/math/0609442#page=1),

$$
             0<d_p<1/3,\qquad 0<d_p'<1,\qquad d_p''<0 .
$$

For the positivity of $x_p'$ one can also use strict convexity and increase of the median by independent gamma addition. We compare any $p<q$ in $\{1/2\}\cup[1,\infty)$. Define

$$
       e=\frac{d_q-d_p}{x_q-x_p},\qquad
       H_p=\sqrt{2\pi}\,x_p^{p-1/2}\exp(-x_p)/\Gamma(p).
$$

We show $d_p>27/100$, $e<2/25$, $pe<3/20$ and $H_p>H_q$.

First $x_{1/2}<23/100$. At $b=23/100$ the distribution function is bounded below by

$$
       \frac{2\sqrt b}{\sqrt\pi}(1-b/3+b^2/10-b^3/42)>1/2
$$

using the cubic exponential lower bound and $\pi<22/7$. Also $0.693<x_1=\log2<0.7$ by the series $2\sum_{j\ge0}3^{-2j-1}/(2j+1)$. The largest relevant secant slope of $d$ is bounded by its slope from $1/2$ to one. Indeed for $p\ge1$ use the left secant ending at one and concavity, and for $p=1/2$ use $q\ge1$. That slope is less than $0.037/0.5$, so $e<37/463<2/25$. For $p\ge1$,

$$
 p d_p'\le\frac{p}{p-1/2}(d_p-d_{1/2})<2(d_p-27/100).
$$

Thus $pe\le p(1+e)d_p'<(27/25)2(1/3-27/100)<3/20$. At $p=1/2$ the bound follows directly.

The same elementary bounds give $H_{1/2}^2=2\exp(-2x_{1/2})>\pi\log(2)/2=H_1^2$. For continuous $p\ge1$, write $x=x_p$, $d=d_p$, $\psi=\Gamma'/\Gamma$. We use

$$
 \log p-\psi(p)-\frac1{2p}
 =\int_0^\infty e^{-pt}
       \left(\frac1{1-e^{-t}}-\frac1t-\frac12\right)dt<\frac1{12p^2}.
$$

Differentiate both sides of the identity using $\psi'(p)=\sum_{j\ge0}(p+j)^{-2}$ and use the common limit zero at infinity, by log convexity of $\Gamma$ and its unit-step recurrence. The integrand bracket is below $t/12$ since $\coth v<1/v+v/3$ for $v=t/2>0$, obtained by comparing series after multiplying by $v\sinh v$. Consequently

$$
 \begin{aligned}
 x(\log H_p)'&=x[\log(1-d/p)+\log p-\psi(p)]+(d-1/2)(1-d_p')\\
 &<\frac1p[1/12-d(1-d)/2+(1/2-d)p d_p'] .
 \end{aligned}
$$

Here expanding the logarithm gives $x\log(1-d/p)\le-d+d^2/(2p)+d^3/[6p(p-d)]$, and the last term is below $d/(12p^2)$ since $2pd^2<p-d$. The bracket is negative as

$$
 \frac{d(1-d)}2-\frac1{12}-2(1/2-d)(d-27/100)
 =\tfrac32d^2-\tfrac{26}{25}d+\tfrac{14}{75}>0
$$

by its negative discriminant. This proves the endpoint comparisons. In particular $H_p\downarrow1$ along these shapes by Stirling and boundedness of $d_p$.

## The harmonic mean of the endpoint densities

Let $M=p-1/2$, $f(r)=2r^{2M}e^{-r^2}/\Gamma(p)$, $A=f(a)$ and $B=f(b)$. Put

$$
 \begin{aligned}
 H&=\frac{2AB}{A+B},\qquad \alpha=\frac{B}{A+B},\quad
 \beta=\frac{A}{A+B},\quad \delta=\beta-\alpha,\\
 S&=a+b,\qquad v=(b-a)/S .
 \end{aligned}
$$

We have $A>B$ and $bB>aA$. For the first inequality, $AA_{uu}=-2(1+M/a^2)$ and similarly for $B$. For $M>0$ a nonpositive interior minimum of $A-B$ would have negative second derivative, whereas the difference vanishes at both endpoints of $0<u<1/2$. For $M=0$ use the decreasing density. For the second, write $L=aA$, $R=bB$. Direct differentiation gives $L L_{uu}=-4a^2$, $R R_{uu}=-4b^2$. Both tend to zero at $u=0$ and agree at half, and a nonpositive interior minimum of $R-L$ is impossible by the same argument.

Consequently $0<\delta<v<1$. Since $a_u=1/A,b_u=-1/B$,

$$
 \begin{aligned}
 t_z&=2\varphi(z)/H,\qquad a_t=-\alpha,\quad b_t=\beta,\\
 S_t&=\delta,\qquad (ab)_t=S(\delta-v)/2<0 .
 \end{aligned}
$$

In particular $S>2\sqrt{x_p}$ and $ab<x_p$. For $l_x=1+M/x^2$, $g_x=x-M/x$, define

$$
      Z=\alpha g_a+\beta g_b,\qquad w=1-\delta^2,\qquad q=M/(ab).
$$

Since $A_u=-2g_a$, $B_u=2g_b$, differentiating the harmonic mean gives

$$
 \begin{aligned}
 H_{uu}/H&=\alpha A_{uu}/A+\beta B_{uu}/B
            -2\alpha\beta(A_u/A-B_u/B)^2,\\
 F=-HH_{uu}/4&=2(\alpha^3 l_a+\beta^3 l_b)+2wZ^2 .
 \end{aligned}
$$

Also $\delta=\tanh((\log A-\log B)/2)$, hence

$$
 \begin{aligned}
 \delta_t&=w Z,\qquad
 Z=\frac S2[1-q+(1+q)\delta v],\\
 Z_t&=\beta^2 l_b-\alpha^2 l_a+wZt(1+q)/2 .
 \end{aligned}
$$

## A crossing argument and the sharp one-dimensional constant

Write $J=2\sqrt\lambda\,\varphi(\Phi^{-1}(1-u))$, so $JJ_{uu}=-4\lambda$. At $u=1/2$ both first derivatives vanish, and $H/J=H_p/\sqrt\lambda$ by the median calculation. Thus $H>J$ there if $p\ge1$ and equality holds for $p=1/2$. We will prove

$$
                t>0,\quad F\le\lambda\quad\Longrightarrow\quad F_t>0 .
$$

This forces the sublevel region, if nonempty away from zero, to be an initial interval in $t$. On it $H_{uu}-J_{uu}>0$ as long as $H>J$. Going left from half volume, a positive difference therefore cannot decrease. In the equality case $F(0)=1/2+2x_{1/2}<0.96<\lambda$ since $x_{1/2}<23/100$ and $2e^{-2x_{1/2}}>2(1-46/100)$. The second derivative difference is already positive at the center, initiating the strict comparison. On the remaining interval $F>\lambda$ a nonpositive interior minimum of $H-J$ would have negative second derivative. At zero volume both limits are zero. This proves $H>J$ for $0<u<1/2$, hence the width estimate, with equality in the limiting derivative at half volume when $p=1/2$.

For this latter shape $M=q=0$ gives

$$
  F=(1+3\delta^2)/2+2(1-\delta^2)Z^2,\qquad
  Z>0,\quad Z_t=\delta+wZt/2>0,\quad\delta_t>0 .
$$

If $Z^2\ge3/4$ then $F\ge2>\lambda$. Otherwise both partial derivatives in $\delta,Z$ are strictly positive for $t>0$, proving the implication.

## Reducing the remaining shapes to polynomial signs

For every real $p\ge1$ we have $p-x_p\ge1-\log2>3/10$ by the median estimates. Thus $q>M/x_p>7/10$. Applying the arithmetic-geometric mean inequality to the two terms involving $M$ in $F$ gives

$$
            F\ge (1+3\delta^2)/2+q(1-\delta^2)^{3/2}/2 .
$$

At $q\ge1$ use $(1-x)^{3/2}\ge1-3x/2$ with the coefficient one in place of $q$ to obtain $F>1$ for $t>0$. Consequently $F\le1$ implies

$$
         7/10<q<1,\qquad
         \delta^2\le\frac{1-q}{3-3q/2}\le\frac2{13}<4/25 .
$$

Write $r=\delta/v$, $T=v^2$, $P=SZ$, $U=(1-T)P$. Here $r,T\in(0,1)$ and $P>0$. The density ratio gives

$$
 \begin{aligned}
  \frac{\operatorname{arctanh}\delta}{v}
    &=\frac{S^2}2\left[1-q(1-T)\frac{\operatorname{arctanh}v}{v}\right],\\
  P&=\frac{S^2}2[1-q+(1+q)rT] .
 \end{aligned}
$$

The series gives $2T/3\le1-(1-T)\operatorname{arctanh}(v)/v\le T$. When $r\le1/5$, $(1+q)r\le2q/3$, so $U\le P\le r/(1-\delta^2)<1/4$. When $r\ge11/20$, $(1+q)r\ge q$, hence $P\ge\operatorname{arctanh}(\delta)/v\ge r$, or $U\ge V=r(1-T)$.

Differentiation gives

$$
 \begin{aligned}
 F_t={}&7wZ(\beta^2 l_b-\alpha^2 l_a)
           +4M(\alpha^4/a^3-\beta^4/b^3)\\
        &+2w^2Z^2t(1+q)-4\delta w Z^3 .
 \end{aligned}
$$

With $w=1-r^2T$ this reduces to $S(1-T)^2 F_t/v=A_2 U^2+B_2 U+C_2$ where

$$
 \begin{aligned}
 A_2={}&2w[(1+q)(1-2r^2T)-r(1-q)],\\
 B_2={}&7w[r(1-T)-q(1-r)(1-rT)],\\
 C_2={}&q[3-4r+T(1-12r+18r^2-4r^3)\\
       &\qquad+T^2r^2(6-12r+3r^2)+T^3r^4].
 \end{aligned}
$$

Clearly $A_2>0$ on $0\le r,T\le1$, $7/10\le q\le1$, $r^2T\le4/25$. The following strict positivity checks on that domain suffice.

$$
 \begin{array}{c|l}
   r &\text{polynomials positive on the indicated region}\\ \hline
   {[0,1/5]} & C_2,\quad 4C_2+B_2\\
   {[1/5,11/20]} &4A_2C_2-B_2^2\\
   {[11/20,1]} &2A_2V+B_2,\quad A_2V^2+B_2V+C_2
 \end{array}
$$

In the first region the linear part is positive on $[0,1/4]$, in the second the quadratic has no real roots, and in the last it is positive and increasing for $U\ge V$. This gives the required sign of $F_t$.

## Two exact verifications

In the code directory run **node 158-identities.cjs** to expand the identities for $Z$, its derivative and the reduction of $F_t$. Next run **node 158-verify.cjs**. On each interval $[a/d,b/d]$ substitute $(a+bX)/(d(1+X))$ and clear positive denominators. Nonnegative coefficients with positive coefficients at every corner imply strict positivity on the closed box by homogenizing in each variable. Subdivide cyclically until each test succeeds or $25r^2T-4>0$ excludes the whole box. The tree has 54 leaves including 25 exclusions, with maximum depth 11.

As a separate check run **python -B width-cross.py**. This reconstructs $C_2$ as $q$ times the odd part of $(1-rv)^4(1+v)^3$ divided by $v$. Each test has degrees at most $(8,5,2)$ in $(r,T,q)$ from the formulas above. Exact evaluation on a tensor grid with $(9,6,3)$ nodes and rational inversion of the Bernstein basis matrices therefore reconstruct all coefficients. Their signs are checked after midpoint subdivision in the order $T,r,q$ using scaled de Casteljau interpolation. Strictly positive coefficients suffice by the partition of unity. The three regions require respectively 1, 30 and 14 leaves, with 0, 10 and 9 excluded. Both sign tests are finite proofs of the specified inequalities. Neither certifies the analytic comparison step.

## The joint gamma law

Let $X,Y$ be standard Gaussian vectors in $k$ dimensions with corresponding correlation $\rho$ and independent coordinate pairs. Write $p=k/2$, $s=\rho^2$, $U=|X|^2/2$, $V=|Y|^2/2$. A two-dimensional Gaussian integral for each coordinate gives

$$
 \mathbb E e^{-tU-uV}=[1+t+u+(1-s)tu]^{-p}.
$$

This is the classical Kibble bivariate gamma law. For the negative binomial mixture and the earlier work of Wicksell and Kibble see [LMoudden and Marchand, Example 1.1](https://www.usherbrooke.ca/mathematiques/fileadmin/sites/mathematiques/documents/Recherche/Publications/Rapports_de_recherche/rr171.pdf#page=2). For any real $p>0$, take $J$ with probability generating function $((1-s)/(1-sz))^p$. Given $J=j$, take independent gamma variables of shape $p+j$ and scale $1-s$. Substitution into the generating function gives the displayed transform. Thus the representation holds by uniqueness, and each marginal is a unit-rate gamma of shape $p$. We use $G_p$ for such a variable, and $x_p$ for its median.

## Differentiating the joint probability

Denote the joint density by $f_{p,s}$. For $x,y>0$ the derivative with respect to $s$ of the joint lower probability at $(x,y)$ is

$$
                           p f_{p+1,s}(x,y).
$$

Indeed the Laplace transform of the distribution function is the joint transform divided by $tu$. Differentiating yields $p[1+t+u+(1-s)tu]^{-p-1}$. To justify inversion, integrate this identity between two $s$ values strictly below one, then use uniqueness. The probabilities and integrated densities are continuous on the open quadrant by the mixture, with locally uniform convergence of the density series by its factorial denominators. This gives pointwise identities, then differentiation in the upper endpoint. The same formula holds for joint upper probabilities by fixed marginals.

Let $F_p(s)=\Pr(U\le x_p,V\le x_p)$. For $x=x_p$ summing the mixture gives

$$
 F_p'(s)=\frac{x^p s^{-p/2}\exp(-2x/(1-s))}{\Gamma(p)(1-s)}
               I_p\left(\frac{2x\sqrt s}{1-s}\right),\qquad
 I_p(z)=\sum_{j\ge0}\frac{(z/2)^{2j+p}}{j!\,\Gamma(j+p+1)} .
$$

The same derivative expression works at any common threshold $x$. Introduce the reversed parameter $a=(1-s)/(1+s)$, used here only as a change of variable. Define

$$
 \begin{aligned}
 R_p(a)&=2\pi\sqrt{1-s^2}\,F_p'(s)\\
 &=\frac{2\pi x^p}{\Gamma(p)}a^{-1/2}\exp[-x(1+a)/a]
     \left(\frac{1+a}{1-a}\right)^{p/2}
     I_p\left(\frac{x\sqrt{1-a^2}}a\right).
 \end{aligned}
$$

It is positive, with a positive analytic extension at $a=1$ by the series. At the other end $R_p(0+)=H_p$. Indeed expansion and beta integration give

$$
 I_p(z)=\frac{(z/2)^p}{\sqrt\pi\,\Gamma(p+1/2)}
        \int_{-1}^1 e^{zu}(1-u^2)^{p-1/2}\,du .
$$

With $v=z(1-u)$ the normalized expression $\sqrt{2\pi z}\exp(-z)I_p(z)$ becomes the integral of the rate-one gamma density of shape $p+1/2$ times $(1-v/(2z))^{p-1/2}1_{\{0<v<2z\}}$. Dominated convergence for $p\ge1/2$ gives limit one. The factor $\exp(x/a)$ cancels in $R_p$, leaving the stated endpoint.

From its series $I_p$ satisfies $z^2 I_p''+z I_p'-(z^2+p^2)I_p=0$. With derivatives in $a$, substitution yields

$$
 \begin{aligned}
 M R_p''+N_p R_p'-P_p R_p&=0,\\
 M&=a^2(1-a^2),\\
 N_p&=2a-4a^3-2x_p-2d_p a^2,\qquad
 P_p=d_p^2+2d_p a+(5a^2-1)/4 .
 \end{aligned}
$$

To check, set $z=x_p\sqrt{1-a^2}/a$, $L=x_p/a^2+p/(1-a^2)-1/(2a)$ for the log derivative of the prefactor, and $C=z'/z-z''/z'$. Then $z'/z=-1/[a(1-a^2)]$ and

$$
 N_p=M(C-2L),\qquad
 -P_p=M[L^2-L'-CL-(z^2+p^2)/(a^2(1-a^2)^2)] .
$$

## Complementary thresholds

Return to volume $a\le1/2$, $b=1-a$ by exchangeability. Work first with $a<1/2$. Put $p=d/2$, $m=x_p$, $z=\Phi^{-1}(1-a)$ and $L=z^2/2$. Now $x<y$ denote the lower and upper gamma quantiles at tail mass $a$. Write

$$
       H=\sqrt{xy},\quad A=(x+y)/2,\quad t=\frac{1-s}{1+s},
       \quad k=\frac{2\sqrt s}{1-s},\qquad \sqrt{1+k^2}=1/t .
$$

Let $F=C_d(a,1-a,s)$, $F_m=C_d(1/2,1/2,s)$, $G_z=G_s(a,1-a)$ and $G_0=G_s(1/2,1/2)$. In this section primes on probabilities denote differentiation in $s$. The gamma derivative formula above, summing the same series with thresholds $x,y$, gives

$$
         F'=\frac{H^p s^{-p/2}\exp[-2A/(1-s)]}{\Gamma(p)(1-s)} I_p(kH).
$$

For the normal probabilities use $\partial_s g_s=\partial_{xy}g_s$, verified by differentiation and integrated over the tails. Then

$$
 \begin{aligned}
 G_0'&=\frac1{2\pi\sqrt{1-s^2}},\qquad G_z'=G_0'e^{-L(1+1/t)},\\
 F'&=G_z'R(s)D(s),\qquad R=F_m'/G_0',\\
 D&=\left(\frac Hm\right)^p
      \exp[(m-A+L)(1+\sqrt{1+k^2})]\frac{I_p(kH)}{I_p(km)} .
 \end{aligned}
$$

We show $D$ is strictly increasing. The width theorem gives $H<m$, $\sqrt x+\sqrt y>2\sqrt m$ and $z^2>\lambda(\sqrt y-\sqrt x)^2$. Here we may weaken the rank-one constant to $\lambda=51/50$, and take one for $p\ge1$. Thus $m-H\le(\sqrt y-\sqrt x)^2/4$ and

$$
       m-A+L=m-H+[z^2-(\sqrt y-\sqrt x)^2]/2>(2\lambda-1)(m-H).
$$

For $T(r)=rI_p'(r)/I_p(r)$ we claim

$$
               T'(k\xi)\le (2\lambda-1)k/\sqrt{1+k^2}
                      \qquad(0<\xi\le m).
$$

When $p\ge1$, $m<p-27/100$ gives $m^2<p^2-1/4$. The Bessel equation yields $rT'=r^2+p^2-T^2$ and $rT''+(1+2T)T'=2r$. Put $S(r)=\sqrt{m^2+r^2}-1/2$. We have $T(0+)=p>S(0)$ and

$$
           r^2+p^2-S^2-rS'=p^2-m^2-1/4+m^2/\sqrt{m^2+r^2}>0 .
$$

A first contact is impossible, so $T>S$. For $g(r)=r/\sqrt{m^2+r^2}$ it follows that $rg'+(1+2T)g>2r$. The series gives $T'(r)\sim r/(p+1)<g(r)$ near zero, so comparison in the differentiated equation gives $T'(k\xi)<g(k\xi)\le g(km)$ as desired.

When $p=1/2$, the series gives $I_{1/2}(r)=\sqrt{2/(\pi r)}\sinh r$. Thus

$$
      T'(r)=\coth r-r/\sinh^2r\le\min(2r/3,1).
$$

The latter bound follows from $1-e^{-2r}\le2r$, and the former follows by comparing coefficients in $\sinh(2r)-2r\le(2r/3)(\cosh(2r)-1)$. Consequently

$$
     T'(k\xi)\le\min(2mk/3,1)
       \le\sqrt{1+(2m/3)^2}\,\frac{k}{\sqrt{1+k^2}}
       <\frac{26}{25}\frac{k}{\sqrt{1+k^2}}
$$

since $m<23/100$. In both cases

$$
       \frac{d}{dk}\log D
           =(m-A+L)\frac{k}{\sqrt{1+k^2}}-\int_H^m T'(k\xi)\,d\xi>0 .
$$

## Reweighting the median derivative

As a function of $s$, $R$ is the median derivative ratio $R_p$ above at $t=(1-s)/(1+s)$. Its endpoints satisfy

$$
            R(0)=\frac{2\pi m^{2p}e^{-2m}}{p\Gamma(p)^2}<1,
            \qquad R(1-)=H_p>1 .
$$

For the first use $m<p$ and $\Gamma(p)>\sqrt{2\pi}p^{p-1/2}e^{-p}$, which follows also by integrating the positive digamma remainder in the median proof and using Stirling's limit.

Let $W=\partial_t\log R$. The differential equation above reads

$$
             M(W'+W^2)+N_pW=P_p
$$

in the variable $t$. Here $P_p$ is strictly increasing and positive near one. Treating $W^2$ as part of the coefficient of $W$, an integrating factor $I$ satisfies $I'/I=W+N_p/M$. At one it is a positive continuous nonzero factor times $(1-t)^{p+1}$ by the displayed coefficients and boundedness of $W$. Hence

$$
              W(t)=-I(t)^{-1}\int_t^1 I(u)P_p(u)/M(u)\,du .
$$

The tail integral is positive near one and can cross zero at most once as its lower limit moves left, since the integrand has at most one change from negative to positive. Thus as $t$ increases the signs of $W$ are at most positive then negative. Reversing the parameter and the derivative sign shows that $R$ as a function of $s$ increases and then possibly decreases. By the endpoints, $R-1$ crosses from negative to positive exactly once and $R$ has its minimum at zero.

The identity $\int_0^1 G_0'(R-1)=0$ follows from the common probability endpoints at the median. Multiplying the integrand by the strictly decreasing $G_z'/G_0'$ gives a strictly negative integral for $z>0$. Thus

$$
              R(0)<c=\frac{\int_0^1 G_z' R}{\int_0^1G_z'}<1 .
$$

Then $R-c$ also crosses once from negative to positive. Integrating up to any $s\in(0,1)$ gives

$$
      \frac{\int_0^s G_z' R}{\int_0^1 G_z' R}
         <\frac{\int_0^s G_z'}{\int_0^1 G_z'} .
$$

Multiplying the density in the left fraction by the strictly increasing $D$ and normalizing again decreases the fraction, by comparing its weighted means on the two subintervals. The integrals are finite since $G_z'RD=F'$. The common probability endpoints are $a(1-a)$ and $a$ by independence and convergence to identical variables. This proves $F<G_z$. For $z=0$ use the crossing of $R-1$ alone.

There is also strictness after division by $s$ at zero. For $z>0$ the mean of $D$ under density proportional to $G_z'R$ is $1/c$ by the common endpoints. Thus $D(0)<1/c$ and $F'(0)/G_z'(0)=R(0)D(0)<1$. Here $D(0)$ is its finite limit by the Bessel series. For $z=0$ use $R(0)<1$. This proves the claimed dichotomy and the strict normalized comparison at independence.

## Quadratic coefficient at complementary volumes

Write $\mathcal P(h,w,z,s)=(C(h,a,b,s)-G_s(a,b))/s$ with $C$ the upper-tail extension used above. At $h=h_d$ and $w\ge0$ the numerator is $C_d-G_s$. At zero squared correlation the numerator vanishes by independence. Integrating its $s$ derivative from zero removes the denominator and preserves any fixed number of continuous derivatives for sufficiently small $|h|$. Reflection, complementation and exchangeability give

$$
           \mathcal P(-h,-w,z,s)=\mathcal P(h,w,z,s).
$$

Let $x=z+w$, $y=-z+w$, and write $G$ for the normal survival function in these threshold coordinates. With $D_x,D_y$ denoting the partial derivatives, set

$$
 \begin{aligned}
 P_3&=D_x^3+D_y^3+3s(D_x^2D_y+D_xD_y^2),\\
 P_4&=D_x^4+D_y^4+4s(D_x^3D_y+D_xD_y^3)
                   +(4s+2s^2)D_x^2D_y^2 .
 \end{aligned}
$$

These are the polynomials $\alpha^j+\beta^j$ from the characteristic function with frequencies replaced by derivatives. Expanding the exponential through order two and inverting gives, at fixed thresholds,

$$
           G-\tfrac23 hP_3G+h^2(P_4+\tfrac29 P_3^2)G+O(h^3).
$$

Differentiating in a threshold is equivalent to integrating the corresponding density derivative. In one variable the coefficients at orders one and two are $\tfrac23 H_2(x)\varphi(x)$ and $(H_3(x)+\tfrac29 H_5(x))\varphi(x)$, with probabilists' Hermite polynomials. Taylor expansion in the threshold and cancellation of these terms gives

$$
            q_h(a)=x+\tfrac23(x^2-1)h+\tfrac19(x^3-7x)h^2+O(h^3).
$$

Define $A=(x^2-1)D_x+(y^2-1)D_y$, $B=(x^3-7x)D_x+(y^3-7y)D_y$. Freeze these coefficients in products of operators, differentiating only $G$. Moving both thresholds gives the second coefficient

$$
           \tfrac1{18}[2B+4(A-P_3)^2+18P_4]G .
$$

At $y=-x$ the bracket applied to $G$ reduces to

$$
            -4s\frac{1-s}{(1+s)^2}
                         [5-s+(1+s)x^2]\,g_s(x,-x) .
$$

For verification use $G_{xy}=g_s$, $(1-s^2)\partial_x g_s=(sy-x)g_s$, $G_{xx}=-xG_x-sG_{xy}$ and the exchanged equations. Multiplication by $(1-s^2)^6/g_s$ clears all density denominators. The first derivative terms in $G$ cancel and the numerator becomes $-4s(1-s)^7(1+s)^4[5-s+(1+s)x^2]$. Run **node 158B-verify.cjs** in the code directory to check the six polynomial identities, including the quantile terms.

From the first coefficient, the symmetry under simultaneous sign reversal and $\mathcal P(0,w,z,s)=0$, we obtain

$$
 \mathcal P=\frac{4(1-s)g}{3(1+s)}wh-
               \frac{2(1-s)K g}{9(1+s)^2}h^2+O((|w|+|h|)^4).
$$

The remainder retains its order under one $s$ derivative, and loses one order per $h$ or $w$ derivative through order two by smooth Taylor expansion. At $w=0$ this proves the claimed deficit. Subtract neighboring values using the derivative bound and $h_d-h_{d+1}=O(d^{-3/2})$ to obtain the increment.

## Rounding and neighboring transitions

On the complementary line every fixed finite rank has a strictly negative normalized gap even at $s=0$, as proved above. For each fixed finite list of ranks this persists uniformly at small $w$ by compactness of the $z,s$ ranges and continuity of the extended score. We can therefore discard all ranks outside the small-scale neighborhood as soon as one rank there gives positive excess.

Near $h=w=0$, $\mathcal P_{hh}$ is strictly negative and $\mathcal P_{hw}$ strictly positive, uniformly separated from zero. The continuous critical point is a strict maximum and satisfies

$$
              h_*=\frac{3(1+s)}K w+O(w^3).
$$

Neighboring scales differ by $O(h_d^3)$. Strict concavity restricts the maximum on this part of the grid to the two neighbors of $h_*$ or to $h_*$ itself if it lies on the grid. Either neighbor has scale $h_*+O(w^3)$. Substitution gives the displayed strictly positive leading excess and its fourth-order remainder. This also justifies exclusion of the remaining ranks. Using $d=1/(2h_d^2)$ and $1-a-b=2\varphi(z)w+O(w^3)$ gives both rank formulas.

The divided difference $Q_d$ of $\mathcal P$ from $h_{d+1}$ to $h_d$ is the average of $\mathcal P_h$ there, so it increases strictly in $w$. We have

$$
        Q_d(w)=\frac{4(1-s)g}{3(1+s)}
           \left(w-\frac{K}{3(1+s)}\bar h_d\right)
                     +O((|w|+\bar h_d)^3).
$$

It changes from negative at zero to positive by twice the predicted location for all large $d$. Its unique local root has the stated expansion. The differentiated remainder estimate and $\partial_s[K/(3(1+s))]=-2/(1+s)^2$ give the derivative formula by implicit differentiation. Strict concavity gives $Q_{d+1}(w)>Q_d(w)$, hence $w_{d+1}<w_d$ directly, avoiding a comparison of remainders as large as the spacing. Rank $d$ alone wins on $w_d<w<w_{d-1}$ and only the adjacent ranks tie at $w=w_d$.

In the code directory **node 157M-verify.cjs** checks identities for the median comparison. The width computations are described in their own section above. The analytic estimates for rounding do not use a numerical grid search.

## Attribution within the study

**A312 and A313.** The scaled width comparison enters the attainment proof. Shape one half uses a separate constant. The comparison excludes real shapes strictly between one half and one.

**A312 and A314.** A314 uses the width estimate through the attainment argument. Near complementary masses it also needs an adjacent-rank comparison to order the switches.

**A313 and A314.** Finite attainment has an exception at complementary masses. The extra verification in A314 concerns the asymptotic switches. The proof gives no global ordering of finite ranks on the exceptional line.

## Related material

These articles in the same volume share arguments or background with this study.

- [A308 · Extremal radial pairs for Gaussian and bivariate gamma laws](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A308/paper.md)
- [A321 · Finite optimal dimension on Gaussian trees and weak correlation on three vertices](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A321/paper.md)
