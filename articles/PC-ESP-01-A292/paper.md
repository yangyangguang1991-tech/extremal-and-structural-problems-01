# The half-measure supremum and dimensional convergence at low correlation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A292

At half volume the dimension-free optimum at small correlation is a Gaussian quadrant probability with squared correlation. We bound the gap in each finite dimension and give a two-sided estimate in terms of the fourth power sum of the quadratic coefficients and the disagreement with a quadratic threshold.

## Problem and theorem

Let $X,Y$ be independent standard Gaussian vectors in $\mathbb R^n$. Write $\gamma_n$ for their common law. For $0<|\rho|<1$ set

$$
 \begin{aligned}
 P_\rho f(x)&=\mathbb E f(\rho x+\sqrt{1-\rho^2}Y),\\
 S_\rho(E)&=\langle 1_E,P_\rho 1_E\rangle,\qquad m(E)=\int_E x\,d\gamma_n,\\
 J_\rho(E)&=S_\rho(E)-\rho|m(E)|^2 .
 \end{aligned}
$$

[Heilman's research statement, Conjecture 4](https://stevenheilman.org/~heilman/recentv13.pdf#page=12) asks about round cylinders for symmetric sets at positive correlation. See [Heilman's paper](https://arxiv.org/pdf/1511.00382#page=5) for the one-dimensional low-correlation result and the obstruction to using only balls and their complements of the full ambient dimension in general. All equality statements here are modulo null sets.

For $B_n$ the centered ball of mass $1/2$ and $G(\rho)=1/4+\arcsin(\rho^2)/(2\pi)$, there exist absolute constants $c,C,\rho_0>0$ such that for $n\ge1$ and $0<|\rho|<\rho_0$,

$$
 \frac{c\rho^2}{n}\le G(\rho)-\sup_{\gamma_n(E)=1/2}J_\rho(E)
 \le G(\rho)-S_\rho(B_n)\le\frac{C\rho^2}{n}.
$$

Consequently the supremum of ordinary stability over all dimensions at half volume on symmetric sets, or sets of zero first moment, is exactly $G(\rho)$ and is never attained in finite dimension. For negative correlation this also holds on all sets of that volume.

The proof also identifies the same truncated discrepancy in both directions of the estimate, using cutoff $1/\rho^2$. The statement about the supremum does not by itself identify the optimizer within each dimension.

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

## Reproduction

In the code directory run **node 157D-verify.cjs** for exact polynomial and rational identities involving determinants, Fourier coefficients, conditional variance and the deficit formula. The Fourier bounds, limiting steps and compactness argument require the analysis given here.
