# A fractional spectral moment bound for off-diagonal cube contributions

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A053

**Abstract.** We control off-diagonal terms in the order-two stabilizer purity of a vectorized positive matrix by the spectral moment of order $4/3$ and a fourth-power loss. The second of two spectral inequalities has sharp constant $243/16$. Quantitative bounds for the affine cube sum follow by interpolation and two interval calculations. We include the counting argument of [companion note PC-ESP-01-A051](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A051/paper.md) and give the estimates for a distinguished entry needed in [companion note PC-ESP-01-A054](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A054/paper.md). The application concerns [Sierant's Conjecture 1](https://arxiv.org/pdf/2609.13106#page=3).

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

## A sharp fourth-power loss

Let $B$ be any finite positive semidefinite matrix. Put $a_i=B_{ii}$, $R_i=\sum_{j\ne i}|B_{ij}|^2$, $D=\operatorname{Tr}B^4-\sum a_i^4$, $L_B=\sum_{i\ne j}|B_{ij}|^4$, $U_B^2=\sum R_i$ and $h_B=\operatorname{Tr}B$. We claim

$$
 D\ge7L_B,\qquad U_B^6\le h_B^2(D-6L_B).
$$

Set $X=\sum a_i^2R_i$, $Z=\sum R_i^2$ and $Y=\sum_{a_i>0}R_i^3/a_i^2$. Zero diagonal entries force zero rows. In the spectral measure of coordinate $i$, Hölder gives $(B^2)_{ii}^3\le a_i^2(B^4)_{ii}$ by writing $\lambda^2=\lambda^{2/3}(\lambda^4)^{1/3}$. Expand $(a_i^2+R_i)^3$ to get $D\ge3X+3Z+Y$.

By positivity $|B_{ij}|^2\le(a_i^2+a_j^2)/2$, giving $X\ge L_B$. Also $Z\ge L_B$ and $Z^2\le XY$. If $L_B>0$ we obtain $D\ge3X+3L_B+L_B^2/X\ge7L_B$. Finally $U_B^6\le h_B^2Y$ by Hölder and $Y\le D-6L_B$. Both statements are immediate for $L_B=0$. A direct sum of equal positive multiples of the all-ones two-by-two matrix attains both bounds. Thus seven is sharp, and with the prefactor one the subtraction coefficient six cannot be increased.

## A pair of spectral moment inequalities

In the notation of the fourth-power loss for $B$ write

$$
 M=\operatorname{Tr}(B^{4/3}),\qquad m=\sum_i a_i^{4/3} .
$$

Then

$$
 U_B^8\le M^3(D-6L_B),\qquad
 U_B^8\le\tfrac{243}{16}(M-m)^3 D .
$$

For the first bound put $r_i=R_i$, $q_i=(B^2)_{ii}=a_i^2+r_i$ and $p_i=(B^{4/3})_{ii}$. Retain positive diagonal entries only. Hölder in each spectral measure gives $q_i^4\le p_i^3(B^4)_{ii}$ and $p_i^3\le a_i^2q_i$. Consequently

$$
 \begin{aligned}
 (B^4)_{ii}-a_i^4-r_i^4/p_i^3
 &\ge(q_i^4-r_i^4)/(a_i^2q_i)-a_i^4\\
 &=3a_i^2r_i+3r_i^2+r_i^3/q_i .
 \end{aligned}
$$

Sum and use $X,Z\ge L_B$ from the fourth-power argument and $(\sum r_i)^4\le M^3\sum r_i^4/p_i^3$.

For $x,y\ge0$ set $d_p(x,y)=x^p-y^p-py^{p-1}(x-y)$. We claim

$$
 |x-y|^8\le\tfrac{243}{16}\,d_{4/3}(x,y)^3d_4(x,y).
$$

For positive arguments, Taylor's integral formula writes $d_p$ as $p(p-1)(x-y)^2$ times the integral of $(y+s(x-y))^{p-2}$ against $(1-s)\,ds$ on $[0,1]$. By Hölder the cube of the integral with exponent $-2/3$ times that with exponent two is at least $(1/2)^4$. The prefactors give $(4/9)^3\cdot12/16=16/243$. Continuity covers the endpoints. The constant is sharp by letting $x\to y>0$.

Use the eigenvalues for $x$ and $a_i$ for $y$ with weights given by the squared moduli of eigenvector coordinates in row $i$. The linear terms cancel in each row. The sums of $d_{4/3}$ and $d_4$ are $M-m$ and $D$, while the sum of $(x-y)^2$ is $U_B^2$. Take fourth roots in the scalar inequality and sum by Hölder. For the two-by-two matrix with diagonal one and real off-diagonal $\eta\to0$, $U_B^2=2\eta^2$, $M-m\sim4\eta^2/9$ and $D\sim12\eta^2$. Hence the matrix constant $243/16$ is sharp as well.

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

## Interpolation at the diagonal vertices

Use the four off-diagonal counts with any nonnegative diagonal array $a$ and off-diagonal array $e$. Put $b=\|a\|_{4/3}$. We have

$$
 C_4\le14 b^4 L,\quad C_6\le28 b^2 U^4\sqrt L,\quad
 C_7\le8 b U^6 L^{1/4},\quad C_8\le U^8 .
$$

For the first inequality use unnormalized binary convolution. Cauchy–Schwarz gives

$$
 (a*a)(z)^2\le\left(\sum_i a_i^{4/3}a_{i+z}^{4/3}\right)
                   \left(\sum_i a_i^{2/3}a_{i+z}^{2/3}\right).
$$

Bound the second factor by $\sum_i a_i^{4/3}$ and sum over $z$. Thus $E(a)=\|a*a\|_2^2\le b^4$ and $\sum_{i,j}a_i a_j a_{i+j}\le b^2\|a\|_2$.

For six off-diagonal positions fix the two remaining vertices. Denote the cube sum with factors $f,g$ there and $e$ elsewhere by $S(f,g)$. The count above gives $S(f,f)\le\|f\|_1^2 U^2 L$. Splitting into complementary affine bases gives $S(f,f)\le\|f\|_2^2 U^6$. Taking square roots of the products map by map gives

$$
 S(a,a)^2\le S(a^{4/3},a^{4/3})S(a^{2/3},a^{2/3})\le b^4U^8L .
$$

For seven off-diagonal positions the corresponding two bounds for the remaining factor are $\|f\|_1U^5\sqrt L$ and $\|f\|_2 U^7$. Using the same powers and taking the geometric mean gives $bU^6L^{1/4}$. The multiplicities are 28 and eight respectively.

We also need $S(\mathbf1_{\{0\}},a)\le bU^3L^{3/4}$. The first endpoint is $\|a\|_1 U^2L$ by fixing the two images. For the second, sum

$$
 \sum_{y,u,v}a_y e_u e_v e_{u+y} e_{v+y} e_{u+v}e_{u+v+y}.
$$

Apply Cauchy–Schwarz to the first three and last four factors. The latter squared sum is at most $U^4L$ by the seven-position change of variables. This gives $\|a\|_2 U^4\sqrt L$. Substitution of $a^{4/3}$ and $a^{2/3}$ in the respective endpoints proves the stated bound.

## Combining a principal block with its border

Consider a positive semidefinite matrix

$$
 N=\begin{pmatrix}s&v^\dagger\\v&B\end{pmatrix},
 \qquad 0\le s\le1,\qquad \delta\ge\|v\|_2^2 .
$$

In this section let $a$ denote just the diagonal of $B$, extended by zero at the origin. Use $M,m,D$ for $B$, $b=\|a\|_{4/3}$ and $U,L$ for the full off-diagonal array of $N$. Define

$$
 Q=D+20\delta^2,\quad P=M+(2\delta^2)^{1/3},\quad
 W^2=\|a\|_2^2+U^2 .
$$

We have $L\le L_B+2\delta^2$, $U^2\le U_B^2+2\delta$, $Q\ge7L$ and $Q-6L\ge D-6L_B+8\delta^2$. Combine each spectral estimate with $(2\delta)^4=((2\delta^2)^{1/3})^3\cdot8\delta^2$ by Hölder. Since $243/16<3.9^2$, we obtain

$$
 U^8\le P^3(Q-6L),\qquad U^8\le3.9^2(P-m)^3Q .
$$

When $L>0$ use the variables

$$
 h=\sqrt{L/Q},\quad u=U^4/(P^{3/2}\sqrt Q),\quad x=(m/P)^{3/4}.
$$

They are nonnegative, $b=xP^{3/4}$ and

$$
 u\le1,\quad h\le\min\{1/\sqrt7,\sqrt{(1-u^2)/6}\},\qquad
 x\le\left(1-(u/3.9)^{2/3}\right)^{3/4}.
$$

In the nonnegative cube sum for the full array of absolute values subtract the sum on its diagonal. Denote the remaining contributions hitting and missing the origin by $J,J'$ respectively. Apply interpolation to the latter with the origin removed. For $w\ge W$ and $z\ge P^{3/2}$ this gives

$$
 J'/Q\le z^2g,\qquad g=14x^4h^2+28x^2hu+8xu\sqrt{hu}+u^2.
$$

In $J$, when four vertices are off the diagonal, the remaining plane has four, two or one images at zero, counting multiplicity. Bounding $s$ by one, the first two cases cost $14(1+6\|a\|_2^2)L$. For a single zero use the triple convolution estimate at the other points. For six off the diagonal the two zeros cost at most $28U^2L$, and for exactly one zero use the estimate for $S(\mathbf1_{\{0\}},a)$ in both orders. With seven off the diagonal the diagonal vertex has to hit zero. Thus

$$
 \begin{aligned}
 J&\le14(1+6W^2)L+56(b^2\|a\|_2 L+bU^3L^{3/4})+8U^5\sqrt L,\\
 J/Q&\le14(1+6w^2)h^2+wz f,\\
 f&=56h\sqrt{h(x^4h+x^2u)}+8hu .
 \end{aligned}
$$

For the second line use Cauchy–Schwarz on $(\|a\|_2,U)$ and $(x^2h^2,x\sqrt u\,h^{3/2})$ after removing $P^{3/2}$ from the parenthesis divided by $Q$. For the last term use $U\le W$. If $L=0$, both contributions vanish.

## Continuous bounds by two interval calculations

All finite decimals in these estimates are exact. On the full region for $u,h,x$, let

$$
 H(w,z)=14(1+6w^2)h^2+wz f+z^2g.
$$

We use the bounds

$$
 \begin{aligned}
 g&<5.985,\qquad H(0,1.458)<13.999,\\
 H(1.0002t,1.453-1.16t)&<14-28.2t^2-1/12\qquad (0\le t\le1/5).
 \end{aligned}
$$

The last difference, right side minus left, is concave in $t$. Indeed $h<0.38$ and $x,u\le1$ give $h\sqrt{h(x^4h+x^2u)}<0.28$, hence $f<19$. The quadratic coefficient is at most $-28.2+1.0002\cdot1.16 f<0$. Thus only $t=0,1/5$ need checking. Each expression being bounded above is nondecreasing in each of $h,x,u$. The four checks below are ordered as $g$, the two endpoints, then $H(0,1.458)$.

**Integer grid.** Subdivide $0\le u\le1$ into 8,192 equal pieces. Use the right endpoint for $u$ and the left endpoint in both decreasing bounds for $h$ and $x$. Round positive products and roots upward on a grid of step $10^{-10}$, except for the cube root subtracted from one in the bound for $x$, which rounds down. Integer powers bracket every root. The largest upper bounds in the four comparisons are

$$
 5.9836518839,\quad13.9066503612,\quad12.7691482653,\quad13.9931573939.
$$

**Adaptive rational subdivision.** Use $v'=(u/3.9)^{2/3}$ on $[0,1]$. For a subinterval $[a',b']$ discard it if $3.9^2a'^3>1$. Otherwise take

$$
 \begin{aligned}
 u&\le\min(1,3.9\sqrt{b'^3}),\qquad x\le\sqrt{\sqrt{(1-a')^3}},\\
 h&\le\sqrt{\min(1/7,(1-3.9^2a'^3)/6)} .
 \end{aligned}
$$

Round square roots upward to multiples of $2^{-48}$, using rational arithmetic otherwise. Bisect until each enclosure suffices or its interval is empty. The 440 accepted and three empty leaves have total length one and maximum depth 14. Rounding the four maxima up to millionths gives

$$
 5.984997,\quad13.912488,\quad12.788653,\quad13.998982.
$$

In particular both endpoint bounds beat $14-1/12$ and $12.872-1/12$, respectively. The extra check at $1.458$ gives a margin for a limiting argument.

## An estimate without a distinguished entry

Take any positive semidefinite $B$ indexed by a qubit register. Apply the interpolated counts to its entire diagonal and off-diagonal arrays. If $L_B>0$ set $h=\sqrt{L_B/D}$, $u=U_B^4/(M^{3/2}\sqrt D)$ and $x=(m/M)^{3/4}$. These satisfy the same restrictions by the spectral inequalities. The estimate for $J'$ applies to the entire excess here because no extra border is present. Hence

$$
 G(B)-F(\operatorname{diag} B)
 \le5.985\,(\operatorname{Tr}B^{4/3})^3
            \left(\operatorname{Tr}B^4-\sum_i B_{ii}^4\right).
$$

Both sides vanish when $L_B=0$. The estimate by itself compares two arrays in one basis.

## Reproduction

In the code directory run **node fractional.cjs** and **python -B fractional.py** with assertions enabled. They implement the two continuous enclosures. The second program also checks the constants for the small border correction used in the application.

For a separate finite check run **python -B 213-matrices.py**. With nonnegative integers $\lambda_l$ take $N_{ij}=\sum_l(-1)^{(i+j)\cdot l}\lambda_l$ of order $n$, using binary addition. Its eigenvalues are $n\lambda_l$. The absolute values depend only on $i+j$. Each affine cube in that variable lifts in $n^4$ ways to the product group. The program compares the sum of squared autocorrelations with the expansion by diagonal positions. It rounds the spectral moment down and the diagonal moment up on a grid of step $10^{-28}$. It tests 72 matrices through order 64, including cases close to equality in the sharp spectral inequality. The pilot check on the total excess uses coefficient six. The tighter coefficient follows from the two interval calculations.
