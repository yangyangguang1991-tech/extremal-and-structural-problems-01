# An asymptotic construction for a fixed number of surviving qubits

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A178

For every fixed $k\ge2$, all sufficiently large $N$ admit a symmetric pure qubit state strongly resistant to $N-k$ losses. An equal superposition of a fixed number of Dicke vectors suffices. For rational equally spaced nodes we also give a terminating integer procedure that certifies an onset separately for each $k$.

We use [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3). Strong resistance to $m$ losses requires genuine multipartite entanglement of the full pure state and every marginal after exactly $m$ losses, followed by full separability after any $m+1$ losses. Ordinary resistance requires only entanglement in the first family of marginals and the same separability condition.

## Entanglement on symmetric support

Every term of positive weight in a pure-state ensemble belongs to the support, as follows by taking the trace against the orthogonal projection onto its kernel. If a permutation-invariant pure vector is a product across a nontrivial cut, take one site on each side. The two-site marginal is $\sigma\otimes\sigma$ with $\sigma$ the common one-site marginal. The swap has expectation one by symmetry and also expectation $\operatorname{tr}(\sigma^2)$. Thus $\sigma$ is pure and the vector is a tensor power. Consequently any biseparable state supported on the symmetric subspace is a mixture of tensor powers. On this support, failure of full separability implies genuine multipartite entanglement.

## The moment functional

Put $r=\lfloor k/2\rfloor$. Choose distinct $p_1,\ldots,p_r$ in $(0,1)$ and let $E$ consist of these points, adjoining zero exactly when $k$ is odd. Set $w_p=\lfloor Np\rfloor$. Use normalized Dicke vectors and define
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
P(x)=x^{k-2r}\prod_{i=1}^r(x-p_i)^2 .
$$
Writing $z=w_p/N$, expansion of the two falling factorials gives, uniformly for $0\le z\le1$ and each fixed $a\ge2$,
$$
\frac{(w_p)_a}{(N)_a}=z^a-\frac{\binom a2}{N}z^{a-1}(1-z)+O_a(N^{-2}).
$$
The first two moments are exact at orders zero and one. At each interior node $P(z)=O(N^{-2})$ by the double zero and $P''(p_i)>0$. The endpoint, when present, contributes exactly zero. Thus
$$
L_N(P)=-\frac{1}{2N|E|}\sum_{i=1}^r p_i(1-p_i)P''(p_i)+O_{k,E}(N^{-2})<0
$$
eventually. The $k$-site marginal is genuinely multipartite entangled. The full pure state must be so as well, since a tensor power could not have an entangled marginal.

## A finite certificate for every fixed parameter

Set $b=r+1$, $p_i=i/b$ and $N=bt+e$ with $0\le e<b$. Taking $t\ge k+1$ ensures separation. On each residue class the weights $it+\lfloor ie/b\rfloor$ are affine. Put $U(f)=|E|(N)_k L_N(f)$. Its moments are integer polynomials in $t$ of degree at most $k$, since the summands are $(w_p)_a(N-a)_{k-a}$.

For each pair $(h,l)$ below form the matrix $(U(hx^{i+j}))_{0\le i,j<l}$.
$$
\begin{array}{c|cc}
k=2r&(x,r)&(1-x,r)\\
k=2r+1&(1,r+1)&(x(1-x),r)
\end{array}
$$
Positivity of all leading principal minors ensures strict positivity on nonzero nonnegative polynomials through degree $k-1$. To see sufficiency set $d=k-1$ and transform such a polynomial $f$ to $(1+u^2)^d f(u^2/(1+u^2))$. A nonnegative real polynomial on the line is a sum of squares of two real polynomials of degree at most $d$, by pairing conjugate factors and halving real-root multiplicities. Average the squares at $u$ and $-u$ to separate even and odd parts. Substitution $u^2=x/(1-x)$ and multiplication by $(1-x)^d$ gives sums of $h$ times squares of polynomials of degree below the corresponding $l$. This also proves eventual positive definiteness from the preceding compactness argument.

Check those minors and $-U(b^{2r}P)$. Each order-$j$ minor has degree at most $kj$ and the last polynomial degree at most $k$. For any such polynomial $g$ of degree at most $D$, compute forward differences from $D+1$ values starting at $t_0$. When the first value is positive and every subsequent difference at $t_0$ is nonnegative, the identity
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
These are sufficient bounds for the specified equally spaced construction. They are not minima. The argument fixes $k$ throughout and does not bound the onset uniformly in $k$. [Quinta and Andre](https://arxiv.org/pdf/2610.33160#page=7) discuss the dimension question with unrestricted local dimension.
