# Stability of the GAP law under approximate product tests

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A111

We estimate how closely a family of sphere laws must approach the Gaussian adjusted projected law when the joint barycenter, a commuting block symmetry and product-basis heredity are all approximate. We obtain a bound for a specified tensor power with a maximally mixed auxiliary system, prove that its square-root dependence on trace error is necessary for these local tests, and give a budget allocation for sequential single-qubit tests.

## Relation to the literature

[Goldstein, Lebowitz, Tumulka and Zanghi, Section 6.2](https://arxiv.org/pdf/quant-ph/0309021#page=25) ask about uniqueness for a covariant hereditary rule with prescribed barycenter. The [F20 catalogue](https://openquantumproblems.com/p/F20) lists the proof claimed by [Wang, Gu and Qiu](https://arxiv.org/abs/2612.22372), which uses product measurements and no continuity of the unknown rule. [Theorems 1 and 2 of Nistal](https://aixiv.online/abs/2612.04111) give the visible-ratio criterion and the spectral-sector mixture classification, including an update for the weights. We treat these as prior results. The two withdrawn discussions [47](https://github.com/jpbruneton/open_quantum_problems/issues/47) and [55](https://github.com/jpbruneton/open_quantum_problems/issues/55) are not used as proofs.

For approximate tests on tensor powers we adapt the block averaging, Gaussian approximation and empirical Hellinger estimate of [Wang, Gu and Qiu, Theorem S1 and Eq. (S64)](https://arxiv.org/pdf/2612.22372#page=17). Their sum uses the probability masses of distinct eigenspaces. Here the sum uses individual basis probabilities and the auxiliary system controls the smallest block dimension. The binomial shift estimate, the choice of qubit odds proportional to the target probabilities and the telescoping of one-qubit errors follow [Nistal, Lemma 4](https://aixiv.online/pdf/2612.04111#page=5) and [Proposition 8 and the paragraph following it](https://aixiv.online/pdf/2612.04111#page=10). We track simultaneous trace, symmetry and measurement errors in the sphere metric, allow a spectral tail and show that square-root dependence on trace error is necessary for these tests. A fixed basis alone imposes little restriction if covariance allows arbitrary bath rotations.

## Sphere laws

Work on separable complex Hilbert spaces. For a positive trace-class operator $T$ take a centered circular complex Gaussian $g_T$ of covariance $T$, using independent standard complex coordinates multiplied by the square roots of its eigenvalues. The series converges in mean square since the eigenvalues sum to $\operatorname{tr}T$. For bounded Borel $f$ on the unit sphere set
$$
 \Phi_f(x)=\|x\|^2 f(x/\|x\|)\quad(x\ne0),\qquad
 \Phi_f(0)=0,\qquad \mathcal A(T)(f)=\mathbb E\Phi_f(g_T).
$$
This has mass $\operatorname{tr}T$ and unnormalized barycenter $T$. For trace one it is the Gaussian adjusted projected law $\operatorname{GAP}(T)$. See [Tumulka](https://arxiv.org/abs/2004.14226) for the infinite-dimensional formulation. For a bounded linear contraction $C$ the adjusting weight cancels normalization, giving
$$
 \int \Phi_f(C\psi)\,d\mathcal A(T)(\psi)=\mathcal A(CTC^*)(f).
$$
Consequently the GAP rule on a product density passes every orthonormal bath measurement after averaging over the outcomes.

## A transport bound

Write $\mathcal P(X)(f)=\int\Phi_f(X)$ for a vector field with integrated squared norm one, on any common measure space. Use Hilbert distance on the sphere, including phase. For $X=au,Y=bv$ with nonnegative lengths and unit directions, use arbitrary directions at zero. Coupling the mass $\min(a^2,b^2)$ directly and the remainder at cost at most the diameter two gives
$$
 \begin{aligned}
 W_1(\mathcal P(X),\mathcal P(Y))
 &\le\int\min(a^2,b^2)\|u-v\|+\int|a^2-b^2|\\
 &\le\left(\int ab\|u-v\|^2\right)^{1/2}
 +2\left(\int (a-b)^2\right)^{1/2}\\
 &\le\sqrt5\,\|X-Y\|_{L^2}.
 \end{aligned}
$$
The middle step uses Cauchy-Schwarz and $\int ab\le1$. The last uses $\|X-Y\|^2=(a-b)^2+ab\|u-v\|^2$. For a fixed measurement the output kernel is therefore $\sqrt5$-Lipschitz in $W_1$ by the isometry of the vector of contractions, first for two joint vectors and then by coupling input laws.

## A test at one tensor power

Fix an assigned sphere law $\mu_\rho$ at a system density $\rho$ with spectral probabilities $\lambda_i$ including multiplicities and a chosen basis for the kernel. Take $n\ge2,m\ge1$, let $\tau=\rho^{\otimes n}\otimes I_m/m$ and let $\nu$ be its assigned law. Keep the first copy as system. Group joint eigenwords by their full counts $\alpha_i$ in the $n$ copies, incorporating all auxiliary labels. Each block has dimension
$$
 D_\alpha=m n!/\prod_i\alpha_i!\ge m.
$$
The joint density is scalar on each block. Assume the following.

- The joint barycenter $R(\nu)=\int|\psi\rangle\langle\psi|\,d\nu$ satisfies $\|R(\nu)-\tau\|_1\le\delta$ in trace norm without a factor of one half.
- For every direct sum $U$ of unitaries acting separately on the blocks, $W_1(U_*\nu,\nu)\le\varepsilon$. It suffices to test finitely many nonidentity blocks at a time by strong approximation.
- Measure each remaining copy and the auxiliary space in the discrete Fourier basis of its eigenbasis. Sample a component by squared norm and return its normalized vector. The result averaged over outcomes is within $\eta$ of $\mu_\rho$ in $W_1$. In infinite dimension take the Fourier basis on the first $L$ vectors of each remaining copy, retaining the original basis outside. Require the same bound along a sequence $L\to\infty$.

Then with $A_n=\sum_i\min(2\lambda_i,(1-\lambda_i)/n)$,
$$
 W_1(\mu_\rho,\operatorname{GAP}(\rho))
 \le \eta+\sqrt5\,\varepsilon+
 \sqrt5\left(m^{-1/2}+\sqrt{\delta+A_n}\right).
$$
At rank $d$ we have $A_n\le(d-1)/n$, and for general $\rho$ dominated convergence gives $A_n\to0$. Thus along any sequence of such tests with $n,m\to\infty$ and uniform errors the bound reduces to $\eta+\sqrt5\,\varepsilon+\sqrt{5\delta}$. If symmetry and heredity use total variation errors instead, their combined contribution is at most $2(\varepsilon_{\rm TV}+\eta_{\rm TV})$ by contractivity of Markov kernels and the sphere diameter. Here total variation is the supremum over events.

## Fourier averaging

Average $\nu$ over independent Haar unitaries in the blocks. The new law is within $\varepsilon$ in transport by convexity and has barycenter still within $\delta$ of $\tau$. Each vector action is a limit of finite-block actions, so the averaging is measurable for countably many blocks. Conditional on the original sample the new block directions are independent uniform directions with unchanged squared masses $W_\alpha$.

In finite dimension all bath overlaps have common magnitude, and coordinate phase changes preserve the averaged law. The measured law is therefore $\mathcal P(X)$ for
$$
 X_i=\sum_{w_1=i,l}\Psi_{w,l},
$$
where $\Psi$ is the rotated vector, $w$ the eigenword and $l$ the auxiliary label. Indeed every outcome gives the same law after rescaling by the square root of the bath dimension, with the squared rescaling canceled by summation over outcomes.

In infinite dimension restrict the environment letters of the sum to the first $L$ choices. The resulting $X^{(L)}$ converges in mean square since distinct coefficients have zero cross moments by phase invariance and the total expected squared norm is one. The all-prefix outcomes give exactly the adjusted subprobability law of $X^{(L)}$. The remaining outcomes have total mass tending to zero. To use the transport bound compare $X^{(L)}$ plus these tail fields on extra copies of the measure space with $X$ plus zero on the extra copies. This proves convergence of the measured laws. In either case
$$
 W_1(\mu_\rho,\mathcal P(X))\le\eta+\sqrt5\,\varepsilon .
$$

## Replacing the directions

Use independent standard Gaussian vectors $g_\alpha$ for the uniform directions $g_\alpha/\|g_\alpha\|$. Replace these directions by $g_\alpha/\sqrt{D_\alpha}$, keeping the lengths $\sqrt{W_\alpha}$. Apply the same coordinate sums to obtain $Y$. The normalized squared length of a standard complex Gaussian in dimension $D$ has mean one and variance $1/D$. The squared radial error is bounded in expectation by that variance. The summation map in a block has squared Hilbert-Schmidt norm $D_\alpha$ since every column has just one unit entry. By isotropy, passing the block error through this map preserves its mean squared norm. Different block errors are centered and conditionally independent. Hence
$$
 \mathbb E(\|X-Y\|^2\mid W)\le\sum_\alpha W_\alpha/D_\alpha\le1/m .
$$
The coordinate sums for different first letters involve disjoint Gaussian coordinates. Their conditional variances are $b_i=\sum_\alpha W_\alpha\alpha_i/n$ since a fraction $\alpha_i/n$ of each block starts with $i$. They sum to one.

Let $H^2(x,y)=\sum_i(\sqrt{x_i}-\sqrt{y_i})^2$ on probability vectors. Coupling diagonal Gaussians by common standardized coordinates gives mean squared error $\mathbb E H^2(b,\lambda)$. Write $\pi_\alpha$ for the count probabilities of $n$ independent letters of law $\lambda$. The block projections contract trace norm, so $\sum_\alpha|\mathbb E W_\alpha-\pi_\alpha|\le\delta$. The function $H^2$ lies between zero and two and is convex in its first argument. Thus
$$
 \mathbb E H^2(b,\lambda)\le
 \sum_\alpha\pi_\alpha H^2(\alpha/n,\lambda)+\delta\le A_n+\delta .
$$
For the last inequality use $(\sqrt Z-\sqrt{\lambda_i})^2\le\min(Z+\lambda_i,(Z-\lambda_i)^2/\lambda_i)$ for $Z=\alpha_i/n$ and positive $\lambda_i$ and take the binomial expectation. Zero eigenvalues contribute zero under $\pi$. Combining both couplings with the transport bound proves the estimate.

## Why a trace error can cost its square root

Take a pure qubit target $|0\rangle$ and $0<s\le1/2$. At the joint input assign a law supported on the two constant-word blocks with fixed masses $1-s,s$ on words consisting entirely of zeros or ones, and independent uniform directions on their $m$ auxiliary coordinates. It has exact block symmetry and barycenter error $2s$. Take the target law to be the actual product Fourier output, giving zero heredity error at this test. The Gaussian replacement above puts that law within $\sqrt{5/m}$ of $\operatorname{GAP}(\operatorname{diag}(1-s,s))$. For the unit Lipschitz function $|\psi_2|$ this last law has expectation
$$
 \mathbb E\left[\sqrt{(1-s)|g_1|^2+s|g_2|^2}\,\sqrt s\,|g_2|\right]
 \ge (\pi/4)\sqrt{s(1-s)}.
$$
Use $\mathbb E|g_i|=\sqrt\pi/2$ and independence. The pure target GAP expectation is zero. Sending $m$ to infinity and then $s$ to zero excludes a uniform smaller order than $\sqrt\delta$ under the stated local assumptions. This example imposes no further tests on the joint law.

## Sequential qubits

Fix a finite set $J$ of positive eigenvalue indices and a number $c>0$. For each $i\in J$ append $n_i\ge0$ qubits with eigenvalues $1-p_i,p_i$ in the Hadamard basis, $p_i=\lambda_i/(\lambda_i+c)$. Add $s$ maximally mixed qubits, using the Hadamard basis as their eigenbasis. At each prefix require only that measuring the last qubit in the computational basis returns the preceding assigned law within $\eta$ in $W_1$. At the final joint state assume barycenter error $\delta$ and block symmetry error $\varepsilon$ as before for the blocks below. Put $L=s+\sum_i n_i$ and
$$
 B=2\sum_{i\in J}\min\left(2\lambda_i,\frac{(\lambda_i+c)^2}{c(n_i+1)}\right)
 +4\sum_{i\notin J}\lambda_i .
$$
Then
$$
 W_1(\mu_\rho,\operatorname{GAP}(\rho))
 \le\sqrt5\left(L\eta+\varepsilon+2^{-s/2}+\sqrt{\delta+B}\right).
$$
Indeed each prefix discrepancy is followed by one product measurement kernel, since successive Born denominators cancel. Telescoping the discrepancies therefore costs at most $\sqrt5 L\eta$. Total variation assumptions give $2(L\eta_{\rm TV}+\varepsilon_{\rm TV})$ instead of $\sqrt5(L\eta+\varepsilon)$.

Let $K_i$ count second eigenletters in group $i$. At system letter $I=i\in J$ label the block by $Y=K+e_i$, and outside $J$ by the separate tag $(I,K)$. Include all $s$ auxiliary qubit labels within the block. On a shifted block the eigenvalue is
$$
 2^{-s}c\prod_{j\in J}\left[(1-p_j)^{n_j}(\lambda_j/c)^{Y_j}\right],
$$
and the other blocks are scalar as well. All block dimensions are at least $2^s$, and computational measurement is unbiased in the chosen bath eigenbasis. Thus the same replacement argument gives radial error at most $2^{-s}$ in mean square. In blocks of positive mass the coordinate proportions are the posterior probabilities of $I$ given $Y$ for $I\sim\lambda$ independent of $K_j\sim\operatorname{Bin}(n_j,p_j)$. Blocks of zero ideal mass have arbitrary coordinate proportions and are already covered by the trace error.

Let $Q_i$ be the law of $Y$ given $I=i$, $Q=\sum_i\lambda_i Q_i$ and $Q_*$ the unshifted count law. Bayes' formula and convexity give
$$
 \begin{aligned}
 \mathbb E H^2(\Pr(I=\cdot\mid Y),\lambda)
 &=\sum_i\lambda_i H^2(Q_i,Q)\\
 &\le\sum_{i,j}\lambda_i\lambda_j H^2(Q_i,Q_j)
 \le2\sum_i\lambda_i H^2(Q_i,Q_*).
 \end{aligned}
$$
For distinct shifted coordinates the last step uses multiplication of affinities and $1-uv\le(1-u)+(1-v)$ on $[0,1]$. A tail tag is disjoint from the unshifted law. For a binomial of size $n$ and parameter $p$ and its unit shift, the densities relative to the size $n+1$ law are $(n+1-k)/((n+1)(1-p))$ and $k/((n+1)p)$. Their convex combination with weights $1-p,p$ is one. Thus their square roots sum to at least one and the squared Hellinger difference is at most the second moment of their difference, $1/((n+1)p(1-p))$. Substitution yields $B$ and proves the claim.

## A finite budget

For rank $d$ take all positive indices, $c=1/d$, $n_i=\lfloor N(\lambda_i+1/d)/2\rfloor$ and $s=\max(0,\lceil\log_2(N/d)\rceil)$ with $N\ge1$ integral. Then $\sum_i n_i\le N$, $B\le8d/N$ and $2^{-s/2}\le\sqrt{d/N}$. These follow from summation and $n_i+1\ge N(\lambda_i+1/d)/2$. Thus the last two approximation terms together are at most $\sqrt\delta+(1+2\sqrt2)\sqrt{d/N}$. If $0<d\eta\le1$, take $N=\lceil d^{1/3}\eta^{-2/3}\rceil$. Since $s\le N$ and $N\le2 d^{1/3}\eta^{-2/3}$, the bound is at most
$$
 \sqrt5\left(\varepsilon+\sqrt\delta+8(d\eta)^{1/3}\right).
$$
This optimizes only a sufficient estimate. With exact tests in arbitrary rank one can first increase all the repetition counts and $s$ for fixed $J$, then exhaust the positive spectrum. No continuity of the assigned laws in the input is used.

## Finite checks

Run in the code directory.

```
python -B stability-budget.py
```

For six rational spectra the program bounds each square root from below by integer arithmetic at 25 decimal places and checks the empirical Hellinger estimate for five sample sizes, allowing for that rounding. It tests the qubit allocation at all budgets from one through 400 for each spectrum. These finite tests concern the inequalities used in the proof.
