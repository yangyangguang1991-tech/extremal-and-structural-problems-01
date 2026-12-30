# Separating projective weights in fixed dimension over growing fields

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A025

**Result.** Assign nonnegative integer weights to the projective points of $\mathbb F_q^k$, requiring spanning support and distinct sums on all subspaces of codimension $r$. Let $\nu_r(k,q)$ be the least total weight. We use vector dimensions. For fixed $k\ge3$ and increasing prime powers $q$,

$$
\nu_1(k,q)=\Theta_k(q^k),\qquad \nu_{k-2}(k,q)=\Theta_k(q^{3(k-2)}).
$$

The second class is that of projective lines. The two statements coincide at $k=3$. The problem is posed in [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24). No uniformity in $k$ or priority for the orders of growth is asserted.

## Counting and a common convention

Write $d=k-r$. There are $M=\genfrac{[}{]}{0pt}{}{k}{d}_q=\Theta_k(q^{dr})$ subspaces, and each point belongs to $B=\genfrac{[}{]}{0pt}{}{k-1}{d-1}_q=\Theta_k(q^{(d-1)r})$ of them, by passing to its quotient. Summing distinct nonnegative integer weights over subspaces gives a lower bound $M(M-1)/(2B)=\Omega_k(q^{(d+1)r})$ on the total point weight.

For a bounded number of auxiliary functions $f_i$ on points choose distinct constant primes avoiding the characteristic and any stated small exclusions. Denote their product by $A$ and the Chinese remainder idempotents represented in $[0,A)$ by $u_i$. The bottom contribution is the ordinary integer $\sum_i u_i f_i(P)$, without pointwise reduction. All higher contributions carry a factor $A$. We arrange that the residues of the sums determine the actual integer sums of the auxiliary functions. We can then subtract their exact contribution and divide by $A$. Finally, add one to every point to ensure spanning. The contribution on each subspace is known and the cost $O_k(q^{k-1})$ is harmless.

## Hyperplanes

For a hyperplane $\sum a_i X_i=0$ use coordinate-point indicators to detect zero coefficients. On the interior of the coordinate line $(l,j)$, $l<j$, label $[-z e_l+e_j]$ by $z\ne0$. If both coefficients are nonzero the unique intersection label is $a_j/a_l$. If exactly one vanishes there is no interior intersection. If both vanish the entire interior lies on the hyperplane.

Let $H=\{x:x^{k!}=1\}$ in the multiplicative group. Assign distinct colors in $\{1,\ldots,k!\}$ within each coset. For each line use the color on its interior, zero elsewhere, as an auxiliary function with modulus greater than $k!$. For a singleton its sum is recovered directly. For an empty or full intersection the exact sum is already known from the zero pattern.

Enumerate the nonzero field elements as $g^j$, $0\le j\le q-2$, with $g$ a generator, and denote their indices by $D$. For the trivial group take index zero. Give an interior point on $(l,j)$ upper weight $D(z)(kq+1)^{j-2}$ before the common scaling. Subtract the known full-line contributions. The digits in base $kq+1$ are then

$$
\sum_{l<j,\ a_la_j\ne0}D(a_j/a_l).
$$

Each sum fits in one digit. Normalize the first nonzero coefficient to one and proceed in increasing order. If there are $t$ earlier nonzero coefficients and two candidates give the same digit, reduction of the index sum modulo $q-1$ gives $(a_j/a'_j)^t=1$. Since $1\le t<k$ and $t\mid k!$, the two candidate ratios with any earlier nonzero coefficient lie in the same coset of $H$. Their recovered colors agree, forcing equality. All coefficients are determined. Apart from the uniform addition there are $O_k(q)$ weighted points, each of weight $O_k(q^{k-1})$.

## Lines and pivot positions

Assume $k\ge4$. Write $x,y$ for the unique reduced row echelon basis with pivots $i<j$. The normalized representatives on the line are $x+ty$ for $t\in\mathbb F_q$ and $y$, with leading nonzero coordinate one.

Use indicators of the subspaces defined by the first $l$ coordinates vanishing, for $1\le l\le k$. The vector dimension of the intersection falls by zero or one each time. If it falls, the point count drops by a power of $q$. A modulus prime to $q$ distinguishes the two possibilities from the preceding exact count, starting at $q+1$. The drops identify $i,j$. Add indicators for the first $l$ coordinates and one extra coordinate $h$ vanishing, including $l=0$. The same argument recovers all exact counts. At $l=i$ the only remaining point is $y$, so the zero pattern of $y$ is known.

## Recovering one entire row

For $q=p^b$ choose a basis over $\mathbb F_p$ and encode the coordinates as the base-$p$ digits of an integer $D(z)$ from zero to $q-1$. In this section $D(0)=0$. Put $T=q(q-1)/2$. Summing $D(P_h)$ over the line gives

$$
S_h=\begin{cases}qD(x_h)&y_h=0,\\ T+D(y_h)&y_h\ne0.\end{cases}
$$

In particular $S_j=T+D(1)$. Choose distinct primes $R_l>q$ of size $O_k(q)$ for $2\le l\le k-1$, using successive applications of Bertrand's postulate. Write $M=\prod R_l$. Use the following congruences to choose $0\le w_h<M$.

$$
w_h\equiv1_{h=l}-1_{h=l+1}\pmod{R_l}\qquad (2\le l\le k-1).
$$

 Compute $m(P)=\sum_{h=2}^k w_hD(P_h)$ over the integers. The final layer carries an additional factor $M$.

Each residue thus gives $S_l-S_{l+1}$ modulo $R_l$. Starting at $S_j$, recover the sums in both directions. At each step the type is known from the zero pattern and the unknown digit is smaller than the modulus, with $q$ invertible. The first column is fixed by the pivots. This recovers $y$ and every $x_h$ with $y_h=0$, and gives the exact integer middle contribution for subtraction. Its total cost is $O_k(q^{k-1}Mq)=O_k(q^{2k-2})$.

## Completing the first row

Set $\lambda_l=1$ for $p>k$ and $\lambda_l=p^{l-1}$ otherwise. All are bounded in terms of $k$. For $3\le h\le k$ put

$$
F_h(P)=\sum_{l<h}\lambda_l1_{P_l=0}D(P_h).
$$

Choose distinct primes $T_h>q\sum_l\lambda_l$ of size $O_k(q)$. Take $g(P)$ to be the least nonnegative simultaneous representative of $F_h(P)$ modulo $T_h$. The full contribution above the auxiliary layer is $A(m(P)+Mg(P))$.

Proceed in increasing $h>j$ with $y_h\ne0$. The pivot gives $x_j=0$ and earlier entries are known. Subtract the contribution of the point $y$. For $l<h$ with $y_l=0$ the contribution from the other points is $\lambda_l T$ if $x_l=0$ and zero otherwise. Each remaining $l$ selects the unique parameter $-x_l/y_l$. The residue now determines the integer

$$
\sum_{l<h,\ y_l\ne0}\lambda_l D(x_h-y_h x_l/y_l),
$$

which is smaller than $T_h$ and includes the index $j$. Two distinct candidates for $x_h$ first differ at some digit $a$, counting from zero. Translation by any fixed field element preserves all lower equal digits and the nonzero difference at digit $a$ modulo $p$, because field addition acts coordinatewise in the chosen basis. Each translated integer difference has exact valuation $a$ and the same nonzero residue after division by $p^a$. When $p>k$ fewer than $p$ such residues cannot cancel. Otherwise their weighted valuations are pairwise distinct, so the unique least valuation prevents cancellation. This proves injectivity.

The support of $g$ is contained in a union of coordinate hyperplanes with $O_k(q^{k-2})$ points. Both $M$ and the product of the $T_h$ are $O_k(q^{k-2})$. The upper cost is therefore $O_k(q^{3(k-2)})$, dominating the middle cost for $k\ge4$. The lower bound proves the claimed orders.

## Finite check

The companion program constructs integer point weights and checks for equal subspace sums over the listed finite fields, including orders four, eight and nine. Adding a constant to every point preserves separation. The finite checks complement the two injectivity proofs.
