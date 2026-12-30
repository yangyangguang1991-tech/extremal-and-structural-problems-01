# The first variance bound in high degree

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A077

Let $P$ have degree $n\ge2$, complex zeros $z_i$ and critical points $w_j$, counted with multiplicity. Put
$$
\sigma_1=\min_{c\in\mathbb C}\frac1n\sum_i|z_i-c|,\qquad h=\max_i\min_j|z_i-w_j|.
$$

**Claim.** There is an absolute integer $n_0$ such that $h\le\sigma_1$ for all $n\ge n_0$.

[Khavinson, Pereira, Putinar, Saff and Shimorin](https://arxiv.org/abs/1010.5167) formulate the variance conjecture. [Eriksson](https://airr.science/papers/ARR-2026-6G4VMGFC1Z9SVA3M/versions/v1/) gives earlier estimates and cases with restricted support. [Teng Zhang, Theorem 1.4](https://hexagonmath.org/pdf/2612.04066v1#page=2) states $h\le\sigma_1$ in all degrees. Our proof does not rely on that result. For the normalized derivative on a segment see [his equations (1.2) and (1.6)](https://hexagonmath.org/pdf/2612.04066v1#page=3). The [quadratic bound of Bouthat and Fallat](https://arxiv.org/abs/2610.12499) uses a different measure of spread. The proof below is asymptotic and supplies no numerical starting degree.

## A violating zero and the minimizing center

Suppose a counterexample sequence has degrees tending to infinity. All limits below allow passage to subsequences. The case of a single repeated zero is immediate. Translate a minimizing center to zero, scale so $\sum|z_i|=n$, make $P$ monic and rotate the violating zero to $z_1=t\ge0$. Thus $|t-w_j|>1$ for $1\le j\le m=n-1$ and $|P'(t)|>n$.

The modulus comparison below is a case of [Malamud, Theorem 4.6](https://arxiv.org/pdf/math/0304158#page=19). For a monic polynomial with zeros $z_i$, the compression of $\operatorname{diag}(z_i)$ to the orthogonal complement of $e=(1,\ldots,1)/\sqrt n$ has characteristic polynomial $P'/n$. Indeed the associated cofactor is $P(z)e^*(zI-\operatorname{diag}(z_i))^{-1}e=P'(z)/n$, first off the zeros and hence identically. In an orthonormal Schur basis $u_j$ of this complement the diagonal entries are the critical points $w_j$ in some order. Thus $w_j=\sum_i|u_{ij}|^2z_i$. The sum over $j$ of the weights for a fixed $i$ is the corresponding diagonal entry of $I-ee^*$, namely $(n-1)/n$. In particular
$$
\sum_j|w_j|\le\frac{n-1}{n}\sum_i|z_i|.
$$

The same weights show that the arithmetic means of the two multisets agree. In particular $0<t\le n$, since at $t=0$ the strict inequalities would contradict $\sum |w_j|\le m$.

The one-sided directional derivatives of the sum of distances at zero give vectors $v_i$ summing to zero, where $v_i=z_i/|z_i|$ for nonzero roots and $|v_i|\le1$ for zero roots. Indeed the sum over nonzero roots has modulus at most the number of zero roots. For $|z|\le1/32$ we have
$$
\log|P(z)|\le n|z|^2 .
$$
For $\rho=|z_i|\ge1/2$, apply $\log u\le u-1$ and the tangent bound for the square root at $\rho^2$ to obtain
$$
\log|z_i-z|\le \rho-1-\Re(z\overline v_i)+|z|^2/(2\rho).
$$
For $\rho<1/2$ use $\log(\rho+1/32)\le\rho-1-1/32$, seen by checking the increasing difference at $1/2$. Summing proves the claim, with logarithm $-\infty$ at a zero. On $|z|\le C/\sqrt n$ Cauchy estimates with radius $1/\sqrt n$ now give $|P'|=O_C(\sqrt n)$ and $|P''|=O_C(n)$. Comparing at $t$ implies $t\sqrt n\to\infty$.

## A normalized integral

Put
$$
\ell_j=t/(t-w_j),\quad x_j=1-\ell_j,\quad
\Lambda=\sum_j\ell_j,\quad Q=\sum_j|\ell_j|^2,
$$
$$
R(s)=\prod_j(1-s\ell_j)=P'(t(1-s))/P'(t),\qquad I=\int_0^1R(s)\,ds .
$$
Then $|\ell_j|\le t$, $\sum |x_j|\le m$ and $\Re\Lambda\ge0$. Jensen's inequality applied to $t^2/(t+|w_j|)^2$, and $\sum|\ell_j|\le2m$, give
$$
mt^2/(1+t)^2\le Q\le\min(mt^2,2mt).
$$
Set $V=\sum_i(|z_i|-1-\log|z_i|)$, with $V=\infty$ if any root vanishes. Every summand is nonnegative. Integration and the derivative bound yield
$$
I=-P(0)/(tP'(t)),\qquad n|I|\le e^{-V}/t\le\min(1/t,e^{1-t}).
$$
The last estimate keeps only the term for $t$ in $V$. Also $R(1)=O(n^{-1/2})$. Write $R_j,R_{ij}$ for products with the specified factors omitted. Differentiation without division gives
$$
R'+\Lambda R=-s\sum_j\ell_j^2R_j,\qquad
\Lambda I=1-R(1)-\int_0^1s\sum_j\ell_j^2R_j(s)\,ds. \tag{1}
$$

## An integral lemma

Assume $Q\to\infty$, $\max|\ell_j|=o(\sqrt Q)$, and for fixed $C,c>0$, uniformly in $j$,
$$
|R(s)|,\ |R_j(s)|\le C\exp(-c\min(v^2,v)),\qquad v=s\sqrt Q,\quad 0\le s\le1. \tag{2}
$$
Put $A=\Lambda/\sqrt Q$. If $A\to a\in\mathbb C$, then $\sqrt Q I$ tends to a nonzero limit. If $|A|\to\infty$, then $\Lambda I\to1$.

To prove this, let $B=\sum\ell_j^2/Q$. Its modulus is at most one. When $\Re A$ is bounded,
$$
\sum_j(\Im\ell_j)^2
\le2\max_j|x_j|\sum_j(|x_j|-\Re x_j)
\le2(1+\max_j|\ell_j|)\Re\Lambda=o(Q).
$$
Thus $B\to1$, using Cauchy-Schwarz for its imaginary part. Uniformly for bounded $v$,
$$
R(v/\sqrt Q)=\exp(-Av-Bv^2/2+o(1)).
$$
Indeed the cubic error is bounded by a constant times $\max|\ell_j|/\sqrt Q$. Deleting any one factor changes the exponent by $o(1)$ uniformly.

If $A\to a$, the limit of $\sqrt Q I$ by dominated convergence is $\int_0^\infty e^{-av-v^2/2}\,dv$ with $\Re a\ge0$. This is positive for real $a$. Otherwise its imaginary part is nonzero, since pairing consecutive half periods gives a strictly positive sine transform of a strictly decreasing positive Gaussian times $e^{-\Re(a)v}$ at every positive frequency.

If $|A|\to\infty$, change variables in the last integral of (1). Its integrand becomes $v\sum(\ell_j^2/Q)R_j(v/\sqrt Q)$. If $\Re A\to\infty$, this tends pointwise to zero and (2) dominates it. If $\Re A$ is bounded, the difference from $ve^{-Av-v^2/2}$ tends to zero in $L^1$ by the uniform expansion and (2), extending by zero beyond $\sqrt Q$. The integral of the comparison function is $O(1/|A|)$ by integration by parts against $e^{-Av}$, since the derivative of $ve^{-v^2/2}$ is integrable. These two alternatives cover a further subsequence of any subsequence, proving the lemma.

## Bounded targets

Pass to a subsequence with $t\to t_0<\infty$. Then $Q$ is comparable to $nt^2$ and diverges, and $\max|\ell_j|=o(\sqrt Q)$. Let
$$
D_0=\sum_j(|x_j|-1)^2,\qquad D_1=\sum_j(|x_j|-\Re x_j),\qquad Q=D_0+2D_1.
$$
For bounded $x$ an absolute constant depending only on the bound satisfies
$$
\log|1-s+sx|\le s(|x|-1)-cs^2(|x|-1)^2-cs(1-s)(|x|-\Re x).
$$
Square the modulus to get $(1-s+s|x|)^2-2s(1-s)(|x|-\Re x)$. Use $\log(1-y)\le-y$ for the angular loss and $\log(1+y)\le y-cy^2$ on the bounded range $-1<y\le\max |x_j|$. Zero factors satisfy the inequality by a limit. The sum of the linear terms is nonpositive, and deleting a single right side costs a bounded amount. Thus both $|R|$ and $|R_j|$ are bounded by
$$
C\exp(-c(s^2D_0+s(1-s)D_1)).
$$
If $D_0/Q$ stays bounded below by a positive number, (2) follows. A bounded subsequence of $A$ would force a nonzero subsequential limit of $\sqrt Q I$ by the lemma, contradicting $\sqrt Q|I|\le e\sqrt Q/n=o(1)$. Hence $\Lambda I\to1$.

Otherwise pass to a subsequence where $D_1\ge c'Q$. In (1) the integral over $[0,1/2]$ is $O(Q\int_0^{1/2}s e^{-c''Qs}\,ds)=O(1/Q)$. On the other half set $v=Q(1-s)$. The transformed integrand is dominated by $C e^{-c''v}$. At fixed $v$, $t(1-s)=O_v(1/(nt))=o(n^{-1/2})$. The Cauchy estimates imply $R=O(n^{-1/2})$ and $R'=O(t)$. Consequently the absolute integrand equals $|R'+\Lambda R|/Q=O((t+nt/\sqrt n)/Q)=o(1)$. Again $\Lambda I\to1$ by dominated convergence.

## Removing near equality

The possibility $t_0=0$ contradicts $|\Lambda|\le mt$ and $n|I|\le e$. Let $0<t_0<\infty$, take $\mathbb E$ over critical points and put $\mu=\mathbb E\ell_j$, $U=\mathbb E|\ell_j-\mu|^2$. Then
$$
|\Lambda I|\le e^{-V}|\mu|/t\le e^{-V}\sqrt{1-U/t^2}.
$$
It follows that $U,V\to0$. Each root modulus tends uniformly to one, $t\to1$, and $\sum_i(|z_i|-1)^2=O(V)$ by the quadratic minimum of $r-1-\log r$. The median condition gives
$$
|\mathbb Ew_j|^2=\left|n^{-1}\sum_i(|z_i|-1)v_i\right|^2=O(V/n).
$$
Compression gives $|w_j|\le2$ eventually. The identity
$$
|w_i-w_j|=|t-w_i||t-w_j||\ell_i-\ell_j|/t
$$
and pairwise averaging show that $\operatorname{Var}(w_j)=O(U)$. Hence $\mathbb E|x_j|^2\le\mathbb E|w_j|^2=O(U+V/n)$.

For $f(s)=1-\mu s$, differentiation followed by pairing the indices gives
$$
(Rf)'=-n\mu R-\frac{s}{m}\sum_{i<j}(\ell_i-\ell_j)^2R_{ij}.
$$
Indeed the difference from $-n\mu R$ is $\sum_i(\mu-\ell_i)R_i$, and $R_i-R_j=s(\ell_i-\ell_j)R_{ij}$. After deleting any two factors the mean of the remaining $|x_j|$ is eventually at most $1/2$, uniformly by the preceding second moment estimate. Arithmetic-geometric means give $|R_{ij}|\le e^{-(m-2)s/2}$. Since $\sum_{i<j}|\ell_i-\ell_j|^2=m^2U$, integration gives
$$
1\le e^{-V}\sqrt{1-U/t^2}
+|1-\mu|(\mathbb E|x_j|^2)^{m/2}+O(U/n).
$$
The first term is at most $1-c_0(V+U)$ with $c_0>0$ fixed. The others total $o(V+U)$ when $V+U>0$. If both vanish then the roots have modulus one, the critical points coincide, and their common mean is zero, contradicting strict violation. This excludes bounded targets.

## Unbounded targets below the linear scale

Suppose $t\to\infty$ and $t=o(n)$. If $\mathbb E|x_j|\le1-c$ along a subsequence, the arithmetic-geometric mean bound after one deletion gives $|R_j|\le e^{-cms/2}$ eventually. The last integral in (1) is $O(Q/m^2)=o(1)$, impossible since $|\Lambda|\le2m$ and $n|I|\le e^{1-t}$.

We may therefore assume $\mathbb E|x_j|\to1$. Since $|x_j|=|w_j||\ell_j|/t$ and $|\ell_j|\le t$,
$$
0\le\sum_j |x_j|(1-|\ell_j|/t)\le\sum_j(|w_j|-|x_j|)=o(m).
$$
The difference between $|\ell_j|$ and $|x_j|$ is at most one. This gives $\sum |x_j|^2\sim mt$, $Q\sim mt$ and $D_0\sim mt$. Now $\max|\ell_j|/\sqrt Q=o(1)$. Apply
$$
\log(1+y)\le y-\frac{y^2}{2(1+\max(y,0))},\qquad y>-1
$$
to $y=s(|x_j|-1)$. Deleting one term loses at most $O(t^2)=o(mt)$ in the square sum and costs at most one in the linear sum. This bounds both products by $e\exp(-cs^2Q/(1+st))$, which implies (2) since $t/\sqrt Q\to0$. Both conclusions of the lemma contradict the integral bounds, which give $\sqrt Q|I|\to0$ and $|\Lambda I|\to0$.

## Targets at linear scale

Suppose $t/n\to c\in(0,1]$. Only a bounded number of critical points have modulus exceeding $t/2$, since $\sum |w_j|\le m$. Pass to a subsequence with their number fixed and with each corresponding $x_j/n$ convergent. Denote the nonzero limits by $a_1,\ldots,a_b$. For each such limit $|t-w_j|=O(1)$ by $x_j=1-t/(t-w_j)$, so $|w_j|/n\to c$. Hence $bc\le1$ and $|a_j|\le c$.

For the points of modulus at most $t/2$ we have $\sum|x_j|\le2m/t=O(1)$. At $s=u/n$ their product of factors tends to $e^{-u}$ for fixed $u$, by expanding the logarithm with uniformly bounded $x_j$. On $0\le u\le n$ its modulus is at most $e^{-u/2}$ for large $n$ by arithmetic-geometric means. Each exceptional factor is bounded by $1+u$ because $|\ell_j|\le n$. Thus
$$
0=\lim nI=\int_0^\infty e^{-u}\prod_{j=1}^b(1+ua_j)\,du.
$$
This is impossible for $b=0$. Otherwise the [Grace-Walsh-Szegő theorem](https://arxiv.org/pdf/math/0202034#page=16) on the disk of radius $c$ for this symmetric multi-affine polynomial gives a common value $a$ with $|a|\le c\le1/b$ and $\sum_{j=0}^b b!a^j/(b-j)!=0$. With $z=ba$ the coefficients $d_j=b!/((b-j)!b^j)$ start at $d_0=d_1=1$ and then decrease strictly. When $b\ge2$, multiplying by $1-z$ yields
$$
1=\sum_{j=2}^b(d_{j-1}-d_j)z^j+d_bz^{b+1}.
$$
A strictly positive convex combination of these consecutive powers can be one on $|z|\le1$ only at $z=1$, impossible in the original polynomial. If $b=1$, then $a=-1$ and $c=1$.

For this last case $\sum_{i>1}|z_i|=n-t=o(n)$. Uniformly on $|d|\le2$,
$$
1-d\sum_{i>1}(t-d-z_i)^{-1}\longrightarrow1-d,
$$
since every denominator is $n(1+o(1))$. By Rouché's theorem the left side has a zero in $|d|<2$ for large $n$. This gives a critical point $t-d$. Multiplication of the zero equation by $t-d$ gives
$$
nd=t-\sum_{i>1}\frac{d z_i}{t-d-z_i}.
$$
Each coefficient of $z_i$ has modulus less than one, so $n|d|\le t+\sum_{i>1}|z_i|=n$, the final contradiction.

All subsequential regimes have now been excluded. The proof gives no finite threshold. For $p>0$ put $\sigma_p=\min_{c\in\mathbb C}(n^{-1}\sum_i|z_i-c|^p)^{1/p}$. Monotonicity of power means extends the conclusion at those degrees to $p\ge1$. For $0<p<1$, subadditivity implies $\sigma_1\le n^{1/p-1}\sigma_p$. The example $z(z-1)^{n-1}$ of [Khavinson et al., p. 5](https://arxiv.org/pdf/1010.5167#page=5) attains the resulting ratio $h/\sigma_p=n^{1/p-1}$. Indeed $h=1/n$, while $|c|^p+|1-c|^p\ge1$ and $c=1$ minimizes the power sum with multiplicities. See also [Zhang, Remark 1.3](https://hexagonmath.org/pdf/2612.04066v1#page=2).
