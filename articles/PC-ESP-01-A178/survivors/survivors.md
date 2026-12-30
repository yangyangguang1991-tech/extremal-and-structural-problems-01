# Equal Dicke amplitudes at a prescribed survivor count

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-A178](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A178) · Question 036

## 1. Statement and choice of weights

**Theorem.** Let $k\ge2$ and $N\ge5k^3$ be integers. There exists a genuinely multipartite entangled permutation-symmetric pure state of $N$ qubits with equal positive amplitudes on $\lceil k/2\rceil$ distinct normalized Dicke vectors. It remains genuinely multipartite entangled on every set of $k$ survivors. Every marginal on $k-1$ survivors is fully separable. No symmetric pure state with these two marginal properties uses fewer Dicke weights in any common one-qubit basis. For two sites, genuine entanglement means ordinary bipartite entanglement.

Here is an explicit state. Let $\eta=0$ for odd $k$ and $\eta=1/2$ for even $k$. Form the set of distinct real numbers

$$
 E=\left\{\frac{1-\cos(2\pi(j+\eta)/k)}2:
                  j=0,\ldots,k-1\right\}.
$$

Take $w_x=\lfloor Nx+1/2\rfloor$ for $x\in E$, and put

$$
 |D_{N,w}\rangle=\binom Nw^{-1/2}\sum_{|z|=w}|z\rangle,\qquad
 |\Psi\rangle=\frac1{\sqrt{|E|}}\sum_{x\in E}|D_{N,w_x}\rangle .
$$

Each distinct node receives the same amplitude, including zero when $k$ is odd. Before rounding, the distinct interior nodes occur twice on the angular grid. Neither parity includes the node one.

In the terminology of [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3), this is strong resistance to $N-k$ losses. Local dimension two is minimal in this range since a one-dimensional local space cannot support entanglement.

The construction gives an explicit sufficient size for [the equal-amplitude approach](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A178/paper.md), with a different choice of nodes. It does not improve the order of the general sizes considered in [the quadratic construction](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A173/paper.md) and [the lattice formulation](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A194/paper.md). The proof requires no numerical search for a starting size.

## 2. Symmetric support and diagonal moments

A pure vector in the symmetric subspace that factors across a nontrivial cut must be a tensor power. Indeed, choose one qubit on either side. Their joint state is $\sigma\otimes\sigma$ by factorization and equality of the single-site states. The swap acts as the identity on symmetric support, so $\operatorname{tr}\sigma^2=1$. Every one-site state is pure, which gives the assertion. A marginal of a symmetric vector is supported on the corresponding symmetric subspace. Every positive-weight term of a pure ensemble of a state lies in its support, by projection onto the kernel. Here biseparable means a mixture of pure products across possibly different cuts. Consequently a biseparable state on symmetric support is a mixture of tensor powers. A state on this support that is not fully separable is genuinely multipartite entangled.

For an arbitrary symmetric pure state let $\lambda_w$ be its squared Dicke amplitudes. Write $(w)_a=w(w-1)\cdots(w-a+1)$, with the empty product one. On polynomials of degree at most $N$ define

$$
 L(x^a)=\sum_w\lambda_w\frac{(w)_a}{(N)_a}.
$$

This is the probability of ones at $a$ prescribed sites. The corresponding measurement is diagonal, so this probability never contains a cross term between distinct total weights. If a $j$-site marginal is fully separable, its decomposition into tensor powers shows that $L$ through degree $j$ is integration against a probability measure on $[0,1]$. The parameter is the one-site probability of one. This necessary condition has no spacing hypothesis.

If distinct occupied weights differ by more than $j$, the converse holds. A common discarded string cannot occur with two different occupied weights. The entries between two strings of the same retained weight $b$ all equal $L(x^b(1-x)^{j-b})$ by sampling without replacement. All entries between different retained weights vanish. Given a representing measure, integrate the projectors onto

$$
 \big(\sqrt{1-x}\,|0\rangle+e^{i\phi}\sqrt{x}\,|1\rangle\big)^{\otimes j}
$$

against this measure and an independent uniform phase. This reproduces all matrix entries. See also [Yu on separability of Dicke mixtures](https://doi.org/10.1103/PhysRevA.94.060101).

The measure exists exactly when $L(f)\ge0$ for every polynomial of degree at most $j$ nonnegative on $[0,1]$. In fact the convex hull of $(1,x,\ldots,x^j)$ is compact. Strict separation of an outside moment vector, followed by subtracting the separating constant using $L(1)=1$, produces a violating polynomial.

## 3. An obstruction from the number of weights

For a polynomial $g$ define the Bernstein operator by

$$
 (B_N g)(x)=\mathbb E\,g(J/N),\qquad J\sim{\rm Binomial}(N,x).
$$

On the space of polynomials of degree at most $j\le N$, the operator preserves degree and is invertible. Indeed $B_N$ maps $g_a(t)=(Nt)_a/(N)_a$ to $x^a$ by the factorial moment identity. In particular

$$
 L(B_N g)=\sum_w\lambda_w g(w/N).
$$

**Support bound.** Suppose $N>k\ge2$, the symmetric pure state has a fully separable $(k-1)$-site marginal and its $k$-site marginal is entangled. If $s$ weights occur, of which $e$ are endpoints $0,N$, then $2s-e\ge k$. In particular $s\ge\lceil k/2\rceil$. This holds in any common one-qubit basis without any assumption on the gaps or phases.

To prove it, at least one interior weight must occur. A superposition using only the two endpoints becomes a separable mixture after losing any site. Now take the polynomial

$$
 R(t)=t^{a}(1-t)^{b}
 \prod_{0<w<N,\ \lambda_w>0}(t-w/N)^2 ,
$$

where $a,b$ are the indicators that the weights $0,N$ occur. It is nonnegative, has degree $2s-e$, and vanishes at every occupied grid point. If $2s-e\le k-1$, then $L(B_N R)=0$. But $B_N R$ is strictly positive on $(0,1)$. In fact some grid point is not a zero, by the degree bound, and every binomial probability there is positive for an interior parameter. A representing measure through degree $k-1$ would have to be supported on the endpoints. For $k\ge3$ this contradicts

$$
 L(x(1-x))=\sum_w\lambda_w\frac{w(N-w)}{N(N-1)}>0.
$$

For $k=2$ an interior weight already forces degree at least two. This proves the support bound.

The same argument rules out a representing measure at degree $k$ whenever an interior weight occurs and $2s-e\le k$. In this application the polynomial $x(1-x)$ is available even at $k=2$. This distinction between the two degrees will give the entangled side of the construction.

## 4. Controlling the recovered moments

Work on real polynomials of degree at most $k$ with the uniform norm on $[0,1]$. We first show that

$$
 \|B_N-I\|\le \delta,\qquad \delta=2k^2/N.
$$

For $x=(1-\cos\theta)/2$ set $g(\theta)=f(x)$. This is a trigonometric polynomial of degree at most $k$. By the [classical Bernstein inequality](https://arxiv.org/abs/1903.10801) applied twice, $\|g''\|_\infty\le k^2\|f\|$. [Markov's inequality](https://publicatio.bibl.u-szeged.hu/22893/1/SATarXivupdate.pdf#page=2) on the rescaled interval gives $\|f'\|\le2k^2\|f\|$. Since $(x')^2=x(1-x)$ and $|x''|\le1/2$, the chain rule yields

$$
 \|x(1-x)f''(x)\|\le 2k^2\|f\|.
$$

Fix $0<x<1$. Put

$$
 H_x(t)=t\log(t/x)+(1-t)\log((1-t)/(1-x)).
$$

Its value and first derivative at $x$ are zero. Its second derivative is $1/(t(1-t))$. Comparing second derivatives in both directions, or integrating the bound twice from $x$, gives

$$
 |f(t)-f(x)-(t-x)f'(x)|\le 2k^2\|f\| H_x(t).
$$

Using $\log u\le u-1$ in each term gives $H_x(t)\le(t-x)^2/(x(1-x))$. Both bounds extend to the endpoints by continuity. Now $J/N$ has mean $x$ and variance $x(1-x)/N$. Taking expectations cancels the linear term and proves the norm estimate, since $B_N$ fixes endpoint values.

Let $A(f)$ be the unweighted average over the distinct nodes of $E$. Once the rounded weights are distinct, Section 3 gives $L(f)$ as the average of $(B_N^{-1}f)(w_x/N)$ over $x\in E$. The inverse differs from the identity in norm by at most $\delta/(1-\delta)$ by the geometric series. Rounding the argument of $f$ costs at most $k^2\|f\|/N$ by Markov's inequality. Thus

$$
 |L(f)-A(f)|\le\left(\frac{\delta}{1-\delta}+\frac{k^2}{N}\right)\|f\|
 \le\frac{7}{10k}\|f\|.
$$

Indeed $\delta\le 2/(5k)\le1/5$, giving $\delta/(1-\delta)\le1/(2k)$.

## 5. Spacing and the last separable marginal

Fold the angular grid into $[0,\pi]$. For even $k$ the representatives are the odd multiples of $\pi/k$ up to $\pi-\pi/k$. For odd $k$ they are the even multiples from zero to $\pi-\pi/k$. Thus each interior node is at distance at least $\sin^2(\pi/(2k))\ge1/k^2$ from both endpoints. For consecutive angles $\theta,\theta+2\pi/k$ the difference of the nodes is

$$
 \sin(\theta+\pi/k)\sin(\pi/k)\ge\sin^2(\pi/k)\ge4/k^2.
$$

The midpoint angle lies in $[\pi/k,\pi-\pi/k]$, and the last inequality uses concavity of sine on $[0,\pi/2]$. Rounding keeps all interior weights interior, while distinct weights differ by at least $4N/k^2-1>k$. In the one-node case only the interior assertion is needed. There are $s=\lceil k/2\rceil$ weights, with $e=0$ for even $k$ and $e=1$ for odd $k$.

Take $f$ of degree at most $k-1$, nonnegative on $[0,1]$ with $\|f\|=1$. The trigonometric polynomial $g$ in Section 4 has degree at most $k-1$. Its mean on any translated grid of $k$ equally spaced angles is independent of the translation. Indeed every nonconstant frequency present has zero sum by the geometric series. Choose a translation placing one sample at a maximum. The common mean $M$ is at least $1/k$ by nonnegativity.

For even $k$ the distinct-node mean $A(f)$ equals $M$. For odd $k$ the zero node occurs once and all other nodes twice, so

$$
 A(f)=\frac{kM+f(0)}{k+1}\ge\frac{k}{k+1}M.
$$

Since an odd $k$ here is at least three, both parities give $A(f)\ge3/(4k)$. Consequently Section 4 gives $L(f)\ge1/(20k)>0$. Homogeneity and Section 2 prove full separability on $k-1$ sites.

At degree $k$ we have $2s-e=k$ and at least one interior weight. Section 3 excludes full separability. Section 2 then proves genuine multipartite entanglement of the $k$-site marginal and of the full state, since a tensor power has only separable marginals. The support bound is attained. The sufficient size $5k^3$ is not claimed to be optimal.
