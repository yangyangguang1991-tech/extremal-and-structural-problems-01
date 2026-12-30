# Cosine families of elegant joint measurements on odd numbers of qubits

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A246

A conditional choice of two parities produces an affine phase path from the prescribed elegant joint measurement for every odd $n\ge5$. All one-site Bloch vectors scale by $\cos(\pi\tau/2)$ for $0\le\tau\le1$. Among all real affine paths with this law the lowest endpoint level in the diagonal Clifford hierarchy is three for odd $n\ge5$. We also determine the local dimension for every $n\ge4$.

## The measurement model

Use the circuit of [Pauwels and Gisin, equations (2) and (3)](https://arxiv.org/pdf/2607.16020v2#page=2). A real phase table $f$ on $\{0,1\}^n$ acts diagonally by $D_f|z\rangle=i^{f(z)}|z\rangle$, with $i^u=\exp(i\pi u/2)$. Form the seed

$$
 |\psi_f\rangle=S H_n D_f |+\rangle^{\otimes n},
 \qquad S=\operatorname{CNOT}_{2\to1}\cdots\operatorname{CNOT}_{n\to n-1}.
$$

The rightmost factor acts first, $H_n$ is a Hadamard on the last site and $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. The measurement is the orbit under

$$
 \mathcal G_n=\langle Z_j Z_{j+1}\ (1\le j<n),\ X^{\otimes n}\rangle .
$$

Conjugation back through $SH_n$ gives the individual $Z_j$, since $S$ replaces the bits by their suffix parities. Equal input moduli make the orbit orthonormal by character orthogonality. Each site sees all four Pauli actions modulo scalar phase, so the three Bloch coordinates admit all even sign flips. The condition that all $3n$ coordinates have the same absolute value gives regular tetrahedra of common radius when nonzero. We also allow the limiting case when every one-site marginal is $I/2$. All site labels and Pauli axes are fixed. Overall phase is removed by setting $f(0)=0$.

## The question and prior results

[Pauwels and Gisin](https://doi.org/10.1103/z4gv-ppkv) gave the base point in closed form for all $n$ and a tunable family for even $n$. Their [Section IV.C](https://arxiv.org/pdf/2607.16020v2#page=5) reports a locally isolated three-qubit point and asks about an odd family. Their [conclusion](https://arxiv.org/pdf/2607.16020v2#page=6) singles out five qubits. Their obstruction concerns a support defined by making selected input bits vanish. Our supports permit a conditional parity test. The [original measurement](https://doi.org/10.1103/hm9n-mkb3), the [general orbit construction](https://doi.org/10.1103/ltz4-vx18) and the numerical ranks in small dimensions are prior work. In Section V, equation (18), Pauwels and Gisin derive the dimension $2^n-3n$ conditional on full row rank and give numerical evidence in Table I. We prove the rank hypothesis for every $n\ge4$ and compute the dimension at fixed radius as well.

## Signed flip formula

The specified base point is $f_0(z)=\operatorname{wt}(z)-1+\mathbf1_{\{0\}}(z)$, where weight counts ones. Expanding $\prod_j(1-z_j)$ gives the elementary symmetric expression in the original theorem. Write $f=f_0+2\phi/\pi$ with $\phi_0=0$. After removing a scalar, absorb $P=\operatorname{diag}(1,i)$ on every site into $W=SH_nP^{\otimes n}$. The equal-modulus input to $W$ has phases $R_0=i$, $R_z=e^{i\phi_z}$ for $z\ne0$.

Use binary unit vectors $e_j$, $r_j=e_j+\cdots+e_n$ and $\chi_h(z)=(-1)^{h\cdot z}$. Mask addition is over $\mathbb F_2$. For an observable $A$, let $W^\dagger A W|z\rangle=\kappa\chi_h(z)|z+m\rangle$. Then

$$
 \langle A\rangle=2^{-n}\kappa\sum_z\chi_h(z)\overline{R_{z+m}}R_z .
$$

The masks and phases are

$$
 \begin{array}{c|ccc}
 A&m&h&\kappa\\ \hline
 Z_j&e_n&r_j&-i\\
 X_1&e_1&e_1&-i\\
 Y_1&e_1+e_n&r_2&-i\\
 X_j&e_{j-1}+e_j&e_{j-1}+e_j&-1\\
 Y_j&e_{j-1}+e_j+e_n&e_{j-1}+r_{j+1}&-1\\
 X_n&e_{n-1}&e_{n-1}+e_n&-i\\
 Y_n&e_{n-1}+e_n&e_{n-1}&i
 \end{array}
$$

The unqualified $X_j,Y_j$ rows are for $2\le j<n$. Indeed $S^\dagger Z_j S=\prod_{k\ge j}Z_k$ and $S^\dagger X_j S=X_{j-1}X_j$ with $X_0=I$. Now use $H_n$, $P^\dagger XP=-Y$, $P^\dagger ZP=Z$ and $Y=iXZ$. At the base point all expectations are $2^{1-n}$ except $Y_n$, whose sign is reversed.

## The path

For even $n$ let $g=z_2\oplus z_4\oplus\cdots\oplus z_{n-2}$, with empty parity zero. For odd $n\ge5$ use

$$
 E=\bigoplus_{j=2,4,\ldots,n-3}z_j,\quad
 O=\bigoplus_{j=3,5,\ldots,n-2}z_j,\quad t=z_{n-1},
 \qquad g=(1-t)E+tO .
$$

Thus $g=(1-z_4)z_2+z_4z_3$ at five sites. With $\theta=\pi\tau/2$ use

$$
 f_\tau=f_0+\tau(1-g-\mathbf1_{\{0\}})
        =(1-\tau)f_0+\tau(\operatorname{wt}-g).
$$

We prove that the Bloch vector at site $j$ is $2^{1-n}\cos\theta$ times $(1,1,1)$ for $j<n$ and $(1,-1,1)$ for $j=n$. In particular all one-site marginals are maximally mixed at $\tau=1$.

## A necessary and sufficient test

For any set $\mathcal H$ containing zero take $\phi_z=\theta\mathbf1_{\mathcal H}(z)$ for $z\ne0$. The cosine law for every $\theta$ holds precisely when the following test holds on every row of the mask table,

$$
 \begin{array}{c|c|c}
 h\cdot m&\text{membership}&\text{balance}\\ \hline
 1&m\in\mathcal H&\sum_{z\in\mathcal H}\chi_h(z)=0\\
 0&m\notin\mathcal H&\sum_{z\in\mathcal H,\ z+m\notin\mathcal H}\chi_h(z)=0 .
 \end{array}
$$

Group the summands into unordered pairs $\{z,z+m\}$. In the first row their characters are opposite. The special pair $\{0,m\}$ contributes $2i\cos\theta$ if $m\in\mathcal H$, and $2i$ otherwise, before the common prefactor. Other pairs contribute only when crossing the boundary, with value $2i\sin\theta$ times the inside character. This proves the first test since internal pairs cancel in the character sum.

In the second row the characters agree. Membership of $m$ would give $2\sin\theta$ from the special pair, while the other terms have only constant and cosine parts. With $m$ excluded the special pair contributes zero. At zero angle the remaining sum is $-2$ by character orthogonality. To get $-2\cos\theta$ the remaining crossing pairs must have inside character sum $-1$. Restoring the inside vertex zero gives precisely the stated balance.

## Verification in all dimensions

Take $\mathcal H=\{g=0\}$. Membership is independent of the first and last bits. For even $n$ the penultimate bit is free as well. For odd $n$ both branches of $t$ have equal size. All flips in the first test belong to $\mathcal H$ and the character either uses a free first or last bit, or is the sign of the penultimate bit. At $n=2$ the whole cube works.

In the second test the two flips at an interior site differ only in the free last bit. For even $n$ exactly one of the adjacent bits enters the parity. For odd $n$ up to $j=n-2$ the flip itself has $t=0$ and $E=1$, and at $j=n-1$ it has $t=1$ and $O=1$. Thus every required flip lies outside. The $Y_j$ balances follow from the last bit. For $X_j$ in even dimension every inside vertex crosses, and the character uses a free odd bit.

For odd dimension the $X_2$ balance follows from the first bit. For $3\le j\le n-2$ the flip toggles both parities. All inside vertices cross and at fixed $t$ the character uses a bit absent from the active parity. For $j=n-1$ the flip toggles $t,O$ and preserves $E$. The inside crossing vertices have $(t,E,O)=(0,0,0)$ or $(1,1,0)$. Flipping $z_{n-1}$ and $z_2$ interchanges the classes and reverses the character. This completes the proof.

## Differential at the prescribed point

For later use divide each expectation by its signed value at the base point. Its derivative there in a phase direction $v$ with $v_0=0$ is

$$
 \begin{cases}
 \sum_z\chi_h(z)v_z+v_m & h\cdot m=1,\\
 -v_m & h\cdot m=0 .
 \end{cases}
$$

Indeed the pair $\{0,m\}$ has zero derivative in the first case, leaving the character sum with $\chi_h(m)v_m=-v_m$ removed. Only this pair contributes in the second case.

## Endpoint level for arbitrary straight cosine paths

Let $f_\tau=f_0+\tau d$ be any real affine path with $d_0=0$ and the same cosine law. In each row with $h\cdot m=1$ the entire even part in $\theta$ comes from $\{0,m\}$, and after normalization it is $\cos(d_m\theta)$. Hence $|d_m|=1$. For $h\cdot m=0$ the only odd term comes from that pair and is a nonzero multiple of $\sin(d_m\theta)$, so $d_m=0$. The identities extend from a nonempty parameter interval by real analyticity.

By the [diagonal hierarchy characterization of Cui, Gottesman and Krishna, Theorem 3](https://arxiv.org/abs/1608.06596), a multilinear phase term of degree $s$ with reduced denominator $2^m$ in turns contributes level $s+m-1$, ignoring integer turns. See also [Pauwels and Gisin, equation (4)](https://arxiv.org/pdf/2607.16020v2#page=2). A Clifford endpoint would have an integer table in quarter turns with affine reduction modulo two. At $e_1$ and $e_{n-1}$ that reduction is one since the corresponding slopes have modulus one. At $e_{j-1}+e_j$, $2\le j<n$, it is also one, now since the slope is zero. Its values on the units would therefore alternate from one, impossible for odd $n$ because $n-1$ is even. This argument allows arbitrary real slopes.

For our endpoint the quarter-turn polynomial is $\operatorname{wt}-g$. The parity of a set of bits expands as $(1-\prod(1-2z_j))/2$. Modulo four it has only linear terms and even quadratic coefficients. Thus even $n$ gives exactly level two, as the coefficient of $z_1$ is odd. For odd $n$ multiplication by the selector adds at most one level, and the coefficient of $tz_2$ is odd, giving exactly level three.

There is also a universal lower bound at interior dyadic parameters. For the $Z_1$ row we have $h=(1,\ldots,1)$ and $m=e_n$. The derivative of the cosine vanishes at zero. The derivative identity gives $\sum_z(-1)^{\operatorname{wt}(z)}d_z=-d_{e_n}=\pm1$. By Boolean inversion the coefficient of the full monomial in $d$ is therefore $\pm1$. Its coefficient in $f_0$ is $(-1)^n$. At $\tau=a/2^r$ with $a$ odd and $r\ge1$, the full coefficient in turns has exact denominator $2^{r+2}$. Any finite hierarchy level must be at least $n+r+1$, attained by our integer-slope path. A nondyadic $\tau$ precludes every finite level already at $e_n$. These are levels of diagonal gates, without a claim about physical implementation cost.

## Local dimension

Use the $2^n-1$ independent phase increments, equivalent to multilinear coefficients by Boolean interpolation. We show that the $3n$ signed derivative rows have full rank for $n\ge4$. In suffix coordinates $b_j=z_j\oplus\cdots\oplus z_n$ all point masses occur at the units, their complements or the all-ones vector. Among the first type of rows, the $Z_j$ characters become the singletons $j$. The $X_1,Y_n$ characters are the pairs $12,(n-1)n$, and $Y_1,X_n$ repeat the singletons $2,n-1$.

For $n\ge5$ examine any relation on columns of weights $2$ through $n-2$, where no point mass occurs. Sum and difference on complementary columns separate the pair characters from the singletons. The aggregate singleton coefficients satisfy $\sum_i c_i-2c_j-2c_k=0$ for every distinct $j,k$. Thus they are equal and vanish since $n>4$. The two pair characters are independent on the supports $\{1,3\}$ and $\{1,n\}$. Only the repeated singleton coefficients can still cancel. The point masses of $Y_1,X_n$ at the complements of $e_1,e_n$ force those coefficients to vanish. The remaining second-type rows are distinct point masses, proving independence.

For $n=4$ order the rows as $X_1,Y_1,Z_1,\ldots,X_n,Y_n,Z_n$ and index columns by $\sum_j 2^{j-1}z_j$. The minor on columns $1,\ldots,11,14$ has determinant $32$. Thus the signed Jacobian has full row rank in this case too. Near the base point all normalized expectations remain positive. Equating them gives rank $3n-1$ and fixing the radius imposes one more independent equation. The implicit function theorem gives

$$
 \dim\mathcal M_n=2^n-3n,\qquad
 \dim\mathcal M_n(r_{\rm base})=2^n-3n-1 .
$$

There is no quotient by local unitary equivalence. For $n=3$, keep the same ordering and subtract the first row from every subsequent row. The first seven differences on columns $1,\ldots,7$ have determinant $4$. The inverse function theorem applied to these differences gives the known local isolation.

## Reproduction

Run **node 150-verify.cjs** in the code directory. The circuit check uses Gaussian integers at $1,i,-1,-i$ for $n=2$ and $4\le n\le14$. Binary perturbations have only frequencies zero and one up to sign, so the four tests suffice for these sizes. Enumerating all binary slopes with $d_0=0$ by the balance test gives $1,0,3,54$ at $n=2,3,4,5$. The full and difference ranks modulo 101 at $n=2,\ldots,6$ are $(2,2),(7,7),(12,11),(15,14),(18,17)$. In the code site $j$ has bit value $2^{j-1}$. Only full row or column ranks are used to infer real rank.
