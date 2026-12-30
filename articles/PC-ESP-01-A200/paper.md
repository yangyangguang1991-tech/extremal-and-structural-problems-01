# Restrictions on row selection and a second enumeration for the cubic construction

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A200

We give an exact criterion for a selection of rows to witness every triple in the projective cubic construction of order-four Armstrong codes. Arbitrary unions of complete quadratic levels cannot improve the alphabet size obtained by the smallest admissible subspace. For an explicit family we count the witnesses of every triple and show that deleting any row destroys coverage. We also quantify the lower bound on length for all large alphabets and sharpen it outside a sparse exceptional set. The cubic method is shared with [companion note PC-ESP-01-A199](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A199/paper.md).

An Armstrong code of order $m+1$ has $N$ columns with at most $q$ symbols in each. Distinct rows agree in at most $m$ positions. Every $m$-set of columns occurs as the entire agreement set of a pair. Let $f(q,m+1)$ denote the largest length. Each column may be relabeled independently. We use the notation of [Chee, Zhang and Zhang](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf).

## A projective cubic

Let $R$ be a prime power congruent to one modulo three. In $K=\mathbb F_R$ put $\mu_3=\{1,\zeta,\zeta^2\}$ for the cube roots of unity. Use the $R+1$ points $P$ of $\mathbb P^1(K)$ as columns with fixed nonzero representatives $u_P$. For $v=(a,b)\ne0$ define
$$
L_v(X,Y)=aX+bY,\qquad c_v(P)=L_v(u_P)^3 .
$$
Keep one row per orbit of $\mu_3$ acting by scalar multiplication. For two different orbits,
$$
L_v^3-L_w^3=\prod_{\xi\in\mu_3}(L_v-\xi L_w)
$$
is nonzero and vanishes at most three times on the projective line. Independent vectors give three distinct roots. Proportional vectors from different orbits give just one. Hence no further duplicates occur.

For any ordered triple of distinct points there is a fractional linear map taking it to $1,\zeta,\zeta^2$ in order. Indeed take the first two representatives as a basis and rescale them so that the third has coordinates $(1,1)$. Do the same for the target triple and compose the coordinate maps. Write the resulting map as $L_v/L_w$. The two independent forms give an agreement exactly at the required points, and a common nonzero scaling of both preserves that agreement.

Each column uses zero and the nonzero cubes. Thus
$$
f((R+2)/3,4)\ge R+1 .
$$
By the [prime number theorem in fixed progressions](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2), for any fixed $0<\epsilon<1$ and sufficiently large $q$ there is a prime congruent to one modulo three in $((1-\epsilon)(3q-2),3q-2]$. By monotonicity of the alphabet this gives $\liminf f(q,4)/q\ge3$.

## An all-alphabet estimate

For all sufficiently large integers $q$ we have
$$
3q-1-(3q-1)^{0.525}< f(q,4)<3q+\sqrt q .
$$
For the lower bound apply [Alweiss and Luo, Theorem 2.3](https://arxiv.org/pdf/1707.05437#page=8). The earlier estimate of [Kumchev, equations (1.7) through (1.10)](https://tigerweb.towson.edu/akumchev/a12.pdf#page=2) gives the same conclusion with exponent $0.53$ in place of $0.525$. Take $x=3q-1$, $y=x-1$, $h=z=x^{0.525}$, $Q=3$ and $A=2$. The hypothesis $Q\le z x^{-0.525+\delta}$ follows eventually from $\delta>0$. The theorem gives a prime minorant $\lambda$ with long-interval sum at least a constant times $h_0/\log x$ on $(y-h_0,y]$, where $h_0=x\exp(-3(\log x)^{1/3})$.

In the sum of absolute errors retain just modulus three and residue one. Multiplying the long sum by $h/(2h_0)$ yields the main term, so
$$
\sum_{\substack{y-h<n\le y\\ n\equiv1\pmod3}}\lambda(n)
\ge c h/\log x-O(h/\log^2 x)>0 .
$$
Therefore a prime $R\equiv1\pmod3$ lies in $(y-h,y]$. The cubic code uses at most $q$ symbols and has length $R+1>x-h$. This extraction needs a bound on the absolute error sum, since a statement only about almost all moduli would not guarantee the specified progression.

### A sharper estimate for most alphabets

Fix $0<\epsilon<1/2$ and $A>0$. Apart from $O_{\epsilon,A}(X/(\log X)^A)$ integers $q$ in $[X,2X]$,
$$
f(q,4)\ge 3q-O_\epsilon(q^{1/15+\epsilon}).
$$
Apply [Koukoulopoulos, Theorem 1.3](https://arxiv.org/pdf/1405.6592#page=3) with $x=6X$, $Q=3$, $h=\lfloor x^{1/15+\epsilon}\rfloor$ and the small parameter $\epsilon/2$. One may take integer $X$ by rounding the interval limits and adjusting at most a bounded number of endpoints. Then $Q^2\le h/x^{1/15+\epsilon/2}$ for large $X$. The theorem counts good pairs of moduli and integer starting points, requiring the lower bound for all reduced classes. Subtract from $Qx$ to bound the total number of bad pairs. In particular this bounds the bad starting points for modulus three. Our starts $3q-2-h$ are distinct, positive and at most $x$. For each good start the interval ending at $3q-2$ contains a prime congruent to one modulo three. Apply the cubic construction.

## The upper bound

Let $M$ be the number of rows and $n$ the length. Each row pair witnesses at most one triple, so
$$
\binom M2\ge\binom n3,\qquad M>\sqrt{n(n-1)(n-2)/3}.
$$
Each column contributes at least $(M^2/q-M)/2$ agreeing pairs by Cauchy-Schwarz. Summing over columns and using the cap of three per pair gives $(n-3q)M\le q(n-3)$. For $n>3q$,
$$
n-3q<q\sqrt{3/n}\frac{n-3}{\sqrt{(n-1)(n-2)}}<\sqrt q .
$$
For $n\le3q$ the claimed upper bound is immediate. This reproves the inequality stated in [Moskat's thesis abstract](https://math.bme.hu/~zv/kivonatok/2017/moskat_gyorgy_diplkiv.pdf).

## Restricting the rows

Now write $R=4^s$. Choose an $\mathbb F_4$-linear subspace $H\subset K$ of dimension $\lfloor s/2\rfloor+1$, so $d=|H|>\sqrt R$. Write $\operatorname{Tr}$ for the absolute trace to $\mathbb F_2$. Take $\gamma$ of trace one and put
$$
Q(a,b)=a^2+ab+\gamma b^2,\qquad B(u,v)=Q(u+v)-Q(u)-Q(v).
$$
The image of $y\mapsto y^2+y$ is the trace-zero subspace. Its kernel has size two, its image has trace zero and the trace is nonzero since its defining polynomial has degree less than $R$. This proves anisotropy of $Q$ by division by $b^2$ for $b\ne0$. Also $B(u,v)=u_1v_2+u_2v_1$ is nonzero on independent vectors.

Keep the nonzero vectors $v$ with $Q(v)\in H$. The condition is constant on each orbit since $\mu_3=\mathbb F_4^\times$. With the origin restored this is the geometry of a Denniston maximal arc, described in [Maes, Section 2.1](https://cage.ugent.be/geometry/Theses/51/MaesPhD.pdf#page=31). The point to check for these rows is preservation of every agreement triple after taking the orbit quotient.

Take the independent witnesses $v,w$ constructed above. The two subspaces $Q(v)^{-1}H$ and $Q(w)^{-1}H$ have dimensions summing to more than $s$, so their intersection contains some $z\ne0$. The squaring map is bijective. Choose $\lambda^2=z$. Both $\lambda v,\lambda w$ are retained, still independent and still witnessing the same triple.

### Counting column symbols

At one column let $\ell$ be the evaluation functional before cubing. Choose $u,v$ with $\ell(u)=1,\ell(v)=0$ and $v\ne0$. A nonzero value $t$ occurs precisely when some $h\in H$ and $z\in K$ satisfy
$$
Q(v)z^2+tB(u,v)z+t^2 Q(u)=h.
$$
Putting $y=Q(v)z/(tB(u,v))$ reduces the test to
$$
\operatorname{Tr}\left(\frac{Q(v)Q(u)}{B(u,v)^2}
 +\frac{Q(v)h}{B(u,v)^2t^2}\right)=0 .
$$
The first term inside has trace one by anisotropy at $h=0$. Therefore $t$ is missing exactly when $Q(v)/(B(u,v)^2t^2)$ annihilates $H$ under the trace pairing. This pairing is nondegenerate since any nonzero multiplier can be followed by an element giving trace one. The annihilator has size $R/d$. As $t$ varies the multiplier runs once through $K^\times$, so exactly $R/d-1$ nonzero values are missing.

Zero occurs by taking $zv$ with $z^2 Q(v)$ any nonzero element of $H$. Each present nonzero orbit of three values collapses to one cube. Each of the $R+1$ vector directions supplies $d-1$ nonzero vectors by bijectivity of squaring. The resulting parameters are
$$
q=1+\frac{R-R/d}{3},\qquad
n=R+1=3q+R/d-2,\qquad M=\frac{(R+1)(d-1)}3 .
$$
Along odd $s$ we have $R/d=\sqrt R/2$ and $q\sim R/3$. This gives a normalized excess tending to $\sqrt3/2$.

## Why smaller subspaces fail for this rule

Consider any $\mathbb F_4$-subspace $H$ used with the same anisotropic form and orbit quotient. Every direction contains exactly $(d-1)/3$ selected rows. Only pairs from different directions contribute triples. To cover every triple it is therefore necessary that
$$
\binom{R+1}{2}\left(\frac{d-1}{3}\right)^2\ge\binom{R+1}{3},
\qquad (d-1)^2\ge3(R-1).
$$
In particular $d>\sqrt R$, excluding all dimensions through $\lfloor s/2\rfloor$. The construction attains the next dimension. Arbitrary row selections and arbitrary Armstrong codes need not have this structure.

## An exact test for an arbitrary selection of cubic rows

Write $G=K^\times/\mu_3$ and use brackets for its classes. For each one-dimensional subspace $D$ of the coefficient plane choose a vector $v_D$ spanning it. Let $B_D\subseteq G$ consist of the classes $[a]$ for which the row of $a v_D$ is retained. Keep the full set of columns. Then every triple is witnessed if and only if
$$
 B_D B_E^{-1}=G\qquad(D\ne E).
$$
In fact, after ordering each pair of directions once, there is one triple for every $(D,E,g)$ with $g\in G$. Its number of witnessing pairs is
$$
 \#\{(a,b)\in B_D\times B_E:\ b=ga\}.
$$

To prove this, the witness rows agree exactly where the projective ratio $L_{v_D}/L_{v_E}$ belongs to the three-element coset $g=[b/a]$. Neither form vanishes there. Conversely, map an assigned triple to $\mu_3$ by a projectivity. The six maps $z\mapsto \xi z$ and $z\mapsto \xi/z$ with $\xi\in\mu_3$ induce all six permutations of that triple of target values. A projectivity fixing three points is the identity. Consequently all choices give the same unordered pair of coefficient directions, determined by the zero and pole, and the same class once their order is fixed. This proves the bijection and the count. In particular the ratios must cover the group for each pair of directions separately.

## Complete levels of the quadratic form

Assume $R=4^s$ and choose the spanning vectors with $Q(v_D)=1$, possible by unique square roots. Take any nonempty set $S\subseteq K^\times$ and keep the orbits represented by vectors whose values under $Q$ belong to $S$. This selection is unchanged on replacing $S$ by $S^\ast=\mathbb F_4^\times S$. Put $U=\operatorname{span}_{\mathbb F_4} S$ and $u=|U|$. The coverage criterion and the exact alphabet size in every column are
$$
 S^\ast(S^\ast)^{-1}=K^\times,\qquad q=1+(R-R/u)/3.
$$

Indeed $Q(a v_D)=a^2$, so squaring carries every $B_D$ bijectively onto the same set of classes represented by $S^\ast$. This proves the first assertion. For the second, the trace equation in the column count excludes a nonzero letter before cubing exactly when the corresponding binary functional vanishes on all of $S^\ast$. The binary span of $S^\ast$ is $U$. Thus the missing letters are exactly those for the subspace $U$, and zero is present on the kernel direction. This argument concerns the set of letters. Their frequencies can change.

If coverage holds then $|B_D|^2\ge (R-1)/3$ and $3|B_D|\le u-1$. Hence $\dim_{\mathbb F_4}U>s/2$. The displayed alphabet size increases with $u$, and equality at the smallest permitted dimension is attained by taking the entire nonzero part of a subspace of that dimension. Thus even a union of arbitrary complete nonzero levels cannot improve the minimum alphabet in this family. The conclusion does not apply to arbitrary partial levels.

## Witness multiplicities and deletion of a row

Let $s=2r+1$ with $r\ge1$. Take an element $\alpha$ of degree $s$ over $\mathbb F_4$ and choose
$$
 H=\{a(\alpha):a\in\mathbb F_4[T],\ \deg a\le r\},
$$
including zero. For $0\le j\le r$ exactly $N_j$ triples have $m_j$ witnessing pairs, where
$$
 m_j=\frac{4^{r-j+1}-1}{3},\qquad N_j=\binom{R+1}{2} c_j,\qquad c_0=1,\quad c_j=5\cdot4^{2j-1}\quad(j\ge1).
$$
Every row is essential for triple coverage. Removing any one row uncovers at least $R$ distinct triples.

The underlying weight distribution is the specialization $t_1=t_2=r+1$ of [Jena and Van de Voorde, Theorem 2.7](https://arxiv.org/pdf/2005.10931#page=7), with the two coordinate points removed and nonzero ratios taken modulo $\mathbb F_4^\times$. The coprime count also follows from [Ghorpade and Ram, Corollary 3.3](https://arxiv.org/pdf/1102.5335#page=4) by making both polynomials monic. We give the calculation to explain its interpretation in terms of witnesses and the effect of deleting a row.

After the squaring bijection each selected class in a fixed direction has a unique monic representative of degree at most $r$ evaluated at $\alpha$. Consider an ordered pair of such representatives and divide out their monic greatest common divisor. The resulting coprime pair is uniquely determined by the ratio class. Indeed, equality modulo a scalar in $\mathbb F_4^\times$ gives a cross-product identity at $\alpha$ of degree at most $2r<s$. It holds as a polynomial identity. The leading coefficients force the scalar to be one, and coprimality then identifies both polynomials. Conversely, if the reduced pair has maximum degree $j$, its representatives are precisely its common monic multiples with multiplier of degree at most $r-j$. Their number is $m_j$.

There are $A_j=((4^{j+1}-1)/3)^2$ ordered pairs of monic polynomials of degrees at most $j$. Write $C_j$ for the coprime count. Sorting by the degree of the common divisor gives
$$
 A_j=\sum_{i=0}^j4^i C_{j-i},\qquad C_j=A_j-4A_{j-1}=(4^{2j+1}-1)/3,
$$
where $A_{-1}=0$. Thus $C_0=1$ and $C_j-C_{j-1}=c_j$ for positive $j$. In particular $C_r=|G|$. Applying the criterion for each unordered pair of directions proves the formula.

Fix a row and write $a$ for its monic representative after squaring. If $\deg a=r$, pair it with the constant $1$ in any other direction. Otherwise use $1+T^{r-\deg a}a$. In both cases the pair is coprime with maximum degree $r$. Its triple has exactly one witnessing pair. The $R$ possible other directions give different triples by the bijection. This proves the deletion assertion even for rows whose representatives have small degree.

For $R=64$ the formula gives 41,600 triples with one witness and 2,080 with five. For $R=1024$ the counts at multiplicities $1,5,21$ are respectively 167,936,000, 10,496,000 and 524,800. Their sum is $\binom{1025}{3}$. Run **python -B local-tests.py** in the article directory. The script first counts unique witnesses incident with each of the 325 rows at $R=64$. It then constructs four binary extension fields and enumerates ratios for $1\le r\le4$. For the larger fields the computation counts ratio classes and uses the proved bijection to count triples.

## Two finite enumerations

For $R=64$ use $\mathbb F_2[T]/(T^6+T+1)$ with $\alpha$ the residue of $T$. The modulus has no linear root. A root of degree two would have cube one and hence give nonzero value $\alpha$ in the modulus. A root of degree three would have seventh power one, forcing $\alpha^2+\alpha+1=0$ after multiplication by $\alpha$, a contradiction. Thus the modulus is irreducible. Use $H=\mathbb F_4+\alpha\mathbb F_4$ and $\gamma=\alpha^{42}$, represented by the integer 58 in ascending binary coefficients. This element is a nontrivial cube root of unity and has absolute trace one since the extension of $\mathbb F_4$ has odd degree.

From the code directory run **node 101-check-Armstrong-k4.cjs**. It gives 325 distinct rows on 65 columns with 21 symbols per column. Among 52,650 pairs, 650 agree once and 52,000 agree three times. Among 43,680 triples, 41,600 have one witness and 2,080 have five. In particular the multiplicity sum is 52,000.

From the code directory run **node 101-check-Armstrong-k4-independent.cjs** for a different presentation $\mathbb F_4[U]/(U^3+\omega)$ with $\omega$ of order three. No element of $\mathbb F_4$ cubes to $\omega$, so the cubic is irreducible. With $\gamma=\omega$ and $H=\mathbb F_4+U\mathbb F_4$ the script checks 975 eligible vectors, 325 words, 43,680 triples and 2,080 triples of multiplicity five. It checks the agreement cap independently.
