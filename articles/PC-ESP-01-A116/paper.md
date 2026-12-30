# Hereditary covariant sphere laws without prescribed barycenters

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A116

On all separable complex Hilbert spaces suppose sphere laws are natural under unitary isomorphisms and hereditary for all orthonormal bath measurements. We do not prescribe their barycenters. We show that the rules are exactly the mixtures, with a common mixing law, of GAP distributions at normalized spectral powers $a\in[1,\infty]$. One scalar qubit calibration singles out the ordinary GAP rule. Tensor powers of that same qubit detect the full total variation distance between any two exponent laws through sharp worst-case distances of the induced families.

## Relation to the literature

[Goldstein, Lebowitz, Tumulka and Zanghi, Section 6.2](https://arxiv.org/pdf/quant-ph/0309021#page=25) ask about uniqueness for a covariant hereditary rule with prescribed barycenter. The [F20 catalogue](https://openquantumproblems.com/p/F20) lists the proof claimed by [Wang, Gu and Qiu](https://arxiv.org/abs/2612.22372), which uses product measurements and no continuity of the unknown rule. [Theorems 1 and 2 of Nistal](https://aixiv.online/abs/2612.04111) give the visible-ratio criterion and the spectral-sector mixture classification, including an update for the weights. We treat these as prior results. The two withdrawn discussions [47](https://github.com/jpbruneton/open_quantum_problems/issues/47) and [55](https://github.com/jpbruneton/open_quantum_problems/issues/55) are not used as proofs.

The normalized power examples with fixed finite exponent $a>1$ already appear in [Wang, Gu and Qiu, Supplemental Material, Sec. S1.1, Eq. (S14)](https://arxiv.org/pdf/2612.22372#page=10). We prove the converse on all separable spaces, including the limiting top-eigenspace case, and identify one common mixing law. We impose only heredity and naturality under all unitary isomorphisms, including changes in the order and association of tensor factors. For estimates allowing errors in both tests see [companion note PC-ESP-01-A111](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A111/paper.md).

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

## Statement

Assign a Borel probability $\mu_\rho$ on the unit sphere to every density $\rho$, with no regularity in $\rho$. Require $U_*\mu_\rho=\mu_{U\rho U^*}$ for every unitary isomorphism. If $\Psi$ has law $\mu_{\rho\otimes\tau}$, contract with any orthonormal basis of the bath and sample one component with probability its squared norm. Its normalized value must have law $\mu_\rho$, after averaging over outcomes. For finite $a\ge1$ put $\rho_a=\rho^a/\operatorname{tr}\rho^a$ and let $\rho_\infty$ be the normalized projection onto the largest eigenspace. We claim there is a unique probability $\pi$ on $[1,\infty]$, independent of the state, with
$$
 \mu_\rho=\int\operatorname{GAP}(\rho_a)\,d\pi(a).
$$

## The joint barycenters

Let $B(\rho)=\int|\psi\rangle\langle\psi|\,d\mu_\rho$. Canceling the Born denominators gives $\operatorname{Tr}_2 B(\rho\otimes\tau)=B(\rho)$. By naturality the same holds for any subcollection of factors. Unitaries commuting with the input force $B$ to be scalar on each eigenspace and block diagonal. An infinite-dimensional kernel can carry no mass, since a scalar trace-class operator there is zero. For a finite kernel append a pure state in infinite dimension and use the partial trace. Thus the kernel is also absent almost surely from sampled vectors.

Take a countable list of states $D$ with fixed positive eigenbases. The diagonal of the barycenter of any finite product, allowing repeats, gives a consistent probability law on eigenwords, exchangeable within each type of factor. There are jointly distributed random probability vectors $q^D$ such that the word probabilities equal
$$
 \Pr(i_1,\ldots,i_m)=\mathbb E\prod_{l=1}^m q^{D_l}_{i_l}.
$$
For a direct proof take $n$ copies of each of the first $n$ types. Form the empirical frequencies, filling missing types arbitrarily, and take a weakly convergent subsequence in the compact countable product of unit intervals. Each limiting coordinate sum within a type is at most one and has expectation one by the one-factor marginal, hence is one almost surely. Conditional on the empirical frequencies the word is uniform on the product of the permutation orbits. For any fixed $l$ positions per type the difference from sampling with replacement is bounded by $\binom l2/n$ per type, using the probability of a repeated index. This proves the moment formula on passing to the limit.

Two words on the same list of factors with equal input eigenvalue products have equal random monomials $M,N$ almost surely. Duplicate the list. The three words giving $M^2,MN,N^2$ have the same eigenvalue, so their barycenter probabilities agree. Hence $\mathbb E(M-N)^2=0$. All comparisons on our countable list hold simultaneously off one null set.

## One exponent for all factors

Fix a target $\rho$ and include a state with eigenvalues proportional to $1/(j\log^2(j+1))$, $j\ge1$. Let $G$ be the countable group generated by all positive ratios of the two spectra and by two. For each $r>1$ in $G$ include $D_r=\operatorname{diag}(r,1)/(1+r)$ and a geometric state with spectrum proportional to $r^{-j}$ for $j\ge0$. Denote their frequencies by $(p_r,1-p_r)$ and $(b_j)$. Comparing equal products gives
$$
 p_r b_{j+1}=(1-p_r)b_j.
$$
If $p_r=0$ all $b_j$ vanish, impossible. Summability of the geometric frequencies implies $0\le t_r=(1-p_r)/p_r<1$.

Comparing $(+,+,-)$ and $(-,-,+)$ for $D_r,D_s,D_{rs}$ yields $t_{rs}=t_rt_s$. With $t_1=1$, this makes $t_r$ nonincreasing on the part of $G$ above one. If $t_2=0$, comparing $r^m>2$ shows $t_r=0$ for every $r>1$. Use exponent $\infty$. Otherwise $2^m>r$ implies $t_r>0$. Comparing $r^n$ with the two powers of two obtained by rounding $n\log_2 r$ down and up gives $t_r=r^{-a}$ with $a=-\log_2 t_2>0$.

For $\lambda_i>\lambda_j>0$ of the target, comparison with $D_{\lambda_i/\lambda_j}$ gives $q_j=t_{\lambda_i/\lambda_j}q_i$. Equal eigenvalues have equal frequencies. Hence the random vector is the spectrum of $\rho_a$, with only the top eigenspace occupied for $a=\infty$. The same reasoning for the heavy-tailed spectrum excludes $a<1$ since its powers would not be summable. The use of infinite-rank inputs matters here.

The law of $p_2$ is determined by its moments, which are the all-first-letter probabilities in the barycenters for tensor powers of $D_2$. Polynomials are dense in continuous functions on $[0,1]$. This fixes a unique law $\pi$ for $a$ across all choices of target and auxiliary list. In particular
$$
 B(\rho^{\otimes m})=\int \rho_a^{\otimes m}\,d\pi(a).
$$
Appending a finite maximally mixed factor tensors this expression with that same factor by invariance under all its unitaries and the partial trace identity.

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

## Two samples recover the sphere rule

Take two batches of $n$ copies of $\rho$ and one auxiliary density $I_m/m$. Retain the first system of the second batch. Measure the first batch in the eigenbasis and call its word $u$, with empirical frequency $f_u$. In the second batch let $h$ denote the type, meaning the vector of counts. For each $u,h$ make a block from the words of that type and all auxiliary indices. The input is scalar on this block of dimension $d_h=m n!/\prod_i h_i!\ge m$. Let $W_{u,h}$ be its random squared mass and $r_u=\sum_h W_{u,h}$. Then
$$
 \mathbb E W_{u,h}=\int P_a(u)P_a(h)\,d\pi(a),
$$
where the probabilities are those of a word and a type sampled independently from the eigenvalue list $\lambda(a)$ of $\rho_a$ at the same exponent.

Rotate by independent Haar unitaries in the blocks, preserving the law. At each $u$ sum amplitudes over all remaining environment indices, retaining the system index, to form $X_u$. The sum converges in joint mean square including counting measure in $u$ because independent phase invariance eliminates cross terms and the total second moment is one. Then
$$
 \mu_\rho(f)=\mathbb E\sum_u\Phi_f(X_u)
$$
for bounded Lipschitz $f$. Indeed use a Fourier basis on the first $K$ remaining environment basis elements and leave the others unchanged. Phases in each Fourier row are absorbed by block unitaries and $K$ equal expectations cancel the squared scale $1/K$. The untransformed tail has expected mass tending to zero. The preceding transport estimate applies to the truncated sum with the extra tail outcomes compared to the full sum with zero tail outcomes. This proves the formula also in infinite dimension.

Write a rotated block as $\sqrt{W_{u,h}}g_{u,h}/\|g_{u,h}\|$ for independent standard complex Gaussians. Replace the denominator by $\sqrt{d_h}$ and denote the resulting sums by $V_u$. The expected squared error summed over $u$ is at most $\mathbb E\sum_{u,h} W_{u,h}/d_h\le1/m$. Indeed the radial squared error is bounded by the variance of $\|g\|^2/d_h$, and isotropy gives zero cross terms after summing over coordinates. Conditionally on the masses, $V_u$ has independent Gaussian coordinates with variances $r_u b_{u,i}$, where for $r_u>0$
$$
 b_u=\sum_h (W_{u,h}/r_u)\,h/n.
$$
The proportions are those of the retained letter within a type. The corresponding adjusted law is $\mathbb E\sum_u r_u\operatorname{GAP}(\operatorname{diag}b_u)$.

Write $H^2(p,q)=\sum_i(\sqrt{p_i}-\sqrt{q_i})^2$. Common Gaussian coordinates bound the transport distance between the associated GAP laws by $\sqrt5 H(p,q)$. Set $A_n=\int\mathbb E_a H^2(f_u,\lambda(a))\,d\pi(a)$. By convexity in the first argument, the block means and the triangle inequality,
$$
 \mathbb E\sum_u r_u H^2(b_u,f_u)
 \le\int\mathbb E_a H^2(h/n,f_u)\,d\pi(a)\le4A_n.
$$
First replace $b_u$ by $f_u$, then use $\mathbb E r_u=\int P_a(u)d\pi(a)$ to replace the empirical frequencies by $\lambda(a)$. Including the radial error gives
$$
 W_1\left(\mu_\rho,\int\operatorname{GAP}(\rho_a)d\pi(a)\right)
 \le\sqrt5(m^{-1/2}+3\sqrt{A_n}).
$$
At fixed exponent empirical frequencies converge in one-norm by finite-coordinate convergence and a tail cutoff. Since $H^2\le\|p-q\|_1\le2$, dominated convergence finishes the proof. Conversely powers respect products, including the top-eigenspace convention, and GAP passes all measurements. Mixing with one fixed $\pi$ preserves the identities. The explicit Gaussian kernel is measurable in $a$ by convergence of the normalized power spectra in one-norm and the same transport bound.

## A scalar calibration

At $\sigma=D_2$ put $\delta=\langle e_1,B(\sigma)e_1\rangle-2/3$. Then $\delta=\int(g(a)-g(1))d\pi(a)$ with $g(a)=2^a/(1+2^a)$, $g(\infty)=1$. This is nonnegative and vanishes only for ordinary GAP. Concavity on $[1,\infty)$ and $g(2)-g(1)=2/15$ give $\int\min(a-1,1)d\pi(a)\le15\delta/2$. At rank $d$ let $p=\lambda(a)$. Then
$$
 \left\|\frac{d}{da}\sqrt p\right\|_2
 =\frac{\sqrt{\operatorname{Var}_p(\log p_i)}}{2a}
 \le\frac12\sqrt{(\log d)^2+2\log d+2}.
$$
Differentiate the normalized powers and integrate the tail bound $\Pr_{i\sim p}(-\log p_i>z)\le\min(1,de^{-z})$ for the second moment. Using this derivative up to exponent two and the sphere diameter thereafter gives
$$
 W_1(\mu_\rho,\operatorname{GAP}(\rho))
 \le \frac{15}2\max\left(2,\frac{\sqrt5}2\sqrt{(\log d)^2+2\log d+2}\right)\delta.
$$
Here $\log$ is natural. For a spectrum with one mass $1/2$ and the remaining half equally divided among $d-1$ coordinates, use a point mass at $1+1/\log(d-1)$ as $d\to\infty$. Then $\delta=O(1/\log d)$, but the mean squared first coordinate changes from $1/2$ to $e/(1+e)$. This test is two-Lipschitz on the sphere, proving the necessity of logarithmic growth in a linear estimate.

## Exact separation of any two families

For exponent laws $\pi,\kappa$ let $b=\sup_A|\pi(A)-\kappa(A)|$. Denote the associated barycenters and sphere laws by superscripts. For every $1\le p<\infty$,
$$
 \begin{aligned}
 \sup_\rho\|B^\pi(\rho)-B^\kappa(\rho)\|_1&=2b,\\
 \sup_\rho d_{\rm TV}(\mu_\rho^\pi,\mu_\rho^\kappa)&=b,\\
 \sup_\rho W_p(\mu_\rho^\pi,\mu_\rho^\kappa)&=\sqrt2\,b^{1/p}.
 \end{aligned}
$$
In each line the supremum is approached along $\rho=\sigma^{\otimes n}$ with the same calibrated qubit $\sigma$. Total variation uses the event convention. For the upper bounds match the common mass $1-b$ identically. On the residual mass the first two bounds are immediate. For transport draw independent residual vectors and rotate the second by a phase making their inner product nonnegative real, using phase one at zero. Its marginal is unchanged since its ray is unchanged and joint invariance under common phase rotation preserves phase uniformity. The distance is at most $\sqrt2$.

For the lower bounds choose a compact set $K\subset[1,\infty]$ with $\pi(K)-\kappa(K)>b-\epsilon$ by regularity, interchanging measures if needed. The map $g$ above is continuous and injective including infinity. Choose $r>0$ such that the inverse image of the closed $2r$-neighborhood of $g(K)$ has $\kappa$-mass at most $\kappa(K)+\epsilon$. Let $P_n$ project onto qubit words whose fraction of occurrences of the first symbol has distance at most $r$ from $g(K)$. Under exponent $a$ its barycenter mass is the corresponding binomial probability with parameter $g(a)$. By the variance bound it tends uniformly to one on $K$ and to zero outside the enlarged set.

Thus the projection probabilities differ by at least $b-2\epsilon-o(1)$, giving the trace bound by the two-outcome measurement. For any fixed $0<\eta<1/2$, at least $\pi(K)-o(1)$ of the first sphere law has $\|P_n\psi\|^2>1-\eta$, whereas at most $\kappa(K)+\epsilon+o(1)$ of the second has $\|P_n\phi\|^2\ge\eta$, by the barycenter and Markov's inequality. This gives the event bound. Under every coupling at least $b-2\epsilon-o(1)$ of the mass therefore has inner product of modulus at most $2\sqrt\eta$ by decomposing along $P_n$ and its complement. Take the lower limit in $n$ and then send $\eta,\epsilon$ to zero to obtain the transport bound. Ordinary GAP corresponds to $\kappa$ concentrated at one.

## Reproduction

Run in the code directory.

```
python -B tensor-variation.py
```

The script uses exponents $1,2,3,\infty$ and compares priors $(1/2,0,1/4,1/4)$ and $(1/4,1/4,1/2,0)$. It groups qubit words by counts and computes half the trace distance by rational arithmetic through 1024 copies. The last value rounds to $0.4999997224$, approaching the exponent variation $1/2$. This illustrates the barycenter argument only.
