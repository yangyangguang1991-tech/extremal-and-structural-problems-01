# A two-probability bound for flat Schmidt spectra

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-A043](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/articles/PC-ESP-01-A043) · Question 011

## 1. A bound for the loss of stabilizer entropy

Let a pure state on two finite qubit registers have exactly $r$ nonzero Schmidt amplitudes, each equal to $1/\sqrt r$. The registers may have unequal dimensions. Write $D$ for their product and take one Hermitian representative $P$ of each Pauli class modulo phase. Define

$$
 y_P=|\langle P\rangle|^2,\qquad
 \pi=\frac{1}{D}\sum_P y_P^2,\qquad M_2=-\log_2\pi.
$$

Write $\pi_*$ for the largest purity obtained by varying the local Schmidt frames. The computational-basis representative matches the first $r$ binary labels in the two registers. Write $\pi_{\rm CB}$ for its purity.

**Theorem.** For every such rank and every pair of allowed register sizes,

$$
 1\le\frac{\pi_*}{\pi_{\rm CB}}\le\frac{83}{50},
 \qquad
 0\le M_2({\rm CB})-\min M_2\le\log_2(83/50).
$$

In a stabilizer eigenbasis selected by the large Pauli expectations, the two largest outcome probabilities obey an additional constraint. It follows by taking four relative phases of balanced superpositions of the two associated basis vectors. This tightens the numerator bound of [the five-state calculation](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A043/paper.md). For the denominator we give a recursion by faces of an affine cube. Two different integer certificates cover the resulting continuum of rank ratios.

The conventions follow [Sierant](https://arxiv.org/abs/2609.13106). See [the E27 problem and literature guide](https://openquantumproblems.com/p/E27) for the optimization question and related bounds, including work by Wang and Donahue. For affine counts and finite automata see [Donahue's repository](https://github.com/0thernes/nonlocal-magic-spectral-frontier). No priority claim is made for these ingredients. The theorem leaves open whether the ratio can exceed one. It concerns only flat nonzero spectra.

## 2. Two atoms of one measurement

The result for $r=1$ follows from $\pi\le1$ and a computational-basis product state. For $r\ge2$ choose a power of two $L$ with $L\le r\le2L$ and set

$$
 F_0=\max\{L/r,r/(2L)\}.
$$

A stabilizer projector is the normalized sum of its signed stabilizers. Tracing out the second register keeps only the subgroup with trivial second component. The reduced state is a scalar multiple of its common eigenspace projector. The dimension of this eigenspace is the first register dimension divided by the subgroup size, by taking the trace. The nonzero Schmidt amplitudes of a pure stabilizer state are therefore equal, with rank $R$ a power of two. By the singular-value trace inequality for the coefficient matrices, its squared overlap with our state is at most $\min(r,R)^2/(rR)\le F_0$.

For anticommuting Pauli observables $A,B$, squaring $\langle A\rangle A+\langle B\rangle B$ and comparing its expectation with its norm gives $y_A+y_B\le1$. Consequently the classes with $y_P>1/2$ commute. Extend them to a maximal commuting family $G$ modulo phase. Indeed the binary labels with the symplectic commutator form span an isotropic subspace that extends to a Lagrangian. Hence $|G|=D$. Choose commuting Hermitian generators and their products as representatives. The joint eigenbasis consists of stabilizer states.

Let $m\ge n$ be the two largest probabilities in this basis. For any two different eigenvectors, the ratios of their signs form a nontrivial character of $G$. Its kernel gives common signed stabilizers for their two-dimensional span. Their joint eigenspace has dimension exactly two by the trace computation. Nondegeneracy of the commutator form supplies a Hermitian Pauli $A$ that switches the two lines and commutes with the kernel. Choose the phases so that $A$ exchanges the vectors. Some $B\in G$ acts diagonally with opposite signs and anticommutes with $A$. The two eigenbases of $A$ and $iAB$ in the span give four stabilizer states, since each adds one independent commuting generator to the kernel.

Their balanced superpositions have relative phases $1,-1,i,-i$. One phase is within 45 degrees of the maximizing phase, so that for any $F\in[F_0,1]$,

$$
 m+n+\sqrt{2mn}\le 2F,\qquad
 n\le 2F-\sqrt{m(4F-m)} .
$$

The second inequality follows by solving a quadratic in $\sqrt n$. In particular $m\le F$.

## 3. Bounding the purity

Write $v$ for the sum of the squared probabilities in the joint eigenbasis of $G$. The largest probability is $m$ and the remaining ones are at most $n$, with sum $1-m$. Thus

$$
 v\le\min\{m,m^2+(1-m)n\},\qquad
 n\le\min\{m,1-m,2F-\sqrt{m(4F-m)}\}.
$$

Set $u=\max(0,2m-1)^2$ and $q=\min(1/2,1-u)$. Each observable in $G$ has $y_P\ge u$ by isolating the largest signed summand. An observable outside $G$ has $y_P\le1/2$ by construction. It anticommutes with some member of $G$ by maximality, which gives the further bound $y_P\le1-u$. Therefore $y_P\le q$ outside the family.

Orthogonality of the signs of the joint eigenvectors is character orthogonality on $G$. It gives $\sum_{P\in G}y_P=Dv$. On the full Pauli basis the expansion of the rank-one density matrix and its unit Hilbert-Schmidt norm give $\sum_P y_P=D$. For $u\le y\le1$ the chord bound is $y^2\le(1+u)y-u$, while for $0\le y\le q$ we have $y^2\le qy$. Summing over the two parts yields

$$
 \pi\le (1+u)v-u+q(1-v)
      = v+(q-u)(1-v).
$$

On the unit square the last expression, with $q=\min(1/2,1-u)$, is increasing in $v$ and decreasing in $u$ in the weak sense. This also proves the elementary upper bound $\pi\le1$ used at rank one, which follows directly from $y_P^2\le y_P$.

For an interval $l\le m\le h\le F$, the function $m(4F-m)$ is increasing there. Hence an upper bound for $n$ is

$$
 B=\min\{h,1-l,2F-\sqrt{l(4F-l)}\}.
$$

One may round the square root down. Set $u_0=\max(0,2l-1)^2$. Two valid upper bounds for $v$ are $\min(h,h^2+(1-l)B)$ and $h^2+(1-h)B$. For the latter use $(h-m)(h+m-B)\ge0$ since $B\le h$. Substitution of either bound with $u_0$ in the purity inequality gives a uniform bound on the interval.

## 4. The exact denominator

Work over a binary vector space of dimension $b$ with $2^b\ge r$, using enough bits to label $A=[0,r)$ inside each register. A Pauli string acting on the matched state has zero expectation unless the active translations coincide, with no translation on unused bits. Write $s$ for the common translation and set $B_s=A\cap(A+s)$. Up to a phase, the expectation is

$$
 r^{-1}\sum_{x\in B_s}(-1)^{w\cdot x},
$$

where $w$ combines the two active phase labels. Each $w$ has $D/2^b$ preimages because the map onto the combined phase label is surjective. Expanding the fourth power and summing over $w$ counts ordered quadruples in $B_s$ of binary sum zero. They are the values of affine maps from a binary square. Adding the translation $s$ gives precisely the affine maps from a binary three-dimensional cube to $A$, without an injectivity restriction. Thus if $C(r)$ counts those cubes, then $\pi_{\rm CB}=C(r)/r^4$.

Let $S(r)$ count the affine squares. For $r=L+x$ with $0\le x<L$, inspect the leading bit of the output. If constant zero the remaining choices are arbitrary affine maps into $L$ labels. If constant one the low bits must land in $[0,x)$. For a nonconstant bit the high half of the domain is an affine hyperplane. Specify any allowed affine map on that hyperplane and an arbitrary low label at one point outside it. This determines the whole map. The six nonconstant affine bits on a square and fourteen on a cube give

$$
\begin{aligned}
 S(L+x)&=L^3+S(x)+6Lx^2,\\
 C(L+x)&=L^4+C(x)+14L S(x),\qquad S(0)=C(0)=0.
\end{aligned}
$$

Doubling the rank gives $C(2r)=16C(r)$ by leaving the final bit free. On a dyadic interval $a/p\le r/L\le b/p$, $b=a+1$, scale $r,L$ together by a power of two until $p$ divides $L$. The normalized count and $F_0$ are unchanged. Monotonicity of $C$ now gives

$$
 \pi_{\rm CB}\ge C(a)/b^4,\qquad F_0\le\max(p/a,b/(2p)).
$$

This scaling only compares two scalar expressions. It requires no conjecture about the effect of enlarging the physical registers.

## 5. Two integer certificates

For each proposed overlap bound $F$ the program first bounds the purity uniformly in $m\in[0,F]$ by Section 3. On a rank interval $[a/p,b/p]$ use the first tabulated $F$ at least $\max(p/a,b/(2p))$, and call its purity bound $U$. Accept this rank interval if

$$
 50\,U b^4\le83\, C(a).
$$

Otherwise split into $[2a/(2p),(a+b)/(2p)]$ and $[(a+b)/(2p),2b/(2p)]$. Start with $[1,2]$. Every fraction in the acceptance test is cleared by positive denominators. Both children are required, with their common endpoint retained.

**Uniform probability intervals.** The [Python certificate](Flat-overlap.py) uses 33 overlap bounds in thousandths and probability endpoints $i/64000$. On each closed interval it rounds the square root in Section 3 down to a multiple of $1/64000$ by an integer square root. It uses the first upper bound for $v$ and takes the largest resulting rational value. There are 1687616 probability intervals. Counting the cubes by faces gives 195 accepted rank intervals at depth at most 15. The [output](Flat-overlap.txt) also includes separate tests of the earlier estimate.

**Adaptive probability intervals.** The [JavaScript certificate](Flat-cross.cjs) specifies 38 pairs of overlap bounds in thousandths and purity bounds in millionths. Each proposed purity is independently checked by splitting $[0,F]$, starting at denominator 1000 and doubling it at each split. Use the second upper bound for $v$, with integer square roots rounded down at the current denominator. The [output](Flat-cross.txt) records 8242 accepted probability intervals at depth at most 16. This program uses a different count of cubes.

Read the bits of $r-1$ from the most significant end. The points of the cube still tied with the prescribed prefix form an affine subspace or the empty set. Their possible counts are $0,1,2,4,8$, initially eight. For a nonempty tied set of size $j$ each of its $2j$ affine Boolean functions has $8/j$ extensions. A zero bit permits only the constant zero restriction. For a one bit the constant restrictions leave zero or $j$ ties, and the other restrictions leave $j/2$. An empty set has sixteen continuations. Summing the five terminal counts gives $C(r)$. This check accepts 222 rank intervals at depth at most 15. Each certificate proves the claimed bound by itself.
