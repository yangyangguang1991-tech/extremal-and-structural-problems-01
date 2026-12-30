# A quadratic dimension bound for the cube or simplex alternative in simple polytopes

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A260

Let $f_s(\ell,k)$ be the least dimension from which every simple convex polytope has a simplex face of dimension $\ell$ or a combinatorial cube face of dimension $k$. We include the polytope itself among its faces. For $\ell\ge3$ and $k\ge2$ we prove
$$
 f_s(\ell,k)\le\left\lceil \frac{11}{6}(\ell-1)k^2\right\rceil .
$$
For Kalai's question, [De Loera, Fang, Guo, Lu and Zheng](https://arxiv.org/abs/2609.00397) establish finiteness for simple polytopes, with upper bound $k^2\ell\,2^{k-1}$ and lower bound $\max\{4,2(\ell-1)\}(k-1)+1$ for $\ell,k\ge3$. They also improve Kalai's quadratic estimate for $\ell=2$. We use their [local approach and average face counts](https://arxiv.org/pdf/2609.00397#page=5), introducing weights for repeated directions and a separate count for a class of exceptional incidences. General polytopes and the optimal order in $k$ remain outside this result. For a linear estimate under the flag condition see the [companion note PC-ESP-01-A261](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A261/paper.md).

More precisely let $P$ be simple of dimension $d\ge2k$ with no simplex face of dimension $\ell$. Put
$$
 L=\ell-1,\quad x=\frac{k(k-1)}{d-2k+2},\qquad
 \mu=\frac{(L-1)k(k-1)}{2(d-k+1)} .
$$
If $p_k$ is the proportion of cubes among its $k$-faces, then
$$
 1-p_k\le 2x+e^{x/2}\left(\frac83\mu e^{\mu/3}+\frac{Lk}{d-k+1}\right).
$$
In particular $p_k\to1$ when $\ell k^2=o(d)$.

## Directions at a vertex

At a vertex $v$ of a simple $m$-polytope $Q$, number the neighbors $v_i$. Denote by $H_i$ the unique facet lost and by $G_i$ the unique facet gained on passing from $v$ to $v_i$. For a set of directions $S$, put $Q_S=\bigcap_{i\notin S}H_i$. This is the unique face of dimension $|S|$ with those directions at $v$. Indeed the incident facet normals form a basis. Any family of facets with nonempty intersection has codimension equal to its size by applying this fact at a vertex of the intersection. In particular each facet of $Q_S$ comes from a unique ambient facet cutting it, and the new facets at $v_i$ within $Q_S$ are the restrictions of $G_i$ for $i\in S$.

Group directions with equal $G_i$. Groups therefore restrict by intersection with $S$. A group $B$ of size $b$ gives a simplex $Q_B$. Any two corresponding neighbors share $m-2$ old facets and the new facet, so they are adjacent. The resulting clique of $b+1$ vertices uses all their edges within $Q_B$. Connectivity gives the entire graph. Conversely a triangle through $v$ forces the two new facets to agree by counting common facets of its other endpoints. Excluding simplex faces of dimension $\ell$ bounds every group size by $L=\ell-1$.

## A weighted inequality

For group sizes $b_1,\ldots,b_t$ at $v$ define
$$
 c_Q(v)=m-t,\qquad
 w_Q(v)=\prod_{\alpha=1}^t\frac{2^{b_\alpha}}{b_\alpha+1},\qquad
 W(Q)=\sum_v w_Q(v).
$$
The number $n(Q)$ of facets is at least $m+t=2m-c_Q(v)$ by the old and new facets. We claim $W(Q)\ge 2^m$. For a point the empty product suffices. Passing to an incident facet deletes one direction. For its group of size $b$ the weight ratio is $(b+1)/(2b)$. Therefore
$$
 \sum_{H\ni v}w_H(v)=\tfrac12(m+t)w_Q(v)\le\tfrac12 n(Q) w_Q(v).
$$
Summing and using induction on each facet gives $n(Q)2^{m-1}\le\sum_H W(H)\le n(Q)W(Q)/2$.

## Charging exceptional incidences to smaller faces

Write $a(F)$ for the indicator that a $k$-face $F$ is a cube. Let $b(v,F)$ be one when $n(F)=2k$, $a(F)=0$ and $c_F(v)=0$, zero otherwise. Then
$$
 2^k(2k+1-n(F)-a(F))
 \le\sum_{v\in F}\left(2c_F(v)w_F(v)+b(v,F)\right).
$$
The left side is nonpositive for cubes or more than $2k$ facets. Below $2k$ facets, $2c_F(v)\ge2(2k-n(F))\ge2k+1-n(F)$ at each vertex. In the remaining case each summand is at least its weight since $c_F(v)=0$ implies $w_F(v)=1$. The weighted inequality proves both cases.

Fix $v$. If $b(v,P_S)=1$, the facets of $P_S$ are precisely the $k$ pairs cut out by $H_i,G_i$ for $i\in S$. If the two members of each pair were disjoint, every vertex would select one of each. Keeping any $k-1$ choices gives an edge whose other endpoint must switch the remaining choice. All words would occur, each at most once. This vertex-facet incidence determines the cubical face lattice.

Hence choose one $j\in S$ with $P_S\cap H_j\cap G_j\ne\varnothing$, and put $T=S\setminus\{j\}$. In $P_T=P_S\cap H_j$ the $2(k-1)$ facets from $H_i,G_i$, $i\in T$, occur by the local description. There is exactly one additional facet, cut out by $G_j$. It exists by the choice of $j$, is distinct by simplicity and exhausts the list of possible cuts from $P_S$. If $k=2$ three endpoints are impossible, so the exception cannot occur.

Given $v,T$, the additional facet and its ambient cutting facet are unique. The missing direction $j$ thus belongs to one group of size at most $L$. Charging each exception once yields
$$
 \sum_{F\ni v,\ \dim F=k} b(v,F)\le L\binom d{k-1}.
$$

## Sampling without replacement

Draw $k$ directions successively at $v$ uniformly without replacement. Let $w_i,c_i$ be the weight and repeat count after $i$ draws, starting at $1,0$. Drawing from a fresh group changes neither. Drawing from a group already represented $b\ge1$ times adds one repeat and multiplies the weight by $2(b+1)/(b+2)$. This ratio is at most $4b/3$, and its excess over one is at most $b/3$. Each represented group has at most $L-1$ choices left. Since the multiplicities sum to $i$, with $u_i=(L-1)i/(d-i)$ we get conditionally
$$
 \mathbb E_i w_{i+1}\le(1+u_i/3)w_i,\qquad
 \mathbb E_i(c_{i+1} w_{i+1})\le(1+u_i/3)c_i w_i+(4u_i/3)w_i.
$$
Write $A_i=\prod_{j<i}(1+u_j/3)$. The first estimate gives $\mathbb E w_i\le A_i$. Divide the second by $A_{i+1}$, take expectations and telescope. Since $\sum_{i<k}u_i\le\mu$,
$$
 \mathbb E(c_k w_k)\le A_k\sum_{i<k}\frac{4u_i}{3+u_i}\le\frac43\mu e^{\mu/3}.
$$

## Converting vertex averages to face averages

Orient the edges by a generic linear functional and write $s_v$ for indegree. Every $j$-face has a unique highest vertex. Any $j$ incoming edges span a face with maximum there because the edges generate its tangent cone. Reversing the functional gives
$$
 f_j=\sum_v\binom{s_v}j=\sum_v\binom{d-s_v}j
$$
for the numbers of faces of a simple $d$-polytope.

Use $j\binom sj=(s-j+1)\binom s{j-1}$ in the two sums. The residual term after centering at $d/2$ is nonnegative because
$$
 (s-d/2)\left(\binom s{j-1}-\binom{d-s}{j-1}\right)\ge0 .
$$
Thus $jf_j\ge(d/2-j+1)f_{j-1}$. Each $(k-1)$-face belongs to $d-k+1$ faces of dimension $k$, and each vertex to $\binom dk$. For a uniform $k$-face,
$$
 \begin{aligned}
 \mathbb E_F n(F)&=(d-k+1)f_{k-1}/f_k\le 2k+2x,\\
 \frac{\mathbb E_F f_0(F)}{2^k}
 &=\frac{f_0\binom dk}{2^k f_k}
 \le\prod_{i=0}^{k-1}\left(1+\frac i{d-2i}\right)\le e^{x/2}.
 \end{aligned}
$$
Sum the local inequality over faces, divide by $2^k f_k$ and count its right side by vertices first. Multiplication by $\mathbb E_F f_0(F)/2^k$ converts the uniform incidence average of $2cw+b$ to the required sum. Its two contributions before multiplication are bounded by $8\mu e^{\mu/3}/3$ and $L\binom d{k-1}/\binom dk$. This proves the proportion estimate.

## A rational threshold

Suppose $d\ge C Lk^2$, where $C=11/6$ and $L\ge2$. Set $y=k(k-1)/(Ck^2-k+1)<6/11$. Then
$$
 x\le y/L,\qquad \mu\le(L-1)x/2,\qquad
 x/2+\mu/3\le y/3,\qquad
 Lk/(d-k+1)\le k/(Ck^2-(k-1)/2).
$$
The bound $e^t\le1+t+t^2/(2(1-t/3))$ follows from the series for $0\le t<3$ and gives $e^{2/11}<6/5$ and $e^{3/22}<23/20$. Consequently
$$
 1-p_k\le y\left(\frac2L+\frac85\frac{L-1}L\right)
       +\frac{23k}{20(Ck^2-(k-1)/2)}
 \le\frac95 y+\frac{23k}{20(Ck^2-(k-1)/2)}<1.
$$
For the last strict inequality multiply the remaining slack by $10(11k^2-6k+6)(11k^2-3k+3)$. The result is
$$
 k^2(22k^2-237k+700)+236k^2-450k+180.
$$
The first quadratic has negative discriminant and the second is positive and increasing for $k\ge2$. This proves the dimension bound.

## Finite checks

Run in the code directory with Node.js.

```
node 153-verify.cjs
```

With fixed seed 90215 the run counts 685 examples, including products of simplices and successive truncations. It checks 342,887 faces and 2,192,860 vertex incidences, with 19,175 exceptional incidences, 180 examples marked flag and 230,181 cubical faces. Repeated examples are counted. The checks concern local weights, facet counts, charges and the face recurrence. The dimension threshold follows from the symbolic inequalities.
