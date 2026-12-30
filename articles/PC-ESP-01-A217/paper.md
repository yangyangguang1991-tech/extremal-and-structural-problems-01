# Covering radii at prescribed dual distance and a restriction on quadratic centers

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A217

For a binary linear code $C\subseteq\mathbb F_2^n$ write $R(C)=\max_y\operatorname{dist}(y,C)$ in Hamming distance and $d=d(C^\perp)$ for its actual dual distance. [Bazzi, Section 10, third question](https://arxiv.org/pdf/1707.00552#page=19) asks for codes with $d\to\infty$, $d=o(n)$ and

$$
                           R(C)\ge n/2-O(\sqrt{nd}).
$$

The [distribution problem PC-ESP-01-A215](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A215/paper.md) allows arbitrary probability weights. Taking the linear span of a support can decrease its covering radius. Here we obtain two simultaneous bounds at prescribed actual distance and a restriction on possible centers for one family. The question for unrestricted centers remains open in this analysis.

[Bazzi's later paper, Sections 1 and 2.5](https://arxiv.org/pdf/1707.06628#page=8) discusses the volume and dual BCH estimates and distinguishes worst-case covering from covering almost all points. [Boyvalenkov, Ozbudak and Stoyanova, Theorem 6.3](https://arxiv.org/pdf/2605.03589#page=16) obtain $R\ge2^{m-1}-1-(e-1)2^{m/2}$ for length $2^m-1$ and strength $2e$ under their properties P1 and P2. We will use a direct sum and dimension reduction to handle arbitrary lengths. The alternating form calculation is in the setting of [Delsarte and Goethals](https://cir.nii.ac.jp/crid/1362262943463735424). See also [Abiad, Alfarano and Ravagnani](https://arxiv.org/pdf/2405.09254) for bounds in the alternating rank metric. We derive all the needed moment identities.

## Arbitrary length and prescribed distance

**Proposition.** Let $3\le d\le n$, $r=\lfloor d/2\rfloor$, $S=\sum_{h=1}^{d-1}\binom nh$ and $K=\lfloor\log_2 S\rfloor+1$. Expand $n-d=\sum_{i=1}^L q_i$ in distinct powers of two, allowing the empty expansion. There is one code of dimension at most $K$ and actual dual distance $d$ satisfying

$$
 \frac n2-R(C)\le\min\left\{\frac d2-1+L+(r-1)\sum_i\sqrt{q_i},
                         \sqrt{\frac{n(K+1)\log 2}{2}}\right\}.
$$

In particular for $d=o(n)$ the deficit is $O(\min(d\sqrt n,\sqrt{nd\log(n/d)}))$.

Start with the even-weight code of length $d$. Its dual is spanned by the all-ones vector and its covering radius is one. At each $q=q_i\ge2$ take all words on $\mathbb F_q^\times$ of the form

$$
           x\longmapsto\operatorname{Tr}_{q/2}
                          \left(\sum_{j=1}^r a_j x^{2j-1}\right),
                         \qquad a_j\in\mathbb F_q,
$$

and append one unrestricted bit. Any dual word vanishes on this bit. Its support $U$ among the other coordinates satisfies $\sum_{x\in U}x^h=0$ for odd $h$ from one through $2r-1$ by nondegeneracy of the trace pairing. Repeated squaring supplies all exponents through $2r$. For $1\le|U|\le2r$ the first $|U|$ equations would give a Vandermonde matrix times an invertible diagonal matrix annihilating the vector of ones. Thus this block contributes no dual distance below $2r+1$.

A nonzero formal polynomial $P$ above has odd highest degree. The additive character Weil bound, in its classical [Carlitz-Uchiyama application reviewed by Voloch](https://web.ma.utexas.edu/users/voloch/Preprints/bch.pdf#page=2), gives

$$
          \left|\sum_{x\in\mathbb F_q}(-1)^{\operatorname{Tr}_{q/2}P(x)}\right|
                       \le(\deg P-1)\sqrt q\le(2r-2)\sqrt q.
$$

Counting zeros and deleting the origin shows that distance to all ones is at least $q/2-1-(r-1)\sqrt q$. This also holds for the zero polynomial. An unrestricted bit leaves the radius unchanged. Use a single unrestricted bit when $q_i=1$, for which the lower bound is vacuous.

The direct sum $C_0$ has additive covering radii and dual distance exactly $d$. Sample $K$ independent uniform words from it. Each vector of weight one through $d-1$ is orthogonal to them all with probability $2^{-K}$. Since $S2^{-K}<1$ some span $C$ still has dual distance at least $d$, with equality forced by the first block. Passing to a subcode cannot decrease radius. This proves the first bound.

For this same $C$, a uniformly random center lies at distance below $n/2-u$ from the code with probability at most $2^K e^{-2u^2/n}$ by Hoeffding's inequality and a union bound. The second choice of $u$ gives probability at most $1/2$. Finally $L=O(\log(n+1))$ and $\sum\sqrt{q_i}\le(1+\sqrt2)\sqrt{n-d}$. Indeed for largest term $q$ and remainder $v<q$ use induction and $(\sqrt{q+v}+\sqrt v)/\sqrt q\le1+\sqrt2$. The standard binomial sum bound $\log S=O(d\log(n/d))$ in the stated regime finishes the proof.

## A restriction on quadratic centers

Let $s\ge2$, $m>2s$, $q=2^m$, $n=q-1$. Now $C$ is precisely the trace code above with $r=2^{s-1}+1$ and no appended bit. Regard $V=\mathbb F_q$ as an $m$-dimensional binary space. Let $\mathcal Q$ consist of restrictions $f^\times$ to the nonzero coordinates of all Boolean functions of algebraic degree at most two, including linear and constant terms.

**Proposition.** We have $2^s+3\le d\le2^{s+1}-1$ and

$$
      \operatorname{dist}(f^\times,C)
      \le q/2-2^{s-1-(m\bmod2)/2}\sqrt q-f(0).
$$

For even $m$ the all-ones distance is $q/2-1-2^{s-1}\sqrt q$ and no quadratic center exceeds it by more than one. For odd $m$ all ones attains the maximum among quadratic centers. In particular as $s\to\infty$, centers at distance $o(d\sqrt n)$ from $C+\mathcal Q$ have deficit at least $\Omega(d\sqrt n)$ by translation and the triangle inequality.

The lower bound on $d$ was proved above. Take any binary subspace of $V$ of dimension $s+1$. Every positive exponent up to $2^s+1$ has binary weight at most $s$. Since Frobenius powers are linear, the corresponding monomials have binary degree at most $s$ on the subspace. Each term omits a coordinate, so its sum there is zero in characteristic two. Deleting zero leaves a dual support of size $2^{s+1}-1$.

For such a function $f$ write $B_f(x,y)=f(x+y)+f(x)+f(y)+f(0)$. The code includes all linear functions and the punctured words of

$$
             Q_a(x)=\operatorname{Tr}_{q/2}\sum_{j=1}^s a_j x^{2^j+1}.
$$

In the space $\mathcal A$ of alternating forms let $\mathcal D=\{B_{Q_a}\}$. We have $B_{Q_a}(x,y)=\operatorname{Tr}_{q/2}(yL_a(x))$ with

$$
       L_a(x)=\sum_{j=1}^s(a_j x^{2^j}+a_j^{2^{m-j}}x^{2^{m-j}}).
$$

All exponents are distinct and below $q$, so $|\mathcal D|=2^{ms}$. Identify the dual of $\mathcal A$ with $\bigwedge^2 V$ by evaluation. A nonzero element of rank $2b$ is a sum $\sum_{i=1}^b x_i\wedge y_i$ with all $2b$ vectors independent by the alternating normal form. If it annihilates $\mathcal D$ then

$$
        \sum_{i=1}^b(x_i^{2^j}y_i+y_i^{2^j}x_i)=0,\qquad 1\le j\le s .
$$

The identity at zero index is automatic. Applying the inverse Frobenius $j$ times gives the corresponding negative indices. If $b\le s$, the first $2b$ consecutive equations starting at $-s$ give a Moore matrix annihilating the nonzero column $(y_1,x_1,\ldots,y_b,x_b)^\top$. A row dependence would give a nonzero linearized polynomial of degree at most $2^{2b-1}$ vanishing on the entire span of the $2b$ transformed independent vectors, a contradiction. Thus no nonzero annihilator has rank at most $2s$.

## Moments on each coset

Set $z(B)=2^{-\operatorname{rank}B}$. The average of every real polynomial in $z$ of degree at most $s$ on $T+\mathcal D$ equals its average on $\mathcal A$. Indeed for the monomial of degree $i$ take $\omega=\sum_{\ell=1}^i u_\ell\wedge v_\ell$ with independent uniform vectors. Averaging $(-1)^{\langle B,\omega\rangle}$ first over the $v_\ell$ and then the $u_\ell$ gives $z(B)^i$. Averaging over the coset first leaves only $\omega=0$ since the rank is at most $2i$. This agrees with averaging over all forms.

Write $t=\lfloor m/2\rfloor$ and $P_{t,j}(z)=\prod_{h=t-j+1}^t(z-4^{-h})$ for $0\le j\le t$. Then

$$
      \mathbb E_{\mathcal A} P_{t,j}(z(B))/P_{t,j}(1)
                    =2^{-(2\lceil m/2\rceil-1)j}.
$$

Here is a direct verification. For $j=0$ the assertion is immediate. Border a uniform alternating matrix of size $m-1$, writing $z$ for its inverse rank power. The new column above the diagonal belongs to its image with probability $2^{1-m}/z$. In that case rank is unchanged, otherwise it increases by two, by elimination in alternating normal form. Hence the conditional mean of $P_{t,j}$ for $j\ge1$ is

$$
      4^{-j}P_{t-1,j}(z)+2^{1-m}(1-4^{-j})P_{t-1,j-1}(z).
$$

Indeed $P_{t,j}(z/4)=4^{-j}P_{t-1,j}(z)$ and the difference from $P_{t,j}(z)$ uses the common $j-1$ factors and the factor $(1-4^{-j})z$. At $j=t$ extend the product convention to include $z-1$ in $P_{t-1,t}$. When $m=2t+1$ the conditional mean reduces to $4^{-j}P_{t,j}(z)$ and induction gives the result. When $m=2t$ induction gives the expectation

$$
 2^{-(m-1)j}\{4^{-j}P_{t-1,j}(1)+(1-4^{-j})P_{t-1,j-1}(1)\}
                 =2^{-(m-1)j}P_{t,j}(1).
$$

At $j=t$ the first term vanishes for every possible previous rank. This proves the formula.

On the rank spectrum the normalized polynomial is nonnegative, equals one at rank zero and vanishes at ranks above $2(t-j)$. For even $m$ use $j=s$ and for odd $m$ use $j=s-1$. In each case the mean is strictly larger than $2^{-ms}$, the maximum contribution of rank zero to a coset average. Every coset therefore contains a form of **positive** rank $u$ at most $m-2s$ in even dimension and $m-2s+1$ in odd dimension. For odd $m$ outside the zero coset use $j=s$ instead to get $u\le m-2s-1$ since rank zero is absent.

## Sharpness in the alternating subspace and conversion to distance

The positive rank bound is sharp in the zero coset. For a nonzero member raise $L_a(x)$ to the $2^s$ power and reduce Frobenius exponents modulo $m$. The result is a nonzero linearized polynomial of degree at most $2^{2s}$. Thus the radical has dimension at most $2s$, and evenness of rank supplies the additional unit when $m$ is odd. For odd $m\ge2s+3$ the largest minimum rank over all cosets is exactly $m-2s-1$. Indeed adjoin the next lag $2^{s+1}+1$ with any fixed nonzero coefficient and apply the same radical bound with $s+1$. Every form in that coset has rank at least $m-2s-1$, and the moment bound gives equality. When $m=2s+1$ the space is already full by dimension.

Apply the positive rank statement to $T=B_f$, taking $h=f+Q_a$ with polar rank $u>0$. For a linear form $\ell$ put $S_\ell=\sum_{x\in V}(-1)^{h(x)+\ell(x)}$. Squaring and grouping by differences gives

$$
          S_\ell^2=q\sum_{v\in\operatorname{rad} B_h}
                       (-1)^{h(v)+h(0)+\ell(v)} .
$$

Since $h+h(0)$ is linear there, the only values are $0,\pm2^{m-u/2}$. The first and second sums over $\ell$ are $(-1)^{h(0)}q$ and $q^2$. Thus exactly $2^{u-1}+(-1)^{h(0)}2^{u/2-1}$ choices attain the positive value. This number is positive for every admissible $u$, which explains the exclusion of rank zero.

The corresponding distance before puncturing is $q/2-2^{m-u/2-1}$. Puncturing subtracts $f(0)$, proving the proposition's inequality. At even $m$ and the all-ones center the Weil lower bound coincides with this value. At odd $m$ and $B_f\notin\mathcal D$ the stronger rank bound gives distance at most $q/2-2^{s-1/2}\sqrt q$, strictly below the all-ones lower bound $q/2-1-2^{s-1}\sqrt q$. If $B_f\in\mathcal D$, subtracting a code quadratic leaves an affine function, hence distance zero or the all-ones distance. This proves maximality as claimed.

## Remaining problem and finite checks

For generator columns $g_i$ the dual distance is the smallest size of a nonempty zero-sum set of column indices, and

$$
       n-2R(C)=\min_{\epsilon_i=\pm1}\max_x
                \sum_{i=1}^n\epsilon_i(-1)^{\langle x,g_i\rangle}.
$$

This follows by writing twice the Hamming distance as $n$ minus the signed correlation. The target requires a one-sided maximum of order $\sqrt{nd}$. Our simultaneous construction still allows a factor of order $\min(\sqrt d,\sqrt{\log(n/d)})$. The obstruction uses quadratic polarization and does not control arbitrary signs.

Run the following with Python 3 and assertions enabled in the code directory.

```
python -B alt-moments.py
```

The program verifies the bordering recurrence and normalized moments through dimension 30 by rational arithmetic. At $s=2$ it also constructs the binary alternating spaces and enumerates all cosets in dimensions five through seven. The minimum positive rank is two in the single five-dimensional coset and all eight six-dimensional cosets. In dimension seven, 127 cosets have minimum positive rank two and one has minimum positive rank four.
