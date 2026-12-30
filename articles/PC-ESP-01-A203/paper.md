# Semidefinite bounds for Armstrong codes and local nonorthogonality systems

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A203

We bound the length of arrays whose rows carry local unit vectors in $\mathbb C^q$. Two rows agree at a position when their inner product there is nonzero. Suppose distinct rows agree at most $m$ times and every $m$-set is the entire agreement set of a pair. For $q\ge2$ and $N>m\ge3$ write $g(q,m)$ for the maximum length $N$. Lower local dimensions can be embedded by padding with zeros. Keeping just one witnessing pair per required set makes it enough to consider finite arrays.

An Armstrong code of order $m+1$ has $N$ columns with at most $q$ symbols in each. Distinct rows agree in at most $m$ positions. Every $m$-set of columns occurs as the entire agreement set of a pair. Let $f(q,m+1)$ denote the largest length. Each column may be relabeled independently. We use the notation of [Chee, Zhang and Zhang](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf).

The classical case uses an orthonormal alphabet. Our joint estimate, uniform as both parameters grow, is
$$
\frac{f(q,m+1)}{mq}\le\frac{g(q,m)}{mq}
\le \frac14+O\left(\frac1{\log q}+m^{-2/3}\right).
$$
For fixed $m$ we obtain the following upper bounds on the limsup of length divided by $q$, rounded upwards in decimal entries. The classical column incorporates the integer refinement proved below.
$$
\begin{array}{c|rr}
m&\text{classical}&\text{local vectors}\\
3&3&3\\
4&3.83828505&3.89041872\\
5&4&4\\
6&4.70818760&4.81752817\\
7&4.28790976&4.28790976\\
8&5.10714757&5.10714757
\end{array}
$$
The estimates use different degrees. Their variation says nothing about monotonicity of the actual extremal lengths.

## The positive semidefinite kernel

Let $R$ be the number of rows. Since every row pair witnesses at most one set,
$$
R(R-1)\ge2\binom Nm .
$$
Put $\theta=1/q$ and $w=\theta(1-\theta)$. For rows $b,c$ define $x_i=|\langle u_{bi},u_{ci}\rangle|^2$ and $y_i=x_i-\theta$. As a matrix in $b,c$, each $y_i$ is a Hilbert-Schmidt Gram matrix of centered projectors $u_{bi}u_{bi}^*-\theta I$. Products entry by entry preserve positive semidefiniteness by taking tensor products of Gram vectors. Thus all elementary symmetric expressions $e_j(y)$ give positive semidefinite kernels, including the all-ones matrix for $j=0$.

On Boolean inputs set $t=\sum_i x_i$. Then
$$
E_j(t)=e_j(y)=\sum_{\ell=0}^j\binom t\ell\binom{N-t}{j-\ell}
(1-\theta)^\ell(-\theta)^{j-\ell}.
$$
These Krawtchouk polynomials use agreement count as the variable. For independent Bernoulli inputs of mean $\theta$, independence and centering kill every product of distinct square-free monomials in the inner product. Hence
$$
\mathbf E[E_j(t)E_k(t)]=\mathbf1_{j=k} h_j,\qquad h_j=\binom Nj w^j .
$$
If $F=\sum_j a_j E_j$ has $a_0>0$, $a_j\ge0$ otherwise, and $F(t)\le0$ on $0,\ldots,m$, then
$$
R\le F(N)/a_0.
$$
For general local vectors use the multiaffine kernel $\sum_j a_j e_j(y)$. Its value equals the expectation of $F$ of a sum of independent Bernoulli variables with respective means $x_i$, by separate affinity. Off the diagonal at most $m$ of these means are nonzero, so the kernel is nonpositive there. Its diagonal is $F(N)$. The sum of entries lies between $a_0R^2$ and $RF(N)$. Evaluating $F$ directly on a fractional sum of overlaps would not justify this step.

On Boolean inputs the identity $y_i^2=w+(1-2\theta)y_i$ has nonnegative coefficients. Products of polynomials with nonnegative expansions in the $E_j$ thus have nonnegative expansions as functions on the Boolean cube. Expand, reduce powers and group the resulting square-free monomials by symmetry. The multiaffine extension is applied after this reduction.

## Shortening and the first degree

Fix $0\le a<m$ and put $n=N-a$, $M=m-a$. For a feasible polynomial $G$ on length $n$ and agreement cap $M$, with constant expansion coefficient $b_0$, take
$$
F(t)=\binom ta G(t-a).
$$
On the cube this sums over all $a$-sets $A$ the product of $\prod_{i\in A} x_i$ and $G$ on the complementary coordinates. The factors involve disjoint variables and $x_i=\theta+y_i$, so all expansion coefficients are nonnegative and the constant is $\binom Na q^{-a} b_0$. The required sign holds also at $t<a$ because the binomial vanishes. This gives
$$
R\le q^a G(n)/b_0 .
$$
Taking $G(z)=z-M$ when $n>qM$ gives
$$
R\le q^{a+1}\frac{N-m}{N-a-q(m-a)} .
$$
At $m=3$, $a=0$ and $N>3q$, the coverage count yields
$$
N-3q\le q(N-3)/R<\frac{\sqrt3 q(N-3)}{\sqrt{N(N-1)(N-2)}}<\sqrt q .
$$
Thus $g(q,3)<3q+\sqrt q$. In general if $N\ge mq$ then $R\ge\sqrt2(N/m)^{m/2}\ge\sqrt2 q^{m/2}$ by the product formula for $\binom Nm$. This and $N\le mq+qN/R$ imply bounded length for fixed parameters and $N=O_m(q)$ for fixed $m$.

Along any subsequence with $N/q\to\alpha>0$ the lower estimate is $R\ge(\sqrt{2/m!}+o(1))\alpha^{m/2}q^{m/2}$. If $a+1<m/2$, comparison forces $\alpha\le M$. Take $a=1$ at $m=5$. If $m=2a+2$ and $\alpha>M$, comparison gives
$$
\alpha^a(\alpha-M)\le\sqrt{m!/2}.
$$
The upper roots at $a=1,2$ give the local vector bounds at $m=4,6$.

## A classical refinement

Only in the classical setting can we group rows by the same tuple on fixed columns. There are at most $q^a$ classes. Within each class the shortened code has agreement cap $M$. Each of the $\binom nM$ agreement sets containing the chosen columns needs a distinct within-class pair. If $B$ bounds every class size then $\binom nM\le q^a\binom{\lfloor B\rfloor}2$. Using $B=q(N-m)/(N-a-qM)$ when the denominator is positive and $m=2a+2$, we get
$$
\alpha^a(\alpha-M)^2\le M!/2\qquad(\alpha>M).
$$
This already gives the classical upper roots of $\alpha(\alpha-3)^2=3$ and $\alpha^2(\alpha-4)^2=12$. Rounding the class sizes within columns gives a further improvement, as follows.

Fix $0\le a<m<N$ columns, and put $n=N-a$, $M=m-a$. Split the rows into at most $q^a$ classes according to their entries there. Every agreement set containing the fixed columns needs a distinct within-class pair. If $B$ is the largest class size, then $q^a\binom B2\ge\binom nM$. Thus
$$
B\ge B_0=\left\lceil\frac{1+\sqrt{1+8\binom nM/q^a}}2\right\rceil .
$$
Inside this class each remaining column contributes at least $L(B)$ equal pairs, attained by balancing its symbol counts. Transferring a row from a class of size $u$ to one of size $v\le u-2$ decreases the count by $u-v-1$. With $b=B/q$ and $t=\lfloor b\rfloor$ this gives
$$
L(B)=(q-B+qt)\binom t2+(B-qt)\binom{t+1}{2}
=\frac q2 t(2b-t-1).
$$
Each pair agrees at most $M$ more times, so $n L(B)\le M\binom B2$.

The pair density is nondecreasing on integers $B\ge2$. Indeed $L(B+1)-L(B)=t$, and cross multiplication gives
$$
B(B-1)t-2B L(B)=Bt\big(q(t+1)-B-1\big)\ge0 .
$$
Define $\chi_q(b)=t(2b-t-1)/(b(b-1/q))$ on the indicated grid. Since $L(B)/\binom B2=\chi_q(b)/q$, every choice of $a$ gives the necessary condition
$$
\frac nq\chi_q(B_0/q)\le M .
$$
This also covers $B_0\le q$, where the estimate is vacuous.

### Fixed even agreement counts

Let $m=2a+2$ and $M=a+2$ with $a\ge1$ fixed. First, $N/q$ stays bounded. Otherwise take a subsequence tending to infinity. The displayed formula for $B_0$ gives $B_0/q\to\infty$, hence $\chi_q(B_0/q)\to1$, a contradiction. On a subsequence with $N/q\to\alpha>0$ we have
$$
B_0/q\to b_*=\sqrt{2\alpha^M/M!},\qquad
\alpha\chi(b_*)\le M,\qquad
\chi(b)=\frac{\lfloor b\rfloor(2b-\lfloor b\rfloor-1)}{b^2}.
$$
The limiting function is continuous at positive integers and has derivative $2t(t+1-b)/b^3$ on $(t,t+1)$. Thus the left side is strictly increasing once $b_*>1$ and tends to infinity. Its unique equality root bounds every subsequential limit. The integer correction is explicit. Writing $\eta=b-\lfloor b\rfloor$ gives $\chi(b)=1-1/b+\eta(1-\eta)/b^2$.

### Exact brackets

For the two smaller even cases the equality roots lie in the following open intervals.
$$
\begin{array}{ccc|c|cc}
m&a&M&\lfloor b_*\rfloor&\text{left}&\text{right}\\
4&1&3&4&3.83828504&3.83828505\\
6&2&4&6&4.70818759&4.70818760
\end{array}
$$
At either endpoint use the rational $z=2\alpha^M/M!$. Verify $t^2\le z<(t+1)^2$ and determine the sign of
$$
4\alpha^2 t^2 z-(Mz+\alpha t(t+1))^2 .
$$
It is the sign of $\alpha\chi(\sqrt z)-M$ since both sides of the unsquared comparison are positive. It is negative on the left and positive on the right in each row. Run **python shortened-plotkin.py** to check these signs exactly and to test the discrete increment formula on 100,000 integer pairs. The formula for all parameters follows from the algebra above. The brackets locate the upper-bound constants and do not give corresponding lower bounds on the code lengths.

The argument is shared with [companion note PC-ESP-01-A204](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A204/paper.md). For general local vectors the nonorthogonality relation can fail transitivity.

## Cubics on integer points

For fixed $F$ nonpositive on the integers $0,\ldots,m$, let $\Phi_N(z)$ and $\Phi(z)$ be the means of $F(t)$ for $t$ distributed respectively as $\operatorname{Bin}(N,z/N)$ and $\operatorname{Pois}(z)$. In the falling factorial basis their coefficients converge by the factorial moment formulas. The expectation of $E_j(t)$ is $\binom Nj(z/N-\theta)^j$, giving
$$
a_j=\frac{N^j\Phi_N^{(j)}(N/q)}{j!\binom Nj}.
$$
If $\deg F<m/2$ and all derivatives of $\Phi$ from order zero through the degree are positive at $\alpha$, the bound gives $R=O_m(q^{\deg F})$ since the constant coefficient tends to a positive number. This contradicts coverage.

At $m=7$ use $(t-7)(t-2)(t-3)$, with $\Phi(z)=z^3-9z^2+30z-42$. At $m=8$ use $(t-8)(t-3)(t-4)$, with $\Phi(z)=z^3-12z^2+54z-96$. Each adjacent pair of roots ensures the required integer signs. Both first derivatives are strictly positive on the real line and second derivatives are positive above three and four respectively. Each unique real root lies above its corresponding threshold. It bounds $\alpha$ from above.

## A spectral bound of arbitrary order

Use length $n=N-a$, cap $M=m-a$ and the corresponding $E_j,h_j$. Put $H_j=E_j/\sqrt{h_j}$. For $s\ge0$ with $2s+1\le n$, form a symmetric tridiagonal matrix $J_s$ indexed from zero to $s$ with diagonal $d_j$ and neighboring entries $c_j$ given by
$$
d_j=n\theta+j(1-2\theta),\qquad c_j=\sqrt{(j+1)(n-j)w}.
$$
Use the same formula for $c_s$ outside the block. Write $\lambda$ for the top eigenvalue and $v$ for its positive unit eigenvector. Positivity and simplicity follow from irreducibility and nonnegativity when $s>0$. At $s=0$ take $v_0=1$. Let $P=\sum_{j=0}^s v_j H_j$.

Multiplying by $t=n\theta+E_1$, separate terms where the new index is already present and reduce its square. Counting insertions and deletions yields
$$
tE_j=(j+1)E_{j+1}+d_jE_j+(n-j+1)wE_{j-1},\qquad E_{-1}=0 .
$$
After normalization this reads
$$
(t-M)P=(\lambda-M)P+c_s v_s H_{s+1}.
$$
For $\lambda>M$ the polynomial $G=(t-M)P^2$ therefore has nonnegative expansion, and orthogonality gives constant coefficient $\lambda-M$ since $P$ has squared norm one. The required integer signs are immediate. Shortening and Cauchy-Schwarz give
$$
R\le q^a\frac{(N-m)P(n)^2}{\lambda-M}
\le q^a\frac{N-m}{\lambda-M}\sum_{j=0}^s\binom nj(q-1)^j ,
$$
where $H_j(n)^2=\binom nj(q-1)^j$. For $s=0$ this recovers the first-degree bound.

When $m,a,s$ are fixed and $N/q\to\alpha>0$, the limiting diagonal is $\alpha+j$ and the neighboring entries are $\sqrt{(j+1)\alpha}$. Write $\Lambda_s(\alpha)$ and $v^*$ for the limiting top eigenvalue and positive unit vector. Simplicity gives convergence. If $a+2s+1<m/2$, coverage forces $\Lambda_s(\alpha)\le M$. Indeed a strict excess would give too small a power of $q$ above. The limiting eigenvalue increases strictly with $\alpha$ by testing the positive vector at the smaller parameter in the larger matrix. At $s=1$ this gives
$$
\alpha+1/2+\sqrt{\alpha+1/4}\le M,\qquad\alpha\le M-\sqrt M .
$$
If $a+2s+1=m/2$ and $\Lambda_s(\alpha)>M$, the largest degree term gives $P(n)^2\sim(v_s^*)^2\alpha^s q^{2s}/s!$. Comparing the first spectral estimate with coverage yields
$$
(\Lambda_s(\alpha)-M)\alpha^{a+s}\le\sqrt{m!/2}\,(v_s^*)^2/s! .
$$

## Joint growth of both parameters

The first-degree estimate and coverage imply $N\le2mq$ for sufficiently large parameters. It remains to consider $N\ge mq/4$. Use natural logarithms and choose $a=0$,
$$
s=\left\lfloor m/4-10m/\log q-2\right\rfloor .
$$
Eventually $m/8\le s\le m/4$ and $2s+1\le N$. If $\lambda>m+1$, the spectral estimate and $\binom Nj\le(eN/j)^j$ imply
$$
R\le N(s+1)(eNq/s)^s\le2mq(s+1)(16eq^2)^s .
$$
Here $(eNq/j)^j$ increases up to $s$ by differentiation. Thus
$$
\log R\le\tfrac m2\log q-20m-3\log q
+\tfrac m4\log(16e)+\log(2m(s+1)).
$$
Coverage gives $\log R\ge\tfrac m2\log q-\tfrac m2\log4$, a contradiction for large $m,q$ irrespective of their relative rates. Hence $\lambda\le m+1$.

Put $x=N/q$ and $L=\lceil m^{1/3}\rceil$. On the last $L$ coordinates use the test vector with entries $\sin(k\pi/(L+1))$ in order for $1\le k\le L$, zero elsewhere. The diagonal there is at least $x+s-L-O(m/q)$. The off-diagonal entries are at least
$$
\sqrt{(s-L)x(1-s/N)(1-1/q)}\ge\sqrt{sx}-O(L+m/q).
$$
This uses $s,x$ comparable to $m$ and $s/N=O(1/q)$. The sine vector is an eigenvector of the path adjacency matrix with eigenvalue $2\cos(\pi/(L+1))$. Its positive entries allow termwise lower comparison in the Rayleigh quotient. We obtain
$$
\lambda\ge(\sqrt x+\sqrt s)^2-O(L+m/q+m/L^2)
=(\sqrt x+\sqrt s)^2-O(m^{1/3}+m/q).
$$
Combining with $\lambda\le m+1$ gives
$$
\sqrt{x/m}\le1-\sqrt{s/m}+O(m^{-2/3}+1/q)
\le\tfrac12+O(1/\log q+m^{-2/3}).
$$
Squaring proves the joint estimate. Taking $q$ to infinity first at each sufficiently large fixed $m$ also yields $\limsup_q g(q,m)/q\le m/4+O(m^{1/3})$. No matching lower bound is asserted.

## Application to particle loss

For $m\ge3$ and pure states on $N\ge2m+4$ sites with ordinary resistance, the following reduction gives $N\le g(q,m)$. We include the details from [companion note PC-ESP-01-A197](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A197/paper.md). The symbol $s$ is reset in this argument.

Let $1\le m$, $N\ge 2m+4$ and assume the local dimensions are at most $q$. Ordinary resistance requires entanglement after every loss of $m$ sites and full separability after every loss of $m+1$ sites. Strong resistance retains full separability after $m+1$ losses and requires genuine multipartite entanglement initially and after any $m$ losses. This excludes convex mixtures of pure states that are product across bipartitions, even when the cut varies among terms. We follow [Zhang and coauthors, Definition 2](https://arxiv.org/pdf/2505.06567#page=3).

A row is a tensor product of local unit vectors. Call a site an agreement of two rows when their local inner product is nonzero. This convention permits arbitrary rays. In a fixed orthonormal alphabet it reduces to equality of symbols.

**Claim.** Ordinary resistance of a pure state is equivalent to a normalized sum of rows with nonzero coefficients in which each pair has at most $m$ agreements and every $m$-set occurs as an agreement set. When $N>3m$ these same conditions imply strong resistance.

### Recovering the rows

Put $s=m+1$ and write $P(C)=\operatorname{tr}(\rho_C^2)$. Every marginal of size at most $N-s$ is fully separable. In a finite product decomposition on $B$ with positive probabilities $p_j$ and local factors $u_{ij}$ we have, for $C\subseteq B$,
$$
P(C)=\sum_{j,k}p_jp_k\prod_{i\in C}|\langle u_{ij},u_{ik}\rangle|^2.
$$
Deleting sites cannot decrease this expression. Complementary purities agree by purity of the full state. Disjoint $s$-sets thus have equal purity, since each lies in the complement of the other. Two $s$-sets differing by one exchange admit a common disjoint $s$-set. Exchanges connect all $s$-sets. By inclusion, purity is constant on all sizes from $s$ to $N-s$.

Take $|B|=s+1$. Merge identical rays in a product decomposition of $\rho_B$. Distinct rows must be orthogonal at two or more sites. Indeed, deleting a unique orthogonal site would increase that pair's contribution strictly. If no site were orthogonal, deleting a site with overlap of modulus less than one would do the same. All terms are monotone. Consequently the listed product vectors $b_j$ are orthonormal. Their span contains no further product rays. In a superposition each one-site marginal is a mixture with weights equal to squared coefficient moduli, because deletion of that site leaves orthogonal rows. Two nonzero coefficients force some such marginal to be mixed.

Use the Schmidt expansion $\sum_j\sqrt{p_j}\,b_j\otimes a_j$. Contracting with the $b_j$ gives orthonormal partners even for repeated eigenvalues. For $i\notin B$, the marginal on $B\cup\{i\}$ is fully separable since $s+2\le N-s$. Every positive term of a product decomposition restricts on $B$ to a ray in the support of $\rho_B$, as follows by testing vectors in its kernel. Only the $b_j$ qualify. The enlarged marginal is therefore block diagonal with blocks $p_j\rho_{j,i}$, where $\rho_{j,i}$ is the one-site reduction of $a_j$. Constant purity gives
$$
\sum_j p_j^2\operatorname{tr}(\rho_{j,i}^2)=\sum_jp_j^2.
$$
Every $\rho_{j,i}$ is pure. Factoring off one site at a time makes each $a_j$ a product.

On the complementary side the same deletion test now gives two orthogonal sites for every pair. Exchange one site across the cut. At least one orthogonal site per pair remains on each side, so the new marginals are still the row mixtures. Both sides have size at least $s+1$. Equality on deletion again gives two orthogonal sites on each side. Iteration reaches every $(s+1)$-set. A pair with $s$ agreements would violate the conclusion on a set containing those sites.

### Detecting entanglement

Loss of $s$ sites kills every off-diagonal term. On losing an $m$-set $M$, a pair survives precisely when its agreement set equals $M$. If there is no such pair, the marginal is fully separable. Otherwise the surviving rows of this pair are orthogonal at every retained site and their matrix element is nonzero. All restricted rows remain pairwise orthogonal on at least $N-2m$ sites. As above, their span contains only the listed product rays, so a fully separable mixture cannot have that matrix element.

For $N>3m$, the larger side of every cut after loss has more than $m$ sites. All row restrictions on that side are orthonormal. A pure vector in the support that is product across the cut cannot have both witness coefficients nonzero. Projection on those two larger-side rows would produce collinear nonzero vectors on the smaller side, whereas the two restrictions there are orthogonal. Every positive term of a biseparable mixture lies in the support, so such a mixture would give zero in the witness position. For the full pure state choose an agreement set avoiding a specified smaller-side site and use the same projections. This proves the claim.

## Checks and earlier work

Run **python plotkin-kernel.py** for exact signs at the endpoints of brackets of width $10^{-8}$ around the four nonintegral local-vector bounds, the two Poisson transforms by finite differences and 13,040 exact tests of the recurrence. Run **python shortened-plotkin.py** for the two refined classical bounds. All inequalities in growing parameters are derived analytically.

For the classical linear programming approach see [Alexandrova, Boyvalenkov and Sali, Theorem 13 and Proposition 14](https://www.researchgate.net/publication/350091029_New_lower_and_upper_bounds_on_Armstrong_codes) and the [conference record](https://doi.org/10.1109/ACCT51235.2020.9383381). Their stated leading coefficient for fixed $m>4$ is $(m-2+\sqrt{m^2+4})/2$ in the present notation, and their bound at $m=4$ is below $3.91$. The orthogonal-polynomial method is part of the Delsarte framework. See [Barg and Nogin](https://arxiv.org/abs/0809.0091) for the spectral approach. The multiaffine argument here explains why the integer sign test remains valid for fractional local overlaps.
