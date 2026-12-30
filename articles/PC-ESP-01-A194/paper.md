# Spaced Dicke states and a lattice theorem for binomial moments

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A194

We determine the leading asymptotic constant for a class of symmetric pure qubit states. Their occupied Dicke weights are separated by at least $r+1$, all $r$-site marginals are fully separable and all $(r+1)$-site marginals are genuinely multipartite entangled. If $L(r)$ is the smallest admissible number of sites with $N\ge r+2$, then
$$
L(r)=(1/2+o(1))r^2 .
$$
For each $\varepsilon>0$ all sufficiently large $r$ admit every $N\ge(1/2+\varepsilon)r^2$. The weights can be restricted to interior multiples of $r+1$. Conversely every such spaced construction, even on a nonuniform support including endpoints, satisfies
$$
N\ge (r+1)\lfloor r/2\rfloor+1+(r\bmod 2).
$$
The lower bound concerns this spacing requirement. Closer weights may allow cancellations. We exclude $N=r+1$ because with no required loss a superposition of the two endpoint strings already works.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

The loss count is $m=N-r-1$. The upper bound realizes both kinds of resistance at the smallest possible local dimension, two. The proof proceeds through a lattice problem for binomial moments. It uses angular frequencies throughout.

## A lattice theorem

Set $(x)_j=x(x-1)\cdots(x-j+1)$, $(x)_0=1$, and define
$$
q_j(k)=\frac{(k)_j}{(N)_j},\qquad C_r=\operatorname{conv}\{(p,p^2,\ldots,p^r):0\le p\le1\}.
$$
These moment bodies have nonempty Euclidean interiors by Vandermonde independence. If $K$ has the binomial distribution with parameters $N,p$, then $\mathbf E q_j(K)=p^j$ by counting ordered successes.

**Theorem.** Fix $B>0$ and $0<\eta<2$. For all sufficiently large integers $r$, let $N,h$ be positive integers with
$$
r^2/N\le B,\qquad rh/N\le2-\eta.
$$
For every residue $b$ modulo $h$ the set
$$
G=\{k\in\mathbb Z:0<k<N,\ k\equiv b\pmod h\}
$$
admits a probability vector $w^*$ whose first $r$ moments $\mathbf E_{w^*}q_j$ lie in the interior of $C_r$. It also admits a probability vector $w$ with moments in $C_r$ through order $r$ and outside $C_{r+1}$ through order $r+1$. The latter implication holds for every nonempty finite interior support admitting $w^*$, provided $2\le r<N$.

The grid may have fewer than $r+1$ points. In particular the first conclusion does not require a full-dimensional grid hull.

## Separating polynomials and a local limit

Assume failure of the first assertion along a sequence with $r\to\infty$. The grid is nonempty eventually since $N/h\ge r/(2-\eta)$. Weak separation of the grid moment hull from the open moment body gives an affine functional nonnegative on the grid hull and nonpositive on $C_r$ by continuity. Evaluating it at coordinates $q_j(Nx)$ gives a real polynomial $P_r$ of degree at most $r$. The distinct degrees and nonzero separating normal ensure that it is nonzero. We have
$$
P_r(k/N)\ge0\ (k\in G),\qquad
\mathbf E P_r(K/N)\le0\quad(0\le p\le1).
$$

Take a nonnegative smooth probability density $\rho$ with compact support $E\subset(0,1)$ and $\|\rho\|_\infty<2/(2-\eta)$. Convolve a uniform density on a sufficiently long interior interval with a narrow smooth probability kernel. Write
$$
U(z)=\int_{\mathbb R}\log|z-y|\,\rho(y)\,dy,\qquad u(x)=U(x)\quad(x\in\mathbb R).
$$
Rescale by a positive factor so that $\max_E |P_r|e^{-rU}=1$, attained at $x_r$. Then
$$
|P_r(z)|\le e^{rU(z)}\qquad(z\in\mathbb C).
$$
Indeed $\log|P_r|-rU$ is subharmonic off $E$ and nonpositive on $E$. Continuity of $U$ follows by integrating the logarithmic singularity against a bounded density. Near infinity $U(z)-\log|z|\to0$ and the degree bound gives an upper bound. The removable singularity theorem for bounded-above subharmonic functions extends the difference at infinity on the sphere. The maximum principle now gives the assertion. For background on the potential see [Saff's survey](https://arxiv.org/abs/1010.3760).

Locally uniformly for real $x$,
$$
U(x+s+it)=u(x)+u'(x)s+\pi\rho(x)|t|+o(|s|+|t|).
$$
Translation under the integral gives $u'(x)=\int\log|x-y|\rho'(y)\,dy$. This derivative is continuous and bounded, using differentiation of the original kernel far from $E$. For $t>0$ the normal derivative is the convolution with $t/(x^2+t^2)$, a kernel of mass $\pi$ concentrating at zero. Uniform continuity gives convergence to $\pi\rho(x)$ uniformly. Integrate in height at $x+s$ and use reflection below the axis.

Define entire functions
$$
F_r(z)=P_r(x_r+z/r)\exp\{-ru(x_r)-u'(x_r)z\}.
$$
Pass to a subsequence with $x_r\to x_0\in E$, $r^2/N\to\beta\in[0,B]$ and $\Delta_r=rh/N\to\Delta\in[0,2-\eta]$. The potential estimate and expansion give local uniform boundedness. By Montel's theorem take a further subsequence converging uniformly on compact sets to an entire function $F$, real on the real axis, satisfying
$$
|F(0)|=1,\qquad |F(z)|\le e^{\sigma|\operatorname{Im}z|},\qquad \sigma=\pi\rho(x_0).
$$
On the entire real line the global estimate and the bounded derivative give
$$
|F_r(t)|\le\exp(2\|u'\|_\infty|t|).
$$

## Binomial averaging becomes convolution

For any fixed real $v$ take $p=x_r+v/r$, admissible eventually since $E$ stays away from both endpoints. Let $T_r=r(K/N-x_r)$. Then
$$
T_r\ \Longrightarrow\ v+Z,\qquad Z\sim\mathcal N(0,\tau^2),\qquad
\tau^2=\beta x_0(1-x_0).
$$
For positive limiting variance this follows from the triangular-array central limit theorem since individual centered increments are bounded by $r/N\to0$. At zero variance use the second moment about $v$. Hoeffding's inequality yields
$$
\Pr(|T_r-v|\ge t)\le2e^{-2Nt^2/r^2}\le2e^{-2t^2/B}\quad(t>0).
$$
These tails give uniform integrability even after multiplying by $\exp(3\|u'\|_\infty |T_r|)$. Multiplying the binomial sign inequality by $e^{-ru(x_r)}$, truncating the tails and using compact convergence gives
$$
0\ge\lim_r\mathbf E[e^{u'(x_r)T_r}F_r(T_r)]
=\mathbf E[e^{u'(x_0)(v+Z)}F(v+Z)] .
$$
Completing the square translates the Gaussian center to $v+\tau^2u'(x_0)$ and multiplies by a positive factor. Let $G_\tau$ denote the centered Gaussian measure, including the point mass for $\tau=0$. As $v$ is arbitrary,
$$
(G_\tau*F)(x)\le0\qquad(x\in\mathbb R).
$$

In scaled coordinates the lattice spacing is $\Delta_r$ and the interval endpoints tend to opposite infinities. If $\Delta=0$, approximate every real point by lattice points. The polynomial signs give $F\ge0$ everywhere on the line, contradicting the convolution inequality and $|F(0)|=1$. For $\Delta>0$ take a convergent subsequence of the least nonnegative scaled lattice points. Its limit $\theta$ gives
$$
F(\theta+j\Delta)\ge0\quad(j\in\mathbb Z),\qquad
\sigma\Delta<2\pi .
$$
The strict frequency inequality follows from the density bound.

## Sampling with a positive test function

Use $\widehat H(\xi)=\int H(t)e^{-it\xi}\,dt$. Choose $\omega>0$ with $\sigma+\omega<2\pi/\Delta$. Take a real even nonzero smooth function compactly supported in $(-\omega/2,\omega/2)$ and square its inverse Fourier transform to obtain $g$. It is nonnegative and Schwartz, with $\widehat g$ smooth and supported in $(-\omega,\omega)$ by the convolution formula. The inverse transform extends to a nonzero entire function, so $g$ is positive except at isolated real points.

Let $V=G_\tau*g$ and $H=FV$. Then $V\ge0$ and $\widehat V=e^{-\tau^2\xi^2/2}\widehat g$. The bound on $F$ and Cauchy's estimates on unit circles give bounded derivatives of every order on the line. Hence $H$ is Schwartz. In fact $\widehat H(\xi)=0$ for $|\xi|>\sigma+\omega$. To verify this directly, extend $V$ by Fourier inversion and integrate twice by parts in frequency when $|t|\ge1$. The resulting estimate, using the integral itself for small $t$, is
$$
|V(t+iy)|\le C(1+|y|)^2e^{\omega |y|}(1+|t|)^{-2}.
$$
For $\xi>\sigma+\omega$ shift the transform integral to height $-Y$. At each fixed $Y$ the vertical sides tend to zero as their distance from the origin increases. The horizontal integral is bounded by a constant times $(1+Y)^2 e^{-(\xi-\sigma-\omega)Y}$, tending to zero. Shift upwards for negative frequencies.

Periodize $H$ at step $\Delta$. All nonconstant Fourier coefficients vanish since the frequencies are $2\pi j/\Delta$. Absolute convergence, the lattice signs and symmetry of the Gaussian give
$$
\begin{aligned}
0&\le\Delta\sum_{j\in\mathbb Z}H(\theta+j\Delta)\\
&=\int_{\mathbb R} F(t)V(t)\,dt
=\int_{\mathbb R}(G_\tau*F)(t)g(t)\,dt\le0 .
\end{aligned}
$$
Continuity and the positivity of $g$ off isolated points force $G_\tau*F$ to vanish identically. For $\tau=0$ this is already impossible. Otherwise the entire function
$$
z\longmapsto\int_{\mathbb R}F(t)e^{-t^2/(2\tau^2)}e^{zt}\,dt
$$
vanishes at each real $z$ by the convolution identity at $\tau^2 z$. It vanishes on the imaginary axis too. Fourier uniqueness and continuity give $F=0$, contradicting the normalization. This proves the interior assertion.

## Forcing failure at the next order

For $f(p)=\sum f_j p^j$ let $q_f=\sum f_j q_j$. Let $\mathcal K$ consist of polynomials through degree $r$ with Euclidean coefficient norm one that are nonnegative on $[0,1]$. This set is compact. Membership of the moments in $C_r$ is equivalent by separation to
$$
\sum_k w_k q_f(k)\ge0\qquad(f\in\mathcal K).
$$
At an interior vector $w^*$ in the sense of the moment image all inequalities are strict. Indeed no nonconstant supporting functional can vanish at an interior point, and a nonzero nonnegative constant gives a strict inequality.

Choose a feasible probability vector $w$ maximizing the mean $\bar k$, possible by compactness. Its variance is positive. Concentration at any one interior weight would give
$$
q_2(k)-q_1(k)^2=-k(N-k)/(N^2(N-1))<0.
$$
Suppose its moments through order $r+1$ have a representing probability measure $\mu$ on $[0,1]$. Set $v_k=w_k(k-\bar k)$. The identity $kq_j=jq_j+(N-j)q_{j+1}$ gives
$$
\sum_k v_k q_f(k)=\int[(Np-\bar k)f(p)+p(1-p)f'(p)]\,d\mu(p).
$$
For each active constraint, $f$ vanishes on the support of $\mu$. At interior zeros the derivative vanishes, and at the endpoints the multiplier of the derivative vanishes. Hence the displayed derivative along $v$ is zero.

Now take $d=v+\delta(w^*-w)$ with $\delta>0$ small enough that
$$
\sum_k k d_k=\operatorname{Var}_w(k)+\delta(\mathbf E_{w^*}k-\bar k)>0 .
$$
Every active constraint has strictly positive derivative along $d$. The subset of $\mathcal K$ with nonpositive derivative is compact and disjoint from the active set. If nonempty it has a uniformly positive slack and bounded derivatives. Thus $w+td$ stays feasible for all sufficiently small positive $t$. Its entries sum to one and stay nonnegative since $d_k\ge0$ at zero coordinates. The increase in mean is a contradiction. The lattice theorem follows.

## Entanglement on symmetric support

Every term of positive weight in a pure-state ensemble belongs to the support, as follows by taking the trace against the orthogonal projection onto its kernel. If a permutation-invariant pure vector is a product across a nontrivial cut, take one site on each side. The two-site marginal is $\sigma\otimes\sigma$ with $\sigma$ the common one-site marginal. The swap has expectation one by symmetry and also expectation $\operatorname{tr}(\sigma^2)$. Thus $\sigma$ is pure and the vector is a tensor power. Consequently any biseparable state supported on the symmetric subspace is a mixture of tensor powers. On this support, failure of full separability implies genuine multipartite entanglement.

## From the lattice to qubits

Set $h=r+1$ and $b=0$. For $N\ge(1/2+\varepsilon)r^2$ the two scale inequalities hold for sufficiently large $r$ with constants depending only on $\varepsilon$, since $rh/N\le(1+1/r)/(1/2+\varepsilon)$. Take the second probability vector in the lattice theorem and form
$$
|\psi\rangle=\sum_{k\in G}\sqrt{w_k}|D_{N,k}\rangle,\qquad
|D_{N,k}\rangle=\binom Nk^{-1/2}\sum_{|x|=k}|x\rangle.
$$
The probability of ones at any specified $j$ sites equals $\mathbf E_w q_j$. On retaining $r$ sites no discarded string can be shared between distinct occupied weights. The marginal is diagonal in the Dicke basis and its weight probabilities are determined by these factorial moments through order $r$, by triangular inversion.

Take $p$ from a representing measure through order $r$ and an independent uniform phase $\phi$. Averaging the projectors onto
$$
(\sqrt{1-p}|0\rangle+e^{i\phi}\sqrt p|1\rangle)^{\otimes r}
$$
gives the same diagonal state, proving full separability. A biseparable marginal on $r+1$ sites would be a mixture of powers, and the probabilities of one in those factors would give a representing measure through order $r+1$. This contradicts the choice of $w$. No diagonality was assumed at that order. Every larger marginal and the state itself are genuinely multipartite entangled by tracing down and using symmetric support.

## A lower bound including endpoints

Let $S$ be any occupied support with the required spacing. The squared Dicke amplitudes give probabilities $w_k$. By separability on $r$ sites their normalized factorial moments through order $r$ are the classical moments of a measure $\mu$ on $[0,1]$. Since the $q_j$ form a polynomial basis, $w$ agrees through degree $r$ with a mixture of $\operatorname{Bin}(N,p)$ under $\mu$.

Let $e$ count the endpoints among $S$. Use the nonnegative polynomial on $[0,N]$
$$
H(k)=k^{\mathbf1_{0\in S}}(N-k)^{\mathbf1_{N\in S}}
\prod_{a\in S\setminus\{0,N\}}(k-a)^2 .
$$
Its degree is $2|S|-e$. If this is at most $r$, its expectation under the mixture is zero. Each interior binomial law has strictly positive expectation because the grid of all $N+1$ integers cannot be covered by these roots. Therefore $\mu$ is concentrated at the endpoints. Comparing expectations of $k(N-k)$ then confines $w$ to the same two endpoints. Losing any site destroys all coherence, contrary to entanglement on $r+1$ sites with $N\ge r+2$.

Consequently $2|S|-e>r$. Write $m_0=\lfloor r/2\rfloor$. At least $m_0+1$ nodes are necessary. If there are exactly that many, at most one endpoint occurs for even $r$ and neither occurs for odd $r$. Adding the resulting one or two unused endpoint positions to the minimum span $(r+1)m_0$ gives the claimed bound. More nodes already require a span of at least $(r+1)(m_0+1)$. Combined with the existence theorem this proves the asymptotic constant.

## Relation to prior work and limitations

[Zhang and coauthors, Section III](https://arxiv.org/html/2505.06567v1#S3) use separated Dicke weights for particle loss. [Quinta and Andre](https://arxiv.org/pdf/2610.33160#page=7) allow the local dimension to vary. The [explicit estimate in PC-ESP-01-A173](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A173/paper.md) gives a uniform sufficient size of $8r^2$ for qubit resistance. The compactness argument here gives the leading constant in the spaced class without an effective starting index for each $\varepsilon$. It does not determine a second-order term, nor does it settle the threshold for states with unrestricted support.
