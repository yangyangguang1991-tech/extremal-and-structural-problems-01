# Uniqueness of the high-dimensional ball at half measure and the stability exponent

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A293

For large ambient dimension we compare every half-volume set with the ball in that same dimension at sufficiently small correlation. The estimate distinguishes deviations from equal coefficients from deviations of the set from its own quadratic threshold.

## Statement

Let $X,Y$ be independent standard Gaussian vectors in $\mathbb R^n$. Write $\gamma_n$ for their common law. For $0<|\rho|<1$ set

$$
 \begin{aligned}
 P_\rho f(x)&=\mathbb E f(\rho x+\sqrt{1-\rho^2}Y),\\
 S_\rho(E)&=\langle 1_E,P_\rho 1_E\rangle,\qquad m(E)=\int_E x\,d\gamma_n,\\
 J_\rho(E)&=S_\rho(E)-\rho|m(E)|^2 .
 \end{aligned}
$$

[Heilman's research statement, Conjecture 4](https://stevenheilman.org/~heilman/recentv13.pdf#page=12) asks about round cylinders for symmetric sets at positive correlation. See [Heilman's paper](https://arxiv.org/pdf/1511.00382#page=5) for the one-dimensional low-correlation result and the obstruction to using only balls and their complements of the full ambient dimension in general. All equality statements here are modulo null sets.

For $\gamma_n(E)=1/2$ let $B_n$ be the centered ball of mass $1/2$ and let $d(E)$ be the smaller Gaussian symmetric difference from $B_n$ or $B_n^c$. There are absolute $N,c,\rho_*>0$ such that for $n\ge N$ and $0<|\rho|<\rho_*$,

$$
              S_\rho(B_n)-J_\rho(E)\ge c\rho^2 d(E)^2/n.
$$

The dimension order and distance exponent are sharp. For ordinary stability the only maximizers among sets with zero mean vector, including symmetric sets, are the ball and its complement. For negative correlation this holds without the mean condition since $S_\rho\le J_\rho$. We also derive a two-sided estimate using the deviations of the squared coefficients, a weighted variance of the signed coefficients, and the discrepancy from a median event truncated at $1/\rho^2$.

The first part proves the dimension estimate of [companion note PC-ESP-01-A292](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A292/paper.md), needed also for the sharpness example. It uses $Q>0$ as a reference. The fixed-dimension comparison then uses the median of $Q$ and estimates differences before bounding remainders, so that the errors vanish even for perturbations much smaller than $1/n$.

## Hermite expansion

Let $\Pi_j$ be the orthogonal projection onto total Hermite degree $j$. Applying $P_\rho$ to the generating function $\exp(v\cdot x-|v|^2/2)$ replaces $v$ by $\rho v$. Thus $P_\rho=\sum_{j\ge0}\rho^j\Pi_j$ by Hermite completeness, and $\|\Pi_1 1_E\|_2^2=|m(E)|^2$. The unit vectors of degree two are $(x^\top Cx-\operatorname{tr} C)/\sqrt2$ with $C$ symmetric of unit Frobenius norm. This gives $\|\Pi_2 1_E\|_2^2=\mathcal W(E)/2$ and, uniformly in dimension at volume $a$,

$$
 J_\rho(E)=a^2+\rho^2\mathcal W(E)/2+O(|\rho|^3)
$$

by Parseval. Here $\mathcal W(E)=\|\int_E(xx^\top-I)d\gamma_n\|_{\rm F}^2$.

## A compactness lemma for absolute moments

Write $\varphi$ and $\Phi$ for the standard normal density and distribution function, $\varphi_0=\varphi(0)$. For a unit quadratic form in the second Hermite degree use eigenvector coordinates

$$
 Q=\sum_i\lambda_i(x_i^2-1),\qquad \sum_i\lambda_i^2=1/2.
$$

We need the strict bound $\mathbb E Q_+<\varphi_0$ in every finite dimension and the implication

$$
              \mathbb E Q_+\to\varphi_0
              \quad\Longrightarrow\quad m=\max_i|\lambda_i|\to0 .
$$

The finite first-variation argument is shared with [companion note PC-ESP-01-A284](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A284/paper.md). For comparison, [Eriksson, Theorem 1.3](https://airr.science/papers/ARR-2026-3YM4JP3EP89N6A78/versions/v1/ARR-2026-3YM4JP3EP89N6A78-v1.pdf#page=5) treats the lower absolute-moment bound. Here we prove the needed upper bound and analyze equality in the closure.

Combine identical nonzero coefficients, using $x_i^2/2$ of gamma shape $1/2$ and rate one. Thus we consider

$$
 X=\sigma Z+\sum_i u_i(V_i-p_i),\qquad
 \sigma^2+\sum_i p_i u_i^2=1 ,
$$

with independent standard normal $Z$ and unit-rate gamma variables $V_i$ of positive half-integer shapes $p_i$, distinct nonzero $u_i$ and a finite or countable sum. The series converges in $L^2$. First maximize $F=\mathbb E X_+$ for finite quadratic forms in a fixed dimension, so $\sigma=0$ and the coefficient sphere is compact. The same calculation below applies to any maximizer in the full displayed class.

Differentiation under the expectation is valid by integrability and absence of an atom at zero. Vary a coefficient and renormalize the whole variable. Then

$$
 \mathbb E[(V_i-p_i)1_{\{X>0\}}]=F p_i u_i,\qquad
 \mathbb E[Z1_{\{X>0\}}]=F\sigma\quad(\sigma>0).
$$

Let $\eta_\epsilon$ be a smoothed increasing step, changing only on $[-\epsilon,\epsilon]$, with derivative bounded by $C/\epsilon$ and at least $c/\epsilon$ on the middle half. Use $D_i=\mathbb E[V_i\eta_\epsilon'(X)]$ and similarly $D_{ij}$ with $V_i V_j$. Integrating by parts in the gamma density gives $u_iD_i=\mathbb E[(V_i-p_i)\eta_\epsilon(X)]$, so $D_i\to Fp_i$. Inserting $V_j$ and subtracting the reversed identity yields for $i\ne j$

$$
 (u_i-u_j)D_{ij}=\mathbb E[(p_jV_i-p_iV_j)\eta_\epsilon(X)],
 \qquad D_{ij}\to Fp_i p_j.
$$

If $\sigma>0$, Gaussian integration by parts gives $\mathbb E\eta_\epsilon'(X)\to F$ and

$$
 u_i\mathbb E[V_i Z\eta_\epsilon'(X)]
  =\mathbb E[(V_i-p_i)Z\eta_\epsilon(X)]
  =\sigma\mathbb E[(V_i-p_i)\eta_\epsilon'(X)]\to0 .
$$

Now $\mathbb E[V_i X\eta_\epsilon'(X)]\to0$ by dominated convergence. Expand $X$ in this identity. For a tail $R$ excluding the fixed index $i$,

$$
 |\mathbb E[V_i R\eta_\epsilon'(X)]|\le C_i\,\mathbb E|R|
$$

uniformly, by conditioning on all but $V_i$ and using boundedness of $v f_{V_i}(v)$ with the change of variable of slope $u_i$. The right side tends to zero as the tail recedes. All distinct centered terms thus vanish in the limit, giving $D_{ii}\to Fp_i^2$. This argument does not require absolute summability of the scales.

For any distinct pair the smoothed slice integral of $(V_i/p_i-V_j/p_j)^2$ therefore tends to zero. For a finite sum with $\sigma=0$, the hyperplane $\sum u_i(v_i-p_i)=0$ in the positive orthant must be contained in the ray of proportional coordinates. Indeed a violating point has a small closed neighborhood with positive lower bounds for both the density and the square, and the middle slab has volume at least $c'\epsilon$. This forces at most two groups, with $p_1u_1+p_2u_2=0$ if there are two. Put

$$
                   c(p)=2p^{p-1/2}e^{-p}/\Gamma(p).
$$

One group gives $2F=c(p)$ by integration by parts. Two groups of shapes $p,q$ give $2F=c(p)c(q)/c(p+q)$. Indeed the unit sum is, up to sign, $(qV_1-pV_2)/\sqrt{pq(p+q)}$. The proportion $V_1/(V_1+V_2)$ is beta with parameters $p,q$, independently of the total. Integrate the derivative of $w^p(1-w)^q$ from $p/(p+q)$ to one and use centering to double the upper contribution. Now $(\log c)''=1/p+1/(2p^2)-\sum_{j\ge0}(p+j)^{-2}<0$ by the Euler product and strict trapezoidal inequality. Stirling gives the finite limit $2\varphi_0$ for $c$, hence strict increase. Both types yield $F<\varphi_0$.

All sums in the larger class are distributional limits of finite quadratic forms with bounded second moments, by truncation and replacement of the missing variance with many equal coefficients using the central limit theorem. Hence $F\le\varphi_0$ throughout, and equality makes the law a maximizer, so the preceding variation applies. If $\sigma>0$ and any gamma group is present, the smoothed slice integral of $(V_i-p_i)^2$ tends to zero by the three moment limits. This contradicts the positive Gaussian density of the remaining summands after conditioning on $V_i$, or the strictly positive density of their convolution with the Gaussian. In the purely gamma case with infinitely many groups, select a pair. The remaining sum has a continuous density positive on an open interval about zero. For example separate finitely many further groups of total shape above two, whose convolution has bounded continuous density positive near zero by Fourier decay and positivity on each open support. Convolve with the remaining tail, which puts positive mass arbitrarily close to zero by a further finite truncation and the small tail variance. Near $(p_i,p_j)$ choose a small rectangle of positive density away from the line of proportional coordinates. The remainder density supplies a uniform positive lower bound in the smoothed slice there, again a contradiction. Thus only the pure Gaussian can attain equality.

Finally order coefficients by modulus, pad by zeros and take a coordinatewise converging subsequence. For a fixed frequency $t$ the log characteristic function after the first $l$ terms is

$$
 -t^2\sum_{i>l}\lambda_i^2+O_t(l^{-1/2})
$$

by expansion of $-it\lambda-\tfrac12\log(1-2it\lambda)$ and $|\lambda_{l+1}|\le1/\sqrt{2(l+1)}$. First pass to the subsequence limit for a fixed head, then let $l$ grow. The lost variance supplies an independent Gaussian in the limit. Uniform integrability passes $F$ to the limit, so a sequence approaching $\varphi_0$ can have no subsequence retaining a nonzero leading coefficient. This proves the lemma.

## Uniform Fourier estimates

Assume $A=\|\Pi_2 1_E\|_2>0$ and set

$$
 Q=\Pi_2 1_E/A=\sum_i\lambda_i(x_i^2-1),\quad S_j=\sum_i\lambda_i^j,
 \quad S_2=1/2,\quad m=\max_i|\lambda_i|,\quad \delta=\sqrt{S_4}.
$$

Here $m$ without an argument is a scalar. We have $m^2\le\delta\le m/\sqrt2$, $S_3^2\le S_4/2$. Set $s=\rho^2$ and $R_\rho=P_\rho-\Pi_0-\rho\Pi_1-s\Pi_2$. In the Fourier arguments take $m\le1/100$, with further smallness as needed. For any $I$ with $\sum_I\lambda_i^2\ge1/8$ and fixed $b>0$,

$$
 \prod_{i\in I}(1+bt^2\lambda_i^2)^{-1/4}
 \le (1+bt^2/10^4)^{-10^4/32}\le C_b(1+|t|)^{-100}
$$

by the chord bound for $\log(1+bt^2x)$ on $[0,10^{-4}]$. In particular the characteristic function

$$
 \phi(t)=\prod_i e^{-it\lambda_i}(1-2it\lambda_i)^{-1/2}
$$

has this decay. Use logarithms continued from zero. For all real $t$,

$$
 \log\phi(t)=-t^2/2-\tfrac{4i}3 S_3 t^3+2S_4t^4+O(m S_4 |t|^5).
$$

The fifth log derivative is bounded termwise by $C|\lambda_i|^5$ since $|1-2it\lambda_i|\ge1$. The corresponding errors after degrees two and three are bounded by $C\delta|t|^3$ and $C S_4|t|^4$. Taylor expand the exponential along the segment from the Gaussian log to this log. The modulus throughout is bounded by $C(1+|t|)^{-100}$ by linear interpolation of real parts. Hence

$$
 \begin{aligned}
 \operatorname{Re}\phi(t)
 &=e^{-t^2/2}(1+2S_4 t^4-\tfrac89 S_3^2t^6)+\mathcal E(t),\\
 |\mathcal E(t)|&\le C m S_4(|t|^5+|t|^7+|t|^9)(1+|t|)^{-100}.
 \end{aligned}
$$

In the quadratic term use the product of the two truncation errors to bound the change from squaring just the cubic. For the cubic remainder $\delta^3\le mS_4$. Integrate against $t^{-2}$ using $\mathbb E|Q|=(2/\pi)\int_0^\infty(1-\operatorname{Re}\phi(t))\,dt/t^2$, obtained from the scalar identity by Tonelli. Gaussian integration gives

$$
 F:=\mathbb E Q_+=\varphi_0[1-2S_4+\tfrac83 S_3^2+O(m S_4)] .
$$

Thus $\varphi_0-F\asymp\delta^2$ for sufficiently small $m$. All implicit constants here and below are independent of dimension.

## A joint sign probability

At correlation $\sqrt s$, $0\le s\le1/4$, write $\phi_s(t,u)$ for the characteristic function of the two copies of $Q$. Gaussian integration gives

$$
 \phi_s=\prod_i e^{-i\lambda_i(t+u)}d_i^{-1/2},\quad
 d_i=1-2i\lambda_i(t+u)-4(1-s)\lambda_i^2tu,\quad
 \psi_s=e^{-(t^2+u^2+2stu)/2}.
$$

Let $L=|t|+|u|$. With $M$ the two-coordinate covariance matrix of diagonal one and off-diagonal $\sqrt s$, the eigenvalues $\alpha,\beta$ of $M^{1/2}\operatorname{diag}(t,u)M^{1/2}$ satisfy

$$
 \alpha^2+\beta^2=t^2+u^2+2stu\asymp L^2,\qquad
 d_i=(1-2i\alpha\lambda_i)(1-2i\beta\lambda_i).
$$

Thus $|d_i|\ge1$ and $|\phi_s|\le C(1+L)^{-100}$. Apply the one-variable estimates at both eigenvalues. The log difference from $\psi_s$ is $O(\delta L^3)$, its real part $O(\delta^2 L^4)$. The exponential segment estimate gives

$$
 |\phi_s-\psi_s|\le C\delta L^3(1+L)^{-100},\qquad
 |\operatorname{Re}\phi_s-\psi_s|\le C\delta^2(L^4+L^6)(1+L)^{-100}.
$$

Differentiate the determinant formula, without differentiating its eigenvalues. Then

$$
 \partial_s^2\phi_s=(tu)^2 B\phi_s,\quad
 B=4\left(\sum_i\lambda_i^2/d_i\right)^2+8\sum_i\lambda_i^4/d_i^2,
 \quad \partial_s^2\psi_s=(tu)^2\psi_s .
$$

As a function of $\lambda_i$, $1/d_i$ has first two derivatives bounded by $CL$ and $CL^2$ using the two factors. Thus the first sum differs from $1/2$ by $O(\delta L)$, with expansion $1/2+2i(t+u)S_3+O(\delta^2L^2)$. This gives $|B-1|\le C(\delta L+\delta^2)$ and $|\operatorname{Re}B-1|\le C\delta^2(1+L^2)$. Expanding $(B-1)(\phi_s-\psi_s)+(B-1)\psi_s+\phi_s-\psi_s$ yields

$$
 |\operatorname{Re}\partial_s^2(\phi_s-\psi_s)|
 \le C(tu)^2\delta^2(1+L)^{-80}.
$$

Use regularized steps

$$
 h_\epsilon(v)=\tfrac12+\pi^{-1}\arctan(v/\epsilon)
 =\tfrac12+\pi^{-1}\int_0^\infty e^{-\epsilon t}\sin(tv)\,dt/t.
$$

In the product expectation, single-variable terms are independent of $s$. The sine product has expectation $\tfrac12\operatorname{Re}[\phi_s(t,-u)-\phi_s(t,u)]$. Compare with the standard normal pair of correlation $s$ using $\psi_s$. At positive $\epsilon$ the second moments and damping justify Fubini. The first derivative has a factor $tu$ with a bounded multiplier times the decaying characteristic function. The second derivative of the difference, divided by $tu$, is integrable by the preceding estimate. Subtract each expectation's constant and linear terms at zero. The remaining difference is at most $Cs^2\delta^2$.

As $\epsilon\downarrow0$ both steps converge in $L^2$. For $H=1_{\{Q>0\}}$ the limiting constant and linear coefficients are $(\mathbb E H)^2$ and $\|\Pi_2H\|_2^2$ by evenness in the original Gaussian vector and the Hermite expansion. For the standard normal step they are $1/4$ and $\varphi_0^2$. Its quadrant probability is $G(\rho)=1/4+\arcsin(s)/(2\pi)$ by the angle between two half-planes. Consequently

$$
 \left|\langle H,R_\rho H\rangle-
    [\arcsin(s)/(2\pi)-s\varphi_0^2]\right|\le Cs^2\delta^2 .
$$

Evenness also gives the identity for the opposite sign of $\rho$.

## Conditional tails

For fixed $x$ put $z=Q(x)$ and

$$
 W(x)=1+|z|+\delta^{-1}\left|\sum_i\lambda_i^2(x_i^2-1)\right|
             +\delta^{-1}\sum_i|\lambda_i|^3 x_i^2.
$$

For $Q(\sqrt s\,x+\sqrt{1-s}\,Y)$ the conditional log characteristic function and its normal comparison are

$$
 L_s=\sum_i[-it\lambda_i-\tfrac12\log d_i+its\lambda_i x_i^2/d_i],
 \qquad L_s^0=itsz-(1-s^2)t^2/2 ,
$$

where now $d_i=1-2it(1-s)\lambda_i$. For $j=0,1,2$ and $0\le s\le1/2$,

$$
 |\partial_s^j(L_s-L_s^0)|\le C\delta W(x)(|t|^2+|t|^3).
$$

Indeed extract $itsz$. Taylor expansion in $1-s$ at zero gives the centered term $-(1-s)^2t^2\lambda_i^2+O(|t\lambda_i|^3)$ with the same error order after up to two derivatives. The remaining sum is $-2t^2s(1-s)\sum_i\lambda_i^2 x_i^2/d_i$. Replacing $1/d_i$ by one costs $O(|t\lambda_i|)$ in the reciprocal and its first two derivatives since $|t\lambda_i/d_i|$ is bounded. Separate the mean $1/2$ to obtain the stated quadratic term and use $\sum|\lambda_i|^3\le\delta/\sqrt2$.

The noncentral term has nonpositive real part. Thus the conditional characteristic function decays as $C(1+|t|)^{-100}$ uniformly in $x$ by the chord estimate, as does the comparison. Interpolate along the log segment. Differentiating the integral of the log difference times the interpolated exponential introduces at most two additional log derivatives bounded by $CW(x)(1+|t|)^3$. Thus for $j=0,1,2$,

$$
 |\partial_s^j(e^{L_s}-e^{L_s^0})|
 \le C\delta W(x)^4 |t|^2(1+|t|)^{-75}.
$$

The one-sided sine integral now permits two derivatives and removal of the damping, also from the right at zero. The second derivative of $P_{\sqrt s}H(x)-\Phi(sz/\sqrt{1-s^2})$ is bounded by $C\delta W(x)^4$. Its first term has derivative $\Pi_2H$ at zero almost everywhere, by the $L^2$ Hermite limit along a pointwise convergent subsequence. Subtracting constant and linear parts gives

$$
 R_\rho H(x)=\Phi(sz/\sqrt{1-s^2})-1/2-s\varphi_0 z
                 +O(s^2\delta W(x)^4).
$$

## Two estimates for small changes of sets

For any fixed threshold $q$ and $|f|\le1$ set $D_*=\int |f|\min(1,|Q-q|)\,d\gamma_n$. Split coordinates into $I,J$ each carrying at least $1/8$ in squared coefficients, by adding until the first group reaches $1/8$. The chord estimate and Fourier inversion give uniformly bounded densities of $Q_I,Q_J$.

Suppose $|W|\le W_I+W_J$ for nonnegative weights depending only on the indicated blocks with bounded eighth moments. The preceding weight has this property by restricting its sums while keeping the full $\delta$. A centered diagonal quadratic with bounded squared coefficient sum has bounded eighth moment by expansion, as each surviving index occurs at least twice. For a nonnegative combination of squares use the bounded coefficient sum and the triangle inequality.

Conditioning on $I$, for $\tau>0$ we have

$$
 \begin{aligned}
 \int_{|Q-q|\le1}|f|W_I^4
 &\le D_*/\tau+\int W_I^4\,1_{\{|Q-q|\le\tau W_I^4\}}\\
 &\le D_*/\tau+C\tau\mathbb E W_I^8 .
 \end{aligned}
$$

Every unmarked integral uses Gaussian probability. Off this region use Cauchy-Schwarz. Taking $\tau=\sqrt{D_*}$, exchanging the blocks and using a limit if $D_*=0$ proves

$$
                     \int |f|W^4\le C\sqrt{D_*}.
$$

For $P=P_{1/\sqrt2}$ the conditional density bound follows by inversion at $s=1/2$. Thus for $0<v\le1$,

$$
 |Pf|\le Cv+v^{-1}P(|f|\min(1,|Q-q|)).
$$

Choose $v$ pointwise as the square root of the last $P$-average, using a limit at zero. Squaring and integrating gives $\langle f,P_{1/2}f\rangle=\|Pf\|_2^2\le C D_*$. By the spectrum for $|\rho|\le1/2$,

$$
           |\langle f,R_\rho f\rangle|\le C|\rho|^3D_*.
$$

## A two-sided deficit estimate

Take $q=0$, $f=1_E-H$, $D=\int |Q||f|=F-A$ and

$$
 D_s=\int \min(1/s,|Q|)|f|,\qquad
 I_s=\int |f|[\Phi(s|Q|/\sqrt{1-s^2})-1/2].
$$

The sign of $f$ is opposite to that of $Q$ wherever $f\ne0$, apart from null sets. Hence the conditional estimate and the two-block bound give

$$
 \langle f,R_\rho H\rangle=s\varphi_0 D-I_s+O(s^2\delta\sqrt{D_*}).
$$

Here $I_s\asymp sD_s$ uniformly for $0<s\le1/4$, by the positive normal density on a compact interval and monotonicity beyond it. Also $D_*\le D_s\le D$. Although $H$ need not have half volume, we expand only the remainder at $H$, keeping $1/4+sA^2$ from $E$. Thus

$$
 \begin{aligned}
 G(\rho)-J_\rho(E)
 &=s(\varphi_0-F)(\varphi_0+F-2D)+2I_s-sD^2+\mathcal R,\\
 |\mathcal R|&\le C(s^2\delta^2+s^2\delta\sqrt{D_*}+|\rho|^3 D_*).
 \end{aligned}
$$

As $A\to\varphi_0$, $A\le F\le\varphi_0$ forces $D\to0$ and $m\to0$ by the compactness lemma. On $|Q|>1$ use the bounded fourth moment to get $D\le D_*+C D_*^{3/4}$. Choose an absolute $\eta>0$ small enough that $A>\varphi_0-\eta$ ensures all preceding smallness assumptions, and $sD^2\le I_s$. Absorbing the error by decreasing the correlation bound then yields

$$
             G(\rho)-J_\rho(E)\asymp s(\delta^2+D_s).
$$

For $0<A\le\varphi_0-\eta$ the left side is comparable to $s$ by Parseval and $G(\rho)=1/4+s\varphi_0^2+O(s^3)$. On this range $\delta^2+D_s$ is bounded above, and also away from zero. Otherwise $m^2\le\delta\to0$ gives $F\to\varphi_0$ by the Fourier expansion, while $D_*\to0$ implies $D\to0$, a contradiction. Thus the same two-sided comparison holds for every $A>0$. At $A=0$ the deficit is comparable to $s$.

## Dimension and sharpness

Since $\delta^2\ge1/(4n)$, the lower dimension bound follows. For the exterior of the half-volume ball, symmetry and monotonicity give $Q=(|x|^2-n)/\sqrt{2n}$ with $\delta^2=1/(4n)$. The distribution at zero differs from $1/2$ by $O(\delta)$ by the regularized sine formula and $|\phi(t)-e^{-t^2/2}|\le C\delta |t|^3(1+|t|)^{-100}$. Inversion also gives density within $O(\delta)$ of the normal density uniformly. Thus the median is $O(n^{-1/2})$, and $f$ is supported between the median and zero, giving $D\le C/n$. This proves the upper estimate in large dimension, and Parseval covers the finitely many other dimensions after increasing the constant. The ball and its complement have the same stability. They have zero first moment, and $S_\rho(E)\le J_\rho(E)$ for $\rho<0$. This proves the claims about the supremum and its nonattainment.

## Comparing with equal coefficients

We now change the threshold to the median. Replace $E$ by its complement if necessary so $S_3\ge0$. Let $b=(2n)^{-1/2}$, $Q_b=b(|x|^2-n)$, and use subscript $b$ for the corresponding equal-coefficient quantities. Set

$$
 \begin{aligned}
 L&=S_4-b^2/2=\sum_i(\lambda_i^2-b^2)^2,\\
 V&=S_4-2S_3^2=\sum_i(\lambda_i^2-2S_3\lambda_i)^2,\\
 e&=L+V,\qquad h=S_3-b/2,\qquad r=|h|+e .
 \end{aligned}
$$

Both losses are nonnegative and $e=0$ forces all coefficients to be $b$. As $2(S_3^2-b^2/4)=L-V$ and $S_3\ge0$, we have $h^2\le e/2$, $b|h|\le e$, $r\le C\sqrt e$ and $\delta r\le Ce$ by $\delta\le\sqrt L+b/\sqrt2$. Also $b\le m$ and $e\le2\delta^2\le m^2$. The probability measure $\mu=2\sum_i\lambda_i^2\delta_{\lambda_i}$ has first two moments $2S_3,2S_4$, so $\int(v-b)^2d\mu=2L-4bh\le Ce$. Denote general minus equal-coefficient quantities by $\Delta$. For a smooth function $K$ on $[-m,m]$,

$$
 \begin{aligned}
 \int K\,d\mu-K(b)
 &=2h K'(0)+O(e\|K''\|_\infty)\\
 &=2h K'(0)+L K''(0)+O(me\|K'''\|_\infty).
 \end{aligned}
$$

Expand at $b$ and use $b|h|\le e$, then apply the first line to the remainder after subtracting the Taylor polynomial of degree two at zero.

Let $q$ be the median of $Q$, $H=1_{\{Q>q\}}$, $T=\mathbb E QH$ and $H_b=1_{\{Q_b>q_b\}}=1_{B_n^c}$ almost everywhere. Define $K_t(v)=(-itv-\tfrac12\log(1-2itv))/(2v^2)$ with continuous extension at zero. The second-order integral remainder of the numerator gives $\|\partial_v^j K_t\|_\infty\le C_j |t|^{j+2}$ for $0\le j\le3$. As $\log\phi=\int K_t\,d\mu$, with $U_t=-4it^3/3$ and $P_t=2t^4$,

$$
 \begin{aligned}
 \log\phi&=-t^2/2+U_t S_3+O(\delta^2|t|^4),\\
 \Delta\log\phi&=U_t h+P_t L+O(me|t|^5)=U_t h+O(e|t|^4).
 \end{aligned}
$$

Along the log segment at parameter $\theta$ from the equal end, the exponential differs from $e^{-t^2/2}[1+U_t(b/2+\theta h)]$ by $O(\delta^2(|t|^4+|t|^6)(1+|t|)^{-100})$. This follows by expansion from the Gaussian log using the same decay at both ends. Multiply by $\Delta\log\phi$ and integrate, using $\delta^2|h|\le Cme$. With $w_j(t)=(1+|t|)^{-j}$,

$$
 \begin{aligned}
 \Delta\operatorname{Re}\phi
 &=e^{-t^2/2}\left[P_t L+\tfrac12 U_t^2\Delta(S_3^2)\right]
                           +O(me|t|^5 w_{80}(t)),\\
 \Delta\phi&=e^{-t^2/2} U_t h+O(e|t|^4 w_{80}(t)).
 \end{aligned}
$$

The absolute-moment identity now gives

$$
 \Delta\mathbb E Q_+=\varphi_0[-2L+\tfrac83\Delta(S_3^2)]+O(me).
$$

## Median correction

Let $g$ be the density of $Q$ and $C(y)=\Pr(Q\le y)-1/2$. The one-sided sine formula at zero integrates $-\operatorname{Im}\phi(t)/(\pi t)$ on the positive half-line. Use the preceding difference estimate and the individual expansion at the Gaussian log. Density inversion and multiplication by frequency for the derivative give

$$
 \begin{aligned}
 C(0)&=\tfrac43\varphi_0 S_3+O(\delta^2),&
 \Delta C(0)&=\tfrac43\varphi_0 h+O(e),\\
 \|g-\varphi\|_\infty+\|g'-\varphi'\|_\infty&\le C_1\delta,&
 \|\Delta g\|_\infty&\le C_1 r .
 \end{aligned}
$$

The density stays positive near zero so $|q|+|q_b|\le C_2\delta$. On this interval write $C(y)=\varphi_0(y+4S_3/3)+R(y)$. Then $|R|\le C_3\delta^2$, $|R'|\le C_3\delta$ and $|\Delta R|\le C_3 e$ at the same argument by $\delta r\le Ce$. Comparing the two zero equations first gives $|q-q_b|\le C_4 r$, then

$$
            q=-4S_3/3+O(\delta^2),\qquad q-q_b=-4h/3+O(e).
$$

Since $T=\mathbb E Q_++\int_0^q C(y)\,dy$, with oriented integrals,

$$
 T=\mathbb E Q_+-\tfrac89\varphi_0 S_3^2
  +\tfrac12\varphi_0(q+4S_3/3)^2+\int_0^q R(y)\,dy .
$$

The last two terms have differences $O(me)$. For the square use the sum and difference of its factors. For the integral use $O(\delta e)$ at common endpoints and $O(\delta^2 r)$ for the endpoint change. Combining the absolute-moment and median formulas yields

$$
                   T_b-T=\varphi_0(\tfrac{10}9 L+\tfrac89 V)+O(me).
$$

## Comparison of the higher projections

Use the joint characteristic function above with the phase $e^{-i(t+u)q}$ included, writing the result as $\chi$. With $\ell=|t|+|u|$ and the eigenvalues $\alpha,\beta$ used there,

$$
 \log\chi=\int(K_\alpha+K_\beta)\,d\mu-i(t+u)q,\qquad
        \partial_s^2\chi=(tu)^2 B\chi.
$$

The log difference is $O(r(1+\ell)^4)$ and its real part $O(e(1+\ell)^4)$ since the linear term of the kernel in $v$ is imaginary. Either log has imaginary part $O(\delta(1+\ell)^3)$. Interpolate the exponentials and use $\delta r\le Ce$ to get

$$
 |\Delta\chi|\le C r(1+\ell)^{-90},\quad
 |\Delta\operatorname{Re}\chi|\le C e(1+\ell)^{-90},\quad
 |\operatorname{Im}\chi|\le C\delta(1+\ell)^{-90}.
$$

With $D(v)=(1-2i\alpha v)(1-2i\beta v)$ the derivative factor is

$$
 B=\left(\int D(v)^{-1}d\mu\right)^2+4\int v^2D(v)^{-2}d\mu .
$$

Each integrand has first and second derivatives bounded by $C(1+\ell)^2$ with purely imaginary or zero first derivative at zero. The kernel comparison and $\int |v|d\mu\le\sqrt2\delta$ give

$$
 |\Delta B|\le Cr(1+\ell)^4,\quad
 |\Delta\operatorname{Re}B|\le Ce(1+\ell)^4,\quad
 |\operatorname{Im}B|\le C\delta(1+\ell)^2 .
$$

Thus $|\Delta\operatorname{Re}\partial_s^2\chi|\le C(tu)^2 e(1+\ell)^{-80}$. The regularized sine product argument, subtracting the constant and first-order term in $s$ on each side, proves

$$
                    |\Delta\langle H,R_\rho H\rangle|\le C s^2 e .
$$

For the second projection, coordinate sign symmetry removes mixed terms. Gamma integration by parts with a smoothed step, then inversion or convolution with one added exponential, gives

$$
 \Pi_2 H=\sum_i\lambda_i G(\lambda_i)(x_i^2-1),\qquad
 G(v)=\int_0^\infty g(q-2vw)e^{-w}\,dw.
$$

Indeed integrating $(x_i^2-1)1_{\{Q>q\}}$ against the Gaussian law supplies $2\lambda_i$ times the density at $q$ with the shape of $x_i^2/2$ raised by one. The formula also holds with zero coefficient by independence. As $|g'(y)|\le C(\delta+|y|)$, we have $|G'(v)|\le Cm$ on $[-m,m]$. Replace all $G(\lambda_i)$ by $G(b)$ and use the bound on $\int(v-b)^2d\mu$. Orthogonal projection onto the span of $Q$ is the best such constant choice, so

$$
 U=\Pi_2H-TQ,\qquad \|U\|_2\le Cm\sqrt e .
$$

At the equal end the remainder is zero. The degree-two difference and the higher estimate now give

$$
 S_\rho(B_n)-S_\rho(\{Q>q\})
      =s(T_b^2-T^2-\|U\|_2^2)+O(s^2 e)\asymp s e
$$

for small $m,|\rho|$, since $T,T_b\to\varphi_0$. Both sides are zero when $e=0$.

## A conditional comparison with a real coefficient

Here is a common estimate for an equal scale $d$ of either sign. Let $\mu=2\sum_i\lambda_i^2\delta_{\lambda_i}$ and let $Q_d$ denote $2d(G_p-p)$ with $p=1/(4d^2)$, $G_p$ a rate-one gamma variable. Use a standard normal at $d=0$. Write $g_d$ for its density. The one-variable log kernel is

$$
 K_t(v)=\frac{-itv-\tfrac12\log(1-2itv)}{2v^2},\qquad K_t(0)=-t^2/2.
$$

Let $q$ be an upper quantile of $Q$ with $|q|$ small, $H=1_{\{Q>q\}}$, $T=\mathbb E[QH]$, $U=\Pi_2H-TQ$ and $T_d(q)=(1+2dq)g_d(q)$. The last quantity is the upper integral at threshold $q$ by gamma integration by parts, including the reflected law. Suppose $\gamma_n(E)=\mathbb E H$ and $Q$ is its normalized projection. Define

$$
 f=1_E-H,\quad D=\int |Q-q||f|=T-A,\quad
 D_s=\int \min(1/s,|Q-q|)|f|,\quad D_*=D_1 .
$$

For $|d|\le m$, assume that parameters $B\ge0$ and $\eta\ge m+|q|$ satisfy, with fixed implicit constants,

$$
 \int(v-d)^2d\mu(v)\le C B,\quad
 \|U\|_2+|T-T_d(q)|\le C\eta\sqrt B .
$$

We use $B\le1$. For sufficiently small $m,|q|,s>0$ (allowing $q=0$) we prove

$$
 -\langle f,P_\rho H\rangle
     =M_s+O\big(s(\eta+s)\sqrt{B D_*}\big),
       \qquad c sD_s\le M_s\le C sD_s .
$$

### A monotone comparison function

Project $w\in\mathbb R$ onto the half-line $1/2+dw_*\ge0$ to obtain $w_*$, with $w_*=w$ at $d=0$. For $d\ne0$ let $p_s(w)$ be the probability of exceeding $q$ for

$$
 2d(1-s)G_{p+N}-1/(2d)+s(w-w_*),\qquad
 N\sim{\rm Poisson}\left(\frac{s(1+2dw_*)}{4d^2(1-s)}\right).
$$

Conditionally on $N$ use the indicated gamma law. For $d=0$ use a normal of mean $sw$ and variance $1-s^2$. Inside the half-line, Poisson increments add independent gamma increments for increasing mean. For $d<0$ the mean decreases with $w$ but the multiplier reverses order, so in both cases $p_s$ is nondecreasing. Outside the half-line the deterministic shift is increasing and the two pieces join continuously.

Write $D(v)=1-2it(1-s)v$ in frequency calculations. The comparison log characteristic function is

$$
 L_s^d(t)=K_{(1-s)t}(d)+itsw
          -2t^2s(1-s)(1/2+dw_*)/D(d)
$$

by the gamma and Poisson transforms. It also gives the normal at $d=0$. The $s$ derivative at zero is $it[w_* /(1-2itd)+w-w_*]$. The regularized sine inversion therefore gives

$$
 \partial_s p_0(w)=T_d(q)w_*+g_d(q)(w-w_*).
$$

In fact division by $1-2itd$ adds one gamma shape without changing centering, and the density at $q$ becomes $(1+2dq)g_d(q)$.

On the two open pieces the $w$ derivative of the log is $its/D(d)$ inside and $its$ outside. Thus $p_s'(w)/s$ is the density at $q$ of the comparison law with one independent $2d(1-s)G_1$ added inside, and of the unmodified law outside. This follows by sine inversion, with the factor $it$ canceling the denominator. Both characteristic functions have the uniform decay $C(1+|t|)^{-100}$ from the centered part, since $1/2+dw_*\ge0$. Indeed for $d\ne0$ the centered modulus is $(1+4(1-s)^2t^2d^2)^{-1/(8d^2)}$ and the chord bound applies. Consequently $0\le p_s'(w)\le Cs$ globally on each piece.

For $|w-q|\le1/s$ the two densities at $q$ differ from $\varphi(q-sw)$ by $o(1)$ uniformly as $m,s\to0$ with $|q|\le1/2$. After subtracting the mean term $itsw$, the log tends to $-t^2/2$ for every fixed frequency since $s|dw_*|\le |d|(1+s|q|)$ and $K_{(1-s)t}(d)\to-t^2/2$. The extra exponential factor tends to one as well. The uniform integrable bound gives uniform density convergence by inversion, or by applying dominated convergence along each sequence. Hence $p_s'(w)\ge cs$ on this range on both pieces, since $|q-sw|\le2$. Integrate and use monotonicity past the range to obtain

$$
 M_s=-\langle f,p_s(Q)-p_s(q)\rangle\asymp sD_s .
$$

The signs are fixed because $f$ is nonnegative below the threshold and nonpositive above it.

### The conditional error

Set $w=Q(x)$ and

$$
 U_1=\sum_i\lambda_i(\lambda_i-d)(x_i^2-1),\quad
 U_2=\sum_i\lambda_i^2|\lambda_i-d|x_i^2,\quad
 W=1+|w|+(|U_1|+U_2)/\sqrt B .
$$

For $B=0$ the nonzero scales coincide and the two conditional laws below are identical, by their log formulas. Otherwise the squared coefficient sum of $U_1$ is $O(B)$ and the sum for $U_2$ is $O(\sqrt B)$ by Cauchy-Schwarz. Also

$$
       \sum_i\lambda_i^2 x_i^2=1/2+dw+U_1\ge0,\qquad
          |d|\,|w-w_*|\le |U_1|.
$$

The true conditional variable $Q(\sqrt s\,x+\sqrt{1-s}Y)$ has log characteristic function

$$
 L_s(t)=\int K_{(1-s)t}\,d\mu+itsw
              -2t^2s(1-s)\sum_i\lambda_i^2 x_i^2/D(\lambda_i).
$$

For $0\le j\le2$ we have

$$
 |\partial_s^j(L_s-L_s^d)|\le C\sqrt B W |t|^2(1+|t|)^4 .
$$

For the first term use the integral Taylor remainder of the numerator in $K$ at zero, which gives $|\partial_v\partial_s^j K_{(1-s)t}(v)|\le C |t|^3(1+|t|)^2$, and $\int|v-d|d\mu\le C\sqrt B$. Replacing $1/D(\lambda_i)$ by $1/D(d)$ in the sum costs $C|t|(1+|t|)^2U_2$ up to two derivatives by the mean value theorem. The remaining error in the numerator is bounded by $2|U_1|$. The first two derivatives of each log are $O(W(1+|t|)^4)$. Both characteristic functions satisfy the stated decay, using the chord estimate and the nonpositive real part of the noncentral term. The same true-law estimate holds up to $s=1/2$ and gives the conditional density bound used in the two-block argument.

Interpolate on the log segment and differentiate twice. After division by $|t|$ in the sine formula the difference of second derivatives is bounded by $C\sqrt B W^4|t|(1+|t|)^{-75}$, integrable. Thus $|\partial_s^2(P_{\sqrt s}H(x)-p_s(w))|\le C\sqrt B W^4$. At zero the difference is constant in $x$, and the first term has right derivative $\Pi_2 H$ almost everywhere by the $L^2$ Hermite difference quotient and a pointwise convergent subsequence. Evenness gives

$$
 \begin{aligned}
 P_\rho H(x)-p_s(w)={}&\text{constant}
  +s[(T-T_d(q))w+U(x)\\
   &\hspace{20mm}+(T_d(q)-g_d(q))(w-w_*)]+O(s^2\sqrt B W^4).
 \end{aligned}
$$

As $|T_d(q)-g_d(q)|\le C|d||q|$, the last linear term is bounded by $C\eta\sqrt B W$. The weights split into blocks with bounded eighth moments. So does $|U|/(\eta\sqrt B)$ by the norm hypothesis and the diagonal quadratic form of $U$. Thus $\int |f|W^4\le C\sqrt{D_*}$ and $\int|f||U|\le C\eta\sqrt{B D_*}$ by the two-block argument. Pairing the expansion with $f$ proves the conditional comparison.

## Returning to the set

We have $\Pi_2 f=-D Q-U$ and $\int f=0$. Since $H$ is even, the two-block estimate yields

$$
 \begin{aligned}
 J_\rho(E)-S_\rho(\{Q>q\})
 &=-2M_s+s(D^2+\|U\|_2^2)\\
 &\quad+O\big(s(\eta+s)\sqrt{B D_*}+|\rho|^3 D_*\big).
 \end{aligned}
$$

Here $D\le D_*+C D_*^{3/4}$ by Hölder on $|Q-q|>1$, using the bounded fourth moment. Consequently for every fixed $\xi>0$ and all sufficiently small $\eta,D_*,|\rho|$,

$$
 -C sD_s-\xi sB\le J_\rho(E)-S_\rho(\{Q>q\})\le -c sD_s+\xi sB
$$

by $D_*\le D_s$ and the product inequality. This estimate controls the error even if $B$ vanishes much faster than the inverse dimension.

## The deficit in a fixed large dimension

Apply the conditional comparison with $d=b$, $B=e$ and $\eta=Cm$. Indeed $|q|\le C\delta$, $\|U\|_2\le Cm\sqrt e$, and

$$
 |T_b-T_b(q)|\le C\delta |q-q_b|\le Ce
$$

by integrating $y g_b(y)$ between the thresholds. Here $T_b$ without argument always uses $q_b$. The estimate for $T_b-T$ and $e\le m^2$ give $|T-T_b(q)|\le Cm\sqrt e$. Taking $\xi$ smaller than half the lower comparison constant for the two median events yields

$$
                S_\rho(B_n)-J_\rho(E)\asymp s(e+D_s)
$$

provided $m,D_*,|\rho|$ are sufficiently small. In this formula $D_s$ uses the median $q$, and $S_3\ge0$ fixes the orientation. All constants are absolute.

For $A\to\varphi_0$, the absolute-moment lemma forces $m\to0$ since $A\le\mathbb E Q_+\le\varphi_0$. Moreover $D_*\le D=T-A\le\varphi_0-A$. Choose $\epsilon>0$ fixed so $A>\varphi_0-\epsilon$ suffices. Choose $N$ so large that $T_b>\varphi_0-\epsilon/2$ for every $n\ge N$, by the central limit theorem and uniform integrability. When $A\le\varphi_0-\epsilon$, Parseval gives a deficit comparable to $s$ for small $|\rho|$, including $A=0$.

For $A>0$ in this latter range the two-sided formula remains valid. Indeed $e+D_s$ is bounded, and if it tended to zero then $D_*\to0$ would force $D\to0$ by Hölder. The fourth moments are bounded and medians are bounded by the unit second moment. Along a subsequence with $n\to\infty$ we have $\delta^2=L+b^2/2\to0$, so $T\to\varphi_0$ by the median expansion. Along any fixed-dimension subsequence take a coefficient limit. The condition $e=0$ forces equal positive coefficients, so $T\to T_b$ by convergence of the upper integral. In either case $A=T-D$ contradicts its gap. Thus the comparison holds across the stated range.

## Distance to the ball and sharp orders

Write $d(E)$ for the smaller distance in Gaussian symmetric difference to $B_n$ and its complement. In the near-optimal case $A>\varphi_0-\epsilon$, the density bound and a split at $|Q-q|=\sqrt{D_*}$ yield $\|f\|_1\le C\sqrt{D_*}$. Also

$$
 \frac{b^2}{2}\sum_i(\lambda_i-b)^2
 \le\sum_i(\lambda_i-b)^2[\lambda_i^2+(\lambda_i+b)^2]\le Ce
$$

by completing the square and using $L$ and the weighted second moment about $b$. On $H\ne H_b$,

$$
 |Q-q|\le |q-q_b|+|(Q-Q_b)_I|+|(Q-Q_b)_J|.
$$

Use a union bound with three times each summand. For the term involving $I$, condition on that block and use the bounded density of $Q_J$ to get probability at most $C\mathbb E|(Q-Q_b)_I|$. Interchange the blocks for the other term. Therefore $\|H-H_b\|_1\le C(r+\|Q-Q_b\|_2)\le C\sqrt{ne}$. This and the deficit comparison give $S_\rho(B_n)-J_\rho(E)\ge c s d(E)^2/n$. The case away from the optimum follows from $d(E)\le1$. Dividing by $s$ and taking $\rho\to0$ proves the degree-two version.

For sharpness take the half-volume ball in just $\lfloor n/2\rfloor$ coordinates with the remaining coordinates free. Its stability differs from the full ball by $O(s/n)$ by the dimension estimate above. The two normalized squared radii converge jointly to normals of correlation $1/\sqrt2$ by the independent block central limit theorem, with medians tending to zero. Hence $d(E)\to1/4$ by the quadrant formula. The factor $1/n$ cannot be improved in order. At any fixed sufficiently large dimension exchange mass $u$ immediately inside the sphere for the same mass immediately outside in concentric shells. Then $d(E)=2u$ for small $u$. The potential is Lipschitz on this shell and the radial density is positive at the boundary, so the linear loss is $O(u^2)$ at fixed small positive correlation. The self-interaction is nonnegative by the spectrum and the exchange has zero mean vector. This rules out any smaller distance exponent.

## Reproduction

In the code directory run **node 157D-verify.cjs** for exact polynomial and rational identities involving determinants, Fourier coefficients, conditional variance and the deficit formula. The Fourier bounds, limiting steps and compactness argument require the analysis given here.

Run **node 157E-verify.cjs** for the coefficient losses, median correction, shifted conditional law and projection identities. These exact checks cover selected algebraic steps. No numerical value of the correlation bound or the starting dimension is needed or supplied.
