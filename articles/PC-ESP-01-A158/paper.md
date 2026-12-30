# Sampling perfect matchings in arrays with equal row and column products

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A158

We give a sampling proof that uses only the row and column products of a square array. Its two steps recover a positive proportion of the rows and then all remaining rows. A separate logarithmic bound by linear algebra appears in [companion note PC-ESP-01-A159](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A159/paper.md). The purpose here is to isolate what can be proved by sampling matchings and reconstructing individual coordinates.

## The counting statement

Fix $n\ge2$. Allow an arbitrary integer offset $c_{ij}$ and a sign $\epsilon_{ij}\in\{-1,1\}$ in each cell. For integers $|x_j|,|y_i|\le H$ put

$$
             d_{ij}=|y_i+\epsilon_{ij}x_j+c_{ij}|.
$$

Require $1\le d_{ij}\le H$ and equality of all $2n$ row and column products to one positive integer $C$. There is an absolute $K$ such that the number of ordered pairs of lists is

$$
                    O_{n,\varepsilon}(H^{K n^{1/3}+\varepsilon})
                    \qquad (H\ge2).
$$

The constant is uniform in the offsets. The proof uses $H^{o_n(1)}$ for a bound of size $O_{n,\eta}(H^\eta)$ for every $\eta>0$. In particular this covers any fixed number, depending on $n$, of divisor choices for known integers up to $H^{O_n(1)}$. We count possible descriptions of solutions. Index sets and signs cost bounded factors for fixed $n$. The descriptions need only recover actual solutions.

Once all the $y_i$ and one $x_j$ are known, this column gives $C$. Each remaining entry in the first row is a divisor of $C$ and its sign then determines the corresponding $x$. Thus the last step costs $H^{o_n(1)}$.

## Ideal equal sums of powers

Consider ordered lists $x,y\in\{1,\ldots,\lfloor H\rfloor\}^n$ with equal power sums of degrees $1,\ldots,n-1$. The diagonal consists of pairs with identical multisets. Off the diagonal the monic polynomials with these two root lists differ by a nonzero integer constant, by Newton's identities. Evaluating at every root shows that the array $|y_i-x_j|$ has no zero and that every row and column product is the absolute value of this constant. Repetitions within one list cause no problem.

For $n\ge4$ the classical exponent from [Vaughan and Wooley, Theorem 1](https://www.math.purdue.edu/~twooley/publ/1997%20svmt.pdf#page=1) is $\min_{1\le l\le n}(l+n/l)$ over integral $l$, up to an arbitrarily small loss. Their argument already uses the product structure. Small orders can have much sharper individual bounds. Throughout, an estimate for the number of off-diagonal pairs gives no existence result.

In particular the sampling bound applies to these off-diagonal pairs.

## Matchings, large exponents and medians

It suffices to treat large $n$, increasing $K$ for the rest. Use

$$
         \alpha=4n^{-2/3},\qquad m=\lfloor1/\alpha\rfloor,\qquad
         e_p=v_p(C).
$$

For each prime dividing $C$, the matrix of valuations of the entries has every row and column sum equal to $e_p$. By Hall's theorem the associated regular bipartite multigraph can be decomposed into perfect matchings. Distinguish all $e_p$ copies, even if their permutations $\sigma$ agree. Each copy has weight $\log_H p$ and contributes once to each cell $(i,\sigma(i))$ it uses. The total weight at every cell is at most one.

Record the integer

$$
               R=\prod_{e_p>m}p^{\lceil e_p/m\rceil}
                 \le H^{2n/m}.
$$

The part $b_{ij}$ of each entry supported on these primes divides $R^m$ and can be recorded at negligible additional cost. Write $l_{ij}=d_{ij}/b_{ij}$. In each row any remaining prime occurs in at most $m$ columns.

Take a sample median $q_i$ of $\log_H l_{ij}$ in row $i$, with at least half the values on either weak side. There is a nonempty set $J$ of $O(\log n)$ columns containing for each $i$ an index $j_i$ with $l_{ij_i}\le H^{q_i}$. Indeed take $\lceil2\log_2 n\rceil+1$ uniform samples with replacement and use a union bound. Record the indices and the $x_j$ for $j\in J$. In all rows with $q_i\le\alpha$, record $l_{ij_i}$ and the sign inside the absolute value. This costs a factor at most $2^n H^{n\alpha}$ and determines the corresponding $y_i$.

## Sampling a positive proportion

Choose column and row sets $A,B$ by independent Bernoulli trials with probability $\alpha$. Fix a row $i$ with $q=q_i>\alpha$. For this calculation alone reduce the weights of the remaining matching copies to $0\le w_\sigma\le\log_H p$ so that

$$
       \sum_{\sigma(i)=j}w_\sigma=\min(q,\log_H l_{ij}),\qquad
       nq/2\le W=\sum_\sigma w_\sigma\le nq.
$$

Here $p$ is the prime attached to the copy. Count its reduced weight once in $M_i$ if the following conditions hold.

- Among columns in $A$ whose entries in row $i$ are divisible by $p$, the unique one is $\sigma(i)$.
- Some $z\in B$ distinct from $i$ satisfies $\sigma(z)\in A$.

If $p$ occurs in $s\le m$ columns of row $i$, condition one has probability $\alpha(1-\alpha)^{s-1}$. Conditional on it there are $n-s$ independent pairs of trials for rows mapping outside these columns. Thus the probability of counting the copy is at least

$$
  \alpha(1-\alpha)^{m-1}\{1-(1-\alpha^2)^{n-m}\}
      \ge n\alpha^3/16 .
$$

For large $n$, the middle factor is at least $1/4$, $n-m\ge n/2$ and $n\alpha^2=o(1)$. Consequently $\mathbb E M_i\ge n^2q\alpha^3/32=2q$.

For the second moment use a weighted triple for every copy and every $z\ne i$. Its vertices are the two column trials at $\sigma(i),\sigma(z)$ and the row trial at $z$. Give it weight $w_\sigma$ and retain repeated triples. Their total weight is $U=(n-1)W$. Let $Z$ be the weight of triples with all three trials successful. Then $M_i\le Z$.

A given column meets weight at most $(n-1)q+W\le3W$, and a row at most $W$. Two given columns meet joint weight at most $2q$, since the choice of which is $\sigma(i)$ determines $z$ for each copy. A column and a row meet joint weight at most $q+1$, using the original bound of one on the weight at their cell. A specified triple has weight at most $2q$, including all repetitions. Sorting ordered pairs of triples by their intersection size now gives

$$
 \mathbb E Z^2\le U^2\alpha^6+9UW\alpha^5+6U\alpha^4+2Uq\alpha^3
                 \ll q^2.
$$

For instance, the third term uses the three pairs of vertices in the first triple, each of joint weight at most two. The last estimate follows from $U\le n^2q$, $W\le nq$, $n^2\alpha^3=64$ and $q\ge\alpha$. Cauchy-Schwarz applied above the threshold $q$ yields $\Pr(M_i\ge q)\ge\delta$ for some absolute $\delta>0$.

Include the rows already recovered as successes. The expected number of successes is at least $\delta n$. By Markov's inequality the event $|A|+|B|>8n\alpha/\delta$ contributes at most $\delta n/4$ to this expectation. There are therefore sets of total size $O(n^{1/3})$ and a set $I$ of at least $\delta n/2$ successful rows. Record these sets and the coordinates at the selected columns and rows. The real weights and the medians need never be transmitted.

## Recovering rows without reusing a prime power

Form $Q=\prod_{z\in B,\,j\in A}d_{zj}$ from the known coordinates. For a successful row still to be recovered, let $a_p$ count the copies for $p$ meeting both conditions, without weight reduction. When $a_p>0$ they use one column $j(p)$ in the target row. We have

$$
               a_p\le v_p(d_{i,j(p)}),\qquad a_p\le v_p(Q).
$$

For the second inequality assign each counted copy one witness cell $(z,\sigma(z))$ in the product. At any cell at most its valuation many distinct copies for $p$ can be assigned. This argument is applied separately to each target row.

For $j\in A$ put $D_j=\prod_{j(p)=j}p^{a_p}$. These pairwise coprime divisors have product $D\mid Q$ with $\log_H D\ge M_i\ge q_i$. Record the divisors. The congruences

$$
                 y_i\equiv-\epsilon_{ij}x_j-c_{ij}\pmod{D_j}
$$

determine $y_i$ modulo $D$. At $j_i$ record the sign, so $y_i$ is a known integer plus or minus $b_{ij_i}l_{ij_i}$. Since $b_{ij_i}$ is coprime to $D$, the positive integer $l_{ij_i}\le H^{q_i}\le D$ is uniquely determined.

## Completing the array

Fix $j_0\in J$. For each unrecovered row consider all copies mapping it to $j_0$, including those for the primes of $R$, with their original weights. Their weight per row is at most one. Choose $O_\delta(\log n)$ uniform columns with replacement, with set of values $A'$. Every $\sigma(I)$ occupies at least a fraction $\delta/2$ of the columns. With a sufficiently large constant the probability of missing any specified copy's image set is at most $n^{-4}$. By linearity there is a choice with total missed weight at most $n^{-3}$.

Record the selected column coordinates and form $Q'=\prod_{z\in I,\,j\in A'}d_{zj}$. In each remaining row the product of primes of hit copies divides both $Q'$ and $d_{i,j_0}$ by the witness argument. Record this divisor of $Q'$, a positive quotient at most $H^{n^{-3}}$ and a sign. This determines the row and costs at most $H^{n^{-2}+o_n(1)}$ over all remaining rows. The known-column reconstruction argument now applies with any known column.

The total exponent is at most

$$
            2n/m+n\alpha+O(n\alpha+\log n)+n^{-2}+o_n(1)
               =O(n^{1/3})+o_n(1).
$$

All choices by sampling were existence arguments for one fixed array. Enumerating the resulting index sets introduces no power of $H$. The order of limits is essential here.

## Finite checks

Run the following in the code directory with Python 3 and assertions enabled.

```
python -B sum-smoke.py
```

The script groups lists by their retained moments and checks the content and product formulas. For four terms and height eight it finds 288 ordered off-diagonal pairs when the fourth moment is omitted. It also checks signed odd moments, including a single zero, and finds 120 unpaired sextuples at height five for degrees one and three. The program is shared across the product arguments. Its enumerations test the reductions to products. None verifies an asymptotic bound.
