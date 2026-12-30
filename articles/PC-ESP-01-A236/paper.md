# Endpoint asymptotics and the velocity of individual Paley-Wiener zeros

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A236

We obtain the first two terms of the large-exponent point-evaluation constant and of each fixed positive zero. We also derive a formula for the velocity of a zero and its leading asymptotic. At the opposite endpoint the scaled zeros converge to the quantiles of a continuous phase, even at the first quantile.


## Normalization and prior results

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ with finite $p$th power integral on the real line. Throughout, $p>0$. Set
$$
 \mathcal C_p=\sup_{0\ne f\in PW_\pi^p}
 \frac{|f(0)|^p}{\int_{\mathbb R}|f|^p},\qquad
 I_p=\frac{\pi p}{\mathcal C_p},\qquad
 c_0=\lim_{p\downarrow0}\frac{2\mathcal C_p}{p}.
$$
Under $F(z)=f(z/(\pi p))$, the number $I_p$ is the infimum of $\int_{\mathbb R}|F|^p$ for entire functions of type at most $1/p$ with $F(0)=1$. All integrals without a domain below are over the real line.

[Brevig, Chirre, Ortega-Cerda and Seip, Theorem 1.3](https://arxiv.org/pdf/2210.13922#page=4) treat the limit and give bounds. The question just after Conjecture 3.4 in [Ortega-Cerda's ICM lecture, Section 3](https://epubs.siam.org/doi/full/10.1137/25M1804261) asks for its analytic value. [Ortega-Cerda, Radchenko and Seip](https://arxiv.org/abs/2612.21879) report uniqueness and evenness of the point-evaluation minimizer for all positive exponents and strict increase of the exponent times its minimum power integral. Their conformal maps describe a fixed positive exponent. We do not claim those results here. The [discussion after their equation (1.9)](https://arxiv.org/pdf/2612.21879#page=4) explicitly points to a calculation of the limiting constant by conformal methods. The authors leave the endpoint analysis, including Conjecture 9.10, outside the scope of that paper. We make no priority claim.

Write $J(p)=1/\mathcal C_p$ and let $f_p(0)=1$ minimize the power integral in type $\pi$. Its positive zeros in increasing order are $t_j(p)$. We use the reality and simplicity results of the papers above. Translation and normalization give $\|f_p\|_\infty=1$. The derivative results below for $p>2$ also follow without using a uniqueness theorem for small exponents.

## Endpoint statements

Write $\tau_j=j-1/2$. As $p\to\infty$,
$$
 \begin{aligned}
 \mathcal C_p&=\sqrt{\pi p/2}\left(1-\frac{(\log p)/3+c}{p}+o(p^{-1})\right),\\
 c&=\frac{\log(\pi^2)+1}{3}-\frac{4\zeta'(2)}{\pi^2}-\frac14,\\
 t_j(p)&=\tau_j+\frac{\log(\pi^2p)}{\pi^2\tau_j p}
 +\frac{4\tau_j}{\pi^2p}\sum_{k=1}^\infty\frac{\log k}{k^2-\tau_j^2}+o_j(p^{-1}),\\
 t_j'(p)&\sim-\frac{\log p}{\pi^2\tau_j p^2},\qquad
 \frac{d}{dp}\log(\mathcal C_p/p)\sim-\frac1{2p}.
 \end{aligned}
$$
Here $j$ is fixed. In particular $t_j$ eventually decreases strictly. As $p\downarrow0$, let $j(p)\ge1$ satisfy $p j(p)\to s\in[0,\infty)$. For the gap endpoint $a$ and phase $N$ defined in the appendix, with $N^{-1}(0)=a$,
$$
 \pi p\,t_{j(p)}(p)\longrightarrow N^{-1}(s).
$$
Thus $p\,t_j(p)\to a/\pi>0$ for fixed $j$.

These statements address [Conjecture 9.10](https://arxiv.org/pdf/2210.13922#page=59) and refine the large-exponent bounds of [Brevig et al., Theorem 1.2](https://arxiv.org/pdf/2210.13922#page=3). Compare [the optimization approach to point evaluation](https://link.springer.com/article/10.1007/s00365-026-09777-0). The large-index expansions of [Bondarenko, Ortega-Cerda and Seip](https://arxiv.org/abs/2610.19132) and [Ortega-Cerda, Radchenko and Seip, Theorem 1.4](https://arxiv.org/pdf/2612.21879#page=3) hold with the exponent fixed. For a distinct comparison argument concerning [Conjecture 9.8](https://arxiv.org/pdf/2210.13922#page=58) see [companion note PC-ESP-01-A244](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A244/paper.md). The continuous construction and the midpoint argument from [companion note PC-ESP-01-A225](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A225/paper.md) and [companion note PC-ESP-01-A227](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A227/paper.md) are included here in the form needed for the endpoint.

## Integer samples and the central interval

For a real even entire function $f$ of type at most $\pi$, bounded on the line with $f(0)=1$, put $\delta_k=1-(-1)^k f(k)$ and $D=\sum_{k\ge1}\delta_k/k^2$. Then
$$
 f(z)=\cos\pi z+\frac{2z\sin\pi z}{\pi}
       \sum_{k\ge1}\frac{\delta_k}{k^2-z^2},\qquad
 f''(0)=-\pi^2+4D .
$$
All poles in entire expressions are removable. Integrate $(f(w)-\cos\pi w)z/[w(w-z)\sin\pi w]$ over the square centered at zero with side $2m+1$. The Bernstein growth estimate makes the boundary integral $O_z(m^{-1})$. There is no pole at zero. Pair the residues at opposite integers and compare the quadratic terms.

For the minimizer $0\le\delta_k\le2$. Put $A_p=\sqrt{\pi p/2}$. On a fixed small interval Taylor's formula with uniform Cauchy bounds gives
$$
 \log f_p(x)\ge(-\pi^2/2+2D)x^2-Cx^4 .
$$
Integrating the Gaussian and using $e^u\ge1+u$ for the correction gives
$$
 A_p\int_{-1/2}^{1/2}|f_p|^p\ge1+2D/\pi^2-O(p^{-1}).
$$
For any family satisfying the sampling formula with $\delta_k\ge0$ and $D=O((\log p)/p)$ the sharper estimate is
$$
 A_p\int_{-1/2}^{1/2}|f|^p=1+2D/\pi^2-1/(4p)+o(p^{-1}).
$$
In fact each entire coefficient of $\delta_k$ is $O_K(k^{-2})$ on a fixed complex compact set $K$. Hence $f-\cos\pi z=O_K(D)$ including any fixed number of derivatives. On $|x|\le c_1$ for small fixed $c_1$,
$$
 \log f(x)=(-\pi^2/2+2D)x^2-(\pi^4/12+O(D))x^4+O(x^6).
$$
The remaining compact part of the central interval has modulus uniformly below 1. Set $u=\pi\sqrt p\,x$. The part with $|u|>\log p$ is negligible by Gaussian decay. On the rest the correction to $-u^2/2$ is
$$
 2D u^2/\pi^2-u^4/(12p)+O(D u^4/p+u^6/p^2).
$$
It is uniformly small, and integrating its square against the Gaussian gives $o(p^{-1})$. The second and fourth normal moments give the formula.

## A trial function with controlled side peaks

Let $h_k=\log(\pi^2pk^2)$, $a_k=e^{-h_k/p}$ and take
$$
 T_p(z)=\frac{\sin\pi z}{\pi}\left(\frac1z+
 \sum_{k\ge1}\frac{2z a_k}{z^2-k^2}\right).
$$
The paired series converges locally uniformly off the integers. The function is real and even with $T_p(0)=1$ and $T_p(k)=(-1)^k a_k$. At distance at least $1/4$ from the integers split the sum at $2|z|+2$ to get the bound $C(1+|z|)^2 e^{\pi|\Im z|}$. Extend it by the maximum principle to the remaining disks. The cotangent expansion gives the sampling formula directly, with
$$
 D_T=\frac1p\sum_{k\ge1}h_k/k^2+O((\log p)^2/p^2)
$$
by $0\le u-1+e^{-u}\le u^2/2$ for $u\ge0$.

For $j\ge1$, $|x-j|\le1/2$ and $s=2/p\le1/2$, write
$$
 \begin{aligned}
 T_p(x)/a_j&=\cos\pi x+\pi^{-1}\sin(\pi x)R_j(x),\\
 R_j(x)&=\frac{a_j^{-1}-1}x+
 \sum_{k\ne j,\ k\ge1}\frac{2x((j/k)^s-1)}{x^2-k^2}.
 \end{aligned}
$$
The first term is $O((\log p)/p)$ uniformly, using $e^u-1\le ue^u$ and $j^{s-1}\le j^{-1/2}$. In $j/2\le k\le2j$ use $|(j/k)^s-1|\le Cs|k-j|/j$ and $|x-k|\ge|j-k|/2$. Each summand is $O(s/j)$. For $k<j/2$ sum $Cs(j/k)^{1/2}\log(j/k)/j$ using the integrable decreasing function $v^{-1/2}\log(1/v)$ on $(0,1]$. For $k>2j$ sum $Csj\log(k/j)/k^2$ by dyadic blocks. Both sums are $O(s)$.

Consequently with $v=\pi|x-j|$ and $\epsilon=C(\log p)/p$,
$$
 |T_p(x)|/a_j\le\cos v+\epsilon\sin v
 =\sqrt{1+\epsilon^2}\cos(v-\arctan\epsilon).
$$
The prefactor raised to $p$ tends to 1. Translating the half-interval increases the integral of $\cos^p v$ by at most $\epsilon=o(p^{-1/2})$, while its integral on $[0,\pi/2]$ is asymptotic to $\sqrt{\pi/(2p)}$. Hence the scaled integral over the $j$th interval is at most $(1+o(1))a_j^p$ uniformly. Summability proves admissibility. Combining both sides with the central interval gives, for $b_k=1/(\pi^2 k^2)$,
$$
 A_p J(p)\le 1-\frac1{4p}+\frac2p\sum_{k\ge1}b_k(h_k+1)+o(p^{-1}).
$$

## Matching lower bound and rigidity of the samples

The rough central bound now implies $D=O((\log p)/p)$ for $f_p$, so its sharp central formula holds. At the $k$th integer put $a=(1-\delta_k)_+$. For $a>0$ the signed average of $f_p(k\pm x)$ with sign $(-1)^k$ is at least $a-\pi^2x^2/2$ by Bernstein's second derivative inequality. Jensen's inequality and $\sqrt2/\pi<1/2$ give
$$
 \begin{aligned}
 A_p\int_{k-1/2}^{k+1/2}|f_p|^p&\ge B_p a^{p+1/2},\\
 B_p&=\sqrt{p/\pi}\int_{-1}^1(1-y^2)^p\,dy=1+O(1/p).
 \end{aligned}
$$
Here we integrated the positive part of the parabola to power $p$ and used the beta integral. The bound is trivial for $a=0$.

Set $q=p+1/2$ and $L_k(d)=b_k d+B_p(1-d)_+^q$. Thus
$$
 A_p J(p)\ge1-\frac1{4p}+2\sum_{k\ge1}L_k(\delta_k)+o(p^{-1}).
$$
For large $p$ each summand on $d\ge0$ is minimized at $d_k=1-e^{-s_k}$ with $s_k=\log(qB_p/b_k)/(q-1)$. The minimum is $b_k(1-e^{-s_k}+e^{-s_k}/q)$. Since $s_k=h_k/p+O((1+h_k)/p^2)$, the total error in replacing these minima by $b_k(h_k+1)/p$ is $O(\sum b_k(1+h_k^2)/p^2)=o(1/p)$. This matches the trial bound. Using $\zeta(2)=\pi^2/6$ and $\sum k^{-2}\log k=-\zeta'(2)$ and taking the reciprocal proves the expansion for $\mathcal C_p$.

We also have $\sum_k (L_k(\delta_k)-L_k(d_k))=o(1/p)$. With $v=1-d_k$, $z=q(\delta_k-d_k)/v$ the difference is
$$
 \frac{b_kv}{q}\left((1-z/q)_+^q-1+z\right).
$$
The parentheses vanish to second order at zero. Their second derivative on $[-1,1]$ is bounded below by a uniform positive constant for $q\ge2$, and convexity extends the bound linearly beyond this interval. As $v\le1$ we obtain $\sum b_k\min(y_k^2,|y_k|)=o(1)$ for $y_k=p(\delta_k-d_k)$. Cauchy-Schwarz on $|y_k|\le1$ and the expansion of $d_k$ yield
$$
 \sum_{k\ge1}k^{-2}|p\delta_k-h_k|=o(1).
$$

For constant deficits 1 the sampling formula gives $\sin(\pi z)/(\pi z)$. It follows locally uniformly, including derivatives, that
$$
 \begin{aligned}
 f_p(z)&=\cos\pi z+\frac{\log(\pi^2p)}p
 \left(\frac{\sin\pi z}{\pi z}-\cos\pi z\right)\\
 &\quad+\frac{4z\sin\pi z}{\pi p}
    \sum_{k\ge1}\frac{\log k}{k^2-z^2}+o(p^{-1}).
 \end{aligned}
$$
Simplicity of cosine zeros gives the ordered convergence of each finite set of positive zeros and displacements $O_j((\log p)/p)$. Taylor expansion at $\tau_j$ proves the claimed zero formula since products of two first-order errors are $o_j(1/p)$.

## Tail control and differentiation of the minimum

Let $d\mu_p=|f_p|^p dx/J(p)$. For $0<\delta<1$ test with $f_p((1-\delta)x)\operatorname{sinc}(\pi\delta x)$, where $\operatorname{sinc} u=\sin u/u$. Changing variables gives
$$
 \int (1-|\operatorname{sinc}(\pi\delta x/(1-\delta))|^p)\,d\mu_p\le\delta .
$$
Taylor expansion at zero, strict inequality away from zero and decay at infinity imply $|\operatorname{sinc} u|\le\exp(-c_2\min(u^2,1))$ for some $c_2>0$. Taking $\delta/(1-\delta)=1/(\sqrt p R)$ gives
$$
 \mu_p(|x|\ge R)\le C/(\sqrt p R),\qquad p\ge2.
$$
On compact exponent intervals in $(2,\infty)$ the costs are bounded above by the sinc trial. For $q\to p>2$, Fatou's lemma on a normal limit gives the lower bound for $J(q)$, and the upper bound follows by testing with $f_p$ at exponent $q$. Indeed for small fixed $\eta>0$ and nearby $r,q$ with $(r-\eta)/q>2/3$, on $R<|x|\le2R$, $R\ge1$, we have
$$
 \int |f_q|^r (1+|\log|f_q||^2)\,dx
 \le C_\eta\int |f_q|^{r-\eta}\,dx
 \le C'_\eta R^{1-2\min((r-\eta)/q,1)}
$$
by the tail estimate and Holder's inequality. Thus $J$ is continuous. Uniqueness gives local uniform convergence of $f_q$ to $f_p$. The dyadic bound also proves continuity of $\partial_r A(q,r)$ near the diagonal for $A(q,r)=\int |f_q|^r$. The inequalities
$$
 A(q,q)-A(q,p)\le J(q)-J(p)\le A(p,q)-A(p,p)
$$
therefore give $(\log J)'(p)=\int\log|f_p|\,d\mu_p$.

## A differentiable zero without a differentiable extremizer

For fixed $p>2$ put $f=f_p$, $a=t_j(p)$, $b(x)=x/[a(a-x)]$ and $\Phi_r(u)=|u|^{r-2}u$. The variation equation is $\int\Phi_p(f)h=0$ for every real $h\in PW_\pi^p$ vanishing at zero. Use $fb$ and $f'b+fb^2$ as tests. The residues in the second test cancel and Bernstein's inequality puts $f'$ in $L^p$. Consequently
$$
 \int b\,d\mu_p=0,\qquad
 \int\Phi_p(f)f'b=-\int |f|^p b^2.
$$
Integration by parts on the left, using $b'=(b+1/a)^2$, gives $(p-1)\int b^2\,d\mu_p=1/a^2$. Endpoint terms vanish at $a$ by simplicity and at infinity by uniform continuity and integrability. For any such $h$, use $(h-h(a)f'/f'(a))b$ as a test. This yields
$$
 (p-1)\int |f|^{p-2}h f b
 =-\frac{J(p)}{a^2}\frac{h(a)}{f'(a)} .
$$

Let $g=f_q$, $h=g-f$, $W=(|g|+|f|)^{p-2}$. The dyadic bound permits $h$ and $fb$ at both exponents. Monotonicity of $\Phi_p$ and the two variation equations imply
$$
 c_p\int Wh^2\le\int(\Phi_p(g)-\Phi_p(f))h
 =\int(\Phi_p(g)-\Phi_q(g))h.
$$
The pointwise lower bound follows by homogeneity and compactness on $|g|+|f|=1$. By Cauchy-Schwarz the last integral is at most $C_p|q-p|(\int Wh^2)^{1/2}$, since the squared exponent difference quotient divided by $W$ is bounded by $|g|^{p-2|q-p|}\log^2|g|$. Values at simultaneous zeros may be set to zero. Thus $\int Wh^2=O(|q-p|^2)$.

In the difference of variation equations tested with $fb$, replace $\Phi_p(g)-\Phi_p(f)$ by $(p-1)|f|^{p-2}h$. The error is $o(|q-p|)$. Indeed the pointwise remainder divided by $W|h|$ is bounded and tends to zero wherever $f\ne0$, with zero convention when $h=0$. Apply Cauchy-Schwarz using the preceding estimate and uniform integrability of $W|fb|^2$. The latter follows from boundedness locally and Holder on tails, since $fb\in L^p$ and $\|g\|_p$ is bounded. The exponent difference quotient times $fb$ converges in integral to $|f|^p b\log|f|$ by the same tail bounds. We have proved
$$
 \frac{g(a)}{(q-p)f'(a)}\longrightarrow a^2\int b\log|f|\,d\mu_p .
$$
Local convergence of derivatives and simplicity give $t_j(q)-a=-g(a)/(f'(a)+o(1))$. Taking the even part of $b$ gives the exact formula
$$
 t_j'(p)=-a^2\int\frac{x^2}{a(a^2-x^2)}\log|f_p(x)|\,d\mu_p(x).
$$

## Passing from local peaks to the full derivative

For fixed $k\ge1$ use $x=k+s/\sqrt p$. The sample estimate and the local derivative expansion give
$$
 p\log|f_p(x)|=-\log(\pi^2 p k^2)-\pi^2s^2/2+o(1)
$$
uniformly for bounded $s$. On a small fixed neighborhood of $k$, the logarithm has initial slope $O_k((\log p)/p)$ and second derivative bounded between two negative constants. Thus the left side is at most $-\log p+C_k-c_k s^2$ and its modulus is at most $C_k(\log p+s^2)$. Elsewhere on the unit cell the modulus of $f_p$ is uniformly below one. The pole at a moving zero in the derivative formula costs at most one factor of $|f_p|$ since $|f_p(x)|\le\pi|x\mp a|$ near $\pm a$. Gaussian domination and $A_pJ(p)\to1$ show that each positive cell has probability $(b_k+o_k(1))/p$. In a logarithmically weighted integral it contributes this quantity times $-(1+o_k(1))(\log p)/p$ times the limiting kernel at $k$. In the central cell both the kernel and $\log|f_p|$ are $O(x^2)$ near zero, giving $O(p^{-2})$ in the integral for $t_j'$. The same central scaling gives $\int_{-1/2}^{1/2}(-p\log|f_p|)\,d\mu_p\to1/2$.

The sharp central integral and the weighted sample error give
$$
 A_p\int_{|x|>1/2}|f_p|^p=\frac2p\sum_{k\ge1}b_k+o(p^{-1}).
$$
Thus for $E_M=\{|x|>M+1/2\}$, $\epsilon=\mu_p(E_M)$ satisfies $p\epsilon\to2\sum_{k>M}b_k$ for fixed $M\ge0$. Apply Jensen's inequality to the ratio of the Cauchy density and $d\mu_p/dx$ on this set with conditional probability. It gives
$$
 0\le\int_{E_M}(-p\log|f_p|)\,d\mu_p
 \le\epsilon\log(1/\epsilon)+\epsilon\log(\pi/J(p))
 +\int_{E_M}\log(1+x^2)\,d\mu_p .
$$
The last integral is at most $\epsilon\log(1+p^4)+O(p^{-5/2})$ by integrating the tail probability beyond $p^2$. Taking $M=0$ proves the claimed derivative for $\log(\mathcal C_p/p)$. For $M>j+1$ the zero kernel is uniformly bounded on $E_M$. The upper limit of the absolute tail contribution to $t_j'$ after multiplication by $p^2/\log p$ is therefore $O_j(\sum_{k>M}b_k)$. Pair the remaining cells and then let $M\to\infty$. Writing $\tau=\tau_j$, we obtain
$$
 \lim_{p\to\infty}\frac{p^2t_j'(p)}{\log p}
 =-\frac{2\tau}{\pi^2}\sum_{k\ge1}\frac1{k^2-\tau^2}
 =-\frac1{\pi^2\tau}.
$$
The last equality is the cotangent expansion at a half-integer. This tail argument is needed because the asymptotic for the zero alone cannot be differentiated term by term.

## Small exponents and the first quantile

Use the scaled variable $X=\pi p x$. In this part $F_p(X)=f_p(X/(\pi p))$ and $J$ without argument denotes the limiting cost $\int w$ in the appendix. The appendix constructs the gap $[-a,a]$, the function $N$ and the comparison weight $w$. The letters $a$ and $N$ in this part refer exclusively to this construction.

Here are the precise inputs. Write $W=\log w$, $d\gamma=dx/(1+x^2)$ and $\mathcal P_y(x)=y/(\pi(x^2+y^2))$. The appendix proves $w\,dx\asymp d\gamma$, $N(t)=t/\pi+O(1)$ at infinity and $N'(t)>0$ continuously on $t>a$. Extend $N$ by zero in the gap and oddly to the left, obtaining $N_o$. For $\Im z>0$ the function
$$
 \mathcal W(z)=\int_a^\infty K(z,t)\,dN(t),\qquad K(z,t)=\log(1-z^2/t^2)
$$
has boundary values $W-i\pi N_o$, with the logarithm zero at zero. It is continuous on compact subsets of the closed upper half-plane. Since its expression through $g$ gives $\mathcal W(z)+iz=O(\log(2+|z|))$, odd harmonic reflection after subtraction of the boundary Poisson integral gives
$$
 \Re\mathcal W(x+iy)=y+(\mathcal P_y*W)(x).
$$
The appendix proves $\int w(p\log|F|-W)\ge0$ for all admissible $F$ of type at most $1/p$. We also need
$$
 \int w(x)\log|1-x^2/t^2|\,dx=0\qquad (t\ge a).
$$
In the appendix's measure identity take the boundary function $\log|1-a^2(1+y^2)/t^2|$. Its Poisson extension at $r$ equals $\log|1-a^2(1-r^2)/t^2|$ by factoring into two linear terms whose zeros lie on the boundary. This includes a double zero when $t=a$. The extension vanishes at $r=1$, proving the identity.

## The midpoint product

Set $t_j=N^{-1}((j-1/2)p)$ and $P_p(z)=\prod_{j\ge1}(1-z^2/t_j^2)$. Its counting function $n_p(t)=t/(\pi p)+O_p(1)$ for $t\ge a$ ensures convergence. On $|z|=R$,
$$
 \log|P_p(z)|\le\int_a^\infty\frac{2R^2 n_p(t)}{t(t^2+R^2)}\,dt
 \le R/p+O_p(\log(2+R)).
$$
Thus it has the required type and $P_p(0)=1$. Define $V_p=p\log P_p-\mathcal W$ with boundary values $u_p+i\psi_p$. The logarithm is normalized at zero. Integrating by parts gives
$$
 V_p(z)=-\int_a^\infty E_p(t)\partial_t K(z,t)\,dt,\qquad
 E_p(t)=p\lfloor N(t)/p+1/2\rfloor-N(t).
$$
We have $|E_p|\le p/2$. For fixed $z$ the argument of $t^2-z^2$ varies monotonically by at most $\pi$. Thus $|\Im V_p|\le\pi p/2$ and $|V_p(i)|\le C_a p$ by direct integration. The derivative $1/(t-z)+1/(t+z)-2/t$ has tail $O_z(t^{-3})$ and absolute integral at most $C_R/y$ for $|x|\le R$, $0<y\le1$. The bounded periodic rounding error has mean zero. After truncating both ends and changing variables to $N(t)$ we get $V_p/p\to0$ pointwise by periodic averaging, then locally uniformly by normality.

The real parts of $e^{\pm V_p/(2p)}$ are positive harmonic and at least $1/\sqrt2$ times their moduli. Map $i$ to the disk center and apply the mean value formula and Fatou's lemma. We obtain
$$
 \int e^{|u_p|/(2p)}\,d\gamma\le C_a,\qquad \int w u_p=0.
$$
For the second identity first truncate the product and continuous phase at $N^{-1}(mp)$. The error vanishes at both ends of these $m$ cells, so the exponential estimate holds uniformly in $m$. For finite truncations integrate the zero logarithmic moment against both measures. Fubini follows from uniform local integrability of logarithms and integrable logarithmic growth at infinity on bounded $t$ intervals. The boundary errors converge almost everywhere by the integrable kernel tail and in $L^1(w\,dx)$ by uniform integrability, proving the identity.

The exponential estimate implies $\int w|e^{u_p}-1-u_p|=O(p^2)$ by Taylor's inequality for $0<p\le1/4$. Thus $0\le I_p-J=O(p^2)$ by comparison. If the scaled minimizer had a real zero at $|X_0|\le a-\epsilon$ for fixed $0<\epsilon<a$, the Green kernel remainder $D$ in the appendix would contribute at least
$$
 ap\,D(\sqrt{1-X_0^2/a^2})\ge c_\epsilon p
$$
to $\int w(p\log|F_p|-\log w)\le I_p-J$. Indeed the parameter is bounded away from zero, and the remainder grows to infinity at 1. This excludes such zeros for small $p$.

## Phase control for minimizers

Now let $F_p$ minimize $I_p$ in the type $1/p$ normalization. Existence follows from the fixed-type bound and normality. Taking the real part on the line via entire reflection would strictly improve any minimizer that is not real there. A nonreal conjugate pair of zeros could be replaced by changing its normalized quadratic factor $|1-x/z_0|^2$ to $(1-x\Re(1/z_0))^2$. This strictly decreases the modulus almost everywhere, preserves normalization and does not increase type. Thus all zeros are real. Translation and normalization give $\|F_p\|_\infty=1$. Dilation shows the type is exactly $1/p$.

Normalize $\log F_p$ to vanish at zero in the upper half-plane. The nonnegative harmonic function $y-p\log|F_p(x+iy)|$ has a Herglotz representation. Its boundary measure is absolutely continuous with density $-p\log|F_p|$ in the Poisson normalization, since horizontal convergence is locally in $L^1$ even at isolated logarithmic singularities. A positive linear term $cy$ would give $p\log|F_p(x+iy)|\le(1-c)y$ and, by real symmetry, a smaller type. Thus
$$
 p\log|F_p(x+iy)|=y+(\mathcal P_y*(p\log|F_p|))(x).
$$
Redefine $V_p=p\log F_p-\mathcal W$ up to an imaginary constant chosen to make $V_p(i)$ real. Denote the new boundary values by $u_p+i\psi_p$. Subtraction gives
$$
 V_p(z)=\frac1{\pi i}\int
 \left(\frac1{x-z}-\frac{x}{1+x^2}\right)u_p(x)\,dx .
$$
For $D_0(u)=e^u-1-u$ the comparison and trial bound give
$$
 0\le\int w D_0(u_p)\le I_p-J=O(p^2).
$$
On $|u|\le1$ this function dominates a positive multiple of $u^2$, and outside it dominates a positive multiple of $|u|$. Thus $\int |u_p|\,d\gamma=O(p)$. In particular $|V_p(x+iy)|\le C_Rp/y$ on $|x|\le R$, $0<y\le1$. Its real part is bounded above on closed compact sets uniformly in $p$ by the exponential type bound and continuity of $\mathcal W$.

Let $n_p(x)$ now count the zeros of $F_p$ between zero and $x$, with multiplicities and a negative sign on the left. Crossing a real zero from the upper half-plane decreases the argument by $\pi$ per multiplicity as $x$ increases. For a real constant $d_p$ this gives
$$
 \psi_p=\pi N_o-\pi p(n_p+d_p).
$$
In fact $\psi_p\to0$ uniformly on compact intervals, allowing either one-sided value at a jump. To prove this, pair the imaginary part of the integral representation at height $y$ with a smooth compactly supported $\chi$. Up to a constant the paired kernel is
$$
 \int\chi(t)\left(\frac{x-t}{(x-t)^2+y^2}-\frac{x}{1+x^2}\right)\,dt .
$$
For bounded $x$ subtract $\chi(x)$ in the odd term on $|x-t|\le1$. For large $x$ the leading terms cancel. The kernel is bounded by $C_\chi/(1+x^2)$ uniformly for $0<y\le1$. Thus $\psi_p=O(p)$ distributionally. The functions $\psi_p-\pi N_o$ are nonincreasing with continuous distributional limit $-\pi N_o$. Sandwich each value by nonnegative smooth averages on its two sides and use a finite mesh on compact intervals to get the asserted uniform convergence.

Subtract the phase at zero. For each $X>0$ we have $p n_p(X)\to N(X)$. For $s>0$ bracket $N^{-1}(s)$ by two points in the strictly increasing range and use $p j(p)\to s$. For $s=0$, every $a+\epsilon$ already has positive limiting scaled count. Together with the zero-free interval this proves the first-quantile assertion as well.

## Appendix on the continuous extremal problem

This appendix is in the type $1/p$ normalization and uses its own transform notation. In particular $F$ denotes a scaled competitor.

## The domain and its phase

Let $Q$ be the first quadrant. In coordinates $\zeta=u+i\eta$ take the domain
$$
 \Omega=\{\eta>-\pi,\ u>f(\eta)\},\qquad
 f(\eta)=\begin{cases}
 0&\eta\ge0,\\
 \log\cos\eta&-\pi/2<\eta<0,\\
 -\infty&-\pi<\eta\le-\pi/2.
 \end{cases}
$$
Choose the map $\zeta:Q\to\Omega$ taking $0,1,\infty$ to the origin, the left end and the upper right end respectively. Translation to the right contracts any loop after moving it into the convex region $u>0$. The two ends give distinct prime ends. Vertical crosscuts separate the left channel and large quarter circles centered at $-i\pi$ separate the upper right end. The local coordinates below straighten each end to one point. All finite boundary points lie on locally simple arcs. Thus the [Caratheodory prime end theorem](https://content.ems.press/assets/public/full-texts/books/291/chapters/online-pdf/978-3-98547-572-8-chapter-5792.pdf) gives the indicated normalization. The positive imaginary axis maps to itself, $(0,1)$ to the curved arc and $(1,\infty)$ to the lower horizontal edge.

After changing signs the curved arc is $t+i\arccos(e^{-t})$. [Eremenko and Yuditskii, pp. 3 and 9](https://arxiv.org/pdf/math/0604324#page=3) use this arc in approximation of the sign function. The horizontal edge and the region determining the normalization here are different.

At the upper right end use $(\zeta+i\pi)^2$ and $s^2$. Schwarz reflection gives a locally univalent map at infinity in these coordinates, with a simple pole and positive leading coefficient. At the left end $\xi=1/(e^{-\zeta}-1)$ maps the boundary arcs to the negative imaginary and negative real axes. Locally $\xi$ ranges over the third quadrant and $\xi^2$ straightens it. Reflection again gives local univalence. Hence for some $a>0$,
$$
 \zeta(s)=as-i\pi+O(s^{-1})\quad(s\to\infty),\qquad
 \xi(s)^2\ \text{has a simple zero at }1.
$$
Define $\theta(t)=-\Im\zeta(t+i0)$ for $0<t<1$ and set $\theta(t)=\pi$ for $t>1$. On the first interval $\theta$ increases strictly from zero to $\pi/2$. Reflect by $\zeta(-\bar s)=-\overline{\zeta(s)}$. In the upper half-plane $\Im(\zeta-as)$ is bounded with boundary values $-\theta(|t|)$. The Poisson integral determines it and the imaginary axis fixes the additive real constant. Consequently
$$
 \zeta(s)=as-\frac{2s}{\pi}\int_0^\infty\frac{\theta(t)}{t^2-s^2}\,dt .
$$
In particular $\phi(y)=\Im\zeta(iy)$ increases strictly from zero. Dividing by $y$ and letting $y\downarrow0$ gives $(2/\pi)\int_0^\infty\theta(t)t^{-2}\,dt\le a$ by monotone convergence. Reflection of the map and its inverse shows $\phi'(y)>0$ at every $y>0$.

## The weight

For $\Re s\ge0$ put
$$
 g(s)=as-2\log(1+s)+\frac2\pi\int_0^1\frac{\theta(t)}{t+s}\,dt,\qquad
 G(s)=e^{g(s)-g(1)}.
$$
The preceding integrability bound gives continuity up to the axis, including a one-sided first derivative at zero. Define
$$
 w(X)=
 \begin{cases}
 G(\sqrt{1-X^2/a^2})& |X|\le a,\\
 |G(i\sqrt{X^2/a^2-1})|& |X|>a .
 \end{cases}
$$
The weight is positive and continuous with $w(0)=1$. Subtracting the representation of $\zeta$ and integrating the tail gives, in the first quadrant,
$$
 g(s)-\zeta(s)=\frac2\pi\int_0^1\frac{t\theta(t)}{t^2-s^2}\,dt-\log(1-s^2),
$$
where the logarithm is real on the imaginary axis. Therefore $\Im g(iy)=\phi(y)$ for $y>0$. Also $|G(iy)|\asymp(1+y^2)^{-1}$, so $w(X)\asymp(1+X^2)^{-1}$. Write
$$
 P_r b=\frac{2r}{\pi}\int_0^\infty\frac{b(y)}{r^2+y^2}\,dy,\qquad r>0 .
$$
The real part of $g(s)-as-g(1)$ grows at most logarithmically in the right half-plane. Its Poisson integral has the same growth and the difference extends by odd reflection to a sublinear harmonic function vanishing on the axis. Thus
$$
 \log G(r)=ar+P_r\log|G(i\,\cdot)|.
$$

## Boundary values of an auxiliary transform

Put $H(s)=\sqrt{1-s^2}G(s)$ with the positive branch on the imaginary axis, and $M=He^{-\zeta}$. Since $M(iy)=\sqrt{1+y^2}|G(iy)|$, reflect across the imaginary axis. For $0<r<1$ the arc equation gives
$$
 M(r+i0)=H(r)(1+i\tan\theta(r)).
$$
On $(1,\infty)$ the boundary value is purely imaginary. The simple zero of $\xi^2$ cancels the square root singularity at 1. Thus $M$ is bounded there, bounded at zero and $O(|s|^{-1})$ at infinity. The Poisson integral of its real part, with the imaginary constant fixed by decay, gives
$$
 M(s)=-\frac{2is}{\pi}\int_0^1\frac{H(r)}{r^2-s^2}\,dr,\qquad\Im s>0.
$$
In the comparison below take $R(r)=1$ and $\widetilde w=w$.

## A logarithmic lower bound

In what follows $R$ is continuous and positive on $[0,1]$. We use only that $\Im M(r+i0)>0$ on $(0,1)$ and that the transform above has density $H(r)R(r)$. Write
$$
 \begin{aligned}
 B&=\int_0^1 G(r)R(r)\frac{dr}{\sqrt{1-r^2}},\\
 d\mu(r)&=G(r)R(r)\frac{r\,dr}{\sqrt{1-r^2}},\qquad
 d\nu(y)=\frac{yM(iy)}{1+y^2}\,dy .
 \end{aligned}
$$
On the positive axis these are the inner and outer parts of $\widetilde w(X)\,dX/a$, where $\widetilde w$ equals $w$ times $R(\sqrt{1-X^2/a^2})$ inside the gap $|X|<a$ and equals $w$ outside. Substitution of the transform at $iy$ yields
$$
 \int P_r b\,d\mu(r)+\int b\,d\nu=B P_1 b .
$$
Indeed the combined factor is
$$
 \frac{r^2}{r^2+y^2}+\frac{y^2(1-r^2)}{(1+y^2)(r^2+y^2)}
 =\frac1{1+y^2}.
$$
Tonelli's theorem first gives the identity for nonnegative functions, then subtraction gives it whenever $P_1|b|<\infty$. In particular $\int\widetilde w=2aB$.

For $\Re q>0$ put
$$
 K(r,q)=\log\left|\frac{r+q}{r-q}\right|,\qquad
 D(q)=BK(1,q)-\int K(r,q)\,d\mu(r).
$$
This is the half-plane Green kernel evaluated at a real point. For $0<q<1$, differentiate the logarithmic potential in principal value, subtracting the locally smooth density at $q$. Combining the fractions and taking the imaginary boundary value of $M$ gives
$$
 \begin{aligned}
 D'(q)&=\frac{2B}{1-q^2}-2\,\mathrm{pv}\int_0^1
 \frac{r^2G(r)R(r)}{(r^2-q^2)\sqrt{1-r^2}}\,dr\\
 &=-\frac{2q^2}{1-q^2}\,\mathrm{pv}\int_0^1
 \frac{H(r)R(r)}{r^2-q^2}\,dr
 =\frac{\pi q}{1-q^2}\Im M(q+i0)>0 .
 \end{aligned}
$$
The density belongs to $L^{3/2}$, so the integrated logarithm is continuous even at the endpoints by local $L^3$ continuity of translated logarithms. Thus $D(0)=0$ and $D(q)\to+\infty$ at 1. Off the segment in the right half-plane, $D$ is harmonic, zero on the imaginary axis and uniformly small at infinity. Apply the minimum principle on truncated domains and then its strict form. We obtain $D(q)>0$ throughout the open half-plane, interpreting the value at 1 as infinite.

Let $F$ be entire of type at most $1/p$, with $F(0)=1$ and $\int |F|^p<\infty$. Plancherel-Polya boundedness and the Bernstein growth estimate give $|F(z)|\le C_F e^{|\Im z|/p}$. Set
$$
 A(s)=F(a\sqrt{1-s^2})F(-a\sqrt{1-s^2}),\qquad U(s)=\tfrac p2\log|A(s)|.
$$
Evenness of the product makes $A$ entire, with $A(1)=1$. Since $|1-s^2|\le1+|s|^2$, the imaginary part of the square root has modulus at most $\Re s$ in the right half-plane. Hence $e^{-2as/p}A(s)$ is bounded there. Half-plane factorization gives
$$
 U(r)-\log G(r)=P_r b-V(r),\qquad
 b(y)=U(iy)-\log|G(iy)|.
$$
Here $b$ is even with $P_1|b|<\infty$. To see the form of $V$, divide the bounded analytic function by its Blaschke product. Subtract its remaining logarithmic modulus from a constant upper bound and represent the resulting positive harmonic function by a boundary measure and a linear term. The absolutely continuous part gives the boundary logarithm, which is integrable against harmonic measure at 1. The omitted nonnegative terms in $V$ are the zero kernels $K(r,q)$ with weight $p/2$ per multiplicity, a multiple of $r$, and a positive mixture of $r/(r^2+t^2)$ from any singular part.

For each such term $\int V\,d\mu\le BV(1)$. For the zero kernels this was just proved. The linear kernel leaves $\int_0^1 HR\,dr$ and the boundary kernel leaves
$$
 \frac{t^2}{1+t^2}\int_0^1\frac{H(r)R(r)}{r^2+t^2}\,dr
$$
for $t\ne0$, with zero remainder by direct subtraction at $t=0$. Tonelli's theorem applies to the positive sums. Since $P_1b=V(1)$, the measure identity yields
$$
 \frac1{2a}\int\widetilde w(X)\log\frac{|F(X)|^p}{w(X)}\,dX
 =B V(1)-\int V\,d\mu\ge0 .
$$
The positive part is integrable by boundedness of $\widetilde w/w$ and $\log^+ t\le t$. The identity for the symmetrized logarithm then controls the negative part on both half-axes.

## Passing from a continuous phase to zeros

Define $N(t)=0$ on $[0,a]$ and $N(t)=\phi(\sqrt{t^2/a^2-1})/\pi$ above $a$. The phase integral gives $N(t)\le t/\pi$ and $N(t)=t/\pi-1+O(1/t)$ at infinity. Differentiating the integral for $\phi$ is justified by the integrable majorant $\theta(u)/u^2$. The derivative is bounded. Since the derivative of $\sqrt{t^2-a^2}$ decreases, the largest increment occurs next to $a$, giving
$$
 N(t+h)-N(t)\le C(h+\sqrt h),\qquad t\ge0,\ h>0.
$$
For $\Im z>0$ we claim
$$
 \mathcal W(z)=\int_a^\infty \log(1-z^2/t^2)\,dN(t)
 =g(\sqrt{1-z^2/a^2})-g(1).
$$
Use the logarithm real on the positive imaginary axis and the root with positive real part. The integral converges by $\int t^{-2}\,dN<\infty$ and extends continuously to the boundary. Indeed the integral of a local logarithmic singularity on a ball of radius $\epsilon$ is $O(\sqrt\epsilon(1+|\log\epsilon|))$ by the increment bound and layer integration. The imaginary boundary values on $X>a$ are $-\pi N(X)$ on both sides, since the root approaches the negative imaginary axis. The values agree by symmetry on the negative ray and vanish in the gap. Reflect the difference to an entire function. For $t>2|z|$ the logarithm is $O(|z|^2/t^2)$. Elsewhere split its real part into $\log|t-z|+\log|t+z|-2\log t$, using the local bound at distances below 1. This gives growth $O((1+|z|)\log(2+|z|))$ for the difference. It is therefore affine, real on both axes and zero at zero. This proves the claim, including
$$
 \log w(X)=\int_a^\infty\log|1-X^2/t^2|\,dN(t).
$$

Choose $t_j$ by $N(t_j)=jp$ for $j\ge1$ and let $F_p(z)=\prod_{j\ge1}(1-z^2/t_j^2)$. As $t_j\ge\pi jp$, the Euler product bounds its modulus by $\sinh(|z|/p)/(|z|/p)$. It is admissible in type and normalization. Write $dN_p=p\sum_j\delta_{t_j}$. Then $|N_p-N|\le p$.

For $X\ge0$ and $0<p<1/2$ define
$$
 \ell(t)=\log|1-X^2/t^2|,\quad L=\log(4(2+X)/p^2),\quad k=\max(\ell,-L).
$$
The variation of $k$ on $[a,\infty)$ is at most $2L+\log(1+X^2/a^2)$ by its two monotonicity intervals. Integration by parts bounds $\int\ell\,dN_p$ above by $\int k\,dN$ plus $p$ times this variation. For $v\ge L$, $\ell<-v$ implies $|t-X|\le2Xe^{-v}$. Thus
$$
 \int(k-\ell)\,dN\le C\int_L^\infty(Xe^{-v}+\sqrt X e^{-v/2})\,dv=O(p)
$$
uniformly. By symmetry for all real $X$ we get
$$
 |F_p(X)|^p\le w(X)\exp\{Cp(1+\log(1/p)+\log(2+|X|))\}.
$$
For small $p$ the right side is integrable. Using $e^u-1\le u e^u$ for $u\ge0$ and the quadratic decay of $w$ gives $I_p\le\int w+O(p\log(1/p))$.

## The value and stability

With $R=1$ the logarithmic bound and $\log t\le t-1$ imply $\int |F|^p\ge J:=\int w=2aB$. The product construction gives $\lim_{p\downarrow0} I_p=J$. In particular
$$
 c_0=\frac{\pi}{aB},\qquad B=\int_0^1\frac{G(r)}{\sqrt{1-r^2}}\,dr .
$$
The scalar inequality $t-1-\log t\ge(\sqrt t-1)^2$ also yields
$$
 \int (|F|^{p/2}-\sqrt w)^2\le \int|F|^p-J.
$$
Consequently every asymptotically optimal family has power densities converging in $L^1$ to $w$ by Cauchy-Schwarz. Equality for finite $p$ forces $|F|^p=w$ everywhere by continuity. There are then no real zeros and, by strict positivity of the Green remainder, $A$ has no zeros in the right half-plane. Any nonreal zero $z$ of $F$ would give such a zero through $s^2=1-z^2/a^2$. Hadamard factorization would now make $F$ the exponential of an affine polynomial, incompatible with integrability. The infimum is attained by normal families, since the fixed-type point bound controls real suprema of a minimizing sequence and Fatou's lemma applies. Hence $2\mathcal C_p/p<c_0$ for every fixed $p>0$.
