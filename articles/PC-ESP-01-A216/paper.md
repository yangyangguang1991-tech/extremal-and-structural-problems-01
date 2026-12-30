# Certificates for binomial moments, covering radii and residue restrictions

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A216

We give independently checkable certificates for a finite moment problem. They apply to arbitrary probability distributions, including those with unequal atom masses. The distinction matters when comparing the covering question posed by [Bazzi, Section 10](https://arxiv.org/pdf/1707.00552#page=19) with bounds for orthogonal arrays, such as those of [Boyvalenkov, Ozbudak and Stoyanova](https://arxiv.org/abs/2605.03589).

## Reduction to weights

A binary distribution on $n$ coordinates is $k$-wise uniform if its marginal on any set of at most $k$ coordinates is uniform. Write $G\subseteq\{0,\ldots,n\}$ for a nonempty set of allowed Hamming weights. We seek the greatest $k\le n$ consistent with $G$. For $X$ the weight and $j\le k$, uniformity implies $\mathbb E\binom Xj=2^{-j}\binom nj$ by counting sets of ones. Conversely, choose a weight and then a uniform word of that weight. These identities give probability $2^{-j}$ for every prescribed set of $j$ ones. Inclusion and exclusion give uniformity for assignments involving zeros as well. Since the binomial polynomials form a basis, the condition is exact matching of the binomial moments through degree $k$.

Put $B(f)=\sum_{x=0}^n\binom nx f(x)$. For distinct nodes $I\subseteq G$, $1\le r=|I|\le k+1$, write $P(x)=\prod_{s\in I}(x-s)$. Three tests suffice.

- For every $s\in I$, require $w_s=B(P(x)/(x-s))/(2^nP'(s))\ge0$. Cancel the factor as a polynomial before evaluating. Lagrange interpolation gives total mass one and matching through degree $r-1$.
- Require $B(x^jP)=0$ for $0\le j\le k-r$. Indeed, dividing a polynomial of degree at most $k$ by $P$ leaves a remainder covered by interpolation and a multiple covered by these equalities.
- If $k<n$, set $Q=x^{k+1-r}P$. Require $B(Q)\ne0$ and $B(Q)Q(y)\le0$ for each $y\in G$. A matching distribution through degree $k+1$ would give $B(Q)^2/2^n\le0$, a contradiction.

The node search need not be proved successful in general. Each reported optimum passes these tests from the final nodes alone. A failed search would leave the instance undecided.

## A finite covering test

Let $R(n,k)$ be the largest covering radius attained by such a distribution. The covering radius of a support is the largest distance of a word from its nearest support point. Flipping coordinates translates a farthest point to zero, so $R$ is the largest feasible lower endpoint $a$ for $G=[a,n]\cap\mathbb Z$. Define $S(n,k)$ analogously using $[a,n-a]$. For $k\ge1$ the mean excludes $a>n/2$, and $a=0$ is always feasible.

For each $1\le n\le64$ we test both intervals at every $1\le a\le\lfloor n/2\rfloor$. The $2048$ optima give $2080$ pairs of values for $1\le k\le n$. For odd $k=2d+1$ form two symmetric tridiagonal matrices indexed by $0,\ldots,d$, with zero diagonal and positive adjacent entries whose squares, for $1\le j\le d$, are respectively
$$
j(n+1-j),\qquad
j(n+2-j)\frac{(n+2-2j)^2}{(n+2-2j)^2-1}.
$$
Use the largest integer $a$ for which $(n-2a)I-J$ is positive semidefinite. Call the resulting integers $U$ for the first matrix and $L$ for the second. At even $k$ compute them using $n-1,k-1$. Leading minors of orders zero and one are $1$ and $n-2a$. Each next minor is $n-2a$ times the preceding one minus the appropriate adjacent square times the minor two steps back. Each proper leading minor must be positive, since a kernel vector of a singular leading block extended by zeros would be in the kernel of the full positive semidefinite matrix. The nonzero off-diagonal entries then force that vector to vanish from the end back. Conversely these strict signs and a nonnegative final minor suffice by elimination. This test uses only rational numbers.

Throughout this finite range $L\le R\le U\le L+1$. The bounds differ for $531$ pairs, with $R=L$ in $214$ and $R=U$ in $317$. At odd strength we obtain $S=R$. At even strength we obtain $R(n,k)=R(n-1,k-1)$ and $S(n,k)=R(n,k+1)$ for $k<n$, with $S(n,n)=0$. These observations concern the tested range.

For example, $n=9,k=5$ gives $U=2$ since the first matrix has largest eigenvalue $\sqrt{9+16}=5$. Yet
$$
Q=(x-2)(x-4)(x-5)(x-7)(x-8)
$$
is nonnegative at each integer from two through nine and $B(Q)=-1792$. Thus $R\le1$. The uniform distribution on odd words attains one, since fixing fewer than all bits leaves equally many even and odd completions. In the other direction $n=4,k=3$ gives $L=0$ and $U=1$, and the same construction attains one.

## Single residues and their complements

The following rows list maximum feasible strengths in order of residue $0,\ldots,m-1$. The third column requires weight in that residue and the fourth forbids it.
$$
\begin{array}{rr|l|l}
n&m&\text{Required}&\text{Forbidden}\\ \hline
30&3&11,9,9&17,15,15\\
60&3&19,17,17&31,31,31\\
90&3&27,25,25&47,47,47\\
120&3&35,34,34&61,62,62\\
120&4&23,21,21,21&119,119,119,119\\
120&5&15,13,13,13,13&83,83,84,84,83
\end{array}
$$

## Reproduction

The original JavaScript routine evaluates polynomials directly on the integer weight set. The instrumented version records each tuple of dimension, allowed set, optimum and proposed nodes. A separate Python verifier reads the $2090$ tuples, builds polynomial coefficients by multiplication, divides synthetically and integrates against exact integer moments. It checks nonnegative masses, normalization, all remaining moments, separation, the parameter ranges, both endpoint recurrences and the table. Reproducing the search is optional for checking a supplied certificate. These finite tests provide no asymptotic conclusion.
