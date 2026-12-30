# Nonlocal stabilizer Renyi entropy when one party holds a single qubit

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A035

**Result.** When the first register is a single qubit, a direct argument using a function of two real variables proves matched-basis optimality for every finite order $\alpha\ge1/2$. This proof exploits the rotation of the three single-qubit expectations.

Let the other register have dimension $d=2^n$, $n\ge1$. The Schmidt probabilities are $\lambda,\mu\ge0$ with sum one. Write $p=2\alpha$, $r=2\sqrt{\lambda\mu}$. Sum over all Hermitian Pauli strings without phase factors and set

$$
F_\alpha=(2d)^{-1}\sum_P|\langle P\rangle|^p,\qquad M_\alpha=\frac{\log_2 F_\alpha}{1-\alpha}.
$$

At order one use the continuous limit of the entropy. We claim the minimum of $M_\alpha$ over local unitaries is

$$
\frac{1}{1-\alpha}\log_2\!\left(\frac{1+|\lambda-\mu|^p+r^p}{2}\right).
$$

At one this means half the binary entropy of $r^2$ in bits.

## A curvature calculation

For $p>1$ set $G(x,y)=((\sqrt x+\sqrt y)^p+|\sqrt x-\sqrt y|^p)^{2/p}$ on the nonnegative quadrant. It is homogeneous of degree one and is nondecreasing in both coordinates, by differentiation in their square roots. It is concave for $p>2$ and convex for $1<p<2$.

To check the latter assertion take $x>y>0$, $s=\sqrt x+\sqrt y$, $t=\sqrt x-\sqrt y$ and $u=\log(s/t)$. Up to a positive factor the mixed derivative is

$$
\begin{aligned}
&(p-1)(s^p+t^p)(s^{p-2}-t^{p-2})-(p-2)(s^{2p-2}-t^{2p-2})\\
&\qquad=2(st)^{p-1}\{\sinh((p-1)u)-(p-1)\sinh u\}.
\end{aligned}
$$

Its sign is that of $p-2$ by monotonicity of $\sinh(z)/z$ for positive $z$. Homogeneity gives $G_{xx}=-(y/x)G_{xy}$ and $G_{yy}=-(x/y)G_{xy}$, making the Hessian semidefinite with the required sign. Symmetry covers the other side of the diagonal. The gradient is continuous across the interior diagonal for $p>1$, so the one-dimensional derivative along every crossing segment has the required monotonicity. Continuity covers the axes.

## Estimating a single Pauli on the second side

First assume $p>2$ and $\lambda\mu>0$. Let $\phi_0,\phi_1$ be the orthonormal Schmidt vectors on the second side. For any Pauli $Q$ there, put

$$
a=\langle\phi_0|Q|\phi_0\rangle,\quad b=\langle\phi_1|Q|\phi_1\rangle,\quad
c=\langle\phi_0|Q|\phi_1\rangle,\quad h=\max(|a|,|b|).
$$

Unitarity gives $h^2+|c|^2\le1$. For this $Q$ the identity expectation on the first side is $\lambda a+\mu b$. The other three form a real vector of squared length $(\lambda a-\mu b)^2+r^2|c|^2$ in the Schmidt basis. Conjugation by a single-qubit unitary preserves this length. Comparison of the $p$ and Euclidean norms bounds the four contributions by

$$
S_Q\le|\lambda a+\mu b|^p+\left((\lambda a-\mu b)^2+r^2|c|^2\right)^{p/2}.
$$

Apply Jensen to the second term with weights $h^2,|c|^2,1-h^2-|c|^2$ and values $(\lambda a-\mu b)^2/h^2,r^2,0$. In the first term use $h^p\le h^2$. Changing the sign of either diagonal entry can only interchange the two absolute values of the sum and difference after this estimate. We obtain

$$
S_Q\le h^2G(\lambda^2 a^2/h^2,\mu^2 b^2/h^2)^{p/2}+r^p|c|^2.
$$

If $h=0$ take the first term as zero. Write $G_0,G_x,G_y$ for the value and derivatives at $(\lambda^2,\mu^2)$. Monotonicity gives $G\le G_0$ at the displayed arguments, so $G^{p/2}\le G_0^{p/2-1}G$. Use the tangent plane of the concave function and $G_0=\lambda^2G_x+\mu^2G_y$ to get

$$
S_Q\le G_0^{p/2-1}(\lambda^2 G_x a^2+\mu^2 G_y b^2)+r^p|c|^2.
$$

## Summation and sharpness

Applying Pauli orthogonality to the two rank-one projectors and to $|\phi_1\rangle\langle\phi_0|$ gives $\sum_Q a^2=\sum_Q b^2=\sum_Q |c|^2=d$. Thus $F_\alpha\le(1+|\lambda-\mu|^p+r^p)/2$. For $1<p<2$ every inequality used in the norm comparison, Jensen step, power estimates and tangent plane reverses. The sign of $1-\alpha$ reverses as well.

Only six strings can have nonzero expectations on the matched two-qubit state. Their absolute expectations in order are

$$
(II,ZZ,IZ,ZI,XX,YY)\quad\longmapsto\quad(1,1,|\lambda-\mu|,|\lambda-\mu|,r,r).
$$

 Unused qubits in state zero replicate each term $2^{n-1}$ times, attaining the bound. Passing to the limit for each fixed frame gives the endpoints $p=1,2$ and vanishing Schmidt probabilities. No interchange of minimization and limits is required.

## Prior work and overlap

[Leone, Oliviero and Hamma](https://arxiv.org/pdf/2106.12587#page=1) introduced stabilizer Rényi entropy. At order two, [Qian and Wang](https://arxiv.org/pdf/2502.06393#page=3) obtained the minimum for two qubits, and [Franchini and Giampaolo, Eq. (57)](https://arxiv.org/pdf/2608.02745#page=6) proved optimality when one party holds a single qubit. [Sierant, Theorem 2](https://arxiv.org/pdf/2609.13106#page=3) also covers these Schmidt ranks at order two.

[Donahue](https://github.com/0thernes/nonlocal-magic-spectral-frontier) reports majorization of all sixteen squared Pauli expectations for one qubit per party. [Liu and Cui](https://arxiv.org/pdf/2609.01993#page=1) prove local minimality for integer orders at least two. For paired basis permutations, [Nistal, Theorem 1](https://conjectures.nist.al/papers/schmidt-reference-renyi/paper.pdf#page=2) gives a universal comparison exactly at those integer orders and counterexamples at every other positive order. The unrestricted order-two question is [E27](https://openquantumproblems.com/p/E27).

The curvature argument gives the minimum directly for $\alpha\ge1/2$. The majorization argument of [PC-ESP-01-A034](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A034/paper.md) covers all positive orders for these spectra, including larger registers.

## Finite checks

For each of three dimensions $d=2,4,8$, the real-frame test starts from each of the amplitude ratios $1:0$, $1:1$, $3:2$, $4:1$ and $9:7$. Six pairs of local reflections per ratio and dimension give 90 comparisons. A real vector $b$ defines the scaled reflection $x\mapsto \|b\|^2x-2b(b^Tx)$. The common factors cancel in the normalized Pauli expectations.

The computation evaluates absolute moments at integer powers one through eight. At the first power the matched frame gives a lower bound. At powers three through eight it gives an upper bound. At power two the equality follows from purity and does not test the entropy limit. The separate prefix test uses complex reflections and includes examples beyond the single-qubit case. Both tests use exact integers before normalization. The continuous optimization follows from the inequalities above.
