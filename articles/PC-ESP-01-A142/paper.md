# Local splitting thresholds and simultaneous realization with a fixed difference

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A142

For multisets $A,B$ of size $n$ let $F_A(X)=\prod_{a\in A}(X-a)$ and similarly for $B$. An ideal Prouhet-Tarry-Escott solution has

$$
                          F_A-F_B=C\ne0 .
$$

In characteristic zero this is equivalent by Newton's identities to equality of the first $n-1$ positive power sums of two distinct multisets. Multiplicities within each side are allowed. No root can occur on both sides. Reflection symmetry about zero means $B=-A$ for odd $n$ and $A=-A$, $B=-B$ for even $n$. We normalize $v_p(p)=1$.

## Two realization results

Fix $n\ge3$. For a prime $p$ define

$$
\begin{aligned}
 T_p(n)&=v_p((n-1)!)+\lfloor\log_p(n-1)\rfloor+1,\\
 S_p(n)&=T_p(n)+{\bf1}_{p=2}\big(1+{\bf1}_{n\text{ is a power of two}}\big).
\end{aligned}
$$

**Local statement.** Every nonzero $C\in\mathbb Z_p$ with $v_p(C)\ge T_p(n)$ is realized by two monic split polynomials of degree $n$ with simple roots. For $v_p(C)\ge S_p(n)$ one can require reflection symmetry about zero. In these constructions each side has two roots differing by a unit.

**Simultaneous statement with fixed difference.** Fix a nonzero ordinary integer $C$, requiring $2\mid C$ when $n$ is odd. At finitely many primes prescribe symmetric monic split pairs over $\mathbb Z_p$ with difference $C$, allowing repeated roots. Then infinitely many pairwise affinely inequivalent symmetric pairs over $\mathbb Z$ have that exact difference, approximate the prescribed coefficients and roots with multiplicity to any specified finite precision, split simply over $\mathbb R$ and the specified local fields, and are separately irreducible over $\mathbb Q$. The parity condition is necessary in odd degree since the two constant terms are negatives. In particular the local models always exist if the indicated $S_p(n)$ conditions hold. The roots obtained globally are totally real algebraic integers of degree exactly $n$.

[Filaseta and Markovich (p. 4)](https://people.math.sc.edu/filaseta/papers/PTEProblemPaper2016Submitted.pdf#page=4) ask about local existence at two in all sizes and at every prime in size eleven. Both follow qualitatively by applying the simple-root observation of [Crane and Kopp (p. 25)](https://www.lms.ac.uk/sites/lms.ac.uk/files/files/NLMS_492_for_web.pdf#page=25) to a constant perturbation. See [Foster's thesis](https://scholarcommons.sc.edu/etd/6407/) on small dyadic sizes and [Niedbala Giraudin](https://hexagonmath.org/pdf/2611.00057v1#page=15) on smaller valuations. [Coshida (Lemma 5 and Corollary 6)](https://hexagonmath.org/pdf/2612.03780v3#page=4) gives the separated-root bound in degree eleven and a simultaneous criterion without reflection. The separation lemma also appears in [companion note PC-ESP-01-A145](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A145/paper.md). Distinct reductions force a unit difference, excluded in the five cases of [companion note PC-ESP-01-A141](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A141/paper.md).

## Simple roots under a constant perturbation

Let $F(X)=\prod_{i=1}^n(X-a_i)$ with distinct $a_i\in\mathbb Z_p$. Define

$$
 d_i=v_p(F'(a_i))=\sum_{j\ne i}v_p(a_i-a_j),\qquad
 r_i=\max_{j\ne i}v_p(a_i-a_j).
$$

If $v_p(t)>\max_i(d_i+r_i)$, with $v_p(0)=\infty$, the polynomial $F-t$ has a unique root in each $a_i+p^{r_i+1}\mathbb Z_p$. Indeed substituting $X=a_i+p^{r_i+1}Y$ yields

$$
 Y\prod_{j\ne i}\left(1+\frac{p^{r_i+1}Y}{a_i-a_j}\right)
                   =\frac{t}{p^{r_i+1}F'(a_i)}.
$$

The right side is integral and the left side reduces to $Y$. The root modulo $p$ is simple. At each stage adding $p^h b$ to $Y$ changes the left side by $p^h b$ modulo $p^{h+1}$, determining the next digit uniquely. Completeness yields a root. The balls are disjoint and their number equals the degree. The same reasoning applies to coefficient perturbations divisible by $p^N$ with $N>\max_i(d_i+r_i)$. After division by $p^{r_i+1}F'(a_i)$ the added polynomial is integral with nonconstant coefficients divisible by $p$. Increasing the exponent used instead of $r_i+1$ and then $N$ gives arbitrary requested closeness.

## Computing the thresholds

With centers $0,\ldots,n-1$ the derivative magnitude at $i$ is $i!(n-1-i)!$, a divisor of $(n-1)!$, while $r_i\le\lfloor\log_p(n-1)\rfloor$. Thus $F,F-C$ suffice at the first threshold.

For $n=2m+1$ translate the centers to $-m,\ldots,m$. The polynomial $F$ is odd. Use $F+C/2,F-C/2$. The root differences are unchanged and the extra cost is $v_p(2)$. For $n=2m$ at an odd prime use $\pm1,\pm3,\ldots,\pm(2m-1)$. The common spacing two is a unit and the polynomial is even. Use $F-C,F-2C$.

For $n=2m$ at two, take $\pm1,\ldots,\pm m$. Deleting zero from the full interval gives

$$
 |F'(\pm i)|=\frac{(m+i)!(m-i)!}{i}
             =\frac{(2m)!}{i\binom{2m}{m+i}} .
$$

Since $i\binom{2m}{m+i}=m(2\binom{2m-1}{m+i-1}-\binom{2m}{m+i})$, we get $d_i\le v_2((n-1)!)+1$. The bound $\lfloor\log_2 n\rfloor$ for $r_i$ costs one extra digit only for a power of two. Again $F-C,F-2C$ work. Each choice of centers contains distinct residues and the perturbed roots retain these residues. In size eleven this gives $T_2=12,S_2=13$, sufficient for every unit part. The cited example of valuation eleven shows why these numbers should not be interpreted as minima.

## Separating repeated roots at fixed difference

Work over $\mathbb Z_p$ and let $F,G$ be monic split polynomials of degree $n$ with $F-G=C\ne0$. Both can be made simply split by one arbitrarily small common perturbation of degree at most $n-2$. This preserves the constant difference. It can also preserve a specified reflection $X\mapsto b-X$ with $b\in\mathbb Z_p$ when both even-degree polynomials are invariant or the odd-degree polynomials are interchanged up to a minus sign.

For each distinct root $r$ let $H_r$ be its polynomial, $e_r$ its multiplicity and $U_r(X)=H_r(X)/(X-r)^{e_r}$. There are no shared roots. The common nonzero derivative is divisible by the product of all $(X-r)^{e_r-1}$, so $M=\sum_r(e_r-1)\le n-1$. If $M=0$ there is nothing to do.

At each repeated root choose $e_r$ distinct $p$-adic integers $\xi_{r,j}$ of sum zero, for instance consecutive opposite pairs starting at one with zero added for odd length. They need not be distinct after reduction. For $\delta=p^N$ put

$$
 T_{r,N}=U_r(X)\left(\prod_j(X-r-\delta\xi_{r,j})-(X-r)^{e_r}\right).
$$

The coefficients are $O_p(\delta^2)$, meaning bounded by a constant times $|\delta|_p^2$ in absolute value. Interpolate over $\mathbb Q_p$ by the Chinese remainder theorem, choosing the unique $Q_N$ of degree less than $M$ with

$$
               Q_N\equiv T_{r,N}\pmod{(X-r)^{e_r-1}}\qquad(e_r\ge2).
$$

This is a fixed linear map from coefficient data, so $Q_N$ also has coefficients $O_p(\delta^2)$ even if its interpolation matrix has denominators. For large $N$ these are integral. Division of the discrepancy by the fixed monic power preserves this estimate. Hence coefficientwise

$$
 \delta^{-e_r}(H_r+Q_N)(r+\delta t)
       =U_r(r+\delta t)\prod_j(t-\xi_{r,j})+O_p(\delta).
$$

The unconstrained term at order $e_r-1$ contributes only $O_p(\delta)$ after scaling. For a simple root use $\xi_{r,1}=0$ and the same estimate follows directly. Each limit has distinct simple roots at the chosen points. Clear any bounded denominators by a fixed scalar. At each point the value tends to zero while the derivative tends to a nonzero limit, so Hensel's inequality gives a root arbitrarily nearby. The neighborhoods can be made disjoint. Scaling back separates the clusters at different old roots, producing all $n$ roots per polynomial and preserving closeness with multiplicity.

For $\iota(X)=b-X$, choose the lists at reflected roots as negatives of one another, with a symmetric list at a fixed point. Then $T_{\iota(r),N}(\iota(X))=(-1)^n T_{r,N}(X)$. Uniqueness of the interpolant gives $Q_N\circ\iota=(-1)^n Q_N$. No averaging by two is needed, even when $p=2$ and $b/2$ is outside $\mathbb Z_2$. The same derivative budget and interpolation work for any finite set of distinct split levels $H-c_i$ of a monic polynomial $H$.

## Keeping the integer difference fixed

Separate any repeated local roots as above with half the allowed error or less. At each prescribed prime $p$, choose a power $p^{N_p}$ such that approximating coefficients to that precision preserves splitting into simple roots and the desired neighborhoods, by the simple-root argument. Increase $N_p$ to meet any direct coefficient requirements. The local roots of any monic integral polynomial that splits in $\mathbb Q_p$ are integral.

Take the monic integer polynomial $H$ with roots $\pm1,\ldots,\pm\lfloor n/2\rfloor$ and in odd degree zero as well. Put $H_M(X)=M^n H(X/M)$ for large positive integers $M$. We use bounded integer corrections to the coefficients. Each coefficient is chosen by the Chinese remainder theorem in a fixed set of residues of a fixed modulus, independently of $M$.

**Odd degree.** Every local pair has the form $P_p+C/2,P_p-C/2$ with $P_p$ odd. Change the coefficients of odd powers below degree $n$ in $H_M$ by bounded integers so that the resulting $P_M$ agrees with each $P_p$ modulo $p^{N_p}$. Take $P_M+C/2,P_M-C/2$.

**Even degree.** Take two distinct auxiliary primes $q,r$ outside the specified set. Write the local pairs as $P_p,P_p-C$ with $P_p$ even. Change the coefficients of even powers below the leading one to match these $P_p$ to the required precision. Simultaneously impose on $P_M$ the conditions

$$
  [X^j]P_M\equiv0\pmod{qr}\quad(1\le j<n),
  \qquad P_M(0)\equiv q\pmod{q^2},\quad P_M(0)\equiv C+r\pmod{r^2}.
$$

All moduli across distinct primes are coprime. Now $P_M$ is Eisenstein at $q$ and $P_M-C$ is Eisenstein at $r$. This places no valuation requirement on $C$ at either prime.

**Real roots and odd-degree irreducibility.** For either polynomial $A_M$, the normalized $M^{-n}A_M(MX)$ tends coefficientwise to $H$. Its values at the endpoints of the disjoint intervals $(a-1/4,a+1/4)$ about the integer roots $a$ eventually have opposite signs. This gives $n$ distinct real roots, and those near nonzero centers in the original scale have modulus at least $3M/4$. In odd degree at most one root fails this lower bound. A factorization into monic integral factors of positive degree would give a factor containing only large roots. Its nonzero constant term would have magnitude greater than $|C|/2$ for large $M$ but would divide $\pm C/2$. Gauss's lemma thus gives irreducibility also in odd degree.

The sum of the roots on either side is zero. The sum of squares equals $M^2$ times the positive center square sum plus $O(1)$ by the bounded corrections and $n\ge3$. These sums are distinct for all sufficiently large consecutive integer $M$. A common invertible affine map between two pairs must have translation zero by the root sums and slope $s$ with $s^n=\pm1$ since the signed difference is fixed up to interchange. Its real slope has $s^2=1$, contradicting distinct square sums. Even allowing a complex slope does not change this since two distinct real inputs have real images.

Finally if only valuations $e_p\ge S_p(n)$ and finite precision unit parts are prescribed, choose an integer $C$ in the corresponding classes modulo $p^{e_p+h_p}$ for unit precision $h_p\ge1$. Impose evenness for odd $n$ if two is absent. This is consistent by the Chinese remainder theorem. Apply the local construction and then the fixed-difference result. This imposes local splitting at an arbitrary finite list of primes. The resulting polynomials have no rational roots.

## Reproduction

From the code directory run

```
python -B fixed-difference.py
```

For $3\le n\le12$ the program chooses $C=\prod_{p\in\{2,3,5\}}p^{S_p(n)}$. In even degree it chooses the positive centers congruent to $i$ at two and $2i-1$ at three and five, modulo $p^{1+\lfloor\log_p n\rfloor}$ for the corresponding prime. This preserves every pairwise difference valuation. The scale $M$ is divisible by 7 and 11 and prime to 30. A single constant correction divisible by $C$ then enforces both Eisenstein conditions. In odd degree the program uses the consecutive centered roots.

The tests check the real endpoint bound $(M/2)^n$ for the constant shifts using intervals of radius $M/2$ and check the odd-degree large-root criterion or both Eisenstein conditions. They lift one root in every labeled ball, multiply back the linear factors and compare every coefficient modulo a prime power. Output gives degree, difference and the three precision exponents. For $n=11$ these are $11197440000$ for the difference and $19,14,11$ for the exponents. The checks use simple local models. The interpolation proof handles repeated roots.
