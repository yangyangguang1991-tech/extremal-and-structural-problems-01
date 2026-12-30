# Offset rigidity for Steinhaus triangles with two free endpoints

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-009](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/entries/PC-ESP-01-009/offsets)

## 1. The classification

Let $m>1$ be odd, let $n$ be positive, and suppose $3\mid n$ and $m\mid n+1$. Calculations on letters are in $\mathbb Z/m\mathbb Z$. A triangle starts from a word of length $n$. Each new row consists of consecutive sums in the previous row. Balance means that each residue occurs $n(n+1)/(2m)$ times in the entire triangle.

For $j,k\ge0$ with $j+k=n-1$ put $h=(k-j)\bmod 3$. With arbitrary residues $L,A,C,U,V$ take
$$
 x_j=(L(j-k)-2C,\ Lk+C+A,\ -Lj+C-A)_h
       +U{\bf1}_{j=0}+V{\bf1}_{k=0}.
$$
Here the first component has index zero. The three offsets $(-2C,C+A,C-A)$ range over **all** zero-sum triples because two is invertible. Neither reflection symmetry nor a relation between the two endpoint corrections is assumed.

**Theorem.** Balance holds exactly for $m=7$, $L$ a unit, $C=0$, $U=L$, $V=-L$, and the following normalized pairs.
$$
 (n\bmod 42,A/L)\ \in\ \{(6,3),(6,6),(27,6)\}.
$$

The [companion paper](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/entries/PC-ESP-01-009/corners) treats $C=0$. Here $C$ is free. Both offset parameters already appear in [Hanfeng Lin, Molluzzo's Problem for Finite Abelian Groups, supplement S1.2, Theorem S3 and (S3)–(S6)](https://hexagonmath.org/pdf/2612.01894v1#page=68). Lin excludes unmodified rows with both linear coefficients free. We set his second coefficient to zero and allow endpoint changes. [Chappelon, Balanced simplices, Section 1.1](https://arxiv.org/pdf/1402.4912#page=2) credits unrestricted existence at modulus seven to his thesis. See also [Lin's Theorem 8](https://hexagonmath.org/pdf/2612.01894v1#page=53).

## 2. The total sum and the obstruction at zero slope

Write $i+j+k=n-1$. Before the endpoint corrections the value at depth $i$ is
$$
 (-1)^i\,(L(j-k)-2C,\ L(k-i)+C+A,\ L(i-j)+C-A)_h .
$$
Indeed the parents have coordinates $(i-1,j,k+1)$ and $(i-1,j+1,k)$, hence indices $h+1,h-1$ respectively. The sums of the coefficients of $L$ in the two selected linear forms are $k-j,i-k,j-i$ in index order. The offsets sum to zero over the three indices. The sign change gives the recurrence.

The $L,A$ contributions are odd under exchanging $j,k$ and sum to zero. In a row of length $\ell$ the index is $\ell-1+j$ modulo three. The signed contribution of $C$ in that row is $(-1)^{n-\ell}C$ times $0,-2,2$ for $\ell\equiv0,1,2\pmod3$ respectively. Every six consecutive lengths cancel. The total is $-4\delta C$ where $\delta=n\bmod2$. The endpoint increments travel along the two edges and add at the bottom. They contribute $n(U+V)$. Since the sum of all residues of an odd order is zero and $n=-1$ modulo $m$, balance implies
$$
 U=B-2\delta C,\qquad V=-B-2\delta C,\qquad B=(U-V)/2.
$$

Balance descends to every divisor. If $p\mid m$ is prime and $L=0$ modulo $p$, the unmodified array uses at most six residues. At most $2n-1$ cells change. All prime divisors are at least five because $m$ is odd and $3\mid n$. For $p\ge11$ we have $n\ge12$ and $(5/11)n(n+1)/2>2n-1$. The inequality holds at 12 and the difference increases thereafter. Thus missing residues cannot receive their required counts.

For $p=5,7$, if an offset vanishes the three offsets are $0,t,-t$ in some order. At most three symbols occur. The missing residues require at least $(1-3/p)n(n+1)/2$ changes. This exceeds $2n-1$ from $n=9$ for $p=5$ and from $n=6$ for $p=7$, including those endpoints. Both differences increase on the stated ranges. These are the least admissible lengths. If no offset vanishes then zero needs $n(n+1)/(2p)$ insertions. That number exceeds $2n-1$ from $n=24$ for $p=5$ and $n=27$ for $p=7$. The intervening admissible lengths are just $9$ and $6$ respectively since successive ones differ by $3p$. Here $C$ is nonzero, so scale to $C=1$. The finite test below checks every $A,B$ at those two lengths and finds no solution. Thus $L$ is a unit modulo $m$. Scale it to one and write $a=A/L,\ b=B/L,\ c=C/L$ for the original parameters.

## 3. Exact periodicity of the discrepancy

Put $P=6m$. Fix the admissible representative $0<n_0<P$ of the given class and write $n=n_0+qP$. Reduce the three coordinates separately to $r,s,t$ in $[0,P)$, so $t$ is the least residue of $n_0-1-r-s$ modulo $P$. The original value depends only on these reduced coordinates. For each fixed coordinate and either of the remaining two as free coordinate the unmodified array has exactly $P/m$ occurrences of each letter along that fiber. To see this, fix the free coordinate modulo six. Increasing it by six decreases the third by six modulo $P$, keeping color and sign fixed. The letter changes by one of $\pm 6,\pm 12$, all units modulo $m$. A cycle of $m$ steps therefore visits every letter once.

Put $g=(n_0-1-r-s-t)/P$. The number of cells with these reduced coordinates is
$$
 \frac{(q+g+1)(q+g+2)}{2}.
$$
Indeed the three nonnegative translation indices have sum $q+g$, and the formula gives zero also for sums $-1,-2$. These are the only possible negative sums because $-2\le g\le0$. In each letter class the number of reduced triples and the separate sums of $r,s,t$ are independent of the letter by fiber uniformity. Thus the coefficients of both $q^2$ and $q$ in each unmodified multiplicity are independent of the letter. Their sum over all letters is forced by the total number of cells. Subtracting the quota leaves only a constant for each residue.

The left edge excluding the bottom is parameterized by $j=0$, $1\le k\le n-1$. Its unmodified labels acquire a full uniform period when $q$ increases by one. The same holds on the right edge. Translating these new periods by the fixed individual endpoint increments preserves uniformity. The common bottom has the same original and corrected values at every $q$. Therefore the **entire vector of deviations from balance** is unchanged under $n\mapsto n+6m$.

## 4. An obstruction at large primes

Fix a prime divisor $p\ge11$ and write $n=6z+e$ with $e=0$ or $3$. For each $d\in\{2,3,4,5,6,8\}$ let $S_d$ denote the sum of the $d$-th powers of the corrected entries. Every such sum must vanish modulo $p$, since $0<d<p-1$ and the nonzero field elements form a cyclic group.

On this parity class every coefficient of $S_d$ in $a,b,c$ has degree at most $d+2$ in $z$. Here is a direct check of the range. Split $j,k$ into residue classes modulo six, with offsets $r,s\in[0,5]$. Since $i=n-1-j-k$, the sign and color are fixed and the two translation indices have sum at most $z+\lfloor(e-1-r-s)/6\rfloor$. The constant term in this upper limit belongs to $\{-2,-1,0\}$. Summing a monomial of total degree at most $d$ over this simplex gives degree at most $d+2$. One can use binomial polynomials and the identity
$$
 \sum_{v+w\le K}\binom{v}{f}\binom{w}{g}=\binom{K+2}{f+g+2}.
$$
The right side also gives zero for $K=-1,-2$. Each edge excluding the bottom gives a single sum over $1,\ldots,n-1$ with the same residue splitting, and the bottom term is a polynomial. This proves the asserted bound for $z\ge1$.

At node $i=1,\ldots,d+3$ form the actual integer row for $n=6i+e$ with symbolic parameters and perform the additions. Weight its power sum by
$$
 \frac{(-1)^{i-1}\binom{d+2}{i-1}
        \prod_{1\le j\le d+3,\ j\ne i}(6j+1+e)}
      {6^{d+2}(d+2)!}.
$$
These are Lagrange weights for evaluation at $-(1+e)/6$, the required value of $z$ modulo $p$. The denominators are invertible even at eleven. Call the weighted sums $M_d$. Under reflection and negation the only parameter that changes is $c\mapsto-c$. Hence $M_d=c^{d\bmod2}E_d(a,b,c^2)$. No division by a zero residue will be used.

**Branch $c\ne0$.** Put $t=c^2$. For $e=0$ use $E_3=0$ to substitute
$$
 t=a^2-7a+12b^2-24b-9/2.
$$
For $e=3$ use $E_2=0$ to substitute
$$
 t=ab/2+b^2/4-1/24.
$$
The respective coefficients of $t$ are $1,16$. After substitution let $G$ be the numerator of the unused equation from $E_2,E_3$. For $d=4,5,6$ let $P_d$ be the numerator of the substituted $E_d$. Here the numerator means multiplication by the least common positive denominator of all coefficients. Set $R_d=\operatorname{Res}_b(G,P_d)$. A common solution implies
$$
 p\mid\gcd\big(\operatorname{Res}_a(R_4,R_5),\operatorname{Res}_a(R_4,R_6)\big).
$$
Specializing coefficients can lower degrees. The Sylvester matrix still annihilates a column of successive powers of the common root, so the divisibility remains valid. In both parity classes the displayed gcd is positive and stripping all factors from $\{2,3,5,7\}$ leaves one. This excludes the branch.

**Branch $c=0$.** Use only $M_2,M_4,M_6,M_8$ at zero. The second moment is $2(1-6b^2+12b)/3$ for $e=0$ and $2(1-6b^2-12ab)/3$ for $e=3$, so $b\ne0$. Form resultants of its numerator with those of the other three moments. Eliminate $b$ for $e=0$ and $a$ for $e=3$. In the latter case strip the maximal monomial power of $b$ from each resultant. Pair the fourth-degree elimination with the sixth and eighth, eliminating the remaining variable. The positive gcds are respectively $2^{116}\cdot 3^{44}\cdot 7^5\cdot 13$ and $2^{160}\cdot 3^{46}\cdot 7$. Thus only $p=13$ in even parity remains among primes above seven.

## 5. Finite cases and descent

For each row of the following table, loop over $a,b,c$ modulo the indicated order, except that for 49 only the lifts of the already established modulo-seven solutions are needed. Use $U=b-2\delta c$ and $V=-b-2\delta c$. Add each row's counts to a histogram and replace the row by its adjacent sums until it is empty. A partial count exceeding the final quota can never decrease, so early rejection is exact.

| Order | Side | Balanced triples $(a,b,c)$ |
|---:|---:|:---|
| 5 | 9, 24 | None |
| 7 | 6 | $(3,1,0),(6,1,0)$ |
| 7 | 27 | $(6,1,0)$ |
| 13 | 12, 51 | None |
| 49 | 48, 195 | None |

These sides exhaust the two admissible classes modulo $6m$ for each order. By the exact period just proved there is no need to bound a further index. Projection to each prime divisor now forces $m=7^v$. Projection to 49 rules out $v\ge2$ since $42$ divides $294$ and the admissible sides 48 and 195 reduce to 6 and 27. This proves both directions of the theorem.

## 6. Two exact calculations

The [first program](offsets.py) implements the affine rows and Sylvester resultants of Section 4. The [second program](independent.py) computes the cells directly by Section 2. In the linear parts it replaces $i=n-1-j-k$ by $-2-j-k$ before interpolation. This leaves the sign unchanged because the sign is evaluated separately at the actual integer depth. The replacement preserves the desired value at $n=-1$ and respects the degree bound. Newton differences at consecutive integers evaluate the resulting polynomial. For degree bound $N=d+2$ the multiplier of difference order $r$ at node one is $\binom{-(7+e)/6}{r}$, with common scale $6^N N!$.

For $c\ne0$ the first two equations give the following equivalent relations.
$$
\begin{aligned}
 e=0:\quad &6b^2=12b+1,
 & 2c^2&=2a^2-14a-5,\\
 e=3:\quad &30b^2=(144-60a)b+24a^2+48a+485,
 & 5c^2&=a^2+2a+6b+20 .
\end{aligned}
$$
For a relation $Db^2=Pb+Q$ reduce each higher equation to $r+s b=0$ by clearing powers of $D$. Its product with the conjugate, scaled by $D$, yields $D r^2+P r s-Qs^2=0$. This identity holds even for a repeated quadratic root. If $c=0$, the same norm applies in even parity. In odd parity substitute $a=(1-6b^2)/(12b)$ directly and remove powers of the nonzero $b$. Fraction-free elimination of the integer Sylvester matrices then leaves the same prime restrictions. The second finite count evaluates the closed formula independently at each cell. Both calculations include the two zero-slope cases in Section 2.
