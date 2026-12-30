# Transferring the polynomial bound to orthogonal complements

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](orthogonal-transfer.pdf) · [TeX](orthogonal-transfer.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/orthogonal-transfer.md)

## A symmetric range of sharp exponents

Let $k=d+r$ with $d,r\ge4$, and let $q$ range over prime powers. Assign nonnegative integral weights of spanning support to projective points in $\mathbb F_q^k$. Let $\nu_r(k,q)$ be the smallest total weight separating all vector $d$-spaces by their sums. This is the growing-field regime of [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24). Write

$$
 G_a(n)=\max\left(0,\sum_{j=4}^n\min(a-3,j-3)-1\right),
 \qquad P_a(n)=an+G_a(n).
$$

Together with the [companion proof on polynomial separation](polynomial-separation.md) we obtain the proposed bounds

$$
 q^{(d+1)r}\ll_k\nu_r(k,q)
 \ll_k q^{(d+1)r+\min(G_d(r-1),G_r(d-1))}.
$$

In particular the counting exponent is attained when either parameter is four or five. The cases with a smaller parameter are treated in the accompanying [low-dimensional argument](supplement-025.md). When $d,r\ge6$ the displayed upper exponent still has a positive excess. At $d=r=6$ this estimate has excess two. The [shorter construction](shorter-construction.md) gives a matching exponent in that case. These are bounds on the order for fixed $k$. No exact minimum or uniform constant in $k$ is claimed.

## The input from polynomial separation

For a $d$-space $U$ consider $V=U^\perp$ of dimension $r$ under the ordinary coordinate pairing. This pairing is nondegenerate also in characteristic two. We use the companion result on $V$, interchanging the roles of dimension and codimension. In particular its multiplier $w_h$ has nonnegative integer coefficients, degree at most $P_r(d-1)$ and no power below $P_r(\max(0,h-r-1))$. All its coefficients are bounded in terms of $k$.

For $1\le i<h\le k$ take $S\subset\{i+1,\ldots,h-1\}$ of size $s\le r-1$. Put $B=\{1,\ldots,i-1\}\cup S$. The slice in $V$ has $v_B=0$ and $v_i=1$. The dual main sum is a sum of terms

$$
 \lambda_{ihS}w_h(q)q^s
 \sum_{v\in V,\ v_B=0,\ v_i=1}D(v_h).
$$

Here $D$ is the digit bijection to $\{0,\ldots,q-1\}$ of the companion proof, and the positive integers $\lambda_{ihS}$ are bounded in terms of $k$. Variable coordinates contribute known uniform sums. The proof of separation needs the ranks of all coordinate sets and the bounded labels $\lfloor KD(v_h)/q\rfloor$ on nonempty constant slices. In the column argument the individual entries are obtained from such slices by taking just the intervening pivot positions for $S$. Pivots before $i$ are already zero and pivots beyond $h$ cannot affect $v_h$. Thus no slice outside this family is needed.

## Weight on the original points

For every projective point in the ambient space define its contribution to the term indexed by $i,h,S$ to be zero unless it admits the representative

$$
 x_h=1,\qquad \operatorname{supp}(x)\subseteq B\cup\{i,h\}.
$$

This representative, when it exists, is unique. Assign that point the main contribution

$$
 \lambda_{ihS}w_h(q)q^{r-i}D(-x_i).
$$

For $i>r$, the apparent denominator cancels. In fact $h\ge i+1$ and the multiplier is divisible by $q^{P_r(h-r-1)}$, hence by $q^{i-r}$. This holds for each point individually. There are $q^{|B|+1}=q^{i+s}$ eligible projective points in the entire ambient space. Each digit is less than $q$, so the total contribution of this term is

$$
 O_k\big(q^{i+s+r-i+1+P_r(d-1)}\big)
 =O_k\big(q^{r+s+1+P_r(d-1)}\big).
$$

Since $s\le r-1$, the exponent is at most $2r+P_r(d-1)=(d+1)r+G_r(d-1)$. The number of terms is bounded solely in terms of $k$.

## Exact comparison of the two sums

Write $M$ for a full row rank generator of $V$, and $M_J$ for its columns on $J$. Let $b=\operatorname{rank}M_B$. For any set $J$ the rank of $M_J$ is $|J|-\dim(U\cap\mathbb F_q^J)$, where $\mathbb F_q^J$ denotes vectors supported on $J$. These dimensions follow from counts of points of $U$ with the complementary coordinates zero. They can be recovered with bounded auxiliary weights as in the companion proof.

The eligible representatives in $U$ solve

$$
 M_B x_B+x_i M_i=-M_h.
$$

Suppose $M_i$ is independent of the columns on $B$. The slice in $V$ then has $q^{r-b-1}$ vectors. If $M_h$ lies in the span of $M_B,M_i$, write $M_h=M_B z+cM_i$. On the entire slice $v_h=c$. In the representative equation $x_i=-c$ is forced, and $x_B$ has $q^{|B|-b}$ choices. Thus the main contributions agree exactly, since

$$
 q^{r-i}q^{|B|-b}=q^{s+r-b-1}.
$$

If $M_h$ is outside that span, no eligible representative exists. On the dual slice $v_h$ ranges uniformly over the field. The omitted contribution depends only on the ranks and the fixed parameters.

Suppose instead that $M_i$ is in the span on $B$. The dual slice is empty. The representative equation has no solution unless $M_h$ also belongs to that span. If it does, each $x_i$ has exactly $q^{|B|-b}$ completions. The resulting main sum is again determined by the ranks. These cases include $B$ empty and zero columns. Consequently, for equal rank data, equality of main sums on $U$ implies equality of the dual main sums on $V$.

## Auxiliary data and conclusion

On the same representatives use the bounded label $\lfloor KD(-x_i)/q\rfloor$, extended by zero elsewhere. In the constant case its sum is a known power of $q$ times the desired label. A residue modulo a prime larger than $K$ and distinct from the field characteristic recovers that label. In the uniform and empty cases the exact totals are determined by the ranks. Zero-coordinate counts are recovered successively, since adding one zero coordinate either leaves the count unchanged or lowers it by a power of $q$. Choose distinct primes for all these functions. Their product $A$ is bounded in terms of $k$ since at most the characteristic must be avoided.

Combine the auxiliary functions using nonnegative Chinese remainder representatives, add one everywhere for spanning support and multiply the main part by $A$. Equal totals on two spaces give equal auxiliary data after subtracting the common point count. Their exact auxiliary totals can now be removed. The main sums agree, so the dual main sums agree and all the data needed for polynomial separation on $V$ agree. Hence the two orthogonal complements coincide. Taking orthogonal complements again gives equality of the original spaces.

This establishes the bound with excess $G_r(d-1)$. The direct construction supplies the bound with excess $G_d(r-1)$. The incidence count in the companion proof gives the lower bound. The transfer uses the special form of the point labels. No assertion is made that an arbitrary separating assignment can be transferred at the same cost.
