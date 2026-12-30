# A five-state count for flat Schmidt spectra

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A043

## Scope

Fix two finite qubit registers, each of dimension at least $r$. Vary the local orthonormal Schmidt frames of a pure state with exactly $r$ nonzero Schmidt amplitudes, all equal to $1/\sqrt r$. In the total Hilbert space of dimension $D$ take one Hermitian representative of each Pauli string modulo phase. Put
$$
 y_P=|\langle P\rangle|^2,\qquad \pi=D^{-1}\sum_P y_P^2,\qquad M_2=-\log_2\pi.
$$
Write $\pi_*$ for the maximum over frames and $\pi_{\mathrm{CB}}$ for the value with the first r binary basis labels matched on both sides. The bound proved here is
$$
 \pi_*/\pi_{\mathrm{CB}}\le172435161/100000000,\qquad
 M_2(\mathrm{CB})-\min M_2\le\log_2(172435161/100000000).
$$
It is restricted to a flat spectrum. It gives no example of a strictly positive loss. Compare [problem E27](https://openquantumproblems.com/p/E27) and [Donahue's repository](https://github.com/0thernes/nonlocal-magic-spectral-frontier) for prior work on diagonal counting and automata. No priority is claimed.

[Nie, Theorem 1.1](https://github.com/GhoulRabbit/schmidt-ordering-one-bit/blob/284f78d364387c9c07a0856637855abe99e6cb96/paper.pdf) gives $160/81$ for arbitrary spectra and a separate calculation at flat rank 43. Here the uniform estimate is restricted to flat spectra of arbitrary rank.

## Direct computation for the matched basis

Take a binary vector space with enough bits for the integers in $A=[0,r)$. Addition of labels means bitwise exclusive or. Set $B_u=A\cap(A+u)$. In the state $r^{-1/2}\sum_{x\in A}|x,x\rangle$ the Pauli translations on the two registers must agree on these bits, with all extra translation bits zero, or the expectation vanishes. The remaining absolute expectation is
$$
 r^{-1}\left|\sum_{x\in B_u}(-1)^{w\cdot x}\right|.
$$
Here $w$ is the sum of the two phase labels restricted to these bits. With $n$ bits, every $w$ occurs $D/2^n$ times, including the choices on unused qubits. Thus orthogonality of the binary characters gives
$$
 r^4\pi_{\mathrm{CB}}=N_4(r)=\sum_{u,v}|B_u\cap(B_u+v)|^2.
$$
Indeed, expanding the fourth power gives ordered quadruples in $B_u$ of sum zero, obtained by choosing two ordered pairs of common difference $v$. Equivalently the eight labels are the values of an affine function on the binary three-dimensional cube. Every such function with range in $A$ contributes once, including maps with coincident values.

The scope calculation evaluates this count by fourth powers of unnormalized Walsh transforms, divided by the group size. For $(r,q)=(43,64),(689,1024)$ put $\delta=q-r$. The auxiliary ratio

$$
\frac{2qr^4+3r^5+\delta^3r^2+2\delta^5}{5qN_4(r)}
$$

exceeds $1.899$ at both inputs. These two ratios measure the looseness of an auxiliary termwise estimate. The separate column for $3r^4/(4N_4(r))$ is smaller. They do not lower-bound the attainable physical optimum.

## A uniform upper bound using stabilizer overlap

Let $L$ be a power of two with $L\le r\le2L$. Across this cut a pure stabilizer state has flat nonzero Schmidt spectrum of power-of-two rank $R$. To see this, expand the stabilizer projector as the normalized sum of the stabilizer group. Partial trace retains exactly the subgroup trivial on the traced subsystem. The reduced matrix is proportional to the projection onto the joint eigenspace of that subgroup, whose dimension is the subsystem dimension divided by the subgroup size. The squared overlap with a flat rank-r state is at most $\min(r,R)^2/(rR)$ by the singular-value trace inequality on coefficient matrices. Consequently it is at most
$$
 F_0=\max(L/r,r/(2L)).
$$

Pauli orthogonality and purity give $\sum_P y_P=D$. Two anticommuting strings have squared expectations summing to at most one, by squaring a real linear combination of the two observables. Extend the strings with $y_P>1/2$ to a maximal commuting family $G$ modulo phase. This has D elements, since the corresponding maximal isotropic subspace of the binary symplectic space has half the ambient dimension. Its simultaneous eigenbasis consists of stabilizer states.

For measurement probabilities $p_i$ in that basis put $m=\max p_i$ and $u=(2m-1)_+^2$. Every string in $G$ has $y_P\ge u$ by separating the largest atom. Character orthogonality gives
$$
 \sum_{P\in G} y_P=D\sum_i p_i^2\le D(1+u)/2 .
$$
For $m\le1/2$ use $\sum_i p_i^2\le m$. Otherwise use $m^2+(1-m)^2$. Outside $G$ we have $y_P\le\min(1/2,1-u)$ since each outside string anticommutes with a member of G.

When $u\le1/2$, the line from $(u,0)$ to $(1,1/2)$ majorizes $(y-1/2)_+$ on $[u,1]$. Hence
$$
 \sum_P y_P(y_P-1/2)\le\sum_{P\in G}(y_P-1/2)_+
 \le\sum_{P\in G}\frac{y_P-u}{2(1-u)}\le D/4 .
$$
This gives $\pi\le3/4$. When $u>1/2$, use $y^2\le(1+u)y-u$ in $G$ and $y^2\le(1-u)y$ outside it. Summation gives $\pi\le1-u(1-u)$. Since $m\le F_0$, both cases yield $\pi_*\le1-t(1-t)$ for $t=\max(1/2,(2F_0-1)^2)$.

## Five-state recurrence and finite certificate

Read the bits of $r-1$ from the most significant end. At each bit there are sixteen affine Boolean functions on the cube. The labels whose prefix remains equal to the upper bound form an affine subspace or the empty set. Only sizes 0, 1, 2, 4 and 8 can occur. In this order let the path counts be $(a,b,c,d,e)$, initially $(0,0,0,0,1)$. On a zero bit the new counts are
$$
 (16a,8b,4c,2d,e).
$$
On a one bit they are
$$
 (16a+8b+4c+2d+e,\ 8b+8c,\ 4c+12d,\ 2d+14e,\ e).
$$
On a nonempty affine space of size $m$ there are $2m$ restricted functions, each with $8/m$ extensions. Two are constant and all others have half their values one. This proves both transitions. Sum the five terminal counts to obtain $N_4(r)$.

The ratio $N_4(r)/r^4$ is unchanged by doubling the rank, since an unconstrained last bit supplies sixteen choices. For $r/L$ in a dyadic cell $[a/p,b/p]$ with $b=a+1$, scale to make $L/p$ integral. Monotonicity gives $\pi_{\mathrm{CB}}\ge N_4(a)/b^4$ while $F_0\le\max(p/a,b/(2p))$. Compute $t$ with this latter bound and check
$$
 100000000 b^4[1-t(1-t)]\le172435161N_4(a).
$$
Start with $(p,a,b)=(1,1,2)$ and bisect an inconclusive interval into $(2p,2a,a+b)$ and $(2p,a+b,2b)$. Every step preserves coverage of the closed interval. The integer certificate visits $39283$ terminal cells, of which $39277$ use $t=1/2$, and reaches maximum depth $29$. This proves the stated bound. The less precise bound $4311/2500$ follows from the separate Node.js check, which has $611$ leaves at maximum depth $17$.

## A limit of the estimate

Take $r=179844069$ and $L=2^{27}$. Then $t=1/2$ and the recurrence gives

$$
N_4(r)=455008928643454880630089019579769.
$$

Consequently $3r^4/(4N_4(r))$ lies strictly above $1.72435160$ and at most $1.72435161$. Thus one cannot decrease the new constant by $10^{-8}$ while using the same pointwise numerator bound and the exact same denominator at every rank. This is an obstruction to that estimate only. It supplies no lower bound on the true worst-case physical loss.

## Reproduction and scope

Run the supplied Python certificate for the sharper bound. Run the two supplied Node.js programs and compare the results with the JSON files of the same stems. The scope program tests the auxiliary ratios. The flat-spectrum program compares small ranks against a direct count and checks the dyadic interval cover in integer arithmetic. For overlap and entropy conventions compare [Sierant's analysis](https://arxiv.org/abs/2609.13106). The certificate bounds a ratio. It leaves exact optimality at general flat rank undecided.
