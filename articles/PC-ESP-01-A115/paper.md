# Two certificates for a Rado branching problem and a bath overlap estimate

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A115

This article contains two independent short notes. The first gives a 47-leaf certificate and counts the optimal trees under a specified branching rule. The second evaluates the Hellinger cost of shifting a hidden count while keeping a measurement word and derives its leading asymptotic term. The two results have separate hypotheses, proofs and executable checks.

## Part I. A shorter case analysis for a three-color Rado problem

For $k\ge3$ the least interval length forcing a monochromatic solution of $x+(k-1)y=z$ in every three-coloring is $k^3+2k^2-2$. This follows from [Chang, De Loera and Wesley, Theorem 1.2](https://arxiv.org/abs/2210.03262). [Khamseh and Safareh](https://arxiv.org/abs/2611.01714) give a proof on 33 polynomials with 62 leaves and depth eight. We answer the first alternative of [their Section 9, question 2](https://arxiv.org/pdf/2611.01714#page=11) and show optimality within their specified branching model.

Number the polynomials as in [their Table 1](https://arxiv.org/pdf/2611.01714#page=5). The code records each by its coefficients of $k^3,k^2,k,1$ in order. Each takes values in the required interval, as one can check coefficientwise after substituting $k=3+t$. The coefficient vectors of each polynomial minus one and of the upper endpoint minus that polynomial are nonnegative in $t$. For each ordered pair $(x,y)$ look up the coefficient vector of $x+(k-1)y$. A cubic $y$ with positive leading coefficient cannot occur because of the fourth power. The remaining pairs yield 144 identities. Keep $x=y$ and use the set of distinct vertices of each identity as its edge. A coloring of the interval pulls back to a coloring even when some evaluated polynomials coincide.

### Certificate

Vertices 1 and 4 represent $1,k$, which must have distinct colors by $1+(k-1)1=k$. Assign colors one and two respectively. Start all other domains at all three colors. When all other distinct vertices of an edge are forced to color $c$, remove $c$ at the remaining vertex. An empty domain or monochromatic edge is a contradiction. Iterate to closure. The order of deletions does not affect a noncontradictory closure, since a newly forced singleton can only stay forced or become impossible.

If open, split a vertex with exactly two colors left and visit the smaller color first. The preorder list of one-based split vertices is

```
12 14 15 28  5 27 18 13 32 21 27  2  3 31  5  7
 3  2 17  7 25 26 28 31  7  5 17  5 14 17 31 18
28 27  5  7  7 28 14  5 15 24 17 13  9  2
```

Every requested split is legal after closure. Reading the list recursively closes all 47 leaves after 46 splits at maximum depth seven. This proves the upper-bound certificate on the given polynomials.

### Optimality and counting

Take the initial assignment and closure rule of [Section 5.1](https://arxiv.org/pdf/2611.01714#page=7). For each closed state compute independently the minimum leaf count $L$ and minimum depth $H$. At contradiction use $(1,0)$, and at an open state without a legal split use infinities. For each legal split with children $u,v$ take
$$
 L=\min (L_u+L_v),\qquad H=\min(1+\max(H_u,H_v)).
$$
The minima run over splits separately. This is exhaustive by induction on the number of unassigned vertices. A noncontradictory child needs at least two leaves and depth at least one if it admits any proof. These lower bounds allow pruning whenever neither minimum can improve. The depth program uses 100000 as a cap for larger or impossible costs. Applying a common cap at every stage preserves both minima below the cap by monotonicity and nonnegativity. It examines 16963 noncontradictory states for the given initialization and returns $(47,7)$, simultaneously attained by the certificate.

Count trees with distinct ordered split choices, ignoring the order of forced deletions and choice of a final contradictory edge. At each state keep a histogram by depth of the leaf-minimal trees. Start with one tree of depth zero at contradiction. Discard splits whose total leaf count exceeds the minimum. For every remaining split combine each pair of child bins $i,j$ by adding the product of their counts to bin $1+\max(i,j)$. No leaf-minimal tree can use a nonminimal subtree. Equality must be retained in the pruning tests. The result at the root is
$$
 \begin{array}{c|r}
 \text{depth}&\text{trees with 47 leaves}\\ \hline
 7&5\,909\,760\,000\\
 8&203\,719\,968\,000\\
 9&38\,531\,808\,000
 \end{array}
$$
Thus there are $248\,161\,536\,000$ leaf-minimal trees. Of the seven other initial pairs coming from two-vertex edges, only $(4,12)$ and $(12,25)$ allow another split. Their minima are $(47,7)$ and $(48,8)$. No claim is made about other proof rules or a minimum universal polynomial set.

Run in the code directory. The tree checker scans all identities. The optimizers also use an incidence list to propagate new singletons. The rescan uses full closure for the root histogram.

```
node rado-tree.cjs
node rado-depth.cjs
node rado-histogram.cjs
node rado-rescan.cjs
```

## Part II. A shifted count observed through a binary channel

Let the hidden labels be independent Bernoulli variables of parameter $2/3$. Observe each through an independent bit flip of probability $0\le h\le1/2$. Write $Q$ for the observed word and $S$ for the hidden count of ones in $n$ trials. We compare the joint laws of $(Q,S)$ and $(Q,S+1)$ by
$$
 H^2(P,R)=\sum_z(\sqrt{P(z)}-\sqrt{R(z)})^2.
$$
This intermediate distance occurs in proofs for spectral sectors of bath measurements, as in [companion note PC-ESP-01-A113](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A113/paper.md). It is a distance between two classical distributions. Background on conditional bath measurements is given by [Nistal](https://aixiv.online/abs/2612.04111) and [Wang, Gu and Qiu](https://arxiv.org/abs/2612.22372).

Write $s=(2-h)/3$, $p_1=2(1-h)/(2-h)$, $p_0=2h/(1+h)$ and
$$
 V=s p_1(1-p_1)+(1-s)p_0(1-p_0).
$$
At $h=0$ the word determines the count, so the squared distance is two. For each fixed $h>0$, the squared distance $D_n$ satisfies
$$
 \frac1{4nV+1}\le D_n\le\frac1{(n+1)s p_1(1-p_1)},\qquad
 D_n=\frac{1}{4nV}+O_h(n^{-3/2}).
$$

### Finite bounds

Conditionally on a word with $m_1$ ones and $m_0=n-m_1$ zeros the count is the sum of two independent binomials $X_i$ of sizes $m_i$ and parameters $p_i$. The joint squared distance is the average of the conditional distances. Put $V_m=\sum_i m_i p_i(1-p_i)$. For the conditional laws of the count and its translate, use their mean difference one and center at the midpoint of their means. Cauchy-Schwarz applied to the difference of square roots times their sum gives
$$
 1\le H^2\cdot 2(2V_m+1/2).
$$
Jensen's inequality gives the lower bound. For the upper bound shift just the first binomial before adding the other. With respect to $\operatorname{Bin}(m+1,p)$ the densities of $\operatorname{Bin}(m,p)$ and its translate are $(m+1-z)/((m+1)(1-p))$ and $z/((m+1)p)$. Their weighted average with weights $1-p,p$ is one. The sum of their square roots is at least one, so the squared distance is at most the second moment of their difference, $1/((m+1)p(1-p))$. Addition cannot increase Hellinger distance by Cauchy-Schwarz on each fiber. Use $\mathbb E[1/(m_1+1)]\le1/((n+1)s)$.

### The asymptotic constant

Except on an event of exponentially small probability both sizes are at least a positive constant times $n$ by binomial concentration. On these words lift the shift to the pair by shifting just component $i$ with probability $\lambda_i=m_i p_i(1-p_i)/V_m$. The pushed-forward sum has exactly the desired translated law. On the original support the likelihood ratio of the new pair is
$$
 R=\sum_i\lambda_i\frac{X_i(1-p_i)}{(m_i-X_i+1)p_i}.
$$
The mass lost outside this support is at most $\sum_i p_i^{m_i}$. Put $Y_i=X_i-m_i p_i$. On $|Y_i|\le m_i(1-p_i)/2$ the individual ratio minus one equals
$$
 \frac{Y_i}{m_i p_i(1-p_i)}+
 O_h\!\left(m_i^{-1}+Y_i^2/m_i^2\right)
$$
by expanding the denominator once. Outside this event the ratio is $O_h(n)$ and the probability exponentially small. Centered binomial moments of orders two, four and six are $O_h(n),O_h(n^2),O_h(n^3)$ by expanding the sums and omitting terms with singleton indices. The combined remainder is therefore $O_h(n^{-1})$ in both second and third mean. Independence gives
$$
 \mathbb E(R-1)^2=1/V_m+O_h(n^{-3/2}),\qquad
 \mathbb E|R-1|^3=O_h(n^{-3/2}).
$$
For $r\ge0$ the difference between $(\sqrt r-1)^2$ and $(r-1)^2/4$ is bounded in absolute value by a constant times $|r-1|^3$, by Taylor expansion near one and a direct bound elsewhere. Thus the lifted distance bounds the conditional cost by $1/(4V_m)+O_h(n^{-3/2})$. Since $V_m$ is bounded below by a positive multiple of $n$ and $\mathbb E|V_m-nV|=O_h(\sqrt n)$, averaging and using the lower bound proves the claim.

### Independent numerical checks

The four columns after $n$ use $h=0,0.01,0.1,0.5$ respectively.
$$
 \begin{array}{r|rrrr}
 1&2.000000&1.812383&1.434315&1.057191\\
 8&2.000000&1.270334&0.369636&0.154547\\
 32&2.000000&0.691111&0.089958&0.035197\\
 128&2.000000&0.203317&0.022614&0.008788\\
 256&2.000000&0.099454&0.011322&0.004394
 \end{array}
$$
Run in the code directory.

```
node bath-overlap.cjs
python -B overlap-bounds.py
```

The first calculation convolves conditional binomials in binary64. The second certifies rounding by integer square roots. For $h=a/m$ and $j$ observed ones, a specific word has joint count numerators given by the coefficients of
$$
 (a+2(m-a)z)^j(m-a+2az)^{n-j}
$$
over $(3m)^n$. Multiply by $\binom nj$ for the word count. Products of adjacent coefficients give the radicands for the affinity. The check rounds each square root outward at scale $10^{16}$ and verifies that both bounds on the final squared distance round to the printed six places.
