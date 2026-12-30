# Branching matrix pairs and a certified lower bound at Schatten exponent 3/2

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A125

For two real matrices and exponent $3/2$ we obtain
$$
 c_{3/2}(2)>1.036437168069726168788 .
$$
This is a lower bound for the supremum over finite sizes. We also give smaller witnesses of orders eight and thirty. The construction starts with rational positive definite blocks. All claimed digits are certified by integer arithmetic.

Let $1<p<2$. Over the real or complex field write $|A|=(A^*A)^{1/2}$ and $\|A\|_p^p=\operatorname{Tr}|A|^p$. For $m$ square matrices of order $n$ put
$$
 c_p(m,n)=\max_{\sum |A_i|\ne0}
 \frac{\|\sum_i A_i\|_p}{\|\sum_i |A_i|\|_p},\qquad
 c_p(m)=\sup_n c_p(m,n).
$$
Normalization to denominator one gives a compact set since each modulus is dominated by their sum. The triangle inequality and eigenvalue monotonicity give $c_p(m)\le m$.

The [Evidence Press candidate](https://evidencepress.org/releases/schatten-sum-of-moduli-constants/) gives a lower bound of $1.036425091174$ in order three. A two-coordinate block yields $1.036437095872$ in order eight in the [companion note PC-ESP-01-A124](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A124/paper.md). The examples below branch into several coordinates from each negative difference. We do not claim optimality for any of these matrix orders.

## From a finite tree to two matrices

Choose $x,v>0$, a positive definite real symmetric matrix $S_0$ of order $s$, and positive numbers $b_1,\ldots,b_{s-1}$ such that
$$
 R_0=S_0+\operatorname{diag}(-1,b_1,\ldots,b_{s-1})>0 .
$$
Begin the pair of block diagonal matrices $(S,R)$ with the scalars $(x,x+1)$. Their positive difference generates a node of weight one. At an internal node of weight $\lambda$ append $(\lambda S_0,\lambda R_0)$ and give the children weights $\lambda b_i$. At a leaf append $(\lambda(1+v),\lambda v)$. The order is twice the number of nodes, since each node cancels one earlier positive difference and creates one positive difference per child.

Pair each positive and negative coordinate of $\Delta=R-S$ by this rule. Let $P_1,P_2$ project onto the respective spans of normalized sums and differences within pairs. These complementary projections have $P_i\Delta P_i=0$ since the pairs are disjoint. Set $A_i=R^{1/2}P_i S^{1/2}$. Squaring verifies $|A_i|=S^{1/2}P_i S^{1/2}$, so the required ratio is $(N/D)^{2/3}$, with
$$
 \begin{aligned}
 N&=(x(1+x))^{3/4}+J f+H(v(1+v))^{3/4},\\
 D&=x^{3/2}+J g+H(1+v)^{3/2}.
 \end{aligned}
$$
Here $f$ is the sum of the three-quarter powers of the eigenvalues of $S_0 R_0$, similar to a positive definite matrix. The quantity $g$ sums the three-halves powers of the eigenvalues of $S_0$. The sums $J,H$ collect $\lambda^{3/2}$ at internal nodes and leaves respectively. In a complete tree with $k$ levels of internal nodes,
$$
 r=\sum b_i^{3/2},\qquad J=\sum_{j=0}^{k-1}r^j,\qquad H=r^k,\qquad
 n=2\sum_{j=0}^k(s-1)^j.
$$
These formulas avoid materializing the large matrices.

## A binary example

For $s=3$ use
$$
 S_0=\begin{pmatrix}1+u&z&t\\ z&y&w\\ t&w&h\end{pmatrix},
$$
$$
 \begin{aligned}
 10^8 (x,u,y,z,b_1)&=(462800254,7166096,1027060,3220198,567412),\\
 10^8(h,t,w,b_2,v)&=(30980,33066,-61596,14020,6931700).
 \end{aligned}
$$
The following rows report $k$, order and the integer part of the ratio times $10^{12}$. The ratio is strictly between this integer and its successor after scaling.
$$
 \begin{array}{c|r|r}
 1&6&1036437157669\\
 2&14&1036437167450\\
 3&30&1036437167454
 \end{array}
$$

## Higher branching and shorter trees

In the attached Python certificate, the integer list **params** indexed by $s$ encodes $10^{24}$ times $x$, the $s-1$ outgoing factors and the lower triangle of $S_0$ in row order. Reflection determines its upper triangle. In each case $v=69317/10^6$. The arrays are fixed inputs. A floating-point search suggested the entries, and the proof only requires their exact integer values.

For $s=4$ stop after the first internal node, giving $J=1$ and $H=r$. For $s=8$ also expand the first child, giving $J=1+b_1^{3/2}$ and $H=r-b_1^{3/2}+rb_1^{3/2}$. The remaining rows use complete trees with $k=7$. Each row lists $s$, order and a strict lower integer endpoint at scale $10^{21}$. The corresponding upper integer endpoint is one greater.
$$
 \begin{array}{r|r|r}
 4&8&1036437158271599063047\\
 8&30&1036437168025829197061\\ \hline
 4&6560&1036437168060136997738\\
 6&195312&1036437168069718819163\\
 7&671846&1036437168069725882420\\
 8&1921600&1036437168069726153501\\
 9&4793490&1036437168069726168788
 \end{array}
$$
The last row yields the stated bound. The short trees improve the chain of order eight and the binary tree of order thirty at the same respective orders.

## Reproduction and error control

Use Node.js and Python 3.8 or later in the code directory.

```
node lee-binary.cjs
python lee-branch.py
```

Both certificates check positive definiteness by leading principal minors. For each spectral list they evaluate integer multiples of the characteristic determinant at rational endpoints. Disjoint sign changes equal in number to the degree account for all roots. The second program searches brackets between zero and successive powers of ten from $10^{-50}$ through $10$ using fraction-free elimination with exact division checks. It bisects on a mesh of size $10^{-82}$. The first program uses explicit cubic determinants and a $10^{-36}$ mesh. All subsequent products of nonnegative intervals and square roots round outward, using integer square roots. At scale $B$ the final test for an integer $l$ is
$$
 l^3D_{\rm hi}^2 < B^3 N_{\rm lo}^2\le B^3 N_{\rm hi}^2<(l+1)^3 D_{\rm lo}^2 .
$$
The JavaScript program prints both endpoints. The Python program prints only the lower integer after verifying both strict comparisons.
