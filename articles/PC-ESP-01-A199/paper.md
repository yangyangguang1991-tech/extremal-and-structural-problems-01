# A cubic construction for Armstrong codes of order four with a square-root excess

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A199

For order four we give a projective construction and show
$$
\lim_{q\to\infty}\frac{f(q,4)}q=3,\qquad
\frac{\sqrt3}{2}\le\limsup_{q\to\infty}\frac{f(q,4)-3q}{\sqrt q}\le1.
$$
The constructed lengths have normalized excess tending to $\sqrt3/2$. For the maximum length this proves a lower bound on the limsup. It leaves open the value of that limsup between the two displayed bounds.

An Armstrong code of order $m+1$ has $N$ columns with at most $q$ symbols in each. Distinct rows agree in at most $m$ positions. Every $m$-set of columns occurs as the entire agreement set of a pair. Let $f(q,m+1)$ denote the largest length. Each column may be relabeled independently. We use the notation of [Chee, Zhang and Zhang](https://ymchee66.github.io/home/PDF/armstrongjournal.pdf).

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
There is a second way to count the letters. Temporarily restore the origin. The zero fiber has $d$ vectors. For a nonzero $t$ the trace condition either fails for all $h$ or holds for exactly half of $H$, since a nonzero binary functional has equally large fibers. Each admissible $h$ gives two distinct solutions, and different $h$ give disjoint solution sets. Every occupied fiber before cubing therefore has $d$ vectors. The total number of vectors is $1+(R+1)(d-1)$, so the number of occupied fibers is $R+1-R/d$. After removing the origin and taking the quotient, the zero letter occurs $(d-1)/3$ times and each nonzero letter occurs $d$ times. In particular the same $q$ symbols suffice in every column after independent relabeling.

Along odd $s$ we have $R/d=\sqrt R/2$ and $q\sim R/3$. This gives a normalized excess tending to $\sqrt3/2$.

The first three nontrivial odd degrees give the following parameters.
$$
\begin{array}{r|r|r|r|r|r|r}
s & R & d & q & n & M & n-3q\\ \hline
3 & 64 & 16 & 21 & 65 & 325 & 2\\
5 & 1024 & 64 & 337 & 1025 & 21525 & 14\\
7 & 16384 & 256 & 5441 & 16385 & 1392725 & 62
\end{array}
$$

The construction also uses the smallest possible subspace dimension within this row-selection rule. For an arbitrary subspace of size $d$ each direction contributes $(d-1)/3$ rows. Only pairs from different directions can witness triples. Thus
$$
\binom{R+1}{2}((d-1)/3)^2\ge\binom{R+1}{3},\qquad
(d-1)^2\ge3(R-1).
$$
This forces $d>\sqrt R$ and gives no unrestricted optimality result.

## Two finite enumerations

For $R=64$ use $\mathbb F_2[T]/(T^6+T+1)$ with $\alpha$ the residue of $T$. The modulus has no linear root. A root of degree two would have cube one and hence give nonzero value $\alpha$ in the modulus. A root of degree three would have seventh power one, forcing $\alpha^2+\alpha+1=0$ after multiplication by $\alpha$, a contradiction. Thus the modulus is irreducible. Use $H=\mathbb F_4+\alpha\mathbb F_4$ and $\gamma=\alpha^{42}$, represented by the integer 58 in ascending binary coefficients. This element is a nontrivial cube root of unity and has absolute trace one since the extension of $\mathbb F_4$ has odd degree.

Run **node 101-check-Armstrong-k4.cjs**. It gives 325 distinct rows on 65 columns with 21 symbols per column. Among 52,650 pairs, 650 agree once and 52,000 agree three times. Among 43,680 triples, 41,600 have one witness and 2,080 have five. In particular the multiplicity sum is 52,000.

Run **node 101-check-Armstrong-k4-independent.cjs** for a different presentation $\mathbb F_4[U]/(U^3+\omega)$ with $\omega$ of order three. No element of $\mathbb F_4$ cubes to $\omega$, so the cubic is irreducible. With $\gamma=\omega$ and $H=\mathbb F_4+U\mathbb F_4$ the script checks 975 eligible vectors, 325 words, 43,680 triples and 2,080 triples of multiplicity five. It checks the agreement cap independently.

## Attribution and scope

The definition in [Alexandrova, Boyvalenkov and Sali, Definition 1](https://doi.org/10.1109/ACCT51235.2020.9383381) agrees with ours. At order four the minimum distance is exactly $n-3$, and the complement of any triple is the difference set of two words. This is also the direction condition in [Sali's chapter abstract](https://zbmath.org/7272369). No linearity hypothesis is required.

[The public text rendering of Theorem 7](https://www.researchgate.net/publication/350091029_New_lower_and_upper_bounds_on_Armstrong_codes) displays $f(q,4)<3q+1$ for sufficiently large $q$. That reading is incompatible with the construction. Indeed, for $s=2k-1$ the subspace has size $4^k$, so
$$
q_k=1+\frac{4^{2k-1}-4^{k-1}}{3},\qquad f(q_k,4)-3q_k\ge 4^{k-1}-2 .
$$
Both $q_k$ and the right side tend to infinity. The single example at $q=21$ would not by itself contradict an eventual bound. The sequence rules out every fixed additive constant. It is consistent with [the square-root bound in the thesis abstract of Gyorgy Moskat](https://math.bme.hu/~zv/kivonatok/2017/moskat_gyorgy_diplkiv.pdf), proved independently above.

The conference paper refers to Sali's chapter. The [publisher's contents](https://collegepublications.co.uk/contents/tbt00034.pdf#page=2) list its start at page 311, while [MTMT 30388108](https://m2.mtmt.hu/api/publication/30388108?format=json) and [Zbl 1446.68058](https://zbmath.org/7272369) give pages 313 to 331. The abstract states no numerical upper bound. We do not attribute the displayed constant to the chapter or infer where the discrepancy arose.

The order-three results of Chee, Zhang and Zhang concern a different agreement cap. The maximal-arc geometry is classical. We make no priority claim for the cubic selection. See [the companion article on quantitative prime intervals](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A200/paper.md).
