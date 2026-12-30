# A quadratic size bound for resistant qubit states with a fixed number of survivors

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A173

Let $r\ge2$. For every integer $N\ge8r^2$ there is a permutation-symmetric pure qubit state strongly resistant to $N-r-1$ losses. Thus any $r+1$ survivors retain genuine multipartite entanglement and any $r$ survivors are fully separable. The proof gives an explicit sufficient constant. It combines an intersection argument for $r\ge9$ with exact integer certificates for the smaller parameters.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## Entanglement on symmetric support

Every term of positive weight in a pure-state ensemble belongs to the support, as follows by taking the trace against the orthogonal projection onto its kernel. If a permutation-invariant pure vector is a product across a nontrivial cut, take one site on each side. The two-site marginal is $\sigma\otimes\sigma$ with $\sigma$ the common one-site marginal. The swap has expectation one by symmetry and also expectation $\operatorname{tr}(\sigma^2)$. Thus $\sigma$ is pure and the vector is a tensor power. Consequently any biseparable state supported on the symmetric subspace is a mixture of tensor powers. On this support, failure of full separability implies genuine multipartite entanglement.

## Moments on a grid

A normalized Dicke vector $|D_{N,k}\rangle$ is the equal positive superposition of strings of weight $k$. Write $(k)_j$ for the falling factorial with order zero equal to one. For a set $G\subseteq\{0,\ldots,N\}$ of weights separated by at least $r+1$, take
$$
|\psi\rangle=\sum_{k\in G}\sqrt{w_k}|D_{N,k}\rangle,\qquad
u_j=\sum_{k\in G}w_k\frac{(k)_j}{(N)_j}
$$
with nonnegative weights of sum one. The moment $u_j$ is the probability of ones at $j$ specified sites. On retaining $r$ sites no two distinct weights can have the same discarded string. The marginal is a mixture diagonal in the Dicke basis. Its within-weight entries at weight $b$ are recovered from $u_0,\ldots,u_r$ by inclusion-exclusion for $b$ specified ones and $r-b$ zeros.

Put
$$
C_l=\operatorname{conv}\{(p,\ldots,p^l):0\le p\le1\},\qquad
v(k)=\left(\frac{(k)_j}{(N)_j}\right)_{1\le j\le r},\qquad
A_r=\operatorname{conv}\{v(k):k\in G\}.
$$
For separability on $l$ sites, the tensor-power description requires $(u_1,\ldots,u_l)\in C_l$, by taking the individual probabilities of one. At $l=r$ this suffices. Average the projectors onto $(\sqrt{1-p}|0\rangle+e^{i\theta}\sqrt p|1\rangle)^{\otimes r}$ over the representing distribution of $p$ and the $r+1$ equally spaced phases. The phases remove cross-weight entries, and the remaining entries agree by inclusion-exclusion. At $l=r+1$ we use only necessity.

## Intersecting interiors when $r\ge9$

Take $N\ge8r^2$ and all multiples of $r+1$ from zero through $N$ as $G$. Both moment bodies are full dimensional by the Vandermonde determinant, since the falling factorials have distinct degrees. If the interiors were disjoint, a weak separating hyperplane would give a nonzero polynomial $P$ of degree at most $r$ satisfying
$$
P(k)\ge0\quad(k\in G),\qquad \mathbf E P(K)\le0\quad(K\sim\operatorname{Bin}(N,p),\ 0\le p\le1).
$$
Indeed apply the affine functional to $v(k)$ and use the binomial factorial moments.

Choose $t=\lfloor r/2\rfloor$, $n=N+2t$ and $D=r+2t\le2r$. Dampen at both endpoints by setting
$$
Q(z)=(z)_t(n-z)_tP(z-t).
$$
For $L\sim\operatorname{Bin}(n,p)$, cancellation of factorials gives
$$
\mathbf E Q(L)=(n)_{2t}[p(1-p)]^t \mathbf E P(K).
$$
Let $M=\max_{0\le x\le1}|Q(nx)|$ and $B=\max_{1/10\le x\le9/10}|P(nx-t)|$. Both are positive. Set $\Delta=(r+1)/(2n)$. For $r\ge9$ we have
$$
t/n\le\Delta\le1/128,\qquad D\Delta\le (r+1)/(8r)\le5/36.
$$
On the central interval every pair of normalized factors $(x-j/n)(1-x-j/n)$ for $0\le j<t$ is at least $9/100-1/128>41/500$. Thus $M>(41n^2/500)^t B$.

Rescaling the central interval to $[-1,1]$ sends the full interval to $[-5/4,5/4]$. The Chebyshev extremal bound gives $|P(nx-t)|\le T_r(5/4)B$. Indeed, if the bound at an exterior point were exceeded, subtracting the matching multiple of the Chebyshev polynomial would give alternating signs at its $r+1$ extrema and one further zero at the exterior point. Also
$$
T_r(5/4)=(2^r+2^{-r})/2\le4^t(1+4^{-r}).
$$
For $x\le1/50$ or $x\ge49/50$ each normalized factor pair has modulus at most $1/50$. Consequently
$$
|Q(nx)|\le(2n^2/25)^t(1+4^{-r})B < M,
$$
where $1+4^{-r}<41/40$ and $t\ge1$. Every maximizing point $p$ therefore lies between $1/50$ and $49/50$.

### Determining the sign at a maximum

Put $\theta(x)=\arccos(2x-1)$ and $F(\theta)=Q(n(1+\cos\theta)/2)$. This is a real trigonometric polynomial of degree at most $D$. Applying [Bernstein's trigonometric inequality](https://arxiv.org/abs/1903.10801) twice gives $\|F''\|_\infty\le D^2M$. The derivative vanishes at $\theta(p)$ even if $F(\theta(p))=-M$.

The nearest point $x_1=(k+t)/n$ on the shifted two-sided grid has $|x_1-p|\le\Delta$. Since $t/n+\Delta\le1/64<1/50$, its index satisfies $0<k<N$. On the intervening interval $x\in[1/90,89/90]$, so $|\theta'(x)|=1/\sqrt{x(1-x)}<10$. Taylor's theorem gives
$$
|Q(nx_1)-Q(np)|\le \tfrac12 M(10D\Delta)^2
\le \tfrac12 M(25/18)^2<M.
$$
As $Q(nx_1)\ge0$, the maximum has positive sign.

### Binomial averaging

For $x\le p$ integrate $|\theta'|$ and bound the second square root by its value at $p$. Then
$$
|\theta(x)-\theta(p)|\le\frac{2(\sqrt p-\sqrt x)}{\sqrt{1-p}}
\le\frac{2|x-p|}{\sqrt{p(1-p)}} .
$$
Reflect both arguments about $1/2$ for $x\ge p$. Taylor's theorem at the positive maximum now gives
$$
\mathbf E Q(L)\ge M\left(1-\frac{2D^2}{p(1-p)}
\mathbf E (L/n-p)^2\right)
=M(1-2D^2/n)>0.
$$
Here $n=N+2t>8r^2\ge2D^2$. The factorial identity contradicts separation. This proves the intersection.

## Changing the last moment

Choose an interior common point and move toward $v(k)$ for an interior grid weight $k$. The latter lies outside $C_r$ since $v_2(k)-v_1(k)^2=-k(N-k)/(N^2(N-1))<0$. The first point $u$ on the boundary of $C_r$ still lies in the interior of $A_r$.

A supporting hyperplane gives a nonzero polynomial of degree at most $r$, nonnegative on $[0,1]$ and integrating to zero against any representing measure for $u$. Every such measure is supported on its at most $r$ roots there. The Vandermonde determinant fixes the masses uniquely, hence fixes the next classical moment $c$.

In contrast $u$ is represented on $G$ with all weights positive. Move a short distance away from the barycenter and mix the barycenter back in, or use uniform weights if already there. Choose $r+2$ distinct nodes, possible by the size condition. The invertible falling-factorial matrix through degree $r+1$ gives a perturbation annihilating orders zero through $r$ but changing order $r+1$. Either sign at sufficiently small magnitude keeps all weights positive. Choose one for which $u_{r+1}\ne c$.

The moment test proves full separability at $r$ and entanglement at $r+1$. Symmetric support upgrades the latter to genuine multipartite entanglement. Any marginal on more sites also has that property, since otherwise tracing down would give a fully separable $(r+1)$-site marginal.

## Completing the seven small parameters

For $2\le r\le8$ use the following second construction. To keep its notation separate, write $k=r+1$ for the number of survivors in this section, and use $R=\lfloor k/2\rfloor$ for the number of interior nodes.

Choose distinct $p_1,\ldots,p_R$ in $(0,1)$ and let $E$ consist of these points, adjoining zero exactly when $k$ is odd. Set $w_p=\lfloor Np\rfloor$. Use normalized Dicke vectors and define
$$
|D_{N,w}\rangle=\binom Nw^{-1/2}\sum_{|u|=w}|u\rangle,\qquad
|\Psi_N\rangle=|E|^{-1/2}\sum_{p\in E}|D_{N,w_p}\rangle.
$$
For sufficiently large $N$ all distinct weights differ by more than $k$. On retaining $j\le k$ sites all cross terms disappear, since the same discarded string cannot account for a difference in total weight larger than $j$.

Let $(u)_a$ be the falling factorial, with $(u)_0=1$. On polynomials through degree $k$ define
$$
L_N(x^a)=\frac{1}{|E|}\sum_{p\in E}\frac{(w_p)_a}{(N)_a}.
$$
This gives the probability of ones on any specified $a$ sites by sampling without replacement. Inclusion-exclusion gives $L_N(x^b(1-x)^{j-b})$ for each diagonal entry of weight $b$ and the same value between any two strings of that weight. Entries between different weights vanish.

The $j$-site marginal is fully separable if and only if $L_N$ through degree $j$ is integration against a probability measure on $[0,1]$. Necessity follows by taking the one-site probabilities of one in a tensor-power decomposition. For sufficiency mix the projections onto
$$
(\sqrt{1-x}|0\rangle+e^{i\theta}\sqrt x|1\rangle)^{\otimes j}
$$
over that measure and uniform phase. Equivalently $L_N$ is nonnegative on every polynomial of degree at most $j$ nonnegative on the interval. If the moment vector lay outside the compact convex hull of $(1,x,\ldots,x^j)$, strict separation and $L_N(1)=1$ would give a violating polynomial. See also [Yu's separability result for Dicke mixtures](https://doi.org/10.1103/PhysRevA.94.060101).

## Why one more survivor changes separability

The limit functional is the average of evaluations on $E$. A nonnegative polynomial of degree at most $k-1$ vanishing there would need a double zero at every interior node and an additional zero at zero in the odd case. These total at least $k$ roots with multiplicity. On the compact set of such nonnegative polynomials of coefficient norm one the limiting average therefore has positive minimum. Coefficientwise convergence of the functionals is uniform on this set, giving separability at $k-1$.

For the opposite sign at $k$, take
$$
P(x)=x^{k-2R}\prod_{i=1}^R(x-p_i)^2 .
$$
Writing $z=w_p/N$, expansion of the two falling factorials gives, uniformly for $0\le z\le1$ and each fixed $a\ge2$,
$$
\frac{(w_p)_a}{(N)_a}=z^a-\frac{\binom a2}{N}z^{a-1}(1-z)+O_a(N^{-2}).
$$
The first two moments are exact at orders zero and one. At each interior node $P(z)=O(N^{-2})$ by the double zero and $P''(p_i)>0$. The endpoint, when present, contributes exactly zero. Thus
$$
L_N(P)=-\frac{1}{2N|E|}\sum_{i=1}^R p_i(1-p_i)P''(p_i)+O_{k,E}(N^{-2})<0
$$
eventually. The $k$-site marginal is genuinely multipartite entangled. The full pure state must be so as well, since a tensor power could not have an entangled marginal.

## A finite certificate for every fixed parameter

Set $b=R+1$, $p_i=i/b$ and $N=bt+e$ with $0\le e<b$. Taking $t\ge k+1$ ensures separation. On each residue class the weights $it+\lfloor ie/b\rfloor$ are affine. Put $U(f)=|E|(N)_k L_N(f)$. Its moments are integer polynomials in $t$ of degree at most $k$, since the summands are $(w_p)_a(N-a)_{k-a}$.

For each pair $(h,l)$ below form the matrix $(U(hx^{i+j}))_{0\le i,j<l}$.
$$
\begin{array}{c|cc}
k=2R&(x,R)&(1-x,R)\\
k=2R+1&(1,R+1)&(x(1-x),R)
\end{array}
$$
Positivity of all leading principal minors ensures strict positivity on nonzero nonnegative polynomials through degree $k-1$. To see sufficiency set $d=k-1$ and transform such a polynomial $f$ to $(1+u^2)^d f(u^2/(1+u^2))$. A nonnegative real polynomial on the line is a sum of squares of two real polynomials of degree at most $d$, by pairing conjugate factors and halving real-root multiplicities. Average the squares at $u$ and $-u$ to separate even and odd parts. Substitution $u^2=x/(1-x)$ and multiplication by $(1-x)^d$ gives sums of $h$ times squares of polynomials of degree below the corresponding $l$. This also proves eventual positive definiteness from the preceding compactness argument.

Check those minors and $-U(b^{2R}P)$. Each order-$j$ minor has degree at most $kj$ and the last polynomial degree at most $k$. For any such polynomial $g$ of degree at most $D$, compute forward differences from $D+1$ values starting at $t_0$. When the first value is positive and every subsequent difference at $t_0$ is nonnegative, the identity
$$
g(t_0+n)=\sum_{j=0}^{D}\binom nj\Delta^jg(t_0)
$$
proves positivity for every integer $n\ge0$. This test eventually succeeds because a polynomial eventually strictly positive has positive leading coefficient, as do its nonzero forward differences. Doubling the starting value therefore terminates. The property persists under a unit shift by Pascal's identity, permitting bisection.

Run **python dicke-cutoff.py** with Python 3.10 or later. If the certified starts are $t_e$, the common sufficient bound is $1+\max_e\{b(t_e-1)+e\}$. The output gives
$$
\begin{array}{c|rrrrrrrrrrr}
k&2&3&4&5&6&7&8&9&10&11&12\\\hline
N\text{ at least}&6&8&15&18&38&50&112&149&296&401&790
\end{array}
$$
These are sufficient bounds for the specified equally spaced construction. They are not minima. Here the table is used only at seven specified values of $k$. [Quinta and Andre](https://arxiv.org/pdf/2610.33160#page=7) discuss the dimension question with unrestricted local dimension.

For $k=3,\ldots,9$ the bounds are $8,15,18,38,50,112,149$, respectively. Each is at most $8(k-1)^2$. This proves the full range claimed at the outset. The construction does not assert an optimal constant or an efficient physical preparation procedure.

The [fixed-survivor study in PC-ESP-01-A178](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A178/paper.md) gives the second construction separately. Its bound at each fixed survivor count and the uniform quadratic estimate here serve different purposes.
