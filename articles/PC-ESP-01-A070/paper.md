# Odd-dimensional occupation at two positions and the Pauli deficit

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A070

For two prescribed orthogonal vectors and an odd-dimensional space of other directions, we bound a sum of four-particle occupations. In dimension five the bound improves from $7/3$ to $2$ if one prescribed vector is a stabilizer state. Any excess over two then forces a Pauli fourth-moment deficit. The argument leaves open whether an excess occurs.

Let $P$ run over the Hermitian Pauli strings in dimension $d=2^n$, without phases. The average $\Pi=d^{-2}\sum_P P^{\otimes4}|_{\Lambda^4\mathbb C^d}$ is an orthogonal projection since fourth powers cancel the multiplication phases. We normalize wedges of orthonormal vectors to have norm one. For an ordered four-tuple $A$ of columns of an isometry $U$ set $b_A=(d/4)\|\Pi u_A\|^2$, where $u_A$ is their exterior product.

## A Pfaffian formula

Put $Q^T=\epsilon_Q Q$ and $PQP=\chi(P,Q)Q$ for Pauli labels. In the vectorization basis $\operatorname{vec}(Q)/\sqrt d$ of the doubled register, $P\otimes P$ has eigenvalue $\epsilon_P\chi(P,Q)$. Character orthogonality therefore makes the four-copy average the projection onto the vectors $\operatorname{vec}(Q)\otimes\operatorname{vec}(Q)/d$. Only skew $Q$ contribute on the antisymmetric subspace. In a unit four-fold wedge the 24 terms group into three pairings of eight terms, with common factor $8/(d\sqrt{24})$ before the Pfaffian. Complex conjugation of $Q$ changes at most a sign. Thus
$$
 b_A=\frac{2}{3d}\sum_{\epsilon_Q=-1}|\operatorname{Pf}((U^T Q U)_{A,A})|^2,\qquad
 \operatorname{Pf}(M)=M_{12}M_{34}-M_{13}M_{24}+M_{14}M_{23}.
$$
Here $T$ on a matrix denotes ordinary transpose.

## Crossing an odd subspace

Let $d\ge8$, let $x,y$ be orthogonal unit vectors and let $W$ be an $m$-plane perpendicular to both with $m$ odd. In an orthonormal basis of $W$ write $\beta=\sum_{i<j}b_{xyij}$. We prove $2\beta\le m-1/3$.

Extend the frame to a unitary $U$, starting with $x,y,W$. For each skew Pauli set
$$
 A=U^TQU=\begin{pmatrix}0&a&v^T\\-a&0&w^T\\-v&-w&C\end{pmatrix},\qquad
 J=aC-vw^T+wv^T .
$$
The matrix $A$ is skew and unitary. The entries $J_{ij}$ are the principal Pfaffians through $x,y$. If $a\ne0$, the Schur complement of the first two positions is $J/a$. Its inverse is the bottom right block of $A^\dagger$, a contraction. Thus $\|Jz\|\ge |a|\|z\|$, also true for $a=0$. The compression of $J$ to $W$ is odd and skew. A unit kernel vector there shows that the squared Frobenius norm of the block from $W$ to the remaining coordinates is at least $|a|^2$.

The skew Paulis divided by $\sqrt d$ are an orthonormal basis of the skew matrix space. The skew part of $\bar x y^\dagger$ has squared Frobenius norm $1/2$ by orthogonality. Parseval gives $\sum_{\epsilon_Q=-1}|x^TQy|^2=d/2$. Thus the occupations crossing from $W$ to the remaining coordinates sum to at least $1/3$. For any orthogonal triple in a complete frame the occupation sum over the fourth position is one, by [Sierant, Theorem 17](https://arxiv.org/pdf/2609.13106#page=29). Summing the identities for $x,y,i$ over $i\in W$ counts internal pairs twice and crossing pairs once. This proves the bound.

## Extending the quadratic form correctly

Keep $y,W$ fixed with $y\perp W$ and $\|y\|=1$. Define $\beta(x)$ for arbitrary $x$ by the same wedges with their actual norms, without normalizing them. This is a positive quadratic form $x^\dagger Mx$. The expression is invariant under basis changes within $W$ by unitarity on $\Lambda^2 W$.

For unit $x$, orthogonalize the other positions against $x$. More precisely, set $y'=P_{x^\perp}y$. If this vanishes, all terms vanish. Otherwise set $y_0=y'/\|y'\|$ and choose a basis $w_i$ of $W$ of right singular vectors of the projection onto $(\mathbb Cx+\mathbb Cy_0)^\perp$ restricted to $W$. Their images have the form $\sigma_i w_i'$ with $0\le\sigma_i\le1$ and the $w_i'$ orthonormal, completing zero directions if necessary. Now
$$
 x\wedge y\wedge w_i\wedge w_j
 =\|y'\|\sigma_i\sigma_j\, x\wedge y_0\wedge w_i'\wedge w_j'.
$$
Consequently the bound for orthogonal frames applies termwise after multiplication by factors at most one and summation over the new frame. In particular $0\preceq M\preceq(7/3)I$ for $m=5$. Projecting $x$ away from the whole space $W$ would be invalid. Each wedge uses only two of its directions.

## A stabilizer position

For a pure stabilizer unit vector $s$ we claim $\beta(s)\le\lfloor m/2\rfloor$. By the preceding reduction it suffices to treat an orthogonal frame with first vector $s$. A Clifford unitary takes $s$ to the computational origin and preserves the projection. In binary labels, the triples of distinct nonzero points $i,j,k$ with $i\oplus j\oplus k=0$ are called lines here. Together with the origin each is an affine plane. By [Sierant, equation (39)](https://arxiv.org/pdf/2609.13106#page=9) their projected wedges are mutually orthogonal with unit normalized occupation. The other coordinate four-sets through the origin have zero occupation.

Let $V=\mathbb Cy\oplus W$. For $H=V,W$ choose its unit top wedge $\omega_H$ and sample a coordinate set $S$ with probabilities $|\langle e_S,\omega_H\rangle|^2$. The probability of containing a given line is the squared norm of the projection of its coordinate wedge onto $\Lambda^3 H$. To see this, contract $\omega_H$ successively at the three labels. In coordinates its squared norm sums probabilities over containing sets. In an orthonormal basis of $H$ it sums the squared three-row minors. If $N(S)$ counts lines, the orthogonal splitting of $\Lambda^3V$ gives
$$
 \beta(s)=\mathbb E_V N-\mathbb E_W N .
$$
Putting one point into an $m$-set adds at most $h=\lfloor m/2\rfloor$ lines because each new line uses a disjoint pair of old points. Let $P_{r,k}$ retain coordinate $r$-sets containing at least $k$ lines. For $k\ge1$, choose $\omega_V=y\wedge\omega_W$. Then
$$
 P_{m+1,k+h}\omega_V=P_{m+1,k+h}(y\wedge P_{m,k}\omega_W),\qquad
 \|P_{m+1,k+h}\omega_V\|^2\le\|P_{m,k}\omega_W\|^2 .
$$
The identity holds on each retained coordinate. The norm bound uses contractivity of exterior multiplication by a unit vector. Summing tail probabilities proves the claim. This is a finite-dimensional inclusion argument related to [Lyons on determinantal probability measures](https://arxiv.org/abs/math/0204325).

## The cost of an excess in dimension five

Let $X=|x\rangle\langle x|$ with $\|x\|=1$, $s_P=\operatorname{Tr}(XP)$, $h_P=s_P^2$ and $\epsilon=1-d^{-1}\sum_Ph_P^2$. For $m=5$ and $\beta(x)=2+t>2$ we prove
$$
 \epsilon\ge3t^2/2 .
$$
We have $t\le1/3$, so assume $\epsilon<1/6$. Since $\sum_Ph_P=d$, the sum of $h_P(1-h_P)$ is $d\epsilon$. All labels with $h_P>1/2$ commute, as anticommuting expectations have sum of squares at most one. Extend the commuting labels to a maximal commuting label group $G$ of size $d$. In its joint eigenbasis let $p_j$ be the probabilities of $x$. Character orthogonality gives $\sum_jp_j^2=d^{-1}\sum_{P\in G}h_P\ge1-2\epsilon$, since each term outside $G$ satisfies $h_P\le2h_P(1-h_P)$. The largest probability $1-u$ is at least this sum. Let $s$ denote its basis state, so $u<1/3$.

Put $r=4u(1-u)$. Within $G$, $h_P\ge(1-2u)^2=1-r$. Outside $G$, $h_P\le1/2$ and anticommutation with a group element gives $h_P\le r$. The internal sum of $1-h_P$ equals the external sum of $h_P$, each equal to $d(1-\sum_j p_j^2)\ge dr/2$. Hence
$$
 \epsilon\ge r(1-r+1/2)/2,\qquad \epsilon\ge r(1-r).
$$
The first right side is at least $9/50$ on $[3/10,1]$ by concavity, so $r<3/10$ and $u<1/10$.

Use the positive contraction $A=3M/7$. Decompose $\langle x,s\rangle$ with $A$ and $I-A$ and apply Cauchy-Schwarz separately. With $p=(6+3t)/7$ and $q=\langle s,As\rangle\le6/7$ this gives
$$
 \sqrt{1-u}\le\sqrt{pq}+\sqrt{(1-p)(1-q)} .
$$
For $q<p$ the right side increases in $q$. Put $q=6/7$ and compare the angles of the two unit vectors of square roots. Since $u<1/7$, the angle $\arcsin\sqrt{6/7}+\arcsin\sqrt u$ is below $\pi/2$. Thus
$$
 \sqrt p\le\sqrt{6/7}\sqrt{1-u}+\sqrt{u/7},\qquad
 t\le(2\sqrt6/3)\sqrt{u(1-u)}-5u/3 .
$$
As $5/(2\sqrt6)>1$, we get $3t^2/2\le r(1-\sqrt u)^2\le r(1-r)$. The last comparison follows from $2\sqrt u\ge5u$ on this range.

## Loss with a spectral gap

Let $\rho=N^2$ be a density matrix with $N$ positive, leading eigenvector $x$, leading gap $\gamma=\lambda_1-\lambda_2$ and $c_P=\operatorname{Tr}(\rho P)$. For the defect $\mathcal D$ of [Sierant, equations (B14) and (B85)](https://arxiv.org/pdf/2609.13106#page=23), Theorem 14 gives
$$
 \mathcal D(N)\ge d^{-1}\Delta_d(\rho)
 \ge\frac4{d^2}\sum_{\{P,Q\}:PQ=-QP}c_P^2c_Q^2
 =d^{-1}\sum_Pc_P^2 L_P ,
$$
where $L_P=\operatorname{Tr}(\rho^2)-\operatorname{Tr}(\rho P\rho P)=d^{-1}\sum_Q(1-\chi(P,Q))c_Q^2$. The sum uses unordered pairs. In an eigenbasis of $\rho$,
$$
 L_P=\tfrac12\sum_{ij}(\lambda_i-\lambda_j)^2|P_{ij}|^2\ge\gamma^2(1-s_P^2).
$$
Furthermore $s_P^2=\operatorname{Tr}(XPXP)=d^{-1}\sum_Q\chi(P,Q)s_Q^2$. Interchanging the two label sums gives
$$
 d^{-1}\sum_P c_P^2(1-s_P^2)=d^{-1}\sum_P s_P^2 L_P\ge\gamma^2\epsilon .
$$
Combining both gap bounds proves $\mathcal D(N)\ge\gamma^4\epsilon\ge3\gamma^4t^2/2$. A zero gap gives no positive lower bound.

## Reproduction

The accompanying integer test checks skew compressions, four-by-four Pfaffians and selected spectra. It compares Pauli and exterior expressions on common frames and tests additional rectangular frames. A matrix scale factor $D$ enters a fourth moment as $D^4$, whereas scaling the amplitude matrix by $D$ changes the corresponding fourth moment of its squared matrix by $D^8$. The finite samples do not establish existence of a frame with positive excess.
