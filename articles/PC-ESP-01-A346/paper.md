# Multiplicative dependence from congruences and weighted prime heights

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A346

**Abstract.** A congruence and a logarithmically weighted bound on prime valuations force two positive rationals to be multiplicatively dependent once the modulus is sufficiently large. The first use of the Subspace Theorem keeps track of the prime factors of the modulus at the chosen places and elsewhere. The second handles exceptional polynomial relations. The application is to the row problem of [companion note PC-ESP-01-A345](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A345/paper.md).

## A weighted height lemma

For a positive rational $z$ define

$$
 B(z)=\sum_p |v_p(z)|(\log p)^2.
$$

Logs are natural. The function is subadditive under multiplication, invariant under inversion and at most $(\log r)^2$ on positive integers $r$.

**Lemma.** For fixed $K>0$ and sufficiently large $q$, let $u,v$ be positive rationals with numerators and denominators coprime to $q$. If $u\equiv v\equiv1\bmod q$ and $B(u)+B(v)\le K\log q$, then $u^a v^b=1$ for some integers $a,b$ not both zero. Each congruence may independently have sign minus, by applying the lemma to the squares with $2K$.

This is an application of the Subspace Theorem. Related general results on greatest common divisors appear in [Corvaja and Zannier](https://arxiv.org/abs/math/0311030) and in [Xiao on almost units](https://arxiv.org/abs/2110.01751). We give the reduction with the exceptional sets included. We do not claim a new form of the underlying theorem.

## Normalizations

Use the usual absolute value and $|p|_p=p^{-1}$. Write $\|Y\|_w=\max_i|Y_i|_w$, $h(Y)=\sum_w\log\|Y\|_w$ and $h(z)=h(1,z)$ for scalars. For fixed finite $S$ containing infinity and $m\ge2$ independent rational forms $L_{w,i}$ in $m$ variables at each $w\in S$, put

$$
 \mathcal D(Y)=\sum_{w\in S}
 \left(m\log\|Y\|_w-\sum_{i=1}^m\log|L_{w,i}(Y)|_w\right).
$$

By the [Subspace Theorem as stated by Xiao, Theorem 2.1](https://arxiv.org/pdf/2110.01751#page=8), with projective dimension $m-1$, the condition $\mathcal D(Y)\ge(m+\epsilon)h(Y)$ for fixed $\epsilon>0$ puts the nonzero rational vectors in finitely many proper rational subspaces. For the finite-place version compare [Schlickewei's theorem in Evertse's notes](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1). Scale to primitive integral coordinates, so the norms at finite places are one. Use a smaller positive exponent to accommodate a strict inequality, treating bounded projective height separately. A vanishing form itself supplies a hyperplane. Finitely many choices of bases can be handled by taking a union.

Suppose there is a sequence of multiplicatively independent counterexamples with $q\to\infty$. Take $S$ to include all primes up to $R$. Write

$$
 H=h(u)+h(v),\quad E=\sum_{p\notin S}(|v_p(u)|+|v_p(v)|)\log p,\quad A=K/\log2.
$$

Then $H\le A\log q$ and $E\le K\log q/\log R$. Thus we can fix $S$ before passing to the limit so that $E$ is any prescribed small fraction of $\log q$.

## Obtaining a polynomial relation

Fix $d\ge2$ and list $z_j=u^i v^k$ for $0\le i,k\le d$ with $z_0=1$, $m=(d+1)^2-1$. All values are distinct. For $Y=(z_j-1)_{j=1}^m$ we have $h(Y)\le dH+\log2$ by bounding each monomial locally, paying a factor two for subtraction at infinity. Factor $q=q_S q_o$ according as its prime powers are in $S$ or outside. For $p\mid q$ every difference of the monomials has absolute value at most $|q|_p$. Estimating outside $S$ gives

$$
 \sum_{w\in S}\log\|Y\|_w\ge h(Y)+\log q_o-dE .
$$

At each $w\in S$ choose $\ell$ minimizing $|z_\ell|_w$ and take the $m$ forms $z_j-z_\ell$ for $j\ne\ell$. They are an invertible change from differences based at zero. The absolute value of each is bounded by $|z_j|_w$ at finite places and $2|z_j|_w$ at infinity. At $p\mid q_S$ we gain the extra factor $|q|_p$ since all monomials are units there. Consequently

$$
 \sum_{w\in S}\sum_{j\ne\ell(w)}\log|z_j-z_{\ell(w)}|_w
 \le -m\log q_S +m\log2+(m+1)dE+dH.
$$

Indeed the product formula bounds the sum of the logs of all monomials on $S$ by $(m+1)dE$. Omitting the smallest at each place costs at most $dH$ by summing the positive parts of the logs of $1/u$ and $1/v$. Hence

$$
 \mathcal D(Y)\ge m h(Y)+m\log q-dH-(2m+1)dE-m\log2 .
$$

This uses both factors of $q$. Choose $d$ so large that $dA\le m/4$, then choose $R$ so large that $(2m+1)dK/\log R\le m/4$. For large $q$ the excess over $mh(Y)$ is at least $(m/3)\log q$. The height bound permits a fixed positive $\epsilon$. On an infinite subsequence there is therefore a fixed nonzero rational relation on the differences, hence a fixed nonzero polynomial relation on $u,v$.

## Eliminating the exceptional relation

Among all such relations valid on an infinite subsequence choose one with as few monomials as possible. Combine equal powers and write $\sum_{i=1}^k t_i=0$ with $t_i=c_i u^{a_i}v^{b_i}$ and $c_i\in\mathbb Q^\times$. For $k=2$ a ratio of distinct monomials is constant and congruent to one modulo unbounded $q$. The difference of its reduced numerator and denominator must vanish, contradicting independence.

Otherwise take $D\ge1$ bounding all exponents and put $T=(t_1,\ldots,t_k)$, $Y'=(t_1,\ldots,t_{k-1})$, $m'=k-1$. We have

$$
 \log q-O(1)\le h(T),\qquad h(Y')\le h(T)\le DH+O(1).
$$

For the lower bound the ratio of two distinct monomials is unequal to one yet congruent to it. Its reduced numerator and denominator differ by at least $q$. Fixed coefficients change this height by a bounded amount, and the height of a coordinate ratio is bounded by the vector height.

Enlarge $S$ to include all primes of the $c_i$ and ensure $2kDE\le(\log q)/4$. At each place omit a term of maximum absolute value. The remaining $m'$ terms are independent forms on $Y'$ because $t_k=-\sum_{i<k}t_i$. The product formula and the bounds outside $S$ give

$$
\begin{aligned}
 \sum_{w\in S}\sum_i\log|t_i|_w&\le kDE,\\
 \sum_{w\in S}\log\|T\|_w&\ge h(T)-DE,\\
 \sum_{w\in S}\log\|Y'\|_w&\ge h(Y')-DE.
\end{aligned}
$$

Subtract the second sum from the first to estimate the forms. Thus $\mathcal D(Y')\ge m'h(Y')+h(T)-2kDE$. For large $q$ the excess is at least $(\log q)/2$. Applying the theorem again gives a fixed relation on at most $k-1$ terms along an infinite subsequence, contradicting minimality. The lemma follows without a squarefree restriction or a lower bound on the least prime of $q$. This proof supplies no effective starting modulus.

## Arithmetic checks

Run the following in the code directory.

```
node 172-places.cjs
```

The program checks local bounds on $u=(q+a)/a,\ v=(q+b)/b$ with admissible denominators. It exponentiates the inequalities and compares integers. Among 3096 examples, 1086 have all prime factors of the modulus in the chosen set, 1131 have all outside and 879 have both types. These examples test the local arithmetic. The subsequence arguments are theoretical.
