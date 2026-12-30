# The common divisor of the constants of ideal eight-term power sums

Yang-Guang Yang  /  [PC-ESP-01-A002](README.md)  /  [ORCID](https://orcid.org/0000-0001-9236-7544)


## Abstract

For two integer multisets of cardinality eight with equal power sums through degree seven, the monic polynomials on their roots differ by a constant. The greatest common divisor of the nonzero absolute constants is $302\,702\,400$. The answer remains the same if all sixteen entries must be distinct and positive. The upper bound follows from solutions recorded by Chen Shuwen and by Tarry. For the two primes larger than eight in the lower bound, we give a short proof with multiplicity profiles. This avoids enumerating split polynomials.

## 1. The invariant and the witnesses

Put $F_X(T)=\prod_{x\in X}(T-x)$ and count repeated entries with their multiplicities. We consider unordered pairs of distinct multisets $X,Y$ with

$$
 |X|=|Y|=8,\qquad \sum_{x\in X}x^j=\sum_{y\in Y}y^j\quad(1\le j\le 7).
$$

By Newton's identities these conditions are equivalent to $F_X-F_Y=C$ with $C$ a nonzero constant. Interchanging the lists changes the sign. Translating them together preserves $C$. In particular the lists cannot share an entry.

**Theorem.** In this class the greatest common divisor of $|C|$ is

$$
 G=2^6 3^3 5^2 7^2\cdot11\cdot13=302\,702\,400.
$$

The same equality holds for the subclass with sixteen distinct positive entries.

Chen Shuwen [1] gives the prime lists $(317,541,953,1049)$ and $(139,719,827,1087)$ with matching powers of degrees two, four and six. Replace each prime $a$ by the pair $(1087-a)/2,(1087+a)/2$. The result is

$$
\begin{aligned}
 X&=(19,67,273,385,702,814,1020,1068),\\
 Y&=(0,130,184,474,613,903,957,1087).
\end{aligned}
$$

For a direct check set $z=(2T-1087)^2$ and $w=z(z-1\,200\,890)$. The four squares in each list can be paired to give two sums of $1\,200\,890$. It follows that

$$
\begin{aligned}
 2^8 F_X(T)&=(w+(1049\cdot317)^2)(w+(953\cdot541)^2),\\
 2^8 F_Y(T)&=(w+(1087\cdot139)^2)(w+(827\cdot719)^2).
\end{aligned}
$$

The coefficients of $w$ agree. Subtracting the constants and dividing by $256$ gives $C=83\,288\,438\,828\,277\,883\,200=275\,149\,581\,993 G$.

For Tarry's example, as reported by Filaseta and Markovich [2, p. 3], take both signs of each integer in the lists $(5,14,23,24)$ and $(2,16,21,25)$. With $u=T^2$, subtracting the two products of the four factors $u-a^2$ gives $1\,210\,809\,600=4G$. The first multiplier is odd, so the two absolute constants have gcd $G$. Each example has sixteen distinct integers, and translation makes them all positive. This proves the upper bound even for the smaller class.

## 2. The primes at most seven

Translate the lists to nonnegative integers. Newton's identities in degree eight give

$$
 \sum_{x\in X}\binom{x}{8}-\sum_{y\in Y}\binom{y}{8}=-\frac{C}{7!}.
$$

Thus $7!\mid C$. For $p=2,3,5,7$, reduction of the two products modulo $p$ shows that each residue class has the same multiplicity on the two sides. Choose a class containing at least $\lceil 8/p\rceil$ elements of $X$, and take any $x$ in that class. The identity $|C|=\prod_{y\in Y}|x-y|$ gives the factors $3^3,5^2,7^2$.

For $p=2$ the same argument suffices if a parity class has at least six entries in $X$. Otherwise each parity class has at most five. Put

$$
 D(T)=\sum_{x\in X}T^x-\sum_{y\in Y}T^y .
$$

All derivatives through order seven vanish at one, so $(T-1)^8$ divides $D$ in $\mathbb Z[T]$. Let $c_j$ be the difference of the two counts in class $j$ modulo four. Parity gives $c_0=-c_2$ and $c_1=-c_3$. In $\mathbb Z[i]$,

$$
 16=(i-1)^8\mid D(i)=2(c_0+i c_1).
$$

Both $c_0$ and $c_1$ are multiples of eight of absolute value at most five. Hence every $c_j$ vanishes. Inside a parity class of size at least four, choose $x$ in a residue class modulo four of size at least two. At least four factors of the product for $|C|$ are even and at least two are divisible by four. This gives $2^6\mid C$.

## 3. A multiplicity argument for eleven and thirteen

Fix $p\in\{11,13\}$ and suppose $p\nmid C$. The root sets in $\mathbb F_p$ are disjoint. At each $a\in\mathbb F_p$ write $d_a$ for the multiplicity in $X$ minus that in $Y$, with signs kept over the integers. Thus the positive values sum to eight and the absolute values of the negative ones also sum to eight.

Consider the interpolation polynomial

$$
 H(t)=\sum_{a\in\mathbb F_p}d_a\big(1-(t-a)^{p-1}\big).
$$

It takes the value $d_a$ modulo $p$ at $a$. In the expansion, the coefficients of degrees $p-1$ down to $p-8$ vanish by the moment equalities, including degree zero of the moments. Hence $\deg H\le p-9$. It cannot be constant. Indeed, it is nonzero somewhere, and a nonzero constant would require every residue to occur. Its least positive representative $b$ would then give positive multiplicities $b$ and negative multiplicities of absolute value $p-b$. Each of these two sizes must divide eight, whereas no pair of divisors of eight sums to eleven or thirteen.

Consequently at least nine residues occur, and each fixed signed multiplicity occurs at most $p-9$ times. For $p=11$, five parts with each size used at most twice would sum to at least $1+1+2+2+3=9$. Both lists therefore occupy at most four residues each, a contradiction.

For $p=13$ each list occupies at most six residues. Seven parts with at most four ones have sum at least ten. Because the total support has at least nine elements, both lists occupy at least three residues. Also

$$
 \sum_a d_a^2=0\pmod {13},\qquad
 \sum_a d_a^3=-h^3\pmod {13},\qquad h=[t^4]H .
$$

These follow by summing $H^2$ and $H^3$ over the field. The degree bounds are eight and twelve. The constant term sums to zero, and among the positive powers up to twelve only the twelfth has nonzero sum, namely minus one.

For clarity, the following table lists all partitions of eight into three to six parts with no part repeated more than four times. Digits denote individual parts. The second number in each pair is the sum of their squares.

$$
\begin{array}{c|l}
 \text{parts}&(\text{partition},\text{sum of squares})\\ \hline
 6&(111122,12)\\
 5&(11114,20),\ (11123,16),\ (11222,14)\\
 4&(1115,28),\ (1124,22),\ (1133,20),\ (1223,18),\ (2222,16)\\
 3&(116,38),\ (125,30),\ (134,26),\ (224,24),\ (233,22)
\end{array}
$$

Adding two square sums with at least nine parts in total gives a multiple of thirteen only for $111122$ and $11222$. The signed cube sum in this case is $\pm(20-26)=\pm6$. The cubes modulo thirteen are $0,1,5,8,12$, so neither sign is possible. This proves $13\mid C$. Together with the other prime powers this proves the theorem.

## 4. Scope and provenance

Rees and Smyth proved the factors 11 and 13 computationally, as recorded in [Caley, Theorem 4.0.5](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/15979d95-3eb1-42e3-8101-ef89e4e9bbbe/content#page=35). The lower bounds also appear in [2,3]. The two numerical witnesses are credited in Section 1. The calculation combines an affine transform of the prime solution with the classical symmetric solution. It establishes a common divisor without requiring any one pair to attain it. The first example is symmetric about a half-integer. Shifting its center to zero by doubling changes the constant by $2^8$, so a restriction to integral symmetry about zero would require a separate analysis. No assertion of priority is needed.

## References

1. Chen Shuwen, [Equal Sums of Like Powers](https://eslpower.org/eslp.htm), Ideal prime solutions, exponents 2, 4 and 6. The paired lists are identified there under Chen's name.
2. Michael Filaseta and Maria Markovich, [Newton polygons and the Prouhet-Tarry-Escott problem](https://people.math.sc.edu/filaseta/papers/PTEProblemPaper2016Submitted.pdf), pp. 2-4.
3. Don Coppersmith, Michael J. Mossinghoff, Danny Scheinerman and Jeffrey M. VanderKam, [Ideal solutions in the Prouhet-Tarry-Escott problem](https://arxiv.org/abs/2304.11254), Table 1.
