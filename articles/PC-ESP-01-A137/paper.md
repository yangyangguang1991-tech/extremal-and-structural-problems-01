# The spectrum of index divisibility coefficients and the ternary maximum

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A137

For an integer sequence $u=(u_n)_{n\ge0}$ given by a monic homogeneous recurrence with constant integer coefficients, define $\delta,\kappa$ by

$$
              \#\{1\le n\le x:n\mid u_n\}
                 =\delta x+\kappa x/\log x+o(x/\log x).
$$

We allow zero roots, repeated roots and quotients of distinct nonzero roots that are roots of unity. The proof below establishes the expansion as well as the bounds on $\kappa$.

Write $\mathcal S_k$ for the set of $\kappa$ realized in order at most $k$. We obtain

$$
  \mathcal S_1=\{0\},\qquad
  \mathcal S_2=\{0\}\cup\{1/N:N\ge1\},\qquad
                         \max\mathcal S_3=7/4 .
$$

The ternary maximum occurs exactly for three distinct nonzero integer roots summing to zero with $u_1=u_2=0$ and $u_3\ne0$. We also give a computable countable compact set containing the spectrum at each fixed order. All nonnegative rationals occur if the order can grow. With simple positive integer roots, the closure of the spectrum in order at most $k$ has Cantor-Bendixson rank exactly $k$.

## The counting formula

For independent use we give the counting argument from the [companion note PC-ESP-01-A136](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A136/paper.md). It adapts the local determinant estimates of [Alba Gonzalez, Luca, Pomerance and Shparlinski](https://math.dartmouth.edu/~carlp/nthterm.pdf#page=5). Let $k$ be an order of the input, allowing redundant factors.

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

We include the error estimate to justify summing the prime contributions. Put $k_0=\max(k,3)$ and $y=(\log x)^{3k_0}$. Indices with no prime factor above $y$ contribute at most

$$
        x^{1-\eta}\prod_{p\le y}(1-p^{-1+\eta})^{-1}
                    \le x^{1-\eta}\exp(O_k(y^\eta)),\quad
                    \eta=1/(6k_0),
$$

by weighting each integer by $(x/n)^{1-\eta}$. This is $o(x/\log x)$. For largest prime $p>x^{2/3}$ outside the prime families with $l_a\ge2$, write $n=pt$. The nonzero norm of a corresponding $Z_\sigma(t)$ has logarithm $O_u(t)$ and must be divisible by $p$. Summing $O_u(t)$ choices per $t<x^{1/3}$ gives $O_u(x^{2/3})$.

For an intermediate largest prime fix a class with $l=l_a\ge2$ and retain its active bases. Let $T_p$ be the smallest last exponent $x_l$ with $0=x_1<\cdots<x_l$ for which $\det(\lambda_i^{x_j})$ is nonzero and its norm divisible by $p$. Discard finitely many primes dividing base and coefficient norms. Exponents $(j-1)(p^{[K:\mathbb Q]}-1)$ work by nondegeneracy and reduction in the residue field. There are $O_u(T^{l-1})$ choices up to $T$ with nonzero norms of logarithm $O_u(T)$, giving $\#\{p:T_p\le T\}\ll_u T^l$.

In any interval of $T_p$ consecutive integers, at most $M$ values of $t$ solve $\sum_j B_{j,a}\lambda_j^{pt}\equiv0$ at a fixed prime above $p$. Otherwise the columns $(\lambda_i^{t-t_{\min}})_i$ at the solutions span in characteristic zero by the uniform zero bound applied to an annihilating row. Extend the column at $t_{\min}$ to a basis. Its determinant remains nonzero after reduction by the definition of $T_p$, even upon raising each entry to the $p$th power. This contradicts the annihilating row $(B_{j,a}\lambda_j^{pt_{\min}})_j$ modulo the prime. The bound per prime is therefore $O_u(1+x/(pT_p))$. For $Y<p\le2Y$, dyadic summation up to $T_p\le Y^{1/l}$ and the trivial bound above that cutoff give $\sum 1/T_p\ll_u Y^{1-1/l}$. Summing dyadically over these primes costs $O_u(xy^{-1/l}+x^{2/3})=o(x/\log x)$.

The [Chebotarev density theorem](https://arxiv.org/pdf/1803.02823#page=1) now gives $\kappa=\sum_t b_t$, where each prime family is counted up to $x/t$. Dropping the local test $t\mid u_{pt}$ gives the useful upper bound

$$
           \kappa\le\frac1{|\Gamma|}\sum_{\sigma\in\Gamma}
             \sum_{\substack{t\ge1,\ Z_\sigma(t)=0\\l_{t\chi_h(\sigma)\bmod h}\ge2}}
             \frac1t,\qquad \Gamma=\operatorname{Gal}(K/\mathbb Q).
$$

Use $H_j=\sum_{i=1}^j1/i$. One surviving group gives $\kappa=0$.

## Orders one and two

The first-order assertion follows immediately. In order two a positive contribution requires distinct nonzero roots with nontorsion quotient and $u_n=a\alpha^n+b\beta^n$ with both coefficients nonzero. Take $K$ to be the splitting field, of degree at most two. The identity condition is $u_t=0$. Interchanging the roots gives $(\alpha\beta)^t u_{-t}=0$. The two-sided sequence has at most one zero by the nontorsion condition. Thus at most one pair of positive $t$ and automorphism can occur.

For this $t$ look at the states $(u_{tp},u_{tp+1})$ modulo $t$ as $p$ ranges over consecutive integers, so the step is the $t$th power of the companion matrix. On the eventual cycle the ideal generated by the two coordinates is constant, since each state is reachable from any other. All states $(0,y)$ there are unit multiples of each other. Equality of ideals is equality of $\gcd(y,t)$, and the claim follows prime power by prime power and then by the Chinese remainder theorem. Modulo unit scaling the orbit is still periodic because the step is linear. Thus either there are no hits or the hits on the cycle constitute a single residue class $r\bmod d$ for its quotient period $d$. Use $d=1$ at $t=1$.

A nonunit class contributes nothing. A unit class together with the prescribed automorphism of $K$ determines at most one element of the abelian Galois group of $K(\zeta_d)$. Hence a positive coefficient is $1/(t[K(\zeta_d):\mathbb Q])$. Conversely $u_n=N(2^n-2^N)$ has only the candidate $N$ with all local conditions automatic, giving $1/N$. The constant one realizes zero.

## Reduction of the ternary bound

With at most two active bases each twist contributes at most one zero if they belong to different groups, so $\kappa\le1$. We may assume all three roots and coefficients survive. They are simple, nonzero and give the sequence without an initial exception.

**A pair with torsion quotient.** Apart from the one-group case, the singleton root $\alpha$ is a rational integer by Galois invariance of the grouping. The other pair splits over a field of degree at most two, so the quotient has order $h=2,3,4$ or $6$. Take this $h$ in the counting formula. Each twist has at most one zero per class since the singleton term survives and the merged ratio is nontorsion. For $h=2$ this gives at most $H_2$.

Otherwise the other roots are a nonreal conjugate pair $\beta,\bar\beta$. Pair twists by complex conjugation on the left. If the coefficients $e,f$ on this pair differ, the difference of the two expressions is $(e-f)(\beta^t-\bar\beta^t)$. At most one common positive zero can occur, a multiple of $h$. Therefore the average is at most $(H_{2h-1}+1/h)/2<7/4$, also when all zeros are distinct. If $e=f$, write $\beta/\alpha=R\exp(i\phi)$ with $\phi$ a coprime multiple of $\pi/h$. Here $R\ne1$ since the two groups are distinct. A zero requires $R^t|\cos(t\phi)|$ to equal a fixed positive value. Each nonzero cosine magnitude gives at most one index. For $h=3,4$ there are at most two such magnitudes. For $h=6$ their first appearances are $1,2,6$, giving at most $1+1/2+1/6$.

**No torsion quotient.** Each twist has at most six zeros. Indeed with two distinct zeros their equations on the first three values are rational linear equations, since the roots obey the same integral cubic. The rows are independent, as is seen in exponential coordinates by the nontorsion hypothesis. Thus the initial vector is proportional to a rational vector and the entire twist is proportional to a nonzero rational recurrence. Apply [Beukers, Theorem 1](https://numdam.org/item/CM_1991__77_2_165_0.pdf#page=2).

For real roots we have the sharper bound three. The coefficients are real, and with roots ordered by absolute value the even and odd subsequences sample real exponential sums whose coefficient signs differ by the root signs. An exponential sum in increasing slopes has at most the number of coefficient sign changes in real zeros. Divide by the first exponential and differentiate. Rolle gives one fewer zero, or just as many if the first two signs agree since then the function and derivative have the same sign far to the left and the derivative must turn before the first zero. This proves the bound by induction. If the bases have one sign, both parities use the same sum up to sign, giving at most two. With mixed signs the two variations together count at most three since a root sign change contributes only one. Three consecutive zeros are impossible by invertibility. Thus the weight is at most $1+1/2+1/4$, with equality only at $\{1,2,4\}$.

## The nonreal nontorsion case

Write the roots as $\alpha$ real and $\beta,\bar\beta$ nonreal. Again pair by left composition with complex conjugation. The expressions are

$$
 d\alpha^t+e\beta^t+f\bar\beta^t,\qquad
 d\alpha^t+f\beta^t+e\bar\beta^t .
$$

For $e\ne f$ there is no common positive zero and the average is at most $H_{12}/2<7/4$. For $e=f$ put

$$
 z=\beta/\alpha,\quad x=z+\bar z,\quad y=z\bar z>0,\qquad
 S_n=z^n+\bar z^n=xS_{n-1}-yS_{n-2},
 \quad S_0=2,\ S_1=x .
$$

We seek positive indices with $S_n=-d/e$. Without 1 the weight is at most $H_7-1<7/4$. Thus assume the level is $x\ne0$. If the cubic is irreducible, transitivity and simultaneous permutation of bases and coefficients force all three original coefficients equal once two agree. Indeed equality is a Galois-invariant equivalence relation on three transitively permuted objects. Hence $x=-1$. Equality at 2, 3 or 4 would force respectively $y=1,0,1$, all impossible by positivity or torsion. This gives at most $1+H_9-H_4<7/4$. For a reducible cubic the real root is rational and $x,y$ are rational.

**Second index 2.** We have $y=x(x-1)/2$. Index 3 is excluded by consecutiveness and 4 by $S_4=S_2^2-2y^2$, which would imply $y=1$ and $x=2$ or $-1$. A third index must be $n\ge5$. Write $x=a/b$ in lowest terms with $b>0$. For an odd prime $\ell\mid a$ with valuation $v$, $y$ has valuation $v$. The integer monomials in the recurrence expansion have the form $x^{n-2j}y^j$ and valuation at least $\lceil n/2\rceil v>v$. If $v=v_2(a)\ge2$ the corresponding bound is $\lceil n/2\rceil(v-1)>v$. Thus $a=\pm1,\pm2$.

Positive $x$ would require $x>1$, leaving the excluded value two. For $x=-1/b$ with $b\ge2$ we have $y=(b+1)/(2b^2)$ and $(b+1)^2<2b^3$. For $x=-2/b$ with $b\ge3$ we have $y=(b+2)/b^2$ and $(b+2)^2<b^3$. Both give $|S_n|\le2y^{n/2}\le2y^2<|x|$. The value $-1$ was excluded, leaving $x=-2,y=3$. Integer iteration through 60 finds exactly $1,2,5$. Even allowing three subsequent zeros gives at most $1+1/2+1/5+3/61<7/4$.

**Second index 3.** Now $y=(x^2-1)/3$. A third index at least nine gives at most $1+1/3+\sum_{j=9}^{12}1/j<7/4$. Index five is excluded since $1,3,5$ are consecutive in a progression whose squared roots are distinct. For the remaining cases form

$$
 R_0=2,\quad R_1=3X,\qquad
 R_n=3X R_{n-1}-3(X^2-1)R_{n-2}.
$$

Then $R_n(x)=3^n S_n$. The nonzero rational roots of $R_n(X)-3^n X$ are $1,2$ for $n=4,6,8$ and $-2,-1,1,2$ for $n=7$. These give $y=0$ or repeated roots.

**Later second index.** A second index at least five gives at most $1+H_9-H_4$. At four, a third index at least seven gives at most $1+1/4+\sum_{j=7}^{10}1/j<7/4$. For $n=5,6$ reduce $S_n=x$ using $2y^2-4x^2y+x^4-x=0$ from $S_4=x$. This gives $y=f_n(x)/g_n(x)$ with

$$
\begin{array}{c|cc}
 n & f_n(X)&g_n(X)\\ \hline
 5&3X^4-5X+2&10X^2\\
 6&3X^5-5X^2+2&10X^3-2 .
\end{array}
$$

The denominators are nonzero at nonzero rational $x$. Substitution gives $2f_n^2-4X^2 f_n g_n+(X^4-X)g_n^2=0$. Its nonzero rational roots are $-1,1,2$ at five and $1,2$ at six. They yield zero product, torsion or repeated roots. This proves strict inequality for every nonreal case.

## Equality in order three

All twists must now be real-rooted with zeros at $1,2,4$. In

$$
                 u_{n+3}=P u_{n+2}+A u_{n+1}+B u_n
$$

the zero conditions and $u_3\ne0$ give $P=0$, so the three roots sum to zero. Every permuted coefficient vector belongs to the same one-dimensional kernel of $(\alpha_i^j)_{j=1,2}$. Thus each permutation acts on the vector by a real scalar. A three-cycle gives scalar one, and a transposition fixes a nonzero entry so also has scalar one. A nontrivial cycle forces at least two equal coefficients. The root sum, $u_1=0$ and nonvanishing of the third root then force all three equal, contradicting $u_2=0$ by positivity of the sum of squares. The Galois action is trivial, so the roots are integers.

Conversely three distinct nonzero integer roots summing to zero cannot include an opposite pair. With $u_1=u_2=0$ and $u_3\ne0$ we have $u_4=0$. These are the only positive zeros. The product $B$ of the roots is even by the root sum, and expansion of $1/(1-Az^2-Bz^3)$ gives

$$
 u_{n+3}=u_3\sum_{2i+3j=n,\ i,j\ge0}
                         \binom{i+j}{j}A^iB^j\qquad(n\ge0).
$$

For even $n+3$ the index $j$ is odd. For $n+3=4m$, terms with $j\ge3$ are divisible by eight, while $j=1$ gives $i=2m-3$ and even $i+1$ if present. Thus $2\mid u_{2m}$ and $4\mid u_{4m}$ for positive $m$, including $u_2=0$. The three weights are full. For instance $15-6\cdot2^n+(-3)^n$ has roots $1,2,-3$ and first three positive terms $0,0,-60$.

## Varying the order

For $r\ge0$ rational choose a finite set $T$ of distinct positive integers with $r=\sum_{j\in T}1/j$. Subtract the longest initial harmonic sum at most $r$, then for a positive remainder $a/b$ subtract $1/q$ with $q=\lceil b/a\rceil$. The unreduced numerator $aq-b$ decreases strictly and the next denominator is larger. Use the sequence

$$
               u_n=\Big(\prod_{j\in T}j\Big)\prod_{j\in T}(2^n-2^j).
$$

The roots are powers $2^i$ for $0\le i\le|T|$. With the identity as the only twist, the zero set is $T$ and all local tests hold. The empty set gives constant one. This proves $\bigcup_k\mathcal S_k=\mathbb Q_{\ge0}$.

For fixed $k$ put

$$
 h_0=\operatorname{lcm}(1,\ldots,2(k!)^2),\qquad
       G=k!h_0,\qquad J=h_0GM .
$$

The splitting field has degree at most $k!$, so $h=h_0$ works uniformly and $[K:\mathbb Q]\le G$. The number of possible positive contributions is at most $J$. The state period modulo $t$ can be chosen at most $t^k$, so $[K_t:\mathbb Q]\le Gt^k$. Define

$$
 E_k=\{0\}\cup\bigcup_{t\ge1}\left\{\frac a{td}:1\le d\le Gt^k,\ 1\le a\le d\right\},
 \qquad D_j=\underbrace{E_k+\cdots+E_k}_{j},\quad D_0=\{0\}.
$$

Only finitely many elements of $E_k$ lie above any fixed positive lower bound. Thus $E_k$ and the $D_j$ are compact rational sets, and $\overline{\mathcal S_k}\subseteq D_J$. The derived set $D_j'$ of limit points lies in $D_{j-1}$ for $j\ge1$. Indeed take distinct convergent sums and pass to a subsequence on which every coordinate converges. If no coordinate tends to zero all eventually stabilize, a contradiction. Thus the rank, defined as the first derivative index with empty set, is at most $J+1$.

Membership in $D_j$ is decidable on rationals. Accept zero, reject negative numbers and handle $j=0$ directly. For $q>0$ at least one summand must be at least $q/j$, forcing $t\le j/q$. Enumerate these finitely many summands and test the remainders recursively. Since $D_J$ is closed and contains no interval, enumerating rationals inside any given positive interval with rational endpoints finds a value outside it. The construction above realizes this value, necessarily at order greater than $k$.

For simple positive integer roots the only twist is the identity and the exponential sum has at most $k-1$ real zeros by Rolle's theorem. Thus $D_{k-1}$ suffices and the rank is at most $k$. Conversely the sums $A_j$ of at most $j$ distinct unit fractions, including zero, satisfy $A_{j-1}\subseteq A_j'$ by adjoining a denominator tending to infinity. Since $A_{k-1}$ is realized in this restricted spectrum, zero survives $k-1$ derivatives. This proves equality.

## Reproduction

Run from the code directory with assertions enabled.

```
python -B ternary-weight.py
```

The program uses exact fractions to test all numerator and denominator divisors from the rational root theorem after removing factors of $X$. It checks the six elimination polynomials, the exceptional recurrence through index 60, the example's first hundred positive terms and its generating function coefficients through degree 100. The expected output is **OK**. The proof of divisibility at every even index and every multiple of four is the coefficient argument above.
