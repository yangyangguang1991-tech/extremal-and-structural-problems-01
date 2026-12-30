# An explicit choice of the affine tests

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](explicit-tests.pdf) · [TeX](explicit-tests.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/explicit-tests.md)

## Statement

The choice of right sides in Section 3 of the [main proof](sharp.md) can be made deterministically. The bound remains
$$
\nu_r(d+r,q)=\Theta_{d+r}\!\left(q^{(d+1)r}\right)
$$
for fixed positive vector dimension $d$ and codimension $r$, including $d,r\ge7$. This variant uses more positions. Its constants need not improve those of the counting argument. It addresses the order question in [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24).

## Construction

Take $d\ge2$ and $k=d+r$. Define the integer
$$
T=\sum_{s=1}^{d-1} s\binom{k}{s+2}.
$$
In Section 2 of the main proof replace $J$ by $1+\max(kd,T)$ and use $E=2J$ throughout. In particular choose $N$ only after making this change, using $F=32M(E+1)$ and $N>F+E+2$ from Section 5. The number $M$ there depends only on $d,r$. We may further require $q\ge2N$, since the proof treats finitely many smaller fields separately.

Choose $n_*$ distinct elements $\tau_1,\ldots,\tau_{n_*}$ of the field, for example the first ones in lexicographic order in the specified prime-field basis. For every retained triple $(i,h,S)$ with $S=\{j_1<\dots<j_s\}$ use
$$
v_{j_b}=\tau_l^{\,b},\qquad 1\le b\le s,
$$
at position $l$ on its normalized slice. The same sequence works for all triples and all spaces. In an extension field $\tau_l$ is a field element from this list. Integer indices reduced modulo the characteristic would generally repeat.

## Verification

Fix a space and a leading pivot. The possible values of the coordinates in $S$ form an affine subspace of $\mathbb F_q^s$ with direction rank $\rho$ given by the lower rows. If $\rho<s$, this affine subspace lies in a hyperplane
$$
c_1 X_1+\dots+c_s X_s=b,\qquad (c_1,\dots,c_s)\ne0 .
$$
Consequently every nonempty test at this triple gives a root of the nonzero polynomial $\sum_{j=1}^s c_j z^j-b$. There are at most $s$ such positions over any field. The empty selection of coordinates has full rank zero and contributes no exceptions.

There are at most $\binom{k}{s+2}$ triples of size $s$. Indeed the least and greatest elements of a chosen $(s+2)$-set must be $i$ and $h$, respectively. Thus **each** space has at most $T<J$ bad positions, simultaneously for all spaces. For a pair of spaces there are at most $2T<E$ positions bad for either member. In particular at least $N-E>F$ common good positions remain.

The new $E$ is a dimension-dependent constant. The exceptional difference set still has size $O_k(q^{2E/N})$. The auxiliary representation has capacity exponent $F/(8NM)=4(E+1)/N>2E/N$. It therefore fits the same slots, whose aggregate size per position is at most $q^{1/(4N)}$. In the main terms the size of an ambient slice is unchanged by its right side. The original cost estimates and the coefficient comparisons in Sections 4–6 follow with the new constants. Sections 7–8 need only the bound on common bad positions. Section 9 does not discard positions. This proves the replacement.

No random selection of colors is needed either. In large extension degree include all differences with at most the allowed number of nonzero blocks. In the short-extension case include the differences satisfying the necessary bound $|z_j|\le B/D$ of Section 2 outside the allowed number of exceptions. These symmetric supersets obey the same counting bounds by the arguments there. Greedy coloring in field order, with the smallest available color at every step, fixes the labels. The position index used in integer interpolation in Section 5 remains the ordinary integer $l$.

## Finite checks

Run **python -B test-curve.py** with Python 3.10 or newer and assertions enabled. The program enumerates all affine hyperplanes in the indicated dimensions over four fields, including a field of characteristic two and extension degree three. It checks the root count and its attainability, then compares direct triple counts to the formula for $T$. The symbolic polynomial bound above covers all dimensions and all prime powers.
