# Parity, Taylor signs and stability of derivative extremizers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W224 · First edition

The parity argument for derivatives separates the convex range from the small-exponent regime. The sign of a lower derivative depends on its parity relative to the order being optimized.

[Lower odd Taylor signs in degrees through 24](../../articles/PC-ESP-01-A224/odd-signs.md) · [Integer certificate](../../articles/PC-ESP-01-A224/odd-orders.py) · [Fourier check](../../articles/PC-ESP-01-A224/odd-direct.py)

## The bound through degree forty

Fix an odd derivative order and a degree at most forty. At sufficiently small positive exponents every lower odd derivative of an extremizer has the prescribed strict sign. The exponent threshold can depend on both parameters. A separate estimate applies in any degree when the two largest frequencies meet the stated bound.

[Proof](../../articles/PC-ESP-01-A224/odd-intervals.md) | [Typeset proof](../../articles/PC-ESP-01-A224/odd-intervals.pdf) | [LaTeX](../../articles/PC-ESP-01-A224/odd-intervals.tex) | [Integer certificate](../../articles/PC-ESP-01-A224/odd-intervals.py) | [Expected results](../../articles/PC-ESP-01-A224/odd-intervals.csv)

## Scope of the combined argument

Convex averaging applies from exponent one. Below one, the parity conclusion uses a separate argument about zeros. Uniformity over a bounded range of degrees at fixed order and a threshold in the order at fixed degree are different assertions. Neither gives a single threshold valid for both unbounded parameters.

## Articles and computations

The notation and programs in the main text follow A224. Each article below links to its complete argument, sources and reproduction instructions.

- [A224 · Parity, signs and endpoint stability for Bernstein-Nikolskii extremizers](../../articles/PC-ESP-01-A224/README.md) · [Full text](../../articles/PC-ESP-01-A224/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A224/code/README.md)
- [A222 · Simple real zeros and Taylor signs for derivative extremizers in the convex range](../../articles/PC-ESP-01-A222/README.md) · [Full text](../../articles/PC-ESP-01-A222/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A222/code/README.md)

## Main text

Maximize $\|G^{(r)}\|_\infty/\|G\|_p$ on trigonometric polynomials of degree at most $n\ge1$, or on entire functions of exponential type at most one in $L^p(\mathbb R)$. Translate and choose the phase so $G^{(r)}(0)=\|G^{(r)}\|_\infty>0$. Here $0<p\le1$ and the norms use Lebesgue measure on a period or on the line. For any $k\ge0$ of the same parity as $r$ write the desired sign as
$$
 (-1)^{(r-k)/2}G^{(k)}(0)>0. \tag{S}
$$
We call the tests with $k\le r$ the lower-order tests. We establish the following ranges.

The question is [Gorbachev, Problem 8](https://arxiv.org/pdf/2609.32072#page=37). See the [survey discussion after equation (29)](https://arxiv.org/pdf/2609.32072#page=16), the [original article by Gorbachev and Martyanov](https://www.mathnet.ru/eng/cheb804) and their [letter to the editor](https://www.mathnet.ru/eng/cheb946). We distinguish alternation in the list of all nonzero Taylor coefficients from alternation restricted to orders of one parity. The latter is the sign property involved in the two estimates discussed in the survey.

- For $n=1,2$ all lower-order tests hold. For $r\ge1$ all orders of the indicated parity work.
- For fixed $r$ any prescribed finite list works in a left neighborhood of one, simultaneously for every degree and for the line.
- For fixed $n$ and $0<p_0\le1$ all orders of the indicated parity work for $p_0\le p\le1$ and all sufficiently large $r$. Thus for fixed $n$ a single left neighborhood of one suffices for all lower-order tests for every $r$.
- For fixed $n$ and fixed even $r$ all even orders work for sufficiently small positive $p$. For $r=3$ or for each sufficiently large fixed odd $r$ the lower-order tests hold for sufficiently small $p$.
- For fixed odd $r$ and each sufficiently large $n$ the lower-order tests hold for sufficiently small $p$, with threshold allowed to depend on both parameters.

These statements do not give a single neighborhood uniform in both $n$ and $r$. The endpoint proof used below is included in the last sections, with the full convex-range argument from [companion note PC-ESP-01-A222](../../articles/PC-ESP-01-A222/paper.md). For $p<1$ taking real parts preserves the designated derivative and strictly improves any genuinely complex competitor after normalization. Existence on the circle follows by compactness. On the line, boundedness of unit-norm competitors and the complex growth bound reviewed below yield existence by normal families and Fatou, with positive derivative ratio from a smooth frequency bump.

## Real zeros in the nonconvex range

The extremum exists by compactness of a coefficient sphere. Fix the phase so that the designated derivative is positive at zero. Taking the real part preserves it and strictly decreases the integral of the $p$th power unless the polynomial is already real on the line.

In fact for every $0<p<1$ and any nontrivial derivative functional of the indicated kind, every such extremizer has degree exactly $n$ and $z^nT(x)$, $z=e^{ix}$, has all $2n$ roots on the unit circle, counted with multiplicity. Otherwise write $T=QS$ with $Q$ real of degree at most $n-1$ and $S$ strictly positive of degree at most one. For a degree drop take $S=1$. For full degree and an off-circle root $z_0$, reality pairs it with $1/\overline{z_0}$. The factor $S(x)=|e^{ix}-z_0|^2$ divides the Laurent polynomial and has the required properties. In the real span of $1,\cos x,\sin x$ choose a nonzero $V$ with $(QV)^{(r)}(0)=0$. Both $S\pm\eta V$ remain positive for small $\eta>0$. Strict concavity of $s^p$ on positive arguments gives
$$
 \tfrac12\int|Q|^p[(S+\eta V)^p+(S-\eta V)^p]<\int|Q|^p S^p,
$$
since $Q,V$ vanish only on null sets. One perturbation contradicts optimality.

## The highest harmonic

For a real polynomial $T=H_n+B$ with nonzero highest harmonic $H_n$ and $\deg B<n$,
$$
 \|H_n\|_p\le\|T\|_p,\qquad
 \|H_n\|_p=\|T\|_p\ \Longrightarrow\ B=0. \tag{H}
$$
Compare the differentiation argument of [Kroo and Saff](https://www.math.vanderbilt.edu/saffeb/texts/88.pdf#page=2). Use [Bernstein's inequality in the full positive range](https://arxiv.org/pdf/2609.32072#page=6), $\|T'\|_p\le n\|T\|_p$, and uniform convergence $n^{-4j}T^{(4j)}\to H_n$. This gives the bound.

For equality, translate and scale to $H_n=\cos nx$. Near this harmonic the real coefficient functional $\int|T|^p$ is smooth. Near each simple zero use $T(x)$ as integration variable with a smooth cutoff supported in the coordinate patch. Derivatives of parameters then act on the smooth inverse Jacobian and cutoff. The remaining region stays away from zero. Thus replacing $|u|^p$ by even smooth mollifications also gives convergence of the first two variations. For a mollification $\phi$ the first variation against $B$ vanishes, since $\phi'(\cos nx)$ has only odd multiples of frequency $n$. The second variation equals the average of $\phi''(\cos nx)$ times $\int B^2$ since its first factor has period $\pi/n$ and $B^2$ has degree at most $2n-2$.

The limiting average is $J''(0)$ where $J(t)=(2\pi)^{-1}\int_0^{2\pi}|\cos x+t|^p\,dx$. For $|t|<1$,
$$
 (1-t^2)J''+(2p-1)tJ'-p^2J=0.
$$
Integrate the derivative in $x$ of $\sin x\,\phi'(\cos x+t)$, then pass to the limit by the same coordinate changes. With $u=\cos x+t$ use the distribution identities $u(|u|^p)'=p|u|^p$ and $u(|u|^p)''=(p-1)(|u|^p)'$. In particular $J''(0)=p^2J(0)>0$, giving a strict local minimum in the lower harmonics. Also $J$ is even and $J'$ cannot first return to zero in $(0,1)$ because the equation gives $J''>0$ at any such zero. Beyond one strict increase is pointwise. Equality in (H) forces all differentiated iterates to have equal norm. Eventually they must equal $H_n$ by the strict local minimum. Only a constant term could have disappeared, and strict increase of $J$ excludes it.

## Degrees one and two

For $r\ge1$ degree one follows from (H). In degree two write
$$
 T^{(r)}(x)=u\cos x+b\sin x+v\cos2x-\tfrac12 b\sin2x
$$
by stationarity at zero. Testing at $\pi$ and $\pm\pi/2$ gives $|-u+v|\le u+v$ and $|b|+|v|\le u+v$. Hence $u,v\ge0$, $u+v>0$ and $|b|\le u$. For $k=r-2i\ge1$ the signed quantity in (S) is $u+4^{-i}v>0$ even for negative $i$.

For even $r\ge2$ put $G=(-1)^{r/2}T$. Then
$$
 G(x)=C+u\cos x+2^{-r}v\cos2x+b\sin x(1-2^{-r}\cos x).
$$
If $u=0$, (H) forces $C=0$. Otherwise reflect so $b\ge0$. We may take $p<1$ since the endpoint follows below. If $G(0)\le0$ then the even part is strictly negative away from zero and the odd part nonpositive on $[-\pi,0]$. Hence all four roots $a_j$ lie in $[0,\pi)$, counting multiplicity, and $G(\pi)<0$. Write $t_j=\tan(a_j/2)\ge0$ and denote their elementary symmetric functions by $e_j$. Factoring,
$$
 G(x)=-K\prod_{j=1}^4(\sin(x/2)-t_j\cos(x/2)),\qquad K>0.
$$
The coefficients give
$$
 u=K(1-e_4)/2,\qquad b=K(e_1+e_3)/4,\qquad -2^{-r-1}b=K(e_3-e_1)/8.
$$
Thus $e_1+e_3\le2$. If $e_1>0$, then $e_3/e_1=(2^r-1)/(2^r+1)\ge3/5$, whereas Maclaurin gives $e_3/e_1\le e_1^2/16\le1/4$. Otherwise $G=-K\sin^4(x/2)$ has negative second cosine coefficient. Both contradict the data. This proves $G(0)>0$. For $r=0$ the only lower-order test is the normalization.

## Uniformity over degrees near one

Fix $r$ and take $p_j\uparrow1$. The argument applies to every sequence tending to one from below. Bounded degrees reduce along a subsequence to fixed degree. Compactness and continuity of the norm on a coefficient sphere give a limiting endpoint extremizer. For growing degrees use a subsequence $n_j\to\infty$ and replace $x$ by $x/n_j$. Denote these rescaled polynomials, or extremizers on the line, by $U_j$. Normalize $\int_{I_j}|U_j|^{p_j}=1$ on the centered period of length $2\pi n_j$ or on the whole line.

Boundedness and Bernstein's inequality for type one give $\|U_j'\|_\infty\le\|U_j\|_\infty$ by [Gorbachev, Sections 2 and 3](https://arxiv.org/pdf/2609.32072#page=9). Thus a unit interval near a maximum has modulus at least half the maximum, giving $\|U_j\|_\infty\le2$. The complex bound $|U_j(x+iy)|\le2e^{|y|}$ gives local uniform subsequential convergence with derivatives to $U$, with $\int|U|\le1$ by Fatou.

For any integrable type-one competitor $V$ and $0<a<1$ use
$$
 W_a(x)=V((1-a)x)\left(\frac{\sin(ax/2)}{ax/2}\right)^2 .
$$
These functions have type at most one and approach $V$ locally uniformly and in $L^1$ by continuity of dilation and dominated convergence. For fixed $a$ they and all fixed derivatives decay as $O((1+|x|)^{-2})$ by boundedness of the derivatives of $V$. Thus $\int|W_a|^{p_j}\to\int|W_a|$ by domination for $p_j\ge3/4$. On the line test directly with $W_a$. On a circle use its periodization $W_{a,n}=\sum_k W_a(x+2\pi nk)$. Fourier coefficients vanish outside $|l|\le n$ by Paley-Wiener, derivatives converge at zero as $n\to\infty$, and subadditivity of the power gives $\int_{I_j}|W_{a,n_j}|^{p_j}\le\int|W_a|^{p_j}$.

Thus $U^{(r)}(0)\ge|W_a^{(r)}(0)|/\|W_a\|_1$. Send $a$ to zero and take the supremum over $V$. The reverse inequality follows from $\|U\|_1\le1$, so $U$ is an endpoint extremizer of norm one. Any failed sign on a fixed finite list could be fixed along a subsequence, contradicting strictness at the endpoint. The same proof gives $n^{-r-1/p}C_{n,p,r}\to L_r(1)$ jointly as $n\to\infty$ and $p\to1^-$ for the optimal circle and line ratios with unnormalized integrals.

## Large derivative orders at fixed degree

Take $p_j\in[p_0,1]$ and $r_j\to\infty$. Pass to a subsequence with fixed residue of $r_j$ modulo four, $p_j\to p_*$ and converging coefficients of norm-one extremizers. The functional $n^{-r_j}T^{(r_j)}(0)$ converges uniformly on bounded coefficient sets to extraction of the signed highest cosine or sine coefficient. Comparing against each fixed competitor and applying (H) forces the unique limit $\cos(nx-r_j\pi/2)/\|\cos nx\|_{p_*}$. Its signed derivatives of the designated parity divided by $n^k$ are a positive constant independent of $k$. The error after replacing the limit by the extremizer is bounded by the sum of absolute coefficient errors, uniformly in $k$, proving the assertion. Taking $p_0=1/2$ leaves only finitely many $r$ to handle by the preceding neighborhood argument.

## The small-exponent limit on the circle

Fix $n\ge2$ and $r$. For $p<1$ the real-root argument gives, up to positive scaling,
$$
 P_\theta(x)=\prod_{\nu=1}^{2n}\cos(x/2-\theta_\nu),
$$
with a sign absorbed into an angle. With circle probability measure, $Y_\theta=\log|P_\theta|\le0$ has mean $-2n\log2$ and uniformly bounded second moment at fixed $n$, by square integrability of a single log cosine. Taylor's bound $0\le e^{-u}-1+u\le u^2/2$ for $u\ge0$ gives $\log\|P_\theta\|_p=-2n\log2+O_n(p)$ uniformly. Every limiting set of extremizing angles thus maximizes $P_\theta^{(r)}(0)$ on the torus.

At a maximum all angles are equal modulo $\pi$. Waterhouse's Theorem 2 and Lemma 6 (pp. 98 and 100) describe the planar equality case in the [absolute-value estimate for symmetric multilinear forms](https://www.sciencedirect.com/science/article/pii/002437959090284J). We give a direct argument for this derivative form. With all but two angles fixed the form is a real symmetric matrix on the two unit vectors $(\cos\theta_i,\sin\theta_i)$ and $(\cos\theta_j,\sin\theta_j)$. The positive global maximum is also an absolute bound by sign reversal. Equality forces the matrix to take either vector to the maximum times the other. If the vectors are nonparallel their sum and difference have opposite eigenvalues of equal magnitude. Thus the matrix has trace zero and the value depends only on the sum of the two angles. Opposite small changes preserve maximality.

If the vectors were not all parallel, the graph joining nonparallel pairs would be connected. Choose a spanning tree and successively make these small changes along its edges, keeping every tree edge nonparallel. Each intermediate configuration remains maximizing. The edge differences span the hyperplane of constant angle sum. Analyticity then makes the value constant on that hyperplane. But
$$
 P_\theta^{(r)}(0)=2^{-2n}\sum_{\epsilon_\nu=\pm1}
 \left(\tfrac i2\sum_\nu\epsilon_\nu\right)^r
 e^{-i\sum_\nu\epsilon_\nu\theta_\nu}.
$$
For $r=0$ take every power as one. Restricted frequencies coincide only when their difference is a multiple of the all-ones vector. Apart from the constant pair only distinct frequencies occur, and a term with one minus sign has nonzero coefficient for $n\ge2$. This contradicts constancy.

Thus the limits are translates up to sign of
$$
 f_n(x)=\cos^{2n}(x/2)=2^{-2n}\sum_{j=-n}^n\binom{2n}{n-j}e^{ijx},
$$
centered at absolute maxima of the $r$th derivative. For even $r$ equality in the triangle inequality requires frequencies one and two to align with their negatives and with each other, forcing the center to be zero modulo $2\pi$. The limit is $(-1)^{r/2} f_n$. Its cosine coefficients, including the constant, have a common strict sign. This finite set of inequalities persists for sufficiently small $p$, proving (S) for every even order.

## Three odd-order regimes

For order three reflect and adjust sign to take the point $0<t<\pi$ where $|f_n'''|$ is maximal. Since $f_n'(t)<0$ we need $f_n'''(t)>0$. Up to a positive constant it equals
$$
 W_n(z)=\sqrt z(1-z/n)^{n-3/2}(3-1/n-2z),\qquad z=n\sin^2(t/2).
$$
For $n\ge6$, Bernoulli's inequality gives $W_n(1/4)\ge7/8$. In the negative region,
$$
 |W_n(z)|\le2\sqrt z(z-4/3)e^{-3z/4}.
$$
The right side on $z\ge4/3$ peaks at $(5+\sqrt{17})/3$ between $3$ and $3.1$, with value at most $2\sqrt{3.1}(3.1-4/3)e^{-9/4}<7/8$. For $n=2,3,4,5$ put $A=3-1/n$. The negative minimum is at the larger root of $4z^2-[6+(2n-2)A/n]z+A=0$, in $(l,l+0.01)$ with $l=1.77,2.06,2.22,2.31$ respectively. Setting $u=l+0.01$ gives
$$
 u(1-l/n)^{2n-3}(2u-A)^2<1/4<W_n(1/4)^2.
$$
The script **python taylor-test.py** checks these bounds by rational arithmetic. Compactness now proves the assertion at order three.

Next fix $n$ and let odd $r$ grow. The absolute maximizing points are those of
$$
 S_{n,r}(t)=\sum_{j=1}^n\binom{2n}{n-j}(j/n)^r\sin(jt)
 =\sin(nt)+2n\rho^r\sin((n-1)t)+o_n(\rho^r),
$$
uniformly for $\rho=(n-1)/n$. Limit points must be $t_k=(2k+1)\pi/(2n)$. Along a maximizing subsequence tending to $t_k$, the modulus is at most $1+2n\rho^r(\cos t_k+o(1))$, since $\operatorname{sgn}(\sin nt_k)\sin((n-1)t_k)=\cos t_k$. Testing at $t_0$ leaves only $\pm t_0$ modulo $2\pi$ as limits. After reflection all maxima therefore lie in $(0,\pi/n)$ for large odd $r$. Every $\sin(jt)$ is positive there. At fixed such $r$ the signed sine coefficients retain their common sign for small $p$, giving (S) at all positive odd orders.

Finally fix odd $r$ and let $n$ grow. The functions $h_n(x)=f_n(x/\sqrt n)$ converge locally uniformly in the complex plane to $h(x)=e^{-x^2/4}$ with all fixed derivatives. For $n\ge r$,
$$
 |h_n^{(r)}(x)|\le C_r(1+|x|^r)e^{-x^2/8}\qquad(|x|\le\pi\sqrt n).
$$
Indeed if $j$ factors are differentiated, $l$ of them an odd number of times, then $2j-l\le r$. The coefficients cost $O_r(n^{j-r/2})$, odd factors at most $(|x|/(2\sqrt n))^l$, and at least $n$ undifferentiated factors give the exponential bound by $\cos u\le e^{-u^2/2}$. Thus positive maximizing points stay bounded on this scale and approach positive maxima of $|h^{(r)}|$.

Put $u_j=h^{(j)}$. Then
$$
 u_j''+\tfrac x2 u_j'+\tfrac{j+1}2u_j=0,\qquad
 (u_j^2+\tfrac2{j+1}(u_j')^2)'=-\tfrac{2x}{j+1}(u_j')^2.
$$
Since $u_r$ vanishes at zero and decays, the first positive critical point $t_r$ exists and is the unique positive absolute maximum by strict energy decrease. For even $m$, $v=e^{x^2/8}u_m$ satisfies
$$
 v''+[(2m+1)/4-x^2/16]v=0,\qquad v'(0)=0.
$$
Sturm comparison gives strictly earlier first positive zeros as $m$ increases, with a missing zero interpreted as infinity. Indeed normalize two solutions to one at zero. Until either first vanishes, the Wronskian with the higher-index derivative in the positive term decreases strictly from zero, excluding an earlier or simultaneous zero for the lower index. Thus for odd $j\le r$ the sign of $u_{j+1}$ is unchanged on $[0,t_r)$, because $t_r$ is the first positive zero of $u_{r+1}$. Integration gives $\operatorname{sgn}u_j(t_r)=(-1)^{(j+1)/2}$. These strict signs pass to the maximizing points for large $n$ and then to sufficiently small $p$ for each such fixed $n$.

## Limits of the conclusion

The small-exponent estimate for the log integral depends on the degree. The neighborhoods at one for the line are asserted only for a prescribed finite set of orders. Full alternation of all nonzero coefficients fails in the small-exponent examples of [companion note PC-ESP-01-A221](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A221/paper.md) and [companion note PC-ESP-01-A223](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A223/paper.md). The lower-order tests for general $0<p<1$ remain a separate question.

## Endpoint proof included for independent use

The following proof establishes the strict endpoint signs used above. Equation labels (1) through (3) are local to this proof.

## A sign-change argument on the circle

Consider trigonometric polynomials of degree at most $n\ge1$ on one period, or entire functions of exponential type at most one in $L^p(\mathbb R)$, with Lebesgue measure. Use $1\le p<\infty$ and normalize $F^{(r)}(0)=1$, $r=2h+\varepsilon$, $\varepsilon\in\{0,1\}$. We minimize $\|F\|_p$. Taking the real part preserves the derivative and strictly lowers the norm if the imaginary part is nonzero. For $p>1$ strict convexity gives uniqueness once existence is known.

In finite dimension existence follows by compactness. Averaging a minimizer with $(-1)^r F(-x)$ gives a minimizer of the corresponding parity. Write it as
$$
 F(x)=(-1)^h(\sin x)^\varepsilon P(\cos x),\qquad \deg P\le N=n-\varepsilon.
$$
Using $x=iz$, the derivative constraint is $\Lambda(P)=1$ with
$$
 \Lambda(P)=r![z^r](\sinh z)^\varepsilon P(\cosh z)=\sum_{j=0}^h b_jP^{(j)}(1),\quad
 b_j=\frac{r!}{j!}[z^r](\sinh z)^\varepsilon(\cosh z-1)^j.
$$
All $b_j$ are nonnegative. Either $b_0>0$ or $r$ is positive even and $b_1>0$. With $w(t)=(1-t^2)^{(p\varepsilon-1)/2}$ minimize $I(P)=\int_{-1}^1 |P|^p w$. Variation along $Q-\Lambda(Q)P$ gives
$$
 \int_{-1}^1 |P|^{p-1}\operatorname{sgn}(P)Qw=I(P)\Lambda(Q)\qquad(\deg Q\le N). \tag{1}
$$
At $p=1$ the zeros have measure zero and the difference quotients admit an integrable bound.

Let $V$ be the monic polynomial with simple zeros precisely at the interior sign changes of $P$, or one if there are none. All its derivatives at one are nonnegative. Hence
$$
 \Lambda(V)\ge0,\qquad \Lambda((1-t)V)=-\sum_{j=1}^h j b_j V^{(j-1)}(1)\le0.
$$
If $\deg V<N$, insert these two tests into (1). Both integrals are nonzero of the same sign, a contradiction. Thus $P$ has degree $N$ and all its roots are simple and interior. Its leading coefficient is positive by normalization. There are $2n$ distinct real zeros of $F$ per period. Multiplication by $e^{inx}$ makes it a polynomial of degree at most $2n$ in $e^{ix}$, so these account for all complex zeros as well.

Each factor $\cosh z-t_j$ for a root $t_j$ has strictly positive coefficients in every even degree. This gives
$$
 (-1)^{j-h} F^{(2j+\varepsilon)}(0)>0\qquad(j\ge0). \tag{2}
$$
If $N=0$ use $\sinh z$ alone. For $p=1$ every other normalized minimizer must have the same weak sign as $F$ everywhere, by equality in the triangle inequality. It vanishes at all $2n$ sign changes, so the algebraic polynomial is proportional to the first. Normalization gives uniqueness.

## Passing to the line

Scale the circle to period $2\pi n$ and frequencies $j/n$, $|j|\le n$. Normalize its extremizer $F_n$ to have integral norm one and $F_n^{(r)}(0)=C_n>0$. Let $C$ be the corresponding best derivative ratio on the line. For comparison see [Gorbachev's account of the limit theorem of Ganzburg and Tikhonov](https://arxiv.org/pdf/2609.32072#page=15). The maximum principle on the disk for the algebraic polynomial and its reversed version gives
$$
 |F_n(x+iy)|\le\|F_n\|_\infty e^{|y|}.
$$
Cauchy's estimate on circles of radius one bounds the real derivative by $e\|F_n\|_\infty$. The modulus stays above half its maximum on an interval of fixed length, so $\sup_n\|F_n\|_\infty<\infty$. Every subsequence has a locally uniformly convergent further subsequence. A limit $F$ has type at most one and $\|F\|_p\le1$ by Fatou on expanding centered periods.

For the reverse comparison take a Schwartz function $G$ whose angular Fourier transform has compact support inside $(-1,1)$. The periodization $\sum_{k\in\mathbb Z}G(x+2\pi nk)$ has the required frequencies by its Fourier coefficients. On the central period the noncentral terms and their derivatives are uniformly $O(n^{-A})$ for every fixed $A$, by rapid decay. Thus the derivative at zero and period norm tend to the respective values for $G$.

Such tests suffice. For a line competitor $H$, use $H((1-2\delta)x)\chi(\delta x)$ with $0<\delta<1/2$ and $\chi$ Schwartz of bandwidth one with $\chi(0)=1$. By Paley-Wiener in the distributional formulation the Fourier transform of $H$ is supported in $[-1,1]$. The product transform is a convolution with a smooth compactly supported function, smooth with support in $[-1+\delta,1-\delta]$. Derivatives at zero converge by the product rule and the norms by change of variables and domination. This proves $\liminf C_n\ge C>0$. Positivity follows by choosing a frequency bump with nonzero moment of order $r$. The $C_n$ are bounded by Cauchy's estimate. Each subsequential limit thus satisfies $C\le F^{(r)}(0)\le C\|F\|_p\le C$. This proves existence and $C_n\to C$.

## Simple zeros and strict signs on the line

The limit has the required parity and, by Hurwitz on each open half-plane, only real zeros. Pairing opposite roots in the order-at-most-one Hadamard factorization gives
$$
 F(z)=c z^{\varepsilon+2l}\prod_j(1-z^2/a_j^2),\qquad
 c\in\mathbb R\setminus\{0\},\quad a_j>0,\quad\sum_j a_j^{-2}<\infty.
$$
Parity removes the linear exponential. A nonzero polynomial cannot have finite integral norm, so there are infinitely many pairs. The derivative gives $l\le h$. For any real line competitor $G$ of the same bandwidth, constrained variation gives
$$
 \int_{\mathbb R}|F|^{p-1}\operatorname{sgn}(F)G
 =\|F\|_p^p\,G^{(r)}(0)/F^{(r)}(0). \tag{3}
$$
For $p=1$ dominate the unconstrained difference quotient by $|G|$ and differentiate the normalizing factor separately.

If $l\ge1$, take $G=F/z^2$. Its poles are removable, it has the same type bound and is integrable to the required power. The left side of (3) is positive and the right side negative, since consecutive nonvanishing coefficients of the indicated parity have opposite signs. Thus $l=0$. All elementary symmetric sums of any given finite order in the $a_j^{-2}$ are finite and positive, proving (2). For a repeated positive root $a$, put $G=z^2 F/(z^2-a^2)^2$. This admissible test again gives a positive left side. On the right it removes two equal factors and inserts $z^2/a^4$, giving zero for $h=0$ and a negative value otherwise. Hence all zeros are simple.

## Endpoint uniqueness on the line

Let $p=1$ and let $H$ be another minimizer with the same designated derivative. Again $HF\ge0$ everywhere, so $H$ vanishes at every zero of $F$. After removing those simple zeros, the extra real zeros have even multiplicity and nonreal ones come in conjugate pairs. If infinitely many extra zeros remain, choose finitely many pairs away from zero defining a monic nonnegative polynomial $P$ of degree $2s>r$. Then $G=z^{2s}H/P$ is entire and admissible, with $G^{(r)}(0)=0$ but with the same sign as $H$ almost everywhere. Applying (3) to $H$ gives a contradiction.

For finitely many extras, division of the Hadamard products gives $H=e^{az}P_0 F$ with $a$ real and $P_0$ a nonzero polynomial nonnegative on the line. Indeed the extra factors can be paired into real quadratics and the remaining exponential must have constant phase on real intervals. If $a\ne0$, integrability of $H$ gives a finite second absolute moment for $F$ on the growing side and parity supplies the other side. If $a=0$ and $P_0$ is nonconstant, its degree is at least two and the same conclusion holds. Now $G=z^2F$ would be admissible in (3), with positive left side and zero or negative right side by (2). This excludes both cases and normalization gives $H=F$.

## Additional arguments and certificates

### [A222](../../articles/PC-ESP-01-A222/paper.md)

The averaging step requires convexity. For a failure of full alternation below one see [companion note PC-ESP-01-A221](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A221/paper.md). No endpoint uniqueness at infinity is asserted. In particular the uniform norm for point evaluation admits many maximizers.

## Attribution within the study

**A222 and A224.** A224 incorporates the convex argument in the proof about parity and signs. The endpoint qualification in A222 remains necessary. Separate uniform estimates in one parameter at a time give no jointly uniform interval.
