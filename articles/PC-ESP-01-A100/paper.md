# Complementary correlations for a qubit and a classical qutrit register

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A100

For a qubit paired with a classical register of size three we prove the complementary quantum correlations inequality for arbitrary priors, arbitrary mixed qubit preparations and any two mutually unbiased bases on each side. The gap is bounded below by $5/84$ times an explicit dispersion of the measured biases, in nats. We characterize equality and give a tolerance for deviations from mutual unbiasedness on the three-dimensional side.

## Scope

The [question of Schneeloch, Broadbent and Howell](https://arxiv.org/abs/1404.6496) compares the sum of two classical mutual informations with the quantum mutual information before measurement. [Separable counterexamples](https://arxiv.org/abs/2608.03828) rule out a general dimension-free assertion. For the qubit and qutrit case see [problem PN5](https://open-quantum-problems.vercel.app/np/PN5) and [Zhang and Qian, Corollary VII.6 and Remark VII.7](https://arxiv.org/pdf/2608.14806#page=13). Their particular family uses equal priors, two orthogonal rays for Bob, and the qubit preparations $|0\rangle$ and $|+\rangle$. The [Evidence Press candidate manuscript](https://evidencepress.org/releases/qutrit-complementary-discrimination/) reports a sharp $8/3$ discrimination bound. We do not assume that certificate.

## The inequality

Consider
$$
 \rho_{AB}=\sum_{j=1}^3 p_j\rho_j\otimes |j\rangle\langle j|,
 \qquad p_j\ge0,\qquad \sum_j p_j=1,
$$
where the kets form any orthonormal basis. Discard zero weights in statements about the preparations. By a qubit unitary Alice measures Pauli $X,Z$ in separate experiments. Let $(x_j,y_j,z_j)$ be the Bloch vector of $\rho_j$. Bob uses bases $\mathcal B_X,\mathcal B_Z$ with respective readouts $Y_X,Y_Z$. In the main result all cross-basis squared overlaps are $1/3$. Define
$$
 m_{ij}=\min\{(x_i-x_j)^2,(z_i-z_j)^2\},\qquad W=\sum_{i<j}p_i p_j m_{ij}.
$$
More generally let $\delta$ be the operator norm of the matrix of cross-basis squared overlaps after subtracting $1/3$ from every entry. With natural logarithms,
$$
 S(\rho_A)+S(\rho_B)-S(\rho_{AB})-I(X:Y_X)-I(Z:Y_Z)
 \ \ge\ (5/84-\delta/2)W.
$$
Thus the inequality holds even for $\delta\le 5/42$. Divide by $\log 2$ to convert the bound to bits.

For $\delta<5/42$ a product state always gives equality in the original correlation inequality (zero gap). For a nonproduct state the gap vanishes precisely when one readout $U\in\{X,Z\}$ has both properties below.

- Every preparation is diagonal in its eigenbasis.
- At each Bob output in $\mathcal B_U$, all labels contributing with positive probability have identical $U$ bias.

## Information available to a reader of the label

Let $J$ denote the classical label. The quantum mutual information is $\chi=S(\sum p_j\rho_j)-\sum p_j S(\rho_j)$. Replacing each state by its average with its complex conjugate in the $Z$ basis removes all $y$ components and leaves both measured distributions unchanged. This operation cannot increase $\chi$ by joint convexity of relative entropy in $\chi=\sum p_j D(\rho_j\Vert\sum p_i\rho_i)$ and invariance under simultaneous conjugation.

Set $r_j=(x_j,z_j)$, $\bar r=\sum p_j r_j$ and use continuous endpoint values for
$$
 h(t)=-\frac{1+t}{2}\log\frac{1+t}{2}-\frac{1-t}{2}\log\frac{1-t}{2},\qquad
 K(x,z)=h(x)+h(z)-\log2-h(\sqrt{x^2+z^2}).
$$
Writing out the binary mutual informations gives
$$
 I(X:J)+I(Z:J)-\chi\le K(\bar r)-\sum_jp_jK(r_j).
$$

### A curvature estimate

In the open disk we claim, with $c=3/14$, that
$$
 (\xi,\zeta)\nabla^2 K(x,z)(\xi,\zeta)^\top\ge-c\min(\xi^2,\zeta^2).
$$
Write $u=x^2$, $v=z^2$, $s=u+v$, $e=1-s$, $A=\operatorname{arctanh}(\sqrt{s})/\sqrt{s}$ and $k=(1-eA)/s$. Work first with $uv>0$. The power series gives $1<A<1/e$ and $0<k<1$. Differentiation gives diagonal entries $D,E$ and off-diagonal entry $H$ as follows.
$$
 D=\frac ve\left(\frac1{1-u}-k\right),\qquad
 E=\frac ue\left(\frac1{1-v}-k\right),\qquad H=kxz/e .
$$
Both diagonal entries are positive and $DE-H^2=uv[1-(1+e)k]/[e^2(1-u)(1-v)]$. Increasing $E$ by $c$ gives a positive semidefinite matrix if
$$
 (1+e)k-1\le ce(e+u)(1-k+ku)/u.
$$
The right side is at least $ce(\sqrt{1-k}+\sqrt{ek})^2$ by the arithmetic-geometric mean inequality. Since $(1+e)k-1=ek-(1-k)$, it suffices that
$$
 \sqrt{\frac{1-k}{ek}}=\sqrt{\frac{A-1}{1-eA}}\ge\frac{1-ce}{1+ce}.
$$
Interchanging $x,z$ then proves the claim, with zeros handled by continuity.

Here is a finite rational certificate for the last step. Put $U=(1+ce)^2$, $V=(1-ce)^2$. Squaring and clearing positive denominators asks for $(U+eV)A-U-V\ge0$. Replace $A$ by its lower sum through degree 20. The resulting constant coefficient is zero. The polynomial
$$
 P(s)=\left((U+eV)\sum_{j=0}^{20}\frac{s^j}{2j+1}-U-V\right)/s
$$
has degree 22. On each of the sixteen equal subintervals of $[0,1]$ all degree-22 Bernstein coefficients are at least $74338/10^8$. To verify, for $P(s)=\sum a_js^j$ form
$$
 B_i=\sum_{j=0}^i a_j \binom ij/\binom{22}j,\qquad 0\le i\le22 .
$$
This identity follows by expanding powers of $s+(1-s)$. Repeatedly average adjacent entries until one remains. Reading the first entries down and the last entries up gives the coefficient lists on the two halves by binomial expansion around the midpoint. Repeat four levels in total. The attached rational computation checks all 368 entries. Bernstein basis functions are nonnegative and sum to one, proving the estimate.

### Arbitrary priors

In the open disk subtract $cW/2$ from $K(\bar r)-\sum p_j K(r_j)$. Along any weight transfer $e_i-e_j$ the second derivative is
$$
 (r_i-r_j)^\top\nabla^2K(\bar r)(r_i-r_j)+c m_{ij}\ge0.
$$
Replace the current weights by an endpoint of the transfer interval at which this function does not decrease. Each step eliminates a positive weight and the function at a vertex is zero. Scaling all points toward the origin and then taking a limit includes pure states. We have proved an excess bound $3W/28$, keeping the smaller of the two squared differences separately for each pair.

## The loss in reading a qutrit

For one experiment $U$ denote Alice's bias by $u_j$, Bob's transition probabilities by $b_{\ell j}=|\langle e_\ell|j\rangle|^2$, the output weights by $r_\ell=\sum_jp_j b_{\ell j}$ and the posterior weights at positive outputs by $w_{j|\ell}=p_j b_{\ell j}/r_\ell$. Conditional independence given $J$ and concavity of $h(t)+t^2/2$ give
$$
 \begin{aligned}
 I(U:J)-I(U:Y_U)
 &=\sum_{\ell:r_\ell>0}r_\ell\left[h\left(\sum_j w_{j|\ell}u_j\right)-\sum_jw_{j|\ell}h(u_j)\right]\\
 &\ge\frac12\sum_{i<j}p_i p_j(u_i-u_j)^2\sum_{\ell:r_\ell>0}\frac{b_{\ell i}b_{\ell j}}{r_\ell}.
 \end{aligned}
$$
For two positive labels put $a_\ell=b_{\ell i}$, $b_\ell=b_{\ell j}$. Cauchy-Schwarz gives
$$
 \sum_{\ell:r_\ell>0}a_\ell b_\ell/r_\ell\ge\left(\sum_\ell\sqrt{a_\ell b_\ell}\right)^2\ge2\sum_\ell a_\ell b_\ell.
$$
Indeed the numbers $\langle i|e_\ell\rangle\langle e_\ell|j\rangle$ sum to zero. Each modulus is at most half the sum of moduli. Multiply by that modulus and sum. A zero output weight forces both entries to vanish.

Take $T=|i\rangle\langle i|-|j\rangle\langle j|$. The centered diagonal spaces in the two bases have cross inner products bounded by $\delta$ times the product of Hilbert-Schmidt norms, by writing their diagonal coefficient vectors in the zero-sum subspace. The addition map from their external orthogonal sum thus has squared norm at most $1+\delta$. Its adjoint takes the two orthogonal projections. Applying this to $T$ gives
$$
 \sum_{U=X,Z}\sum_\ell(a_\ell-b_\ell)^2\le2(1+\delta).
$$
In each basis $\sum(a_\ell+b_\ell)^2\ge4/3$. Subtraction yields $\sum_{U,\ell}a_\ell b_\ell\ge1/6-\delta/2$. Using $m_{ij}$ in the loss formula gives total loss at least $(1/6-\delta/2)W$. Subtracting $3W/28$ proves the theorem.

## Equality and the scope of dephasing

For $\delta<5/42$ a zero gap forces $W=0$. Any two labels share one measured bias. If some pair differs in $x$, it shares $z$, and any other point differs in $x$ from at least one of the two. All then share $z$. Otherwise $x$ is common. One mutual information vanishes, and for a nonproduct state the remaining measurement must attain equality twice in $I(U:Y_U)\le I(U:J)\le\chi$. Strict concavity of $h$ gives the second listed condition for the first equality.

For the last equality set $U=Z$ and now use full Bloch vectors $r$. The gap is the Jensen difference of $C_Z(r)=h(z)-h(\|r\|)$. In the open ball put $s=\|r\|^2>0$ with $A,e$ as before. Then
$$
 \nabla^2C_Z=H_0-\frac{e_z e_z^\top}{1-z^2},\qquad
 H_0=A I+\frac{1/e-A}{s}rr^\top,\qquad
 e_z^\top H_0^{-1} e_z=\frac{s-z^2}{sA}+\frac{z^2 e}{s}\le1-z^2.
$$
The rank-one subtraction leaves a positive semidefinite matrix, positive definite off the axis. Continuity gives convexity on the closed ball. A segment joining distinct states has an open portion of strict curvature unless both are on the axis. If one state is off-axis and another is different, merging them first gives a strict Jensen difference. Thus equality for a nonconstant ensemble requires diagonality. The two listed conditions also suffice.

If dephasing Bob in some basis preserves both joint tables, data processing transfers the gap bound from the resulting classical register to the original state, with $W$ computed after dephasing. Examples arise by adding a small multiple of $Y\otimes T$ to a positive definite register state, where $T$ is Hermitian with zero diagonal in the label basis. Alice's two readouts are insensitive to this term. For general nonorthogonal Bob preparations, the label expression for $\chi$ and the orthogonal-pair estimate are unavailable. The unrestricted problem remains outside this proof.

## Reproduction

Run the following command in the code directory with Python 3.

```
python qubit-curvature.py
```

The expected output is **16 23 74338**. The first two numbers count intervals and coefficients per interval. The last is the minimum coefficient multiplied by one hundred million and rounded down. All operations through that rounding use exact fractions.
