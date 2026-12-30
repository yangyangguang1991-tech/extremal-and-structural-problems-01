# Fourth-power loss and diagonal vertices of affine cubes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A051

**Abstract.** For a positive matrix indexed by a qubit register, we compare the stabilizer purity of its vectorization with that of the diagonal. A sharp trace loss controls two off-diagonal moments. Grouping cube maps by their diagonal preimages gives a dimension-free bound with coefficient 3.20943 and a refinement separating one large diagonal entry. The benchmark in this comparison uses the actual diagonal. Comparing the ordered eigenvalues requires the extra argument of [companion note PC-ESP-01-A052](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A052/paper.md).

## The affine cube sum

On a qubit register with binary labels $V=\mathbb F_2^n$ let $d=2^n$. Order labels as binary integers and use $+$ for binary vector addition. With one Hermitian Pauli per label, put

$$
 \pi(f)=d^{-1}\sum_P\langle f,Pf\rangle^4,\qquad
 F(a)=\sum_{x,u,v,w\in V}\ \prod_{\epsilon\in\mathbb F_2^3}
 a_{x+\epsilon_1u+\epsilon_2v+\epsilon_3w}.
$$

For complex $f$ and $a_x=|f_x|$ we have $\pi(f)\le F(a)$, with equality for nonnegative real $f$. Indeed a Pauli is a shift $w$ times a character up to a fourth root of unity. In the expansion, summing the characters retains only ordered input labels summing to zero. They have a unique description $x,x+u,x+v,x+u+v$ with corresponding output labels translated by $w$. Take absolute values term by term. Normalization divides by $(\sum a_x^2)^4$.

Let $\mathcal P,\mathcal C$ be the affine subspaces of dimensions two and three. Grouping maps from the three-dimensional binary cube by their images gives

$$
 F(a)=\sum_i a_i^8+14\sum_{i<j}a_i^4 a_j^4+
 168\sum_{P\in\mathcal P}\prod_{i\in P}a_i^2+
 1344\sum_{C\in\mathcal C}\prod_{i\in C}a_i .
$$

A fixed image of dimension $k$ has $2^k\prod_{j=0}^{k-1}(8-2^j)$ surjections onto it, by choosing independent coordinate forms and an origin. Each point is hit $2^{3-k}$ times. Embedding linearly into a larger register and setting all other coordinates to zero preserves $F$. In particular it gives the purity of the nonnegative matching with coefficients $a_i$ on $|i\rangle|i\rangle$.

The role of positive matrix vectorization in [problem E27](https://openquantumproblems.com/p/E27) follows from [Sierant's Lemma 1](https://arxiv.org/pdf/2609.13106). We use the affine expansion of [companion note PC-ESP-01-A046](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A046/paper.md).

## A sharp fourth-power loss

Let $B$ be any finite positive semidefinite matrix. Put $a_i=B_{ii}$, $R_i=\sum_{j\ne i}|B_{ij}|^2$, $D=\operatorname{Tr}B^4-\sum a_i^4$, $L_B=\sum_{i\ne j}|B_{ij}|^4$, $U_B^2=\sum R_i$ and $h_B=\operatorname{Tr}B$. We claim

$$
 D\ge7L_B,\qquad U_B^6\le h_B^2(D-6L_B).
$$

Set $X=\sum a_i^2R_i$, $Z=\sum R_i^2$ and $Y=\sum_{a_i>0}R_i^3/a_i^2$. Zero diagonal entries force zero rows. In the spectral measure of coordinate $i$, Hölder gives $(B^2)_{ii}^3\le a_i^2(B^4)_{ii}$ by writing $\lambda^2=\lambda^{2/3}(\lambda^4)^{1/3}$. Expand $(a_i^2+R_i)^3$ to get $D\ge3X+3Z+Y$.

By positivity $|B_{ij}|^2\le(a_i^2+a_j^2)/2$, giving $X\ge L_B$. Also $Z\ge L_B$ and $Z^2\le XY$. If $L_B>0$ we obtain $D\ge3X+3L_B+L_B^2/X\ge7L_B$. Finally $U_B^6\le h_B^2Y$ by Hölder and $Y\le D-6L_B$. Both statements are immediate for $L_B=0$. A direct sum of equal positive multiples of the all-ones two-by-two matrix attains both bounds. Thus seven is sharp, and with the prefactor one the subtraction coefficient six cannot be increased.

## Four off-diagonal counts

Let $N$ be a positive semidefinite matrix indexed by binary labels. Write $G(N)=\pi(\operatorname{vec} N)$, $a_i=N_{ii}$, $h=\sum_i a_i$, and extend $a$ to the product group by zero outside the diagonal $K$. Set $e_{ij}=|N_{ij}|\mathbf1_{i\ne j}$, $U^2=\sum e_{ij}^2$ and $L=\sum e_{ij}^4$. Taking magnitudes gives $G(N)\le F(a+e)$.

For any such nonnegative arrays supported on and off the diagonal, the preimage of $K$ under an affine cube map is empty or an affine subspace. Hence

$$
 F(a+\tau e)-F(a)=\tau^4 C_4+\tau^6 C_6+\tau^7 C_7+\tau^8 C_8 .
$$

The index counts domain vertices, even when some images coincide. With $E(a)=\sum_{x,u,v}a_x a_{x+u}a_{x+v}a_{x+u+v}$, we have

$$
 \begin{aligned}
 C_4&\le14 E(a)L,\qquad E(a)\le h^2\|a\|_2^2,\\
 C_6&\le28h^2 U^2L,\qquad C_7\le8h U^5\sqrt L,\qquad C_8\le U^8.
 \end{aligned}
$$

For four off-diagonal positions, choose the diagonal plane in fourteen ways. Given the four images $x,x+u,x+v,x+u+v$, the other plane uses $y,y+u,y+v,y+u+v$. Hölder bounds the sum over $y$ by $L$. Fixing two vertices in the first plane and using Cauchy–Schwarz on the other two proves the bound on $E(a)$.

For six, the two diagonal vertices have 28 choices. Give them images $x,y$ with $z=x+y$. Along this direction the other six positions form three pairs with starting images $u,v,x+u+v$ and difference $z$. Write $f_z(u)=e_u e_{u+z}$. The sum for those pairs is at most

$$
 \sum_{u,v}f_z(u)f_z(v)f_z(x+u+v)\le\|f_z\|_1\|f_z\|_2^2\le U^2 L
$$

by Cauchy–Schwarz, including $x=y$. Sum with weights $a_xa_y$.

For seven, fix the single diagonal vertex and its image $x$. Put $b_z=e_{x+z}$. The sum over the remaining images obeys

$$
 \sum_{u,v,w}b_u b_v b_w b_{u+v} b_{u+w} b_{v+w} b_{u+v+w}
 \le U^5\sqrt L .
$$

Split off the first three factors for Cauchy–Schwarz. Their squared sum is $U^6$. In the other sum substitute independent coordinates $p=u+w,q=v+w,l=u+v+w$. It gives $U^2\sum_{p,q}b_{p+q}^2b_p^2b_q^2\le U^4 L$. There are eight choices of the designated vertex.

For eight, the four vectors of Hamming weight at most one and their complement form two affine bases. Images on either basis can be prescribed independently within that basis. Cauchy–Schwarz gives $C_8=F(e)\le U^8$. In the same way $F(a+e)\le(\|a\|_2^2+U^2)^4$.

## A dimension-free consequence

Write $D_N=\operatorname{Tr}N^4-\sum a_i^4$, $H=\|N\|_{\rm F}$. If $L=0$ there is no excess. Otherwise let $p=U^2/H^2\in(0,1]$ and $y=\sqrt{D_N/L-6}\ge1$. The fourth-power bound gives $U^3\le hy\sqrt L$. Inserting it for $C_7,C_8$ and using $H^8=H^2U^6/p^3$ as a second bound gives

$$
 \frac{G(N)-F(a)}{h^2H^2L}\le
 \min\{14+(14+8y+y^2)p,\,y^2/p^3\}.
$$

We show the minimum is at most $c(6+y^2)$ with $c=3.20943$. This gives

$$
 G(N)-F(a)\le 3.20943\,h^2\|N\|_{\rm F}^2D_N .
$$

Here and below finite decimals are exact. We give the polynomial sign test so the numerical constant can be checked without maximizing over $p$.

## A polynomial sign test

Let $V$ be a quadratic polynomial in $y$ and $Z>0$ a constant. Put $b=14+8y+y^2$. To show $Z\min(14+bp,y^2/p^3)<V$ it suffices that for $y\ge1$

$$
 V-14Z>0,\qquad V(V-14Z)^3-y^2 b^3 Z^4>0 .
$$

For $p<(V-14Z)/(bZ)$ use the increasing term, and otherwise use the decreasing term. Each polynomial has degree at most eight. To verify signs, put $x=y-1$ and recover power coefficients from the values at $x=0,\ldots,8$ by Newton interpolation. Specifically, multiply the initial forward difference of order $j$ by $\binom{x}{j}$ and sum. The coefficients of $V-14Z$ are nonnegative with positive constant. The second polynomial has positive coefficients after substituting $x=1+u$ for $u\ge0$.

For $0\le x\le1$ replace each $x^k$ by Bernstein coefficients $\binom jk/\binom8k$ at positions $j=0,\ldots,8$. If all coefficients are positive, positivity follows from the nonnegative basis with sum one. Otherwise bisect. Replacing each adjacent pair by its arithmetic mean repeatedly gives a triangle of rows. The left edge from top to bottom and the right edge from bottom to top give the two new coefficient lists. This follows by substituting $x=u/2$ and $x=(1+u)/2$ in the Bernstein basis. The standard-library program **trace-bounds.py** performs all these operations with rational numbers and stops with an error on an unresolved interval.

For $V=3.20943(6+y^2)$ and $Z=1$ the check on $[0,1]$ uses seven terminal intervals, reaching depth six. A simpler weaker coefficient $13/4$ gives, after multiplying the second polynomial by $4^4$, the following coefficients in increasing order of degree in $x$.

$$
 (786873,-482424,435516,3371032,4374494,2691736,1005996,220296,28305).
$$

The first three form a positive quadratic with negative discriminant. The remaining coefficients are positive. Neither comparison asserts that the dimension-free coefficient is optimal.

## Separating the origin

Write

$$
 N=\begin{pmatrix}s&v^\dagger\\v&B\end{pmatrix},\quad
 T=\operatorname{Tr}B,\quad A^2=\sum_{i>0}a_i^2,\quad W^2=A^2+U^2 .
$$

Put $D=\operatorname{Tr}B^4-\sum_{i>0}a_i^4$, choose $\delta\ge\|v\|_2^2$ and put $Q=D+20\delta^2$. Since $L\le L_B+2\delta^2$ and $D\ge7L_B$ we have $Q\ge7L$ and $Q-6L\ge D-6L_B+8\delta^2$. Moreover

$$
 \begin{aligned}
 U^2&\le T^{2/3}(D-6L_B)^{1/3}
       +(\sqrt\delta)^{2/3}(8\delta^2)^{1/3},\\
 U^6&\le(T+\sqrt\delta)^2(Q-6L)
 \end{aligned}
$$

by the previous fourth-power inequality and Hölder.

Let $J,J'$ be the parts of $F(a+e)-F(a)$ hitting and missing the origin respectively. The four counts give

$$
 \begin{aligned}
 J\le{}&14(s^4+6s^2A^2+4sTA^2)L+
            28(s^2+2sT)U^2L+8sU^5\sqrt L,\\
 J'\le{}&\min\{14T^2 A^2L+28T^2U^2L+8TU^5\sqrt L+U^8,\ W^8\}.
 \end{aligned}
$$

For four off-diagonal positions the remaining plane has four zeros, two zeros with two equal nonzero images, or one zero with three nonzero images if it hits zero. In the last case fix a nonzero image and apply Cauchy–Schwarz. This gives the three terms with coefficients $1,6,4$. With six off-diagonal positions at least one of the two diagonal images must be zero in $J$, and with seven the sole diagonal image must be zero. Setting $a_0=0$ in the four counts bounds $J'$.

For $s\le1$ and $L>0$ take $p=U^2/W^2$, $y=\sqrt{Q/L-6}\ge1$ and any $w\ge W$, $z\ge W(T+\sqrt\delta)$. Then

$$
 \begin{aligned}
 (G(N)-F(a))/L\le{}&14(1+6w^2+4wz)+8wz\,y\\
 &+z^2\min\{14+(14+8y+y^2)p,\,y^2/p^3\}.
 \end{aligned}
$$

Indeed $84A^2+28U^2\le84W^2$, the terms linear in $T$ here combine to $56TW^2$ and $U^3\le(T+\sqrt\delta)y\sqrt L$. For the alternate bound use $W^8=W^2U^6/p^3$. The ratio $p$ in this calculation measures the off-diagonal share of the squared norm after the origin has been removed.

## Reproduction

Run **node 211-check.cjs** in the code directory. It recovers coefficients by interpolation, checks 17,632,512 maps over 27 exhaustive examples, and performs 88 trace comparisons including six nonzero equality cases. The position counts for $0,4,6,7,8$ off-diagonal vertices are $1,14,28,8,1$. A unique diagonal vertex requires codimension at least three. Use **python -B 212-check.py** for the simpler polynomial and **python -B trace-bounds.py** for the sharpened estimate. The latter also checks two endpoint polynomials for the leading-amplitude application.
