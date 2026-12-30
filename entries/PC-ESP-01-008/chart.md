# Separating the complement of a coordinate chart and most of the chart

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · [Question 008](README.md) · [PDF](chart.pdf) · [TeX](chart.tex) · [Computations](evidence.md) · [Source](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/entries/PC-ESP-01-008/chart.md)

## A simultaneous estimate

Use the notation of the [affine tests](affine-tests.md) for [Li, Li and Luo, Problem 5.3](https://arxiv.org/pdf/2610.42006#page=24). Fix positive $d,r$ with $k=d+r$. In the Grassmannian of vector $d$-spaces over $\mathbb F_q$, let $\mathcal O$ consist of the graphs with reduced matrix $[I_d\mid X]$. Call a space isolated if no other space in the entire Grassmannian has its sum.

**Proposition.** For every fixed $0<\eta<1$ there is a single positive integer weighting of the projective points with total at most $C_{k,\eta}q^{(d+1)r}$ that isolates every space outside $\mathcal O$ and at least $(1-\eta)q^{dr}$ spaces in $\mathcal O$.

The incidence count gives the same order as a lower bound for this requirement. Indeed at least $(1-\eta)q^{dr}$ sums are distinct and each point belongs to $O_k(q^{(d-1)r})$ spaces. Summing the distinct nonnegative values on these graphs gives a lower bound of order $q^{2dr}$ before dividing by this incidence multiplicity. The estimate concerns partial separation. The constant depends on $\eta$. Sending $\eta$ to zero does not prove the sharp order for complete separation.

The argument reserves the residue modulo $q$ on the complement. Inside the chart it uses an average over small changes to the point labels. The digit and affine tests are developed in the affine tests note. The changes needed here are given below.

## 1. A bounded ambiguity when no tests fail

Use $H,J,E$ of Section 2 of the affine tests note and $B=\lceil\log_2 q\rceil$. We need its digit construction with one additional property. When no positions are lost, equality after arbitrary common translations at the positions forces the difference into a set $\mathcal D_0$ of size $O_k(1)$. For at most $E$ losses retain the original requirement of a set $\mathcal D$ of size $B^{O_k(1)}$.

Start with the entire list of Section 1 of that note, before any deletions. Put $X=B^4$. Its radix product is at most $2(2H+2)q$ for large $q$. The exponential overhead for full blocks or angular symbols tends to one. A final short block in small characteristic contributes at most a further factor $2H+2$. Fix an integer $L>32H(2H+2)$. Reduce only the first alphabet. In the formulas below, for an odd prime $p$ write
$$
 b_T(a)=\lceil T/2\rceil+\operatorname{round}(T\langle a/p\rangle).
$$
The brackets are centered reduction modulo one. The mean is integral by negation, the values lie between zero and $T+1$, and equality after translation implies $|\langle(a-a')/p\rangle|<1/T$.

In small characteristic $p<X$ let $u$ be least with $p^u\ge X$. The first block is full for large $q$. If $p\le L$, ignore the first $v$ coordinates where $v$ is least with $p^v\ge L$. Apply the original integer labeling, including the skipped middle value when needed, to the remaining $u-v$ coordinates. The ignored string has at most $L^2$ possibilities.

If $L<p<X$, apply $b_T$ with $T=\lfloor p/L\rfloor$ to one of the $u$ coordinates and use the ordinary index on the remaining $u-1$ coordinates as the low part in base $p^{u-1}$. Thus the new label is that index plus $p^{u-1}b_T(a)$. Its mean is integral. Only the selected coordinate can differ, in at most $4L+1$ ways since $T\ge p/(2L)$.

If $p\ge X$, keep the angular radix $D$ in the original transitions and replace just the initial symbol of the first block by $b_T$ with $T=\lfloor D/L\rfloor$. For a difference $b$ write $x_j=\langle D^j b/p\rangle$. With no losses, $|x_0|<1/T$. All transitions $Dx_j-x_{j+1}$ for $1\le j<m-1$ vanish. The first transition has magnitude at most $2L+1$.

When $m\ge2$, $|x_1|<D^{-(m-1)}$ by the last equal symbol and the vanishing transitions. For any first transition this puts $x_0$ in an interval of length at most $2/D^m\le2/p$. For $m=1$ use $|x_0|<2L/D$ and $D\ge p$. In either case there are $O_k(1)$ possible differences. All other angular blocks have difference zero.

In each case the first radix is now at most $4/L$ times its old value for sufficiently large $q$. Indeed the first size before translation to a radix is at least $\sqrt X$ and the additive term $2H+1$ is fixed. In the middle case use $(T+2)/p\le3/L$. The product $P$ satisfies $HP<q$. With losses, treating the changed position as one additional erasure gives a polynomial bound by the same counting argument as before. Take symmetric unions and color separately for $\mathcal D_0$ and $\mathcal D$ by the greedy rule of the affine tests note. Denote the colors by $c_0,c$.

## 2. Moving the tests on the last rows

Use the random systems of the affine tests note. We can choose them so that every space has fewer than $J$ bad positions and only $o(q^{dr})$ graphs have even one bad position. Indeed the first failure probability tends to zero by the union bound there. The expected number of graphs with a failure is $O_k(Bq^{dr-1})$. Markov's inequality with threshold $q^{dr-1/2}$ gives the second requirement simultaneously.

Keep every triple $(i,h,s)$ with $g=h-i-s$ as before. In the exponent of the main point weight replace $g$ by
$$
 g^*=g+{\bf1}_{i>d}.
$$
This still lies between one and $r$, since $i>d$ implies $g\le k-i\le r-1$. The weight for that triple on its leading slice is
$$
 q^{s+d(g^*-1)}\sum_l R_l I_{ihsl}(v) f_l(v_h).
$$
Call the resulting main point weight $W$ and its space sum $w(U)$. The ambient support count gives the same bound $O_k(q^{(d+1)r})$ on the total. On a nonempty slice the degree in the space sum is
$$
 d(g^*-1)+d-t+s-\rho .
$$
Here $i=i_t$ is the leading pivot and $\rho$ is the rank on the lower rows. Degree zero requires $t=d$, $g^*=1$ and $s=\rho$. The last pivot must then be $d$ itself. Thus $q$ divides $w(U)$ for every $U$ outside the chart, including at bad positions.

For spaces with equal column ranks and equal main sums the recovery argument of Sections 4 and 5 of the affine tests note still applies. At a good position the degree determines $t$ and $g^*$, hence $i$ and $g$. The same earlier-column subtraction and the same carry bound apply. Equal entry colors $c$ therefore imply equality of the two spaces. If both have no bad positions, equal entry colors $c_0$ suffice, since every incoming carry is then zero at the target degree.

## 3. Recovering all small labels from one residue

For each choice of a set $T$ of $d$ columns, $i\in T$ and $h\notin T$, use the ratio slice of Section 3 of the affine tests note. It imposes $v_{T\setminus\{i\}}=0$ and $v_i=1$ in its own normalization. There are $m_0=\binom{k}{d}dr$ such labels. List them in a fixed order indexed by $j=0,\ldots,m_0-1$. Put $u_j(v)=c(v_h/v_i)$ on the slice and zero elsewhere, with the ratio taken before normalization.

Choose an integer $R\ge2$ exceeding all colors $c$, with $R=B^{O_k(1)}$. Take a prime $R^{m_0}<P_*<2R^{m_0}$ by Bertrand's postulate. For a nonzero residue $a$ modulo $P_*$ write $[b]_{P_*}$ for least nonnegative reduction and define
$$
 F_a(v)=\sum_j [aR^j u_j(v)]_{P_*},\qquad f_a(U)=\sum_{v\in U}F_a(v),
$$
where the second sum is over projective points. Reduce each term individually before summing. We have $m_0 P_*<q$ for large $q$.

Given the column ranks and $f_a(U)$ modulo $q$, subtract all uniform contributions, whose multiplicities and values are known. Nonempty constant slices have size $q^z$ for some $z\ge0$. Only singletons survive. Their sum is in $[0,q)$, hence known exactly. Reducing it modulo $P_*$ and dividing by $a$ recovers the base-$R$ integer with the singleton colors in their slots and zero elsewhere. It is strictly less than $P_*$.

Every constant slice has the same value as some singleton slice in the list. Indeed choose independent columns spanning the columns constrained to vanish. Adjoin column $i$, which is independent by feasibility. The tested column $h$ lies in this span after adjoining $i$, by constancy. Extend to a column basis omitting $h$. Normalizing at $i$ and imposing zero at the other basis columns gives a singleton satisfying all original constraints.

Consequently all constant colors, hence $f_a(U)$ as an integer, are determined. The basis can be chosen using ranks alone. In particular the pivot basis supplies the colors of the reduced entries.

## 4. The same weighting on both regions

Choose a fixed positive integer $C>4m_0/\eta$. First use $C W+F_a$. As in Section 3 of the affine tests note, supplement it by the zero-coordinate indicators and all the ratio labels for $c_0$ with separate bounded primes. Multiply $C W+F_a$ by their product, add the weighted auxiliary functions using their Chinese remainder idempotents and add one everywhere. The total has the asserted order. Indeed $F_a$ costs at most $O_k(q^{k-1}B^{O_k(1)})$ and $(d+1)r>k-1$.

Equal final sums force equal ranks, equal $c_0$ data and equality of $Cw+f_a$. If one space lies outside $\mathcal O$, so does the other. Modulo $q$ one obtains equal residues of $f_a$, hence equal integer values and equal entry colors $c$. The main sums agree. Section 2 proves equality of the spaces. This works for every $a$.

Call a graph regular if all its positions are good and every $d$-column set is a basis. There are $o(q^{dr})$ other graphs. For the basis condition each determinant on $[I_d\mid X]$ is up to sign a square minor of $X$ or a unit. A nonzero polynomial of degree at most $d$ vanishes on at most a fraction $d/q$ of field inputs by the polynomial zero bound. There are only a bounded number of determinants.

Partition regular graphs by their ranks and recovered $c_0$ data. In each class the integers $w(U)$ are distinct by Section 2. Every ratio slice is a singleton, so $0\le f_a(U)<m_0 P_*$.

## 5. Averaging over multipliers

For each regular graph let $N(U)$ denote the integer obtained by putting its singleton colors into their base-$R$ slots. The map $N$ need not be injective. It satisfies $f_a(U)\equiv aN(U)\pmod{P_*}$, and equality of two packed integers implies equality of the two ordinary sums $f_a$ for every multiplier.

Choose $a$ uniformly among the nonzero residues. A collision inside one regular class requires
$$
 0<|w(U)-w(V)|<m_0 P_*/C.
$$
For each $U$ there are at most $2m_0 P_*/C$ candidates by integer spacing. If their packed color integers coincide then all the terms of $f_a$ agree, which excludes a collision. Otherwise reduction of the collision equation modulo $P_*$ gives one linear equation in $a$ with nonzero coefficient. Its probability is at most $1/(P_*-1)$.

The expected number of regular graphs with a regular partner is therefore at most $4m_0 q^{dr}/C$. A graph outside the regular set can spoil at most one further regular singleton, since those singleton sums are distinct. The number of additional losses, counting also the irregular graphs themselves, is $o(q^{dr})$. For large $q$ some choice of $a$ leaves at least $(1-\eta)q^{dr}$ isolated graphs. Distinct powers of two cover the finitely many smaller fields by increasing the constant.

See the [finite tests](check-chart.py) and [output](chart-log.txt). The averaging step allows exceptions inside the chart. For full separation with a constant depending only on the dimensions, see the [fixed-position construction](sharp.md).
