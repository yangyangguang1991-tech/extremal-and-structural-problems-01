# Two strict growth results for Lee's Schatten norm problem

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A123

At fixed matrix order $n$, Lee's best ratio increases strictly with the number of summands up to $n$ and is constant thereafter. We prove this over either field. One key step is a two-dimensional test on quadratic forms which also handles the real case.

Let $1<p<2$. Over the real or complex field write $|A|=(A^*A)^{1/2}$ and $\|A\|_p^p=\operatorname{Tr}|A|^p$. For $m$ square matrices of order $n$ put
$$
 c_p(m,n)=\max_{\sum |A_i|\ne0}
 \frac{\|\sum_i A_i\|_p}{\|\sum_i |A_i|\|_p},\qquad
 c_p(m)=\sup_n c_p(m,n).
$$
Normalization to denominator one gives a compact set since each modulus is dominated by their sum. The triangle inequality and eigenvalue monotonicity give $c_p(m)\le m$.

For the question of [Tang and Zhang](https://arxiv.org/abs/2510.16846) and its subsequent formulation see [Bourin and Zhang, Problem 5.9](https://arxiv.org/pdf/2610.30538#page=17). See also [Qiu](https://arxiv.org/abs/2608.17565), [Pang](https://arxiv.org/abs/2608.18112) and [Zeng, Liu and Ratnavelu](https://arxiv.org/abs/2608.15558) for the distinction between the regimes above and below exponent two.

The [Evidence Press sharp-constants manuscript](https://evidencepress.org/releases/schatten-sum-of-moduli-constants/) gives the square and rank-one benchmarks. [Schubr](https://research.luminaryoddities.org/LO-2026-0378/v/1) gives a higher-rank improvement throughout the open interval. Dimension growth, invertibility and the resulting rank gap appear in the [Evidence Press dimension manuscript](https://evidencepress.org/releases/schatten-strict-dimension-growth/). We rederive those inputs and separate them from growth in the number of summands. For the unrestricted-dimension variant see the [companion note PC-ESP-01-A127](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A127/paper.md).

## Dimension growth and the two kernels

We include the argument for the [known strict dimension result](https://evidencepress.org/releases/schatten-strict-dimension-growth/) to identify the equality hypotheses needed below. Write $X_i=|A_i|$, $A_i=U_i X_i$ with unitary factors (orthogonal in the real case), $S=\sum X_i$ and $T=\sum A_i$. A common left rotation gives $T\ge0$. Put $H=T^{p-1}$. The derivative of $\|T+tZ\|_p^p$ at zero is $p\operatorname{Re}\operatorname{Tr}HZ$ even for singular $T$. Apply trace differentiation for $|x|^p$ to the self-adjoint dilation with off-diagonal blocks $T+tZ$ and its adjoint, dividing by two. For polynomials the trace rule follows by cyclicity. Approximate the continuous derivative uniformly on a compact spectral interval and integrate. Weyl's perturbation bound controls the error in the difference quotient by the matrix order times the direction norm times the uniform derivative error.

At a maximizer $\ker S=\ker T$. Inclusion from left to right is immediate. Otherwise take a unit vector $u\in\ker T\cap\operatorname{ran}S$ with $A_i u\ne0$ for some $i$, and put $Q=I-uu^*$. Pinching to these two blocks does not increase the norm by convexity and reflection. If $u^*A_i u\ne0$, left multiplication of this one summand by $I-2uu^*$ preserves the denominator and the $Q$ compression of $T$, and creates a nonzero scalar block. This contradicts optimality. Otherwise rotate $A_i$ on the left through angle $t$ in the plane of $u$ and $A_i u$. For the two angles $\pm t$ the scalar blocks contribute $\|A_i u\|^p|\sin t|^p$ to each pinched norm power. The two $Q$ compressions average to $T+O(t^2)$, so their average norm power is at least $\|T\|_p^p-O(t^2)$. Since $p<2$ this again contradicts maximality.

For $m\ge2$ choose a maximizer with some $\operatorname{rank}X_i<\operatorname{rank}S$. If necessary transfer a multiple of a rank-one projection between $X_1$ and $X_2$ on the support of $S$ while fixing the rotations. If all moduli are positive definite there, zero is interior to the feasible interval. By convexity an endpoint preserves optimality and drops a rank. Rotate the sum to positivity again.

Choose a unit $y\in\operatorname{ran}T$ orthogonal to $\operatorname{ran} A_i$ and solve $Hu=y$. Extend by a zero coordinate $e$. Preserve $U_i$ on the support of $X_i$, set $U_i e=y$ and complete it to a unitary. For $w=u+Le$ increase $X_i$ by $tww^*$ with $t\ge0$. Write $d=c_p(m,n)^p$. The right derivative at zero of the numerator power minus $d$ times the denominator power is
$$
 p\operatorname{Re}(Hw)^*U_iw-pd\,w^*S^{p-1}w
 =p(L-d\,u^*S^{p-1}u),
$$
since $U_i u\perp y$. Taking $L$ large proves $c_p(m,n+1)>c_p(m,n)$.

For $m\ge2$, if any maximizer had support of dimension $s<n$ for $S$, compress to that support and choose rotations $W_i$ there maximizing $\operatorname{Re}\operatorname{Tr}H W_i X_i$ separately. Each maximum is $\|X_i H\|_1$, at least the old pairing. By duality the new sum has norm at least $\|T\|_p$, since $\operatorname{Tr}HT=\|H\|_{p/(p-1)}\|T\|_p$. This contradicts dimension growth. Both $S,T$ are therefore invertible.

## The benchmark in square size

Set $q=p/(2-p)>p$. For $a\ge0$ and $x\ge1$ put
$$
 R_a(x)=\frac{\sqrt{x+a}\,(x^q+a)^{1/(2q)}}{(x^p+a)^{1/p}},
 \qquad D_j=\max_{x\ge1} R_{j-1}(x).
$$
The ratio tends to one at infinity and equals one at $x=1$. At fixed $z=a/x^p>0$ its logarithmic derivative with respect to $\log x$ is
$$
 \frac{p-1}{2}\left(\frac{zx^{p-1}}{1+zx^{p-1}}-\frac{zx^{p-q}}{1+zx^{p-q}}\right)>0
 \quad(x>1).
$$
Thus $R_a(x)>1$ for $a>0,x>1$, and $R_a(x)\le D_j$ whenever $a\le j-1$, by increasing $x$ at fixed $z$ until the parameter reaches $j-1$.

Use block rows $B=[U_iX_i^{1/2}]_i$, $C=[X_i^{1/2}]_i$. Schatten Hölder gives
$$
 \|T\|_p=\|BC^*\|_p\le\|B\|_2\|C\|_{2q}
 =\sqrt{\operatorname{Tr}S}\,(\operatorname{Tr}S^q)^{1/(2q)} .
$$
After division by $\|S\|_p$ the right side is at most $D_n$. Indeed maximize the scale-invariant expression on the trace-one simplex. The Lagrange multiplier is zero by homogeneity on the positive support. Every positive eigenvalue $s$ satisfies
$$
 \frac1{2\operatorname{Tr} S}+\frac{s^{q-1}}{2\operatorname{Tr} S^q}
 -\frac{s^{p-1}}{\operatorname{Tr} S^p}=0.
$$
The left side is strictly convex in $s^{p-1}$, giving at most two positive values. One value gives ratio one. With two, take $x$ as the larger divided by the smaller and $a$ as the multiplicity of the smaller divided by that of the larger. The expression is $R_a(x)$ with $a\le n-1$.

In size $j$ take $S=\operatorname{diag}(x,1,\ldots,1)$ and $R=(\operatorname{Tr} S/\operatorname{Tr}S^q)S^q$. Choose a real orthogonal matrix with constant first row $1/\sqrt j$ and let $P_i$ project onto its columns. Since $R-S$ has trace zero and constant diagonal after the first position, $P_i(R-S)P_i=0$. Taking $A_i=R^{1/2}P_i S^{1/2}$ gives $|A_i|=S^{1/2}P_i S^{1/2}$ by squaring. The ratio is $R_{j-1}(x)$ by direct substitution. Thus $c_p(m,n)=D_n$ when $m\ge n$, by zero padding.

A family of ranks at most $k$ compresses to order at most $mk$ by compressing the joint domain support and joint image separately. These isometries preserve both norms. Hence the rank-one optimum is $D_{\min(m,n)}$ and is strictly suboptimal when $2\le m<n$. For fixed $m\ge2$ no bounded-rank family can approach $c_p(m)$.

## Strict growth in the number of summands

For $m=1<n$ use the strict inequality $D_2>1$. Suppose $2\le m<n$ and appending a zero summand preserves optimality. Use $S,T,H,d$ as above, so $S,T>0$ and $d>1$. In the free slot insert $tUvv^*$ for a unit $v$ and an arbitrary unitary $U$. Maximizing the first derivative over $U$ gives
$$
 \|Hv\|\le d\,v^* S^{p-1}v .
$$
The matrices $M_i=dS^{p-1}-(HU_i+U_i^*H)/2$ are positive semidefinite and $\sum_i\operatorname{Tr} M_i X_i=0$. Thus $M_i$ annihilates $V_i=\operatorname{ran}X_i$. Each unit vector $v\in V_i$ satisfies
$$
 \|Hv\|\le d\,v^*S^{p-1}v=\operatorname{Re}(Hv)^*U_iv\le\|Hv\|,
$$
so $Hv=\lambda_v U_i v$ with $\lambda_v=\|Hv\|>0$.

All these scalars agree. For two such vectors $v,w$, put $A=H^2$, $B=dS^{p-1}$ and consider positive trace-one matrices on their span with $\operatorname{Tr}A\rho=(\lambda_v^2+\lambda_w^2)/2$. Minimize $\operatorname{Tr}B\rho$. An extreme minimizer has rank one. Otherwise the self-adjoint perturbations on its support have real dimension at least three, and the two homogeneous trace constraints leave a nonzero perturbation feasible in both directions for small steps. The feasible midpoint of $vv^*$ and $ww^*$ thus gives a unit vector with
$$
 \sqrt{(\lambda_v^2+\lambda_w^2)/2}\le\operatorname{Tr}B\rho_{\min}
 \le(\lambda_v+\lambda_w)/2,
$$
forcing equality. This proof works for real symmetric matrices as well.

Denote the common value by $\lambda$. Summation gives $T=HS/\lambda$ and hence $S=\lambda T^{2-p}$. On $V_i$, the equalities $M_i v=0$ and $U_i^*Hv=\lambda v$ imply $2d\lambda S^{p-1}v=(H^2+\lambda^2 I)v$. Since these spaces span, every eigenvalue $s$ of $S$ satisfies
$$
 (s/\lambda)^{q-1}+\lambda^2-2d\lambda s^{p-1}=0.
$$
Again there are at most two values. With just one, $H=\lambda I$ and $T=S$, which is impossible. With two values the eigenvalues of $H$ straddle $\lambda$ strictly, since $\|Hv\|=\lambda\|v\|$ on a spanning family of subspaces. Projection onto the upper eigenspace is injective on each $V_i$. If its dimension is $b$, then $n\le\sum\dim V_i\le mb$. But $T=(S/\lambda)^{1/(2-p)}$ and $\operatorname{Tr}H^2 S=\lambda^2\operatorname{Tr}S$ by the contact relations. As $H^2=(S/\lambda)^{q-1}$ this gives $\lambda^{q+1}=\operatorname{Tr}S^q/\operatorname{Tr}S$. Thus the benchmark inequality is an equality and the ratio is $R_{(n-b)/b}(x)\le D_m$. This contradicts $c_p(m,n)>c_p(m,m)$. The proof is analytic and uses no numerical optimization.
