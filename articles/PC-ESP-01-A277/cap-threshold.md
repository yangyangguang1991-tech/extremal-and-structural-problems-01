# An antipodal entropy bound through the odd spectral threshold

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [PC-ESP-01-A277](paper.md)  /  [Supplement PDF](cap-threshold.pdf)  /  [TeX](cap-threshold.tex)

## Range and conclusion

Let $\sigma$ be uniform probability measure on $S^n$, $n=3,4$. Write $d=n+1$. Let $f$ be a nonnegative density of mass one with $\int xf\,d\sigma=0$. Define
$$
 E(x)=\frac{f(x)+f(-x)}{2},\qquad O=f-E,\qquad M=\|E\|_\infty .
$$
All integrals and norms use $\sigma$. Let $G$ vanish on constants and act by $g_k=n![k(k+n-1)]^{-n/2}$ on harmonics of degree $k\ge1$. Put $\mathcal F(f)=\langle f,Gf\rangle-\int f\log f$, with $0\log 0=0$. We use the spectral power of the ordinary Laplacian.

**Proposition.** Suppose $M\le 1/(2g_3)$, that is, $M\le5\sqrt{15}/4$ for $n=3$ or $M\le27/4$ for $n=4$. Then
$$
 \mathcal F(f)\le -\frac{\|E-1\|_2^2}{2000}
 -\left(\frac1{2M}-g_3\right)\|O\|_2^2-\frac{\|O\|_4^4}{12M^3}.
$$
In particular only the constant density can give zero, even at the endpoint. If $M\le24/5$ in dimension three or $M\le67/10$ in dimension four, the right side is at most $-\|f-1\|_2^2/2000$. This improves the caps $9/2$ and $11/2$ in the last section of the main paper. It makes no assertion for densities above the stated thresholds.

## The odd part

Since $|O|\le E$ and $f\le2M$, all terms are finite. Write
$$
 L(v)=\tfrac12\big((1+v)\log(1+v)+(1-v)\log(1-v)\big).
$$
On $(-1,1)$ we have $L''(v)=(1-v^2)^{-1}\ge 1+v^2$. Integrating twice from zero and using continuity gives $L(v)\ge v^2/2+v^4/12$ on $[-1,1]$. Pairing antipodes gives
$$
 \int f\log f-\int E\log E=\int E L(O/E)
 \ge\frac{\|O\|_2^2}{2M}+\frac{\|O\|_4^4}{12M^3}.
$$
Use zero for the integrand at $E=0$. The centering assumption eliminates degree one, so $\langle O,GO\rangle\le g_3\|O\|_2^2$. The even and odd parts are orthogonal and $G$ preserves parity. It remains to bound the even part.

## Negative mass of quadratic harmonics

Write $t_-=\max(0,-t)$. We claim that every real spherical harmonic $Q$ of degree two on either sphere satisfies
$$
 \|Q_-\|_2^2\ge\frac{53}{240}\|Q\|_2^2.
$$
We may take $\|Q\|_2=1$. Thus $Q(x)=x^\top A x$ for a real symmetric traceless $d$ by $d$ matrix $A$. Write $p_j=\operatorname{tr}(A^j)$. We have
$$
 1=\frac{2p_2}{d(d+2)},\qquad
 \int Q^3=\frac{8p_3}{d(d+2)(d+4)}.
$$
Indeed take a standard Gaussian vector $Z$ in $\mathbb R^d$. Diagonalizing $A$ and integrating the independent scalar Gaussians gives
$$
 \log\mathbb E e^{t Z^\top A Z}
 =-\tfrac12\sum_i\log(1-2t\lambda_i)
 =p_2t^2+\tfrac43 p_3t^3+O(t^4)
$$
near zero, where the $\lambda_i$ are its eigenvalues. Exponentiate and compare coefficients. The direction of $Z$ is uniform and independent of its radius by polar coordinates. Integration by parts gives $\mathbb E|Z|^{2j}=\prod_{i=0}^{j-1}(d+2i)$, proving both formulas.

Cauchy-Schwarz on the remaining eigenvalues gives $|\lambda_i|^2\le(d-1)p_2/d$. Hence $|Q|\le\sqrt{(d-1)(d+2)/2}\le15/4$. For the third moment, maximize $p_3$ at fixed $p_2$ and zero trace. The constraint gradients are independent and the feasible set is compact. At a maximizer the eigenvalues solve one quadratic equation by Lagrange multipliers. They have exactly two values of opposite signs. If the positive one has multiplicity $j$, substitution gives
$$
 \frac{p_3}{p_2^{3/2}}=\frac{d-2j}{\sqrt{d j(d-j)}}\le\frac{d-2}{\sqrt{d(d-1)}} .
$$
It follows that $\int Q^3\le 2\sqrt{2}(d-2)\sqrt{d+2}/((d+4)\sqrt{d-1})\le5/4$.

For $|t|\le15/4$ use $t_-^2\ge(t-2)^2(-7t/60-1/50)$. This is immediate for $t\ge0$. At $t=-u\le0$ the difference is
$$
 \frac4{625}+\left(u-\frac25\right)^2\left(\frac{23}{50}-\frac{7u}{60}\right)>0.
$$
Averaging at $t=Q$ and using $\int Q=0$ gives at least $(7/60)(4-5/4)-5/50=53/240$, as claimed.

## The even part and the constants

Put $h=E-1$ and let $Q$ be its projection onto degree two. Write $R=h-Q$, so $R$ has only even degrees at least four. Take $b=1/4$ for $n=3$ and $b=2159/10000$ for $n=4$. For $0\le s\le M$,
$$
 s\log s-s+1=(s-1)^2\int_0^1\frac{1-t}{1+t(s-1)}\,dt
 \ge b(s-1)^2+(1/2-b)(s-1)_-^2 .
$$
The integral decreases in $s$ and is $1/2$ at one. Use the continuous value at zero. To check $b$ it suffices to substitute $B=5$ and $B=27/4$ respectively, since $M\le B$. The integral there is $(B\log B-B+1)/(B-1)^2$. A strict lower bound for $\log B$ is $2\sum_{j=0}^{23}z^{2j+1}/(2j+1)$ with $z=(B-1)/(B+1)$, by the positive series for the inverse hyperbolic tangent.

Write $\epsilon=1/2000$, $a=b-g_4-\epsilon$ and $c=1/2-b$. Both $a,c$ are positive. Since $\int h=0$ and $G$ annihilates constants,
$$
 \begin{aligned}
 \int E\log E-\langle E,GE\rangle-\epsilon\|h\|_2^2
 &\ge (b-g_2-\epsilon)\|Q\|_2^2+a\|R\|_2^2+c\|h_-\|_2^2\\
 &\ge\left(b-g_2-\epsilon+\frac{53}{240}\frac{ac}{a+c}\right)\|Q\|_2^2 .
 \end{aligned}
$$
Indeed $Q_-\le h_-+|R|$ pointwise, and weighted Cauchy-Schwarz gives the second line by the preceding lemma. Its coefficient exceeds $1/10000$ in both dimensions. To check this use the upper bounds $(133/500,13/250)$ for $(g_2,g_4)$ when $n=3$, and the exact values $(6/25,3/98)$ when $n=4$. The function $ac/(a+c)$ increases with $a$. This proves the proposition together with the odd estimate. The two smaller caps follow by comparing $1/(2M)-g_3$ with $\epsilon$.

## Scope and verification

For the constrained exponential problem of [Zhou and Zou, Theorems 1.4 and 1.5](https://arxiv.org/pdf/2610.26691#page=7), the square completion in the main paper bounds the functional by $\mathcal F$ at the associated density. The present estimate is conditional on its antipodal average. It does not determine the unrestricted best remainder.

The companion program [cap-threshold.py](code/cap-threshold.py) checks the scalar inequalities and the polynomial identity in rational arithmetic. The analytic steps are given above.
