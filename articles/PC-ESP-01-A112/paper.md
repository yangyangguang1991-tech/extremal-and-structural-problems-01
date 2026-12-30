# Qubit bath tests and the stability of recovering GAP mixture weights

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A112

With one fixed measurement basis and a prescribed set of qubit biases, we give a direct binomial proof of the known spectral-sector classification of Gaussian adjusted projected (GAP) laws. We then study its inverse problem. For finitely many fixed sectors, total variation error $\delta$ in the sphere law implies transport error $O(1/\log(e/\delta))$ in the mixing law. This order is attained up to constants even for two sectors of a fixed full-rank qubit.

## Relation to the literature

[Goldstein, Lebowitz, Tumulka and Zanghi, Section 6.2](https://arxiv.org/pdf/quant-ph/0309021#page=25) ask about uniqueness for a covariant hereditary rule with prescribed barycenter. The [F20 catalogue](https://openquantumproblems.com/p/F20) lists the proof claimed by [Wang, Gu and Qiu](https://arxiv.org/abs/2612.22372), which uses product measurements and no continuity of the unknown rule. [Theorems 1 and 2 of Nistal](https://aixiv.online/abs/2612.04111) give the visible-ratio criterion and the spectral-sector mixture classification, including an update for the weights. We treat these as prior results. The two withdrawn discussions [47](https://github.com/jpbruneton/open_quantum_problems/issues/47) and [55](https://github.com/jpbruneton/open_quantum_problems/issues/55) are not used as proofs.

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

A rule assigns to every density $\rho$ a Borel probability $\mu_\rho$ on the unit sphere with $\int|\psi\rangle\langle\psi|\,d\mu_\rho=\rho$ and $U_*\mu_\rho=\mu_{U\rho U^*}$ for unitary changes of coordinates. No regularity in $\rho$ is imposed. A bath test at $\tau$ samples $\Psi$ from $\mu_{\rho\otimes\tau}$, contracts the bath with its measurement vectors, samples an outcome with probability the squared norm of its contraction and returns the normalized system vector. Ignore zero probabilities. Heredity requires this averaged output to have law $\mu_\rho$ for every system, including previously enlarged systems. Successive tests thus agree with the product measurement, since conditional Born probabilities telescope. The same holds for isometric identifications used to associate successive tensor products, or by using left-associated products throughout.

## The qubit rule

Let $R\subset(0,\infty)$ be nonempty. Measure each bath
$$
 \tau_r=H\operatorname{diag}(1,r)H^*/(1+r),\qquad
 H=2^{-1/2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad r\in R,
$$
in the computational basis. Group positive eigenvalues of $\rho$ by their cosets $C$ of $G=\langle R\rangle$, using finite products of integer powers without closure. Let $P_C$ be the spectral projection, $s_C=\operatorname{tr}(\rho P_C)$ and $\rho_C=\rho P_C/s_C$. These sectors are at most countable.

Every compatible law has a unique representation
$$
 \mu_\rho=\int\operatorname{GAP}\left(\sum_C w_C\rho_C\right)\,d\nu_\rho(w),
 \qquad w_C\ge0,\quad\sum_C w_C=1,\quad\mathbb E w_C=s_C .
$$
The weight laws respect unitary changes of coordinates and are unchanged under appending an allowed bath with the natural sector correspondence. These conditions suffice because both bath eigenvalues lie in the same coset and distinct system sectors stay distinct. Their masses are preserved and their normalized states become $\rho_C\otimes\tau_r$. The GAP contraction identity applies componentwise.

Deterministic weights $s$ yield GAP. Following [Nistal, Eq. (14)](https://aixiv.online/pdf/2612.04111#page=8), one may instead choose vertex $e_C$ with probability $s_C$. Both laws pass every test, and when there are two or more sectors the second is supported on individual sectors while GAP has simultaneous nonzero projections. Thus uniqueness at a state is equivalent to having one sector. Global uniqueness requires $G=\mathbb R_{>0}$. For $R=\{2,3\}$ the spectrum proportional to $(1,2,6,9)$ is forced, whereas $(1,2,5)$ splits. Even all positive rational ratios miss $(1,\sqrt2)$ in the absence of regularity. For $R=\{1\}$ the sectors are the individual positive eigenspaces.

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

## Direct approximation by product qubits

List the positive eigenvalues $\lambda_i$ with multiplicities. The kernel carries no mass by the barycenter condition. Fix a finite prefix $I$ with tail mass $t$. Within each sector meeting $I$ choose a reference eigenvalue $\ell_C$ and write
$$
 \lambda_i=\ell_{C(i)}\prod_{j=1}^h r_j^{v_{ij}},\qquad
 r_j\in R,\quad v_{ij}\in\mathbb Z.
$$
Use an arbitrary allowed ratio with zero exponent if necessary to ensure $h\ge1$. Append $n$ copies per ratio. A bath eigenword $b$ has counts $k_j$ of ones. Group prefix coordinates $(i,b)$ by sector and $y=k+v_i$. In each block the common eigenvalue, individual multiplicities and dimension are
$$
 a_{Cy}=\ell_C\prod_j r_j^{y_j}(1+r_j)^{-n},\qquad
 d_{iy}=\prod_j\binom n{y_j-v_{ij}},\qquad D_{Cy}=\sum_{i\in I\cap C}d_{iy}.
$$
Use zero outside the binomial range and omit empty blocks. Write $W_{Cy}$ for block squared norms of a sampled joint vector and $W_C$ for total squared norm in the system sector including the tail. The means are $a_{Cy}D_{Cy}$ and $s_C$ respectively.

Rotate independently by Haar unitaries in each block, which preserves the law by covariance. The rotated vector has independent uniform directions given the original sample. Draw a computational word uniformly, contract and multiply by the square root of the bath dimension. The resulting $X$ has $\mathcal P(X)=\mu_\rho$ by heredity. The uniform sampling only rewrites the weighted integral. Represent each direction by $g/\|g\|$ for an independent standard complex Gaussian vector. Replace it by $g/\sqrt{D_{Cy}}$ and discard the tail before contraction, obtaining $V$. Averaging over the word preserves squared errors. Since $\mathbb E(\|g\|/\sqrt D-1)^2\le1/D$ by the variance of $\|g\|^2/D$, we obtain, with $p_j=r_j/(1+r_j)$,
$$
 \mathbb E\|X-V\|^2\le t+\sum_{C,y}a_{Cy}
 \le t+(n+1)\max(p_1,1-p_1)^n .
$$
For the second bound write the sum as a probability-weighted average of $1/D_{Cy}$. Each block has size at least $\binom n{k_1}$, whose reciprocal has binomial mean $\sum_{k=0}^n p_1^k(1-p_1)^{n-k}$.

Conditionally on the original vector and measured word the entries of $V$ are independent Gaussians of variances $\beta_i=\sum_y W_{Cy}d_{iy}/D_{Cy}$ on $I$, zero elsewhere, since all overlaps have the same magnitude. Let $P$ denote the product of the binomial count laws, $P_i(y)=P(y-v_i)$ and $P'_C$ the average of $P_i$ with weights $\lambda_i/s'_C$ in $I\cap C$, where $s'_C=\sum_{i\in I\cap C}\lambda_i>0$. Set $W'_C=\sum_yW_{Cy}$. The identity $a_{Cy}d_{iy}=\lambda_iP_i(y)$ gives
$$
 \mathbb E\sum_{i\in I}|\beta_i-W'_{C(i)}\lambda_i/s'_{C(i)}|
 \le\sum_{i\in I}\lambda_i\|P_i-P'_{C(i)}\|_1
 \le2\sum_{i\in I}\lambda_i\|P_i-P\|_1=:\delta_n.
$$
At a fixed prefix this tends to zero. A one-step shift of a binomial law has one-norm difference twice its largest atom by unimodality, which is $O_{p_j}(n^{-1/2})$ by Stirling's formula. Add over the finitely many unit shifts.

Replacing $W'_C$ by $W_C$, adjusting the denominator to $s_C$ and restoring the tail each cost at most $t$ in mean one-norm. Couple the entries with a Gaussian $Y$ of variances $W_{C(i)}\lambda_i/s_{C(i)}$ using the same standardized coordinates and fresh ones at zero variance. Then $\mathbb E\|V-Y\|^2\le\delta_n+3t$. Both $X,Y$ have expected squared norm one. Thus $\mu_\rho$ is within
$$
 \sqrt5\left(\sqrt{t+(n+1)\max(p_1,1-p_1)^n}+\sqrt{\delta_n+3t}\right)
$$
of the GAP mixture using the law of $W$.

## Passage to a mixture

The weight laws above all have mean $s=(s_C)$. They are tight on the $\ell^1$ probability simplex. For $\epsilon>0$ and $j\ge1$ choose finite sets $F_j$ with $\sum_{C\notin F_j}s_C\le\epsilon 2^{-2j}$. Except on a set of probability at most $\epsilon$, every tail outside $F_j$ is at most $2^{-j}$ by Markov's inequality and summation. These constraints give a closed totally bounded subset of the simplex. Prokhorov's theorem now gives a weakly convergent subsequence, and bounded coordinate functions preserve the mean. Reusing the same Gaussian coordinates, two component laws at weights $w,w'$ have $W_1$ distance at most $\sqrt{5\|w-w'\|_1}$ by the transport bound and $(\sqrt x-\sqrt y)^2\le|x-y|$. Thus the mixture integral converges against bounded Lipschitz tests. Taking prefixes with tail tending to zero and sufficiently many repetitions for each proves the asserted exact representation.

## Recovering the mixing law

We include the diagonal identifiability argument of [Nistal, Lemma 5](https://aixiv.online/pdf/2612.04111#page=7). For each sector $C$ choose a unit eigenvector $e_C$ of $\rho$ with positive eigenvalue $\ell_C$. Put $T_C=(s_C/\ell_C)|\langle e_C,\psi\rangle|^2$. Choose one sector as anchor zero and any finite list $J$ of others. The expectation of
$$
 T_0\,\mathbf1_{\{T_0>0,\ T_j>0\ (j\in J)\}}
 \prod_{j\in J}(T_j/T_0)^{\mathrm i u_j}
$$
with zero value off the indicated set is
$$
 \Gamma(2-\mathrm i\sum_j u_j)\prod_j\Gamma(1+\mathrm i u_j)
 \int_{\{w_0>0,\ w_j>0\ (j\in J)\}}
 w_0\prod_j(w_j/w_0)^{\mathrm i u_j}\,d\nu_\rho .
$$
Indeed the adjusting weight cancels the normalization of $T_0$. Before normalization the selected squared coordinates after rescaling are $w_C$ times independent mean-one exponentials. The [Gamma factors have no zeros](https://dlmf.nist.gov/5.2). Fourier uniqueness on log ratios determines the positive part of each finite ratio law under $w_0\,d\nu_\rho$. Applying this to subsets and using inclusion-exclusion recovers all zero patterns as well. The countable sequence of ratios recovers $w_0$ as the reciprocal of one plus their sum. Hence the entire tilted measure is known. Summing these measures over anchors recovers $\nu_\rho$.

Identifiability now makes the covariance and bath correspondence of the mixing laws necessary, completing the classification.

## A logarithmic modulus for the inverse map

Fix finitely many sectors and their component densities $\rho_C$. For two mixing laws with sphere mixtures at total variation distance $\delta$ (supremum over events), we claim
$$
 W_1(\nu,\nu')\le \frac{C}{\log(e/\delta)}
$$
using the $\ell^1$ distance on weights. At $\delta=0$ interpret the bound by continuity. The constant can depend on the sectors and on the selected eigenvalues. There is no lower bound assumption on positive weights. The general principle of logarithmic accuracy under rapidly decaying Fourier multipliers is familiar from [Dedecker and Michel](https://arxiv.org/abs/1302.6103). We give the deterministic argument for this observation law.

Fix a nonempty support pattern and an anchor in it. This pattern is observable because the selected Gaussian coordinate in a positive sector is nonzero almost surely. Restrict to that pattern, multiply the observed measure by $T_0$, and push forward to the log ratios. By the preceding identity this gives convolution of the latent log-ratio measure tilted by $w_0$ with a probability law whose characteristic function is the Gamma product $m(u)$ above. The observed signed difference has total variation norm at most $2(s_0/\ell_0)\delta$. The latent signed difference $\eta$ has norm at most two. A singleton pattern has no ratios and its tilted mass is observed directly.

For $k\ge1$ log ratios choose a Schwartz probability density $K$ on $\mathbb R^k$ whose Fourier transform is smooth and compactly supported. For instance normalize the squared modulus of the inverse transform of a nonzero smooth compactly supported function. Let $K_T(x)=T^k K(Tx)$ for $T\ge1$. Define $L_T$ by
$$
 \widehat L_T(u)=\widehat K(u/T)/m(u).
$$
Then $\|L_T\|_1\le C e^{CT}$. Indeed the reciprocals of the Gamma factors are entire. On a complex polydisc of fixed small radius about any real point in the support, their arguments have real parts in $[1/2,5/2]$ and imaginary parts $O(1+T)$. [Stirling's formula](https://dlmf.nist.gov/5.11) and compactness at bounded arguments bound the reciprocal product there by $C e^{CT}$. Cauchy's estimates give the same bound, with changed constants, for every fixed derivative order on the real support. Integrating by parts using $(1-\Delta)^r$ with $2r>k$ bounds $|L_T(x)|$ by $C T^k e^{CT}(1+\|x\|^2)^{-r}$, as claimed.

Convolving the observed signed difference with $L_T$ gives $\eta*K_T$ by Fourier uniqueness. A unit Lipschitz function on the simplex, centered to have absolute value at most two, pulls back to a bounded Lipschitz function on log ratios. Indeed the inverse map normalizes $(1,e^{x_1},\ldots,e^{x_k})$, with zero entries inserted off the pattern, and has uniformly bounded derivative. Replacing $\eta$ by $\eta*K_T$ costs $O(1/T)$ against this test by the first absolute moment of $K$. The smoothed contribution is $O(\delta e^{CT})$. Sum over the finitely many patterns and anchors, which restores the original measures since $\sum_C w_C=1$. Taking $T$ a sufficiently small constant times $\log(1/\delta)$ for small $\delta$ and using transport duality proves the bound. The diameter estimate covers the rest.

## Sharpness with a single fixed qubit target

Let $\rho=\operatorname{diag}(1/3,2/3)$ and allow only the bath ratio three. The two sectors remain distinct. For $N\ge6$ take weights $(w_j,1-w_j)$ with
$$
 w_j=\frac16+\frac j{3N},\qquad 0\le j\le N .
$$
The two priors assign mass $\binom Nj/2^{N-1}$ on even and odd indices respectively. By finite differences their moments agree through degree $N-1$. Both have mean first weight $1/3$. These priors can occur in full compatible rules. At every state with exactly two sectors of masses $1/3,2/3$ assign the chosen prior in that order, and elsewhere take deterministic masses. Appending the allowed bath preserves the ordered masses and the sector correspondence. The two priors are at $\ell^1$ transport distance $2/(3N)$. Their supports are separated by that amount and coupling even and odd strings by flipping the first bit achieves it.

For a fixed weight $w$, the angular density with respect to uniform sphere probability at $x=|\psi_1|^2$ is
$$
 \frac{2w^2(1-w)^2}{(x(1-w)+(1-x)w)^3}.
$$
Indeed integration in the squared radius $t$ contributes $\int_0^\infty t^2 e^{-ct}\,dt=2/c^3$ with $c=x/w+(1-x)/(1-w)$, and the Gaussian normalization contributes $1/(w(1-w))$. The denominator before cubing at $w=1/3$ is at least $1/3$ and changes relatively by at most $1/2$ on the grid. In the binomial series for its inverse cube keep degrees through $N-5$. Multiplying by the numerator still gives degree at most $N-1$, so the two averages agree on this truncation. Their density difference is bounded by
$$
 108\sum_{l\ge N-4}\binom{l+2}{2}2^{-l}=O(N^2 2^{-N}).
$$
Thus a uniform modulus of smaller order than $1/\log(e/\delta)$ is impossible. For a sufficiently small tolerance $t>0$, take $N=\lceil 3\log_2(1/t)\rceil$. The observations then differ by at most the tolerance while the prior distance is bounded below by a positive constant times $1/\log(1/t)$.

## Reproduction

Run in the code directory.

```
node qubit-baths.cjs
python -B alternating-weights.py
```

The first script checks the block probabilities, normalization, shift inequality and radial estimate with integer arithmetic for ratios two and three and spectrum proportional to $(1,2,6,9)$. It prints repetitions, block count, weighted one-norm difference and radial bound. At 128 repetitions there are 17029 blocks. The last two values are approximately $0.134518$ and $5.8775\cdot10^{-39}$. Only displayed decimals use floating point. The second checks moment cancellation, separation and angular density differences on a rational grid for $N=6,12,24,48,96$. The grid illustrates the estimate. The uniform bound follows from the series remainder.
