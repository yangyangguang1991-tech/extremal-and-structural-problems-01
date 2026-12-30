# The largest index divisibility coefficient for real roots in order four

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A139

For an integer sequence $u=(u_n)_{n\ge0}$ given by a monic homogeneous recurrence with constant integer coefficients, define $\delta,\kappa$ by

$$
              \#\{1\le n\le x:n\mid u_n\}
                 =\delta x+\kappa x/\log x+o(x/\log x).
$$

We allow zero roots, repeated roots and quotients of distinct nonzero roots that are roots of unity. The proof below establishes the expansion as well as the bounds on $\kappa$.

**Theorem.** Among recurrences of order at most four with only real characteristic roots the maximum is

$$
                             \kappa=61/30.
$$

The roots need not all be rational for equality. We give a criterion in terms of the characteristic polynomial, the first three positive terms and three finite state tests. The proof has to control a single twist whose reciprocal weight may exceed the proposed maximum. A Galois argument and a descent on one auxiliary curve rule out this excess after averaging.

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

## Restrictions on the first zeros

If at most three distinct absolute values survive, each contributing parity has at most two zeros. The weight is at most two. Indeed if $1,2,3$ occur, a fourth index is even and at least six, and otherwise the bound is $1+1/2+1/4+1/5$. This covers lower order, repeated or zero roots, vanished coefficients and opposite pairs. Thus take four distinct nonzero real roots with distinct absolute values and all four coefficients nonzero. Each twist has at most five zeros, at most three of either parity. Write

$$
 P(X)=X^4-aX^3+bX^2-cX+d,\qquad
 H(z)=\sum_{j\ge0}h_j z^j=\frac1{1-az+bz^2-cz^3+dz^4}.
$$

**Three consecutive initial zeros.** If $v_1=v_2=v_3=0$, then $v_{4+j}=v_4 h_j$ for $j\ge0$ with $v_4\ne0$. Every $h_{2j}$ is positive. For independent exponential random variables $X_i$ of mean one and the roots $\lambda_i$,

$$
               (2j)!\,h_{2j}=\mathbb E\Big(\sum_i\lambda_i X_i\Big)^{2j}>0
$$

by expansion and the factorial moments. Let $g_j$ be the complete homogeneous polynomial in the squared roots and $g_{-1}=0$. Subtracting $H(-z)$ from $H(z)$ gives $h_{2j+1}=a g_j+c g_{j-1}$. For $j\ge1$ the ratios $g_j/g_{j-1}$ decrease strictly. To see this add a positive variable $x$ to a list with complete homogeneous sequence $q_j$ having nonincreasing ratios, starting with one variable. The new sequence $r_j=q_j+xr_{j-1}$ satisfies

$$
\begin{aligned}
 r_j^2-r_{j-1}r_{j+1}
 &=r_jq_j-r_{j-1}q_{j+1}\\
 &=\sum_{i=0}^{j-1}x^i(q_{j-i}q_j-q_{j-1-i}q_{j+1})+x^j q_0q_j>0 .
\end{aligned}
$$

Thus for $a\ne0$ at most one further zero is possible and its index is at least seven. When $a=0$ we have $c\ne0$ since otherwise roots come in opposite pairs, so the sole further zero is five. This proves the bound $61/30$ in this case, with equality exactly for $a=0$. The argument also works with reciprocal roots.

**The pattern $1,2,4,5$.** If all four are zeros, $v_3\ne0$ and the recurrence gives $b=0$. Since $a^2=\sum_i\lambda_i^2>0$, divide the roots by $a$ and the $n$th term by $a^n$. Keep the same symbols for the normalized data. Then $a=1$, $\sum_i\lambda_i=\sum_i\lambda_i^2=1$ and $|\lambda_i|<1$. Newton's identities give $3c=\sum_i\lambda_i^3-1<0$. Summing the recurrence yields

$$
 \sum_{j\ge0}\frac{v_{j+1}}{v_3} z^j=z^2(1-z)H(z),\qquad
              \frac{v_{6+j}}{v_3}=c h_j-d h_{j-1},\quad h_{-1}=0.
$$

At least two roots are positive by their sum and they cannot all be positive since $b=0$. With two positive roots each exceeds the sum of the negative magnitudes, since the other positive root is below one. Pair each positive $X$ with a negative $-B$. The coefficients of $1/((1-Xz)(1+Bz))$ are $(X^{j+1}-(-B)^{j+1})/(X+B)>0$. Hence $h_j>0$ and $d>0$ excludes every further zero.

With three positive roots $X>Y>Z$ and a negative $-B$, set $s=X+Y+Z=1+B$. Then

$$
 XY+YZ+ZX=Bs\le s^2/3,\qquad
 XYZ\le (XY+YZ+ZX)^2/(3s)=B^2s/3
$$

by the square-sum inequality on $XY,YZ,ZX$. Thus $B\le1/2$, $X>s/3\ge B$ and $Y>B/2$ since $Bs<s(Y+Z)$. We have $c=XYZ-B^2s<0$, $d=-BXYZ<0$, and $|d/c|\le B/2$. Also $h_j-Yh_{j-1}>0$ by removing the $Y$ factor and pairing $X,-B$. Again there is no further zero.

## One exceptional pattern

Write $S(t_1,\ldots,t_r)=\sum_j1/t_j$. Outside the initial triple the following bounds all fall below $61/30$.

$$
 \begin{array}{l|l}
 \text{Condition on zeros}&\text{Upper bound}\\ \hline
 \text{Missing 1 or 2}&S(1,3,4,5,6)\\
 1,2\text{ present, 3 and 4 absent}&S(1,2,5,6,8)\\
 1,2,4,5\text{ present}&S(1,2,4,5)\\
 1,2,4\text{ present, 3,5,6 absent}&S(1,2,4,7,8)\\
 1,2,4,6\text{ present, 3,5,7 absent}&S(1,2,4,6,9)
 \end{array}
$$

For the second row, if $5,6,7$ occur together, reversing to $v_{8-j}$ gives zeros at $1,2,3,6$, contradicting $h_2>0$ for reciprocal roots. The last row already uses three even zeros. Hence the only remaining set is $T_*=\{1,2,4,6,7\}$ of weight $173/84$.

Scale such a twist to $v_3=1$. Then $v_5=-b$, $v_6=-ab+c$ and $v_7=a v_6+b^2-d$, so

$$
             P(X)=X^4-aX^3+bX^2-abX+b^2,\qquad b\ne0.
$$

If $b>0$, each root would satisfy $aX=X^2+b^2/(X^2+b)>0$, forcing one sign, contrary to five zeros. Divide the roots by $\sqrt{-b}$ and change all signs if needed. The normalized polynomial is

$$
           f(X)=X^4-A X^3-X^2+A X+1,\qquad A=|a|/\sqrt{-b}.
$$

Dividing by $X^2$ and setting $s=X-1/X$ gives $s^2-As+1=0$. Four distinct real roots force $A>2$. In increasing order the roots are

$$
        -1/Y,\ -1/X,\ Y,\ X,\qquad
        X>Y>1,\qquad (X-1/X)(Y-1/Y)=1 .
$$

Also $A=X-1/X+1/(X-1/X)>X$.

## Averaging over permutations

For the exceptional polynomial, vanishing at $1,2,4$ fixes the sequence up to scale since four consecutive terms determine it. Before normalization $v_0=a v_3/b^2$ is nonzero and unchanged by any twist. Consequently any other twist with these three zeros gives exactly the same sequence. The permutations giving $T_*$ therefore form a coset of the stabilizer of one coefficient assignment, by independence of the exponentials.

If this is a proper coset it accounts for at most half the group. Every other permutation has weight at most $239/120=S(1,2,5,6,8)$ by the first two rows of the table and the bound $S(1,2,3,7)$ for an initial triple with $a\ne0$. Hence

$$
        \kappa\le\frac12(173/84+239/120)=3403/1680<61/30 .
$$

Suppose all permutations preserve the exceptional set. They preserve the coefficient vector as just shown. Common scaling of the roots and common scaling of the coefficients leave this permutation property intact. We use the original action on labels, without assuming invariance of the normalizing square root. For the normalized roots and $v_3=1$, partial fractions of $z^2(1-Az)/\prod_i(1-\lambda_i z)$ give the coefficients at $\lambda$ as

$$
                          \frac{\lambda-A}{\lambda f'(\lambda)}.
$$

Since $A>X$, their signs in order are $(-,+,+,-)$. Every Galois permutation also commutes with the rational involution $\lambda\mapsto b/\lambda$ on the original roots, acting as $(1\,3)(2\,4)$ on the labels. Only $(1\,4)(2\,3)$ remains as a possible nonidentity sign-preserving permutation. It requires equal coefficients $C_1=C_4$, $C_2=C_3$. The zeros at one and two now give respectively

$$
 -C_2/C_1=(X-1/Y)/(Y-1/X)=X/Y,\qquad
 -C_2/C_1=(X^2+1/Y^2)/(Y^2+1/X^2)=X^2/Y^2,
$$

which is impossible. Thus all original roots would have to be rational.

## Excluding rational splitting

Pair the original roots by product $b$ and write the sums of the two pairs as $p,q$. Factoring into $X^2-pX+b$ and $X^2-qX+b$ gives $pq=-b>0$. Dividing the discriminants by $p^2,q^2$ gives rational squares $U^2=1+4q/p$, $V^2=1+4p/q$. Taking positive roots, $(U^2-1)(V^2-1)=16$. Substitution of $x=4(U+1)/(U-1)$ and $y=xV$ gives a rational point on

$$
                      E:\quad y^2=x(x^2-7x+16),\qquad x>4 .
$$

We give the descent to rule this out. For $y^2=x(x^2+A x+B)$ the two-isogenous curve has coefficients $-2A,A^2-4B$. By [Fisher's lectures, notes by Tomczak, Section 16.1](https://math.berkeley.edu/~ltomczak/notes/Lent2023/EC_Notes.pdf#page=49), the square-class maps on this pair have image orders with product $2^{\operatorname{rank} E(\mathbb Q)+2}$. They take the class of $x$, the class of $B$ at $(0,0)$ and one at infinity. Every class is represented by a signed squarefree divisor $D$ of $B$ and requires coprime $r,s$ and an integer $w$ with

$$
                 w^2=D r^4+A r^2s^2+(B/D)s^4.
$$

For $E$ the quadratic factor is positive so only $1,2$ are possible. At $D=2$ the residues of $2r^4-7r^2s^2+8s^4$ modulo 16 for $r,s$ not both even are $2,3,6,8,11,12$, none squares. The other curve is $y^2=x(x-1)(x+15)$. The eight possible classes are $\pm1,\pm3,\pm5,\pm15$. For $D=-1$ the residues of $-r^4+14r^2s^2+15s^4$ are $7,12,15$, again no squares. Its image is a proper subgroup of the eight classes. The product is at most four, proving rank zero.

Good reduction at 7 and 11 gives point counts 8 and 16 respectively, including infinity. By [prime-to-characteristic torsion injectivity, Lemma 10.3](https://math.berkeley.edu/~ltomczak/notes/Lent2023/EC_Notes.pdf#page=30) the order divides eight. Reduction at 11 excludes seven-primary torsion and reduction at 7 bounds the rest. There is only one nonzero rational point of order two, so the group is cyclic. The two points $(4,\pm4)$ double to $(0,0)$. A point of order eight would have to double to one of these. By the doubling formula

$$
               (x^2-16)^2=16x(x^2-7x+16).
$$

Writing $x=4z$ gives $(z^2-z+1)(z^2-3z+1)=0$ with no rational solution. The rational points are therefore infinity, $(0,0)$ and $(4,\pm4)$. This excludes $x>4$ and completes the averaging argument.

## Equality and an example with irrational roots

Equality requires four distinct absolute values, nonzero roots, $a=0$ and the zeros $1,2,3$ for every twist. For these data every candidate list is $\{1,2,3,5\}$. It remains to test $t=2,3,5$. For each compute an eventual period $m_t$ and require $t\mid u_{tr}$ for all sufficiently large representatives $r$ of every unit class modulo $m_t$. These finite tests are necessary since an omitted unit class has positive prime density. They are sufficient by the formula. For instance

$$
                 u_n=30(216-189\cdot2^n+56\cdot3^n+(-6)^n)
$$

has the required roots, $u_1=u_2=u_3=0$, $u_4=90720$, and all local tests pass.

For the equality analysis we will use a further observation. If $v_1=\cdots=v_{k-1}=0$ and the $k$ bases are distinct and nonzero, then $v_0\ne0$ and the coefficients at these bases are uniquely determined. For the monic polynomial $P$ with those roots, interpolation at zero of every polynomial of degree less than $k$ gives the coefficient at $\lambda$ as

$$
                     -\frac{v_0 P(0)}{\lambda P'(\lambda)}.
$$

The value $v_0$ is unchanged by twisting. Thus once the identity has the required initial zeros, all twists do exactly when $C(\lambda)=\lambda P'(\lambda)$ is constant on each Galois orbit of roots. Equivalently each $C(\lambda)$ is rational, since $P$ has rational coefficients. This gives a test without enumerating the group.

Here $C(\lambda)=-2b\lambda^2+3c\lambda-4d$, where $2b=-\sum_i\lambda_i^2\ne0$. Each orbit therefore has at most two elements. For an orbit of size two, write its sum and product as $s,p$ and the other pair's product as $q$. The other sum is $-s$ and $s\ne0$ by distinct absolute values. Equality of the two values of $C$ is equivalent to

$$
             2bs=3c,\qquad b=p+q-s^2,\quad c=s(q-p),
             \qquad q=5p-2s^2 .
$$

Two quadratic orbits would require both $s$ and $-s$ to equal $3c/(2b)$. Hence either the polynomial splits completely or there is exactly one irreducible quadratic with the displayed relation and two rational roots. Conversely either alternative gives invariance of $C$ provided the initial requirements hold.

For the second alternative take $s=1$, $p=-8$, $q=-42$. The polynomial

$$
        (X^2-X-8)(X-6)(X+7)=X^4-51X^2+34X+336
$$

has two irrational roots $(1\pm\sqrt{33})/2$. The sequence with initial state $(30,0,0,0)$ and this polynomial has $u_4=-10080$. It satisfies the local tests since every term is divisible by 30. Its coefficient thus equals $61/30$, even though the two conjugates are permuted nontrivially.

## Reproduction

From the code directory with assertions enabled run

```
python -B fourth-weight.py
```

For the quadratic example let $s_n$ be the sum of the $n$th powers of the two roots of $X^2-X-8$. Then $s_0=2$, $s_1=1$ and $s_{n+2}=s_{n+1}+8s_n$. In the interpolation formula $C$ has values $-528,1716,4368$ on the conjugate pair, 6 and $-7$ respectively. Thus an independent expression is

$$
           u_n=-10080\left(-\frac{s_n}{528}
                      +\frac{6^n}{1716}+\frac{(-7)^n}{4368}\right).
$$

The program enumerates both residue sets and both point counts, tests the rational weight comparisons and checks the integer-root example. It also computes indices zero through 64 of the nonsplit example, comparing the integer recurrence with interpolation using the traces of the powers of the quadratic roots. Expected output is **OK**. The infinite zero exclusions follow from the proof.
