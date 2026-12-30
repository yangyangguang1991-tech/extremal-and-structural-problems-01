# Prime contributions to index divisibility and reductions to the Skolem problem

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A136

Let $u$ have integer initial values and a monic homogeneous linear recurrence of order $k$ with constant integer coefficients. The recurrence need not be minimal. Put

$$
 N_u(x)=\#\{1\le n\le x:n\mid u_n\}.
$$

**Counting theorem.** There is a computable rational $\delta\ge0$ and a finitely supported family of nonnegative rational numbers $(b_t)_{t\ge1}$ such that, for some $c=c(u)>0$,

$$
 N_u(x)=\delta x+\sum_{t:b_t>0}t b_t\,\operatorname{Li}(x/t)
              +O_u(x\exp(-c\sqrt{\log x})).
$$

Thus the coefficient of $x/\log x$ is $\kappa=\sum_t b_t$. Each $b_t$ is computable by finite algebra. We give a bound for the number of candidates, a uniform approximation procedure and a reduction of exact support recovery to testing for a zero of a simple recurrence. A simple recurrence has distinct characteristic roots. It is nondegenerate if no quotient of distinct nonzero roots is a root of unity.

**Computational consequences.** We give explicit reductions in both directions between the simple Skolem problem and exact computation of $\kappa$. In fact, for any single fixed rational $\theta\ge0$, a test of $\kappa>\theta$ on nonzero simple nondegenerate inputs with all roots nonzero suffices to list all integer zeros of a nonzero simple nondegenerate two-sided rational recurrence with nonzero roots. On these test inputs $\delta=0$ and the comparison is equivalently a test of the limit of $N_u(x)\log x/x$. The reductions concern computability. There is no claim of polynomial complexity.

## Prior results and the status of the zero problem

The local estimates follow the determinant method of [Alba Gonzalez, Luca, Pomerance and Shparlinski](https://math.dartmouth.edu/~carlp/nthterm.pdf#page=5). We isolate the prime families giving the main terms. For the earlier use of Frobenius permutations in the zero problem see [Bacik, Karimov, Luca, Nieuwveld, Ouaknine, Purser and Worrell, Section 6.5](https://people.mpi-sws.org/~joel/publications/skolem_and_positivity_survey26.pdf). Our indices are products $pt$.

The [published Lean statement of Alpoge, an anonymous collaborator and Claude](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/statements/SkolemProblem.lean) includes computability of the zero predicate, a computable zero-set representation and an explicit threshold for periodicity. The [project verification report](https://math.mit.edu/~drew/alpoge-anon-claude/projects/03-effective-mordell-skolem-ridout/index.html) records successful checks for the proof of this statement. The statement file specifies the target. The proof and comparison checks are separate. See also the [separate research draft of Jian and He](https://arxiv.org/abs/2612.20482).

Here is the precise interface. For $u_{n+k}=\sum_{i=1}^k a_i u_{n+k-i}$ take the coefficient list in order $a_1,\ldots,a_k$ and the state in order $u_0,\ldots,u_{k-1}$. The formal step shifts left and pairs the coefficients with the reversed state. The first coordinate after $n$ steps is $u_n$. Thus the computable zero predicate in that result applies directly, including at zero. Using it, the exact computation below is an algorithm. The reverse reductions describe how the divisibility statistic encodes zeros independently of that result. We make no claim of a new solution to the Skolem problem.

## Periodic classes and prime contributions

Zero roots affect only a finite prefix. Write the remaining exponential polynomial as $\sum_i P_i(n)\alpha_i^n$ with distinct nonzero algebraic integers $\alpha_i$. Conjugation permutes roots and coefficient polynomials simultaneously by uniqueness. Clear all algebraic denominators by a positive integer $D$ and write

$$
 D u_n=W(n)+nV(n),\quad W(n)=\sum_i c_i\alpha_i^n,\qquad
 c_i=DP_i(0),\quad V(n)=\sum_i\frac{DP_i(n)-c_i}{n}\alpha_i^n .
$$

The quotient is polynomial after cancellation. Both sequences are integer-valued by Galois invariance and integrality, and satisfy monic integral recurrences by taking adequate powers of the conjugate root factors.

For $W$ omit zero coefficients. Group roots whose ratios are roots of unity and write $\alpha_i=\xi_i\lambda_j$ in group $j$. Let $h$ be a common multiple of the orders of the $\xi_i$, taking one in the empty case. Work in a finite Galois field $K/\mathbb Q$ containing the splitting field and all $h$th roots of unity. The construction is effective by algebraic number arithmetic. Roots of unity of degree at most $g$ have order at most $2g^2$ by the elementary totient bound. On $n\equiv a\bmod h$ put

$$
 B_{j,a}=\sum_{i\in j}c_i\xi_i^a,\quad
 W(n)=\sum_j B_{j,a}\lambda_j^n,\qquad
 l_a=\#\{j:B_{j,a}\ne0\}.
$$

For $l_a=0$ eventual divisibility is equivalent to $D\mid V(n)$. This is eventually periodic by finite states. Together these classes give a computable rational density $\delta$ with bounded counting error. For $l_a=1$, $n\mid W(n)$ restricts the prime factors of $n$ to the fixed prime divisors of the norms of the one coefficient and base, so the count is at most a fixed power of $1+\log x$.

Write $\chi_m$ for the exponent of the action on $m$th roots of unity, with a single class at modulus one. For $\sigma\in\operatorname{Gal}(K/\mathbb Q)$ and $t\ge1$ let

$$
 Z_\sigma(t)=\sum_i c_i\,\sigma(\alpha_i)^t
      =\sum_j B_{j,a}\sigma(\lambda_j)^t,\qquad
             a\equiv t\chi_h(\sigma)\pmod h .
$$

Only the bases are moved. For an unramified prime $p\nmid Dh$ and a prime ideal over it with arithmetic Frobenius $\sigma$, the value $D u_{pt}$ reduces to $Z_\sigma(t)$ for large $pt$. For fixed $a,\sigma$ with $l_a\ge2$, the right side with that $a$ held fixed defines a nonzero simple nondegenerate recurrence. Put

$$
 k_0=\max(3,k),\qquad M=3^{(6k_0)^{3k_0}},\qquad B=h[K:\mathbb Q] M .
$$

By [Evertse, Schlickewei and Schmidt, Theorem 1.2](https://arxiv.org/pdf/math/0409604#page=6), there are at most $M$ integer zeros for each such recurrence. Two terms allow at most one directly. Thus at most $B$ positive $t$ are candidates. This alone gives no location bound.

Compute an eventual period $m_t$ for $u_n$ modulo $t$ by iterating the state. Let $R_t$ consist of those units $z\bmod m_t$ such that $t\mid u_{tz'}$ for all sufficiently large $z'\equiv z\bmod m_t$. In $K_t=K(\zeta_{m_t})$ take the set $C_t$ of automorphisms $\rho$ over $\mathbb Q$ satisfying, with $\sigma=\rho|_K$,

$$
          Z_\sigma(t)=0,\qquad l_{t\chi_h(\sigma)\bmod h}\ge2,
                \qquad \chi_{m_t}(\rho)\in R_t .
$$

This set is conjugacy invariant since $\tau Z_\sigma(t)=Z_{\tau\sigma\tau^{-1}}(t)$ and cyclotomic actions commute. Define

$$
               b_t=\frac{|C_t|}{t[K_t:\mathbb Q]},\qquad 0\le b_t\le1/t.
$$

For a fixed candidate and every sufficiently large prime with Frobenius in $C_t$, both $p$ and $t$ divide $u_{pt}$, hence $pt\mid u_{pt}$. Conversely a counted index $pt$ with largest prime factor $p$, $l_{pt\bmod h}\ge2$ and exact vanishing of the corresponding $Z_\sigma(t)$ satisfies these tests except at finitely many small primes. Indeed the list of candidate $t$ is finite and one can take $p>t$ beyond every transient and ramification exception for this list. Distinct prime families then do not overlap since $p$ is uniquely the largest prime factor.

## Quantitative remainder

Before replacing prime counts by logarithmic integrals the remaining error is

$$
 O_{u,\eta}\left(x\exp\left[-\big((2k)^{-1/2}-\eta\big)
                      \sqrt{\log x\log\log x}\right]\right)
 \qquad(0<\eta<(2k)^{-1/2}).
$$

Write $L=\log x$, $S=\sqrt{L\log L}$ and $y=\exp(\sqrt{k/2}\,S)$. Give indices with all prime factors at most $y$ the weight $(x/n)^{1-\epsilon}$, where $\epsilon=(1/2-\nu)\log L/\log y$ for small fixed $\nu>0$. Their number is at most

$$
 x^{1-\epsilon}\prod_{p\le y}(1-p^{-1+\epsilon})^{-1}.
$$

The logarithm of the product is $O(y^\epsilon\log\log y)=o(S)$, using $\sum_{p\le y}1/p\le e\log\zeta(1+1/\log y)$. Choose $\nu$ sufficiently small in terms of $\eta$. If the largest prime $p$ exceeds $x^{2/3}$, then $t=n/p<x^{1/3}$. Outside the prime families and periodic classes, in the cases $l_a\ge2$ we have $p$ dividing a nonzero integer norm of $Z_\sigma(t)$ of absolute value at most $\exp(O_u(t))$. Summing $O_u(t)$ choices per $t$ costs $O_u(x^{2/3})$.

Fix one class with $l=l_a\ge2$ and retain its $l$ active representatives. For $y<p\le x^{2/3}$ define $T_p$ as the least $x_l$ for which

$$
                \det(\lambda_i^{x_j})_{1\le i,j\le l},
                 \qquad 0=x_1<\cdots<x_l,
$$

is nonzero and has norm divisible by $p$. Exclude the finitely many primes dividing base or active coefficient norms. The exponents $x_j=(j-1)(p^{[K:\mathbb Q]}-1)$ work by nondegeneracy and reduction in the residue field, whose degree divides $[K:\mathbb Q]$. There are $O_u(T^{l-1})$ exponent lists ending at most at $T$, each nonzero norm of logarithm $O_u(T)$. Thus $\#\{p:T_p\le T\}\ll_u T^l$.

In any $T_p$ consecutive integers only $O_u(1)$ indices $t$ can solve $\sum_j B_{j,a}\lambda_j^{pt}\equiv0$ at one fixed prime above $p$. Otherwise subtract the least solution from each solution. The corresponding columns of powers of the representatives must span in characteristic zero, since any nonzero annihilating row would give more than $M$ zeros. Extend the column at zero to a basis among them. Its determinant remains nonzero modulo the prime by the definition of $T_p$. Raising the entries to the $p$th power preserves this property, but now the row with entries $B_{j,a}\lambda_j^{p t_{\min}}$ annihilates every column, a contradiction.

Consequently each $p$ costs $O_u(x/(pT_p)+1)$, even allowing $p\mid t$. On $Y<p\le2Y$, summing $1/T_p$ in dyadic ranges up to $Y^{1/l}$ gives $O_u(Y^{1-1/l})$, and the larger $T_p$ obey the same bound in total. Dyadic summation over $p$ costs $O_u(x y^{-1/l}+x^{2/3})$. Since $l\le k$, this proves the asserted remainder.

Apply the fixed-field prime counting estimate recorded in [Thorner and Zaman, equation (1.2)](https://arxiv.org/pdf/1803.02823#page=1) to each nonempty $C_t$ at $x/t$. Any exceptional real zero is fixed below one and its term is absorbed by $O_u(x\exp(-c\sqrt{\log x}))$ for some positive $c$. Summing over the finite support proves the counting theorem.

## Information in higher coefficients

For any fixed $J\ge1$, write $N_u(x)=\delta x+x\sum_{m=0}^{J-1}A_m L^{-m-1}+O_{u,J}(xL^{-J-1})$. Integration by parts in each logarithmic integral, followed by the binomial expansion at $L-\log t$, gives

$$
               A_m=m!\sum_{r=0}^m \frac{\mu_r}{r!},
                  \qquad \mu_r=\sum_t b_t(\log t)^r .
$$

Thus $A_0=\kappa$ and $A_m-m A_{m-1}=\mu_m$ for $m\ge1$. The first $2B$ coefficients determine the entire family uniquely. Indeed the difference of two such families has at most $2B$ distinct nodes and its first $2B$ moments vanish. The square Vandermonde matrix on the distinct nodes forces every weight difference to vanish. This is an identifiability statement for exact coefficients. Numerical approximation of moments does not supply an equality test.

## Exact and approximate recovery

Compute $S_T=\sum_{t\le T}b_t$ in number fields by enumerating the automorphisms and comparing algebraic numbers. Then

$$
                 S_T\le\kappa\le S_T+B/(T+1).
$$

This proves uniform rational approximation without any zero test. For exact recovery take the norm over $K$ of each fixed-class recurrence used in the bound $B$. The product of conjugates vanishes at exactly its zeros. Expand and merge equal bases. The resulting integer sequence has a simple monic integral recurrence since the products of conjugate algebraic integers form a Galois-stable set after merging. Degeneracy is allowed here. The zero set is finite. Ask the simple Skolem test on the tail starting at one, find the first zero by scanning after a positive answer and repeat on the next tail. A negative answer terminates the list. Alternatively, the periodicity threshold in the cited Lean result applied to each norm sequence bounds all its zeros, since a later zero would recur infinitely often. Keep the applicable residue classes and evaluate the finite tests defining $b_t$.

Conversely consider a simple Skolem input. Check a zero root's finite prefix directly. Split the remaining sequence along progressions with step divisible by the orders of all root-of-unity ratios, merging equal bases. Identically zero branches are immediate and the others are simple nondegenerate with nonzero roots. These operations preserve integral recurrences by conjugation. For one such branch let $d>0$ be the absolute value of the last recurrence coefficient. Check indices $0\le j<d$ directly and compute the exact $\kappa$ of $v_n=u_{n+r}$ for each $0\le r<d$. Accumulate $b_t$ until reaching $\kappa$, stopping immediately if zero. This terminates by nonnegativity and finite support. Test $v_t=0$ at every positive contribution.

Indeed if $u_j=0$ with $j\ge d$, choose $r\equiv j-1\bmod d$ and take $t=j-r$. Then $(t,d)=1$ and the state transition modulo $t$ is invertible. Its period starts at zero. There must be at least two active terms. The identity automorphism of $K_t$ belongs to $C_t$ since $v_t=0$ and taking $p\equiv1\bmod m_t$ retains the zero modulo $t$. This gives positive weight and proves the converse.

## One fixed threshold

For a nonzero simple nondegenerate integer branch $v_n=\sum_i c_i\alpha_i^n$ of order at most $k$ with nonzero roots, put $H_k=(4k^2)!$. Here the coefficients in the expansion may be rational or algebraic, with denominators cleared when applying the counting theorem. If $v_t=0$ at $t\ge1$, the index $t$ has positive weight for $H_kv$ even without the coprimality used above. When $t\le4k^2$ the scalar ensures divisibility by $t$. Otherwise for each $\ell^e\Vert t$ the state group modulo $\ell^e$ has size at most $\ell^{ke}$. Under the transition matrix the chain of successive images stabilizes in at most $ke$ steps since each strict inclusion costs a factor at least $\ell$. On the stable image the map is bijective. By the Chinese remainder theorem the preperiod modulo $t$ is at most $k\log_2 t\le t$, using $\log_2 t\le2\sqrt t$. Thus the zero lies on the cycle, and the identity automorphism again suffices.

Fix a rational $\theta\ge0$. Choose a finite set $T$ of positive integers with $\theta=\sum_{j\in T}1/j$, empty at zero. Subtract the longest affordable initial harmonic sum and apply the greedy Egyptian fraction algorithm to the remainder. For a positive remainder $a/b$ the choice $q=\lceil b/a\rceil$ leaves numerator $aq-b<a$ over $bq$, and a nonzero remainder is smaller than $1/q$. This proves termination and distinctness.

Define a test $F(v)$ returning true if any $v_j$ with $j\in T$ is zero. Otherwise choose an integer $Q>1$ greater than every $|\alpha_i|/|\alpha_j|$ and ask whether $\kappa_z>\theta$ for

$$
                z_n=H_k\Big(\prod_{j\in T}j\Big)v_n
                                  \prod_{j\in T}(Q^n-Q^j).
$$

The bases $Q^a\alpha_i$ for $0\le a\le|T|$ have different moduli across different $a$ and retain nondegeneracy at the same $a$. Their set is Galois-stable and gives a monic integral recurrence. For $j\in T$ all automorphisms give vanishing and $j$ divides every term, so $b_j=1/j$. For $t\notin T$ the extra factor in the twisted sum is nonzero and rational. A true zero at such a $t$ gives positive weight by the preceding state argument, since multiplication preserves the divisibility on the completely split prime family. In summary, for any fixed Galois field containing all coefficients and bases,

$$
 (\exists t\ge1:\ v_t=0)\ \Longrightarrow\ F(v)\
       \Longrightarrow\
 \left(\exists t\ge1,\sigma:\ \sum_i c_i\sigma(\alpha_i)^t=0\right).
$$

When the automorphism originates in a smaller splitting field, extend it to the fixed field. A one-term input has no zero and can be rejected immediately.

## Removing spurious twisted zeros

Start with a simple two-sided rational recurrence with nonzero roots. Split into nondegenerate branches as above. An identically zero branch settles existence, and a nonzero one-term branch can be ignored. Fix a Galois field $K$ containing the roots and coefficients of the others, and put $g=[K:\mathbb Q]$. Split again with step $L$ divisible by the orders of all roots of unity of $K$. Write a branch with $k\ge2$ active terms as

$$
                    w_m=\sum_i b'_i\beta_i^m,\qquad m\in\mathbb Z.
$$

Every $\beta_i$ is an $L$th power in $K$. Hence for every ratio $\gamma=\beta_i/\beta_j$ with $i\ne j$, and either sign $\epsilon=\pm1$, if $\sigma(\gamma)/\gamma^\epsilon$ is a root of unity then it equals one. Indeed its indicated $L$th root in $K$ is also torsion.

Suppose $w$ has no integer zero. We bound the number of triples $(a,b,\sigma)$ solving

$$
             \sum_i b'_i\beta_i^a\sigma(\beta_i)^b=0,
           \qquad a,b\in\mathbb Z,\quad \sigma\in\operatorname{Gal}(K/\mathbb Q).
$$

For fixed $\sigma$ partition the indices into minimal vanishing blocks, of size at least two. There are at most $k^k$ partitions. Divide each block by a fixed term $j$ and move it to the other side. The vector of remaining $\gamma_i^a\sigma(\gamma_i)^b$, $\gamma_i=\beta_i/\beta_j$, belongs to a multiplicative group generated by two vectors. The unit equation has no nonempty vanishing subsum on the left. By [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2), or directly for one variable, the number of such vectors per block is at most

$$
                        U=3^{3(6k_0)^{3k_0}},\qquad k_0=\max(3,k).
$$

For the same partition and vector data two distinct pairs would give differences $A,C$ with $\gamma^A\sigma(\gamma)^C=1$ on every block ratio. Neither difference can be zero by nondegeneracy. Write the torsion-free quotient of $K^\times$ additively. Iteration of $C\sigma[\gamma]=-A[\gamma]$ gives $(C^g-(-A)^g)[\gamma]=0$. Thus $|A|=|C|$ and the same $\epsilon=-A/C$ works everywhere. The torsion property gives $\sigma(\gamma)=\gamma^\epsilon$ on every block. Substituting in the normalized equations and undoing the division shows that every block vanishes at the ordinary index $a+\epsilon b$, a contradiction. The triple count is therefore at most $B_*=g k^k U^k$.

For each $0\le a\le B_*$ test the disjunction of $w_a=0$ and $F$ applied to the forward and backward branches $w_{a+n}$ and $w_{a-n}$ for $n\ge0$. To make a rational branch integral multiply by $D'A^n$ with positive integers $A,D'$. Clear denominators of the monic recurrence coefficients by scaling the roots by $A$, then clear the initial denominators by $D'$. This multiplies each twisted value by a nonzero rational factor. Thus all threshold queries are valid and can be prepared nonadaptively.

An ordinary integer zero makes every disjunction true. Without one, each true disjunction produces a triple with first coordinate $a$ and $b=t$ or $-t$ by the implication for $F$. At most $B_*$ disjunctions can be true. This decides existence on the branch. Take the union over branches.

## Listing all zeros

For a nonzero simple nondegenerate two-sided recurrence, use the existence test and find a zero $m_0$, if present, by scanning both directions. Form fixed integral versions $v_n^\pm$ of $w_{m_0\pm n}$. For $L=1,2,\ldots$ apply $F$ to the two sequences $v_{Ln}^\pm$. Eventually both answers are false. Indeed, for either expansion $\sum_i c_i\alpha_i^n$ a true answer requires

$$
                      \sum_i c_i\sigma(\alpha_i)^{Lt}=0
$$

for some $t\ge1$ and an automorphism of a single fixed Galois field. The finite union over automorphisms and directions of these zero sets in the index $Lt$ is finite by nondegeneracy. Every $Lt\ge L$.

At the first double negative the class $m_0+L\mathbb Z$ contains no other zero. Record $m_0$ and recurse on the other classes, converting indices back. The subbranches are still nonzero and nondegenerate. Each node with a zero removes at least one, children are disjoint and branching is finite. Hence the procedure terminates. Retaining nonnegative indices solves the simple Skolem problem after splitting off the prefix and any degenerate classes. The extra threshold queries used for isolation are important because the preceding two-sided existence test by itself does not give this isolation rule.

## Examples and reproduction

For $u_n=2^n-2^j$ with $j\ge1$, the only candidate is $t=j$. Write $j=2^a q$ with $q$ odd and let $m$ be the order of two modulo $q$, taking one for $q=1$. The power of two divides both terms at $n=jp$. The odd part imposes $p\equiv1\bmod d$ with $d=m/\gcd(m,j)$. Thus $\kappa=1/(j\varphi(d))$. This gives $1,1/2,1/10$ at $j=1,2,5$ respectively.

For $u_n=F_{n+1}$ with $F_0=0,F_1=1$, let $\alpha,\beta$ be the roots of $X^2-X-1$. The identity gives no positive zero. Swapping the roots in the bases yields $(\alpha\beta^t-\beta\alpha^t)/(\alpha-\beta)$, which vanishes only at $t=1$. Thus $\kappa=1/2$ even though $u$ has no nonnegative zero. Its two-sided extension vanishes at $-1$. At primes $p>5$ the swap corresponds to $p\equiv2,3\bmod 5$ by quadratic reciprocity.

From the code directory run

```
python -B index-cycles.py
```

The program checks the residue description against finite cycles for $1\le j\le100$. Fast doubling verifies the Fibonacci criterion for the 1226 primes between 7 and 10000, with 617 hits. These checks illustrate the local conditions. They do not implement the general number-field algorithm or the formal Skolem bound.
