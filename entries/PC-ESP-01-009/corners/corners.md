# Endpoint corrections in antisymmetric Steinhaus triangles

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [PC-ESP-01-009](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/tree/main/entries/PC-ESP-01-009/corners)

## 1. A classification for one family of rows

An additive triangle starts with $n$ residues modulo $m$. Each cell below the top row is the sum of the two neighbors above it. Balance means that each residue occurs $n(n+1)/(2m)$ times. We study a family of rows in which all but the endpoints follow three interlaced arithmetic progressions.

Assume throughout that $m>1$ is odd, $3\mid n$ and $m\mid n+1$. For $0\le j<n$ put $k=n-1-j$ and $c=(k-j)\bmod 3$, with representatives $0,1,2$. Write $(s_0,s_1,s_2)_c=s_c$. For residues $L,A,B,D$, take the initial row
$$
L(j-k,k,-j)_c+(0,A,-A)_c+B\,{\bf1}_{j=0}+D\,{\bf1}_{k=0}.
$$

**Theorem.** This triangle is balanced precisely when $m=7$, $L$ is a unit, $D=-B$, $B=L$, and one of the following two conditions holds.
$$
\begin{aligned}
 n&\equiv 6\pmod {42}, & A/L&\in\{3,6\},\\
 n&\equiv 27\pmod {42},& A/L&=6 .
\end{aligned}
$$

For example, $n=6$, $L=B=1$, $D=-1$, $A=3$ gives the row $(5,4,6,1,3,2)$ modulo seven. The twenty-one cells have three copies of each residue.

### Scope and attribution

The starting array and the cyclic moment method come from Hanfeng Lin, [Molluzzo's Problem for Finite Abelian Groups, supplement S1.2](https://hexagonmath.org/pdf/2612.01894v1#page=68), equations (S3) and (S4). Theorem S3 there rules out balance in the unmodified family, even with more general slopes. Here the coefficient of the second linear form in (S3) is zero. We allow arbitrary changes at both endpoints and determine their effect. Lin's Theorem 8 already treats existence for order seven. Our statement concerns the shape of the row. It gives no exclusion for unrestricted rows.

## 2. Reduction to two parameters

Use coordinates $i,j,k\ge0$ with $i+j+k=n-1$. The depth is $i$ and $j$ increases along a row. Before any change at the endpoints the entry is
$$
(-1)^i\{L(j-k,k-i,i-j)_c+(0,A,-A)_c\},\qquad c=(k-j)\bmod 3.
$$
Indeed, the parents have coordinates $(i-1,j,k+1)$ and $(i-1,j+1,k)$ and colors $c+1,c-1$. For $c=0,1,2$ their unsigned linear parts sum respectively to $k-j,i-k,j-i$, and their constants sum to the negative of the child's constant. The depth sign gives the recurrence. Interchanging $j,k$ negates the entry, so the total sum is zero.

Changing the left endpoint adds $B$ on the left edge at each depth, and changing the right one adds $D$ on the right. At the bottom both increments apply. The total sum changes by $n(B+D)$. A balanced triangle has zero sum because $m$ is odd. Since $n=-1$ modulo $m$, we obtain $D=-B$.

**The slope must be a unit.** If a prime $p\mid m$ divides $L$, project the triangle modulo $p$. Balance descends to this quotient. Before the changes at most three symbols occur, and only $2(n-1)$ entries can change. Thus
$$
\frac{p-3}{p}\,\frac{n(n+1)}2\le 2(n-1).
$$
This is impossible. The primes are at least five. For $p=5$ we have $n\ge9$ and $n(n+1)>10(n-1)$. For $p\ge7$ we have $n\ge6$ and $n(n+1)>7(n-1)$. Both quadratic differences are positive at the indicated thresholds and increase thereafter.

We may therefore scale by $L^{-1}$ and put $a=A/L$, $b=B/L$. See Section 5 for the final descent from composite orders. The argument for large primes uses only the moments of orders two, four, six and eight.

## 3. Moment polynomials

Fix a prime $p\mid m$, $p\ge11$. In a balanced triangle every power sum of degree $1\le d<p-1$ vanishes modulo $p$, by summing powers in the multiplicative group of the field. For even $d$ use the notation
$$
F_d(x)=x^d+(x+a)^d+(x-a)^d,\qquad
V_t=(-1)^{n-1-t}(-t,2t+2+a,-2-t-a)_{t\bmod 3}.
$$
The necessary congruences are $M_d=0$ for $d=2,4,6,8$, where
$$
M_d=\sum_{\substack{j,k\ge0,\ j+k<n\\j\equiv k\pmod3}}F_d(j-k)
+2\sum_{t=1}^{n-1}\big((V_t+b)^d-V_t^d\big).
$$

To see the first term, rotate $(i,j,k)$ to $(j,k,i)$. This sends $c$ to $c-1$ because $i+j+k\equiv-1$ modulo three. Each orbit has length three and one member with $c=0$. The selected linear part stays fixed around the orbit, the offsets are $0,a,-a$, and the signs disappear. The second term corrects the two edges. At $j=0,k=t$ substitute $i=n-1-t$ and reduce $n$ to $-1$ in the linear part. The opposite entry is its negative. The shared bottom cell does not change.

### Interpolation at a rational point

Write $n=6z+e$ with $e=0$ or $3$. Treat the displayed expression for $M_d$, including the already simplified $V_t$, as a polynomial in $z$. Its degree is at most $d+2$. In the first sum set $j=3s+r,k=3u+r$ for each $0\le r\le2$. The upper bound on $s+u$ is $2z+\lfloor(e-1-2r)/3\rfloor$. Summing a polynomial of degree $d$ twice increases the degree by at most two. The second sum splits into six progressions with affine endpoints. All nonempty ranges follow the same formulas for $z\ge1$, which includes every admissible side for these primes.

Use nodes $1,\ldots,d+3$ and evaluate the Lagrange interpolant at $z=-(1+e)/6$. This is legitimate modulo $p$ since the node differences are at most ten and $p$ does not divide six. The scaled integer numerator therefore vanishes at any solution.

## 4. An integer certificate for the prime restriction

The second moment after interpolation is
$$
 M_2=\frac{2}{3}\begin{cases}
1-6b^2+12b,&e=0,\\
1-6b^2-12ab,&e=3.
\end{cases}
$$
In particular $b\ne0$. Write $N_d$ for the integer numerator of each interpolated polynomial, using the least common positive denominator of its coefficients. The following procedure specifies the computation without requiring any choice of a root in an extension field.

For $e=0$ eliminate $b$ by forming $R_d=\operatorname{Res}_b(N_2,N_d)$ for $d=4,6,8$. For $e=3$ eliminate $a$ instead and divide each resultant by its largest monomial factor in $b$. This last division preserves the necessary condition because $b\ne0$. In each case write $X$ for the remaining variable. Any solution makes the three $R_d(X)$ vanish. Hence $p$ divides both integers $\operatorname{Res}_X(R_4,R_6)$ and $\operatorname{Res}_X(R_4,R_8)$. This follows from the Sylvester determinant identity, even if leading coefficients vanish on reduction.

As intermediate values the two quartic-moment eliminations are
$$
\begin{aligned}
e=0:\ &-2304(936a^4+14400a^3+816a^2-114096a+10391),\\
e=3:\ &384(432b^6-432b^5-9612b^4+288b^3-84b^2-36b+1).
\end{aligned}
$$
The positive greatest common divisors of the final pairs of integers are
$$
e=0:\quad 2^{116}3^{44}7^5\,13,\qquad
e=3:\quad 2^{160}3^{46}7 .
$$
Only the even case with $p=13$ survives among the large primes. The [symbolic calculation](corners.py) verifies these identities. An [independent calculation](independent.py) starts with the actual affine top row and sums adjacent entries over the integers. It uses the quadratic norm for $b^2=2b+1/6$ in the even case and substitutes $a=(1-6b^2)/(12b)$ in the odd case. After clearing denominators it evaluates the integer determinants by fraction-free elimination. The factors supported on primes greater than seven agree.

## 5. The finite census covers every side

For $m=5,7,13,49$ let $P=6m$, and fix the least positive admissible representative $n_0$ of a class modulo $P$. Write $n=n_0+qP$ with $q\ge0$. For each residue, let $H(q)$ be its multiplicity minus $n(n+1)/(2m)$. We prove that $H(q)$ is affine in $q$.

Use coordinates $i,j$ with $k=n-1-i-j$. The original array extends to a function on the integer lattice with period $P$ separately in $i,j$, independent of $q$. Every $P$ by $P$ square is uniform. Fixing $i\bmod6$ and $j\bmod6$ fixes sign and color. Increasing $j$ by six changes the selected linear part by $12$ or $-6$, both units modulo $m$. For each fixed $i$ and each class of $j$ this gives every residue once.

For offsets $0\le r,s<P$, the number of translates of $(r,s)$ inside the triangle equals
$$
\frac{(q+h+1)(q+h+2)}{2},\qquad h=\left\lfloor\frac{n_0-1-r-s}{P}\right\rfloor .
$$
Indeed $h\in\{-2,-1,0\}$ and the formula also gives zero for negative admissible upper bounds on the sum of the two translate indices. The quadratic coefficient is independent of $r,s$. Uniformity of the square cancels it from the discrepancy. Each edge correction is affine because a period of $P$ consecutive values of $t$ is added at each step. This proves the claim.

For each $a,b$, solve $H(0)+q(H(1)-H(0))=0$ simultaneously in all residues. A nonconstant coordinate specifies one rational value to test for integrality, nonnegativity and agreement. A constant nonzero coordinate is impossible. The programs give the complete list below. Every listed pair works for all $q$.
$$
\begin{array}{c|c|l}
 m&n_0& (a,b)\\ \hline
 5&9,24&\varnothing\\
 7&6&(3,1),(6,1)\\
 7&27&(6,1)\\
 13&12,51&\varnothing\\
 49&48,195&\varnothing
\end{array}
$$
Any balanced solution reduces to a balanced solution at every divisor. Thus every prime divisor must be seven. For order 49 it suffices to check the lifts of the displayed pairs modulo seven, since $42\mid 294$. No lift exists. This excludes every higher power of seven and proves the theorem.
