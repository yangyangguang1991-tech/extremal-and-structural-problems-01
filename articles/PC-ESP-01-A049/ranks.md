# Exact Schmidt ranks at a prescribed leading probability

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · ESP-01 · PC-ESP-01-A049

**Abstract.** The largest excess of order-two Pauli purity over the ordered Schmidt reference at fixed leading probability is a monotone limit over exact simple ranks on minimal registers. The convergence is locally uniform. We determine the limit when the leading probability tends to zero with the rank times that probability tending to infinity. Uniform convergence on the entire feasible interval is equivalent to computational-basis optimality.

## 1. The two optimization problems

Use finite bipartite registers of qubits. Write $d$ for the product of the two local dimensions. For a unit vector $f$, let $a_i$ be its Schmidt amplitudes in nonincreasing order, and let $f^\circ=\sum_i a_i|i,i\rangle$. With one Hermitian representative per Pauli string modulo phase, put
$$
 P(f)=d^{-1}\sum_Q \langle f,Qf\rangle^4,\qquad
 E(f)=P(f)-P(f^\circ),\qquad D_*=\sup_f E(f).
$$
Orthogonality of the Pauli matrices gives $\sum_Q\langle f,Qf\rangle^2=d$. Thus $P\le1$. The ordered representative has excess zero. The assertion $D_*=0$ is [Sierant, Conjecture 1](https://arxiv.org/pdf/2609.13106#page=3), also listed as [Open Quantum Problems E27](https://openquantumproblems.com/p/E27). We study the approximation of the supremum without assuming that assertion.

Let $D(p)$ be the supremum of $E(f)$ with $a_0^2=p$, over all finite registers. For $m\ge2$ and $1/m\le p\le1$ let $B_m(p)$ be the maximum under the further restrictions of rank at most $m$ and both local dimensions equal to $d_m=2^{\lceil\log_2 m\rceil}$. The feasible set is compact by continuity of the ordered singular values, and the objective is continuous. For $1/m<p<1$ define $S_m(p)$ by taking the supremum over states of rank exactly $m$ with pairwise distinct positive amplitudes in those same dimensions.

**Theorem.** On the open feasible interval $S_m(p)=B_m(p)$. For each fixed $0<p<1$ these values increase weakly to $D(p)$ as $m$ grows. The convergence is uniform on compact subintervals of $(0,1]$ using $B_m$ at one. Moreover
$$
 p_m\longrightarrow0,\quad m p_m\longrightarrow\infty
 \quad\Longrightarrow\quad S_m(p_m)\longrightarrow D_* .
$$
Even though $D(p)\to D_*$ as $p\downarrow0$, we have
$$
 \limsup_{m\to\infty}\ \sup_{1/m<p<1}\big(D(p)-S_m(p)\big)=D_* .
$$
Thus the obstruction to uniform convergence can be detected entirely by simple spectra arbitrarily close to the flat boundary.

## 2. Density, nesting and continuity

Fix $1/m<p<1$. Pad the list of squared amplitudes to length $m$. Keep its first entry $p$. Replace the remaining entries by a small convex mixture with a strictly decreasing positive list of sum $1-p$ and largest entry below $p$. Such a list is obtained by a small arithmetic perturbation about $(1-p)/(m-1)<p$, using the constant singleton for $m=2$. Resolve any ties in the original Schmidt bases and extend the bases through the zero eigenspaces. Taking square roots gives rank exactly $m$, with all its positive amplitudes distinct. The resulting states approach the initial one, proving $S_m=B_m$ by continuity. This argument does not assert density at either endpoint.

Purity is multiplicative on tensor products by factoring the Pauli sum. Adjoining a zero qubit to either party preserves purity and preserves the ordered reference after adding leading zero bits to its labels. Hence $B_m(p)\le B_{m+1}(p)\le D(p)$. Every fixed state counted by $D(p)$ can in this manner be placed in the problem for $B_m(p)$ for all sufficiently large $m$, including states with unequal local dimensions. This proves convergence with no assumption of attainment in unbounded dimension.

To make continuity uniform in dimension, extend $P$ to density matrices by using $\operatorname{Tr}(Q\rho)$ in the fourth power. For $\rho_s=(1-s)\rho+s\sigma$ the derivative in absolute value is at most
$$
 4\left(d^{-1}\sum_Q\operatorname{Tr}(Q\rho_s)^6\right)^{1/2}
 \left(d^{-1}\sum_Q\operatorname{Tr}(Q(\rho-\sigma))^2\right)^{1/2}
 \le4\|\rho-\sigma\|_{\rm HS}.
$$
Here each expectation is at most one in modulus and the normalized sum of squares is $\operatorname{Tr}(\rho_s^2)\le1$. For pure states the Hilbert-Schmidt distance between projectors is at most $\sqrt2$ times the distance between vectors. If the bases are unchanged while the amplitude list changes from $a$ to $b$, the ordered reference changes in norm by at most $\|a-b\|_2$ by rearrangement. Consequently the change of excess is at most $8\sqrt2\|a-b\|_2$.

Let $1/m\le q<p\le1$. To reduce the leading probability from $p$ to $q$, cap the squared amplitudes at $q$. The removed mass is at most $(p-q)/p$, since $(x-q)_+\le x(p-q)/p$ for $0\le x\le p$. Redistribute it among the slots below the cap. There is enough room because $mq\ge1$. The first slot stays at $q$. Conversely, increase the first probability from $q$ to $p$ by reducing the others proportionally. In either direction the sum of the absolute probability changes is at most $2(p-q)/p$, bounding the squared distance of the amplitude lists. Thus
$$
 |B_m(p)-B_m(q)|\le16\sqrt{(p-q)/p}.
$$
Pass to the limit to obtain the same estimate for $D$. A finite mesh on each interval $[\eta,1]$ with $\eta>0$ and pointwise convergence at its nodes give uniform convergence.

## 3. What happens near zero

Fix any source $f$ and pad the local dimensions to a common power of two $r$ with zero qubits. Denote its largest squared Schmidt amplitude by $\alpha$. Given $0<p<1$, take the least power of two $R\ge1$ with $R\ge\alpha/p$. Tensor $f$ with
$$
 |\Phi_R\rangle=R^{-1/2}\sum_{j=0}^{R-1}|j,j\rangle .
$$
This state is a tensor product of Bell pairs up to the ordering of local qubits. Each pair has four Pauli expectations of modulus one and all others zero, giving purity one. The ordered Schmidt list of the product repeats each original entry $R$ times after dividing it by $\sqrt R$. The reference is therefore the tensor product of the two references, using the low bits for the new labels. The product has exactly the source excess.

Suppose $m\ge rR$. Embed the product into the minimal registers for rank $m$. Its largest probability $\alpha/R$ is at most $p$. Increase that entry to $p$ by reducing all the others proportionally, leaving the Schmidt vectors unchanged. If $\alpha/R=p$ no adjustment is needed. The sum of the absolute probability changes is at most $2p$. Section 2 gives the quantitative estimate
$$
 B_m(p)\ge E(f)-16\sqrt p .
$$
The expression is defined here since $1\le r\alpha\le rRp\le mp$. As $R<2/p$, the condition $mp\ge2r$ suffices independently of $\alpha$. For a sequence in the theorem, first hold the source fixed, then take the limit inferior and finally take the supremum over sources. The opposite inequality is immediate. The same construction with unrestricted register size gives $D(p)\to D_*$ at zero.

For the last assertion take $m$ a power of two. At $p=1/m$ there must be exactly $m$ equal nonzero probabilities. The ordered reference is the state $\Phi_m$ and already has purity one, so $B_m(1/m)=0$. Set $p_m=1/m+1/m^2$. The modulus of continuity gives
$$
 0\le S_m(p_m)=B_m(p_m)\le16/\sqrt{m+1}.
$$
Along these powers of two $D(p_m)\to D_*$. This proves the lower bound on the limit superior, and $0\le S_m(p)\le D(p)\le D_*$ gives the upper bound.

The fixed-probability conclusion strengthens the lower-limit formulation in [A049](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A049/paper.md). The present proof needs neither a tensor-product optimality hypothesis nor a solution of E27. It gives no decision on whether $D_*$ vanishes.
