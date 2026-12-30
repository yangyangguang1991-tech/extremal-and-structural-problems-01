# The fifth-order maximum for real roots and the effect of consecutive zeros

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A140

For an integer sequence $u=(u_n)_{n\ge0}$ given by a monic homogeneous recurrence with constant integer coefficients, define $\delta,\kappa$ by

$$
              \#\{1\le n\le x:n\mid u_n\}
                 =\delta x+\kappa x/\log x+o(x/\log x).
$$

We allow zero roots, repeated roots and quotients of distinct nonzero roots that are roots of unity. The proof below establishes the expansion as well as the bounds on $\kappa$.

**Theorem.** For order at most five with all characteristic roots real, the largest possible value is $\kappa=19/8$. It is attained by

$$
          u_n=24(15470-2856\cdot5^n+455\cdot9^n
                           +3315(-7)^n-2240(-8)^n).
$$

We give a finite equality test and show that the characteristic polynomial in the equality case has at most one irreducible quadratic factor and no factor of larger degree. A separate result gives a sharp bound on the reciprocal sum of zeros after an initial block of zeros in arbitrary order. This latter bound is for the zeros themselves, before taking a Galois average or imposing local divisibility.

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

## Bounds from parity

We use $h=2$ in the counting formula. Only opposite roots can merge. For a fixed automorphism set $v_t=Z_\sigma(t)$ and

$$
             T_\sigma=\{t\ge1:v_t=0,\ l_{t\bmod2}\ge2\},\qquad
             w_\sigma=\sum_{t\in T_\sigma}1/t .
$$

Then $\kappa$ is bounded above by the average of $w_\sigma$. A parity with fewer than two surviving terms contributes nothing. On any other parity we sample an exponential sum on positive bases after merging terms of the same absolute base value. Coefficients are real since the original roots are all real.

We recall the elementary sign argument used in the [companion note PC-ESP-01-A138](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A138/paper.md). With increasing slopes and nonzero coefficients, $\sum_i c_i e^{s_i t}$ has at most the number of coefficient sign changes in distinct real zeros. Divide out the first exponential and differentiate. Rolle's theorem gives at least one fewer zero among any chosen finite list, and if the first two signs agree there is an additional derivative zero before the first chosen point. Indeed the divided function and derivative start with that same sign far to the left, and the slope to the first zero has the opposite sign. Induct on the number of terms.

For $k$ active terms with pairwise distinct absolute bases, sort by increasing absolute value. The even and odd interpolation sums have coefficient signs $\delta_i=\operatorname{sgn}(c_i)$ and $\epsilon_i\delta_i$ respectively, where $\epsilon_i$ is the corresponding root sign. An adjacent root sign change contributes exactly one variation in total, and other positions contribute at most two. With mixed signs the total is at most $2k-3$. With one root sign the same function up to sign gives at most $k-1$ in total. The [publisher's abstract for Hagedorn](https://mathreports.ca/article/zeros-of-a-real-linear-recurrence-of-degree-ngeq-4/) records the general $2k-3$ bound and sharpness at four. See also [Mohapatra, Bhoi and Panda](https://arxiv.org/pdf/2509.04503#page=2). [Rajaei, Theorem 10](https://arxiv.org/pdf/2612.23443#page=10) gives sharpness for every order. Here we bound reciprocal weights averaged over twists. No nonzero sum with at most $k$ distinct nonzero bases can have $k$ consecutive zeros by the Vandermonde determinant.

## An initial block in arbitrary order

Let $k\ge2$. For distinct nonzero real roots $\lambda_i$ let $e_i$ be the elementary symmetric polynomials and define

$$
 H(z)=\prod_i(1-\lambda_i z)^{-1}=\sum_{j\ge0}h_jz^j,\qquad
 \prod_i(1-\lambda_i^2 z)^{-1}=\sum_{j\ge0}g_j z^j.
$$

Put $g_j=0$ for negative $j$ and $r=\lceil k/2\rceil$. If a nonzero recurrence $v$ with these roots satisfies $v_1=\cdots=v_{k-1}=0$, then $v_k\ne0$ and $v_{k+j}=v_k h_j$ by the recurrence. All $h_{2j}$ are positive because $(2j)!\,h_{2j}$ is the even moment of $\sum_i\lambda_i X_i$ for independent exponential variables $X_i$ of mean one. This follows by expanding and using their factorial moments. Moreover $H(z)-H(-z)$ gives

$$
                     h_{2j+1}=\sum_{i=0}^{r-1}e_{2i+1}g_{j-i}.
$$

For $0\le j_1<\cdots<j_r$ we have $\det(g_{j_a-i})_{1\le a\le r,\ 0\le i<r}>0$. Indeed truncate all matrices to indices $0,\ldots,j_r$. Let $L(x)_{a,b}=x^{a-b}$ for $a\ge b$ and zero otherwise. The product of the $k$ matrices $L(\lambda_i^2)$ has entries $g_{a-b}$. For $x>0$ scale the rows of a minor by $x^{-a}$ and the columns by $x^b$. The remaining staircase of zeros and ones has determinant one exactly when

$$
                     b_1\le a_1<b_2\le a_2<\cdots<b_s\le a_s
$$

and zero otherwise, by taking successive row differences. The Cauchy-Binet formula thus has nonnegative summands. Starting at $(0,\ldots,r-1)$ replace the rightmost remaining position by its target, moving left successively. Each step interlaces since $j_a\ge a-1$ and the targets increase strictly. These $r\le k$ steps followed by unchanged positions give one positive summand.

Unless all odd elementary coefficients vanish, at most $r-1$ of the $h_{2j+1}$ can therefore vanish. Thus

$$
           \sum_{t\ge1:\ v_t=0}\frac1t\le
                    H_{k-1}+\sum_{j=0}^{r-2}\frac1{k+1+2j}.
$$

Here $H_{k-1}$ is the harmonic number. Equality holds exactly when $e_1,e_3,\ldots,e_{2r-3}$ vanish by the triangular formula and $g_0=1$. This includes the empty list. In odd order $e_k$ cannot vanish. In even order the excluded case is an even polynomial.

**Sharpness of the zero bound.** Put $m=\lfloor k/2\rfloor$ and $Q(X)=\prod_{i=1}^m(X^2-i^2)$. In even order use $Q(X)+\epsilon X$, and in odd order use $XQ(X)+\epsilon$, for sufficiently small nonzero rational $\epsilon$. The unperturbed roots are real and simple, so by sign changes on disjoint intervals they remain real and distinct. They are nonzero and no opposite pair can remain by subtraction or addition at $X,-X$. The required odd coefficients vanish except for the last one. Set $v_0=1$ and $v_1=\cdots=v_{k-1}=0$. The roots can be multiplied by a common positive integer to clear the rational denominators in the monic polynomial, scaling the sequence by its $n$th power at index $n$. This achieves the bound with integral recurrence data. The other twists need not preserve these zeros.

At $k=5$ the sum is at most $H_4+1/6+1/8=19/8$. Equality requires $e_1=e_3=0$, equivalently vanishing of the sum and sum of cubes by Newton's identities.

## Reduction to a short list of patterns

Fix a twist and write $T=T_\sigma$. At most four distinct absolute values give at most three counted zeros per parity, hence at most six. Five distinct absolute values allow four per parity and seven overall. If $1,2,3,4$ all occur we need five distinct active bases and the preceding argument applies even if squared roots coincide. With a missing index among the first four and at most six zeros the bound is $S(1,2,3,5,6,7)<19/8$, where $S$ sums reciprocals of the listed integers.

Thus take five distinct absolute values. Each bound in this table is strictly less than $19/8$.

$$
\begin{array}{l|l}
 \text{Condition}&\text{Upper bound}\\\hline
 \text{Missing 1 or 2}&S(1,3,4,5,6,7,8)\\
 1,2\text{ present, 3 absent}&S(1,2,4,5,6,7,9)\\
 1,2,3\text{ present, 4 and 5 absent}&S(1,2,3,6,7,8,10)
\end{array}
$$

The second row excludes the consecutive block four through eight. In the last row the block six through nine would give the reversed recurrence $w_j=v_{10-j}$ four initial zeros, forcing $w_7=w_5 h_2\ne0$ for the reciprocal roots, yet $w_7=v_3=0$.

It remains to take $1,2,3,5$ as zeros with $v_4=1$ after scaling. Write

$$
              P(X)=X^5-aX^4+bX^3-cX^2+dX-e .
$$

Directly $v_6=-b$, $v_7=-ab+c$ and $v_8=a v_7+b^2-d$.

## When six is a zero

Now $b=0$ and $a^2=\sum_i\lambda_i^2>0$. Divide the roots by $a$ and renormalize to $v_4=1$, leaving the same notation. Then $a=1$, $p_1=p_2=1$ for $p_j=\sum_i\lambda_i^j$, and $|\lambda_i|<1$. Newton's identities and the recurrence give

$$
\begin{aligned}
 v_7&=c=(p_3-1)/3<0, &v_8&=c-d=(p_4-1)/4<0,\\
 v_9&=c-d+e=-P(1)<0, &v_{10}&=c^2-P(1).
\end{aligned}
$$

We show $P(1)>c^2$. Write $X=\max_i\lambda_i\in(0,1)$. By Cauchy-Schwarz on the four other roots, $(1-\lambda_i)^2\le4(1-\lambda_i^2)$ so every root is at least $-3/5$. Consequently

$$
 p_3-1/25=\sum_i(\lambda_i+3/5)(\lambda_i-2/5)^2\ge0,
                 \qquad |c|\le8/25 .
$$

The increasing function $L(t)=\int_0^1 s/(1-st)\,ds$ equals $(-\log(1-t)-t)/t^2$ for $t<1$ away from zero. Thus

$$
                \log P(1)=-1-\sum_i\lambda_i^2 L(\lambda_i)\ge-1-L(X).
$$

For $X\le3/4$ we get $P(1)\ge\exp(1/3)\,4^{-16/9}>4/39>64/625\ge c^2$, using $\exp(1/3)>4/3$ and $4^{16}<13^9$. For $X\ge3/4$ the power series gives

$$
 -1-L(X)-\log(1-X)=-3/2+\sum_{j\ge1}\frac{2X^j}{j(j+2)}>-1,
$$

already by the first term and positivity of the tail. Hence $P(1)>(1-X)/3$. At the same time

$$
      3|c|\le 1-X^3+\tfrac35(1-X^2)
                   =(1-X)(X^2+\tfrac85 X+\tfrac85).
$$

The function $(1-X)(X^2+8X/5+8/5)^2/9$ decreases on $[3/4,1]$, since the derivative has the sign of $-5X^2-4X/5+8/5$. Its value at $3/4$ is $72361/230400<1/3$. Hence $c^2<(1-X)/3$ as required. The four indices seven through ten are excluded. The remaining two possible zeros give at most $S(1,2,3,5,6,11,12)$, short of the target by $1/1320$.

## When six is absent

Here $b\ne0$. Without seven use $S(1,2,3,5,8,9,10)<19/8$. With seven all four odd zeros have been used. Without eight use $S(1,2,3,5,7,10,12)<19/8$. If both seven and eight occur, $c=ab$ and $d=b^2$. Put $R=e-ab^2$. Then

$$
 v_9=R,\quad v_{10}=aR+b^3,\quad v_{11}=(a^2-2b)R,\quad v_{12}=a v_{11}-b^4.
$$

Indeed $-d v_6=b^3$ contributes to $v_{10}$. Then $v_{11}=a v_{10}-bR-be$, and $-b v_{10}+ab v_9=-b^4$ contributes to $v_{12}$.

Since $P$ has five distinct real roots, $P''(X)=20X^3-12aX^2+6bX-2ab$ has three distinct real roots. Its discriminant is $-3456b((2a^2-b)^2+4b^2)$, so $b<0$. Also $a\ne0$, since otherwise $P'(X)=5X^4+3bX^2+b^2>0$. Replacing each root by $s$ times that root and each $v_t$ by $s^{t-4}v_t$, with $s=\operatorname{sgn}(a)/\sqrt{-b}$, preserves the zeros and the relations $c=ab$, $d=b^2$. We may therefore take $a>0$ and $b=-1$.

Write $F(X)=P(X)+e=X(X^4-X^2+1)+aX^2(1-X^2)$. The four real roots of $F'$ have product $1/5$ and second elementary symmetric sum $-3/5$, so exactly two are negative. Both lie in $(-1/\sqrt{2},0)$ since $F'(X)=5X^4-3X^2+1+2aX(1-2X^2)>0$ for $X\le-1/\sqrt{2}$. At the leftmost critical point $z$, interlacing gives $P(z)>0$. Hence $e<F(z)<a/4$, as $z^4-z^2+1>0$ and $z^2(1-z^2)\le1/4$. Now $R=e-a<0$, so both $v_{10}=aR-1$ and $v_{12}=a(a^2+2)R-1$ are negative. Thus the weight is at most $S(1,2,3,5,7,8,14)<19/8$. This proves the bound for each twist.

## Equality and factorization

Equality requires every twist to vanish at $1,2,3,4$ and $a=c=0$. There must be five distinct nonzero roots. An opposite pair would leave three nonzero roots with zero sum and zero sum of cubes, forcing their product to vanish. Thus all absolute values are distinct. The candidates for every twist are exactly $1,2,3,4,6,8$. For each $t$ in this list require $t\mid u_{tr}$ for sufficiently large representatives $r$ of every unit class of the eventual period modulo $t$. These tests are necessary because an omitted unit class has positive prime density, and are sufficient together with the preceding requirements.

The displayed example has roots $1,5,9,-7,-8$ whose sum and sum of cubes vanish. Its terms divided by 24 through index eight are

$$
                 14144,0,0,0,0,35642880,0,3920716800,0.
$$

The twists are trivial and all candidates divide 24. Thus $\kappa=(24+12+8+6+4+3)/24=19/8$.

For the equality analysis we will use a further observation. If $v_1=\cdots=v_{k-1}=0$ and the $k$ bases are distinct and nonzero, then $v_0\ne0$ and the coefficients at these bases are uniquely determined. For the monic polynomial $P$ with those roots, interpolation at zero of every polynomial of degree less than $k$ gives the coefficient at $\lambda$ as

$$
                     -\frac{v_0 P(0)}{\lambda P'(\lambda)}.
$$

The value $v_0$ is unchanged by twisting. Thus once the identity has the required initial zeros, all twists do exactly when $C(\lambda)=\lambda P'(\lambda)$ is constant on each Galois orbit of roots. Equivalently each $C(\lambda)$ is rational, since $P$ has rational coefficients. This gives a test without enumerating the group.

Here $C(\lambda)=5e-2b\lambda^3-4d\lambda$, with $2b=-\sum_i\lambda_i^2<0$. No orbit can have more than three elements. An orbit of size three would be the full set of roots of a cubic without quadratic term and thus have sum zero. The other two roots would be opposites. For a pair of conjugates with sum $p$ and product $P_1$, equality of $C$ requires and suffices that

$$
                        b(p^2-P_1)+2d=0.
$$

Suppose two pairs have sums $p,q$ and products $P_1,P_2$. All of $p,q,p+q$ are nonzero since there are no opposite pairs or zero roots. Write $z=p^2-P_1=q^2-P_2$. The remaining root is $-(p+q)$. The vanishing of $c$ gives $p P_1+q P_2=-pq(p+q)$, so $z=p^2+q^2$, $P_1=-q^2$ and $P_2=-p^2$. Multiplication of the factors gives

$$
 \begin{aligned}
  b&=-2(p^2+q^2)-pq,\\
  d&=p^2q^2+(p+q)(p^3+q^3),\\
  bz+2d&=pq(p-q)^2 .
 \end{aligned}
$$

The last expression must vanish. Then $p=q$ and the two quadratics coincide, contradicting distinctness. This proves the factor restriction. After checking the roots, $a=c=0$ and the first four positive zeros, invariance of the twists is therefore equivalent to complete splitting or one irreducible quadratic satisfying the pair equation and three linear factors. This criterion does not assert existence for the nonsplit alternative.

## Reproduction

From the code directory with assertions enabled run

```
python -B fifth-weight.py
```

The program uses rational arithmetic to verify the example, weight comparisons and numerical bounds. It checks the recurrence through $v_{12}$ in the case $c=ab$, $d=b^2$ and the discriminant of $P''$ on a product grid of nine values per variable. The identities have degree at most eight in each variable by assigning weights $1,2,5$ to $a,b,e$ respectively. It checks the two-pair identity on a five-by-five grid, sufficient by individual degree at most four. For orders two through 24 it also checks the perturbed polynomials with $\epsilon=1/1000$ at distance $1/4$ to either side of each old root. The general perturbation argument only requires sufficiently small $\epsilon$ for each fixed order. Expected output is **OK**.
