# Symmetric Gaussian pairs on the line and strict singular value interlacing

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A309

We give a proposed proof of the one-dimensional symmetric two-set problem for every correlation. The spectral step on the line gives strict interlacing of all singular values of two weighted hyperbolic kernels. The volume comparison and boundary variations are shared with [companion note PC-ESP-01-A308](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A308/paper.md). The interlacing proof is independent of the general radial singular value comparison.

[Heilman, Conjectures 2 and 3](https://arxiv.org/pdf/1511.00382#page=4) formulates the two-set minimum and the one-set maximum. In Conjecture 2 the first set is symmetric, and symmetry of the second is required only for negative correlation. [Theorem 1.5 and the discussion that follows](https://arxiv.org/pdf/1511.00382#page=5) give the one-dimensional result at small correlation and explain why the full-dimensional ball formulation fails in general already in dimension two. On the line, symmetry about zero and dependence on the radius are equivalent. In higher dimensions the radial restriction excludes angular variation.

## On the line

Let $X,Y$ be jointly standard normal with correlation $0<|\rho|<1$. Fix $\gamma(A)=a,\gamma(B)=b$ in $(0,1)$, with $A=-A$ and $B$ arbitrary. Write $I_a$ for the central interval of mass $a$ and $O_a$ for the two exterior rays of mass $a$. The complete equality lists for $\Pr(X\in A,Y\in B)$ are

$$
 \begin{array}{c|cc}
 &\text{first pair}&\text{second pair}\\ \hline
 \text{minimize}&(O_a,I_b)\quad(a\le b)&(I_a,O_b)\quad(a\ge b)\\
 \text{maximize}&(O_a,O_b)\quad(a+b\le1)&(I_a,I_b)\quad(a+b\ge1).
 \end{array}
$$

At a tie take either pair. All statements are modulo null sets. The minima follow by complementing $B$. Setting $a=b$ and $B=A$ gives the single-set maximum, with the exterior unique below half mass and the interval unique above. At zero correlation the score is always $ab$, and at absolute correlation one the bounds are $\max(0,a+b-1)$ and $\min(a,b)$ by intersection. Reflecting $X$ permits positive correlation. Since the conditional probability of $A$ given $Y$ depends only on $|Y|$, one may replace $1_B$ by its conditional mean at that radius. We prove the maximizing assertion for functions in $[0,1]$ of the two absolute values. If the conditional mean is an indicator, it must agree with $1_B$ almost surely.

In the following radial formulas use $d=1$, $R=|X|$, $T=|Y|$ and identify the exterior and interior with $O$ and $I$. The general notation makes the shared parts of the argument explicit.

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

Its positive inertia is the number of singular values of $R_0 B^{(1)}T_0$ above one by the singular value decomposition. Thus the second is above one. The kernel parity comparison proved below applies after this scaling, because all factors outside $M_l$ split into a positive row factor and a positive column factor. Hence

$$
                s_2(R_0 B^{(0)}T_0)>s_2(R_0 B^{(1)}T_0)>1 .
$$

Undoing congruence and the diagonal penalty shows that $Q_0$ is positive definite on some two-dimensional subspace. If instead all diagonal terms vanish, take two crossings on each side. The comparison below gives two positive singular values of the corresponding $B^{(0)}$, so the block matrix with zero diagonal blocks again has two positive eigenvalues.

Such a subspace contains a nonzero vector satisfying the single linear constraint on the sum of volumes. This contradicts the second variation. The maximizers must therefore have one boundary on each side. The heat equation comparison gives exactly the two alternatives for the maximum. Complementing the second event changes the volume sum to $a+1-b$ and subtracts the score from $a$, giving the minimum alternatives.

## A parity proof of strict interlacing

Here $M_0=\cosh$, $M_1=\sinh$. Let $r_i,t_j$ be strictly increasing lists of positive radii of lengths $m,n$ and let $a_i,b_j$ be positive weights. Denote the singular values in decreasing order by $s_k$. With

$$
     C_{ij}=a_i b_j\cosh(\beta r_i t_j),\qquad
     S_{ij}=a_i b_j\sinh(\beta r_i t_j)
$$

we have the full chain $s_1(C)>s_1(S)>s_2(C)>s_2(S)>\cdots>0$, ending at $s_{\min(m,n)}(S)$. This implies the needed second singular value comparison as soon as both lists have length at least two.

Reflect both lists to make increasing lists $x_i,y_j$ of twice the length, carrying the weights to both signs as $A_i,B_j$. Consider $K_{ij}=A_iB_j e^{\beta x_i y_j}/2$. Every ordered minor is strictly positive. Indeed a nontrivial linear combination of $k$ exponentials with distinct real exponents has at most $k-1$ distinct real zeros. Divide by the exponential of least exponent, differentiate and use Rolle's theorem inductively, treating a remaining constant separately. Hence $\det(e^{u_i v_j})$ never vanishes on the connected domain of increasing lists. At $u_i=i-1$ it is a positive Vandermonde determinant in $e^{v_j}$.

For background on this classical use of compounds see [Pinkus, Chapter 5](https://www.cambridge.org/core/books/abs/totally-positive-matrices/eigenvalues-and-eigenvectors/934B1F09D83484611D468626096798B9). By Cauchy-Binet all ordered minors of $KK^\top$ of orders $k\le 2\min(m,n)$ are positive. Thus the $k$th exterior power has a simple leading eigenvalue with a strictly positive eigenvector by Perron-Frobenius. Its eigenvalues are products with distinct indices, so all nonzero singular values of $K$ are simple, and the ordered coordinates of $u_1\wedge\cdots\wedge u_k$ for the first $k$ left singular vectors have one strict sign.

The reversal permutations $P_0,Q_0$ satisfy $P_0KQ_0=K$. Each $u_i$ belonging to a nonzero singular value has parity $\delta_i=\pm1$ under $P_0$ by simplicity. Reversing the exterior coordinates contributes $(-1)^{k(k-1)/2}$ besides permuting them. Their common sign gives

$$
           \prod_{i=1}^k\delta_i=(-1)^{k(k-1)/2},\qquad
           \delta_i=(-1)^{i-1}.
$$

The right vector $K^\top u_i/s_i(K)$ has matching parity. In the bases of normalized sums and differences of reflected coordinates the two blocks of $K$ are $C$ and $S$. This proves strict interlacing, with no use of a multiplier criterion.
