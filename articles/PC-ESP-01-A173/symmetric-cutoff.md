# A uniform sufficient bound of five times the square

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [PC-ESP-01-A173](paper.md)  /  [Exact checks](check-five.py)  /  [Output](check-five.txt)

**Proposition.** For integers $r\ge 2$ and $N\ge 5r^2$, there is a symmetric pure state on $N$ qubits whose marginals on any $r$ sites are fully separable, whereas those on every larger set are genuinely multipartite entangled.

This supplement improves the finite sufficient constant in the [article](paper.md). The construction uses its moment test and last-moment perturbation. No claim of optimality is made.

## The range starting at eleven

Fix $r\ge 11$. As in the article, suppose the two moment bodies have disjoint interiors. For the multiples of $r+1$ in $[0,N]$ there is then a nonzero real polynomial $P$ of degree at most $r$ with nonnegative values on the grid and nonpositive binomial expectation at every parameter. Put
$$
t=\lfloor r/2\rfloor,\quad n=N+2t,\quad D=r+2t,\quad
\Delta=\frac{r+1}{2n},\qquad Q(z)=(z)_t(n-z)_tP(z-t)
$$
using falling factorials. If $L$ is binomial with parameters $n,p$, cancellation gives $\mathbf E Q(L)\le 0$ for every $p$.

Let $M$ be the maximum of $|Q(nx)|$ on the unit interval and $B$ the maximum of $|P(nx-t)|$ on $[1/10,9/10]$. Since $t/n\le 1/110$, on the central interval each factor pair divided by $n^2$ exceeds $809/10000$ by the bound $9/100-1/110$. Thus $M>(809n^2/10000)^t B$. For $x\le1/50$ or $x\ge49/50$ every such pair has absolute value at most $1/50$ after normalization. The Chebyshev estimate from the article gives
$$
|Q(nx)|\le (2n^2/25)^t(1+4^{-r})B<M.
$$
It follows that a point $p$ attaining the absolute maximum satisfies $1/50<p<49/50$.

## Choosing the grid point by angle

Write $\theta(x)=\arccos(2x-1)$ and $F(v)=Q(n(1+\cos v)/2)$. On the whole circle this real trigonometric polynomial of degree at most $D$ has norm $M$. Its sign at $\theta(p)$ persists at all angular distances strictly below $\alpha=\pi/(2D)$.

To prove this assertion, translate the extremum to zero, change the sign if necessary and reflect if necessary. Suppose the resulting function $f$ satisfies $f(0)=M$ and $f(u)\le0$ at some $0<u<\alpha$. Choose $h>0$ with $u+h<\alpha$ and then $\epsilon>0$ small enough that $(1+\epsilon)\cos(Dh)<1$. The difference
$$
f(v)-(1+\epsilon)M\cos(D(v+h))
$$
has alternating strict signs at $-h,0,u,\pi/D-h$. It therefore has three zeros in that first half period of the cosine. There is at least one more in each of the remaining $2D-1$ half periods, since the cosine term exceeds $M$ in modulus at their ends. Multiplication by $\exp(iDv)$ would give a nonzero polynomial in $\exp(iv)$ of degree at most $2D$ with at least $2D+2$ distinct roots. This proves sign persistence.

The entire angular interval of radius $\alpha$ maps inside $(t/n,1-t/n)$. Indeed the angular distance from $p$ to either endpoint is at least
$$
2(\sqrt{1/50}-\sqrt{1/110})>2(14/100-10/100)>\pi/42\ge\alpha
$$
by integration of $1/\sqrt{x(1-x)}$ and reflection. The length of its image is $2\sqrt{p(1-p)}\sin\alpha$. It exceeds $2\Delta$, since
$$
D\Delta\le 13/60 < \frac7{50}\cdot\frac{156}{100}
<\sqrt{p(1-p)}\,D\sin\alpha .
$$
For $r=11$ use $D=21$ and $n\ge605$. For $r\ge12$ use $D\Delta\le(r+1)/(5r)$. The last strict inequality follows from $D\ge21$ and $\sin y\ge y-y^3/6$ for $y\ge0$.

Hence the image contains a shifted grid point $(k+t)/n$ with $0<k<N$ and $k$ divisible by $r+1$. At that point the sign persists and $Q(k+t)\ge0$. We conclude $Q(np)=M$.

## Averaging around the maximum

Set $a=\min(p,1-p)$, $b=p(1-p)$ and $\delta=x-p$. For $x\le p$ integration gives
$$
|\theta(x)-\theta(p)|\le
\frac{|\delta|}{\sqrt b}\frac{2}{1+\sqrt{x/p}}
\le\frac{|\delta|}{\sqrt b}(1+|\delta|/a).
$$
The second inequality follows by writing $2/(1+\sqrt{1-y})=1+y/(1+\sqrt{1-y})^2$ for $y=|\delta|/p$. Reflect for $x\ge p$.

Now take $x=L/n$. Its centered moments satisfy
$$
\mathbf E\delta^2=b/n,\qquad
\mathbf E\delta^4=3b^2/n^2+b(1-6b)/n^3.
$$
These follow by expanding the fourth power of a sum of independent centered Bernoulli variables. Only a single index four times or two indices twice can contribute. Since $na\ge605/50$ and $b\le a$,
$$
\frac{\mathbf E\delta^4}{a^2\mathbf E\delta^2}
\le\frac{3}{na}+\frac1{(na)^2}<\left(\frac{51}{100}\right)^2.
$$
The triangle inequality for the root mean square therefore bounds the mean squared angular displacement by $(151/100)^2/n$. Applying [Bernstein's trigonometric inequality](https://arxiv.org/abs/1903.10801) twice gives $\|F''\|_\infty\le D^2M$. Taylor expansion about the stationary point yields
$$
\mathbf E Q(L)\ge M\left(1-\frac{D^2}{2n}\left(\frac{151}{100}\right)^2\right)>0,
$$
since $D^2/(2n)\le2/5$. This contradicts the binomial sign and establishes the intersection. The grid has at least $r+2$ points because $N\ge(r+1)^2$. The last-moment argument in the article now applies without change.

## Small parameters

For $2\le r\le10$ the article gives sufficient sizes $8,15,18,38,50,112,149,296,401$ in this order. Each is at most $5r^2$. Run **python -B check-five.py** with Python 3.10 or newer and assertions enabled. It checks the sufficient thresholds directly in every residue class. It uses the permutation expansion of determinants and the binomial formula for each forward difference, independently of the elimination and difference tables in the article code.
