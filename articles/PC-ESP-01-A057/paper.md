# Integer dual certificates for quartic and cubic occupation inequalities

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A057

**Abstract.** Under three families of scalar occupation inequalities we compare quartic products with the affine-plane weights and bound cubic asymmetry. The quartic product ratio may be as large as 89. The proof combines 578 rational certificates with an explicit degree-five positivity check. The physical constraints are derived in [companion note PC-ESP-01-A055](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A055/paper.md) from [Sierant's Appendix C](https://arxiv.org/pdf/2609.13106#page=34). The statements here assume only the listed inequalities. For their application see [companion note PC-ESP-01-A056](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A056/paper.md).

## Dual comparison of occupations

On $V=\{0,\ldots,7\}$, suppose $b_A\ge0$ for every four-set, subject to the 280 inequalities

$$
 \sum_{A\supset R}b_A\le1\ (|R|=3),\quad
 \sum_{A\subset R}b_A\le1\ (|R|=5),\quad
 \sum_{i\in A\subset R}b_A\le2\ (|R|=6,\ i\in R).
$$

Call the three types T, F and H. Each row is tight at the indicator $b^0$ of the fourteen binary affine planes. Three points determine a unique plane and the complement of a plane is a plane. In the last type take complements and count the planes through the excluded pair missing $i$, of which there are two. Put $\delta=14-\sum_A b_A\ge0$ by summing the triple rows. For any vector $v$ write $D(v)=\sum_A(b_A^0-b_A)v_A$. A certificate is a nonnegative rational combination of rows with coefficient vector at least $v$ and right side $\sum_A b_A^0 v_A$. It proves $D(v)\ge0$. The comparison follows the coefficient method of [Kang](https://github.com/d3741141-arch/e27-stabilizer-entropy) with inequality rows in place of complete-frame identities.

**Quartic lemma.** If $p_0\ge\cdots\ge p_7>0$ and

$$
 \frac{p_0p_1p_2p_3}{p_4p_5p_6p_7}\le89,
$$

then $D((\prod_{i\in A}p_i)_A)\ge0$. With $\delta=0$ the product condition can be removed.

Set $p_8=0$ and $h_i=p_{i-1}-p_i$, $1\le i\le8$. For each nondecreasing word $J$ of four indices let $v_J(A)$ be the coefficient of $h_J=\prod_{\nu=1}^4h_{j_\nu}$ in $\prod_{i\in A}p_i$, and put $D_J=D(v_J)$. Writing $d_J$ for the product of multiplicity factorials gives

$$
 d_Jv_J(A)=\prod_{\nu=1}^4\left(|A\cap[0,j_\nu)|-\nu+1\right)_+ .
$$

Indeed assign indices of $A$ successively to the four labeled slots, then remove overcounting. The first certificate file gives $2d_J D_J+\varepsilon_J\delta\ge0$ for all 330 words. The only nonzero corrections are

$$
 \begin{array}{c|ccccc}
 J&1277&1367&1377&2277&2377\\ \hline
 \varepsilon_J&2&1&2&4&2
 \end{array}
$$

This proves the unrestricted assertion at $\delta=0$. In general each exception has $D_J\ge-\delta/2$, and $v_{1277}=v_{2277}$ since either requires both zero and one and all indices below seven, with coefficient one.

## Paying for the five exceptions

Write $x=h_1,y=h_2,z=h_3,a=h_6,b=h_7,p=h_8$, $T=a+b+p=p_5$. The scalar $b$ in this calculation is a gap. Put

$$
 \begin{aligned}
 P&=(x+y+z)y b^2+xz b(a+b),\\
 R&=(2b+3p)T^3+\tfrac12(x+2y+2z)(b+3p)T^2,\\
 g&=\max(0,-D_{1277},-D_{1367},-D_{1377},-D_{2377}).
 \end{aligned}
$$

Here $P$ is the sum of the five exceptional monomials. Write $2R=\sum_G m_Gh_G$ with 41 positive coefficients, all outside the exception list. The second certificate file gives $2D_G+m_GD_J\ge0$ for each such $G$ and each of $1277,1367,1377,2377$. When $g>0$ choose the **same** $J$ with $D_J=-g$ for every $G$. The contribution from these 41 terms is then at least $gR$. No term is counted twice. When $g=0$ their direct bounds suffice. Thus the total difference is at least $g(R-P)$.

Set $X=(x+y+z)/T$, $Y=(y+z)/T$, $t=p/T$, $v=b/T$, $r=\sqrt{XY}$. We have $0<t\le1$, $0\le v\le1-t$ and

$$
 (1+r)^2\le(1+X)(1+Y)\le p_0p_1/T^2\le89p_6p_7/p_5^2\le89t,
$$

using $p_2\ge p_5$ and $p_3\ge p_4$. Also $(x+y+z)y+xz\le(x+y+z)(y+z)$, so

$$
 P/T^4\le r^2v(1-t),\qquad R/T^4\ge2v+3t+r(v+3t).
$$

It suffices by affinity to take $v=0,1-t$. Only the latter needs a check. It reduces to $r^2(1-t)^2\le2+t+r(1+2t)$. The difference of left and right is convex in $r$, so check zero and $s-1$, $s=\sqrt{89t}$. At the latter the difference equals

$$
 s^2(1-t)^2-t(1-t)-s(3-2t+2t^2).
$$

To check the sign it suffices by squaring to show

$$
 P_*(t)=89(3-2t+2t^2)^2-t(1-t)^2(88-89t)^2\ge0.
$$

A short integer check gives the stronger constant 89 in place of 55. Substitute $t=(a+bz)/(22+22z)$ for $z\ge0$. In increasing order of degree the coefficients of $(22+22z)^5P_*(t)$ are

$$
 \begin{array}{c|rr}
 & (a,b)=(0,5)&(a,b)=(5,22)\\ \hline
 0&4128059232&5667947\\
 1&10318976800&2261446\\
 2&8667046080&27631138436\\
 3&2481717260&28646942632\\
 4&36009820&16387144224\\
 5&5667947&4128059232
 \end{array}
$$

Both columns are positive. The intervals cover $[0,1]$ by including their limiting endpoints, proving the lemma.

## The cubic certificate

For $1\le k\le7$ set $m_k=\min(k,8-k)$ and $Q_k(A)=(2|A\cap[0,k)|-k)/m_k$. For the 84 nondecreasing words $J=ijk$ let $\alpha_J=9$ at $166,167$ and seven otherwise. The first file also certifies

$$
 D\left(m_im_jm_k(\alpha_J\mathbf1-7Q_iQ_jQ_k)\right)\ge0.
$$

Complementation reverses all three signs and preserves the planes. Hence $-\sum_A b_A Q_i(A)Q_j(A)Q_k(A)\le(\alpha_J/7)\delta$.

## Reconstructing the rational combinations

The files **187-dual.json** and **187-pairs.json** store positive denominators and lists of representative row names with numerator weights. Masks use bit zero for label zero. T and F use their triple and five-set masks, respectively, and H uses a six-set mask followed by the selected label. Split the labels into intervals at every prefix endpoint of the target word or both target words. Permutations inside the intervals preserve the target. The weight of a representative is divided **equally** among distinct images, with the orbit determined by the type, all intersection sizes and the marked interval for H. Enumerating the 280 rows recovers the orbit. This makes no symmetry assumption on the variables.

One verifier counts assignments by the 24 permutations and checks 414 certificates with 28980 coefficient inequalities and 5796 plane equalities. The other expands the linear factors, reconstructs $m_G$ and checks 164 certificates with 11480 inequalities and 2296 plane equalities. The two generators repeat rational simplex searches and compare the resulting data with the stored files. Use the code directory without any write option.

```
node 187-check.cjs
node 187-pairs-check.cjs
node 187-generate.cjs
node 187-pairs-generate.cjs
```

Run **python -B log-constants.py** in the code directory for a separate check of both coefficient columns by evaluating each degree-five identity at six integers. This script also checks constants for the logarithmic application.
